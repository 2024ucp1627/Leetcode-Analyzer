import requests
import time
import matplotlib.pyplot as plt
from collections import Counter

# ─────────────────────────────────────────────
#  STEP 1 + 2: Fetch solved titles & topic tags
# ─────────────────────────────────────────────

username = input("Enter LeetCode username: ")

url = "https://leetcode.com/graphql"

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

solved_titles = set()
for s in submissions:
    if s["statusDisplay"] == "Accepted":
        solved_titles.add(s["title"])

print(f"\n✅ Found {len(solved_titles)} unique solved problems\n")


def title_to_slug(title):
    slug = title.lower()
    slug = slug.replace(" ", "-")
    return slug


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


all_tags = []
print("🔍 Fetching topic tags...\n")

for title in solved_titles:
    slug = title_to_slug(title)
    tags = fetch_tags_for_problem(slug)
    all_tags.extend(tags)
    print(f"  {title} → {tags}")
    time.sleep(0.5)

tag_counts = Counter(all_tags)


# ─────────────────────────────────────────────
#  STEP 4: Smart Recommendations
#
#  We have a handpicked dictionary of must-do
#  problems for every common LeetCode topic.
#  For each weak topic, we recommend problems
#  the user hasn't solved yet.
# ─────────────────────────────────────────────

# Dictionary: topic → list of (problem title, difficulty, leetcode slug)
RECOMMENDATIONS = {
    "Array": [
        ("Two Sum",                          "Easy",   "two-sum"),
        ("Best Time to Buy and Sell Stock",  "Easy",   "best-time-to-buy-and-sell-stock"),
        ("Product of Array Except Self",     "Medium", "product-of-array-except-self"),
        ("Maximum Subarray",                 "Medium", "maximum-subarray"),
        ("3Sum",                             "Medium", "3sum"),
    ],
    "Hash Table": [
        ("Two Sum",                          "Easy",   "two-sum"),
        ("Group Anagrams",                   "Medium", "group-anagrams"),
        ("Top K Frequent Elements",          "Medium", "top-k-frequent-elements"),
        ("Longest Consecutive Sequence",     "Medium", "longest-consecutive-sequence"),
    ],
    "String": [
        ("Valid Anagram",                    "Easy",   "valid-anagram"),
        ("Longest Substring Without Repeating Characters", "Medium", "longest-substring-without-repeating-characters"),
        ("Minimum Window Substring",         "Hard",   "minimum-window-substring"),
        ("Palindromic Substrings",           "Medium", "palindromic-substrings"),
    ],
    "Dynamic Programming": [
        ("Climbing Stairs",                  "Easy",   "climbing-stairs"),
        ("Coin Change",                      "Medium", "coin-change"),
        ("Longest Increasing Subsequence",   "Medium", "longest-increasing-subsequence"),
        ("Word Break",                       "Medium", "word-break"),
        ("0-1 Knapsack",                     "Medium", "partition-equal-subset-sum"),
    ],
    "Graph": [
        ("Number of Islands",                "Medium", "number-of-islands"),
        ("Clone Graph",                      "Medium", "clone-graph"),
        ("Course Schedule",                  "Medium", "course-schedule"),
        ("Pacific Atlantic Water Flow",      "Medium", "pacific-atlantic-water-flow"),
        ("Number of Connected Components",   "Medium", "number-of-connected-components-in-an-undirected-graph"),
    ],
    "Tree": [
        ("Invert Binary Tree",               "Easy",   "invert-binary-tree"),
        ("Maximum Depth of Binary Tree",     "Easy",   "maximum-depth-of-binary-tree"),
        ("Binary Tree Level Order Traversal","Medium", "binary-tree-level-order-traversal"),
        ("Validate Binary Search Tree",      "Medium", "validate-binary-search-tree"),
        ("Serialize and Deserialize Binary Tree", "Hard", "serialize-and-deserialize-binary-tree"),
    ],
    "Binary Search": [
        ("Binary Search",                    "Easy",   "binary-search"),
        ("Find Minimum in Rotated Sorted Array", "Medium", "find-minimum-in-rotated-sorted-array"),
        ("Search in Rotated Sorted Array",   "Medium", "search-in-rotated-sorted-array"),
        ("Koko Eating Bananas",              "Medium", "koko-eating-bananas"),
    ],
    "Sliding Window": [
        ("Best Time to Buy and Sell Stock",  "Easy",   "best-time-to-buy-and-sell-stock"),
        ("Longest Substring Without Repeating Characters", "Medium", "longest-substring-without-repeating-characters"),
        ("Permutation in String",            "Medium", "permutation-in-string"),
        ("Minimum Window Substring",         "Hard",   "minimum-window-substring"),
    ],
    "Stack": [
        ("Valid Parentheses",                "Easy",   "valid-parentheses"),
        ("Min Stack",                        "Medium", "min-stack"),
        ("Daily Temperatures",              "Medium", "daily-temperatures"),
        ("Largest Rectangle in Histogram",   "Hard",   "largest-rectangle-in-histogram"),
    ],
    "Heap": [
        ("Kth Largest Element in Array",     "Medium", "kth-largest-element-in-an-array"),
        ("Top K Frequent Elements",          "Medium", "top-k-frequent-elements"),
        ("Find Median from Data Stream",     "Hard",   "find-median-from-data-stream"),
        ("Task Scheduler",                   "Medium", "task-scheduler"),
    ],
    "Linked List": [
        ("Reverse Linked List",              "Easy",   "reverse-linked-list"),
        ("Merge Two Sorted Lists",           "Easy",   "merge-two-sorted-lists"),
        ("Linked List Cycle",                "Easy",   "linked-list-cycle"),
        ("Remove Nth Node From End of List", "Medium", "remove-nth-node-from-end-of-list"),
        ("LRU Cache",                        "Medium", "lru-cache"),
    ],
    "Backtracking": [
        ("Subsets",                          "Medium", "subsets"),
        ("Permutations",                     "Medium", "permutations"),
        ("Combination Sum",                  "Medium", "combination-sum"),
        ("Word Search",                      "Medium", "word-search"),
        ("N-Queens",                         "Hard",   "n-queens"),
    ],
    "Trie": [
        ("Implement Trie",                   "Medium", "implement-trie-prefix-tree"),
        ("Design Add and Search Words",      "Medium", "design-add-and-search-words-data-structure"),
        ("Word Search II",                   "Hard",   "word-search-ii"),
    ],
    "Math": [
        ("Reverse Integer",                  "Medium", "reverse-integer"),
        ("Pow(x, n)",                        "Medium", "powx-n"),
        ("Happy Number",                     "Easy",   "happy-number"),
    ],
    "Bit Manipulation": [
        ("Number of 1 Bits",                 "Easy",   "number-of-1-bits"),
        ("Counting Bits",                    "Easy",   "counting-bits"),
        ("Missing Number",                   "Easy",   "missing-number"),
        ("Sum of Two Integers",              "Medium", "sum-of-two-integers"),
    ],
}

# Emoji + color for each difficulty
DIFFICULTY_STYLE = {
    "Easy":   "🟢",
    "Medium": "🟡",
    "Hard":   "🔴",
}


def get_recommendations(tag_counts, solved_titles, top_n_weak=5, problems_per_topic=3):
    """
    Finds weak topics and recommends unsolved problems for each.

    Parameters:
    - tag_counts       : Counter of how many problems solved per topic
    - solved_titles    : set of problem titles already solved
    - top_n_weak       : how many weak topics to recommend for
    - problems_per_topic: how many problems to suggest per topic
    """

    # Find weak topics = topics with only 1 problem solved OR topics we
    # haven't touched at all (present in RECOMMENDATIONS but not in tag_counts)
    weak_topics = []

    for topic in RECOMMENDATIONS:
        count = tag_counts.get(topic, 0)  # 0 if topic not in tag_counts
        if count <= 1:
            weak_topics.append((topic, count))

    # Sort: unsolved topics (0) first, then 1-problem topics
    weak_topics.sort(key=lambda x: x[1])

    # Pick top N weak topics
    weak_topics = weak_topics[:top_n_weak]

    # For each weak topic, find problems not yet solved
    recommendations = {}

    for topic, count in weak_topics:
        topic_problems = RECOMMENDATIONS[topic]
        unsolved = []

        for (title, difficulty, slug) in topic_problems:
            if title not in solved_titles:   # skip already solved problems
                unsolved.append((title, difficulty, slug))

        # Take only the first `problems_per_topic` suggestions
        recommendations[topic] = {
            "solved_count": count,
            "problems": unsolved[:problems_per_topic]
        }

    return recommendations


# ─────────────────────────────────────────────
#  Print Recommendations in terminal
# ─────────────────────────────────────────────

recommendations = get_recommendations(tag_counts, solved_titles)

print("\n" + "=" * 55)
print(f"🎯  SMART RECOMMENDATIONS FOR @{username}")
print("=" * 55)

for topic, info in recommendations.items():
    count = info["solved_count"]
    problems = info["problems"]

    if count == 0:
        status = "🔴 Never attempted"
    else:
        status = f"⚠️  Only {count} problem solved"

    print(f"\n📌 {topic}  ({status})")
    print(f"   Suggested problems:")

    for title, difficulty, slug in problems:
        emoji = DIFFICULTY_STYLE[difficulty]
        link = f"https://leetcode.com/problems/{slug}/"
        print(f"   {emoji} {title:<45} {difficulty}")
        print(f"      🔗 {link}")

print("\n" + "=" * 55)
print("💡 TIP: Start with 🟢 Easy problems to build confidence!")
print("        Then move to 🟡 Medium for interview prep.")
print("=" * 55)


# ─────────────────────────────────────────────
#  BONUS: Show the bar chart too (from Step 3)
# ─────────────────────────────────────────────

topics_list = [item[0] for item in tag_counts.most_common()]
counts_list  = [item[1] for item in tag_counts.most_common()]

def get_color(count):
    if count >= 5:
        return "#2ecc71"
    elif count >= 2:
        return "#f39c12"
    else:
        return "#e74c3c"

colors = [get_color(c) for c in counts_list]

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(topics_list, counts_list, color=colors)

for bar, count in zip(bars, counts_list):
    ax.text(
        bar.get_width() + 0.1,
        bar.get_y() + bar.get_height() / 2,
        str(count),
        va='center',
        fontsize=10,
        fontweight='bold'
    )

ax.set_xlabel("Problems Solved", fontsize=12)
ax.set_title(f"📊 LeetCode Topic Strength — @{username}", fontsize=14, fontweight='bold')
ax.invert_yaxis()

from matplotlib.patches import Patch
legend_items = [
    Patch(color="#2ecc71", label="Strong (5+ problems)"),
    Patch(color="#f39c12", label="Medium (2–4 problems)"),
    Patch(color="#e74c3c", label="Weak (1 problem)"),
]
ax.legend(handles=legend_items, loc="lower right", fontsize=10)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.show()