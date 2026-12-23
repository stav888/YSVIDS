# Salsy videos: daily English business shorts for TikTok

Everything an OpenBot agent needs to continue the work of the "Salsy" TikTok channel (@salsy441):
3 code-built 9:16 business shorts + 1 photo + 1 story image per day, English only, topics chosen
by real TikTok search demand (Creator Search Insights). Source only: no videos, audio or images are stored here.

## Start here
1. `daily-sales/PLAYBOOK.md`: the full daily procedure (topic, hook, script, render, QA, caption, scheduling).
2. `AGENTS.md`: the rules the agent follows (English only, no paid tools without approval, never publish without approval).
3. `daily-sales/week-plan.md`, `search-topics.md`, `topics-log.md`: what to make next and what was already made.
4. `daily-sales/tags-results.csv`, `retention.csv`: hashtag and watch-time results used to improve each new video.

## Layout
| Path | What it is |
|---|---|
| `daily-sales/engine.py` | shared renderer (vector character, word-by-word text, `hook=True` option) |
| `daily-sales/voice_fix.py`, `qa_tts.py` | voice clean-up and audio checks |
| `daily-sales/runs/<date>-<n>/` | `render.py` + `tts.py` of every past video (examples to copy) |
| `daily-sales/examples/hook-render-example.py` | newest template with the first-second hook |
| `sales10x/` | the original template video |
| `style-sketch/` | sketch in a new black "stick figure" style (`tts.py` + standalone `render.py`, 14.6 s, with background music). Not approved yet and not used by the channel |
| `daily-sales/stick/music.py` | free background music generator (made from scratch, no downloads, no cost) |
| `skill-src/` | source of the TikTok scheduling skill |

## What the new user must set up (about 15 minutes)
- **Tools:** Python 3.13 with `pillow`, `edge-tts`; `ffmpeg` and `ffprobe` on PATH.
- **Paths:** the scripts contain the original author's Windows paths (`C:\Users\Stav\...`). Search for `Stav` and replace with your own workspace and output folders (about 16 places).
- **TikTok:** sign in to the channel in the OpenBot browser yourself (password, 2FA, captcha). No password is stored in this repo. Scheduling is done in TikTok Studio by the agent only after you approve.
- **Free voice:** Edge TTS needs no key. No paid service is required or used.
- **Search insights:** https://www.tiktok.com/csi works in the signed-in browser. Refresh `search-topics.md` every 14 days.

## Rules worth keeping
- English only. Never publish, upload or pay without explicit approval.
- Free checks first. Leave posted videos as they are.
- Stories cannot be posted from a computer: the agent prepares the image, a person posts it from a phone.

## Not included on purpose
Rendered media, browser profiles, logs, voice-model files and any account data.
