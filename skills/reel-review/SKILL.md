---
name: reel-review
description: Reviews a finished Reel, TikTok or YouTube Short before it's posted. Measures the opening, pace, pauses, loudness and visual changes from the video file, scores the hook, story and shareability, and returns GO, FIX or RESHOOT with the exact fixes. Use when the user says "review my reel", "check my video before posting", "why did my reel flop", "is this reel good", "video feedback" or shares a video file.
---

# Reel Review

> **Helper script:** `scripts/content.py` is inside this skill's own folder. Find it (often `.claude/skills/reel-review/` or `.agents/skills/reel-review/`) and run `python3 <that folder>/scripts/content.py ...` (Windows: `python` or `py`). Needs ffmpeg (Mac `brew install ffmpeg`, Windows `winget install Gyan.FFmpeg`). Transcripts of local files also need `pip install openai-whisper`. Save outputs in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*reel-review/SKILL.md" 2>/dev/null`) and use that folder.

In our experience most reels lose people in the first 2 seconds, and most of the reasons can be measured. The thresholds below are working rules of thumb, not platform rules.

## Step 1: Measure
```bash
python3 <skill>/scripts/content.py reel-check reel.mp4
python3 <skill>/scripts/content.py transcript reel.mp4
```
If the tools aren't available, ask for the script and the length, and judge from those.

**No sound** (`has_audio` false, or `silent` true): skip the transcript and every audio row below. Judge the on-screen text instead (readable in the time shown, the hook on frame 1). Recommend adding a voiceover or music unless silence is deliberate.
Work out words per minute from the transcript word count ÷ minutes. Count the words in the first 3 seconds from `segments`.

## Step 2: Measured checks
| Check | Good | Fail |
|---|---|---|
| First sound (`first_sound_at`) | 0 to 0.3 s | after 0.7 s |
| Words in first 3 s | 8 to 15 | under 5 |
| First spoken line | 16 words or fewer | over 26 words |
| Pace | 150 to 225 words/min | under 120 or over 240 |
| Longest pause | 0.9 s or less | over 2 s |
| Silence (`silence_percent`) | 16% or less | over 25% |
| Loudness (`loudness_lufs`) | -16 to -12 LUFS | outside -20 to -10 |
| Length | 20 to 90 s | |
| Vertical 9:16 | yes | no |
| Something changes on screen | every 3 s or less | `longest_static_stretch` over 6 s with no motion |

`first_sound_at` counts any sound, including music: if music starts first, check when the voice starts in the transcript `segments`. If `silent` is true, the reel has no audible sound. Cut detection is approximate. Motion graphics and screen recordings change without hard cuts: if `visual_cuts` is 0 but the video is animated, look at frames instead of failing it. Don't fail a reel on pace alone if it's a slow, deliberate format that suits the creator.

## Step 3: Judged checks (0, 1 or 2 each, out of 16)
1. **Stranger test**: makes sense to someone who's never seen the account.
2. **Outside subject in line 1**: names a person, company, number or rule, not the viewer's problem.
3. **Net new**: a viewer would think "I didn't know that".
4. **Tension**: there's an enemy, a mistake or a surprise.
5. **Share line**: one sentence people would quote or send.
6. **Payoff**: the end keeps the promise of line 1.
7. **Visual energy**: face, angle, text or scene changes keep it moving.
8. **Frame 1**: readable as a tiny grid thumbnail, hook text big, eyes open if there's a face.

Look at frames at 0 s, 10%, 50% and 90% if you can view images (extract them with `ffmpeg -ss <time> -i reel.mp4 -frames:v 1 frame.png`).

## Verdict
- **GO**: no measured fail, strong line 1, 11+ out of 16.
- **FIX**: can be saved in the edit. Examples: trim a slow start, move a stronger later line to the front, cut pauses, re-title frame 1, raise the audio level.
- **RESHOOT**: line 1 is the viewer's problem with nothing better to move up, or the stranger test scores 0, or the total is under 8.

## Output
Verdict on line 1. Then the measured table with values, the 8 scores with one sentence each, and a numbered fix list with timestamps ("Cut 0:00 to 0:01.2, start on 'This app made...'"). Offer 2 alternative opening lines if line 1 is weak.

## Also
Tell the user to listen once with sound, not just read the transcript: transcripts hide throat clears, repeated words and music that drowns the voice.
