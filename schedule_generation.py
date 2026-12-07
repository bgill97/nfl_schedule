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