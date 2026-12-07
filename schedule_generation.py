import pandas as pd
from home_away import opponents_by_team

cols = ["week","time","away",'@',"home"]

full_schedule = pd.DataFrame(columns=cols)
print(full_schedule)