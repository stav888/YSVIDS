# salsy441: daily English business shorts for the TikTok channel Salsy (@salsy441)

Everything an OpenBot agent needs to continue the Salsy channel. Each day: 3 short videos (9:16, built in code, no paid tools) + 1 photo post, scheduled in TikTok Studio, + 1 story image that a person posts from the phone. English only. Source only: no videos, audio, images or account data are stored here.
Shared rules for all channels: [`../WORKFLOW.md`](../WORKFLOW.md) (cover frame, scheduling, quality). Repo overview: [`../README.md`](../README.md).

## Start here
1. [`daily-sales/PLAYBOOK.md`](daily-sales/PLAYBOOK.md): the full daily procedure (topic, hook, script, render, QA, caption, cover, scheduling). It is the source of truth.
2. [`AGENTS.md`](AGENTS.md): rules the agent follows (English only, free tools only, never publish, upload or pay without approval).
3. `daily-sales/week-plan.md`, `search-topics.md`, `topics-log.md`: what to make next and what was already made.
4. `daily-sales/tags-results.csv`, `retention.csv`, `GROWTH-STRATEGY.md`: results and the plan to grow views.

## Current style (story counter, approved 2026-12-29)
- How to make it: [story-counter/README.md](story-counter/README.md). 13.8 s, black and white, faceless figure at a desk, big example money counter, hook on screen from frame 0, voice and short captions.
- One JSON spec per video in `story-counter/specs/`; `make.py` builds voice and picture (voice-only audio). Music is never made by us: after upload, pick a sound from TikTok's library (hard rule, `RULES.md`).
- Always keep the `EXAMPLE` label and the disclaimer. Log `style: story-counter` in `topics-log.md`.
- Older styles (stick v2, light vector `engine.py`) are no longer used for daily videos.

## Daily routine
- Topics come from real TikTok search demand (Creator Search Insights), each video targets one phrase.
- 3 videos in the windows 07:00-09:00, 11:00-13:30 and 14:30-16:50 New York time, at non-round minutes, same Israel calendar day. Quick content check OFF. 1 photo post between video 1 and 2 (or 2 and 3).
- The story image is prepared by the agent; a person posts it from a phone (stories cannot be posted from a computer).
- Captions: English title + exactly 5 English hashtags, chosen and learned from `tags-results.csv`.

## Layout
| Path | What it is |
|---|---|
| `daily-sales/PLAYBOOK.md` | daily procedure |
| `story-counter/` | the current video style: `make.py`, `render.py`, `specs/` |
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
2. Copy a spec in `story-counter/specs/` and write the hook, 6 voice lines, captions and numbers.
3. `python -B make.py specs/<name>.json <output-folder>` in `story-counter/`.
4. Check the 5-frame contact sheet.
5. Full rules: [story-counter/README.md](story-counter/README.md).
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

Source: TikTok Studio analytics, "video views", read 2027-01-02 (data goes up to 30 Dec; 31 Dec and 1 Jan are not counted by TikTok yet). This week = Thu 24 - Wed 30 Dec, last week = Thu 17 - Wed 23 Dec. The channel's first views are on 9 Dec. The 28 Dec (~1K), 29 Dec (~1.5K) and 30 Dec (~1.4K) values are rounded by TikTok. Update this block when new data is read.

```mermaid
xychart-beta
    title "Video views per day (Salsy)"
    x-axis [Thu, Fri, Sat, Sun, Mon, Tue, Wed]
    y-axis "Views" 0 --> 1800
    line [278, 592, 610, 478, 1000, 1500, 1400]
    line [441, 425, 393, 369, 593, 623, 680]
```
Tables list the newest day first (DESC); charts run left to right in time. Line 1 = this week (24-30 Dec), line 2 = last week (17-23 Dec).

| Day | This week | Last week |
|---|---|---|
| Wed | ~1,400 (30 Dec) | 680 (23 Dec) |
| Tue | ~1,500 (29 Dec) | 623 (22 Dec) |
| Mon | ~1,000 (28 Dec) | 593 (21 Dec) |
| Sun | 478 (27 Dec) | 369 (20 Dec) |
| Sat | 610 (26 Dec) | 393 (19 Dec) |
| Fri | 592 (25 Dec) | 425 (18 Dec) |
| Thu | 278 (24 Dec) | 441 (17 Dec) |
| **Total** | **~5,858** | **3,524** |

This week is up about 66% from last week. The last three counted days (28-30 Dec, ~1,000 to ~1,500) are far above the 370-690 of most earlier days.

## Which hashtags worked, by publish day

Source: `daily-sales/tags-results.csv`, last check per post (latest check 2 Jan 2027). Views per post, by the day the post went live. "Sales" posts use #salestok/#sales/#salestips, "money" posts use #moneytok/#money/#wealth. Caution: older posts have had more time to collect views, so the last days look lower only because they are younger (the 1 Jan posts are under 24 h old). Five weak posts (9 and 30 Dec) were removed and re-uploaded; their last numbers are kept here. On 10 Dec and 24 Dec no money-only post existed (shown as none). Photo posts are marked (photo).

| Day | Sales posts (views) | Money posts (views) |
|---|---|---|
| 1 Jan | 129, 90, 80, 80 | 235 (photo), 78 |
| 31 | 214 (photo), 84 | 100, 81 |
| 30 | 425 (photo), 12, 0 | 3 (photo), 0 |
| 29 | 484, 148 | 358, 350 (photo), 181 |
| 28 | 415, 365 | 416 (photo), 395 |
| 27 | 124, 115 | 134 (photo), 119 |
| 26 | 138, 133 | 152 (photo), 127 |
| 25 | 140, 134 | 149, 140 (photo) |
| 24 | 143 | none |
| 23 | 157, 144, 127 | 142 (photo) |
| 22 | 136, 130 | 140, 115 (photo) |
| 21 | 154, 131 | 158 (photo), 142 |
| 20 | 97, 93, 65 | 72 (photo) |
| 19 | 83, 67 | 85, 78 (photo) |
| 18 | 97, 80 | 95, 82 (photo) |
| 17 | 85, 64 | 80, 71 (photo) |
| 16 | 82, 70 | 77, 73 (photo) |
| 15 | 218, 203 | 199, 178 (photo) |
| 14 | 73, 62 | 191 (photo), 97 |
| 13 | 76, 62 | 87, 59 (photo) |
| 12 | 419, 416 | 418 |
| 11 | 132, 130 | 133 |
| 10 | 164, 149, 130 | none |
| 9 | 29 | none |

### What the numbers say

- The four weak posts of 30 Dec and the 9 Dec post were re-uploaded in new styles. The first one live (1 Jan 18:15, chat story) has 129 views in under 24 h; the old version had 12.
- The 1 Jan posts have 78-235 views in under 24 h. The best is the 16:55 photo post about tax money (235).
- The 29 Dec posts kept growing: the "first 100 calls" post went from 369 to 484.
- #followup and #personalfinance are newly blue (2 posts each). #objectionhandling moved from green to grey.
- Highest median views per tag, posts at least 24 h old (single-post tags are a weak signal): #gong 425 (1), #salescoach 419 (1), #passiveincome 418 (1), #referrals 416 (1), #paymyselffirst 350 (1), #closing 289.5 (4), #salesmindset 218 (1), #salesprocess 203 (1), #followup 178 (2), #moneyhabits 158 (1), #financialfreedom 157 (2), #customerservice 154 (1).
- Weakest (median 75 or less, red): #10xrule 29, #b2bsales 70, #coldcall 65, #debtfree 71, #financialindependence 72, #motivation 29, #salesadvice 64, #salescoaching 67, #salesman 73, #salesskills 62, #salestraining 62. #salesgoals (76) is grey.
- Test tags from 27 Dec (#highticketsales 114, #financialgoals 119, #salarynegotiation 124) are still green (single posts, weak signal).
- Next step: keep proven blue/green tags, drop the red ones from future videos, and test 1-2 fresh 5th tags per new video.

## Hashtags per post, by day (colour = how much traffic the tag brought)

🟦 light blue = excellent and consistent: used in 2+ posts, median 110+ views and no post below 80 (today: #business, #buyerpsychology, #closing, #financialfreedom, #followup, #personalfinance, #salespsychology, #sidehustle); 🟩 light green = tag median 110+ views; 🟥 light red = tag median 75 or less; ⬜ = in between or no data yet (post younger than 24 h). Tag median = median views of all posts at least 24 h old that used the tag (data as of 2 Jan 2027; single-post tags are a weak signal). Newest day first.

<details open>
<summary><b>January 2027 (current month)</b>: click to open or close</summary>

| Day | Post | Views | Tags |
|---|---|---|---|
| 01‑01 | fix-complaint-before-ads | 80 | ⬜ #salestok ⬜ #sales ⬜ #entrepreneur ⬜ #smallbusiness ⬜ #businessstrategy |
| 01‑01 | one-message-quiz | 80 | ⬜ #salestok ⬜ #sales ⬜ #marketingtips ⬜ #smallbusiness ⬜ #entrepreneur |
| 01‑01 | charge-for-the-free-favor | 78 | ⬜ #moneytok ⬜ #money ⬜ #sidehustle ⬜ #entrepreneur ⬜ #income |
| 01‑01 | ten-calls-chat | 129 | ⬜ #salestok ⬜ #sales ⬜ #salestips ⬜ #coldcalling ⬜ #followup |
| 01‑01 | photo-tax-share-same-day | 235 | ⬜ #moneytok ⬜ #money ⬜ #entrepreneur ⬜ #cashflow ⬜ #smallbusiness |
| 01‑01 | show-total-price-early | 90 | ⬜ #salestok ⬜ #sales ⬜ #entrepreneur ⬜ #smallbusiness ⬜ #buyerpsychology |

</details>

<details>
<summary><b>December 2026 (previous month)</b>: click to open or close</summary>

| Day | Post | Views | Tags |
|---|---|---|---|
| 12‑31 | know-your-number | 100 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #personalfinance |
| 12‑31 | first-sale-not-website | 81 | 🟩 #moneytok 🟩 #money 🟦 #sidehustle 🟩 #entrepreneur ⬜ #makemoneyonline |
| 12‑31 | photo-book-next-date | 214 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟦 #followup |
| 12‑31 | one-objection-a-week | 84 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur ⬜ #objectionhandling |
| 12‑30 | one-message-marketing (removed, re-uploaded) | 0 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #smallbusiness |
| 12‑30 | buffer-before-last-card (removed, re-uploaded) | 0 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #savingmoney |
| 12‑30 | photo-invoice-same-day (removed, re-uploaded) | 3 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #cashflow |
| 12‑30 | ten-calls-before-email (removed, re-uploaded) | 12 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #coldcalling |
| 12‑30 | photo-cold-call-opener | 425 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #coldcalling 🟩 #gong |
| 12‑29 | stop-looking-rich | 181 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #financialfreedom |
| 12‑29 | affiliate-marketing-for-beginners | 148 | 🟩 #affiliate |
| 12‑29 | first-100-calls | 484 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #coldcalling |
| 12‑29 | photo-pay-yourself-first | 350 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #paymyselffirst |
| 12‑29 | networth-first-10k | 358 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑28 | 3-beginner-savings-one-bill | 395 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #savingmoney |
| 12‑28 | 2-simple-sales-tactics-for-shops | 365 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #smallbusiness |
| 12‑28 | photo-sell-certainty | 416 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑28 | 1-sales-closing-techniques-start-date | 415 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟦 #closing |
| 12‑27 | 1-high-ticket-smaller-first-step | 115 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #highticketsales |
| 12‑27 | 2-personal-financial-goals-weekly | 119 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #financialgoals |
| 12‑27 | photo-charge-for-outcome | 134 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑27 | 1-ask-for-a-raise-with-proof | 124 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #salarynegotiation |
| 12‑26 | 3-three-budget-numbers | 127 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #savingmoney |
| 12‑26 | 2-repeat-three-words | 133 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #persuasion |
| 12‑26 | photo-deposit-first | 152 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑26 | 1-too-many-choices | 138 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #consumerpsychology |
| 12‑25 | 3-save-one-dollar | 149 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑25 | 2-stop-saying-yes | 134 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #smallbusiness |
| 12‑25 | photo-debt-first | 140 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑25 | 1-pitch-too-long | 140 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #mindset |
| 12‑24 | show-price-then-sell | 143 | 🟩 #salestips 🟩 #sales 🟩 #entrepreneur 🟩 #smallbusiness 🟦 #buyerpsychology |
| 12‑23 | 2-confusing-your-buyers | 157 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #smallbusiness |
| 12‑23 | 1-cold-calling-script | 144 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #coldcalling |
| 12‑23 | photo-follow-up | 142 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #followup |
| 12‑23 | sample-10s-ask-v3 | 127 | 🟩 #salestips 🟩 #sales 🟩 #entrepreneur 🟩 #smallbusiness 🟦 #buyerpsychology |
| 12‑22 | 3-side-hustle-repeat-buyers | 140 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #sidehustle |
| 12‑22 | 2-more-products | 130 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #businessstrategy |
| 12‑22 | photo-3-numbers | 115 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #pricing |
| 12‑22 | 1-tell-buyer-the-flaw | 136 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #buyertrust |
| 12‑21 | 3-make-money-as-beginner | 142 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #sidehustle |
| 12‑21 | 2-answer-customer-concerns | 154 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #customerservice |
| 12‑21 | photo-money-habits | 158 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #moneyhabits |
| 12‑21 | 1-sales-psychology | 131 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟦 #salespsychology |
| 12‑20 | 3-proof-not-motivation | 93 | 🟩 #salestok 🟩 #sales 🟩 #entrepreneur 🟩 #mindset ⬜ #selfgrowth |
| 12‑20 | 2-highest-price-first | 97 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur ⬜ #pricingstrategy |
| 12‑20 | photo-freedom-number | 72 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟥 #financialindependence |
| 12‑20 | 1-how-to-cold-call | 65 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #coldcall |
| 12‑19 | 3-dont-quit-yet | 85 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #sidehustle |
| 12‑19 | 2-practicing-on-customers | 67 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #salescoaching |
| 12‑19 | photo-never-sign | 78 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #negotiation |
| 12‑19 | 1-easiest-sale | 83 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur ⬜ #customerretention |
| 12‑18 | 3-six-month-cash-reserve | 95 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #emergencyfund |
| 12‑18 | 2-create-real-urgency | 97 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟦 #salespsychology |
| 12‑18 | photo-hour-worth | 82 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #productivity |
| 12‑18 | 1-sell-the-problem-first | 80 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur ⬜ #salestechniques |
| 12‑17 | 3-lifestyle-creep | 80 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #budgeting |
| 12‑17 | 2-stack-small-yeses | 85 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟦 #closing |
| 12‑17 | photo-good-debt | 71 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟥 #debtfree |
| 12‑17 | 1-never-take-no-personally | 64 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #salesadvice |
| 12‑16 | 3-raise-your-prices | 77 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #smallbusiness |
| 12‑16 | 2-stop-emailing-start-calling | 82 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #coldcalling |
| 12‑16 | photo-track-it | 73 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #smallbusiness |
| 12‑16 | 1-decision-maker | 70 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #b2bsales |
| 12‑15 | 3-pay-yourself-first | 199 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #personalfinance |
| 12‑15 | 2-always-book-the-next-step | 203 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #salesprocess |
| 12‑15 | photo-cash-flow | 178 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #cashflow |
| 12‑15 | 1-certainty-sells | 218 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #salesmindset |
| 12‑14 | 3-waiting-costs-you | 97 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #financialliteracy |
| 12‑14 | 2-never-prejudge-a-buyer | 73 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #salesman |
| 12‑14 | photo-network-net-worth-v2 | 191 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑14 | 1-ask-dont-pitch | 62 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #salesskills |
| 12‑13 | 3-invest-in-yourself | 87 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur ⬜ #investinyourself |
| 12‑13 | 2-know-your-numbers | 76 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur ⬜ #salesgoals |
| 12‑13 | photo-cost-vs-make | 59 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #mindset |
| 12‑13 | 1-never-argue-with-a-buyer | 62 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟥 #salestraining |
| 12‑12 | 3-build-more-income-streams | 418 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟩 #passiveincome |
| 12‑12 | 2-your-next-customer | 416 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur 🟩 #referrals |
| 12‑12 | 1-always-ask-for-the-close | 419 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟦 #closing 🟩 #salescoach |
| 12‑11 | 3-buy-what-pays-for-it | 133 | 🟩 #moneytok 🟩 #money 🟩 #wealth 🟩 #entrepreneur 🟦 #financialfreedom |
| 12‑11 | 2-one-big-deal | 132 | 🟩 #salestok 🟩 #sales 🟩 #entrepreneur 🟩 #mindset 🟩 #prospecting |
| 12‑11 | 1-price-is-not-too-high | 130 | 🟩 #salestok 🟩 #sales 🟩 #salestips 🟩 #entrepreneur ⬜ #objectionhandling |
| 12‑10 | 2-let-me-think-about-it | 164 | 🟩 #sales 🟩 #salestips 🟦 #closing 🟦 #business 🟩 #entrepreneur |
| 12‑10 | 3-income-beats-cutting | 149 | 🟩 #sales 🟩 #money 🟩 #income 🟩 #entrepreneur 🟩 #mindset |
| 12‑10 | 1-speed-wins-the-sale | 130 | 🟩 #sales 🟩 #salestips 🟩 #leads 🟦 #business 🟩 #entrepreneur |
| 12‑09 | sales-10x-rule (removed, re-uploaded) | 29 | 🟩 #sales 🟩 #salestips 🟥 #10xrule 🟥 #motivation 🟩 #entrepreneur |

</details>

Rule for new posts: keep the core tags (#sales and #money, used in most posts), prefer 🟦/🟩 tags as 5th tags, swap out 🟥 tags (drop list in `RULES.md`) for new ones to test, and update this table after the 24 h check.
