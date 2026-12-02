---
name: youtube-transcript
description: Gets the transcript of any YouTube video or Short (and of the user's own video or audio files via Whisper), with timestamps, then summarizes it, pulls the best quotes and hooks, or turns it into notes, a blog post or posts. Free, no API key. Use when the user says "YouTube transcript", "get the transcript", "transcribe this video", "summarize this YouTube video", "what does this video say", or pastes a YouTube link.
---

# YouTube Transcript

> **Helper script:** `scripts/content.py` is inside this skill's own folder. Find it (often `.claude/skills/youtube-transcript/` or `.agents/skills/youtube-transcript/`) and run `python3 <that folder>/scripts/content.py transcript "<link>"` (Windows: `python` or `py`). Save outputs in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*youtube-transcript/SKILL.md" 2>/dev/null`) and use that folder.

## Get it
```bash
python3 <skill>/scripts/content.py transcript "https://www.youtube.com/watch?v=..."
python3 <skill>/scripts/content.py transcript "<link>" --lang es      # other language
python3 <skill>/scripts/content.py transcript my-video.mp4            # your own file
```
Returns JSON: `title`, `channel`, `duration_seconds`, `method` (captions or whisper), `words`, `paragraphs` (about every 30 seconds, each with an `at` time like 4:12), `text` and `segments` with start times in seconds.

Most long videos have captions and take seconds. Shorts and videos without captions fall back to Whisper, which takes minutes. Add `--model tiny` for speed, or run it in the background.

What it needs:
- **YouTube with captions** (most videos): yt-dlp only. `pip install yt-dlp` or `brew install yt-dlp`.
- **No captions, or the user's own file**: also Whisper and ffmpeg. `pip install openai-whisper` (a large download the first time, it includes PyTorch and a speech model), plus ffmpeg (Mac `brew install ffmpeg`, Windows `winget install Gyan.FFmpeg`). Whisper runs on the user's computer: free, slower, private.
- **Instagram, TikTok and other sites**: links aren't supported (their terms don't allow downloading). For the user's own videos, they download their copy from the app and give the file path.

If nothing can be installed, ask the user to open the video on YouTube, click "...more" under the video, then "Show transcript", and paste it.

## Then do what they asked
Default when they just paste a link: save `transcript-<video title>.md` in the project folder (title, link, then each item in `paragraphs` as `[at] text`) and reply with:
1. A 5-bullet summary.
2. The 3 strongest quotes with timestamps (exact words, never paraphrased in quotes).
3. The hook used in the first 15 seconds, and why it works or doesn't.

Other common asks:
- **Notes or study guide**: headings per section with timestamps.
- **Blog post**: use the speaker's real sentences, trimmed. Credit and link the video if it isn't the user's.
- **Clips**: pass to `content-repurposing`.
- **Compare several videos**: transcribe each, then list what ALL of them say (the baseline) and what NONE of them say (an open angle). The gap is where a new video stands out.

## Rules
- Quote exactly or not at all. Auto-captions mishear names and numbers: flag anything that looks wrong as [check].
- Other people's videos: use transcripts for your own research. Quote short excerpts with credit and a link; never republish a whole transcript or video. Copyright rules differ by country.
- You're responsible for following YouTube's terms. Keep it to personal research, a few videos at a time.
- Timestamps come from the data, never invented.
