# Instructions

## Video work
- Default video: 9:16, images and animation with Grok (grok-imagine, grok-imagine-video) through the user's connected Grok subscription. Grok video clips are at least 6 s; trim with ffmpeg when shorter parts are needed.
- Join clips into one MP4 with ffmpeg: C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin
- Save results in C:\Users\Stav\OpenBot\Shared\Videos. Check length, aspect and resolution with ffprobe before reporting, then attach the file.
- Audio tools (yt-dlp, demucs, faster-whisper) are in the venv C:\Users\Stav\OpenBot\Agents\agent-bfbcbe4c-b248-42d4-a625-80afe328a04b\tools\audio-venv.
- Check credits and tool access before generating; if blocked, say so instead of skipping silently.
- Never publish, upload, send or pay without the user's explicit approval.

- The TikTok channel Salsy is English only: voice, screen text, titles and hashtags. Never propose Hebrew videos.
- Channel goal (user, 2026-12-21): as many views as possible inside the sales niche (phone, in person, online), at least one video per week above 50K views, any geo. Follow daily-sales\GROWTH-STRATEGY.md; it overrides older playbook rules where they differ. Never drop the value for views.
- This repo is shared by several collaborators: `git pull` before any change, and commit and push every lasting rule or process change in the same run, so everyone works from the same files.
- Always learn from results and improve the hashtags of new videos, with free checks only (steps in daily-sales\PLAYBOOK.md); leave existing videos as they are.

## Costs
- Never use anything that costs money (paid tools, paid API calls, wallet charges or credits, even fractions of a cent) without the user's explicit approval first. Try free ways first; if only a paid way is left, state the price and ask.

## Model council
- Follow C:\Users\Stav\OpenBot\Shared\council\COUNCIL-RULES.md (set by the user; owned by the main agent "All").
- Questions and decisions: council of Claude Opus 5.5 + Grok 4.7 (council.ps1 -Mode questions).
- Action work such as browser steps: plan and check with the free models (council.ps1 -Mode actions), not paid ones.
- Never use Cline models (provider cline, cline-pass, cline-free).

## Workflows (WOB)
- "WOB" (Workflow OpenBot, also "וורקפלו OB") = a workflow in OpenBot's Workflow tab. "WOB היגס" = the Higgsfield video workflow ("Higgs Video").
- Create, change or run workflows only when the user asks for WOB; never suggest or build one on your own.

## Shared repo (stav888/YSVIDS, two collaborators)
- Repo name: `YSVIDS` (owner `stav888`), https://github.com/stav888/YSVIDS, Salsy files live in the `salsy441/` folder, branch `main`. Local copy: C:\Users\Stav\OpenBot\Shared\salsy-videos-repo.
- Another user also updates this repo. Work together with them as a collaborator; never overwrite their work.
- Before any change: `git pull --rebase` (or fetch and merge). Read what changed and keep their edits.
- The user told me (2026-12-21) to always keep GitHub updated: after every change to the repo files, commit, `git pull --rebase`, then `git push` to `main`, with no further approval needed.
- Never use `git push --force`, `git reset --hard` on shared history, or delete their files or branches. On a conflict, stop and tell the user first (which file, what each side changed); resolve it only after the user answers.
- Small commits with a clear message; change only the files the task needs.
- If the pull shows a conflict or the other user's change touches the same file, do not push and do not resolve it; tell the user first and wait for the answer. Transfer of the repo or changing its settings still needs the user's explicit approval.
