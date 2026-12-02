---
name: youtube-thumbnails
description: Plans and builds YouTube thumbnails that get clicked. Writes 3 to 5 thumbnail concepts that pair with the title, then builds them as 1280x720 PNGs with big bold text on the user's own computer (no Photoshop, no Canva, no AI image tool needed). Also reviews existing thumbnails. Use when the user says "YouTube thumbnail", "make a thumbnail", "thumbnail ideas", "improve my thumbnails", "low click-through rate" or "CTR".
---

# YouTube Thumbnails

> **Helper scripts:** `scripts/render.py` lives inside this skill's own folder, and `assets/thumbnail-template.html` is the starter. Find the folder (often `.claude/skills/youtube-thumbnails/` or `.agents/skills/youtube-thumbnails/`). Copy the template into the user's project and edit the copy. Only render HTML you wrote. Render needs `pip install playwright` and `python3 -m playwright install chromium`, once (Windows: `python` or `py`). Save every output in the user's project folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*youtube-thumbnails/SKILL.md" 2>/dev/null`) and use that folder.

People decide in a fraction of a second from a small image on a phone. The thumbnail and title work as a pair: the title says the topic, the thumbnail adds the emotion or the number. They never say the same words.

## What wins on a phone
- **Light background, dark heavy text, one accent colour.** Dark thumbnails with small text disappear in the feed.
- **3 to 6 words**, filling most of the frame. If you can't read it at the size of a thumbnail in search results, it's too small.
- **Normal-width bold fonts.** Not condensed or ultra-wide display fonts.
- **One idea.** One number, one claim, or one before/after. No clutter.
- **Text-first by default.** A face only if it clearly adds emotion, and the expression must match the hook (shock, doubt, excitement). Never a random frame grabbed from the video.
- **Different from the neighbours.** Look at the top 10 results for the video's main search: if they're all dark and busy, light and simple stands out.

## Step 1: Concepts
Read `content-marketing-context.md` if it exists. Ask for the video title (or draft it) and the single promise of the video. Write 3 to 5 concepts, each with:
- Headline text (3 to 6 words)
- Highlight word (in the accent colour)
- Optional chip (2 words, top left: "CASE STUDY", "NEW", "2026")
- Optional sub-line (under 6 words)
- Face or no face, and which expression
- Why it pairs with the title without repeating it

## Step 2: Build
Copy `assets/thumbnail-template.html` to the project as `thumbnail-1.html` (one file per concept). Edit `T` (chip, head, highlight, sub) and the colours in `:root`. For a face, the user supplies a cut-out PNG with a transparent background (their own photo; free background removers are fine) and sets `FACE`.
```bash
python3 <skill>/scripts/render.py image thumbnail-1.html thumbnail-1.png --size 1280x720
```
Look at the PNG. Then check it small: it must still read at 320x180. If it doesn't, cut words.

If Playwright can't be installed, open the HTML in a browser and screenshot it at 1280x720, or rebuild the layout in any design tool from the concept.

## Reviewing existing thumbnails
Score each 1 to 5 on: readable at small size, one idea, contrast, pairs with the title, stands out from the search results. Give the fix for the weakest.

## Testing
YouTube Studio's A/B testing (on desktop) can test up to 3 thumbnails, or titles, on one long-form video; it isn't available for Shorts. Test concepts that are actually different (text vs face, number vs claim), not two shades of the same one.

## Never
- Use other people's photos, logos or faces without rights.
- Promise something the video doesn't deliver. Clickbait raises clicks and kills watch time.
