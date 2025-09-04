import pandas as pd
from bai1 import df

vote_arg=df[df["vote_average"]>7.5]
vote_arg.to_csv("bai2.csv",index=False)