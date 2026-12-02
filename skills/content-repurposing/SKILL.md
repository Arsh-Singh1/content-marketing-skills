---
name: content-repurposing
description: Turns one long video, podcast, webinar, blog post or newsletter into a week of content. Finds 6 to 8 standalone clips with exact start and end times, and writes carousels, LinkedIn and X posts and a newsletter from the creator's own words. Use when the user says "repurpose content", "turn this video into posts", "clip ideas", "content repurposing", "one video into many", "short clips from podcast" or "make posts from my blog".
---

# Content Repurposing

> **Helper script:** `scripts/content.py` is inside this skill's own folder. Find it (often `.claude/skills/content-repurposing/` or `.agents/skills/content-repurposing/`) and run `python3 <that folder>/scripts/content.py transcript "<link or file>"` (Windows: `python` or `py`; YouTube needs `pip install yt-dlp`, files also need `pip install openai-whisper` and ffmpeg). Save outputs in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*content-repurposing/SKILL.md" 2>/dev/null`) and use that folder.

One good long piece holds a week of short ones. The trick is cutting whole ideas, not random 30-second chunks.

## Step 1: Get the words with timestamps
Use the transcript command for a video or audio file, or ask the user to paste the text. Read `content-marketing-context.md` and `brand-voice.md` if they exist.

## Step 2: Find the clips (6 to 8)
A clip is one complete idea that makes sense to a stranger, 20 to 60 seconds long. Best sources, in order:
1. A story with a number in it
2. A checklist or steps
3. A contrarian rule ("everyone says X, I think that's wrong")
4. A demo or reveal moment
5. A strong opinion said with conviction

For each clip:
- **Start** where the thought starts, on the claim, number or question. Never on "So...", "And...", "Like I said...".
- **End** on the payoff, after the full sentence. Never mid-sentence.
- Check it passes the stranger test with no setup from earlier in the video.

## Step 3: Written pieces
From the same material, write:
- **2 carousels** (from lists or steps): slide 1 is the hook, one idea per slide, under 25 words a slide, last slide is the takeaway plus one call to action. 6 to 10 slides.
- **3 text posts** for LinkedIn or X: the creator's real sentences trimmed, not rewritten. Hook line, short body, one question or takeaway at the end.
- **1 newsletter section or blog outline** if asked.

## Output
Save `repurpose-<title>-<date>.md` with:
1. **Clip table**: #, start, end, length, hook line (the first sentence as spoken), on-screen hook text (under 30 characters), why it stands alone, and which platform it suits.
2. The carousels, slide by slide.
3. The posts.
4. **A 7-day release order**: the strongest clip first; space similar topics apart; carousels and text posts between clips.

To cut the clips, give ffmpeg commands the user can run, one per clip:
```bash
ffmpeg -ss 00:04:12 -to 00:04:49 -i input.mp4 -c:v libx264 -c:a aac clip-1.mp4
```
For vertical clips from horizontal video, add `-vf "crop=ih*9/16:ih"` and tell them to check that the speaker stays in frame.

## Rules
- Upload natively on each platform, with no watermarks from other apps.
- Don't post the same clip twice on the same platform within about 2 months.
- Only repurpose content the user owns or has rights to.
