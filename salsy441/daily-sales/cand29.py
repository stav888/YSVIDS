import os, subprocess
from PIL import Image, ImageDraw, ImageFont
FF = r"C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
BASE = r"C:\Users\Stav\OpenBot\Shared\Videos\daily\2026-12-29"
OUT = r"C:\Users\Stav\OpenBot\Agents\agent-2f83d313-49b5-423e-b46e-a2f0840076c1\daily-sales\cand29"
os.makedirs(OUT, exist_ok=True)
SETS = {
 "1-customer-conversations-cost-of-delay": [0, 0.333, 1.2, 2.5, 4.5, 7.8, 9.5, 12],
 "2-answer-customer-doubts-fast": [0, 0.333, 1.2, 2.5, 4.5, 7.5, 10, 12],
 "3-money-mindset-assets-first": [0, 0.333, 1.2, 2.5, 4.5, 7.5, 9.8, 12],
}
f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
for slug, times in SETS.items():
    vid = os.path.join(BASE, slug + ".mp4")
    thumbs = []
    for t in times:
        p = os.path.join(OUT, f"{slug}_{t}.png")
        subprocess.run([FF, "-y", "-v", "error", "-ss", str(t), "-i", vid,
                        "-frames:v", "1", "-vf", "crop=1080:1440:0:240,scale=270:360", p], check=True)
        im = Image.open(p).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 100, 30), fill=(0, 0, 0))
        d.text((6, 3), f"{t}s", font=f, fill=(255, 255, 255))
        thumbs.append(im)
    sheet = Image.new("RGB", (270 * 4, 360 * 2), (255, 255, 255))
    for i, im in enumerate(thumbs):
        sheet.paste(im, ((i % 4) * 270, (i // 4) * 360))
    sheet.save(os.path.join(OUT, f"sheet_{slug}.png"))
    print("sheet", slug)
