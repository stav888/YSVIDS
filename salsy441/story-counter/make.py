"""Build one story-counter video: python make.py specs/<name>.json <out_dir>
Free tools only: edge-tts voice, PIL + numpy picture, ffmpeg synth sound."""
import json, os, shutil, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
FF, FP = shutil.which("ffmpeg"), shutil.which("ffprobe")
BEATS = [0.0, 2.4, 4.1, 6.4, 8.6, 10.6]
DUR = 13.8
VOICE = "en-US-AndrewNeural"

def run(*a, **kw):
    return subprocess.run(list(a), check=True, **kw)

def seconds(path):
    r = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
    try: return float(r.stdout.strip())
    except ValueError: return 0.0

def speak(text, path):
    note = path + ".txt"  # keep a good take, so a rerun only asks for what is missing
    if os.path.exists(path) and os.path.exists(note) and open(note, encoding="utf-8").read() == text:
        d = seconds(path)
        if d > 0.3: return d
    for i in range(10):  # the free voice service fails now and then
        subprocess.run([sys.executable, "-m", "edge_tts", "--text", text, "--voice", VOICE, "--rate=-4%", "--write-media", path], capture_output=True)
        d = seconds(path) if os.path.exists(path) else 0.0
        if d > 0.3:
            with open(note, "w", encoding="utf-8") as fh: fh.write(text)
            return d
        time.sleep(min(5 * (i + 1), 30))
    sys.exit(f"voice failed (service busy, run again later): {text}")

def main():
    spec_path, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    if not FF or not FP: sys.exit("ffmpeg and ffprobe must be on PATH")
    with open(spec_path, encoding="utf-8") as fh: spec = json.load(fh)
    assert len(spec["voice"]) == 6 and len(spec["captions"]) == 5 and len(spec["hook"]) == 2 and len(spec["days"]) == 5
    os.makedirs(out, exist_ok=True)

    voices, filters = [], []
    for i, line in enumerate(spec["voice"]):
        p = os.path.join(out, f"voice{i+1}.mp3")
        d = speak(line, p)
        slot = (BEATS[i+1] if i < 5 else DUR) - BEATS[i]
        tempo = max(1.1, d / (slot + 0.15))
        if tempo > 1.3: sys.exit(f"line {i+1} is too long for its {slot:.1f}s slot, shorten it: {line}")
        ms = int(BEATS[i] * 1000)
        voices += ["-i", p]
        filters.append(f"[{i+1}]atempo={tempo:.3f},adelay={ms}|{ms}[a{i+1}]")

    silent = os.path.join(out, "picture.mp4")
    run(sys.executable, os.path.join(HERE, "render.py"), silent, env={**os.environ, "SPEC": spec_path})

    # OWNER HARD RULE (2026-12-31): voice only. No music, bed, clicks or chimes made by us.
    # The music is added after upload, from TikTok's own sound library (see ../RULES.md).
    graph = ";".join(filters) + (";[a1][a2][a3][a4][a5][a6]amix=inputs=6:normalize=0,volume=1.8,"
             "afade=t=in:d=0.1,afade=t=out:st=13.4:d=0.4,"
             f"loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,apad,atrim=0:{DUR}[aout]")
    final = os.path.join(out, spec["slug"] + ".mp4")
    run(FF, "-y", "-v", "error", "-i", silent, *voices, "-filter_complex", graph, "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final)

    run(FF, "-v", "error", "-i", final, "-f", "null", "-")  # plays to the end
    run(FP, "-v", "error", "-show_entries", "stream=codec_type,width,height,duration", "-of", "csv=p=0", final)
    sheet = os.path.join(out, spec["slug"] + "-sheet.png")
    run(FF, "-y", "-v", "error", "-i", final, "-vf", "select='eq(n,0)+eq(n,90)+eq(n,160)+eq(n,276)+eq(n,360)',scale=360:640,tile=5x1", "-frames:v", "1", sheet)
    os.remove(silent)
    print("OK", final, "\nLook at", sheet, "before using it.")

if __name__ == "__main__":
    main()
