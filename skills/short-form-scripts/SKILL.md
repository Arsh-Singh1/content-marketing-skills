---
name: short-form-scripts
description: Writes short-form video scripts for Instagram Reels, TikTok and YouTube Shorts that people share and follow for, with hook, open loop, re-hooks and payoff, timed to 20 to 60 seconds, in the creator's own voice. Includes on-screen text and shot notes. Use when the user says "reel script", "TikTok script", "YouTube Shorts script", "short form video", "write a reel", "video script" or "content ideas for reels".
---

# Short-Form Scripts

> **Helper script:** `scripts/content.py` is inside this skill's own folder. Find it (often `.claude/skills/short-form-scripts/` or `.agents/skills/short-form-scripts/`) and run `python3 <that folder>/scripts/content.py count "<line>"` to count words and characters (Windows: `python` or `py`). Save outputs in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*short-form-scripts/SKILL.md" 2>/dev/null`) and use that folder.

## Before you write: two gates
Read `content-marketing-context.md` and `brand-voice.md` if they exist. Then answer both. If either has no answer, pick another idea.

1. **Share-worthy:** who would send this to whom, and why? Pick one reason: "this is so you", useful to one specific friend, a laugh or anger they want company in, it says what they already think, it backs their side of an argument.
2. **Follow-worthy:** what does a new viewer get by following? Usually the next part of a series with a clear promise ("one teardown a day").

Write a planning block above every script:
- **Subject** (the outside person, company, number or rule)
- **Enemy** (who or what the viewer is annoyed at)
- **Hill** (the arguable claim you stand on)
- **Share line** (the one sentence people will quote)
- **Payoff** (what the viewer has at the end that they didn't before)

## Structure (20 to 60 seconds)
| Beat | Time | Job |
|---|---|---|
| Hook | 0 to 3 s | Outside subject + number or tension. First word at 0 s, no intro. Use `viral-hooks` patterns |
| Context | 3 to 8 s | Why this matters and why listen to you, in one sentence |
| Open loop | by 8 s | Promise something you'll pay off later ("the third one is the one nobody does") |
| Body | middle | 2 to 4 points. A re-hook phrase every 10 to 15 s ("but here's where it gets weird") |
| Payoff | last 5 to 10 s | Close the loop. Land the share line |
| Next step | last 2 s | One ask only: follow for part 2, comment a keyword, or share with someone |

- Spoken pace: about 150 to 200 words a minute, so 30 seconds is roughly 75 to 100 words. Count them.
- Stranger test: it must make sense to someone who has never seen the account. No "as I said last time".
- Jokes and sketches: under 40 seconds. Explainers can run to 60, or longer if the topic holds.
- Write how the creator talks: joined-up sentences with "so", "because", "see". Not slogan lines.

## Output format
For each script:
```
PLAN: subject / enemy / hill / share line / payoff
SHARE REASON: ...   FOLLOW REASON: ...
LENGTH: ~N words, ~N seconds

[0:00] SAY: ...
       ON SCREEN: ... (under 30 characters)
       SHOW: ... (shot, b-roll or screen recording)
[0:03] SAY: ...
...
CAPTION: first line under 125 characters, then 2 to 4 lines, then 3 to 5 hashtags
```
Give 3 hook options for the first beat. Mark any fact the user must check with [check].

## Batch mode
If asked for a week of content, write 5 to 7 scripts across at least 3 formats (story with a number, myth-bust, checklist, reaction to news, behind the scenes), and make at least 2 part of a series.

## Next
Suggest `ai-reel-generator` to turn a script into an animated video, or `reel-review` once they've recorded it.
