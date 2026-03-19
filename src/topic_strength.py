import requests
import time
import matplotlib.pyplot as plt
from collections import Counter
 
# ─────────────────────────────────────────────
#  STEP 1 + 2: Fetch solved titles & topic tags
#  (Combined from our previous scripts)
# ─────────────────────────────────────────────
 
username = input("Enter LeetCode username: ")
 
url = "https://leetcode.com/graphql"
 
# Fetch recent accepted submissions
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
 
# Collect unique solved titles
solved_titles = set()
for s in submissions:
    if s["statusDisplay"] == "Accepted":
        solved_titles.add(s["title"])
 
print(f"\n✅ Found {len(solved_titles)} unique solved problems\n")
 
# ─────────────────────────────────────────────
#  Title → Slug converter
# ─────────────────────────────────────────────
 
def title_to_slug(title):
    slug = title.lower()
    slug = slug.replace(" ", "-")
    return slug
 
# ─────────────────────────────────────────────
#  Fetch topic tags for each problem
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
    response = requests.post(
        url,
        json={
            "query": tags_query,
            "variables": {"titleSlug": slug}
        }
    )
    data = response.json()
    question = data.get("data", {}).get("question")
    if not question:
        return []
    return [tag["name"] for tag in question["topicTags"]]
 
# Loop through all solved problems and collect tags
all_tags = []
 
print("🔍 Fetching topic tags...\n")
 
for title in solved_titles:
    slug = title_to_slug(title)
    tags = fetch_tags_for_problem(slug)
    all_tags.extend(tags)
    print(f"  {title} → {tags}")
    time.sleep(0.5)  # avoid rate limiting
 
# Count tag frequency
tag_counts = Counter(all_tags)
 
 
# ─────────────────────────────────────────────
#  STEP 3: Plot the Topic Strength Bar Chart
# ─────────────────────────────────────────────
 
# Sort topics by count (highest first)
topics = [item[0] for item in tag_counts.most_common()]   # ["Array", "DP", ...]
counts = [item[1] for item in tag_counts.most_common()]   # [8, 5, 3, ...]
 
# ── Color coding logic ──
# Green  = Strong  (5+ problems)
# Yellow = Medium  (2–4 problems)
# Red    = Weak    (1 problem)
 
def get_color(count):
    if count >= 5:
        return "#2ecc71"   # green
    elif count >= 2:
        return "#f39c12"   # yellow/orange
    else:
        return "#e74c3c"   # red
 
colors = [get_color(c) for c in counts]
 
# ── Build the figure ──
fig, ax = plt.subplots(figsize=(12, 6))  # figsize = (width, height) in inches
 
bars = ax.barh(topics, counts, color=colors)  # barh = horizontal bar chart
 
# Add count numbers at the end of each bar
for bar, count in zip(bars, counts):
    ax.text(
        bar.get_width() + 0.1,       # x position (just after the bar)
        bar.get_y() + bar.get_height() / 2,  # y position (center of bar)
        str(count),                  # the text to show
        va='center',                 # vertical alignment
        fontsize=10,
        fontweight='bold'
    )
 
# ── Labels and styling ──
ax.set_xlabel("Problems Solved", fontsize=12)
ax.set_title(f"📊 LeetCode Topic Strength — @{username}", fontsize=14, fontweight='bold')
ax.invert_yaxis()  # show highest count at the top
 
# ── Custom legend ──
from matplotlib.patches import Patch
legend_items = [
    Patch(color="#2ecc71", label="Strong (5+ problems)"),
    Patch(color="#f39c12", label="Medium (2–4 problems)"),
    Patch(color="#e74c3c", label="Weak (1 problem)"),
]
ax.legend(handles=legend_items, loc="lower right", fontsize=10)
 
# Remove top and right border (cleaner look)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
 
plt.tight_layout()  # auto-adjust spacing so nothing gets cut off
plt.show()          # pop up the window
 
 
# ─────────────────────────────────────────────
#  STEP 3b: Print Strong / Weak Summary below
# ─────────────────────────────────────────────
 
print("\n" + "=" * 50)
print(f"📊 TOPIC ANALYSIS FOR @{username}")
print("=" * 50)
 
print("\n💪 STRONG TOPICS (5+ problems):")
strong = [(t, c) for t, c in tag_counts.most_common() if c >= 5]
if strong:
    for tag, count in strong:
        print(f"   ✅ {tag:<25} {count} problems")
else:
    print("   None yet — keep solving!")
 
print("\n📈 MEDIUM TOPICS (2–4 problems):")
medium = [(t, c) for t, c in tag_counts.most_common() if 2 <= c <= 4]
if medium:
    for tag, count in medium:
        print(f"   🟡 {tag:<25} {count} problems")
else:
    print("   None yet.")
 
print("\n⚠️  WEAK TOPICS (1 problem):")
weak = [(t, c) for t, c in tag_counts.most_common() if c == 1]
if weak:
    for tag, count in weak:
        print(f"   🔴 {tag:<25} {count} problem")
else:
    print("   None — you're well-rounded!")
 
print("\n" + "=" * 50)
print("💡 TIP: Focus on your RED topics to become well-rounded!")
print("=" * 50)
 