import pandas as pd
from fetch_standings import divisions

divisions_df = pd.DataFrame(divisions)

divisions_df.rename(columns={0:"div"},inplace=True)

#setting up division mapping columns
divisions_df['intra_con_full'] = 0
divisions_df['inter_con_full'] = 0
divisions_df['inter_con_one'] = 0

#mapping divisions together
divisions_df.loc[divisions_df['div'] == "AFCN"] = 1

print(divisions_df)