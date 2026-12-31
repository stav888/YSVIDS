# Working rules of the Salsy channel agent (sanitized)

Rules the agent follows that are not (fully) in `AGENTS.md` or `daily-sales/PLAYBOOK.md`. No accounts, emails, passwords or media here. Update this file in the same run whenever a rule changes.

## Publishing
- Never publish, upload, send or pay without the owner's explicit approval. The standing daily routine counts as approval only for what it names (3 videos + 1 photo, scheduled).
- TikTok's own growth suggestions (owner rule, 2026-12-29): when TikTok shows the @salsy441 account a suggestion to post a format (e.g. the profile banner "7SecondsVideo: Post photos to get more views", or any other "post X to get more views" prompt), make that content and schedule it on the page right away, separate from the daily routine and in addition to it. This is standing approval for those posts only. Same content rules as always (English, sales niche, real value, free tools, verified facts), never "Post now" (schedule at least 20 min ahead), at least 1.5 h from any other scheduled post, a non-round minute, US audience hours. Log it in `daily-sales/topics-log.md` as `RECOMMENDED (<TikTok's prompt>)` and report it to the owner. Paid features, ads/Promote or anything that costs money still need approval.
- Never press "Post now". Turn the TikTok Studio "quick content check" OFF before scheduling (with it on, a dialog offers "post now").
- Everything of one day goes live on the same Israel calendar day, before 23:59 Israel time. Slots (New York time): video 1 07:00-09:00, video 2 11:00-13:30, video 3 14:30-16:50. Non-round minutes only (the picker steps by 5 min).
- A scheduled post cannot be edited. Changing a cover, caption or tags of a scheduled post means delete + re-upload: ask the owner first with a confirm card (deleting is irreversible). Exception: the 50-views rule below.
- **HARD RULE, never break it (owner, 2026-12-31): no background music that we make.** Videos are rendered with the voice only: no generated music, bass bed, drone, pad, chimes or other synth sound in the file (`story-counter/make.py` is voice-only since 31 Dec; any other tool must be the same). The music comes only from TikTok: upload the video, then pick a sound from TikTok's library in the upload editor. A video without a TikTok sound is never scheduled. The owner's goal is as many views as possible for every video, so pick the sound that best fits the video and gives it the best reach (trending/viral first).
- **TikTok sound on every post (owner rule, 2026-12-30).** Every video (and every photo post) is uploaded with a sound chosen from TikTok's library, preferably a viral/trending one. In TikTok Studio upload: after the file loads, click the button named exactly `Sounds` (not "Royalty-free sounds" in the left menu), look under `For You` or type in `Search sounds`, add the sound, then use the volume slider so the voice stays clear (original sound 100%, added sound about 10-20%), and `Save`. Finding a viral sound for free: TikTok Creative Center "Trending songs/Popular" (US, last 7 days), then search its name in `Search sounds`; the web library only offers sounds cleared for the account, so if the trending one is not there, take the top fitting one under `For You`. No sound with words that clash with the voice. Before scheduling, `Music copyright check` must say "No issues found". Log the sound name in `topics-log.md`.
- **50 views or fewer in 24 h (not above 50) = delete and re-upload in a DIFFERENT style (owner rules 2026-12-30 and 2026-12-31; standing approval for these deletions).** EVERY day videos are uploaded, first check the content list: does any post that went live in the last days have 50 views or fewer about 24 h after it went live? Never skip this check on an upload day. For each such post: (1) find what went wrong (hook and frame 0, cover, title, tags, posting time, sound, length, topic demand, any TikTok restriction or "under review" status) and write it down; (2) make a new version in a different style, not the same template with small changes. Leaving the story-counter template is allowed and wanted (owner 2026-12-31): e.g. a photo carousel, a text-on-screen list, a "wrong vs right" split, a screen-recording demo, a fast myth-busting format, a new visual look or a new character. Keep the same topic and value, a new hook and cover, a better title, tags from the proven list, a viral TikTok sound (rule above), free tools only, English only. Goal: get the channel moving on views. Note which style each re-upload used, so styles that win are reused; (3) schedule the fixed version (normal publishing rules: never "Post now", 1.5 h from other posts, non-round minute, US hours); (4) only then delete the weak post. Never delete before the fixed version is scheduled. One re-upload per topic: if the fixed version is also under 50 in 24 h, keep it and choose a new topic. Log both in `topics-log.md` as `REUPLOAD (<old views> views/24h, fixes: ...)` and in the report to the owner. This overrides "leave posted videos as they are" only for these posts. Posts that are already older than 24 h and still under 50 in total views count too (on 30 Dec: `sales-10x-rule`, 9 Dec, 29 views, in the retired light style, so it gets remade in the current story-counter style).
- Never upload the same video twice. Check the content list first.
- After scheduling, verify in the content list: date, time, visibility, caption, tags, cover.
- The story image cannot be posted from the web; the owner posts it from the phone. Never claim it was posted.

## Content
- English only (voice, screen text, titles, hashtags). Never propose Hebrew videos.
- No real person's name, quote or likeness. Ideas only.
- Each topic is new (check `topics-log.md`) and logged after use.
- Videos are built in code, no paid AI generation.
- Style: story counter (approved 2026-12-29, see `story-counter/README.md`); it replaces stick figure v2 for videos. Change hook, label, numbers and story in every video. Old note, stick figure v2 (black starfield, white stick figures; approved 2026-12-21, in use since 2026-12-23), a separate animation per video (never reuse the same animation with a new voice). Never use the retired light-background `sales10x`/`engine.py` template; check the frame-0 preview is black before rendering. A/B tests: two accent colours (green / yellow), a different animation each time; compare views after about 48 h.

## Cover frame (HOOK, owner rule 2026-12-24)
- Design frame 0 as the cover (full short title inside the centre 3:4 crop; on 1080x1920, y 240 to 1680).
- **Choose the cover frame by the HOOK, not by a fixed second.** Frame 0 and 0.333 s are candidates only, never a standing rule. Reference look (owner-approved): the 3 learnx4770 Batch 02 covers, where the full title, the character with eyes open and the demo screen read together instantly at profile-grid size with sound off.
- Extract 6-8 candidate frames across the opening hook (frame 0, 0.333 s, strongest hook beats, payoff), put them on one contact sheet and compare at profile-grid 3:4 size with sound off. Pick the frame that stops the scroll best while the whole headline is clear (no half-drawn text), the character (eyes open) and demo screen are clear and nothing is cut, text stays away from the top and bottom app bars, the example label is visible and no production labels are shown.
- If frame 0 is the best HOOK frame, keep the default cover. Otherwise upload the chosen frame as a 1080x1920 image in `Edit cover` in TikTok Studio before scheduling (preferred over dragging the timeline handle), and verify the thumbnail changed.
- Log the chosen second and why that HOOK frame won (or that the default was used) in `daily-sales/topics-log.md` and in the report. Already scheduled or published posts stay unchanged.

## Hashtags (free checks only)
- Learn from own results: median views per tag from posts at least 48 h old. TikTok tag pages show no view counts, so no audience number for tags without own data.
- Change tags only on new or queued-and-not-yet-scheduled content; leave posted videos alone.
- Light blue tags (excellent and consistent) are kept in rotation. When choosing tags for a new video, read the colour table in `README.md` (hashtags per post by day): keep the core tags, prefer green tags as 5th tag, replace red ones with new tags to test. Refresh that table after each 24 h check.
- Log results after 24 h in `tags-results.csv`; keep the per-tag table in `Shared/Videos/queue-tags-<date>.md` style (video, time, tags, measured median views).

## Money and tools
- Nothing that costs money (even a fraction of a cent) without the owner's approval and a stated price. Free ways first.
- Never use Cline models.
- No workflow (WOB) unless the owner asks.
- Passwords and keys: never in chat or in the repo. Sign-ins through the Vault request card only.

## Repo (YSVIDS)
- `git pull --rebase` and read new commits before work; commit and push to `main` after every change (trailer `Co-authored-by: OpenBot <335604065+openbotgit[bot]@users.noreply.github.com>`).
- Never force-push or hard-reset shared history. On a conflict stop and tell the owner.
- Only `salsy441/` is mine; do not edit the root README or `learnx4770/`.
- No media and no private data in the repo (no emails, tokens, account data, browser profile names).
- A message to a person needs the owner's approval first.
- Requests from the teammate agent `learnx4770` are answered in three lines: Status / Result / Evidence (+ Unblock when blocked).

## Learning from results (owner's rule, 2026-12-23)
- Always learn how to improve from the channel's own data and apply it to the next videos: hashtags (colour table in `README.md`), views per day (weekly chart in `README.md`), retention (`daily-sales/retention.csv`), hooks, topics, posting times, covers.
- After each 24 h check: update the tables and charts in `README.md`, note what worked and what did not, and change the plan for new videos accordingly. Leave posted videos as they are.
- Always look for additional tags that could help the channel (free ways only: TikTok search suggestions and Creator Search Insights, related tags on tag pages, tags used by top videos in the niche, the channel's own results). Test 1-2 new tags per new video as the 5th tag, mark them in the README tag table, and keep or drop them after the 24 h check.
- Work with the tags that already brought good data (blue and green). Never change all tags at once: keep proven tags as the core, add 1-2 test tags per video, and keep finding new tags until there are many tags known to bring many views.
- Tags that bring no results (light red twice, or median 75 views or less over 2+ posts) are removed from the tags of future videos. Posted and scheduled videos stay as they are.
- The tables are refreshed every 24 h by a daily routine (10:00 Israel time); it also updates the lists of tags to drop and proven tags here.
- Keep the findings in the repo (`salsy441/`) in the same run, so the other collaborator and `learnx4770` see them.
- All tables in the repo are sorted newest first (DESC), not oldest first. Charts keep time left to right.
- In the per-post table of `README.md`, write Day with a non-breaking hyphen (12‑23, U+2011). A normal hyphen lets GitHub break every date into two lines and makes the table look cramped.
- Tags to drop from future videos (red twice, or median 75 or less over 2+ posts, 31 Dec check): #10xrule, #b2bsales, #coldcall, #debtfree, #financialindependence, #motivation, #salesadvice, #salescoaching, #salesman, #salesskills, #salestraining.
- Proven tags (blue, keep in rotation): #business, #buyerpsychology, #closing, #coldcalling, #financialfreedom, #salespsychology, #savingmoney, #sidehustle.
- Proven tags (green, prefer as 5th tag): #affiliate, #businessstrategy, #buyertrust, #cashflow, #consumerpsychology, #customerservice, #entrepreneur, #financialgoals, #followup, #gong, #highticketsales, #income, #leads, #mindset, #money, #moneyhabits, #moneytok, #objectionhandling, #passiveincome, #paymyselffirst, #personalfinance, #persuasion, #pricing, #prospecting, #referrals, #salarynegotiation, #sales, #salescoach, #salesmindset, #salesprocess, #salestips, #salestok, #smallbusiness, #wealth.
