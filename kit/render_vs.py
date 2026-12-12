"""US vs Europe channel - render_vs.py (v1, 2026-10-28). Scene-by-scene comparison Short with AI illustrations (ElevenLabs gpt-image) +
flags, calendars, quote card, % bars and a final verdict card. Hook fully opaque on frame 1, first visual pops 0.3 s, captions built in (y 1170).
Usage: python3 render_vs.py config.json out.mp4 [t1,t2] ; writes out_cover.png. Episode 1 = paid vacation (config in ~/kit/usvseu_01)."""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from captions import Captions
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; D = sys.argv[1].rsplit("/", 1)[0] if "/" in sys.argv[1] else "."
W, H, FPS = 1080, 1920, 30
BG, FG, MUTED = (14, 20, 32), (242, 244, 248), (138, 147, 166)
GREEN, RED, GOLD, GRID, CARD, BLUE = (61, 220, 151), (255, 92, 108), (255, 209, 102), (35, 43, 59), (24, 32, 48), (90, 150, 255)
FD = "/home/user/.fonts/extras/otf/"
@lru_cache(None)
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", max(8, int(s)))
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
@lru_cache(None)
def raw(ch):
    im = Image.new("RGBA", (260, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=EF, embedded_color=True)
    return im.crop(im.getbbox())
def pop_scale(t, t0, dur=0.28):
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur); return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def emoji(img, ch, cx, cy, px, t, t0):
    s = 1.0 if t0 <= 0 else min(1.1, pop_scale(t, t0))
    if s <= 0: return
    r = raw(ch); px = max(4, int(px * s)); e = r.resize((max(1, int(r.width * px / r.height)), px), Image.LANCZOS)
    img.alpha_composite(e, (int(cx - e.width / 2), int(cy - e.height / 2)))
def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def text(d, xy, s, w, size, col, t, t0, maxw=860, anchor="mm", popit=True):
    if t < t0: return
    while size > 10 and F(w, size).getlength(s) > maxw: size -= 1
    if popit and t0 > 0: size = size * min(1.12, pop_scale(t, t0))
    d.text(xy, s, font=F(w, max(8, size)), fill=col, anchor=anchor)
@lru_cache(None)
def pic(name, w):
    im = Image.open(f"{D}/{name}").convert("RGBA"); h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=255); im.putalpha(m); return im
def photo(img, name, cx, cy, w, t, t0):
    if t < t0: return
    s = min(1.0, 0.85 + 0.15 * ease((t - t0) / 0.3)) if t0 > 0 else 1.0
    p = pic(name, int(w * s)); img.alpha_composite(p, (int(cx - p.width / 2), int(cy - p.height / 2)))
def badge(d, cx, cy, s, col, t, t0, size=64):
    if t < t0: return
    sc = min(1.1, pop_scale(t, t0)); f = F("Black", size * sc); w = f.getlength(s) + 50 * sc; h = size * 1.45 * sc
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=18, fill=col)
    d.text((cx, cy), s, font=f, fill=BG, anchor="mm")
def cal(d, x0, y0, n_fill, total, col, t, t0, cell=58, cols=5):
    for k in range(total):
        r, c = divmod(k, cols); x = x0 + c * (cell + 10); y = y0 + r * (cell + 10)
        on = t >= t0 + k * 0.05 and k < n_fill
        d.rounded_rectangle([x, y, x + cell, y + cell], radius=8, fill=col if on else GRID)
CX = 502; T = cfg["t"]; END = cfg["end"]; COVER = False
cap = Captions(cfg["words"], y=1170, size=62)
def s1(img, d, t):
    text(d, (CX, 322), cfg["hook"], "Black", 70, FG, t, 0); text(d, (CX, 408), cfg["hook2"], "Black", 78, GOLD, t, 0)
    if t < T["us"]:
        photo(img, cfg["img_eu"], CX, 720, 860, t, T["pic"])
        emoji(img, "\U0001F1E9\U0001F1EA", 140, 530, 70, t, T["pic"])
        badge(d, 760, 1040, "20 DAYS", GREEN, t, T["twenty"], 70)
        text(d, (300, 1040), "GERMANY · by law", "ExtraBold", 38, FG, t, T["pic"], maxw=400)
    else:
        photo(img, cfg["img_us"], CX, 720, 860, t, T["us"])
        emoji(img, "\U0001F1FA\U0001F1F8", 140, 530, 70, t, T["us"])
        badge(d, 760, 1040, "0 DAYS", RED, t, T["zero"], 70)
        text(d, (300, 1040), "USA · federal law", "ExtraBold", 38, FG, t, T["us"], maxw=400)
def s2(img, d, t):
    if t < T["america"]:
        text(d, (CX, 322), "EVERY EU COUNTRY", "Black", 76, FG, t, T["s2"]); emoji(img, "\U0001F1EA\U0001F1FA", CX, 520, 150, t, T["s2"] + 0.1)
        cal(d, CX - 169, 660, 20, 20, GREEN, t, T["weeks"] - 0.5); text(d, (CX, 1000), "AT LEAST 4 WEEKS PAID", "Black", 56, GREEN, t, T["weeks"])
    else:
        text(d, (CX, 322), "IN AMERICA", "Black", 80, FG, t, T["america"]); emoji(img, "\U0001F1FA\U0001F1F8", CX, 470, 110, t, T["america"])
        if t >= T["dol"]:
            d.rounded_rectangle([90, 580, 914, 890], radius=26, fill=CARD, outline=MUTED, width=3)
            text(d, (CX, 625), "U.S. DEPARTMENT OF LABOR:", "Bold", 30, MUTED, t, T["dol"], popit=False)
            for i, l in enumerate(cfg["quote"]): text(d, (CX, 690 + i * 55), l, "ExtraBold", 40, FG, t, T["dol"] + 0.2 + i * 0.3, popit=False)
        text(d, (CX, 990), "= A DEAL WITH YOUR EMPLOYER", "Black", 50, GOLD, t, T["deal"])
def bar(d, y, label, pct, col, t, t0):
    if t < t0: return
    text(d, (100, y), label, "ExtraBold", 40, FG, t, t0, anchor="lm", popit=False, maxw=600)
    L = 780 * pct / 100 * ease((t - t0) / 0.7)
    d.rounded_rectangle([100, y + 30, 880, y + 80], radius=25, fill=GRID)
    if L > 10: d.rounded_rectangle([100, y + 30, 100 + L, y + 80], radius=25, fill=col)
    text(d, (880, y), f"{pct}%", "Black", 52, col, t, t0 + 0.5, anchor="rm")
def s3(img, d, t):
    if t < T["left"]:
        text(d, (CX, 322), "MOST AMERICANS DO GET IT", "Black", 62, FG, t, T["s3"])
        text(d, (CX, 520), "80%", "Black", 200, GREEN, t, T["p80"]); text(d, (CX, 650), "of private-sector workers", "Bold", 40, MUTED, t, T["p80"])
        if t >= T["eleven"]:
            cal(d, CX - 169, 720, 11, 20, GOLD, t, T["eleven"] - 0.4, cell=50)
            text(d, (CX, 1045), "≈ 11 DAYS after year one", "Black", 50, GOLD, t, T["eleven"])
    else:
        text(d, (CX, 322), "WHO'S LEFT OUT?", "Black", 80, RED, t, T["left"])
        bar(d, 470, "All private-sector workers", 80, GREEN, t, T["left"] + 0.2)
        bar(d, 650, "Lowest-paid quarter", 55, GOLD, t, T["p55"])
        bar(d, 830, "Part-time workers", 38, RED, t, T["p38"])
def s4(img, d, t):
    text(d, (CX, 322), cfg["end_title"], "Black", 70, FG, t, T["s4"])
    for (y, name, flag, lab, word, col, tk) in ((620, cfg["img_eu"], "\U0001F1EA\U0001F1FA", "EUROPE", "A RIGHT", GREEN, "right"),
                                                (940, cfg["img_us"], "\U0001F1FA\U0001F1F8", "AMERICA", "A PERK", GOLD, "perk")):
        t0 = T["s4"] if tk == "right" else T["perk_img"]
        if t < t0: continue
        photo(img, name, 300, y, 400, t, t0); emoji(img, flag, 590, y - 60, 70, t, t0)
        text(d, (540, y - 60), "", "Bold", 10, FG, t, t0)
        d.text((660, y - 60), lab, font=F("ExtraBold", 40), fill=FG, anchor="lm")
        text(d, (560, y + 30), word, "Black", 76, col, t, T[tk], anchor="lm", maxw=380)
def footer(d):
    for i, s in enumerate(cfg["footer"]): d.text((CX, 1380 + i * 24), s, font=F("Regular", 20), fill=MUTED, anchor="mm")
def frame(t, captions=True):
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    if COVER:
        s4(img, d, 99); d.rectangle([0, 270, W, 450], fill=BG)
        text(d, (CX, 330), cfg["cover_title"], "Black", 80, FG, t, 0); text(d, (CX, 420), cfg["cover_sub"], "Black", 70, GOLD, t, 0)
    elif t < T["s2"]: s1(img, d, t)
    elif t < T["s3"]: s2(img, d, t)
    elif t < T["s4"]: s3(img, d, t)
    else: s4(img, d, t)
    footer(d)
    if captions and not COVER: cap.draw(d, t)
    return img.convert("RGB")
COVER = True; frame(1, captions=False).save(out.replace(".mp4", "_cover.png")); COVER = False
if len(sys.argv) > 3:
    for pt in sys.argv[3].split(","): frame(float(pt)).save(out.replace(".mp4", f"_{pt}.png"))
    sys.exit()
SR = 44100; track = np.zeros(int(SR * END) + SR)
def add(sig, at, gain):
    i = int(at * SR); track[i:i + len(sig)] += sig[: len(track) - i] * gain
def env(n, k=6, attack=0.003):
    e = np.exp(-np.linspace(0, k, n)); a = int(attack * SR); e[:a] *= np.linspace(0, 1, a); return e
def pop(f0=900, f1=280, d=0.11):
    n = int(d * SR); f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n) + np.random.default_rng(2).normal(size=n) * env(n, 40) * 0.35
def thud():
    n = int(0.18 * SR); f = np.linspace(180, 60, n); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 5)
def chime():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * fr * tt) * a for fr, a in ((880, 1), (1320, .5), (1760, .25)))
    return s / 1.75 * np.exp(-tt * 3) * np.minimum(1, tt / 0.01)
def whoosh():
    n = int(0.6 * SR); s = np.convolve(np.random.default_rng(1).normal(size=n), np.ones(60) / 60, "same")
    return s / np.abs(s).max() * np.sin(np.linspace(0, np.pi, n)) ** 2
P = 0.45
add(pop(), 0.05, P); add(pop(800, 300), T["pic"], P); add(chime(), T["twenty"], 0.3); add(whoosh(), T["us"] - 0.15, 0.25); add(thud(), T["zero"], P)
for k in ("s2", "america", "s3", "left", "s4"): add(whoosh(), T[k] - 0.15, 0.22)
for j in range(10): add(pop(1300, 600, 0.05), T["weeks"] - 0.5 + j * 0.1, P * 0.25)
for k in ("weeks", "dol", "deal", "p80", "eleven", "p55", "p38", "right", "perk"): add(pop(), T[k], P * 0.8)
add(thud(), T["p38"] + 0.5, P * 0.6); add(chime(), T["perk"], 0.25)
pcm = (np.clip(track[: int(SR * END)], -1, 1) * 32767).astype(np.int16)
sfx = out.replace(".mp4", "_sfx.wav")
with wave.open(sfx, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", sfx, "-i", cfg["voice"], "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-b:v", "6000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
    "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait(); print(json.dumps({"seconds": END, "rc": p.returncode}))
