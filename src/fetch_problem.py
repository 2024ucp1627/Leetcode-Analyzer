import requests
import pandas as pd

url = "https://leetcode.com/api/problems/all/"

response = requests.get(url)
data = response.json()

problems = data["stat_status_pairs"]

problem_list = []

for p in problems:
    problem_list.append({
        "title": p["stat"]["question__title"],
        "difficulty": p["difficulty"]["level"],
        "acceptance": p["stat"]["total_acs"] / max(p["stat"]["total_submitted"],1)
    })

df = pd.DataFrame(problem_list)

print(df.head(20))


df.to_csv("data/problems.csv", index=False)