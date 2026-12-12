"""10,000 Futures - render_verdict.py (v1, 2026-10-28). "What does the research say?" Short (myth test / study verdict), Pillar A.
Scene-by-scene reveal synced to the voice (Ajiv 2026-10-28: never the whole dashboard at once). Built for the card-vs-cash meta-analysis:
1 hook (card vs cash on a scale) -> 2 the evidence base (study counter + chips) -> 3 verdict gauge (YES, but SMALL, shrinking)
-> 4 where it differs (bars: average / visible purchases / charity) -> 5 the one-question takeaway.
Hook text fully opaque on frame 1, first visual pops 0.3 s, captions built in (y 1170). NOT a simulation -> table-lane 5 s outro (finish_table5.sh).
Usage: python3 render_verdict.py config.json out.mp4 [t1,t2] ; writes out_cover.png."""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from captions import Captions
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
W, H, FPS = 1080, 1920, 30
BG, FG, MUTED = (14, 20, 32), (242, 244, 248), (138, 147, 166)
GREEN, RED, GOLD, GRID, CARD = (61, 220, 151), (255, 92, 108), (255, 209, 102), (35, 43, 59), (24, 32, 48)
FD = "/home/user/.fonts/extras/otf/"
@lru_cache(None)
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", max(8, int(s)))
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
@lru_cache(None)
def raw(ch):
    im = Image.new("RGBA", (220, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=EF, embedded_color=True)
    return im.crop(im.getbbox())
def pop_scale(t, t0, dur=0.28):
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur); return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def emoji(img, ch, cx, cy, px, t, t0):
    s = 1.0 if t0 <= 0 else pop_scale(t, t0)
    if s <= 0: return
    r = raw(ch); px = max(4, int(px * s)); e = r.resize((max(1, int(r.width * px / r.height)), px), Image.LANCZOS)
    img.alpha_composite(e, (int(cx - e.width / 2), int(cy - e.height / 2)))
def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def text(d, xy, s, w, size, col, t, t0, maxw=860, anchor="mm", popit=True):
    if t < t0: return
    while size > 10 and F(w, size).getlength(s) > maxw: size -= 1
    if popit and t0 > 0: size = size * min(1.12, pop_scale(t, t0))
    d.text(xy, s, font=F(w, max(8, size)), fill=col, anchor=anchor)
def chip(d, cx, cy, s, col, t, t0, size=38):
    if t < t0: return
    sc = min(1.1, pop_scale(t, t0)); f = F("ExtraBold", size * sc); w = f.getlength(s) + 44 * sc; h = size * 1.6 * sc
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=h / 2, outline=col, width=4, fill=CARD)
    d.text((cx, cy), s, font=f, fill=col, anchor="mm")
CX = 502; T = cfg["t"]; END = cfg["end"]; COVER = False
cap = Captions(cfg["words"], y=cfg.get("cap_y", 1170), size=cfg.get("cap_size", 62))
def scene1(img, d, t):
    text(d, (CX, 330), cfg["hook"], "Black", 84, FG, t, 0); text(d, (CX, 428), cfg["hook2"], "Black", 84, GOLD, t, 0)
    if t >= T["vis"]:
        tilt = 0.0
        d.polygon([(CX - 40, 1010), (CX + 40, 1010), (CX, 930)], fill=MUTED); d.line([(CX, 930), (CX, 800)], fill=MUTED, width=8)
        d.line([(CX - 300, 800), (CX + 300, 800)], fill=FG, width=8)
        for x in (CX - 260, CX + 260): d.line([(x, 800), (x, 860)], fill=MUTED, width=4); d.arc([x - 110, 800, x + 110, 920], 0, 180, fill=FG, width=6)
        emoji(img, "\U0001F4B3", CX - 260, 690, 150, t, T["vis"]); emoji(img, "\U0001F4B5", CX + 260, 690, 150, t, T["vis"] + 0.15)
        text(d, (CX - 260, 1000), "CARD", "ExtraBold", 40, FG, t, T["vis"]); text(d, (CX + 260, 1000), "CASH", "ExtraBold", 40, GREEN, t, T["vis"] + 0.15)
    text(d, (CX, 540), "(probably)", "Bold", 44, MUTED, t, T["wont"])
def scene2(img, d, t):
    n = int(71 * ease((t - T["count"]) / 0.8)) if t >= T["count"] else 0
    text(d, (CX, 318), f"{n} STUDIES", "Black", 88, FG, t, T["s2"]); text(d, (CX, 400), "combined in one meta-analysis", "Bold", 38, MUTED, t, T["s2"])
    for k in range(n):
        r, c = divmod(k, 12); x = 150 + c * 62; y = 470 + r * 70
        d.rounded_rectangle([x, y, x + 46, y + 58], radius=6, fill=CARD, outline=GOLD, width=2)
        for j in range(3): d.line([(x + 9, y + 15 + j * 12), (x + 37, y + 15 + j * 12)], fill=MUTED, width=3)
    chip(d, CX, 940, "CARDS  vs  CASH", GOLD, t, T["cards"])
    chip(d, 320, 1040, "17 COUNTRIES", FG, t, T["countries"]); chip(d, 700, 1040, "11,257 PEOPLE", FG, t, T["countries"] + 0.4)
def gauge(d, t, val_t, target):
    cx, cy, r = CX, 900, 300
    segs = [("NONE", (70, 82, 104)), ("SMALL", GOLD), ("MEDIUM", (255, 160, 90)), ("LARGE", RED)]
    for i, (lab, col) in enumerate(segs):
        a0, a1 = 180 + i * 45, 180 + (i + 1) * 45
        d.arc([cx - r, cy - r, cx + r, cy + r], a0 + 1, a1 - 1, fill=col, width=46)
        am = np.radians((a0 + a1) / 2); d.text((cx + (r + 62) * np.cos(am), cy + (r + 62) * np.sin(am)), lab, font=F("Bold", 26), fill=MUTED, anchor="mm")
    v = target * ease((t - val_t) / 0.9) if t >= val_t else 0.0
    ang = np.radians(180 + v * 180); d.line([(cx, cy), (cx + (r - 40) * np.cos(ang), cy + (r - 40) * np.sin(ang))], fill=FG, width=10)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=FG)
def scene3(img, d, t):
    text(d, (CX, 318), "DO CARDS MAKE YOU SPEND MORE?", "Black", 62, FG, t, T["s3"])
    text(d, (CX, 420), "YES", "Black", 110, GREEN, t, T["yes"])
    if t >= T["effect"]: gauge(d, t, T["small"] - 0.3, 0.30)
    text(d, (CX, 990), "BUT SMALL", "Black", 70, GOLD, t, T["small"])
    text(d, (CX, 1070), "↘ and weaker over time", "ExtraBold", 44, RED, t, T["weak"])
ROWS = [("avg", "Average purchase", 0.135, MUTED, "row_avg"), ("vis", "Purchases others can see*", 0.55, RED, "row_vis"), ("cha", "Giving to charity", 0.023, GREEN, "row_cha")]
def scene4(img, d, t):
    text(d, (CX, 318), "WHAT MOST PEOPLE MISS", "Black", 72, GOLD, t, T["s4"]); text(d, (CX, 400), "it isn't the same everywhere", "Bold", 40, FG, t, T["same"])
    y = 520
    for key, lab, g, col, tk in ROWS:
        t0 = T[tk]
        if t >= t0:
            em = {"avg": "\U0001F6D2", "vis": "\U0001F440", "cha": "\U0001F397️"}[key]
            emoji(img, em, 140, y + 40, 70, t, t0); text(d, (200, y + 10), lab, "ExtraBold", 40, FG, t, t0, anchor="lm", popit=False, maxw=700)
            L = 690 * g / 0.6 * ease((t - t0 - 0.2) / 0.8); d.rounded_rectangle([200, y + 45, 200 + 690, y + 85], radius=20, fill=GRID)
            if L > 4: d.rounded_rectangle([200, y + 45, 200 + max(L, 40), y + 85], radius=20, fill=col)
        y += 170
    text(d, (890, 812), "MUCH STRONGER", "Black", 46, RED, t, T["stronger"], anchor="rm")
    text(d, (890, 982), "ALMOST ZERO", "Black", 46, GREEN, t, T["zero"], anchor="rm")
    if t >= T["row_avg"]: d.text((CX, 1075), "*based on fewer studies · bar = effect size (Hedges' g)", font=F("Regular", 24), fill=MUTED, anchor="mm")
def scene5(img, d, t):
    text(d, (CX, 330), "BEFORE YOU TAP", "Black", 80, FG, t, T["s5"]); text(d, (CX, 415), "for something people will notice", "Bold", 40, MUTED, t, T["notice"])
    emoji(img, "\U0001F4F1", CX, 560, 140, t, T["tap"])
    if t >= T["ask"]:
        sc = min(1.06, pop_scale(t, T["ask"])); w, h = 820 * sc, 330 * sc; cy = 850
        d.rounded_rectangle([CX - w / 2, cy - h / 2, CX + w / 2, cy + h / 2], radius=30, fill=CARD, outline=GOLD, width=6)
        text(d, (CX, cy - 100), "ASK ONE QUESTION", "Bold", 34, MUTED, t, T["ask"], popit=False)
    text(d, (CX, 820), "WOULD I HAND OVER", "Black", 60, GOLD, t, T["would"]); text(d, (CX, 900), "CASH FOR THIS?", "Black", 60, GOLD, t, T["would"])
    emoji(img, "\U0001F4B5", CX, 1065, 80, t, T["would"] + 0.4)
def footer(d):
    for i, s in enumerate(cfg["footer"]): d.text((CX, 1393 + i * 25), s, font=F("Regular", 20), fill=MUTED, anchor="mm")
def frame(t, captions=True):
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    if COVER:
        scene4(img, d, t); d.rectangle([0, 270, W, 450], fill=BG)
        text(d, (CX, 330), cfg["cover_title"], "Black", 84, FG, t, 0); text(d, (CX, 425), cfg["cover_sub"], "Black", 64, GOLD, t, 0)
    elif t < T["s2"]: scene1(img, d, t)
    elif t < T["s3"]: scene2(img, d, t)
    elif t < T["s4"]: scene3(img, d, t)
    elif t < T["s5"]: scene4(img, d, t)
    else: scene5(img, d, t)
    footer(d)
    if captions and not COVER: cap.draw(d, t)
    return img.convert("RGB")
COVER = True; frame(cfg["cover"], captions=False).save(out.replace(".mp4", "_cover.png")); COVER = False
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
P = cfg.get("pop_gain", 0.45)
add(pop(), 0.05, P); add(pop(800, 300), T["vis"], P); add(pop(1000, 300), T["vis"] + 0.15, P); add(thud(), T["wont"], P * 0.6)
for k in ("s2", "s3", "s4", "s5"): add(whoosh(), T[k] - 0.15, 0.25)
for j in range(10): add(pop(1300, 600, 0.05), T["count"] + j * 0.08, P * 0.25)
for k in ("cards", "countries"): add(pop(), T[k], P)
add(pop(), T["countries"] + 0.4, P * 0.8); add(chime(), T["yes"], 0.3); add(pop(700, 250), T["small"], P); add(thud(), T["weak"], P * 0.7)
for k in ("row_avg", "row_vis", "row_cha"): add(pop(), T[k], P * 0.8)
add(thud(), T["stronger"], P); add(pop(1200, 500), T["zero"], P * 0.8); add(pop(), T["tap"], P); add(pop(), T["ask"], P); add(chime(), T["would"], 0.3)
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
