# Style lab: one new style per day until the sweet spot

Owner rule, 2027-01-01. Every day, at least one video goes out in a new style that the channel has not tried before. This continues until the channel finds its sweet spot.

- **Success mark:** more than **1,000 views within 24 h** of going live.
- **After a hit:** repeat the same style 2-3 more times on other topics. If the repeats also pass 1,000 in 24 h, that style becomes the daily default. Keep testing one new style per day next to it.
- All other rules stay in force:
  - voice only, with the sound chosen from TikTok's library;
  - the 24 h check and the 50-views remake;
  - English only;
  - sales and money niche;
  - free tools only.

## What the research says (2027-01-01, summary)
No public formula promises 1K views in 24 h. TikTok weighs these signals most:
- how many viewers hold past the first 2-3 s;
- completion and rewatch;
- shares, saves and comments.

Sources: TikTok newsroom "How TikTok recommends content", Buffer, Socialinsider, OpusClip and Metricool 2025-26 studies.

What follows from that:
- **Hook in the first second.** Put the keyword on screen and in the voice at 0 s. No logo or intro.
- **Use two lengths.** A 7-15 s loop that gets rewatched, or a 20-45 s conflict story with a payoff at the end.
- **Ask one clear action:**
  - "comment A/B/C" in quizzes;
  - "save this" in lists;
  - "send this to" in stories.
- **Search:** put the searched phrase in the caption's first words and say it in the voice. Burned-in text from an outside editor is not always read by TikTok search, so the caption must carry the phrase.
- **Sound:** keep the library sound low (-16 to -18 dB) and the voice clear.
- **Tags:** 3-5 mixed tags, from the proven list in `README.md`.
- **Risks to avoid:**
  - reused or unoriginal clips, which are not eligible for For You;
  - the same template every day;
  - a Business account only gets the Commercial Music Library, so pick from what `Sounds` offers.

## Style backlog (test in this order, one per day)

| # | Style | Tool | Status |
|---|---|---|---|
| 1 | Chat/DM story (phone chat, prospect voice) | `style-lab/lab.py` style `chat` | first run 2027-01-01 18:15 |
| 2 | Quiz A/B/C + countdown + reveal | `lab.py` `quiz` | first run 2027-01-01 21:05 |
| 3 | Wrong vs right split | `lab.py` `split` | first run 2027-01-02 13:05 |
| 4 | Tier list F to S | `lab.py` `tier` | first run 2027-01-02 18:15 |
| 5 | Single-line typer loop (7-15 s) | `lab.py` `typer` | first run 2027-01-02 21:05 |
| 6 | Photo carousel 5-7 slides (save-worthy list) | `daily-sales/carousel/` | already ran 2026-12-29 (cold-call opener, 425 views, below 1K); repeat later on a new topic |
| 7 | Myth vs fact fast cuts | `lab.py` `myth` | first run 2027-01-03 00:20 |
| 8 | Sales call roleplay (two voices, transcript on screen) | extend `chat` | to test |
| 9 | Countdown "3 things" with number pops | extend `lab.py` | to test |
| 10 | POV skit text ("POV: the client says send me an email") | extend `lab.py` | to test |
| 11 | Screen-record template (CRM / email reply demo) | HTML + `lab.py` | to test |
| 12 | Long story narration 35-45 s (conflict, twist, rule) | `story-counter` look v2 | to test |

## Tracking table (fill after 24 h)

| Date (Israel) | Style | Topic | Length | TikTok sound | Views 24 h | 1K? |
|---|---|---|---|---|---|---|
| 2027-01-01 18:15 | chat | Ten calls before email (remake) | 22 s | MAFIA (Soothewave) -16 dB | pending (131 at 17 h) | |
| 2027-01-01 21:05 | quiz | One clear message, $500 first customers (remake) | 30 s | Montagem da Chupeta (Lthiago) -16 dB | pending (80 at 14.5 h) | |
| 2027-01-02 13:05 | split | Why clients pay late (remake) | 21 s | Breaking News (Voxie) -16 dB | | |
| 2027-01-02 18:15 | tier | Follow-up habits tier list (remake of 10X rule) | 21 s | Boss Battle Trap (Alden Ross) -16 dB | | |
| 2027-01-02 21:05 | typer | Buffer before the last card (remake) | 15 s | Marimba Loop Circuit (Marion Holt) -16 dB | | |
| 2027-01-03 00:20 | myth | Credit score myths: 3 that cost you money (new topic) | 33 s | Finance (ZydSounds) -16 dB | | |

## Tools and repos checked
- **In use: `salsy441/style-lab/lab.py`.** Our own free renderer, using Python, PIL, ffmpeg and edge-tts.
  - It handles 5 styles from one JSON spec and renders voice only at -14 LUFS, 1080x1920, 30 fps.
  - It also writes a 5-frame contact sheet for the check.
  - Usage is in `style-lab/README.md`.
- **Candidates for the next styles** (all free, open source):
  - `heygen-com/hyperframes` (Apache-2.0): HTML to video, with local TTS and transcription. Best next step for screen-record and myth/fact styles.
  - `remotion-dev/template-tiktok` (Remotion): word-by-word captions. Its license is free for individuals and small teams only; check before use.
  - `harry0703/MoneyPrinterTurbo` (MIT): a stock b-roll baseline. Use only as a test, because reused stock clips risk the "unoriginal" filter.
  - `appeeky/open-slideshow` (MIT): photo carousels.
- **Skipped:**
  - `short-video-maker`: archived.
  - ShortGPT: not maintained.
  - SlideSmith and OpenReels: need paid API keys.
  - OpenMontage: AGPL.
  - RedditVideoMakerBot: wrong niche.
