import numpy as np
import json
from division_mapping import team_division_rotation, divisions_df
from fetch_standings import full_standings

# print(f"Team division rotation: {team_division_rotation}")
# print(f"Divisions df: {divisions_df}")


def get_rotational_opponents(team):
    rotational_opponents_list = []

    own_division = team_division_rotation.loc[team_division_rotation["team"] == team,"div"].iloc[0]

    #Might make sense to repeat this block as a function, since it will be called three times in total
    own_division_standings = team_division_rotation[team_division_rotation["div"] == own_division]
    division_standing = np.where(own_division_standings["team"] == team)[0][0]
    division_standing = division_standing.astype(int)
    division_standing = division_standing + 1


    intra_con_full_div_num = divisions_df.loc[divisions_df["div"] == own_division,"intra_con_full"].iloc[0]
    intra_con_full_div_match = divisions_df.loc[(divisions_df["intra_con_full"] == intra_con_full_div_num) & (divisions_df["div"] != own_division),"div"].iloc[0]

    inter_con_full_div_num = divisions_df.loc[divisions_df["div"] == own_division,"inter_con_full"].iloc[0]
    inter_con_full_div_match = divisions_df.loc[(divisions_df["inter_con_full"] == inter_con_full_div_num) & (divisions_df["div"] != own_division),"div"].iloc[0]

    inter_con_one_div_num = divisions_df.loc[divisions_df["div"] == own_division,"inter_con_one"].iloc[0]
    inter_con_one_div_match = divisions_df.loc[(divisions_df["inter_con_one"] == inter_con_one_div_num) & (divisions_df["div"] != own_division),"div"].iloc[0]

    # print(f"Team: {team}")
    # print(f"Division: {own_division}")
    # print(f"Intra con full match: {intra_con_full_div_match}")
    # print(f"Inter con full match: {inter_con_full_div_match}")
    # print(f"Inter con one match: {inter_con_one_div_match}")
    # print(f"Division standing: {division_standing}")

    intra_con_full_opponents = team_division_rotation.loc[team_division_rotation["div"] == intra_con_full_div_match,"team"]
    rotational_opponents_list.extend(intra_con_full_opponents.tolist())

    inter_con_full_opponents = team_division_rotation.loc[team_division_rotation["div"] == inter_con_full_div_match,"team"]
    rotational_opponents_list.extend(inter_con_full_opponents.tolist())

    division_opponents = team_division_rotation.loc[(team_division_rotation["div"] == own_division) & (team_division_rotation["team"] != team),"team"]
    division_opponents = division_opponents.repeat(2)
    rotational_opponents_list.extend(division_opponents.tolist())

    #inter_con_one_opponent = 

    return rotational_opponents_list

def get_matching_division_standing_opponents(team):

    matching_standing_opponents = []

    own_division = team_division_rotation.loc[team_division_rotation["team"] == team,"div"].iloc[0]

    own_division_standings = team_division_rotation[team_division_rotation["div"] == own_division]

    own_division_standing = np.where(own_division_standings["team"] == team)[0][0]
    own_division_standing = own_division_standing.astype(int)
    own_division_standing = own_division_standing + 1

    #this is defined in get_rotational_opponents, but needs to be defined here as well to be called. can possibly be refactored into a function to avoid repetition
    intra_con_full_div_num = divisions_df.loc[divisions_df["div"] == own_division,"intra_con_full"].iloc[0]
    intra_con_full_div_match = divisions_df.loc[(divisions_df["intra_con_full"] == intra_con_full_div_num) & (divisions_df["div"] != own_division),"div"].iloc[0]

    inter_con_one_div_num = divisions_df.loc[divisions_df["div"] == own_division,"inter_con_one"].iloc[0]
    inter_con_one_matching_div = divisions_df.loc[(divisions_df["inter_con_one"] == inter_con_one_div_num) & (divisions_df["div"] != own_division),"div"].iloc[0]

    inter_con_one_matching_div_standings = team_division_rotation[team_division_rotation["div"] == inter_con_one_matching_div]

    inter_con_one_matching_div_standing = inter_con_one_matching_div_standings.iloc[own_division_standing-1]
    inter_con_one_matching_div_standing_team = inter_con_one_matching_div_standing["team"]
    matching_standing_opponents.append(inter_con_one_matching_div_standing_team)

    nth_place_teams = team_division_rotation.groupby("div",as_index=False).nth(own_division_standing-1)
    nth_place_teams = nth_place_teams[(nth_place_teams["div"] != own_division) & (nth_place_teams["div"] != inter_con_one_matching_div) & (nth_place_teams["div"].str[0] == own_division[0]) & (nth_place_teams["div"] != intra_con_full_div_match)]
    nth_place_teams = nth_place_teams["team"].tolist()
    matching_standing_opponents.extend(nth_place_teams)
    #intra_con_full_div_match needs to be defined in this function to be called

    #need to grab two teams from intraconference with same standing, excluding the intra con full division
    #inter_con_one_matching_div_standing = divisions_df.loc[divisions_df["div"] == own_division,"inter_con_one"].iloc[0]
    return matching_standing_opponents

opponents_by_team = {}

print("Fetching all opponents for all 32 NFL teams...")

for team in team_division_rotation["team"]:
    rotational_opponents = get_rotational_opponents(team)
    matching_division_standing_opponents = get_matching_division_standing_opponents(team)
    # print(f"Rotational opponents for {team}: {rotational_opponents}")
    # print(f"Matching division standing opponents for {team}: {matching_division_standing_opponents}")
    all_opponents = rotational_opponents + matching_division_standing_opponents
    opponents_by_team[team] = all_opponents
    print(f"All opponents for {team}: {all_opponents}")

with open("opponents_by_team.json","w") as f:
    json.dump(opponents_by_team,f,indent=2)