---
name: social-media-scheduler
description: Plans a realistic posting schedule and builds a content calendar for Instagram, TikTok, YouTube, LinkedIn, X and Facebook as a CSV that opens in Google Sheets or Excel, with dates, times, formats, hooks, captions and status. Then walks the user through scheduling each post for free with each platform's own scheduler. Use when the user says "social media scheduler", "content calendar", "posting schedule", "when should I post", "how often should I post", "schedule my posts" or "plan a month of content".
---

# Social Media Scheduler

Consistency beats bursts. The best schedule is the one the user can keep for 3 months, and the calendar is where ideas, scripts and posting meet.

## Step 1: Set the cadence
Read `content-marketing-context.md` for platforms and time per week. Then recommend a cadence they can keep:

| Time per week | Main short-form platform | Others |
|---|---|---|
| 2 hours | 3 posts a week | Repost the same videos to 1 other platform |
| 5 hours | 1 a day | 2 other platforms, plus 2 text posts |
| 10+ hours | 1 to 2 a day | All chosen platforms, plus 1 long video a week |

- Build a **2-week buffer** of finished posts before raising the cadence.
- **Batch**: record 10 to 12 short pieces in one sitting, long form first while energy is fresh.
- **News is the exception**: post it the same day or not at all, because it dies within about 2 days.
- When results are poor, change the **format**, not the frequency.

## Step 2: Times
Default to the audience's evening (about 6 to 9 pm their time) on weekdays and late morning at weekends, then test 2 slots for 2 weeks each and keep the better one. If they have analytics, use their own "when your followers are online" data instead. Reply to every comment in the first hour after posting.

## Step 3: Build the calendar
Save `content-calendar.csv` in the project folder with these columns:
`date,time,platform,format,series,topic,hook,caption,cta,asset_file,status,link,views_72h,notes`

- `format`: reel, carousel, short, long video, text post, story
- `status`: idea, scripted, recorded, edited, scheduled, posted
- Fill the first 2 to 4 weeks. Mix formats: at least 3 different ones a week, and space similar topics apart.
- Run 1 or 2 recurring series ("Teardown Tuesday") so viewers know why to follow.
- Use the `viral-hooks` method for every hook. Leave `views_72h` empty for `social-media-analytics` to fill.

Tell the user how to use it: Google Sheets, then File, then Import, then upload `content-calendar.csv` (or open it in Excel). Freeze the top row and add a filter on `status`.

## Step 4: Schedule for free
No paid tool is required. Every big platform has its own scheduler:
- **Instagram and Facebook**: Meta's own planner (Meta Business Suite or the Instagram app's scheduling option, where shown).
- **YouTube and Shorts**: YouTube Studio upload, Visibility, "Schedule".
- **TikTok**: on a computer, the web upload page has "Schedule" (up to about 10 days ahead; not on mobile web).
- **LinkedIn**: the clock icon next to "Post".
- **X**: the calendar icon in the post box.
Third-party schedulers with free plans also work if the user wants one place for everything. Check their current free limits, which change often.

Menus move: if a step doesn't match what the user sees, tell them to search the platform's help for "schedule post".

## Weekly routine (suggest it)
Monday: fill next week's rows from ideas. Mid-week: record and edit in one batch. Friday: schedule everything, update `status`. Then 72 hours after each post, add views for the review.
