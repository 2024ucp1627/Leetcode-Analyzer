import requests

username = input("Enter LeetCode username: ")

url = "https://leetcode.com/graphql"

query = """
query getUserProfile($username: String!) {
  matchedUser(username: $username) {
    submitStats {
      acSubmissionNum {
        difficulty
        count
      }
    }
  }
}
"""

variables = {"username": username}

response = requests.post(url, json={
    "query": query,
    "variables": variables
})

data = response.json()

stats = data["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]

print("Solved problems:")
for s in stats:
    print(s["difficulty"], ":", s["count"])