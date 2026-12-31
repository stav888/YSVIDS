# Daily routine: channel stats refresh

Runs every day at 10:15 Israel time. Free checks only: nothing is posted, edited or deleted on TikTok. The separate production routine is in [`ROUTINE-PRODUCTION.md`](ROUTINE-PRODUCTION.md).

1. In the repo: `git pull --rebase` and read what changed.
2. In the agent's own browser profile, open TikTok Studio for @learnx101: the Posts list (views and tags per post) and Analytics > Overview (video views per day). If signed out, use a saved login; if that is not possible, report it and stop. Note up to which date the analytics data goes.
3. Update `learnx4770/README.md`: the views-per-day chart and table (this week against last week, x axis = weekday) and the hashtag table (all dated tables newest first, charts left to right; one row per published post, current month open and previous month closed). Never invent a number; missing data is written as missing.
4. Colours, judged only on posts at least 24 h old: 🟦 excellent and consistent (2+ posts, median at least 25% above the channel median, no post below the floor), 🟩 median at least 25% above the channel median, 🟥 at least 25% below, ⬜ in between or no data. The floor is the channel median until there is enough data for a fixed number.
5. Update the "Proven tags" and "Tags to drop" lists in `learnx4770/RULES.md`. Drop a tag when it was light red twice, or its median is below the floor over 2+ posts. Only future videos change; posted and scheduled ones stay.
6. Note what worked and what did not, for the next videos. Link the latest [retention and analyst reports](insights/) in the dashboard. Preserve older reports. Read [low reach checks](GROWTH.md#investigate-weak-reach) for every weak post and flag 50 views or fewer separately for the 24-hour removal rule. Never delete during a stats run. The analyst sends the next test to production at 10:40.
7. Scan the changes for private data, commit, `git pull --rebase`, push to main.
8. Report briefly to the owner in Hebrew.
