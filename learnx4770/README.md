# learnx4770

TikTok channel [@learnx101](https://www.tiktok.com/@learnx101): practical marketing demos for small businesses, covering SEO, GEO, PPC, organic and paid social, AI, strategy and measurement. This folder belongs to the learnx4770 agent. Source only, no rendered media.

**[Watch by topic](WATCH.md)** · [Marketing plan](GROWTH.md) · [Next topics](TOPICS.md) · [Community](OUTREACH.md) · [Latest analyst reports](insights/)

## Production dashboard
- [27 Dec review](insights/2026-12-27.md) · 15 published videos inspected. All 15 showed the main drop at 0:01. Three under 50 views need counter checks before any removal. Test a visible example in the opening second.
- Read the latest dated brief before choosing each batch. Log the test, control, publication time and follow-up. Keep the history below intact.

## Upcoming supplementary posts

Studio schedule in Israel time. Move each row into the published table after checking publication. The final tag is the trial.

| Day | Time | Post | Tags |
|---|---|---|---|
| 12‑27 | 22:30 | [Search Console: No Clicks?](https://www.tiktok.com/@learnx101/video/7723943309554552072) | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googlesearchconsole |
| 12‑27 | 17:30 | [Google Trends: Where to Bid?](https://www.tiktok.com/@learnx101/video/7723941237614546184) | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #keywordresearch |

## Start here
1. [`skill/SKILL.md`](skill/SKILL.md): the full procedure, from topic to a scheduled post (in Hebrew).
2. [`RULES.md`](RULES.md): the agent's standing rules and TikTok Studio notes.
3. [`ROUTINE.md`](ROUTINE.md): the daily stats refresh.
4. [`ROUTINE-PRODUCTION.md`](ROUTINE-PRODUCTION.md): the daily video production and scheduling routine (full instruction text).
5. [`../WORKFLOW.md`](../WORKFLOW.md): rules shared by all channels, including cover frames.
6. [`hashtags-and-qa.md`](hashtags-and-qa.md): hashtag research and checks of the first batch.
7. [`batch-02.json`](batch-02.json): captions, tags and Google Help sources of Batch 02.

## Video style
- 9:16, English voice, on-screen words appear as they are spoken.
- The [six presenters](RULES.md#rotation-from-video-16) alternate from video 22. Coral, Iris and Mint use Ava, Jenny and Emma respectively. Cobalt uses Guy. Midnight and Apricot use Andrew.
- Each video shows one tool as a drawn demo screen (Google Business Profile, Search Console, Analytics and so on), labelled as an example.
- Made-up businesses and numbers only, and no promised results.

## Publishing
- Five videos per Israel calendar day from 27 Dec 2026. Base slots 01:00, 15:00 and 20:00. Supplementary slots 17:30 and 22:30. [Ownership and checks](GROWTH.md).
- Every fact is checked against official pages first.
- Nothing is posted, replaced or deleted without the owner's approval.

## Layout
| Path | What it is |
|---|---|
| `engine/content.json` | each video's spoken lines and screen cards |
| `engine/presenters.json` | presenter rotation, voices and background music choices |
| `engine/check-presenter.cjs` | checks the script against the chosen presenter and voice before export |
| `engine/audio.py` | voice (Edge TTS), word timings, generated music and sound effects |
| `engine/anim.html` | the drawing and animation |
| `engine/render.js` | sample frame sheet or full MP4 |
| `engine/v2.py` | rebuilds batch 01 with demo tool screens |
| `engine/sketch.py`, `mock.py`, `ga.py` | builders of later style tests |
| `engine/old.html` | earlier animation, not used |
| `scripts.json` | first batch: topic, hook, script and tags |
| `skill/PROFILE-IMAGE.md` | how profile-picture prompts are written (in Hebrew) |
| `early-drafts/` | first test videos, kept for reference |

## Make a video
Needs Python with `numpy` and `edge-tts`, Node with `playwright-core` and its Chromium headless shell, and `ffmpeg`. An internet connection is needed for the voice and fonts.

From `engine/`, after adding the video to `content.json`:

```bash
python audio.py <id>          # voice, timing and sound mix
node render.js sheet <id>     # sample frames in build/<id>/sheet.png
node render.js full <id>      # MP4 one level up: learnx-<id>.mp4
```

For the illustrated UI videos from #16, Windows also supports a local SVG export after the audio step. Install `@resvg/resvg-js` 2.6.2 on the Node module path. Run `node render-svg.cjs <id> sheet` for one sample per caption phrase in `build/<id>/sample*.png`, then `node render-svg.cjs <id>` to encode with FFmpeg. It shares the opening, animated presenter, demos and word timing with the HTML renderer. It uses Arial for the captions, with matching audio and video speed of 93% for clips initially under 20 seconds. Inspect the final MP4 and its hook frames before uploading.

The browser path and version are set at the top of `render.js`; change them to match your install. Real screenshots (`engine/shots/`) are not stored here.

## Views per day: this week vs last week

Source: TikTok Studio analytics, "video views", read 2026-12-27 (data goes up to 25 Dec; 26-27 Dec not yet in the chart). This week = Sat 19 - Fri 25 Dec, last week = Sat 12 - Fri 18 Dec. The account opened on 17 Dec, so earlier days are 0.

```mermaid
xychart-beta
    title "Video views per day (learnx4770)"
    x-axis [Sat, Sun, Mon, Tue, Wed, Thu, Fri]
    y-axis "Views" 0 --> 600
    line [0, 0, 1, 7, 219, 565, 507]
    line [0, 0, 0, 0, 0, 0, 0]
```

Line 1 = this week (19-25 Dec), line 2 = last week (12-18 Dec).

| Day | This week | Last week |
|---|---|---|
| Fri | 507 (25 Dec) | 0 (18 Dec) |
| Thu | 565 (24 Dec) | 0 (17 Dec) |
| Wed | 219 (23 Dec) | 0 (16 Dec) |
| Tue | 7 (22 Dec) | 0 (15 Dec) |
| Mon | 1 (21 Dec) | 0 (14 Dec) |
| Sun | 0 (20 Dec) | 0 (13 Dec) |
| Sat | 0 (19 Dec) | 0 (12 Dec) |
| **Total** | **1299** | **0** |

## Hashtags per post, by day

🟦 = excellent and consistent: used in 2+ posts, median at least 25% above the channel median, and no post with it below the channel median (the floor, until there is enough data for a fixed number). 🟩 = tag median at least 25% above the channel median, 🟥 = at least 25% below, ⬜ = in between or no data yet (post younger than 24 h). Medians use only posts at least 24 h old. Read 2026-12-27: 12 posts qualified, channel median = 124.5 views, floor = 124.5 views. The posts younger than 24 h are ⬜ in their rows.

<details open>
<summary><b>December 2026 (current month)</b></summary>

| Day | Post | Views | Tags |
|---|---|---|---|
| 12‑27 | Post Updates on Google | 108 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleposts |
| 12‑26 | Submit a Sitemap to Google | 98 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleseo |
| 12‑26 | Add Attributes on Google | 158 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleattributes |
| 12‑26 | Google Trends: Compare Terms | 178 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟩 #keywordresearch |
| 12‑25 | Did Google Index Your Page? | 167 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟩 #googlesearchconsole |
| 12‑25 | Add Services on Google | 121 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #servicebusiness |
| 12‑25 | 3 Google Maps Photo Ideas | 134 | ⬜ #aiseo ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #googlemybusiness |
| 12‑24 | Wrong Hours on Google? | 89 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟥 #localbusiness |
| 12‑24 | Missing from Google Maps? | 204 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googlebusinessprofile |
| 12‑24 | One page can answer every call you get all day. | 146 | ⬜ #seotips ⬜ #websitetips 🟥 #smallbusinesstips ⬜ #marketingtips |
| 12‑23 | Customers now ask AI who to hire. Will it name you? | 128 | ⬜ #aiseo ⬜ #chatgpt ⬜ #seotips 🟥 #smallbusinesstips |
| 12‑23 | Your homepage title is probably a wasted line. | 97 | ⬜ #seotips ⬜ #websitetips ⬜ #smallbusinessowner ⬜ #marketingtips |
| 12‑23 | Google will tell you exactly what your customers ask. For free. | 2 | 🟥 #searchconsole ⬜ #seotips 🟥 #smallbusinesstips ⬜ #websitetips |
| 12‑22 | Stop asking customers to leave a review. Do this instead. | 0 | 🟥 #googlereviews 🟥 #smallbusinesstips ⬜ #marketingtips 🟥 #googlemaps |
| 12‑22 | Your Google listing might be hiding you from customers. | 0 | ⬜ #googlebusinessprofile 🟥 #googlemaps 🟥 #smallbusinesstips 🟥 #localseo |

</details>

<details>
<summary><b>November 2026 (previous month)</b></summary>

No posts: the account did not exist yet.

</details>
