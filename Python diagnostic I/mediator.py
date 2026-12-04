import pandas as pd

df = pd.DataFrame({
    "entity": ["LINE", "ARC", "CIRCLE", "LINE"],
    "lenght": [5.0, 3.2, None, 7.5],
    "angle": [90, 45, None, 0],
    "class": ["wall", "other", "other", "wall"]
})

# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.info())
# print(df.describe())
# print(df.isna().sum())
# print(df["class"].value_counts())