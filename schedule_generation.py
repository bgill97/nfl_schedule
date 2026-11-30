from division_mapping import team_division_rotation, divisions_df

print(team_division_rotation)
print(divisions_df)

def gather_opponents(team):
    division = divisions_df.loc[divisions_df["team"] == team,"div"].iloc[0]
    print(division)

gather_opponents("MIN")