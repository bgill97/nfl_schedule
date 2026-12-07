import pandas as pd
import random as rand
from home_away import opponents_by_team

cols = ["week","broadcast","time","away",'@',"home"]

full_schedule = pd.DataFrame(columns=cols)

#convert to dictionary
opponents_by_team = dict(opponents_by_team)

for key in opponents_by_team:
    team = key
    selected_opponents = []
    opponent_list = opponents_by_team[key]
    week = 1
    broadcast_placeholder = 'TBD'
    time_placeholder = 'TBD'
    at_placeholder = '@'
    print(f"Opponent list for {team}: {opponent_list}")
    while opponent_list:
        matchup = rand.choice(opponent_list)
        if matchup[:1] == '@':
            opponent = matchup[1:]
        else:
            opponent = matchup
        print(f"Matchup: {matchup} | Opponent: {opponent}")
        if matchup in selected_opponents:
            print(f"The matchup {matchup} is alredy on the schedule for {team}. Replaying...")
        else:
            selected_opponents.append(matchup)
            opponent_list.remove(matchup)
            if matchup[:1] == '@':
                away = team
                home = opponent
            else:
                away = opponent
                home = team
            full_schedule["week"] = week
            full_schedule.loc[len(full_schedule)] = [week,broadcast_placeholder,time_placeholder,away,at_placeholder,home]
            print(full_schedule)
            week += 1
    user_continue = input("Do you want to generate the schedule for the next team? (y/n): ").strip().lower()
    if user_continue != 'y':
        print("STOP")
        break