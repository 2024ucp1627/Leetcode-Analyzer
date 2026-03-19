import requests
import time
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from collections import Counter

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="KINETIC ARCHIVE | LeetCode Analyzer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─────────────────────────────────────────────
#  CUSTOM CSS — KINETIC ARCHIVE THEME
# ─────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700;900&family=Inter:wght@300;400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap');

.material-symbols-outlined {
  font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
  font-family: 'Material Symbols Outlined';
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #131313;
    color: #e5e2e1;
}
.stApp { background: #131313; }

#MainMenu, footer, header { visibility: hidden; }
[data-testid="collapsedControl"] { display: none !important; }
section[data-testid="stSidebar"] { display: none !important; }
.block-container { padding: 2rem 2rem 0 2rem !important; max-width: 100% !important; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0e0e0e !important;
    border-right: 1px solid rgba(78,70,53,0.15) !important;
}
[data-testid="stSidebar"] > div { padding: 0 !important; }

.sidebar-brand {
    padding: 24px;
    border-bottom: 1px solid rgba(78,70,53,0.1);
    margin-bottom: 8px;
}
.sidebar-brand-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #f0c040;
    letter-spacing: 0.05em;
}
.sidebar-brand-sub {
    font-size: 0.6rem;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    color: rgba(210,197,174,0.4);
    margin-top: 4px;
}
.nav-active {
    background: linear-gradient(to right, rgba(240,192,64,0.1), transparent);
    color: #f0c040 !important;
    border-left: 3px solid #f0c040;
    padding: 12px 24px;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
}
.nav-inactive {
    color: rgba(229,226,225,0.35);
    padding: 12px 24px;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
}
.sync-btn-wrap { padding: 24px; }
.sync-btn {
    width: 100%;
    padding: 12px;
    background: linear-gradient(to right, #f0c040, #ffb784);
    color: #301400;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    text-align: center;
    border-radius: 8px;
}

/* Input & Button */
.stTextInput > div > div > input {
    background: #0e0e0e !important;
    border: 1px solid rgba(78,70,53,0.4) !important;
    border-radius: 12px !important;
    color: #e5e2e1 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: rgba(240,192,64,0.6) !important;
    box-shadow: 0 0 0 1px rgba(240,192,64,0.3) !important;
}
.stTextInput label { display: none !important; }
.stButton > button {
    background: #f0c040 !important;
    color: #301400 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    border: none !important;
    border-radius: 8px !important;
    width: 100% !important;
}
.stButton > button:hover {
    filter: brightness(1.1) !important;
}

/* Metric cards */
.metric-card {
    background: #1c1b1b;
    border-radius: 12px;
    padding: 24px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 20px rgba(240,192,64,0.04);
    height: 100%;
}
.metric-label {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.6rem;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    color: rgba(210,197,174,0.55);
    margin-bottom: 10px;
}
.metric-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.8rem;
    font-weight: 900;
    line-height: 1;
}
.metric-sub {
    font-size: 0.7rem;
    color: rgba(210,197,174,0.4);
    margin-top: 14px;
}

/* Pills */
.pill-section {
    background: #1c1b1b;
    border: 1px solid rgba(78,70,53,0.12);
    border-radius: 12px;
    padding: 24px;
    height: 100%;
}
.pill-section-header {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    color: #e5e2e1;
    padding-bottom: 14px;
    border-bottom: 1px solid rgba(78,70,53,0.12);
    margin-bottom: 20px;
}
.pill-group-label {
    font-size: 0.6rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    font-weight: 700;
    margin-bottom: 10px;
    font-family: 'Space Grotesk', sans-serif;
}
.pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 9999px;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.6rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin: 3px;
}
.pill-s { background:rgba(147,249,144,0.1); color:#93f990; border:1px solid rgba(147,249,144,0.2); }
.pill-m { background:rgba(240,192,64,0.1);  color:#f0c040;  border:1px solid rgba(240,192,64,0.2); }
.pill-w { background:rgba(255,180,171,0.1); color:#ffb4ab; border:1px solid rgba(255,180,171,0.2); }

/* Rec cards */
.rec-card {
    background: #1c1b1b;
    border: 1px solid rgba(78,70,53,0.12);
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 16px;
}
.rec-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1rem;
    font-weight: 700;
    color: #e5e2e1;
    margin-bottom: 6px;
}
.rec-status {
    font-size: 0.6rem;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    font-weight: 700;
    margin-bottom: 18px;
    font-family: 'Space Grotesk', sans-serif;
}
.prob-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 11px 14px;
    border-radius: 8px;
    background: rgba(42,42,42,0.5);
    border: 1px solid rgba(78,70,53,0.06);
    margin-bottom: 8px;
    text-decoration: none !important;
}
.prob-row:hover { background: rgba(53,53,52,0.9); }
.prob-title { font-size: 0.85rem; font-weight: 500; color: #e5e2e1; }
.badge {
    padding: 2px 8px;
    border-radius: 4px;
    font-size: 0.58rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    font-family: 'Space Grotesk', sans-serif;
    white-space: nowrap;
}
.be { background:rgba(147,249,144,0.1); color:#93f990; }
.bm { background:rgba(240,192,64,0.1);  color:#f0c040; }
.bh { background:rgba(255,180,171,0.1); color:#ffb4ab; }

/* Progress bar */
.stProgress > div > div > div {
    background: linear-gradient(to right, #f0c040, #ffb784) !important;
    border-radius: 9999px !important;
}
.stProgress > div > div {
    background: #2a2a2a !important;
    border-radius: 9999px !important;
    height: 6px !important;
}

/* Footer */
.footer-bar {
    background: #0e0e0e;
    border-top: 1px solid rgba(78,70,53,0.1);
    padding: 16px 32px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 48px;
}
.footer-tip {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.6rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: rgba(210,197,174,0.35);
}
.footer-ver {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.6rem;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: rgba(210,197,174,0.18);
}

::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #0e0e0e; }
::-webkit-scrollbar-thumb { background: #4e4635; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  RECOMMENDATIONS DATA
# ─────────────────────────────────────────────

RECOMMENDATIONS = {
    "Array": [
        ("Two Sum", "Easy", "two-sum"),
        ("Best Time to Buy and Sell Stock", "Easy", "best-time-to-buy-and-sell-stock"),
        ("Product of Array Except Self", "Medium", "product-of-array-except-self"),
        ("Maximum Subarray", "Medium", "maximum-subarray"),
        ("3Sum", "Medium", "3sum"),
    ],
    "Hash Table": [
        ("Two Sum", "Easy", "two-sum"),
        ("Group Anagrams", "Medium", "group-anagrams"),
        ("Top K Frequent Elements", "Medium", "top-k-frequent-elements"),
        ("Longest Consecutive Sequence", "Medium", "longest-consecutive-sequence"),
    ],
    "String": [
        ("Valid Anagram", "Easy", "valid-anagram"),
        ("Longest Substring Without Repeating Characters", "Medium", "longest-substring-without-repeating-characters"),
        ("Minimum Window Substring", "Hard", "minimum-window-substring"),
        ("Palindromic Substrings", "Medium", "palindromic-substrings"),
    ],
    "Dynamic Programming": [
        ("Climbing Stairs", "Easy", "climbing-stairs"),
        ("Coin Change", "Medium", "coin-change"),
        ("Longest Increasing Subsequence", "Medium", "longest-increasing-subsequence"),
        ("Word Break", "Medium", "word-break"),
        ("Partition Equal Subset Sum", "Medium", "partition-equal-subset-sum"),
    ],
    "Graph": [
        ("Number of Islands", "Medium", "number-of-islands"),
        ("Clone Graph", "Medium", "clone-graph"),
        ("Course Schedule", "Medium", "course-schedule"),
        ("Pacific Atlantic Water Flow", "Medium", "pacific-atlantic-water-flow"),
        ("Number of Connected Components", "Medium", "number-of-connected-components-in-an-undirected-graph"),
    ],
    "Tree": [
        ("Invert Binary Tree", "Easy", "invert-binary-tree"),
        ("Maximum Depth of Binary Tree", "Easy", "maximum-depth-of-binary-tree"),
        ("Binary Tree Level Order Traversal", "Medium", "binary-tree-level-order-traversal"),
        ("Validate Binary Search Tree", "Medium", "validate-binary-search-tree"),
        ("Serialize and Deserialize Binary Tree", "Hard", "serialize-and-deserialize-binary-tree"),
    ],
    "Binary Search": [
        ("Binary Search", "Easy", "binary-search"),
        ("Find Minimum in Rotated Sorted Array", "Medium", "find-minimum-in-rotated-sorted-array"),
        ("Search in Rotated Sorted Array", "Medium", "search-in-rotated-sorted-array"),
        ("Koko Eating Bananas", "Medium", "koko-eating-bananas"),
    ],
    "Sliding Window": [
        ("Best Time to Buy and Sell Stock", "Easy", "best-time-to-buy-and-sell-stock"),
        ("Longest Substring Without Repeating Characters", "Medium", "longest-substring-without-repeating-characters"),
        ("Permutation in String", "Medium", "permutation-in-string"),
        ("Minimum Window Substring", "Hard", "minimum-window-substring"),
    ],
    "Stack": [
        ("Valid Parentheses", "Easy", "valid-parentheses"),
        ("Min Stack", "Medium", "min-stack"),
        ("Daily Temperatures", "Medium", "daily-temperatures"),
        ("Largest Rectangle in Histogram", "Hard", "largest-rectangle-in-histogram"),
    ],
    "Heap": [
        ("Kth Largest Element in Array", "Medium", "kth-largest-element-in-an-array"),
        ("Top K Frequent Elements", "Medium", "top-k-frequent-elements"),
        ("Find Median from Data Stream", "Hard", "find-median-from-data-stream"),
        ("Task Scheduler", "Medium", "task-scheduler"),
    ],
    "Linked List": [
        ("Reverse Linked List", "Easy", "reverse-linked-list"),
        ("Merge Two Sorted Lists", "Easy", "merge-two-sorted-lists"),
        ("Linked List Cycle", "Easy", "linked-list-cycle"),
        ("Remove Nth Node From End of List", "Medium", "remove-nth-node-from-end-of-list"),
        ("LRU Cache", "Medium", "lru-cache"),
    ],
    "Backtracking": [
        ("Subsets", "Medium", "subsets"),
        ("Permutations", "Medium", "permutations"),
        ("Combination Sum", "Medium", "combination-sum"),
        ("Word Search", "Medium", "word-search"),
        ("N-Queens", "Hard", "n-queens"),
    ],
    "Trie": [
        ("Implement Trie", "Medium", "implement-trie-prefix-tree"),
        ("Design Add and Search Words", "Medium", "design-add-and-search-words-data-structure"),
        ("Word Search II", "Hard", "word-search-ii"),
    ],
    "Bit Manipulation": [
        ("Number of 1 Bits", "Easy", "number-of-1-bits"),
        ("Counting Bits", "Easy", "counting-bits"),
        ("Missing Number", "Easy", "missing-number"),
        ("Sum of Two Integers", "Medium", "sum-of-two-integers"),
    ],
}

# ─────────────────────────────────────────────
#  API FUNCTIONS
# ─────────────────────────────────────────────

LEETCODE_URL = "https://leetcode.com/graphql"

def fetch_solved_titles(username):
    query = """
    query getRecentSubmissions($username: String!) {
      recentSubmissionList(username: $username) {
        title
        statusDisplay
      }
    }
    """
    response = requests.post(LEETCODE_URL,
        json={"query": query, "variables": {"username": username}})
    data = response.json()
    submissions = data["data"]["recentSubmissionList"]
    solved = set()
    for s in submissions:
        if s["statusDisplay"] == "Accepted":
            solved.add(s["title"])
    return solved


def title_to_slug(title):
    return title.lower().replace(" ", "-")


def fetch_tags_for_problem(slug):
    query = """
    query getQuestionTags($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        topicTags { name }
      }
    }
    """
    response = requests.post(LEETCODE_URL,
        json={"query": query, "variables": {"titleSlug": slug}})
    data = response.json()
    question = data.get("data", {}).get("question")
    if not question:
        return []
    return [tag["name"] for tag in question["topicTags"]]


def fetch_all_tags(solved_titles, progress_bar, status_text):
    all_tags = []
    total = len(solved_titles)
    for i, title in enumerate(solved_titles):
        tags = fetch_tags_for_problem(title_to_slug(title))
        all_tags.extend(tags)
        progress_bar.progress((i + 1) / total)
        status_text.markdown(
            f'<p style="color:rgba(210,197,174,0.5); font-size:0.75rem; font-family:Inter; margin:4px 0;">🔍 {title}</p>',
            unsafe_allow_html=True)
        time.sleep(0.3)
    return Counter(all_tags)


def get_recommendations(tag_counts, solved_titles):
    weak = [(t, tag_counts.get(t, 0)) for t in RECOMMENDATIONS if tag_counts.get(t, 0) <= 1]
    weak.sort(key=lambda x: x[1])
    recs = {}
    for topic, count in weak[:6]:
        unsolved = [(t, d, s) for t, d, s in RECOMMENDATIONS[topic] if t not in solved_titles]
        recs[topic] = {"solved_count": count, "problems": unsolved[:3]}
    return recs


def build_chart(tag_counts, username):
    topics = [i[0] for i in tag_counts.most_common()]
    counts = [i[1] for i in tag_counts.most_common()]
    colors = ["#93f990" if c >= 5 else "#f0c040" if c >= 2 else "#ffb4ab" for c in counts]
    max_c  = max(counts) if counts else 1

    fig, ax = plt.subplots(figsize=(10, max(4, len(topics) * 0.5)))
    fig.patch.set_facecolor("#201f1f")
    ax.set_facecolor("#201f1f")

    bars = ax.barh(topics, counts, color=colors, height=0.55)
    for bar, count in zip(bars, counts):
        ax.text(bar.get_width() + max_c * 0.015,
                bar.get_y() + bar.get_height() / 2,
                str(count), va='center', fontsize=9,
                fontweight='bold', color='#9a907b',
                fontfamily='monospace')

    ax.set_xlabel("Problems Solved", fontsize=9, color="#6a6050", labelpad=10)
    ax.invert_yaxis()
    ax.tick_params(colors='#6a6050', labelsize=9)
    for spine in ax.spines.values():
        spine.set_color("#2a2520")

    legend_items = [
        mpatches.Patch(color="#93f990", label="Expert (5+)"),
        mpatches.Patch(color="#f0c040", label="Intermediate (2–4)"),
        mpatches.Patch(color="#ffb4ab", label="Novice (1)"),
    ]
    ax.legend(handles=legend_items, loc="lower right", fontsize=8,
              facecolor="#201f1f", labelcolor="#9a907b",
              framealpha=1, edgecolor="#2a2520")
    plt.tight_layout()
    return fig





# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────

st.markdown("""
<div style="background:#131313; border-bottom:1px solid rgba(78,70,53,0.15);
     padding:12px 0 12px 0; margin-bottom:28px; margin-top:-2rem;
     margin-left:-2rem; margin-right:-2rem; padding-left:2rem; padding-right:2rem;
     display:flex; justify-content:space-between; align-items:center;">
    <div style="font-family:'Space Grotesk',sans-serif; font-size:1.2rem;
         font-weight:900; color:#f0c040; text-transform:uppercase; letter-spacing:-0.02em;">
        KINETIC ARCHIVE
    </div>
    <div style="font-family:'Space Grotesk',sans-serif; font-size:0.6rem;
         text-transform:uppercase; letter-spacing:0.2em; color:rgba(210,197,174,0.3);">
        LeetCode Progress Analyzer
    </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SEARCH ROW
# ─────────────────────────────────────────────

col_in, col_btn = st.columns([5, 1])
with col_in:
    username = st.text_input("u", placeholder="Enter LeetCode Username...", label_visibility="collapsed")
with col_btn:
    analyze = st.button("ANALYZE")

st.markdown("""
<div style="background:#1a1500; border:1px solid rgba(240,192,64,0.18); border-radius:8px;
     padding:10px 16px; margin:12px 0 28px 0; font-family:'Space Grotesk',sans-serif;
     font-size:0.65rem; text-transform:uppercase; letter-spacing:0.1em;
     color:rgba(240,192,64,0.6);">
    ⚠ &nbsp; Note: LeetCode's public API returns only your last 20 submissions.
    Solve problems regularly and re-analyze for best accuracy.
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  ANALYSIS
# ─────────────────────────────────────────────

if analyze and username:

    with st.spinner(""):
        try:
            solved_titles = fetch_solved_titles(username)
        except Exception:
            st.error("❌ Could not fetch data. Check the username and try again.")
            st.stop()

    if not solved_titles:
        st.error("❌ No solved problems found. Make sure your LeetCode profile is public.")
        st.stop()

    st.markdown('<p style="font-family:Space Grotesk; font-size:0.7rem; text-transform:uppercase; letter-spacing:0.15em; color:rgba(210,197,174,0.5); margin-bottom:6px;">Scanning submission history...</p>', unsafe_allow_html=True)
    progress_bar = st.progress(0)
    status_text  = st.empty()
    tag_counts   = fetch_all_tags(solved_titles, progress_bar, status_text)
    status_text.empty()
    progress_bar.empty()

    total_solved = len(solved_titles)
    topics_count = len(tag_counts)
    strong_count = sum(1 for c in tag_counts.values() if c >= 5)
    weak_count   = sum(1 for c in tag_counts.values() if c == 1)

    # ── METRIC CARDS ──
    c1, c2, c3, c4 = st.columns(4)
    for col, label, value, color, sub in [
        (c1, "Total Analyzed",  str(total_solved).zfill(3), "#f0c040", "From recent submissions"),
        (c2, "Topics Covered",  str(topics_count).zfill(2), "#93f990", "Unique tags found"),
        (c3, "Strong Topics",   str(strong_count).zfill(2), "#93f990", "Accuracy &gt; 85%"),
        (c4, "Weak Topics",     str(weak_count).zfill(2),   "#ffb4ab", "Needs immediate focus"),
    ]:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value" style="color:{color}">{value}</div>
                <div class="metric-sub">{sub}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)

    # ── CHART + PILLS ROW ──
    chart_col, pills_col = st.columns([8, 4])

    with chart_col:
        st.markdown("""
        <div style="background:#201f1f; border-radius:12px; padding:28px;">
        <div style="font-family:'Space Grotesk',sans-serif; font-size:0.8rem; font-weight:700;
             text-transform:uppercase; letter-spacing:0.08em; margin-bottom:16px;">
             Topic Strength Distribution</div>
        <div style="display:flex; gap:20px; margin-bottom:20px;">
            <span style="font-size:0.6rem; font-family:'Space Grotesk'; text-transform:uppercase;
                  letter-spacing:0.1em; color:rgba(210,197,174,0.6); display:flex; align-items:center; gap:6px;">
                <span style="width:7px;height:7px;border-radius:50%;background:#93f990;display:inline-block;"></span> Expert
            </span>
            <span style="font-size:0.6rem; font-family:'Space Grotesk'; text-transform:uppercase;
                  letter-spacing:0.1em; color:rgba(210,197,174,0.6); display:flex; align-items:center; gap:6px;">
                <span style="width:7px;height:7px;border-radius:50%;background:#f0c040;display:inline-block;"></span> Intermediate
            </span>
            <span style="font-size:0.6rem; font-family:'Space Grotesk'; text-transform:uppercase;
                  letter-spacing:0.1em; color:rgba(210,197,174,0.6); display:flex; align-items:center; gap:6px;">
                <span style="width:7px;height:7px;border-radius:50%;background:#ffb4ab;display:inline-block;"></span> Novice
            </span>
        </div>
        """, unsafe_allow_html=True)
        fig = build_chart(tag_counts, username)
        st.pyplot(fig)
        st.markdown("</div>", unsafe_allow_html=True)

    with pills_col:
        strong_tags = [t for t, c in tag_counts.most_common() if c >= 5]
        medium_tags = [t for t, c in tag_counts.most_common() if 2 <= c <= 4]
        weak_tags   = [t for t, c in tag_counts.most_common() if c == 1]

        sp = "".join([f'<span class="pill pill-s">{t}</span>' for t in strong_tags]) or '<span style="color:rgba(210,197,174,0.25);font-size:0.75rem;">None yet</span>'
        mp = "".join([f'<span class="pill pill-m">{t}</span>' for t in medium_tags]) or '<span style="color:rgba(210,197,174,0.25);font-size:0.75rem;">None yet</span>'
        wp = "".join([f'<span class="pill pill-w">{t}</span>' for t in weak_tags])   or '<span style="color:rgba(210,197,174,0.25);font-size:0.75rem;">Well rounded!</span>'

        st.markdown(f"""
        <div class="pill-section">
            <div class="pill-section-header">Proficiency Matrix</div>
            <div style="margin-bottom:20px;">
                <div class="pill-group-label" style="color:#93f990;">✦ Strong &amp; Stable</div>
                <div style="line-height:2.2;">{sp}</div>
            </div>
            <div style="margin-bottom:20px;">
                <div class="pill-group-label" style="color:#f0c040;">◈ Progressing</div>
                <div style="line-height:2.2;">{mp}</div>
            </div>
            <div>
                <div class="pill-group-label" style="color:#ffb4ab;">⚠ Vulnerability Detected</div>
                <div style="line-height:2.2;">{wp}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div style='height:36px'></div>", unsafe_allow_html=True)

    # ── RECOMMENDATIONS ──
    st.markdown("""
    <div style="display:flex; align-items:center; gap:10px; margin-bottom:20px;">
        <span style="color:#f0c040; font-size:1.1rem;">🧠</span>
        <span style="font-family:'Space Grotesk',sans-serif; font-size:0.95rem; font-weight:700;
              text-transform:uppercase; letter-spacing:0.06em; color:#e5e2e1;">
            Personalized Training Path
        </span>
    </div>
    """, unsafe_allow_html=True)

    recommendations = get_recommendations(tag_counts, solved_titles)

    diff_emoji = {"Easy": "🟢", "Medium": "🟡", "Hard": "🔴"}
    diff_color = {"Easy": "#93f990", "Medium": "#f0c040", "Hard": "#ffb4ab"}

    rc1, rc2 = st.columns(2)
    cols = [rc1, rc2]

    for i, (topic, info) in enumerate(recommendations.items()):
        count = info["solved_count"]
        probs = info["problems"]

        with cols[i % 2]:
            # Card header via markdown (no <a> tags — safe)
            if count == 0:
                status_md = "🔴 CRITICAL — NEVER ATTEMPTED"
                status_color = "#ffb4ab"
            else:
                status_md = f"🟡 IN PROGRESS — {count} SOLVED"
                status_color = "#f0c040"

            st.markdown(f"""
            <div style="background:#1c1b1b; border:1px solid rgba(78,70,53,0.15);
                 border-radius:12px; padding:20px 22px; margin-bottom:16px;">
                <div style="font-family:'Space Grotesk',sans-serif; font-size:1rem;
                     font-weight:700; color:#e5e2e1; margin-bottom:6px;">{topic}</div>
                <div style="font-family:'Space Grotesk',sans-serif; font-size:0.6rem;
                     text-transform:uppercase; letter-spacing:0.12em; font-weight:700;
                     color:{status_color}; margin-bottom:16px;">{status_md}</div>
            """, unsafe_allow_html=True)

            # Each problem as a native st.markdown link row
            for title, diff, slug in probs:
                link = f"https://leetcode.com/problems/{slug}/"
                emoji = diff_emoji[diff]
                color = diff_color[diff]
                # Use native markdown for the link — always renders correctly
                col_a, col_b = st.columns([5, 1])
                with col_a:
                    st.markdown(
                        f'<div style="background:rgba(42,42,42,0.6); border:1px solid rgba(78,70,53,0.08); '
                        f'border-radius:8px; padding:10px 14px; margin-bottom:6px; font-size:0.85rem; '
                        f'font-weight:500; color:#e5e2e1;">'
                        f'<a href="{link}" target="_blank" style="color:#e5e2e1; text-decoration:none;">'
                        f'{emoji} {title}</a></div>',
                        unsafe_allow_html=True
                    )
                with col_b:
                    st.markdown(
                        f'<div style="background:rgba(42,42,42,0.6); border:1px solid rgba(78,70,53,0.08); '
                        f'border-radius:8px; padding:10px 6px; margin-bottom:6px; text-align:center; '
                        f'font-size:0.6rem; font-weight:700; font-family:Space Grotesk; '
                        f'text-transform:uppercase; color:{color};">{diff}</div>',
                        unsafe_allow_html=True
                    )

            st.markdown("</div>", unsafe_allow_html=True)

elif analyze and not username:
    st.warning("Please enter a LeetCode username first!")


# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────

st.markdown("""
<div class="footer-bar">
    <div class="footer-tip">
        💡 &nbsp; Start with Easy
        <span style="color:#f0c040; margin:0 6px;">→</span>
        build momentum
        <span style="color:#f0c040; margin:0 6px;">→</span>
        tackle Medium
        <span style="color:#f0c040; margin:0 6px;">→</span>
        aim for Hard
    </div>
    <div class="footer-ver">KINETIC ARCHIVE v2.4.0-STABLE</div>
</div>
""", unsafe_allow_html=True)
