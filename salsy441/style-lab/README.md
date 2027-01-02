# style-lab

A free renderer for the daily new-style test (see `../daily-sales/STYLE-LAB.md`). It renders voice only, with no music: the sound is added later in TikTok Studio from TikTok's library.

## Needs
- Python 3.13 with `pillow numpy scipy edge-tts` installed.
- `ffmpeg` and `ffprobe` on PATH.

## Run
```
python lab.py specs/<name>.json <out-dir>
```
The output is `<slug>.mp4` (1080x1920, 30 fps, -14 LUFS) plus `<slug>-sheet.png` (5 frames). Check the sheet before upload. Keep media outside the repo.

## Spec
Every spec has these top-level fields:
- `slug`, `style`, `voice` (edge-tts, e.g. `en-US-AndrewNeural`), `rate` (e.g. `+8%`), `hook`;
- `beats`: a list of beats.

Each beat has:
- `voice`: the text that is spoken;
- `cap`: the karaoke caption; `[word]` is drawn yellow;
- optional `voice_name`, to use a second voice;
- optional `pause`.

Extra fields per style:

| style | extra fields |
|---|---|
| `chat` | top `chat{name, sub}`; beat `msgs[{who: me/them/note/call, text}]` |
| `quiz` | top `quiz{options[3], answer}`; beat `phase` (q/count/reveal/explain), `point`, `note` |
| `split` | beat `wrong`, `right` |
| `typer` | top `label`, `disclaimer`; beat `type`, `typing` |
| `tier` | beat `place{tier: S/A/B/C/F, text}` |
| `myth` | top `label`, `disclaimer`; beat `card{type: intro/myth/fact/outro, text, num, sub}` (one full-screen card per beat, flash cut, MYTH/FACT stamp) |

Look at the files in `specs/` for working examples.
