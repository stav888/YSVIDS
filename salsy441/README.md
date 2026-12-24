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
- Videos are about 20-40 s. Frame 0 shows the whole title, but the cover frame is picked by the strongest HOOK beat from a 6-8 frame contact sheet, not by a fixed second; if frame 0 wins, keep the default (see [WORKFLOW.md](../WORKFLOW.md#cover-frame) and [RULES.md](RULES.md#cover-frame-hook)).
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

Source: TikTok Studio analytics, "video views", read 2026-12-24 (data goes up to 22 Dec). This week = Wed 16 - Tue 22 Dec, last week = Wed 9 - Tue 15 Dec. The channel's first views are on 9 Dec. The 13 Dec value (1.1K) is rounded by TikTok. Update this block when new data is read.

```mermaid
xychart-beta
    title "Video views per day (Salsy)"
    x-axis [Wed, Thu, Fri, Sat, Sun, Mon, Tue]
    y-axis "Views" 0 --> 1200
    line [689, 441, 425, 393, 369, 593, 623]
    line [33, 386, 525, 853, 1100, 401, 674]
```

Tables list the newest day first (DESC); charts run left to right in time. Line 1 = this week (16-22 Dec), line 2 = last week (9-15 Dec).

| Day | This week | Last week |
|---|---|---|
| Tue | 623 (22 Dec) | 674 (15 Dec) |
| Mon | 593 (21 Dec) | 401 (14 Dec) |
| Sun | 369 (20 Dec) | ~1,100 (13 Dec) |
| Sat | 393 (19 Dec) | 853 (12 Dec) |
| Fri | 425 (18 Dec) | 525 (11 Dec) |
| Thu | 441 (17 Dec) | 386 (10 Dec) |
| Wed | 689 (16 Dec) | 33 (9 Dec) |
| **Total** | **3,533** | **~3,972** |

This week is down about 11% from last week, but the last two days (21-22 Dec, 593 and 623) are better than the 17-20 Dec dip (369-441).

## Which hashtags worked, by publish day

Source: `daily-sales/tags-results.csv`, last check per post (latest check 24 Dec). Average views per post, by the day the post went live. "Sales" posts use #salestok/#sales/#salestips, "money" posts use #moneytok/#money/#wealth. Caution: older posts have had more time to collect views, so the last days (21-23 Dec) look lower only because they are younger. On 10 Dec no money-only post existed (shown as 0).

```mermaid
xychart-beta
    title "Avg views per post by publish day"
    x-axis ["10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23"]
    y-axis "Views" 0 --> 450
    bar [147, 131, 418, 68, 68, 210, 76, 74, 88, 75, 85, 142, 132, 142]
    line [0, 133, 418, 73, 144, 188, 75, 76, 88, 82, 72, 150, 128, 142]
```

Bars = sales tags, line = money tags (Dec 2026).

| Day | Sales posts (views) | Money posts (views) |
|---|---|---|
| 23 | 157, 141, 127 | 142 (photo) |
| 22 | 130, 134 | 140, 115 (photo) |
| 21 | 154, 131 | 142, 158 (photo) |
| 20 | 93, 97, 64 | 72 (photo) |
| 19 | 67, 83 | 85, 78 (photo) |
| 18 | 97, 80 | 95, 81 (photo) |
| 17 | 85, 64 | 80, 71 (photo) |
| 16 | 82, 70 | 77, 73 (photo) |
| 15 | 203, 218 | 199, 178 (photo) |
| 14 | 73, 62 | 97, 191 |
| 13 | 74, 62 | 87, 59 |
| 12 | 416, 419 | 418 |
| 11 | 132, 130 | 133 |
| 10 | 163, 149, 130 | none |

### What the numbers say

- The day still matters more than the 5th tag. On 12 Dec and 15 Dec all posts of the day did well (about 420 and about 200 views), with sales and money tags alike. On 13 Dec all did badly. The 5th tag changed nothing visible.
- Median views per tag, posts at least 24 h old: #closing 163 (3 posts), #business 146.5 (2), #sidehustle 140 (3), #mindset 132 (5), #salespsychology 114 (2); core tags #sales 97 (29), #money 96 (22), #entrepreneur 95 (49), #moneytok 95 (21), #wealth 95 (21), #salestok 93 (25), #salestips 91 (26).
- Best 5th tags (from posts on strong days, so treat single posts as a weak signal): #salescoach 419, #passiveincome 418, #referrals 416, #salesmindset 218, #salesprocess 203, #personalfinance 199, #cashflow 178, #moneyhabits 158, #customerservice 154, #buyertrust 134, #businessstrategy 130, #pricing 115.
- Weakest (median 75 or less): #smallbusiness 75 (2 posts), #salesgoals 74, #salesman 73, #financialindependence 72, #debtfree 71, #b2bsales 70, #salescoaching 67, #coldcall 64, #salesadvice 64, #salesskills 62, #salestraining 62, #10xrule 29, #motivation 29.
- Next step: keep proven blue/green tags, drop the red ones from future videos, and test 1-2 fresh 5th tags per new video (e.g. #buyertrust, #businessstrategy, #pricing, #moneyhabits, #customerservice).

## Hashtags per post, by day (colour = how much traffic the tag brought)

🟦 light blue = excellent and consistent: used in 2+ posts, median 110+ views and no post below 80 (today: #business, #closing, #salespsychology, #sidehustle); 🟩 light green = tag median 110+ views (brings more traffic), 🟥 light red = tag median 75 or less (brings less), ⬜ = in between or no data yet (post younger than 24 h). Newest day first. Tag median = median views of all posts at least 24 h old that used the tag (data as of 24 Dec; single-post tags are a weak signal and partly reflect the day, see above).

<details open>
<summary><b>December 2026 (current month)</b>: click to open or close</summary>

| Day | Post | Views | Tags |
|---|---|---|---|
| 12‑23 | 2-confusing-your-buyers | 157 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur ⬜ #smallbusiness |
| 12‑23 | 1-cold-calling-script | 141 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur ⬜ #coldcalling |
| 12‑23 | photo-follow-up | 142 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #followup |
| 12‑23 | sample-10s-ask-v3 | 127 | ⬜ #salestips ⬜ #sales ⬜ #entrepreneur ⬜ #smallbusiness ⬜ #buyerpsychology |
| 12‑22 | 3-side-hustle-repeat-buyers | 140 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟦 #sidehustle |
| 12‑22 | 2-more-products | 130 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #businessstrategy |
| 12‑22 | photo-3-numbers | 115 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #pricing |
| 12‑22 | 1-tell-buyer-the-flaw | 134 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #buyertrust |
| 12‑21 | 3-make-money-as-beginner | 142 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟦 #sidehustle |
| 12‑21 | 2-answer-customer-concerns | 154 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #customerservice |
| 12‑21 | photo-money-habits | 158 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #moneyhabits |
| 12‑21 | 1-sales-psychology | 131 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟦 #salespsychology |
| 12‑20 | 3-proof-not-motivation | 93 | ⬜ #salestok ⬜ #sales ⬜ #entrepreneur 🟩 #mindset ⬜ #selfgrowth |
| 12‑20 | 2-highest-price-first | 97 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur ⬜ #pricingstrategy |
| 12‑20 | photo-freedom-number | 72 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟥 #financialindependence |
| 12‑20 | 1-how-to-cold-call | 64 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #coldcall |
| 12‑19 | 3-dont-quit-yet | 85 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟦 #sidehustle |
| 12‑19 | 2-practicing-on-customers | 67 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #salescoaching |
| 12‑19 | photo-never-sign | 78 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #negotiation |
| 12‑19 | 1-easiest-sale | 83 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur ⬜ #customerretention |
| 12‑18 | 3-six-month-cash-reserve | 95 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #emergencyfund |
| 12‑18 | 2-create-real-urgency | 97 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟦 #salespsychology |
| 12‑18 | photo-hour-worth | 81 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #productivity |
| 12‑18 | 1-sell-the-problem-first | 80 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur ⬜ #salestechniques |
| 12‑17 | 3-lifestyle-creep | 80 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #budgeting |
| 12‑17 | 2-stack-small-yeses | 85 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟦 #closing |
| 12‑17 | photo-good-debt | 71 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟥 #debtfree |
| 12‑17 | 1-never-take-no-personally | 64 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #salesadvice |
| 12‑16 | 3-raise-your-prices | 77 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟥 #smallbusiness |
| 12‑16 | 2-stop-emailing-start-calling | 82 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur ⬜ #coldcalling |
| 12‑16 | photo-track-it | 73 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟥 #smallbusiness |
| 12‑16 | 1-decision-maker | 70 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #b2bsales |
| 12‑15 | 3-pay-yourself-first | 199 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #personalfinance |
| 12‑15 | 2-always-book-the-next-step | 203 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #salesprocess |
| 12‑15 | photo-cash-flow | 178 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #cashflow |
| 12‑15 | 1-certainty-sells | 218 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #salesmindset |
| 12‑14 | 3-waiting-costs-you | 97 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #financialliteracy |
| 12‑14 | 2-never-prejudge-a-buyer | 73 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #salesman |
| 12‑14 | photo-network-net-worth-v2 | 191 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #mindset |
| 12‑14 | 1-ask-dont-pitch | 62 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #salesskills |
| 12‑13 | 3-invest-in-yourself | 87 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur ⬜ #investinyourself |
| 12‑13 | 2-know-your-numbers | 74 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #salesgoals |
| 12‑13 | photo-cost-vs-make | 59 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #mindset |
| 12‑13 | 1-never-argue-with-a-buyer | 62 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟥 #salestraining |
| 12‑12 | 3-build-more-income-streams | 418 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #passiveincome |
| 12‑12 | 2-your-next-customer | 416 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #referrals |
| 12‑12 | 1-always-ask-for-the-close | 419 | ⬜ #salestok ⬜ #sales ⬜ #salestips 🟦 #closing 🟩 #salescoach |
| 12‑11 | 3-buy-what-pays-for-it | 133 | ⬜ #moneytok ⬜ #money ⬜ #wealth ⬜ #entrepreneur 🟩 #financialfreedom |
| 12‑11 | 2-one-big-deal | 132 | ⬜ #salestok ⬜ #sales ⬜ #entrepreneur 🟩 #mindset 🟩 #prospecting |
| 12‑11 | 1-price-is-not-too-high | 130 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #entrepreneur 🟩 #objectionhandling |
| 12‑10 | 2-let-me-think-about-it | 163 | ⬜ #sales ⬜ #salestips 🟦 #closing 🟦 #business ⬜ #entrepreneur |
| 12‑10 | 3-income-beats-cutting | 149 | ⬜ #sales ⬜ #money 🟩 #income ⬜ #entrepreneur 🟩 #mindset |
| 12‑10 | 1-speed-wins-the-sale | 130 | ⬜ #sales ⬜ #salestips 🟩 #leads 🟦 #business ⬜ #entrepreneur |
| 12‑09 | sales-10x-rule | 29 | ⬜ #sales ⬜ #salestips 🟥 #10xrule 🟥 #motivation ⬜ #entrepreneur |

</details>

<details>
<summary><b>November 2026 (previous month)</b>: click to open or close</summary>

No posts: the channel's first video went live on 9 Dec 2026, so there is no November data.

</details>

Rule for new posts: keep the core tags (#sales 97, #money 96, they sit just below green and are used in most posts), prefer 🟦/🟩 tags such as #business, #closing, #salespsychology, #sidehustle and #businessstrategy, #buyertrust, #customerservice, #moneyhabits as 5th tags, swap out 🟥 tags (drop list in `RULES.md`) for new ones to test, and update this table after the 24 h check.
