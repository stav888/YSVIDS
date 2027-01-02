"""Style lab: one renderer, many video styles (chat, quiz, split, typer, tier, myth).

Usage:  python -B lab.py specs/<name>.json <output-folder-outside-the-repo>
Needs:  Python 3.13 with pillow + edge-tts, ffmpeg/ffprobe on PATH.
Audio:  voice only (owner hard rule 2026-12-31). The music is picked from
        TikTok's sound library after upload, never made here.
Markup: words in [brackets] are drawn in the highlight colour.
"""
import json, os, re, shutil, subprocess, sys

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FF, FP = shutil.which("ffmpeg"), shutil.which("ffprobe")
FONTS = "C:/Windows/Fonts/"
BG = (12, 12, 14)
WHITE = (245, 245, 245)
GREY = (142, 142, 147)
DARK = (44, 44, 48)
YEL = (255, 212, 0)
RED = (255, 69, 58)
GRN = (48, 209, 88)
BLUE = (10, 132, 255)
SAFE_L, SAFE_R = 70, 930          # TikTok buttons cover the right edge
CAP_Y = 1372                      # caption bar, above TikTok's own caption text

_font_cache = {}


def font(size, kind="bold"):
    name = {"bold": "arialbd.ttf", "black": "ariblk.ttf", "reg": "arial.ttf"}[kind]
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONTS + name, size)
    return _font_cache[key]


def run(*a, **kw):
    return subprocess.run(list(a), check=True, **kw)


def seconds(path):
    out = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    try:
        return float(out)
    except ValueError:
        return 0.0


def tts(text, voice, rate, path):
    clean = re.sub(r"[\[\]]", "", text)
    note = path + ".txt"
    if os.path.exists(path) and os.path.exists(note) and open(note, encoding="utf-8").read() == clean + voice + rate:
        d = seconds(path)
        if d > 0.3:
            return d
    for _ in range(10):  # the free voice service fails now and then
        subprocess.run([sys.executable, "-m", "edge_tts", "--text", clean, "--voice", voice, f"--rate={rate}",
                        "--write-media", path], capture_output=True)
        d = seconds(path) if os.path.exists(path) else 0.0
        if d > 0.3:
            with open(note, "w", encoding="utf-8") as fh:
                fh.write(clean + voice + rate)
            return d
    raise SystemExit("voice service failed for: " + clean)


# ---------- text helpers ----------
def tokens(text):
    """Split '[a b] c' into [(word, highlighted)]."""
    out, hl = [], False
    for part in re.split(r"(\[|\])", text):
        if part == "[":
            hl = True
        elif part == "]":
            hl = False
        else:
            out += [(w, hl) for w in part.split()]
    return out


def wrap(text, f, maxw):
    lines, cur = [], []
    for w, hl in tokens(text):
        trial = " ".join(x for x, _ in cur + [(w, hl)])
        if cur and f.getlength(trial) > maxw:
            lines.append(cur)
            cur = []
        cur.append((w, hl))
    if cur:
        lines.append(cur)
    return lines


def rich(d, text, f, cx, y, maxw, color=WHITE, hl=YEL, align="center", lh=1.18, upto=None, active=None):
    """Draw wrapped rich text. upto = number of characters to show (typing effect).
    active = index of the word to draw in the highlight colour (karaoke). Returns the height used."""
    lines = wrap(text, f, maxw)
    step = int(f.size * lh)
    shown = 0
    idx = 0
    for li, line in enumerate(lines):
        full = " ".join(w for w, _ in line)
        lw = f.getlength(full)
        x = cx - lw / 2 if align == "center" else cx
        for w, h in line:
            piece = w
            if upto is not None:
                left = upto - shown
                if left <= 0:
                    return step * len(lines)
                piece = w[:left]
            col = hl if (h or (active is not None and idx == active)) else color
            d.text((x, y + li * step), piece, font=f, fill=col)
            x += f.getlength(w + " ")
            shown += len(w) + 1
            idx += 1
    return step * len(lines)


def text_h(text, f, maxw, lh=1.18):
    return int(f.size * lh) * len(wrap(text, f, maxw))


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


# ---------- shared layers ----------
def caption(d, beat, lt):
    text = beat.get("cap", beat["voice"])
    words = len(tokens(text))
    dur = max(beat["dur"] - 0.2, 0.3)
    active = min(words - 1, int(lt / dur * words)) if lt >= 0 else None
    f = font(54)
    h = text_h(text, f, SAFE_R - SAFE_L - 40)
    d.rounded_rectangle((SAFE_L - 10, CAP_Y - 18, SAFE_R + 10, CAP_Y + h + 14), 26, fill=(0, 0, 0))
    rich(d, text, f, (SAFE_L + SAFE_R) // 2, CAP_Y, SAFE_R - SAFE_L - 40, active=active)


def hook(d, spec, y=170, size=78):
    return rich(d, spec["hook"], font(size, "black"), (SAFE_L + SAFE_R) // 2, y, SAFE_R - SAFE_L)


# ---------- styles ----------
def draw_chat(img, d, spec, beats, i, lt):
    hook(d, spec, 150, 70)
    # phone header
    top = 390
    d.rounded_rectangle((SAFE_L, top, SAFE_R, 1330), 40, fill=(22, 22, 26))
    d.rectangle((SAFE_L, top + 40, SAFE_R, top + 120), fill=(30, 30, 34))
    d.rounded_rectangle((SAFE_L, top, SAFE_R, top + 80), 40, fill=(30, 30, 34))
    d.ellipse((SAFE_L + 30, top + 22, SAFE_L + 110, top + 102), fill=(99, 99, 102))
    name = spec["chat"]["name"]
    d.text((SAFE_L + 70, top + 62), name[0], font=font(44), fill=WHITE, anchor="mm")
    d.text((SAFE_L + 130, top + 30), name, font=font(40), fill=WHITE)
    d.text((SAFE_L + 130, top + 78), spec["chat"].get("sub", "prospect"), font=font(28, "reg"), fill=GREY)
    # messages so far
    msgs = []
    for k in range(i + 1):
        for m in beats[k].get("msgs", []):
            msgs.append((k, m))
    f = font(42, "bold")
    maxw = 560
    blocks = []
    for k, m in msgs:
        who = m["who"]
        if who in ("note", "call"):
            h = 64
        else:
            h = text_h(m["text"], f, maxw, 1.2) + 44
        blocks.append((k, m, h))
    area_top, area_bot = top + 150, 1300
    total = sum(h + 22 for _, _, h in blocks)
    y = area_top + min(0, (area_bot - area_top) - total)
    for k, m, h in blocks:
        new = (k == i and i > 0) or (k == i and i == 0 and lt > 0.15 and False)
        a = ease(lt / 0.22) if k == i and i > 0 else 1.0
        dy = int((1 - a) * 40)
        if y + h < area_top:
            y += h + 22
            continue
        who = m["who"]
        if who == "note":
            tw = font(30).getlength(m["text"]) + 50
            cx = (SAFE_L + SAFE_R) / 2
            d.rounded_rectangle((cx - tw / 2, y + dy, cx + tw / 2, y + dy + 56), 28, fill=DARK)
            d.text((cx, y + dy + 28), m["text"], font=font(30), fill=GREY, anchor="mm")
        elif who == "call":
            tw = font(36).getlength(m["text"]) + 70
            cx = (SAFE_L + SAFE_R) / 2
            d.rounded_rectangle((cx - tw / 2, y + dy, cx + tw / 2, y + dy + 62), 31, fill=GRN)
            d.text((cx, y + dy + 31), m["text"], font=font(36), fill=(0, 0, 0), anchor="mm")
        else:
            lines = wrap(m["text"], f, maxw)
            bw = max(f.getlength(" ".join(w for w, _ in ln)) for ln in lines) + 56
            if who == "me":
                x0, col = SAFE_R - 30 - bw, BLUE
            else:
                x0, col = SAFE_L + 30, (58, 58, 60)
            d.rounded_rectangle((x0, y + dy, x0 + bw, y + dy + h), 34, fill=col)
            rich(d, m["text"], f, x0 + 28, y + dy + 20, maxw, align="left", lh=1.2)
        y += h + 22


def draw_quiz(img, d, spec, beats, i, lt):
    q = spec["quiz"]
    hook(d, spec, 160, 76)
    phase = beats[i].get("phase", "q")
    f = font(50)
    y = 560
    for n, opt in enumerate(q["options"]):
        letter = "ABC"[n]
        good = n == q["answer"]
        fill, edge, txt = (28, 28, 32), (80, 80, 86), WHITE
        if phase in ("reveal", "explain"):
            a = ease(lt / 0.3) if phase == "reveal" else 1.0
            if good:
                fill = tuple(int(28 + (c - 28) * a * 0.35) for c in GRN)
                edge = GRN
            else:
                txt = (110, 110, 114)
        point = beats[i].get("point")
        if phase == "q" and point is not None and lt >= point[n] and (n == 2 or lt < point[n + 1]):
            edge = YEL
        d.rounded_rectangle((SAFE_L, y, SAFE_R, y + 170), 30, fill=fill, outline=edge, width=6)
        d.ellipse((SAFE_L + 30, y + 40, SAFE_L + 120, y + 130), fill=edge if edge != (80, 80, 86) else (70, 70, 76))
        d.text((SAFE_L + 75, y + 85), letter, font=font(52, "black"), fill=(0, 0, 0) if edge != (80, 80, 86) else WHITE, anchor="mm")
        rich(d, opt, f, SAFE_L + 150, y + 85 - text_h(opt, f, 620) // 2, 620, color=txt, align="left")
        if phase in ("reveal", "explain") and not good:
            d.line((SAFE_L + 150, y + 85, SAFE_L + 150 + min(620, f.getlength(opt)), y + 85), fill=RED, width=6)
        y += 200
    if phase == "count":
        n = 3 - min(2, int(lt / max(beats[i]["dur"] / 3, 0.3)))
        cx, cy = (SAFE_L + SAFE_R) // 2, 1200
        d.ellipse((cx - 85, cy - 85, cx + 85, cy + 85), outline=YEL, width=10)
        d.text((cx, cy), str(n), font=font(110, "black"), fill=YEL, anchor="mm")
    if phase == "explain" or (phase == "reveal" and beats[i].get("note")):
        note = beats[i].get("note", q.get("note", ""))
        rich(d, note, font(46), (SAFE_L + SAFE_R) // 2, 1170, SAFE_R - SAFE_L)


def draw_split(img, d, spec, beats, i, lt):
    hook(d, spec, 150, 76)
    wrong = right = ""
    wk = rk = -1
    for k in range(i + 1):
        if "wrong" in beats[k]:
            wrong, wk = beats[k]["wrong"], k
        if "right" in beats[k]:
            right, rk = beats[k]["right"], k
    panels = [("WRONG", RED, wrong, wk, 420), ("RIGHT", GRN, right, rk, 880)]
    for label, col, text, k, y in panels:
        d.rounded_rectangle((SAFE_L, y, SAFE_R, y + 420), 34, fill=(26, 26, 30), outline=col, width=6)
        d.rounded_rectangle((SAFE_L + 30, y - 32, SAFE_L + 290, y + 36), 20, fill=col)
        d.text((SAFE_L + 160, y + 2), label, font=font(48, "black"), fill=(0, 0, 0), anchor="mm")
        # mark
        mx, my = SAFE_R - 90, y + 90
        if label == "WRONG":
            d.line((mx - 36, my - 36, mx + 36, my + 36), fill=RED, width=14)
            d.line((mx - 36, my + 36, mx + 36, my - 36), fill=RED, width=14)
        else:
            d.line((mx - 40, my, mx - 10, my + 32), fill=GRN, width=14)
            d.line((mx - 10, my + 32, mx + 42, my - 34), fill=GRN, width=14)
        if not text:
            d.text(((SAFE_L + SAFE_R) // 2, y + 230), "?", font=font(140, "black"), fill=(70, 70, 76), anchor="mm")
            continue
        a = ease(lt / 0.25) if k == i and i > 0 else 1.0
        f = font(62, "black")
        th = text_h(text, f, 700)
        off = int((1 - a) * 80)
        rich(d, text, f, (SAFE_L + SAFE_R) // 2 - 30 + off, y + 230 - th // 2, 700,
             color=WHITE if a > 0.3 else GREY)


def draw_typer(img, d, spec, beats, i, lt):
    label = spec.get("label", "")
    if label:
        tw = font(36).getlength(label) + 60
        cx = (SAFE_L + SAFE_R) / 2
        d.rounded_rectangle((cx - tw / 2, 230, cx + tw / 2, 300), 35, outline=YEL, width=4)
        d.text((cx, 265), label, font=font(36), fill=YEL, anchor="mm")
    text = beats[i]["type"]
    f = font(104, "black")
    n = len(re.sub(r"[\[\]]", "", text))
    speed = beats[i].get("typing", 0.7)  # share of the beat used for typing
    upto = n if (i == 0 and lt < 0) else int(n * min(1.0, (lt + 0.001) / max(beats[i]["dur"] * speed, 0.2)))
    if i == 0:
        upto = max(upto, n)  # frame 0 shows the whole hook line
    th = text_h(text, f, SAFE_R - SAFE_L)
    y = 820 - th // 2
    rich(d, text, f, (SAFE_L + SAFE_R) // 2, y, SAFE_R - SAFE_L, upto=upto)
    # progress dots
    for k in range(len(beats)):
        cx = (SAFE_L + SAFE_R) // 2 - (len(beats) - 1) * 22 + k * 44
        d.ellipse((cx - 9, 1250 - 9, cx + 9, 1250 + 9), fill=YEL if k <= i else DARK)
    if spec.get("disclaimer"):
        d.text(((SAFE_L + SAFE_R) // 2, 1315), spec["disclaimer"], font=font(28, "reg"), fill=GREY, anchor="mm")


TIER_COL = {"S": (255, 127, 127), "A": (255, 191, 127), "B": (255, 223, 127), "C": (191, 255, 127), "F": (127, 191, 255)}


def draw_tier(img, d, spec, beats, i, lt):
    hook(d, spec, 150, 74)
    placed = {}
    for k in range(i + 1):
        if "place" in beats[k]:
            placed[beats[k]["place"]["tier"]] = (beats[k]["place"]["text"], k)
    y, rh = 380, 184
    for t in "SABCF":
        d.rectangle((SAFE_L, y, SAFE_L + 150, y + rh - 8), fill=TIER_COL[t])
        d.text((SAFE_L + 75, y + (rh - 8) // 2), t, font=font(80, "black"), fill=(0, 0, 0), anchor="mm")
        d.rectangle((SAFE_L + 158, y, SAFE_R, y + rh - 8), fill=(30, 30, 34))
        if t in placed:
            text, k = placed[t]
            a = ease(lt / 0.3) if k == i else 1.0
            f = font(44)
            x0 = SAFE_L + 180 + int((1 - a) * 500)
            th = text_h(text, f, 600)
            d.rounded_rectangle((x0, y + 18, SAFE_R - 20 + int((1 - a) * 500), y + rh - 26), 20,
                                fill=(60, 60, 66) if k != i else (84, 84, 90))
            rich(d, text, f, x0 + 24, y + (rh - 8) // 2 - th // 2, 600, align="left")
        y += rh


MYTH_BG = {"intro": BG, "myth": (46, 12, 12), "fact": (8, 36, 18), "outro": BG}
MYTH_COL = {"myth": RED, "fact": GRN}


def stamp(img, word, col, cx, cy, scale, angle):
    """Rubber-stamp label (MYTH / FACT), rotated and scaled for the pop-in."""
    f = font(120, "black")
    tw = int(f.getlength(word)) + 90
    s = Image.new("RGBA", (tw, 190), (0, 0, 0, 0))
    sd = ImageDraw.Draw(s)
    sd.rounded_rectangle((6, 6, tw - 6, 184), 26, outline=col, width=12)
    sd.text((tw // 2, 95), word, font=f, fill=col, anchor="mm")
    s = s.rotate(angle, expand=True, resample=Image.BICUBIC)
    if abs(scale - 1) > 0.01:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.BICUBIC)
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)


def draw_myth(img, d, spec, beats, i, lt):
    """Myth vs fact fast cuts: one full-screen card per beat, hard cut + flash + stamp pop."""
    card = beats[i].get("card", {"type": "intro", "text": spec["hook"]})
    kind = card["type"]
    d.rectangle((0, 0, W, H), fill=MYTH_BG[kind])
    cx = (SAFE_L + SAFE_R) // 2
    label = spec.get("label", "")
    if label:
        d.text((cx, 200), label, font=font(46, "black"), fill=YEL, anchor="mm")
    if card.get("num"):
        d.text((cx, 262), card["num"], font=font(36), fill=GREY, anchor="mm")
    if kind in ("myth", "fact"):
        pop = ease(lt / 0.18) if i > 0 else 1.0
        stamp(img, kind.upper(), MYTH_COL[kind], cx, 520, 1.6 - 0.6 * pop, 7 if kind == "myth" else -5)
        d = ImageDraw.Draw(img)
        f = font(80, "black")
        th = text_h(card["text"], f, SAFE_R - SAFE_L)
        rich(d, card["text"], f, cx, 930 - th // 2, SAFE_R - SAFE_L,
             hl=RED if kind == "myth" else GRN)
        if kind == "myth" and lt > 0.35:
            # strike-through once the myth is read
            a = ease((lt - 0.35) / 0.3)
            d.line((SAFE_L, 930 + th // 2 + 40, SAFE_L + int((SAFE_R - SAFE_L) * a), 930 + th // 2 + 40),
                   fill=RED, width=10)
    else:
        f = font(104 if kind == "intro" else 86, "black")
        th = text_h(card["text"], f, SAFE_R - SAFE_L)
        rich(d, card["text"], f, cx, 820 - th // 2, SAFE_R - SAFE_L)
        if card.get("sub"):
            d.text((cx, 820 + th // 2 + 70), card["sub"], font=font(44), fill=GREY, anchor="mm")
    if spec.get("disclaimer"):
        d.text((cx, 1315), spec["disclaimer"], font=font(28, "reg"), fill=GREY, anchor="mm")
    if i > 0 and lt < 0.1:
        # white flash on every cut
        a = int(150 * (1 - lt / 0.1))
        img.paste(Image.new("RGB", (W, H), WHITE), (0, 0), Image.new("L", (W, H), a))


STYLES = {"chat": draw_chat, "quiz": draw_quiz, "split": draw_split, "typer": draw_typer, "tier": draw_tier,
          "myth": draw_myth}


def main():
    spec_path, out = sys.argv[1], sys.argv[2]
    spec = json.load(open(spec_path, encoding="utf-8-sig"))
    os.makedirs(out, exist_ok=True)
    work = os.path.join(out, spec["slug"] + "-parts")
    os.makedirs(work, exist_ok=True)
    beats = spec["beats"]
    voice, rate = spec.get("voice", "en-US-AndrewNeural"), spec.get("rate", "+4%")
    t = spec.get("lead", 0.12)
    for n, b in enumerate(beats):
        path = os.path.join(work, f"v{n}.mp3")
        b["audio"] = tts(b["voice"], b.get("voice_name", voice), b.get("rate", rate), path)
        b["start"] = t
        b["dur"] = b["audio"] + b.get("pause", 0.22)
        t += b["dur"]
    total = t + spec.get("tail", 0.5)
    if total > 60:
        raise SystemExit(f"too long: {total:.1f}s")
    # audio: voice only
    inputs, filt = [], []
    for n, b in enumerate(beats):
        inputs += ["-i", os.path.join(work, f"v{n}.mp3")]
        ms = int(b["start"] * 1000)
        filt.append(f"[{n}:a]adelay={ms}|{ms},aresample=44100[a{n}]")
    graph = ";".join(filt) + ";" + "".join(f"[a{n}]" for n in range(len(beats))) + \
        f"amix=inputs={len(beats)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,apad,atrim=0:{total:.2f}[aout]"
    audio = os.path.join(work, "voice.m4a")
    run(FF, "-y", "-v", "error", *inputs, "-filter_complex", graph, "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", audio)
    # picture
    draw = STYLES[spec["style"]]
    final = os.path.join(out, spec["slug"] + ".mp4")
    enc = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", audio, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                            "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", "-movflags", "+faststart", final],
                           stdin=subprocess.PIPE)
    frames = int(total * FPS)
    sheet_at = [0, frames // 4, frames // 2, 3 * frames // 4, frames - 1]
    sheet = []
    for fi in range(frames):
        now = fi / FPS
        i = 0
        for n, b in enumerate(beats):
            if now >= b["start"]:
                i = n
        lt = now - beats[i]["start"]
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        draw(img, d, spec, beats, i, lt)
        caption(d, beats[i], lt)
        enc.stdin.write(img.tobytes())
        if fi in sheet_at:
            sheet.append(img.resize((W // 4, H // 4)))
    enc.stdin.close()
    enc.wait()
    if enc.returncode:
        raise SystemExit("ffmpeg failed")
    cs = Image.new("RGB", (W // 4 * len(sheet), H // 4), BG)
    for n, s in enumerate(sheet):
        cs.paste(s, (n * W // 4, 0))
    cs.save(os.path.join(out, spec["slug"] + "-sheet.png"))
    print(f"{final}  {total:.1f}s")


if __name__ == "__main__":
    main()
