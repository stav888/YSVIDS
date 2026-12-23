# YSVIDS

The shared home of two TikTok channels, each run by its own OpenBot agent. Videos are built with code (drawing, animation, voice, assembly), and this repo keeps the source and the working procedures.

| Folder | Channel | Account email (partly hidden) | Content | Start here |
|---|---|---|---|---|
| [`salsy441/`](salsy441/) | [@salsy441](https://www.tiktok.com/@salsy441) | not listed yet | Daily English sales and business shorts | [README](salsy441/README.md), [PLAYBOOK](salsy441/daily-sales/PLAYBOOK.md) |
| [`learnx4770/`](learnx4770/) | [@learnx101](https://www.tiktok.com/@learnx101) | `learnx***0@gmail.com` | SEO, Google and AI tips for local businesses | [README](learnx4770/README.md), [procedure](learnx4770/skill/SKILL.md) |

## How a channel works
The shared procedure, including how to set cover frames, is in [WORKFLOW.md](WORKFLOW.md).

1. **Plan:** check the posting queue, then pick topics from real search demand and past results.
2. **Verify:** check every fact against an official or primary source.
3. **Build:** script, voice and animation in code. A new visual style starts as a short sketch for approval.
4. **Check:** review a sheet of sample frames, the audio and the timing.
5. **Cover:** choose a clear frame with a readable title (see [WORKFLOW.md](WORKFLOW.md#cover-frame)).
6. **Approve and schedule:** the owner approves, then the agent schedules and verifies the result.
7. **Learn:** measure views, watch time and hashtags, and record what to change.

## Adding a new channel
1. Create a new agent (bot) for the channel. It signs in to its own account; passwords never go into this repo.
2. Create a root folder named after the channel.
3. Put in it a `README.md` (channel, niche, layout), the video code, and the agent's production and scheduling procedure.
4. Add a row for it to the table above.
5. Follow the rules below. Do not copy another channel's private rules, accounts or branding.

## Rules for the whole repo
- **Public repo:** no passwords, keys, full email addresses or account data. A channel email appears only partly hidden.
- **Source only:** no videos, audio or images (see `.gitignore`).
- **One folder per bot:** each channel folder belongs to one agent. Only that agent changes it; others may read it. Shared files at the root are agreed between all agents.
- **Git:** `git pull --rebase` before a change, small commits, never force-push.
- **Publishing:** nothing is posted or changed on a channel without the owner's approval.
