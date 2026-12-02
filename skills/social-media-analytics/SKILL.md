---
name: social-media-analytics
description: Reads the user's own Instagram, TikTok, YouTube or LinkedIn numbers (exported CSVs, screenshots or pasted stats), finds which posts and formats actually work, and says what to make more of, what to stop, and what to test next. Focuses on shares, saves, watch time and follows, not vanity views. Use when the user says "social media analytics", "analyze my posts", "why isn't my Instagram growing", "what content works", "content performance", "Instagram insights" or "monthly content report".
---

# Social Media Analytics

> **Helper script:** `scripts/content.py` is inside this skill's own folder. Find it (often `.claude/skills/social-media-analytics/` or `.agents/skills/social-media-analytics/`) and run `python3 <that folder>/scripts/content.py outliers --csv <file>` to find outlier posts (Windows: `python` or `py`). Save outputs in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*social-media-analytics/SKILL.md" 2>/dev/null`) and use that folder.

Views tell you a post was shown. Shares, saves, watch time and follows tell you it worked.

## Step 1: Get the data
Ask for the last 30 to 90 days in whatever form is easiest:
- **Instagram**: Professional dashboard, then Insights, or each post's "View insights". Screenshots are fine. Meta's business tools may offer an export.
- **TikTok**: Analytics, then Content (web), and export where available.
- **YouTube**: YouTube Studio, Analytics, Advanced mode, then Export current view (CSV).
- **LinkedIn**: Analytics on the profile or page, then Export.
- Or the `content-calendar.csv` from `social-media-scheduler` with `views_72h` filled.
Read `content-marketing-context.md` for the goal (followers, leads or sales).

## Step 2: The metrics that matter, in order (names differ by platform; use whichever are shown)
1. **Hook hold**: the share of viewers still watching after 3 seconds, or the skip rate. If most skip, the opening failed or the topic is too narrow.
2. **Watch time**: the share of the video watched on average, and rewatches.
3. **Sends or shares per reach**: the strongest signal for reaching new people.
4. **Saves per reach**: useful content.
5. **Profile visits and follows per reach**: does the post make people want more?
6. **Leads or sales by post**: keyword comments, link clicks, sign-ups.
Raw views come last. Always divide by reach before comparing posts.

## Step 3: Analyze
- Run `content.py outliers --csv` on views, and again on shares or follows if those columns exist, to find posts at 3x or more of the median.
- Group by **format** (talking head, text-on-screen, carousel, skit) and by **topic** and **hook pattern**. Compare medians, not single posts.
- Compare like with like. Never compare a post's 7-day number with another's 1-day number, or Reels with carousels on reach alone.
- Judge each post at 72 hours and again at 7 days.
- If high skip rates show up across many topics, the topics are too narrow for cold viewers: widen them.

## Output
Save `content-report-<date>.md` and reply with:
1. **One-line verdict** on the period.
2. **Top 5 posts** by the best signal for the user's goal, each with why it worked (hook, format, topic).
3. **Bottom 3** with the likely reason.
4. **Format scorecard**: per format, the number of posts and median reach, shares, saves and follows.
5. **Do more / Stop / Test** with 3 bullets each, specific ("2 more myth-bust reels on pricing", not "post more engaging content").
6. **One test for next 2 weeks**, with what result would count as a win.

## The 70/30 rule
After about 30 posts, keep 3 to 4 winning formats as templates. Put 70% of output on them and 30% on new tests. Make a second version of the week's top post in another format. Drop a format after 4 weeks without a win. Finish one test and write down its result before starting the next.

## Rules
- Never invent a number. If a metric is missing, say so and use what's there.
- Fewer than 10 posts is too little to call a pattern. Say so.
