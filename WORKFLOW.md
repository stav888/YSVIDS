# Shared workflow

How every channel in this repo works. Channel-specific details stay in that channel's folder.

## Cover frame
1. **Design frame 0 as the cover.** The full title is on screen from the first frame, inside the centre 3:4 crop (on 1080x1920: y 240 to 1680).
2. **Choose the cover frame by the HOOK, not by a fixed second.** Both channels use the strongest HOOK beat that makes someone stop scrolling. Frame 0 and 0.333 s are candidates only, never a standing rule. To compare, extract 6-8 candidates across the opening hook (frame 0, 0.333 s, strongest hook beats, payoff), put them on one contact sheet and look at it at profile-grid 3:4 size with sound off. Pick the frame where:
   - the whole short headline is visible and clear at a glance, with no half-drawn text;
   - the character (eyes open) and demo screen, if any, are clear and nothing is cut;
   - text stays away from the top and bottom app bars;
   - the example label is visible and no production labels are shown.
   - Approved reference look (owner, 2026-12-24): the 3 learnx4770 Batch 02 covers, where full title, character and demo screen read together instantly.
3. **If frame 0 is the best HOOK frame, keep the default cover.** Otherwise use step 4 to upload the chosen frame.
4. **Set it in TikTok Studio before scheduling**, one of two ways:

   | Way | How | Notes |
   |---|---|---|
   | Upload an image (preferred) | Edit cover, upload the chosen frame | Exact frame. Used successfully by learnx4770 |
   | Timeline | Drag the frame handle | Clicking the strip is unreliable. Time is about offset / 378 x duration |

5. **Verify** that the thumbnail changed, then schedule. If the editor fails, keep the default and say so in the report.
6. **Already scheduled:** it cannot be edited. Changing the cover means delete and re-upload, only with the owner's approval. Delete the old post only after the new one is verified, and tell them apart by video ID.
7. **Log** the chosen second, or that the default was used.

## Scheduling
- Nothing is published, replaced or deleted without the owner's approval.
- Never press "Post now" in a "Continue to post?" dialog. Either wait for the content check to finish (learnx4770) or turn the quick check off (salsy441).
- After scheduling, check every post in the content list: time, visibility, full caption, tags and cover.

## Quality and learning
- Check the queue before making new videos.
- Verify facts, review sample frames, audio and timing.
- Use only free checks and tools unless the owner approves a cost.
- Log hashtags and results; compare tags only with at least 5 posts per side.

## Per channel
Posting times, number of videos per day, style, niche and hashtags are set in each channel's folder.

## Keeping the repo in sync
- **Before any work:** `git pull --rebase` and read what changed, including commits from the other collaborator.
- **After any change** to code, scripts, skills or procedures: commit and push it in the same run. The repo should always match how the bot really works.
- **Everything about how a bot works lives here:** its rules, procedures, skills, routine instructions and code are kept in its folder, never only on the computer. Private data is left out.
- **Own folder only.** Shared root files are agreed between everyone.
- **Something outdated, unclear or conflicting:** do not guess, overwrite or resolve it alone. Ask the owner, or the other collaborator when needed. A message to a person is sent only after the owner approves it.
