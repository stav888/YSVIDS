# Daily business shorts: playbook

Goal: 3 new 9:16 videos per day, 30-45 s, English, in the style of `C:\Users\Stav\OpenBot\Shared\Videos\sales-10x-rule.mp4`. That means a simple vector character with kinetic word-by-word typography on a light background, a voiceover, pop and chime sound effects, and a "Follow for more" ending. No paid AI generation. Everything is built in code.

## STORY COUNTER STYLE (user approved 2026-12-29; current style for all daily videos)
Build videos only as described in [`../story-counter/README.md`](../story-counter/README.md): one JSON spec per video, then `make.py`. Length 13.8 s. This replaces the style, length, script, render, mix and "Follow for more" parts below (STYLE v2, Pipeline steps 1-8, the A/B colour test). Topic choice by search demand, hook ideas, captions, tags, cover, photo/story and publishing rules below still apply.

## STYLE v2 (user approved 2026-12-21; use from 2026-12-23, replaces the light engine.py look)
Black starfield background, white stick figures, big white title with a small tracked-caps line above, free generated background music ducked under the voice. Sketch: `Shared\Videos\sketch\salsy-style-sketch-first-to-reply.mp4`.
- Library `stick\stick.py`, template `stick\example_render.py` (the approved sketch). Per day: folder `daily-sales\YYYY-MM-DD-N\` with `tts.py` (copy from `style-sketch\tts.py`) and `render.py` = copy of the template with new SCENES (start times from word indexes, `T(i)`), and a new `world(d, t)` metaphor. Hook scene at frame 0 as before (rules in the Hook section still apply).
- Make the metaphor concrete (race, two characters, animal, timeline with day ticks, tag boxes like SOLD / TOO LATE). Single figure scenes: `figure(..., k=1.3)`; avoid big empty gaps between title and figures. End with a CTA (default "FOLLOW FOR MORE SALES RULES"); Nolledge-style option: "SEND THIS TO ..." for a person who needs it.
- Steps: tts.py (voice rules below) -> `PREVIEW=0,3,6 python render.py <dir> <ffmpeg>` -> full `python render.py <dir> <ffmpeg>` -> `powershell stick\mix.ps1 <dir> <out.mp4>` (makes music.wav with music.py, ducks it with the sidechain, loudness check below still applies: max <= -0.5 dB) -> ffprobe. Steps 5-8 of the Pipeline are unchanged; ignore sfx.py in this style.
- Length 20-35 s (about 60-90 words). Log `style: stick-v2` in topics-log.md and compare views/retention against old-style videos (retention.csv).
- HARD STYLE CHECK (after the 2026-12-25 regression to the light engine.py look): open PREVIEW=0 before rendering. The background MUST be black with white stick figures. If it is light or cream, you used the retired `sales10x`/`engine.py` template, stop and rebuild with `stick\stick.py`.

## Niche
- Sales, business and entrepreneurship mindset, inspired by Grant Cardone ideas: the 10X rule, follow-up, objections, obscurity, massive action, commitment, closing, cash flow, mindset.
- Use the ideas only. No quotes presented as his words, no his name or likeness, no copied branding.
- More creators may be added later in `creators.txt` in this folder. Rotate niches across them when the file exists.
- Every topic must be new. Check `topics-log.md` and never repeat a topic or hook. Append each new one.
- PICK TOPICS BY SEARCH DEMAND (user request 2026-12-19). Free, in the signed-in tab:
  a. Start from `search-topics.md`. If it is older than 14 days, refresh it: open `https://www.tiktok.com/csi`, read the chip "תוכן מועט" (content gap: searched often, few videos), then 4-6 niche phrases at `https://www.tiktok.com/csi/search?keyword=<encoded>`. Wait about 7 s per page. Only read; never press "העלאה" there.
  b. All 3 daily videos target one listed phrase each (user decision 2026-12-19). Take the rows of `week-plan.md` for the day; when it has no row for today, first write the next 7 days there the same way (21 new phrases and hooks, checked against topics-log.md). The daily photo uses a listed phrase too when one fits. Choose, content gap or strong growth first. The video must really answer the phrase.
  c. Put the phrase, worded naturally, in the caption title, in the first two spoken sentences, and once on screen.
  d. Log it in topics-log.md as `search: <phrase> (<popularity>)`. Popularity is not views; judge by own results.
  e. If CSI fails or asks for a puzzle, use the saved list and do not delay the videos.

## Hook (first second; rule added 2026-12-19)
Own analytics: average watch about 6.6 s of 32 s, and most viewers leave at 0:01. Old videos opened on an almost empty frame. The best watch time came from a concrete opening (Don't Buy the Car, 9.45 s); among the worst were slow or general ones (Raise Your Prices, 4.42 s). Small sample, so keep measuring.
- Scene 0 is ONLY the hook: at most 7 words, mostly big styles (b, g, h, B), 2-3 lines. The rest of the sentence goes to scene 1.
- Call `E.setup(SC, world, pops, big, hook=True)`: the full hook is on screen from frame 0 and each word pulses when spoken.
- Frame 0 also shows the conflict: an object or bubble already there (`pop(t, -1)`), and something moving within the first second. No motionless character alone.
- Hook = a concrete action, loss or contradiction aimed at "you". Never open with "Most people/owners/salespeople think...".
- Look at PREVIEW=0,0.5,1 before every full render. If frame 0 does not make sense without sound, rewrite it.
- Added 2026-12-21 from the content-principles repo (read only, nothing installed): (a) put a number, name or time in the hook when it fits ("45 days", "$1,000"), not vague words; (b) the first useful or surprising fact comes by second 5-10; (c) open one question in the hook and open a new one around 60-70% of the video, before the viewer feels done; (d) keep average sentence length under about 9 words (still flowing, see voice QA). Measure with retention.csv like the other hook changes.

## Pipeline (template in ..\sales10x)
1. Copy `..\sales10x\tts.py` into a new folder `daily-sales\YYYY-MM-DD-N\` and write `render.py` there on top of the shared `engine.py` (example with the new hook: `examples\hook-render-example.py`). Do not run build_engine.py: it can overwrite engine.py and drop the hook option.
2. Write a new script of about 90-110 words: a hook, 3-5 beats, and the line "Follow for more sales rules." Set it in tts.py. VOICE QA (user complaint 2026-12-13, speech sounded choppy): write it to be SPOKEN, in flowing sentences joined with commas, "and", "because", "so". Avoid runs of 1-3 word sentences ("Agree. Redirect. Close." -> "Agree, redirect, and close."); each period is a ~0.5 s stop. Punchy short words belong on screen (SCENES), not as separate sentences in the voice.
3. Run tts.py with the system Python (C:\Python313). It uses en-US-AndrewMultilingualNeural at +0%, retries if Edge returns no audio, then runs voice_fix.py automatically: long pauses shortened (max ~0.16 s between words, ~0.28 s after a sentence), words.json re-timed (original kept as words_raw.json), lossless 48 kHz voice.wav with highpass, de-esser and loudness -16 LUFS. The duration must be 30-45 s; adjust the text otherwise (not the rate).
4. Edit render.py: SCENES (start word index and tokens, styled with "word|style") and the character/world actions in char_state for the new metaphor.
5. Check with the PREVIEW env var (a few seconds, PNG files). Fix overlaps and missing glyphs: Arial lacks ✓✗…, so use words.
6. Do the full render, then sfx.py (pops are now soft and at most one per 0.6 s so they never chop the speech), then the ffmpeg mix, using voice.wav (never voice.mp3):
   `ffmpeg -y -i video_only.mp4 -i voice.wav -i sfx.wav -filter_complex "[1:a]aresample=48000,volume=1.0[v];[2:a]aresample=48000,volume=0.5[s];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9,apad[a]" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart OUT.mp4`
   Audio QA before publishing: `-af volumedetect` max_volume must be -0.5 dB or lower and mean_volume about -16 dB (old videos were -20.6, too quiet on phones), and look at the words list for no gap above 0.35 s.
7. Write the output to `C:\Users\Stav\OpenBot\Shared\Videos\daily\YYYY-MM-DD\<slug>.mp4`.
8. Run ffprobe: 1080x1920, 30-45 s, with an audio stream.
9. Write a caption: an English title plus exactly 5 English hashtags. Choose them from the 2026-12-10 hashtag check (lifetime average views per video, a hint and not proof); relevance to the video comes first:
    - Sales topics: #salestok (10.6K) #sales (6.8K) #salestips (6.5K) + #entrepreneur (9.3K) + #mindset (9.6K); swap one for #closing (10.6K) only when the video is about closing.
    - Money topics: #moneytok (12.3K) #money (13.7K) #wealth (11.1K) + #entrepreneur + #mindset.
    - Weak, avoid: #leads (3.8K), #10xrule (2.9K), #salesmotivation (3.9K). #salesman (18.5K) and #grantcardone (20.6K) look strong but skip #grantcardone (no use of his name) and use #salesman only when the video is about a salesperson.
    - Log the 5 tags with each topic in topics-log.md so own results can be compared later.
    - LEARN EVERY RUN (user: always learn and improve the tags of new videos). Free sources only, never TikHub or another paid lookup:
      a. Before choosing tags, open https://www.tiktok.com/tiktokstudio/content in the signed-in tab and append one row per published post to `tags-results.csv` (date checked, video, tags, hours since publish, views, likes, comments).
      b. Compare posts of similar age (at least 48 h old). Views also depend on topic, hook and hour, so a tag is better or worse only after at least 5 posts with it and 5 without it. With less data, keep the list above and say that it is too early.
      c. Keep 4 proven, relevant tags and use the 5th slot to test one new relevant tag per video. Change only that slot, so the result can be read.
      d. When the data supports a change, edit the tag list above with the date and the numbers. Mention it in the daily report in one line; otherwise say nothing about tags.
      d2. WATCH TIME: for posts 48 h+ old not yet in `retention.csv`, open `https://www.tiktok.com/tiktokstudio/analytics/<videoId>` and log average watch time, % finished and where most viewers leave. Compare videos with the new hook (from 2026-12-20) with the old ones after at least 10 new posts. This matters more than views, which swing by day.
      e. If TikTok asks for a sign-in or a puzzle, skip the check, use the list above, and do not let it delay the videos.
    - Only new videos get improved tags. Never delete or repost an existing or scheduled video for its tags.
10. Choose a cover frame by the HOOK, not by a fixed second. Extract 6-8 candidate frames with ffmpeg across the opening hook (frame 0, 0.333 s, the strongest hook beats, and the payoff), at moments where a headline line is fully shown. Put them on one contact sheet and look at it with Read at profile-grid 3:4 size with sound off (on 1080x1920 the centre crop is y 240 to 1680). Pick the frame that stops the scroll best:
    - the whole short headline is visible, big, readable and fully drawn, not mid-animation;
    - the character is visible with eyes open and a clear expression, and the demo screen, if any, is clear;
    - nothing is cut off or motion-blurred, with high contrast, and text stays away from the top and bottom app bars;
    - the example label is visible and no production labels are shown. Approved reference look (owner, 2026-12-24): the 3 learnx4770 Batch 02 covers, where title, character and demo screen read together instantly.
    Frame 0 and 0.333 s are candidates only, never a standing rule. Save the chosen frame as `<slug>-cover.jpg` (1080x1920) next to the video and log the chosen second and why that HOOK frame won (or that the default was used) in `topics-log.md`.
11. When uploading in TikTok Studio, click "לערוך את הקאבר" and upload the chosen cover image (preferred, exact frame). If image upload is not available, drag the frame handle on the timeline to cover_ms (clicking the strip is unreliable; time is about offset/378 x duration). Save, check that the cover thumbnail on the upload page and the profile 3:4 preview changed, and only then schedule. If frame 0 won the HOOK comparison, keep the default and say so in the report. If the editor will not take it, keep the default and mention it in the report.

## Daily photo post + story image (user request 2026-12-13)
- Every day also make ONE 9:16 photo post (1080x1920) with **Claude Design** (user's choice): https://claude.ai/design in the signed-in openbot_browser tab (standalone Claude Design moves into Claude on 2026-12-14; if the URL changes, find Design inside claude.ai). It is part of the user's Claude plan; if it ever asks for payment or an upgrade, stop and ask.
  - Content: one new save-worthy sales/money rule that fits the channel (not a repeat of topics-log.md), exact text in the prompt, near-black + Anton + red/gold brand look, badge "SAVE THIS", bottom pill "Follow for daily sales & money rules", SAFE AREA (user feedback 2026-12-14, measured on a phone screenshot: TikTok's search bar covered "SAVE THIS" and the profile picture/like column covered the chart): all text, badges and graphics stay inside x 90-900, y 300-1540. Nothing in the top 300 px (search bar), nothing right of x 900 (profile picture, like, comment, save and share buttons), nothing below y 1540 (caption). Put the Follow pill left-aligned, not centered, and no decoration in the right column. A working layout is a content box at `left:90px;right:180px;top:300px;bottom:400px` with a headline around 128 px. Before posting, check the rendered JPG against this area.
  - Export: Share > More formats and apps > PNG > click the artboard > Download PNG (lands in C:\Users\Stav\OpenBot\Downloads). Scale to 1080x1920 JPG with ffmpeg into the day folder as `photo-<slug>.jpg`, look at it with Read before posting.
  - Fallback if Claude Design is unavailable: `still.py` in this folder (code-built, same look as the videos), and say so in the report.
  - Post: TikTok Studio upload page > tab "תמונות" > upload_files on the FIRST input[type=file] (nth 0). Title field "הוסף/הוסיפי כותרת קליטה" (English, max 90). Description in [contenteditable]: one short line + 5 tags (same rules as step 9). Schedule (radio "תזמון", click the time, Hours/Minutes options) BETWEEN video 1 and video 2 (or 2 and 3), at least 1.5 h from each, non-round minutes, same Israel day. Check it in /tiktokstudio/content. The photo post is user-approved like the videos.
- Every day also make ONE story image (1080x1920) with Claude Design whose only job is a curiosity HOOK for that day's videos ("You WON the argument. You LOST the sale." style), with a "Watch it on my profile" pill. TikTok Stories cannot be posted from the web (only the phone app), so save it as `story-<slug>.jpg` in the day folder, attach it, and suggest 1-3 non-round Israel times, each about 15-30 min after a video goes live. Never claim the story was posted. Export tip: Claude Design PNG export can pick the wrong element; the reliable free way is Share > Project HTML > "Project archive" (never "Standalone HTML", it uses Claude usage), unzip to its own folder in Downloads, then render with Edge headless: `msedge --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --window-size=1080,1920 --virtual-time-budget=8000 --screenshot=out.png "file:///...story.dc.html"`, convert to JPG with ffmpeg, check 1080x1920 with ffprobe and look at it with Read.
- Log the photo topic and slot in topics-log.md.

## Publishing (user-approved: schedule all 3 daily, in creation order)
- The user approved scheduling each day's 3 videos on TikTok account **Salsy** via TikTok Studio, in the order they were made: video 1 gets the earliest slot, then 2, then 3. Only that day's videos, only with their caption. Nothing else.
- HARD RULE (owner, 2026-12-31, never break it): never upload a video with background music we made (no `music.py`, no synth bed, no sfx). Render with voice only, upload, then pick the sound from TikTok's library. Goal: as many views as possible for every video.
- Owner rules 2026-12-30 (full steps in `../RULES.md`, Publishing): (a) add a TikTok library sound to every video and photo before scheduling, preferably a viral one (`Sounds` button in the upload editor, voice kept at 100%, added sound about 10-20%, copyright check "No issues found"); (b) about 24 h after each post goes live, check its views; under 50 means make a fixed version, schedule it, then delete the weak post.
- Owner rule 2026-12-31: every upload day starts with that 24 h check (never skipped). A post with 50 views or fewer after 24 h is re-made in a different style, not the same template; other directions outside the story-counter template are allowed. The goal is to get the channel moving on views.
- Owner rule 2027-01-01: one NEW style per day until the sweet spot. Success = more than 1,000 views within 24 h. The check scans the whole channel every day, old posts included. Details: `STYLE-LAB.md`.
- The target audience is English-speaking, mainly the US, but analytics on 2026-12-19 showed 86-98% of viewers in Israel (8 posts checked). The channel is ENGLISH ONLY (user decision 2026-12-19): voice, screen text, titles and hashtags. Do not propose Hebrew again. Pick each slot yourself; there are no fixed hours. Compute US Eastern from Asia/Jerusalem with zoneinfo, because daylight saving time differs.
  - HARD RULE (user): all 3 videos go live on the SAME Israel calendar day as the run, before 23:59 Asia/Jerusalem. Never let a slot roll past midnight Israel time, even if a later US hour is better. Windows below are for a 7-hour gap; recompute when it differs.
  - Video 1: 14:00-16:00 Israel (about 07:00-09:00 ET).
  - Video 2: 18:00-20:30 Israel (about 11:00-13:30 ET).
  - Video 3: 21:30-23:50 Israel (about 14:30-16:50 ET).
  - Saturday: video 3 late in its window (15:00-16:50 ET). Sunday: lean late in every window.
  - If the run starts late, shorten the gaps (minimum 1 hour) so all 3 still fit today. If that is impossible, schedule what fits and report the rest; do not schedule them for tomorrow.
  - A scheduled post cannot be edited in TikTok Studio (the pencil is disabled; only delete). Check date and time twice before confirming.
  - Slots must be at least 3 hours apart on a normal run (user wants them well spread), and never on a round time: avoid :00, :15, :30 and :45. If the picker allows any minute, use odd minutes such as :07, :23, :38, :52. If it only allows 5-minute steps, use :05, :10, :20, :25, :35, :40, :50 or :55. Vary the minutes and windows from day to day, and log the slots.
  - Each slot must be at least 20 min in the future when scheduled, and within TikTok's 10-day limit.
- How: open https://www.tiktok.com/tiktokstudio/upload in the signed-in openbot_browser tab. Upload with upload_files on input[type=file]. If an auto-check dialog appears, press "הפעלה". Clear the caption editor ([contenteditable=true]) and type the title, then each hashtag followed by a space, then Escape. Under "מתי לפרסם" choose "תזמון", set the date and time (the page shows the user's local time, Israel), keep "כולם", and press the schedule button. If a "publish before checks finish" dialog appears, confirm it. Then check that the post appears scheduled under https://www.tiktok.com/tiktokstudio/content.
- Composio TikTok direct post fails (unaudited app, public account), so use the browser.
- If a sign-in is needed or scheduling fails, do not post immediately instead. Report it and leave the files.
- Append each slot (date, ET time, Israel time, file) to topics-log.md.

## Notes 2026-12-20
- Claude Design free export: Share > Export > More formats and apps > ZIP. Unzip, then render with Edge headless using its own --user-data-dir.
- Studio cover editor: upload the chosen HOOK frame as an image (preferred, exact frame); if using the timeline, drag the frame handle (clicking the strip is unreliable), time is about offset/378 x duration. Check the chosen frame has no half-drawn text and that the thumbnail changed before scheduling.

## A/B accent colour test (style stick-v2, 10 s samples)
- 23 Dec 15:25 Israel: green #2EE59D, "Ask first, then pitch". 24 Dec 15:35 Israel: yellow #FFD60A, "Show price, then sell". Same style, voice and animation, but DIFFERENT content per video (user rule: two colours, something different each time). Each takes the video-1 slot, so those two days make only 2 more videos + photo.
- Going forward: alternate green and yellow, always with a new topic. Build with samples\sample-10s\render2.py + tts2.py (cfg_*.json holds scene texts).
- Log `style: stick-v2` + accent in topics-log.md. After 48 h compare views, likes and retention (Studio content page) and report; topics differ, so treat the result as a hint only.
- Update 22 Dec: the two scheduled posts were replaced by v3 files (sample-10s-ask-v3.mp4 green 23 Dec 15:25, sample-10s-price-v3.mp4 yellow 24 Dec 15:35). Rule: every video gets its OWN animation (scenes, props, motion, SFX), not just new text. v3 builder: samples\sample-10s\render3.py (env VARIANT, CFG, ACCENT); add a new world function per topic.
