import numpy as np
import json
from division_mapping import team_division_rotation
#importing json opponent list for each team
from opponent_generation import f

away_full_div_mapping = {
    "AFCE_alpha": ["AFCS_beta","NFCE_beta"],
    "AFCE_beta": ["AFCS_alpha","NFCE_alpha"],
    "AFCS_alpha": ["AFCE_alpha","NFCS_alpha"],
    "AFCS_beta": ["AFCE_beta","NFCS_beta"],
    "AFCN_alpha": ["AFCW_beta","NFCW_beta"],
    "AFCN_beta": ["AFCW_alpha","NFCW_alpha"],
    "AFCW_alpha": ["AFCN_alpha","NFCN_alpha"],
    "AFCW_beta": ["AFCN_beta","NFCN_beta"],
    "NFCE_alpha": ["NFCS_beta","AFCE_alpha"],
    "NFCE_beta": ["NFCS_alpha","AFCE_beta"],
    "NFCS_alpha": ["NFCE_alpha","AFCS_beta"],
    "NFCS_beta": ["NFCE_beta","AFCS_alpha"],
    "NFCN_alpha": ["NFCW_beta","AFCW_beta"],
    "NFCN_beta": ["NFCW_alpha","AFCW_alpha"],
    "NFCW_alpha": ["NFCN_alpha","AFCN_alpha"],
    "NFCW_beta": ["NFCN_beta","AFCN_beta"]
}

away_intra_con_same_standing_mapping = {
    "AFCE": "AFCW",
    "AFCN": "AFCE",
    "AFCS": "AFCN",
    "AFCW": "AFCS",
    "NFCE": "NFCN",
    "NFCN": "NFCS",
    "NFCS": "NFCW",
    "NFCW": "NFCE"
}

with open("opponents_by_team.json") as f:
    opponents_by_team = json.load(f)

def determine_home_away():
    for team,opponents in opponents_by_team.items():
        division = team_division_rotation.loc[team_division_rotation["team"] == team,"div"].iloc[0]
        conference = division[:3]
        rotation = team_division_rotation.loc[team_division_rotation["team"] == team,"rotation"].iloc[0]
        intra_con_full_div_away = away_full_div_mapping[rotation][0]
        inter_con_full_div_away = away_full_div_mapping[rotation][1]
        intra_con_one_div_away = away_intra_con_same_standing_mapping[division]
        print(f"Team: {team}")
        print(f"Division: {division}")
        print(f"Rotation: {rotation}")
        print(f"Intra con full div away: {intra_con_full_div_away}")
        print(f"Inter con full div away: {inter_con_full_div_away}")
        print(f"Intra con one div away: {intra_con_one_div_away}")
        print("________________________________________________")

        updated_opponents = []
        seen = set()

        for opponent in opponents:
            opponent_rotation = team_division_rotation.loc[team_division_rotation["team"] == opponent,"rotation"].iloc[0]
            opponent_division = team_division_rotation.loc[team_division_rotation["team"] == opponent,"div"].iloc[0]
            opponent_conference = opponent_division[:3]
            # print(f"Opponent: {opponent}")
            # print(f"Opponent division: {opponent_division}")
            # print("________________________________________________")
            if opponent_rotation in (intra_con_full_div_away,inter_con_full_div_away):
                updated_opponents.append('@' + opponent)
            elif opponent_division == division:
                if opponent in seen:
                    updated_opponents.append('@' + opponent)
                else:
                    updated_opponents.append(opponent)
                seen.add(opponent)
            elif conference != opponent_conference and opponent_division != inter_con_full_div_away[:4]:
                if conference == 'NFC':
                    updated_opponents.append('@' + opponent)
                else:
                    updated_opponents.append(opponent)
            elif opponent_division == intra_con_one_div_away:
                updated_opponents.append('@' + opponent)
            else:
                updated_opponents.append(opponent)

        opponents_by_team[team] = updated_opponents

print("Fetching home/away rotations for all 32 NFL teams")
print("________________________________________________")
determine_home_away()
print("All opponents with home/away designations:\n")
print(opponents_by_team)