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

    synth = [
        # bass bed, silent for half a second when the milestone is crossed
        "(0.5*sin(2*PI*55*t)+0.35*sin(2*PI*110*t)+0.2*sin(2*PI*165*t))*if(between(t,4.9,5.4),0,0.2)*(0.75+0.25*exp(-6*mod(t,0.55)))",
        # typing clicks, faster after the take-off
        "0.16*(random(0)-0.5)*exp(-90*if(lt(t,6.4),mod(t,0.4),mod(t,0.15)))*between(t,1.0,12.8)*(1-between(t,4.9,5.4))*3",
        # chime and thump on each milestone, short riser before the take-off
        "(0.45*sin(2*PI*1318*t)+0.2*sin(2*PI*1976*t))*(between(t,6.4,7.0)*exp(-8*(t-6.4))+between(t,8.6,9.2)*exp(-8*(t-8.6))+between(t,11.5,12.4)*exp(-5*(t-11.5)))"
        "+0.9*sin(2*PI*52*t)*(between(t,6.4,6.9)*exp(-9*(t-6.4))+between(t,8.6,9.1)*exp(-9*(t-8.6))+between(t,11.5,12)*exp(-9*(t-11.5)))"
        "+0.22*between(t,5.6,6.4)*sin(2*PI*(300+600*(t-5.6)/0.8)*(t-5.6))*((t-5.6)/0.8)",
    ]
    lavfi = []
    for e in synth: lavfi += ["-f", "lavfi", "-t", str(DUR), "-i", f"aevalsrc='{e}':s=44100"]
    graph = ";".join(filters) + (";[a1][a2][a3][a4][a5][a6]amix=inputs=6:normalize=0,volume=1.8[vo];"
             "[vo][7:a][8:a][9:a]amix=inputs=4:normalize=0:duration=longest,afade=t=in:d=0.1,afade=t=out:st=13.4:d=0.4,"
             f"loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,atrim=0:{DUR}[aout]")
    final = os.path.join(out, spec["slug"] + ".mp4")
    run(FF, "-y", "-v", "error", "-i", silent, *voices, *lavfi, "-filter_complex", graph, "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final)

    run(FF, "-v", "error", "-i", final, "-f", "null", "-")  # plays to the end
    run(FP, "-v", "error", "-show_entries", "stream=codec_type,width,height,duration", "-of", "csv=p=0", final)
    sheet = os.path.join(out, spec["slug"] + "-sheet.png")
    run(FF, "-y", "-v", "error", "-i", final, "-vf", "select='eq(n,0)+eq(n,90)+eq(n,160)+eq(n,276)+eq(n,360)',scale=360:640,tile=5x1", "-frames:v", "1", sheet)
    os.remove(silent)
    print("OK", final, "\nLook at", sheet, "before using it.")

if __name__ == "__main__":
    main()
