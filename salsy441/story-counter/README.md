# Story counter: the Salsy video style (approved by the owner 2026-12-29)

A 13.8 s, 1080x1920, black-and-white story: a faceless figure works late at a desk, a big money counter climbs, bricks of bills stack up, and short captions follow the voice. Everything is built in code with free tools. This replaces "stick v2" for the daily videos.

## Make one video
1. Copy a file in `specs/` to `specs/<new-name>.json` and edit it.
2. With `ffmpeg` and `ffprobe` on PATH, run from this folder:
   `python -B make.py specs/<new-name>.json <output-folder-outside-the-repo>`
3. Open `<slug>-sheet.png` (5 frames) and check it before using the video.

Needs: Python 3.13 with `pillow`, `numpy`, `edge-tts`. Fonts are read from `C:\Windows\Fonts`. A render takes a few minutes. The free voice service sometimes refuses requests: run the same command again, finished lines are kept.

## Spec fields
| Field | What it is | Rule |
|---|---|---|
| `slug` | file name of the video | lowercase, dashes |
| `label` | line above the counter | must start with `EXAMPLE` |
| `disclaimer` | line under the counter | optional, the default says fictional, not typical, not financial advice. Keep it |
| `hook` | 2 lines, on screen for about 2.3 s from frame 0 | short, aimed at "you" |
| `voice` | 6 spoken lines | slots: 2.4, 1.7, 2.3, 2.2, 2.0, 3.2 s. `make.py` stops if a line needs more than 1.3x speed |
| `captions` | 5 on-screen lines for voice lines 2 to 6 | each a pair of strings |
| `start`, `milestone`, `final` | counter values | milestone is crossed at about 5 s |
| `days` | 5 day numbers for the `DAY` counter | increasing |

## Story shape that works
Hook (nobody sees the hard part), it feels like nothing, keep working, a time jump, the payoff, what others will say about it.

## Check before scheduling
- Frame 0 shows the whole hook and counter, nothing overlaps or is cut off.
- Captions match the voice. English only, no real person's name, no promise of income.
- The scene is the same in every video, so change the hook, label, numbers and story each time.
- Cover: frame 0 is usually the best HOOK frame; follow [WORKFLOW.md](../../WORKFLOW.md#cover-frame).
- Caption: English title + exactly 5 English hashtags. Log `style: story-counter` in `../daily-sales/topics-log.md`.

## Files
- `render.py`: the picture (reads the spec from the `SPEC` environment variable).
- `make.py`: voice, render, voice-only mix and checks. No music or sound effects of our own (owner hard rule 2026-12-31): the music is picked from TikTok's sound library after upload.
