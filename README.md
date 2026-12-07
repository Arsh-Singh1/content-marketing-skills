# Content Marketing Skills for Claude Code, Codex and AI agents

**13 free content marketing skills that turn your AI agent into a content team.** Viral hooks, Reels and TikTok scripts, an AI reel generator that animates videos with code, YouTube transcripts, a viral content finder, reel review, YouTube thumbnails, content repurposing, a content calendar, comment-to-DM funnels and social media analytics.

Built by [ApsteQ](https://apsteq.com), a marketing agency, from the content system we run for our own channels and clients. Made by [Arsh Singh](https://github.com/Arsh-Singh1).

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Skills: 13](https://img.shields.io/badge/skills-13-green) ![No API keys](https://img.shields.io/badge/API%20keys-none-brightgreen) ![By ApsteQ](https://img.shields.io/badge/by-ApsteQ-black)

- **No accounts, no API keys, no paid tools.** Everything runs on your computer with free, open-source tools.
- **Works with** Claude Code, OpenAI Codex, Cursor, Gemini CLI and any agent that reads `SKILL.md` files.
- **Made for creators and founders, not just marketers.** Talk in plain English.

---

## Install

**Any agent (recommended):**
```bash
npx skills add Arsh-Singh1/content-marketing-skills
```

**Claude Code plugin:**
```
/plugin marketplace add Arsh-Singh1/content-marketing-skills
/plugin install content-marketing-skills@content-marketing-skills
```

**By hand:** copy the folders inside `skills/` into your agent's skills folder (for Claude Code: `~/.claude/skills/`).

Installed as a Claude Code plugin, the skills show up as `/content-marketing-skills:viral-hooks` and so on. You don't need the slash command: just ask in plain English.

### Optional free tools (only for the skills that touch video)
| Tool | Used for | Install once |
|---|---|---|
| Python 3 | All helper scripts | Mac: run `python3 --version` (it offers to install if missing). Windows: python.org |
| yt-dlp | YouTube transcripts, YouTube outliers | `pip install yt-dlp` |
| ffmpeg | Reel review, rendering video | Mac `brew install ffmpeg` · Windows `winget install Gyan.FFmpeg` · Linux `sudo apt install ffmpeg` |
| Playwright | Rendering reels and thumbnails | `pip install playwright` then `python3 -m playwright install chromium` |
| Whisper | Transcribing your own videos, or ones with no captions | `pip install openai-whisper` (large: includes PyTorch and a speech model) |

Writing skills (hooks, scripts, voice, repurposing, calendar, comment-to-DM) need none of these. Your agent tells you if a tool is missing and how to install it.

## Start here

Open your agent in any folder and say:

> Set up my content marketing. I'm on Instagram and YouTube, here's my profile: ...

That runs `content-marketing-context`, which asks 10 quick questions and saves `content-marketing-context.md`. Every other skill reads it, so you only explain yourself once.

Then try:

> Find what's going viral in my niche, then write me 5 reel scripts

---

## The skills

| Skill | What it does | Say something like |
|---|---|---|
| [content-marketing-context](skills/content-marketing-context) | Learns your offer, audience and platforms once | "Set up my content marketing" |
| [brand-voice](skills/brand-voice) | Learns how you really talk from your own posts or videos, so drafts don't sound like AI | "Write this in my voice" |
| [viral-hooks](skills/viral-hooks) | 10 scroll-stopping hooks from proven patterns, scored, top 3 picked | "Give me hooks for this video" |
| [short-form-scripts](skills/short-form-scripts) | Reels, TikTok and Shorts scripts built to be shared and followed, with on-screen text | "Write a reel script about..." |
| [ai-reel-generator](skills/ai-reel-generator) | Turns a script into an animated vertical video made with code, rendered to MP4 on your computer | "Make this into a reel" |
| [youtube-transcript](skills/youtube-transcript) | Transcript of any YouTube video (or your own video files), plus summary and quotes | "Get the transcript of this video" |
| [viral-content-finder](skills/viral-content-finder) | Finds posts that did 3x to 10x their account's usual views and explains why | "What's going viral in my niche?" |
| [reel-review](skills/reel-review) | Measures your video's opening, pace, pauses and loudness, and gives GO / FIX / RESHOOT | "Review my reel before I post" |
| [youtube-thumbnails](skills/youtube-thumbnails) | Thumbnail concepts plus 1280x720 PNGs with big bold text | "Make a thumbnail for this video" |
| [content-repurposing](skills/content-repurposing) | One long video into 6 to 8 clips with timestamps, carousels and posts | "Turn this video into a week of posts" |
| [social-media-scheduler](skills/social-media-scheduler) | Cadence, best times, and a content calendar for Google Sheets; schedule free on each platform | "Plan a month of content" |
| [comment-to-dm](skills/comment-to-dm) | "Comment GUIDE" keyword funnels: caption, DM flow, ManyChat setup | "Set up comment to DM" |
| [social-media-analytics](skills/social-media-analytics) | Reads your own numbers and says what to do more of, what to stop and what to test | "Why isn't my Instagram growing?" |

## Use one skill by name

You don't have to remember names: ask in plain English and your agent picks the right skill. To call one directly:

| Where | How |
|---|---|
| Claude Code (installed with `npx skills` or by hand) | Type `/viral-hooks`, or say "Use the viral-hooks skill" |
| Claude Code (installed as a plugin) | Type `/content-marketing-skills:viral-hooks` |
| Codex, Cursor, Gemini CLI and others | Say "Use the viral-hooks skill" |

Example: *"Use the viral-hooks skill. Give me 10 hooks for a video about saving money"*

**Want only one skill?** Install just that one:
```bash
npx skills add Arsh-Singh1/content-marketing-skills --skill viral-hooks
```
Add `-g` to install it for every project on your computer, or `--list` to see all 13 skills first.

## How the pieces fit

```
context + brand-voice
        │
viral-content-finder ──► viral-hooks ──► short-form-scripts ──► ai-reel-generator / record it
                                                                       │
youtube-transcript ──► content-repurposing                       reel-review
                                                                       │
                     youtube-thumbnails     social-media-scheduler ◄───┘
                                                     │
                            comment-to-dm ──► social-media-analytics ──► back to the top
```

## Where the data comes from

All free and on your computer. Nothing is uploaded anywhere.

| Data | Source |
|---|---|
| YouTube transcripts and channel views | yt-dlp (open source) reading public YouTube pages |
| Transcripts of your own video files | Whisper (open source) running locally |
| Instagram and TikTok numbers | You paste them, export them or screenshot them. No free tool reads these reliably, so we don't pretend to |
| Video measurements | ffmpeg (open source) |
| Reels and thumbnails | Your own HTML, rendered by Playwright's Chromium |

The helper scripts are in [`scripts/`](scripts): `content.py` (transcripts, outliers, reel checks, counts) and `render.py` (HTML to MP4 or PNG). They're short; read them before you run them.

## FAQ

**Do I need to be technical?** No. Writing skills work out of the box. For video skills, your agent walks you through a one-time install.

**Will it post for me?** No. It plans, writes, builds and reviews. You post, or schedule with each platform's own free scheduler. The skills never log in to your accounts.

**Can it copy viral videos?** It finds what works and helps you model the format with your own topic and proof. It never reposts other people's content.

**Is my data shared?** The skills run inside your own agent. Your files stay on your computer.

## More from ApsteQ

- [app-marketing-skills](https://github.com/Arsh-Singh1/app-marketing-skills): ASO audits, App Store keywords, screenshots and launch plans for app founders.
- [lead-generation-skills](https://github.com/Arsh-Singh1/lead-generation-skills): find B2B leads from free data, cold email that gets replies, deliverability.
- [local-business-marketing-skills](https://github.com/Arsh-Singh1/local-business-marketing-skills): Google Business Profile, Google reviews, local SEO and a mobile landing page test for local businesses.
- [job-search-skills](https://github.com/Arsh-Singh1/job-search-skills): find and score jobs, tailor your resume, interview prep and salary negotiation.
- ⭐ Star this repo to hear about new packs.

Want it run for you every day? We built [HypeMyBrand](https://hypemybrand.com) at ApsteQ: a marketing team in an app that reads your website, plans, then makes the posts and reels.

## Contributing

Found a better hook pattern, a broken install step, or a platform change? Open an issue or a pull request. Keep skills free of paid tools and API keys.

## Disclaimer

Not affiliated with or endorsed by Instagram, Meta, TikTok, YouTube, Google, LinkedIn, X or ManyChat. All trademarks belong to their owners. Respect each platform's terms and other creators' rights.

yt-dlp reads public YouTube pages for transcripts and view counts. Use it for light, personal research; you're responsible for following YouTube's terms. Never republish other people's videos or transcripts. Thresholds in these skills (pace, loudness, outlier multiples) are working rules of thumb from our own content, not platform rules.

## License

MIT. Use it, change it, ship it. A link back to this repo is appreciated.
