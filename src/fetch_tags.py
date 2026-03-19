import requests
import time
from collections import Counter
 
# ─────────────────────────────────────────────
#  STEP 1: Get solved problem titles
#  (Same logic as your fetch_solved_titles.py)
# ─────────────────────────────────────────────
 
username = input("Enter LeetCode username: ")
 
url = "https://leetcode.com/graphql"
 
# This query fetches recent accepted submissions
submissions_query = """
query getRecentSubmissions($username: String!) {
  recentSubmissionList(username: $username) {
    title
    statusDisplay
  }
}
"""
 
response = requests.post(
    url,
    json={
        "query": submissions_query,
        "variables": {"username": username}
    }
)
 
data = response.json()
submissions = data["data"]["recentSubmissionList"]
 
# Collect only accepted (solved) problem titles, remove duplicates using set()
solved_titles = set()   # set() automatically removes duplicates!
for s in submissions:
    if s["statusDisplay"] == "Accepted":
        solved_titles.add(s["title"])
 
print(f"\n✅ Found {len(solved_titles)} unique solved problems\n")
 
 
# ─────────────────────────────────────────────
#  STEP 2: Convert title → slug
#  e.g. "Two Sum" → "two-sum"
#       "Best Time to Buy and Sell Stock" → "best-time-to-buy-and-sell-stock"
# ─────────────────────────────────────────────
 
def title_to_slug(title):
    """
    Converts a problem title to its URL slug format.
    LeetCode uses slugs in URLs: leetcode.com/problems/two-sum/
    """
    slug = title.lower()           # lowercase everything
    slug = slug.replace(" ", "-")  # replace spaces with hyphens
    return slug
 
 
# ─────────────────────────────────────────────
#  STEP 3: Fetch topic tags for a single problem
#  using its slug
# ─────────────────────────────────────────────
 
tags_query = """
query getQuestionTags($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    topicTags {
      name
    }
  }
}
"""
 
def fetch_tags_for_problem(slug):
    """
    Given a problem slug like "two-sum",
    returns a list of topic tags like ["Array", "Hash Table"]
    """
    response = requests.post(
        url,
        json={
            "query": tags_query,
            "variables": {"titleSlug": slug}
        }
    )
 
    data = response.json()
 
    # Safety check: sometimes LeetCode returns null for a problem
    question = data.get("data", {}).get("question")
    if not question:
        return []  # return empty list if no data found
 
    # Extract just the tag names from the list of tag objects
    # data looks like: [{"name": "Array"}, {"name": "Hash Table"}]
    tags = [tag["name"] for tag in question["topicTags"]]
    return tags
 
 
# ─────────────────────────────────────────────
#  STEP 4: Loop through all solved problems
#  and collect their tags
# ─────────────────────────────────────────────
 
# This will store: { "Two Sum": ["Array", "Hash Table"], ... }
problem_tags = {}
 
# This will store all tags across all problems (with repeats)
# e.g. ["Array", "Array", "Hash Table", "Dynamic Programming", ...]
all_tags = []
 
print("🔍 Fetching topic tags for each problem...\n")
 
for title in solved_titles:
    slug = title_to_slug(title)
    tags = fetch_tags_for_problem(slug)
 
    problem_tags[title] = tags
    all_tags.extend(tags)  # extend adds all items of a list into another list
 
    print(f"  {title} → {tags}")
 
    # ⚠️ Important: wait 0.5 seconds between requests
    # so LeetCode doesn't block us for sending too many requests too fast
    time.sleep(0.5)
 
 
# ─────────────────────────────────────────────
#  STEP 5: Count how many times each tag appears
#  Counter is perfect for this!
# ─────────────────────────────────────────────
 
tag_counts = Counter(all_tags)
 
print("\n" + "="*50)
print("📊 TOPIC FREQUENCY (how many problems per topic)")
print("="*50)
 
# most_common() returns tags sorted from highest to lowest count
for tag, count in tag_counts.most_common():
    bar = "█" * count  # visual bar to see strength
    print(f"  {tag:<25} {count:>3}  {bar}")
 
 
# ─────────────────────────────────────────────
#  STEP 6: Identify strong and weak topics
# ─────────────────────────────────────────────
 
print("\n" + "="*50)
print("💪 STRONG TOPICS (solved 3+ problems)")
print("="*50)
for tag, count in tag_counts.most_common():
    if count >= 3:
        print(f"  ✅ {tag} ({count} problems)")
 
print("\n" + "="*50)
print("⚠️  WEAK TOPICS (solved only 1 problem)")
print("="*50)
for tag, count in tag_counts.most_common():
    if count == 1:
        print(f"  🔴 {tag} ({count} problem)")
 
print("\n✅ Done! This data will power our graphs and recommendations next.")
 