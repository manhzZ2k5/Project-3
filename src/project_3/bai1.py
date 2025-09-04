import pandas as pd
df= pd.read_csv("data.csv")
release_sort=df.sort_values('release_date',ascending=True)
release_sort.to_csv("bai1.csv",index=False)

