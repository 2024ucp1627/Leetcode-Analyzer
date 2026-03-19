import pandas as pd

df = pd.read_csv("data/problems.csv")

print(df.head(10))

print("\nTotal problems:", len(df))
print("Columns:", df.columns)
print(df.shape)