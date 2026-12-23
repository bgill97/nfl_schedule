import pandas as pd
import random as rand
from ortools.sat.python import cp_model
from home_away import opponents_by_team
from fetch_standings import full_standings
from collections import defaultdict

cols = ["week","broadcast","time","away",'@',"home"]

#convert to dictionary
opponents_by_team = dict(opponents_by_team)

games = set()
for team,opponents in opponents_by_team.items():
    for opponent in opponents:
        if opponent[:1] == '@':
            games.add((team,opponent[1:]))
        else:
            games.add((opponent,team))

games = sorted(games)
print(games)
assert len(games) == 272, f"Total games retrieved = {len(games)}. Expected 272 games."

teams = sorted(opponents_by_team)
weeks = range(1,19)
bye_weeks = [w for w in range(5,15) if w != 12]

games_by_team = {t: [i for i, (a, h) in enumerate(games) if t in (a, h)] for t in teams}
print(games_by_team)

#model
model = cp_model.CpModel()
x = {(i,w): model.new_bool_var(f"g{i}_w{w}") for i in range(len(games)) for w in weeks}
bye = {(t, w): model.new_bool_var(f"bye_{t}_{w}") for t in teams for w in weeks}

#every game played once
for i in range(len(games)):
    model.add_exactly_one([x[i, w] for w in weeks])

for t in teams:
    for w in weeks:
        #a week has one of two results for a given team: a game or a bye
        model.add_exactly_one([x[i, w] for i in games_by_team[t]] + [bye[t, w]])
        if w not in bye_weeks:
            model.add(bye[t, w] == 0)
    # one bye per team
    model.add_exactly_one([bye[t, w] for w in bye_weeks])

# at most six teams on bye in a given week
for w in bye_weeks:
    model.add(sum(bye[t, w] for t in teams) <= 6)


#division games in week 18
team_div = dict(zip(full_standings["team"], full_standings["div"]))
assert set(team_div) == set(opponents_by_team), "team abbreviations don't match"
assert all(list(team_div.values()).count(d) == 4 for d in set(team_div.values()))

last_week = 18
for i, (a,h) in enumerate(games):
    if team_div[a] != team_div[h]:
        model.add(x[i,last_week] == 0)

# no more than three straight road games at a time

#for each team, index of the game where they are away
away_idx = {t: [i for i, (a, h) in enumerate(games) if a == t] for t in teams}

#number of away games team t plays in week w
is_away = {(t, w): sum(x[i, w] for i in away_idx[t]) for t in teams for w in weeks}

#window
for t in teams:
    for start in range(1,16):
        model.add(sum(is_away[t,w] for w in range(start, start + 4)) <= 3)

#NY and LA constraints
home_idx = {t: [i for i, (a, h) in enumerate(games) if h == t] for t in teams}

shared_stadium = [("NYG","NYJ"),("LA","LAC")]

for t1, t2 in shared_stadium:
    for w in weeks:
        model.add(
            sum(x[i, w] for i in home_idx[t1]) +
            sum(x[i, w] for i in home_idx[t2]) <= 1
        )

#Same opponent in consecutive weeks
games_by_pair = defaultdict(list)
for i, (a,h) in enumerate(games):
    games_by_pair[frozenset((a,h))].append(i)

for pair, idxs in games_by_pair.items():
    if len(idxs) == 2:
        g1, g2 = idxs
        t1, t2 = tuple(pair)

        for w in range(1,18):
            model.add(x[g1,w] + x[g2,w+1] <= 1)
            model.add(x[g2,w] + x[g2,w+1] <= 1)

        for w in range(1,17):
            for t in (t1,t2):
                model.add(x[g1,w] + x[g2, w+ 2] + bye[t,w+1] <= 2)
                model.add(x[g2,w] + x[g1, w+ 2] + bye[t,w+1] <= 2)


#solver

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 60
solver.parameters.random_seed = 7
status = solver.Solve(model)
if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    raise SystemExit("No feasible schedule found.")

#output

rows = []
for i, (away,home) in enumerate(games):
    for w in weeks:
        if solver.Value(x[i, w]):
            rows.append([w, 'TBD', 'TBD', away, '@', home])
for t in teams:
    for w in bye_weeks:
        if solver.Value(bye[t, w]):
            rows.append([w,'-', '-', t, 'BYE', '-'])

full_schedule = pd.DataFrame(rows, columns=["week","broadcast","time","away","@","home"])
print(full_schedule.sort_values(["week","away"],ascending=True).to_string(index=False))


#Constraints needed
# Can't do SNF or MNF into TNF
# can't play same opponent on consecutive weeks



# for week in range (1,19):
#     seen = set()
#     for key in opponents_by_team:
        
#         team = key

#         if team in seen:
#             continue

#         opponent_list = opponents_by_team[key]
        

#         #df placeholders
#         broadcast_placeholder = 'TBD'
#         time_placeholder = 'TBD'
#         at_placeholder = '@'

#         while True:
#             matchup = rand.choice(opponent_list)

#             if matchup[:1] == '@':
#                 opponent = matchup[1:]
#             else:
#                 opponent = matchup

#             if opponent not in seen:
#                 seen.add(opponent)
#                 seen.add(team)
#                 break

#         if matchup[:1] == '@':
#             away = team
#             home = opponent
#         else:
#             away = opponent
#             home = team


#         full_schedule.loc[len(full_schedule)] = [week,broadcast_placeholder,time_placeholder,away,at_placeholder,home]
#     print(full_schedule.sort_values("week",ascending=True))
#     user_continue = input("Do you want to generate the schedule for the next week? (y/n): ").strip().lower()
#     if user_continue != 'y':
#         print("STOP")
#         break


# for key in opponents_by_team:
#     team = key
#     selected_opponents = []
#     opponent_list = opponents_by_team[key]
#     week = 1
#     broadcast_placeholder = 'TBD'
#     time_placeholder = 'TBD'
#     at_placeholder = '@'

#     bye_week_options = [i for i in range(5,15) if i != 12]
#     bye_week = rand.choice(bye_week_options)
#     bye_placeholder = 'BYE'
#     full_schedule.loc[len(full_schedule)] = [bye_week,bye_placeholder,bye_placeholder,bye_placeholder,bye_placeholder,bye_placeholder]

#     print(f"Opponent list for {team}: {opponent_list}")
#     while opponent_list:
#         matchup = rand.choice(opponent_list)
#         if matchup[:1] == '@':
#             opponent = matchup[1:]
#         else:
#             opponent = matchup
#         if matchup in selected_opponents:
#             print(f"The matchup {matchup} is alredy on the schedule for {team}. Replaying...")
#         else:
#             selected_opponents.append(matchup)
#             opponent_list.remove(matchup)

            

#             if matchup[:1] == '@':
#                 away = team
#                 home = opponent
#             else:
#                 away = opponent
#                 home = team
#             full_schedule.loc[len(full_schedule)] = [week,broadcast_placeholder,time_placeholder,away,at_placeholder,home]
#             #print(full_schedule.sort_values("week",ascending=True))
#             week += 1
#             #add another week if we're on the bye week
#             if week == bye_week:
#                 week += 1
#             else:
#                 pass
#     print(full_schedule.sort_values("week",ascending=True))
#     user_continue = input("Do you want to generate the schedule for the next team? (y/n): ").strip().lower()
#     if user_continue != 'y':
#         print("STOP")
#         break