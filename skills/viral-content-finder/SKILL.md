---
name: viral-content-finder
description: Finds outlier content in any niche (posts and videos that did 3x to 10x+ their account's usual views) on YouTube, Shorts, Instagram and TikTok, then breaks down why they worked so the user can model the format, not copy the words. Use when the user says "viral content", "find viral videos", "what's working in my niche", "content research", "outlier videos", "trending reels", "competitor content" or "content ideas that work".
---

# Viral Content Finder

> **Helper script:** `scripts/content.py` is inside this skill's own folder. Find it (often `.claude/skills/viral-content-finder/` or `.agents/skills/viral-content-finder/`) and run `python3 <that folder>/scripts/content.py ...` (Windows: `python` or `py`). Save outputs in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*viral-content-finder/SKILL.md" 2>/dev/null`) and use that folder.

Big accounts get views because they're big. An **outlier** is a post that beat its own account's normal, and that's the signal that the idea or format worked, not the follower count.

**Outlier score = the post's views ÷ the account's median views.** 3x or more is a candidate. 5x or more is a format worth modelling. Only compare posts within one account, never across accounts.

## Step 1: Pick the reference set
Read `content-marketing-context.md` for reference creators. Aim for 10 to 30 accounts in the user's niche that are mid-sized (big enough to have data, small enough that the numbers aren't flattened by fame). Ask the user to add any they watch.

## Step 2: Get the numbers
**YouTube (automatic, needs yt-dlp: `pip install yt-dlp`):**
```bash
python3 <skill>/scripts/content.py outliers "https://www.youtube.com/@channel" --limit 50
python3 <skill>/scripts/content.py outliers "https://www.youtube.com/@channel" --shorts --limit 50
```
**Instagram and TikTok (no free tool reads them reliably):** ask the user to open the profile's Reels or videos tab, note the view count under each of the last 20 to 30 posts, and save a CSV with `title,views` (12.5K and 1.2M are fine), or send a screenshot of the grid for you to read. Then:
```bash
python3 <skill>/scripts/content.py outliers --csv account.csv
```
The script returns the median and every post at 3x or more. Leave out posts under 3 days old; they haven't finished growing. If it reports `skipped_rows`, fix those numbers and run it again.

## Step 3: Break down each outlier
For the top 5 to 10 outliers (if a channel has fewer, the script shows 2x posts instead, and add more channels), get the words (`content.py transcript "<link>"` for YouTube; Shorts usually have no captions and need Whisper, which takes minutes each, so add `--model tiny`. Or ask the user to paste) and fill in:
| Field | What to note |
|---|---|
| Hook | First line, word for word, and its pattern |
| Format | Talking head, screen recording, text-on-screen, skit, list, story |
| Length | Seconds |
| Topic angle | The specific claim or story |
| Why share | Who would send it to whom |
| Proof | What number or example made it believable |
| CTA | What it asked for |

## Step 4: Find the pattern
Look across all outliers: which hook shapes, formats, lengths and topics repeat? Then list **what everyone in the niche says** (the baseline, which won't stand out) and **what nobody says** (open angles).

## Output
Save `viral-content-<niche>-<date>.md` with the outlier table (account, post, views, x median, link) and the breakdowns, then reply with:
1. The 3 patterns that keep winning, each with 2 examples.
2. **5 ideas for the user**, each one a proven format + the user's own topic and proof from the context file. One line hook each.
3. The open angles nobody is covering.

## Rules
- Model the container (structure, length, hook shape), never the words. Never tell the user to repost someone else's video.
- Use yt-dlp for light, personal research only. The user is responsible for each platform's terms.
- 3 outliers is an anecdote; look for patterns across 10+.
- Redo this every 2 to 4 weeks; what works changes.
