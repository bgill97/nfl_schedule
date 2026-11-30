import pandas as pd
from fetch_standings import divisions

divisions_df = pd.DataFrame(divisions)

divisions_df.rename(columns={0:"div"},inplace=True)

#setting up division mapping columns
divisions_df['intra_con_full'] = 0
divisions_df['inter_con_full'] = 0
divisions_df['inter_con_one'] = 0

#mapping divisions together

#AFC - intra full
divisions_df.loc[divisions_df['div'] == "AFCN","intra_con_full"] = 1
divisions_df.loc[divisions_df['div'] == "AFCW","intra_con_full"] = 1
divisions_df.loc[divisions_df['div'] == "AFCS","intra_con_full"] = 2
divisions_df.loc[divisions_df['div'] == "AFCE","intra_con_full"] = 2

#NFC - intra full
divisions_df.loc[divisions_df['div'] == "NFCN","intra_con_full"] = 3
divisions_df.loc[divisions_df['div'] == "NFCW","intra_con_full"] = 3
divisions_df.loc[divisions_df['div'] == "NFCS","intra_con_full"] = 4
divisions_df.loc[divisions_df['div'] == "NFCE","intra_con_full"] = 4

#AFC - inter full
divisions_df.loc[divisions_df['div'] == "AFCN","inter_con_full"] = 1
divisions_df.loc[divisions_df['div'] == "AFCW","inter_con_full"] = 2
divisions_df.loc[divisions_df['div'] == "AFCS","inter_con_full"] = 3
divisions_df.loc[divisions_df['div'] == "AFCE","inter_con_full"] = 4

#NFC - inter full
divisions_df.loc[divisions_df['div'] == "NFCW","inter_con_full"] = 1
divisions_df.loc[divisions_df['div'] == "NFCN","inter_con_full"] = 2
divisions_df.loc[divisions_df['div'] == "NFCS","inter_con_full"] = 3
divisions_df.loc[divisions_df['div'] == "NFCE","inter_con_full"] = 4

#AFC - inter one
divisions_df.loc[divisions_df['div'] == "AFCW","inter_con_one"] = 1
divisions_df.loc[divisions_df['div'] == "AFCS","inter_con_one"] = 2
divisions_df.loc[divisions_df['div'] == "AFCN","inter_con_one"] = 3
divisions_df.loc[divisions_df['div'] == "AFCE","inter_con_one"] = 4

#NFC - inter one
divisions_df.loc[divisions_df['div'] == "NFCE","inter_con_one"] = 1
divisions_df.loc[divisions_df['div'] == "NFCW","inter_con_one"] = 2
divisions_df.loc[divisions_df['div'] == "NFCN","inter_con_one"] = 3
divisions_df.loc[divisions_df['div'] == "NFCS","inter_con_one"] = 4


print(divisions_df)