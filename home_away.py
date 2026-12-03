import numpy as np
import json
from division_mapping import team_division_rotation, divisions_df
from fetch_standings import full_standings
#importing json opponent list for each team
from opponent_generation import f

home_full_div_mapping = {
    "AFCE_alpha": ["AFCS_alpha","NFCE_alpha"],
    "AFCE_beta": ["AFCS_beta","NFCE_beta"],
    "AFCS_alpha": ["AFCE_beta","NFCS_beta"],
    "AFCS_beta": ["AFCE_alpha","NFCS_alpha"],
    "AFCN_alpha": ["AFCW_alpha","NFCW_alpha"],
    "AFCN_beta": ["AFCW_beta","NFCW_beta"],
    "AFCW_alpha": ["AFCN_beta","NFCN_beta"],
    "AFCW_beta": ["AFCN_alpha","NFCN_alpha"],
    "NFCE_alpha": ["NFCS_alpha","AFCE_beta"],
    "NFCE_beta": ["NFCS_beta","AFCE_alpha"],
    "NFCS_alpha": ["NFCE_beta","AFCS_alpha"],
    "NFCS_beta": ["NFCE_alpha","AFCS_beta"],
    "NFCN_alpha": ["NFCW_alpha","AFCW_alpha"],
    "NFCN_beta": ["NFCW_beta","AFCW_beta"],
    "NFCW_alpha": ["NFCN_beta","AFCN_beta"],
    "NFCW_beta": ["NFCN_alpha","AFCN_alpha"]
}

with open("opponents_by_team.json") as f:
    opponents_by_team = json.load(f)

