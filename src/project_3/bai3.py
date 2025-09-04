import pandas as pd
from bai1 import df
max_revenue=df[df["revenue"]==df["revenue"].max()]
max_revenue=max_revenue.reset_index(drop=True)
min_revenue=df[df["revenue"]==df["revenue"].min()]
min_revenue=min_revenue.reset_index(drop=True)
print(max_revenue)
print(min_revenue)