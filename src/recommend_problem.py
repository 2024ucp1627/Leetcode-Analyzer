import pandas as pd
import requests

# --------------------------
# Load dataset
# --------------------------
df = pd.read_csv("data/problems.csv")

df["difficulty"] = df["difficulty"].map({
    1: "Easy",
    2: "Medium",
    3: "Hard"
})

# --------------------------
# Username
# --------------------------
username = input("Enter LeetCode username: ")

# --------------------------
# GraphQL endpoint
# --------------------------
url = "https://leetcode.com/graphql"

query = """
query getSolvedProblems($username: String!) {
  matchedUser(username: $username) {
    submitStatsGlobal {
      acSubmissionNum {
        difficulty
        count
      }
    }
    userProfileUserQuestionProgressV2 {
      numAcceptedQuestions {
        count
        difficulty
      }
    }
  }
}
"""

variables = {"username": username}

response = requests.post(
    url,
    json={
        "query": query,
        "variables": variables
    }
)

data = response.json()

stats = data["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]

total_solved = stats[0]["count"]

print("\nTotal solved problems:", total_solved)

# --------------------------
# Recommend problems
# --------------------------
recommended = df.sort_values(
    by="acceptance",
    ascending=False
).head(10)

print("\nRecommended problems:\n")

for title in recommended["title"]:
    print(title)