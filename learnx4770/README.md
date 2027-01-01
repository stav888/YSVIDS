# learnx4770

TikTok channel [@learnx101](https://www.tiktok.com/@learnx101): practical marketing demos for small businesses, covering SEO, GEO, PPC, organic and paid social, AI, strategy and measurement. This folder belongs to the learnx4770 agent. Source only, no rendered media.

**[Watch by topic](WATCH.md)** · [Marketing plan](GROWTH.md) · [Next topics](TOPICS.md) · [Community](OUTREACH.md) · [Latest analyst reports](insights/)

## Production dashboard
- [31 Dec analyst brief](insights/2026-12-31.md) · 30 mature posts, median 124 views; the 3 under 50 views (2, 0, 0) stay held for counter and reach checks. [30 Dec retention capture](insights/retention-2026-12-30.md) and earlier [reports](insights/) remain available.
- 1 Jan stats check · 36 published posts, no scheduled posts, 3 strictly under 50 views (2, 0, 0) held for counter and reach checks; nothing deleted. Latest [retention and analyst reports](insights/) stay linked here.
- Read the latest dated brief before choosing each batch. Log the test, control, publication time and follow-up. Keep the history below intact.

## Upcoming supplementary posts

Studio showed no scheduled posts on 1 Jan. Move each row into the published table after checking publication. The final tag is the trial.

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
- Nothing is posted, replaced or deleted without the owner's approval, except the owner's standing 24-hour rule for 50 views or fewer in [weak reach](GROWTH.md#investigate-weak-reach).

## Layout
| Path | What it is |
|---|---|
| `engine/content.json` | each video's spoken lines and screen cards |
| `engine/presenters.json` | presenter rotation and voices (background music is a TikTok sound, see RULES) |
| `engine/check-presenter.cjs` | checks the script against the chosen presenter and voice before export |
| `engine/audio.py` | voice (Edge TTS) and word timings. Generated music is not used (see RULES, Sound) |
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

Source: TikTok Studio analytics, "video views", read 2027-01-01 (data goes up to 30 Dec; 31 Dec - 1 Jan not yet in the chart). This week = the last 7 days, Thu 24 - Wed 30 Dec; last week = Thu 17 - Wed 23 Dec (Studio showed no data before 21 Dec, so earlier days are 0).

```mermaid
xychart-beta
    title "Video views per day (learnx4770)"
    x-axis [Thu, Fri, Sat, Sun, Mon, Tue, Wed]
    y-axis "Views" 0 --> 1200
    line [565, 507, 600, 655, 937, 799, 678]
    line [0, 0, 0, 0, 1, 7, 219]
```

Line 1 = this week (24-30 Dec), line 2 = last week (17-23 Dec).

| Day | This week | Last week |
|---|---|---|
| Wed | 678 (30 Dec) | 219 (23 Dec) |
| Tue | 799 (29 Dec) | 7 (22 Dec) |
| Mon | 937 (28 Dec) | 1 (21 Dec) |
| Sun | 655 (27 Dec) | 0 (20 Dec) |
| Sat | 600 (26 Dec) | 0 (19 Dec) |
| Fri | 507 (25 Dec) | 0 (18 Dec) |
| Thu | 565 (24 Dec) | 0 (17 Dec) |
| **Total** | **4741** | **227** |

## Hashtags per post, by day

🟦 = excellent and consistent: used in 2+ posts, median at least 25% above the channel median, and no post with it below the channel median (the floor, until there is enough data for a fixed number). 🟩 = tag median at least 25% above the channel median, 🟥 = at least 25% below, ⬜ = in between or no data yet (post younger than 24 h). Medians use only posts at least 24 h old. Read 2027-01-01: 33 posts qualified, channel median = 122 views, floor = 122 views. The 3 posts younger than 24 h are ⬜ in their rows.

<details open>
<summary><b>January 2027 (current month)</b></summary>

| Day | Post | Views | Tags |
|---|---|---|---|
| 01‑01 | Use Search Console Removals | 76 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #seotroubleshooting |

</details>

<details>
<summary><b>December 2026 (previous month)</b></summary>

| Day | Post | Views | Tags |
|---|---|---|---|
| 12‑31 | Fix Duplicate Page Titles | 180 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #websiteseo |
| 12‑31 | Write Clear Answers for AI | 110 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #contentstrategy |
| 12‑31 | GA4 Key Events by Channel | 112 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleanalytics |
| 12‑30 | Add Author to Google Search | 94 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #eeat |
| 12‑30 | Search Console: 404 Pages | 93 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #technicalseo |
| 12‑30 | Which Ad Wins Bookings? | 104 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #leadgeneration |
| 12‑29 | Show Snapchat Offers Early: put the offer in frame one. | 86 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟥 #snapchatads |
| 12‑29 | Structure Answers for AI Overviews | 163 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #chatgpt |
| 12‑29 | Trim LinkedIn Lead Forms: ask only what you need. | 119 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #linkedinads |
| 12‑29 | Find Questions in Search Console | 125 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleseo |
| 12‑29 | Calculate Cost Per Qualified Lead | 76 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟥 #googleads |
| 12‑28 | Turn Comments Into Demos | 160 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟩 #tiktokmarketing |
| 12‑28 | Check Your ChatGPT Sources | 84 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #chatgpt |
| 12‑28 | Google Ads: Spot Wasted Clicks | 82 | 🟥 #googleads ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner |
| 12‑28 | Can Google Read Your Pricing? | 215 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleseo |
| 12‑28 | Add Products on Google | 130 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleproducts |
| 12‑27 | Search Console: No Clicks? | 127 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googlesearchconsole |
| 12‑27 | Check Google Core Web Vitals | 74 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟥 #seoperformance |
| 12‑27 | Google Trends: Where to Bid? | 128 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟦 #keywordresearch |
| 12‑27 | Add Service Areas on Google | 110 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #serviceareabusiness |
| 12‑27 | Post Updates on Google | 154 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟩 #googleposts |
| 12‑26 | Submit a Sitemap to Google | 123 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googleseo |
| 12‑26 | Add Attributes on Google | 187 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟩 #googleattributes |
| 12‑26 | Google Trends: Compare Terms | 179 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟦 #keywordresearch |
| 12‑25 | Did Google Index Your Page? | 167 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googlesearchconsole |
| 12‑25 | Add Services on Google | 122 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #servicebusiness |
| 12‑25 | 3 Google Maps Photo Ideas | 134 | ⬜ #seotips ⬜ #websitetips ⬜ #aiseo ⬜ #marketingtips ⬜ #googlemybusiness |
| 12‑24 | Wrong Hours on Google? | 89 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner 🟥 #localbusiness |
| 12‑24 | Missing from Google Maps? | 204 | ⬜ #seotips ⬜ #websitetips ⬜ #marketingtips ⬜ #smallbusinessowner ⬜ #googlebusinessprofile |
| 12‑24 | One page can answer every call you get all day. | 147 | ⬜ #seotips ⬜ #websitetips 🟥 #smallbusinesstips ⬜ #marketingtips |
| 12‑23 | Customers now ask AI who to hire. Will it name you? | 128 | ⬜ #aiseo ⬜ #chatgpt ⬜ #seotips 🟥 #smallbusinesstips |
| 12‑23 | Your homepage title is probably a wasted line. | 97 | ⬜ #seotips ⬜ #websitetips ⬜ #smallbusinessowner ⬜ #marketingtips |
| 12‑23 | Google will tell you exactly what your customers ask. For free. | 2 | 🟥 #searchconsole ⬜ #seotips 🟥 #smallbusinesstips ⬜ #websitetips |
| 12‑22 | Stop asking customers to leave a review. Do this instead. | 0 | 🟥 #googlereviews 🟥 #smallbusinesstips ⬜ #marketingtips 🟥 #googlemaps |
| 12‑22 | Your Google listing might be hiding you from customers. | 0 | ⬜ #googlebusinessprofile 🟥 #googlemaps 🟥 #smallbusinesstips 🟥 #localseo |

</details>

November 2026: no posts, the account did not exist yet.
