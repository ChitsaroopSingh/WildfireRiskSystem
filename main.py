import pandas as pd
data=pd.read_csv("data/forestfires.csv")
print(data.shape)
print(data.columns.tolist())
print(data.info())
print(data.describe())
print(data["area"].describe())
print((data["area"]==0).sum())