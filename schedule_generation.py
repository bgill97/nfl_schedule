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

    bye_week_options = [i for i in range(5,15) if i != 12]
    bye_week = rand.choice(bye_week_options)
    bye_placeholder = 'BYE'
    full_schedule.loc[len(full_schedule)] = [bye_week,bye_placeholder,bye_placeholder,bye_placeholder,bye_placeholder,bye_placeholder]

    print(f"Opponent list for {team}: {opponent_list}")
    while opponent_list:
        matchup = rand.choice(opponent_list)
        if matchup[:1] == '@':
            opponent = matchup[1:]
        else:
            opponent = matchup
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
            full_schedule.loc[len(full_schedule)] = [week,broadcast_placeholder,time_placeholder,away,at_placeholder,home]
            #print(full_schedule.sort_values("week",ascending=True))
            week += 1
            #add another week if we're on the bye week
            if week == bye_week:
                week += 1
            else:
                pass
    print(full_schedule.sort_values("week",ascending=True))
    user_continue = input("Do you want to generate the schedule for the next team? (y/n): ").strip().lower()
    if user_continue != 'y':
        print("STOP")
        break