import requests

username = input("Enter LeetCode username: ")

url = "https://leetcode.com/graphql"

query = """
query getRecentSubmissions($username: String!) {
  recentSubmissionList(username: $username) {
    title
    statusDisplay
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

submissions = data["data"]["recentSubmissionList"]

solved = []

for s in submissions:
    if s["statusDisplay"] == "Accepted":
        solved.append(s["title"])

print("\nSolved problems:", len(solved))

print("\nSolved problem titles:")
for title in solved:
    print(title)