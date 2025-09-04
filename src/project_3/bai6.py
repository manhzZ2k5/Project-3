import pandas as pd
from bai1 import df
count_director=df["director"].value_counts()
print(count_director.head(1))
count_cast=df["cast"].str.split("|").explode()
top_cast=count_cast.value_counts()
print(top_cast.head(1))