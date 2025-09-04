import pandas as pd
from bai1 import df
df["profit"]=df["revenue"]-df["budget"]
sort_profit=df.sort_values("profit",ascending=False)
sort_profit_10=sort_profit.head(10)
sort_profit_10.to_csv("bai5.csv",index=False)