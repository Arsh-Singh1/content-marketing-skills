---
name: brand-voice
description: Learns how a creator or brand actually talks from their own past posts, videos or transcripts, saves a voice guide, and rewrites any draft so it sounds like them instead of like AI. Use when the user says "brand voice", "write in my voice", "make it sound like me", "tone of voice", "this sounds like AI", "match my style" or shares samples of their writing or videos.
---

# Brand Voice

> **Helper script:** `scripts/content.py` is inside this skill's own folder, not the user's project. Find this skill's folder (often `.claude/skills/brand-voice/`, `.agents/skills/brand-voice/` or the same under your home folder) and run `python3 <that folder>/scripts/content.py ...` (on Windows `python` or `py`). If it fails, ask the user to paste the text instead and carry on. Save outputs in the user's project folder, never in the skill folder. If you can't find it, search for this skill's `SKILL.md` (for example `find ~ -path "*brand-voice/SKILL.md" 2>/dev/null`) and use that folder.

People follow a person, not a tone. Most AI drafts fail because they sound like a press release or a list of slogans. This skill captures how the user really speaks and writes.

## Step 1: Collect samples
Ask for 5 to 10 samples of the user at their most natural. Best to worst:
1. Transcripts of them talking (videos, podcasts, voice notes). Get YouTube ones with `python3 <skill>/scripts/content.py transcript "<link>"`.
2. Posts or emails they wrote themselves that did well.
3. Anything else they wrote without help.
Never use samples that someone else or an AI wrote for them.

## Step 2: Measure, don't guess
From the samples, write down:
- **Sentence length**: average words per sentence (count with `python3 <skill>/scripts/content.py count "<text>"`). Spoken voices are usually 12 to 20 words, with joined clauses, not chopped lines.
- **Glue words** they use to connect ideas ("so", "because", "see", "here's the thing", "and honestly").
- **Signature phrases**: 5 to 10 phrases that are clearly theirs.
- **How they open** and **how they close**.
- **Opinions**: what they push back on, how strongly.
- **Words they never use** (corporate words, jargon, emojis or not).
- **Person**: "I" or "we"; how they address the viewer.

## Step 3: Save the guide
Write `brand-voice.md` in the project folder: the measurements above, 3 short real examples copied from the samples, and a "Do / Don't" table of 6 rows each. Under one page.

## Step 4: Rewrite drafts
When asked to write or fix anything, read `brand-voice.md` first, then:
- Write the way they talk: medium, joined-up sentences with spoken transitions between points.
- Use short punchy lines only to land a number or a twist, at most 1 or 2 per section.
- No slogans, no stacked one-liners, no "Here's the kicker", no "Let's dive in", no rhetorical triples.
- No context-dependent shorthand ("this one is the shortcut"); say the actual thing.
- Keep their real opinions sharp. Don't sand them down into neutral.
- For posts from their own videos, trim their real sentences instead of rewriting them.

## Check before you hand over
Read it out loud in your head as them. If any line sounds like it was written to be read rather than said, rewrite it. Show the user the before and after for one paragraph so they can confirm the voice is right.
