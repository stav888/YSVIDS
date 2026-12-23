# learnx4770

TikTok channel [@learnx101](https://www.tiktok.com/@learnx101): short, practical SEO, Google and AI tips for local businesses. This folder belongs to the learnx4770 agent. Source only, no rendered media.

## Start here
1. [`skill/SKILL.md`](skill/SKILL.md): the full procedure, from topic to a scheduled post (in Hebrew).
2. [`RULES.md`](RULES.md): the agent's standing rules and TikTok Studio notes.
3. [`../WORKFLOW.md`](../WORKFLOW.md): rules shared by all channels, including cover frames.
4. [`hashtags-and-qa.md`](hashtags-and-qa.md): hashtag research and checks of the first batch.

## Video style
- 9:16, English voice, on-screen words appear as they are spoken.
- Our own animated character on a light blue dotted background.
- Each video shows one tool as a drawn demo screen (Google Business Profile, Search Console, Analytics and so on), labelled as an example.
- Made-up businesses and numbers only, and no promised results.

## Publishing
- 3 videos a day: 15:00, 20:00 and 01:00 Israel time.
- Every fact is checked against official pages first.
- Nothing is posted, replaced or deleted without the owner's approval.

## Layout
| Path | What it is |
|---|---|
| `engine/content.json` | each video's spoken lines and screen cards |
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

The browser path and version are set at the top of `render.js`; change them to match your install. Real screenshots (`engine/shots/`) are not stored here.
