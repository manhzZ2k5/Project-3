import pandas as pd
from bai1 import df
count_genres=df["genres"].str.split("|").explode()
print(count_genres.value_counts())