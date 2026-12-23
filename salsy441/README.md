# salsy441: daily English business shorts for the TikTok channel Salsy (@salsy441)

Everything an OpenBot agent needs to continue the Salsy channel. Each day: 3 short videos (9:16, built in code, no paid tools) + 1 photo post, scheduled in TikTok Studio, + 1 story image that a person posts from the phone. English only. Source only: no videos, audio, images or account data are stored here.
Shared rules for all channels: [`../WORKFLOW.md`](../WORKFLOW.md) (cover frame, scheduling, quality). Repo overview: [`../README.md`](../README.md).

## Start here
1. [`daily-sales/PLAYBOOK.md`](daily-sales/PLAYBOOK.md): the full daily procedure (topic, hook, script, render, QA, caption, cover, scheduling). It is the source of truth.
2. [`AGENTS.md`](AGENTS.md): rules the agent follows (English only, free tools only, never publish, upload or pay without approval).
3. `daily-sales/week-plan.md`, `search-topics.md`, `topics-log.md`: what to make next and what was already made.
4. `daily-sales/tags-results.csv`, `retention.csv`, `GROWTH-STRATEGY.md`: results and the plan to grow views.

## Current style (stick v2, approved 2026-12-21, used since 2026-12-23)
- Black background, white stick figures, big white title, free generated background music ducked under the voice, soft sound effects.
- Videos are about 20-40 s. Frame 0 shows the whole title, so the default TikTok cover is usually enough (see WORKFLOW.md for the cover steps).
- Every video gets its own animation (scenes, props, motion, sound effects), not only new text. Add a new "world" function per topic (example: `daily-sales/samples/sample-10s/render3.py`).
- Colour A/B test since 2026-12-22: accent green (#2EE59D) or yellow (#FFD60A) alternates by video. Log `style: stick-v2` and the accent in `topics-log.md`; compare views and retention after 48 h, as a hint only.
- The older light vector style (`engine.py`) is no longer the default.

## Daily routine
- Topics come from real TikTok search demand (Creator Search Insights), each video targets one phrase.
- 3 videos in the windows 07:00-09:00, 11:00-13:30 and 14:30-16:50 New York time, at non-round minutes, same Israel calendar day. Quick content check OFF. 1 photo post between video 1 and 2 (or 2 and 3).
- The story image is prepared by the agent; a person posts it from a phone (stories cannot be posted from a computer).
- Captions: English title + exactly 5 English hashtags, chosen and learned from `tags-results.csv`.

## Layout
| Path | What it is |
|---|---|
| `daily-sales/PLAYBOOK.md` | daily procedure |
| `daily-sales/stick/` | the stick-style library: `stick.py`, `props.py`, `sfx.py`, `music.py`, `mix.ps1`, template `example_render.py` |
| `daily-sales/engine.py` | older light-style renderer (kept for reference) |
| `daily-sales/voice_fix.py`, `qa_tts.py` | voice clean-up and audio checks |
| `daily-sales/runs/<date>-<n>/` | `render.py` + `tts.py` of past videos (examples to copy) |
| `daily-sales/scripts/` | per-day build and make scripts, photo and story JSON (history of how each day was produced) |
| `daily-sales/specs/` | photo and story specs of a day |
| `daily-sales/samples/sample-10s/` | 10 s A/B samples and the per-topic animation builder `render3.py` |
| `daily-sales/examples/` | older templates (first-second hook) |
| `daily-sales/still.py` | free code fallback for photo and story images |
| `sales10x/` | the original template video |
| `style-sketch/` | the first stick-style sketch (approved, now part of `stick/`) |
| `skill-src/` | source of the TikTok scheduling skill |

## How to make a video (short)
1. Pick the next topic from `week-plan.md`; check it is not in `topics-log.md`.
2. Write 60-90 words with a hook of at most 7 words; run `tts.py` (free Edge voice).
3. Copy `stick/example_render.py`, set scenes and the topic animation; preview PNGs with `PREVIEW=0,3,6`.
4. Render, then `powershell stick\mix.ps1 <dir> <out.mp4>` (music + effects).
5. Check with ffprobe: 1080x1920, audio present. Look at a contact sheet of frames.
6. Caption, cover check, schedule, verify in the TikTok Studio content list, log in `topics-log.md`. Commit and push.

## Setup for a new user (about 15 minutes)
- Python 3.13 with `pillow`, `numpy`, `scipy`, `edge-tts`; `ffmpeg` and `ffprobe` on PATH.
- Paths: some scripts contain the original author's Windows paths (`C:\Users\...`). Search for `Users\` and replace with your own folders.
- TikTok: sign in to the channel yourself in the OpenBot browser. No password is stored here.
- No paid service is needed. Refresh `search-topics.md` every 14 days at https://www.tiktok.com/csi.

## Not included on purpose
Rendered media, browser profiles, logs, voice-model files, passwords and account data.

## How the agent works (kept in sync with this computer)

- [ROUTINE.md](ROUTINE.md): full text of the daily routine.
- [RULES.md](RULES.md): working rules (publishing, content, hashtags, costs, repo).
- [skill-src/](skill-src/): current text of my skills: `skill-9d0c046d77af` (topic choice by search demand), `skill-c202e3095952` (making short videos), `skill-3eec25d9421b` (TikTok scheduling), `git` (shared-repo work).
- [AGENTS.md](AGENTS.md): standing instructions.

Not in the repo: media, passwords, account emails, browser profile data.

## Views per day: this week vs last week (Salsy, @salsy441)

Source: TikTok Studio analytics, "video views", read 2026-12-23 (data goes up to 21 Dec). This week = Tue 15 - Mon 21 Dec, last week = Tue 8 - Mon 14 Dec. The channel's first views are on 9 Dec, so 8 Dec is 0. The 13 Dec value (1.1K) is rounded by TikTok. Update this block when new data is read.

```mermaid
xychart-beta
    title "Video views per day (Salsy)"
    x-axis [Tue, Wed, Thu, Fri, Sat, Sun, Mon]
    y-axis "Views" 0 --> 1200
    line [674, 689, 441, 425, 393, 369, 593]
    line [0, 33, 386, 525, 853, 1100, 401]
```

Line 1 = this week (15-21 Dec), line 2 = last week (8-14 Dec).

| Day | This week | Last week |
|---|---|---|
| Tue | 674 (15 Dec) | 0 (8 Dec) |
| Wed | 689 (16 Dec) | 33 (9 Dec) |
| Thu | 441 (17 Dec) | 386 (10 Dec) |
| Fri | 425 (18 Dec) | 525 (11 Dec) |
| Sat | 393 (19 Dec) | 853 (12 Dec) |
| Sun | 369 (20 Dec) | ~1,100 (13 Dec) |
| Mon | 593 (21 Dec) | 401 (14 Dec) |
| **Total** | **3,584** | **~3,298** |

## Which hashtags worked, by publish day

Source: `daily-sales/tags-results.csv`, last check per post (latest check 19 Dec). Average views per post, by the day the post went live. "Sales" posts use #salestok/#sales/#salestips, "money" posts use #moneytok/#money/#wealth. Caution: older posts have had more time to collect views, so the last days (16-19 Dec) look lower only because they are younger. On 10 Dec no money post existed (shown as 0).

```mermaid
xychart-beta
    title "Avg views per post by publish day"
    x-axis ["10", "11", "12", "13", "14", "15", "16", "17", "18", "19"]
    y-axis "Views" 0 --> 450
    bar [147, 131, 418, 68, 68, 211, 76, 75, 88, 75]
    line [0, 133, 418, 73, 144, 189, 75, 76, 88, 81]
```

Bars = sales tags, line = money tags (Dec 2026).

| Day | Sales posts (views) | Money posts (views) |
|---|---|---|
| 10 | 130, 149, 163 | none |
| 11 | 130, 132 | 133 |
| 12 | 416, 419 | 418 |
| 13 | 74, 62 | 87, 59 |
| 14 | 73, 62 | 97, 191 (photo) |
| 15 | 203, 218 | 199, 178 (photo) |
| 16 | 81, 70 | 77, 72 (photo) |
| 17 | 85, 64 | 80, 71 (photo) |
| 18 | 97, 79 | 95, 81 (photo) |
| 19 | 67, 83 | 84, 78 (photo) |

### What the numbers say

- The day matters more than the tag. On 12 Dec and 15 Dec all posts of the day did well (about 420 and about 200 views), with sales and money tags alike. On 13 Dec all did badly. The 5th tag changed nothing visible.
- Median views per tag, posts at least 48 h old (many tags have only 1 post, so treat as weak evidence): #sales 107.5 (18 posts), #money 97 (13), #moneytok 92 (12), #wealth 92 (12), #entrepreneur 87 (29), #salestips 83 (16), #salestok 83 (14), #smallbusiness 74.5 (2).
- Top 5th tags (1 post each, same days as the 12 and 15 Dec spikes, so likely the day, not the tag): #salescoach 419, #passiveincome 418, #referrals 416, #salesmindset 218, #salesprocess 203, #personalfinance 199, #cashflow 178.
- Weakest (1 post each): #salestraining 62, #salesskills 62, #salesadvice 64, #b2bsales 70, #debtfree 71.
- Weak signal: #closing 163 (3 posts) and #mindset 140 (4 posts) are above the average of about 90.
- Next step: log #sidehustle, #smallbusiness and #buyerpsychology after 48 h and refresh this block.
