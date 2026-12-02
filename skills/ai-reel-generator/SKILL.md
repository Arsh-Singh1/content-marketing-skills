---
name: ai-reel-generator
description: Turns a script, idea, blog post or data into an animated vertical video (Reels, TikTok, YouTube Shorts) made with code. Kinetic text, counting numbers, animated lists and bar charts, rendered frame-perfect to MP4 on the user's own computer with no video editor, no stock footage and no paid AI video tool. Use when the user says "AI reel generator", "make a reel", "animated video", "turn this into a video", "faceless reel", "motion graphics video", "text animation video" or "code animated reel".
---

# AI Reel Generator

> **Helper scripts:** `scripts/render.py` (HTML to MP4) and `scripts/content.py` live inside this skill's own folder, and `assets/reel-template.html` is the starter. Find the folder (often `.claude/skills/ai-reel-generator/`, `.agents/skills/ai-reel-generator/` or the same under the home folder) and run scripts by full path (Windows: `python` or `py`). Copy the template into the user's project folder and edit the copy, never the original. Save every output in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*ai-reel-generator/SKILL.md" 2>/dev/null`) and use that folder.

Code-animated reels are fast to make, easy to change and look sharp: big words that move with the voice, numbers that count up, lists that build, charts that grow.

## One-time setup (check, don't assume)
Run `python3 <skill>/scripts/render.py --help`. The user needs, once:
- `pip install playwright` then `python3 -m playwright install chromium`
- ffmpeg: Mac `brew install ffmpeg`, Windows `winget install Gyan.FFmpeg`, Linux `sudo apt install ffmpeg`
If they can't install anything, still write the scene plan and the HTML. They can open the HTML in a browser (it previews on a loop) and screen-record it.

## Step 1: Script first
If there's no script, write one with the `short-form-scripts` method: hook in the first second, one idea per scene, payoff at the end. 15 to 40 seconds is the sweet spot. Every number must be real: ask the user, or mark it [check].

## Step 2: Scene plan
Turn the script into scenes, one idea each, 2 to 4 seconds per scene (a hook scene can be 2 seconds). Show the plan as a table: time, scene type, on-screen text, what moves. Scene types in the template:
- `title`: big words, one highlighted
- `number`: counts up to a value
- `list`: lines appear one by one
- `bars`: bar chart grows
- `type`: typing effect
- `image`: a screenshot (PNG next to `reel.html`) in a phone frame, slowly zooming. Use it to show the actual app or product
- `cta`: end card

Rules: no scene longer than 4 seconds (split longer ones); under 8 words on screen at once for title scenes; keep lines short enough that no single word wraps alone; on-screen text is the hook, not the whole voiceover; something must move or change at least every 2 to 3 seconds; keep the bottom fifth clear (app buttons and captions sit there).

## Step 3: Build
Copy `assets/reel-template.html` to the project as `reel.html`. Edit `SCENES`, the colours in `:root` (use the brand's colours if known) and the font. Keep the `window.seek(t)` contract: everything on screen must be drawn from `t`, with no CSS animations or timers, so the render is frame-perfect. Add new scene types by adding a branch in `draw()`. Keep `seek(t)` fast and loop-free: a page that never returns from `seek` hangs the render. Only render HTML you wrote; the renderer blocks other files on the computer.

Open `reel.html` in a browser to preview it.

## Step 4: Render
```bash
python3 <skill>/scripts/render.py video reel.html reel.mp4 --seconds <end of last scene>
# with voice or music:
python3 <skill>/scripts/render.py video reel.html reel.mp4 --seconds 21 --audio voice.mp3
```
1080x1920 at 30 fps by default. Rendering takes roughly 2 to 6 seconds of computer time per second of video. Use `--fps 10` for a quick draft. If Playwright was installed in a virtual environment, run render.py with that environment's Python.

## Step 5: Check
Grab one frame from the middle of each scene (`ffmpeg -ss <time> -i reel.mp4 -frames:v 1 frame.png`) and look at them, or ask the user to. Check: text is readable on a phone, nothing is cut off, nothing sits in the bottom fifth, and numbers are right. If there's audio, run `python3 <skill>/scripts/content.py reel-check reel.mp4` and fix loudness outside -16 to -12 LUFS.

## Voiceover options (user's choice)
- Their own voice recorded on a phone (best for trust).
- Any text-to-speech tool they already use. Time scenes to the audio length.
- No voice: music plus on-screen text only. Keep each scene long enough to read twice.

## Never
- Use logos, brand names or footage the user doesn't have rights to.
- Show made-up numbers as facts.
