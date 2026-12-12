"""10,000 Futures - side-by-side comparison Short ($1M vs $1B style). PIL renderer, same palette/fonts/pop SFX/safe zone as render_lasts.py.
Usage: python3 render_compare.py config.json out.mp4 [preview_t1,preview_t2,...]
v3: title/labels at t0=0 are fully visible on frame 1 (thumbnail + autoplay hook); QA with qa_firstframe.py.
Outputs out.mp4 (voice+sfx, no outro) and out_cover.png (frame at cfg['cover']). Then finish.sh appends the outro."""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
W, H, FPS = 1080, 1920, 30
BG, FG, MUTED = (14, 20, 32), (242, 244, 248), (138, 147, 166)
GREEN, RED, GOLD, GRID = (61, 220, 151), (255, 92, 108), (255, 209, 102), (35, 43, 59)
FD = "/home/user/.fonts/extras/otf/"
@lru_cache(None)
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", max(8, int(s)))
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
@lru_cache(None)
def raw(ch):
    im = Image.new("RGBA", (200, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=EF, embedded_color=True)
    return im.crop(im.getbbox())
@lru_cache(None)
def spr(ch, px):
    r = raw(ch); w = max(1, int(r.width * px / r.height)); return r.resize((w, px), Image.LANCZOS)
def pop_scale(t, t0, dur=0.28):
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur); return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def emoji(img, ch, cx, cy, px, t, t0, maxw=None):
    s = pop_scale(t, t0)
    if s <= 0: return
    r = raw(ch)
    if maxw and r.width / r.height * px > maxw: px = maxw * r.height / r.width
    e = spr(ch, max(4, int(px * s))); img.alpha_composite(e, (max(0, int(cx - e.width / 2)), max(0, int(cy - e.height / 2))))
def fade(col, t, t0, d=0.2):
    if t0 <= 0: return tuple(col)   # v3 (2026-10-25): hook text must be fully visible on frame 1
    a = min(1.0, max(0.0, (t - t0) / d)); return tuple(int(BG[i] + (col[i] - BG[i]) * a) for i in range(3))
def fit(s, w, size, maxw):
    while size > 10 and F(w, size).getlength(s) > maxw: size -= 1
    return size
def text(d, xy, s, w, size, col, t, t0, maxw=860, anchor="mm", popit=False):
    if t < t0: return
    size = fit(s, w, size, maxw)
    if popit: size = size * pop_scale(t, t0)
    d.text(xy, s, font=F(w, size), fill=fade(col, t, t0), anchor=anchor)
CX, LX, RX = 502, 290, 718
T = cfg["timing"]; beats = cfg["beats"]; total = T["end"]
def side(img, d, sd, cx, t):
    t0 = sd["t"]; n = sd.get("n", 1); cols = sd.get("cols", 1); rows = int(np.ceil(n / cols))
    if n == 1:
        emoji(img, sd["emoji"], cx, 730, 190, t, sd.get("et", t0), maxw=330)
    else:
        cell = min(380 / cols, 270 / rows); px = int(cell * 0.86); stag = min(0.03, 0.7 / n)
        x0 = cx - cell * cols / 2 + cell / 2; y0 = 730 - cell * rows / 2 + cell / 2
        for i in range(n):
            r, c = divmod(i, cols); emoji(img, sd["emoji"], x0 + c * cell, y0 + r * cell, px, t, t0 + i * stag, maxw=cell * 0.92)
    text(d, (cx, 912), sd["value"], "Black", 58, sd["col"], t, t0, maxw=400, popit=True)
def frame(t):
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    text(d, (CX, 318), cfg["title"], "ExtraBold", 60, FG, t, 0)
    text(d, (CX, 390), cfg["subtitle"], "Bold", 38, GOLD, t, 0)
    text(d, (LX, 475), cfg["left"], "Black", 80, RED, t, 0, maxw=400)
    text(d, (RX, 475), cfg["right"], "Black", 80, GREEN, t, 0, maxw=400)
    d.line([(CX, 440), (CX, 960)], fill=GRID, width=3)
    if t < T["question"]:
        k = max(i for i, b in enumerate(beats) if b["start"] <= t) if t >= beats[0]["start"] else 0
        b = beats[k]
        text(d, (CX, 568), b["label"], "Bold", 40, GOLD, t, b["start"])
        b["m"]["col"] = RED; b["b"]["col"] = GREEN
        side(img, d, b["m"], LX, t); side(img, d, b["b"], RX, t)
    else:
        q = T["question"]
        text(d, (CX, 640), cfg["question"], "ExtraBold", 60, GOLD, t, q, popit=True)
        text(d, (CX, 735), cfg["question2"], "Bold", 44, FG, t, q + 1.0)
        emoji(img, "🤔", CX, 860, 150, t, q)
    y = 1000; RH = 43
    for b in beats:
        if t >= b["b"]["t"]:
            r = b["row"]; t0 = b["b"]["t"]
            emoji(img, r[0], 102, y, 30, t, t0, maxw=36)
            text(d, (132, y), r[1], "Bold", 26, MUTED, t, t0, maxw=300, anchor="lm")
            text(d, (590, y), r[2], "ExtraBold", 28, RED, t, t0, maxw=230)
            text(d, (840, y), r[3], "ExtraBold", 28, GREEN, t, t0, maxw=200)
            d.line([(80, y + RH / 2), (930, y + RH / 2)], fill=GRID, width=1)
        y += RH
    for i, line in enumerate(cfg["footer"]):
        d.text((CX, 1398 + i * 25), line, font=F("Regular", 19), fill=MUTED, anchor="mm")
    return img.convert("RGB")
if len(sys.argv) > 3:
    for pt in sys.argv[3].split(","):
        frame(float(pt)).save(out.replace(".mp4", f"_{pt}.png"))
    sys.exit()
frame(cfg["cover"]).save(out.replace(".mp4", "_cover.png"))
SR = 44100; track = np.zeros(int(SR * total) + SR)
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
P = cfg.get("pop_gain", 0.55)
add(pop(), 0.05, P)
for i, b in enumerate(beats):
    if i: add(whoosh(), max(0, b["start"] - 0.15), 0.25)
    for key, f0 in (("m", 800), ("b", 1000)):
        sd = b[key]
        if sd["emoji"] == "❌": add(thud(), sd["t"], P * 0.8); add(pop(600, 200), sd["t"], P * 0.7)
        else: add(pop(f0, 300), sd["t"], P)
        n = sd.get("n", 1)
        if n > 1:
            stag = min(0.03, 0.7 / n)
            for j in range(1, min(n, 8)): add(pop(1200, 500, 0.06), sd["t"] + j * stag * max(1, n // 8), P * 0.25)
    if b.get("chime"): add(chime(), b["b"]["t"], 0.35)
add(pop(), T["question"], P)
pcm = (np.clip(track[: int(SR * total)], -1, 1) * 32767).astype(np.int16)
sfx = out.replace(".mp4", "_sfx.wav")
with wave.open(sfx, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", sfx, "-i", cfg["voice"], "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-b:v", "6000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
    "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(int(total * FPS)):
    p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait()
print(json.dumps({"seconds": total, "frames": int(total * FPS), "rc": p.returncode}))
