# Working rules of the learnx4770 agent

The standing rules behind the procedure in [`skill/SKILL.md`](skill/SKILL.md). Shared rules are in [`../WORKFLOW.md`](../WORKFLOW.md).

## Content
- Scope: all marketing for small businesses, including SEO, GEO (visibility in generative answers), PPC, social media, strategy, planning, analytics, creative and conversion. See [topics](TOPICS.md). Practical, specific, free information. English, with our own character.
- Keep videos relevant. Flag mismatches for review without removing existing content.
- Original content only: our own drawings, wording and voice.
- Target five videos per Israel calendar day, never more. [Split the five slots](GROWTH.md) between the base and supplementary producers. Recheck the complete queue before each action.
- Weak reach (owner rule, 31 Dec 2026): a published video with 50 views or fewer at the 24-hour check is removed and a new video is uploaded in another style. See [weak reach](GROWTH.md#investigate-weak-reach). Removal happens only under this rule, never automatically in a stats run. Never remove a scheduled post.
- Read the latest [analyst report](insights/) and [positive outreach rules](OUTREACH.md) before acting.
- Every fact is verified on the web before use. No promises we cannot keep.

## Cover titles
- For new videos and editable drafts, aim for 3–5 English words and at most two lines. Name the tool and a specific problem or action. Keep the explanation for the video.
- Put the title in the first spoken phrase and set `lines[0].card.cover` to `true`. Check frame 0 at profile-grid size with sound off. The topic must be clear at a glance. See [Batch 02](titles-batch-02.md).
- Leave published and scheduled videos unchanged.

## Rotation from video 16
- **Sync the engine before production.** Copy `presenters.json`, `check-presenter.cjs`, `audio.py`, `content.json`, `anim.html` and `render.js` together. For SVG export also copy `render-svg.cjs`. Rebuild timing and audio before rendering. Do this even when a saved routine lists only three files.
- Use consecutive numeric IDs. Start with a `ui` card, `cover: true`, 4–5 English words before the first pipe, and at most three short demo rows. Keep the example label. Optional `card.icon` values are `check`, `lens` or `graph` when relevant.
- The number selects the presenter. A top-level `style` override changes the presenter and voice together. Check the previous post before choosing it. The TikTok sound (see [Sound](#sound-owner-rule-31-dec-2026)) sits under speech.
- Use a female voice whenever a woman presents. Set the voice in [presenters.json](engine/presenters.json). Both exporters reject a mismatch between the script, presenter and voice. If synthesis fails, retry with the same voice.
- After changing the presenter, rerun `python audio.py <id>` to rebuild the mix, captions and mouth timing. Check `style` and `voice` in `build/<id>/timing.json` and listen to the opening of the final MP4 with the presenter on screen. Cover previews have no narration.

The six-video cycle starts at 22. Earlier defaults stay unchanged. IDs 16 and 19 use Mint, 17 and 20 use Midnight, 18 and 21 use Apricot. Earlier videos use Classic with Andrew.

| IDs | Style | Presenter and cover | Voice | Sound |
|---|---|---|---|---|
| 22, 28, … | coral | Copper bob, hair clips, peach cover | Ava | TikTok sound (see Sound) |
| 23, 29, … | cobalt | Silver hair, beard, square glasses, blue cover | Guy | TikTok sound (see Sound) |
| 24, 30, … | iris | Curls, green headband, lavender cover | Jenny | TikTok sound (see Sound) |
| 25, 31, … | midnight | Blue cap, left side, dark background | Andrew | TikTok sound (see Sound) |
| 26, 32, … | mint | High bun, green highlight | Emma | TikTok sound (see Sound) |
| 27, 33, … | apricot | Original host, violet banner | Andrew | TikTok sound (see Sound) |

- Headline starts at 62 px on a 540 px canvas (previously 46). The fit check stops below 52 px. Shorten the title if it fails. Check the centre 3:4 crop and the full 9:16 frame.
- [Scripts 16–18](titles-batch-02.md#videos-16-to-18) were approved on 2026-12-25. See the [production log](batch-02.json). Check live Studio and the latest repo before producing or claiming a slot. Never duplicate a topic or a time another operator has taken.

## Cover frame (HOOK)
- Pick the cover frame by the **HOOK**, not by a fixed second. The reference look is the 3 Batch 02 covers (`13-missing`, `14-hours`, `15-photos`): the full short title, the character with eyes open and the demo screen together read instantly with sound off.
- Extract a 6-8 frame contact sheet across the opening hook (frame 0, 0.333 s, and the strongest hook beats), view it at profile-grid 3:4 size, and choose the frame that stops the scroll best while keeping the whole headline, character and demo screen inside the centre 3:4 crop (y 240-1680 on 1080x1920), with readable text, the example label visible and no production labels.
- Frame 0 and 0.333 s are candidates only, never a fixed rule. If a later hook frame has a stronger, clearer cover, choose it and upload that frame as a 1080x1920 PNG in `Edit cover` before scheduling.
- Log the chosen second and why that hook frame won in `batch-02.json` and in the report.

## Per video
1. Research the hashtags for the topic (measure the audience of each tag).
2. Make the voiceover clear and matching the on-screen words.
3. Check script, audio, subtitles and timing before scheduling.
4. After each batch, use the results to improve the next one.

## Learning from results
- Always learn from the channel data (hashtags, views per day, retention, hooks, topics, posting times) and apply it to new videos.
- Always look for more tags that could help, free ways only: TikTok search suggestions and Creator Search Insights, related tags on tag pages, tags used by top niche videos, and our own results.
- Test 1-2 new tags per new video as the 5th tag, mark them in the README tag table, and keep or drop them after the 24 h check.
- Tag colours: 🟦 excellent and consistent (2+ posts, median at least 25% above the channel median, no post below the channel median), 🟩 good, 🟥 weak, ⬜ in between or no data. Keep 🟦 tags in rotation.
- Do not change all tags at once: keep the proven tags as the core, add 1-2 test tags per video, and keep looking until there is a good set of tags known to bring views.
- Every 24 h, refresh the views chart and hashtag tables in [`README.md`](README.md) and the tag lists below (see [`ROUTINE.md`](ROUTINE.md)).

- Tags that bring no results (light red twice, or median below the floor over 2+ posts) are removed from the tags of future videos. Posted and scheduled videos stay unchanged.

### Tag lists
Updated 2027-01-02 (33 posts at least 24 h old, channel median = 128 views, floor = 128 views).
- **Proven tags (🟦, keep in rotation):** none yet (no tag has 2+ qualified posts with median at least 160 and no post below the floor of 128).
- **Good tags (🟩, keep as core):** #websiteseo (median 215, 1 post), #googlebusinessprofile (median 206, 1 post), #googleattributes (median 187, 1 post), #seotroubleshooting (median 177, 1 post), #contentstrategy (median 163, 1 post), #tiktokmarketing (median 161, 1 post).
- **Tags in between (⬜, keep using, watch):** #keywordresearch (median 154, 2 posts: 179 and 129), #googleposts (median 154, 1 post), #googlesearchconsole (median 147.5, 2 posts), #smallbusinesstips (median 138, 2 posts: 148 and 128), #googlemybusiness (median 134, 1 post), #aiseo (median 131, 2 posts), #googleproducts (median 131, 1 post), #seotips (median 128, 33 posts), #chatgpt (median 128, 3 posts: 164, 128 and 86), #marketingtips (median 127, 32 posts), #websitetips (median 127, 32 posts), #googleseo (median 126, 3 posts: 216, 126 and 123), #smallbusinessowner (median 124.5, 30 posts), #servicebusiness (median 122, 1 post), #linkedinads (median 120, 1 post), #googleanalytics (median 113, 1 post), #serviceareabusiness (median 110, 1 post), #leadgeneration (median 105, 1 post).
- **Tags to drop (🟥 twice, or median below the floor over 2+ posts):** #googleads (median 80, 2 posts: 77 and 83, below floor). Single-post red tags to watch (need more data, do not drop on one post alone): #eeat (96), #technicalseo (94), #localbusiness (90), #snapchatads (87), #seoperformance (75). Removed from the drop list after the 3 low-view posts were replaced: #smallbusinesstips (⬜, 148 and 128), #googlebusinessprofile (🟩, 206); #googlemaps, #searchconsole, #googlereviews and #localseo have no remaining mature posts.
- **New tags to watch (<24 h):** #internallinks, #ppc, #seoschema (first seen 2-3 Jan posts); #whatsappbusiness, #adstips (scheduled for 2 Jan); #landingpage, #googleadstips, #canonicalurl (first seen 1-2 Jan published posts).

## Notes from the 2027-01-02 check
- What worked: the 3 old under-50-view posts (2, 0, 0) are gone from Studio and were replaced by 3 scheduled posts, raising the channel median from 122 to 128 over 33 mature posts. Six single-post tags turned 🟩: #websiteseo (215), #googlebusinessprofile (206), #googleattributes (187), #seotroubleshooting (177), #contentstrategy (163), #tiktokmarketing (161).
- What did not: with the higher median (🟩 line = 160), #keywordresearch fell from 🟦 to ⬜ (179 and 129, median 154) and #googleposts fell from 🟩 to ⬜ (154). #googleads stays 🟥 (77 and 83, median 80, below floor); #eeat (96) and #technicalseo (94) are new single-post 🟥 to watch. No 🟦 tag.
- Low reach: no published post is at 50 views or fewer (lowest mature post: 75), so the 24-hour removal rule did not trigger today. The 3 replacements are scheduled for 2 Jan at 15:00, 17:30 and 22:30 and are not counted yet; nothing was posted, edited or deleted in this stats run.
- Analytics lag: the Overview chart still goes up to 30 Dec (678 views that day), unchanged from yesterday, while the Posts list already shows 1-2 Jan posts, so the chart and the post table cover slightly different windows.

## Tables
- Every dated table in the repo is sorted newest first, never oldest first. Charts keep time left to right.
- In Day date cells (for example `12‑24`), use a non-breaking hyphen U+2011 so GitHub does not wrap the date onto two lines.

## Account and safety
- Nothing is posted, published or changed on the account without the owner's approval.
- Standing owner approval (31 Dec 2026): a published video with 50 views or fewer at the 24-hour check is removed and reissued in another style, per [weak reach](GROWTH.md#investigate-weak-reach). No other removal or posting needs approval.
- The owner chooses the display name.
- The agent works in its own browser profile. Passwords are typed into the browser or the OpenBot Vault, never into chat or this repo.
- A missing sign-in is completed by the owner in the browser.
- The channel bio stays in the same niche.

## Decisions
- Important questions are checked by a council of several AI models; no paid tools without approval.

## TikTok Studio notes
- A scheduled video cannot be edited, only deleted. Changing its tags or cover means delete and re-upload.
- A published video allows editing caption and cover once a day during the first 7 days.
- Custom cover: Edit cover, upload an image. To replace one, hover the uploaded cover image, delete it, then upload again.
- The profile grid crops covers to 3:4 (on 1080x1920, y 240 to 1680 is visible).
- TikTok shows no view count per hashtag: search the tag and take the median views of the top 10 results.
- A deleted video can be restored for 30 days.
- A username can be changed once in 30 days.

## Repo
- Pull before any work; commit and push every change to code, scripts or procedures in the same run.
- If something is outdated or conflicting, ask the owner or the other collaborator.

## Visual style from 30 Dec (owner direction, next videos only)
- **Whiteboard:** redesign the board card for the next videos. Keep one decisive example and at most three short demo rows. Published and scheduled videos are not changed by this rule.
- **Real logo:** show the real logo of the tool or platform the script names (for example Google Ads or TikTok Ads) on frame 0 and on the thumbnail. A viewer must know the topic from the cover alone, with sound off.
- **Real screenshots:** where the script shows a product, use a real screenshot of that product's interface. Capture it only from a demo or test account with invented data, or from a screenshot the owner supplies. Never capture a real customer account, real names, emails, IDs or private data.
- **Numbers:** invented numbers are allowed in screenshots and demo rows. Mark them as example data, as the Example screen label already does.
- **Rights:** use logos and screenshots only to identify the tool under discussion. Do not imply endorsement or partnership. Check the brand's usage guidelines before each use, and keep the source note in `batch-02.json`.
- **Thumbnail:** the cover frame must show the logo and the full short title together inside the centre 3:4 crop (y 240-1680).

## Sound (owner rule, 31 Dec 2026)
- **No prepared background music.** Do not make, generate or mix any background music bed. The engine's generated music is not used for published videos.
- **Upload first, then add the sound.** Upload the video, then pick a sound from TikTok's existing sound library in the upload editor (`Sounds` button). Choose the one that fits the video best. The voiceover stays as the script requires.
- **Business licence still applies.** Before scheduling, the Studio copyright check must say "No issues found". If the chosen sound is not licensed for business use (Commercial Music Library or equivalent), pick another sound. Do not publish a video with an unlicensed sound. This keeps the owner's sound rule within the licence rule.
- **Open point for the owner:** the owner rule says "any TikTok sound", while business accounts may only use licensed sounds. This section applies the owner rule and keeps the licence check. Confirm if the licence check should be dropped.
