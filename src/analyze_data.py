import pandas as pd

df = pd.read_csv("data/problems.csv")

print("Shape:", df.shape)

print("\nFirst rows:")
print(df.head())

df["difficulty"] = df["difficulty"].map({
    1: "Easy",
    2: "Medium",
    3: "Hard"
})

print("\nDifficulty distribution:")
print(df["difficulty"].value_counts())

print("\nTop 10 easiest problems:")
print(df.sort_values(by="acceptance", ascending=False).head(10))

print("\nHardest problems:")
print(df.sort_values(by="acceptance").head(10))

easy_problems = df[df["difficulty"] == "Easy"]
print("\nTotal Easy Problems:", len(easy_problems))

recommended = easy_problems.sort_values(by="acceptance", ascending=False).head(10)
print("\nRecommended Easy Problems:")
print(recommended["title"])

print("\nAcceptance statistics:")
print(df["acceptance"].describe())