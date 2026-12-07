import pandas as pd

pd.set_option('display.max_columns', None)

print("Fetching standings...")

url = "https://raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv"
games = pd.read_csv(url)
games = games[games["season"] == 2026]

teams = games['away_team'].unique().tolist()

games = games.dropna(subset=["away_score","home_score"])

team_divisions = {
    "NE":"AFCE",
    "NYJ":"AFCE",
    "MIA":"AFCE",
    "BUF":"AFCE",
    "IND":"AFCS",
    "HOU":"AFCS",
    "JAX":"AFCS",
    "TEN":"AFCS",
    "PIT":"AFCN",
    "BAL":"AFCN",
    "CLE":"AFCN",
    "CIN":"AFCN",
    "KC":"AFCW",
    "LV":"AFCW",
    "DEN":"AFCW",
    "LAC":"AFCW",
    "DAL":"NFCE",
    "WAS":"NFCE",
    "PHI":"NFCE",
    "NYG":"NFCE",
    "NO":"NFCS",
    "ATL":"NFCS",
    "CAR":"NFCS",
    "TB":"NFCS",
    "GB":"NFCN",
    "CHI":"NFCN",
    "DET":"NFCN",
    "MIN":"NFCN",
    "SF":"NFCW",
    "LA":"NFCW",
    "ARI":"NFCW",
    "SEA":"NFCW"}

teams = games['away_team'].unique().tolist()
divisions = set(team_divisions.values())

full_standings = pd.DataFrame({"team": teams,"w": 0,"l": 0,"t": 0}).set_index("team")
full_standings["div"] = full_standings.index.map(team_divisions)

standings = full_standings

games = games[["away_team","home_team","away_score","home_score"]]


#add W/L columns
for _,row in games.iterrows():
    away,home = row["away_team"],row["home_team"]
    if row['away_score'] > row['home_score']:
        full_standings.loc[away,"w"] += 1
        full_standings.loc[home,"l"] += 1
    elif row['home_score'] > row['away_score']:
        full_standings.loc[away,"l"] += 1
        full_standings.loc[home,"w"] += 1
    elif row['home_score'] == row['away_score']:
        full_standings.loc[away,"t"] += 1
        full_standings.loc[home,"t"] += 1
    else:
        raise TypeError('Could not evaluate the scores of the game.')

full_standings = full_standings.sort_values(["w","t"],ascending=False)

division_tables = {}

print(full_standings)

# for division in sorted(divisions):
#     division_tables[division] = (
#         full_standings[full_standings["div"] == division]
#         .drop(columns="div")
#         .sort_values(["w","t"],ascending=False)
#     )

# for name,table in division_tables.items():
#     print(f"\n{name}")
#     print(table)