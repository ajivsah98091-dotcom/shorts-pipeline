"""US vs Europe - render_race.py (v1, 2026-10-29). QUESTION-FIRST comparison Short (Ajiv's FIX 2): frame 1 asks the question,
clue cards build tension, two bars race and the ANSWER lands at ~65-70% of the video, the last scene loops back to the opening question.
Scenes: 1 question (flags + '?' cards) -> 2 clues (cfg clues: card + people icons) -> 3 bar race (A stops first, B continues)
-> 4 gap -> converted into blocks (e.g. weeks) -> 5 loop card. Captions built in (y 1170). No outro. Writes out_cover.png (no answer shown).
Usage: python3 render_race.py config.json out.mp4 [t1,t2]."""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from captions import Captions
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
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
def person(d, cx, cy, s, col):
    d.ellipse([cx - 13 * s, cy - 44 * s, cx + 13 * s, cy - 18 * s], fill=col)
    d.rounded_rectangle([cx - 20 * s, cy - 14 * s, cx + 20 * s, cy + 36 * s], radius=14 * s, fill=col)
CX = 502; T = cfg["t"]; END = cfg["end"]; COVER = False
A, B = cfg["a"], cfg["b"]   # a = stops first (lower), b = higher; each {flag,value,x,col}
for _s in (A, B): _s["col"] = tuple(_s["col"])
cap = Captions(cfg["words"], y=1170, size=62)
def s1(img, d, t):
    text(d, (CX, 322), cfg["hook"], "Black", 84, FG, t, 0); text(d, (CX, 418), cfg["hook2"], "Black", 84, GOLD, t, 0)
    for side, t0 in ((cfg["left"], T["vis"]), (cfg["right"], T["vis"] + 0.15)):
        emoji(img, side["flag"], side["x"], 620, 150, t, t0)
        if t >= t0:
            sc = min(1.08, pop_scale(t, t0)); w, h = 240 * sc, 250 * sc
            d.rounded_rectangle([side["x"] - w / 2, 760, side["x"] + w / 2, 760 + h], radius=24, fill=CARD, outline=MUTED, width=3)
            d.text((side["x"], 760 + h / 2), "?", font=F("Black", 150 * sc), fill=GOLD, anchor="mm")
        text(d, (side["x"], 1060), side["label"], "ExtraBold", 40, FG, t, T[side["lt"]])
    text(d, (CX, 520), cfg["hook3"], "Bold", 44, MUTED, t, T["close"])
def s2(img, d, t):
    text(d, (CX, 322), "LET'S COUNT", "Black", 84, FG, t, T["s2"])
    c = cfg["clue1"]
    if t >= T["clue1"]:
        sc = min(1.05, pop_scale(t, T["clue1"]))
        d.rounded_rectangle([90, 420, 914, 600], radius=26, fill=CARD, outline=GREEN, width=4)
        emoji(img, c["emoji"], 180, 510, 90, t, T["clue1"]); emoji(img, c["flag"], 830, 510, 70, t, T["clue1"])
        text(d, (250, 480), c["l1"], "Black", 46, GREEN, t, T["clue1"], anchor="lm", maxw=520, popit=False)
        text(d, (250, 540), c["l2"], "Bold", 34, FG, t, T["clue1"], anchor="lm", maxw=520, popit=False)
    for (row, tk) in ((cfg["ppl_a"], "ppl_a"), (cfg["ppl_b"], "ppl_b")):
        if t < T[tk]: continue
        y = 740 if tk == "ppl_a" else 940
        emoji(img, row["flag"], 130, y, 70, t, T[tk])
        n = row["n"]; s = 1.0 if n <= 4 else 0.8; gap = 640 / max(n, 4)
        for i in range(n):
            if t >= T[tk] + i * 0.06: person(d, 230 + gap * i + gap / 2 - 30, y, s, GOLD if i == 0 else (70, 82, 104))
        text(d, (CX, y + 80), row["txt"], "ExtraBold", 40, FG, t, T[tk] + 0.3, popit=False)
def bars(img, d, t, show_labels=True):
    base, top = 1020, 500; vmax = B["value"]
    rate = A["value"] / max(0.1, T["a_val"] - T["race"])
    for side in (A, B):
        if t < T["race"]: v = 0
        elif side is A: v = min(A["value"], rate * (t - T["race"]))
        else:
            v = rate * (t - T["race"]) if t < T["a_val"] else A["value"] + (B["value"] - A["value"]) * ease((t - T["a_val"]) / max(0.1, T["b_val"] - T["a_val"]))
            v = min(v, B["value"])
        h = (base - top) * v / vmax; x = side["x"]
        d.rounded_rectangle([x - 110, base - max(h, 4), x + 110, base], radius=14, fill=side["col"])
        emoji(img, side["flag"], x, base + 45, 56, t, 0)
        final = (side is A and t >= T["a_val"]) or (side is B and t >= T["b_val"])
        lab = f"{side['value']:,}" if final else f"{int(v):,}"
        d.text((x, base - max(h, 4) - 40), lab, font=F("Black", 64 if final else 52), fill=side["col"] if final else FG, anchor="mm")
    d.line([(150, base), (860, base)], fill=MUTED, width=3)
def s3(img, d, t):
    text(d, (CX, 322), cfg["race_title"], "Black", 62, FG, t, T["s3"]); text(d, (CX, 395), cfg["race_sub"], "Bold", 36, MUTED, t, T["s3"])
    bars(img, d, t)
def s4(img, d, t):
    if t < T["blocks"]:
        text(d, (CX, 322), cfg["race_title"], "Black", 62, FG, t, 0, popit=False)
        bars(img, d, 99)
        ya, yb = 1020 - 520 * A["value"] / B["value"], 500
        if t >= T["gap"]:
            x = B["x"] + 150; d.line([(x, yb), (x, ya)], fill=GOLD, width=6); d.line([(x - 20, yb), (x + 20, yb)], fill=GOLD, width=6); d.line([(x - 20, ya), (x + 20, ya)], fill=GOLD, width=6)
            text(d, (CX, 400), cfg["gap_txt"], "Black", 64, GOLD, t, T["gap"])
    else:
        text(d, (CX, 322), cfg["gap_txt"], "Black", 80, GOLD, t, 0, popit=False)
        n = cfg["blocks"]; cols = 4
        for i in range(n):
            t0 = T["blocks"] + i * (T["blocks_end"] - T["blocks"]) / n
            if t < t0: continue
            r, c = divmod(i, cols); x = 210 + c * 160; y = 450 + r * 160; sc = min(1.0, pop_scale(t, t0))
            d.rounded_rectangle([x, y, x + 130 * sc, y + 130 * sc], radius=16, fill=CARD, outline=GOLD, width=4)
            d.text((x + 65 * sc, y + 65 * sc), f"W{i+1}", font=F("Black", 40 * sc), fill=GOLD, anchor="mm")
        text(d, (CX, 960), cfg["blocks_txt"], "Black", 52, FG, t, T["blocks_end"] - 0.6)
        text(d, (CX, 1040), cfg["blocks_txt2"], "ExtraBold", 44, RED, t, T["every"])
def s5(img, d, t):
    text(d, (CX, 322), cfg["hook"], "Black", 84, FG, t, T["s5"]); text(d, (CX, 418), cfg["hook2"], "Black", 84, GOLD, t, T["s5"])
    emoji(img, B["flag"], CX, 640, 170, t, T["s5"] + 0.3)
    text(d, (CX, 820), cfg["end_txt"], "Black", 96, RED, t, T["notclose"])
    text(d, (CX, 930), cfg["end_sub"], "ExtraBold", 44, MUTED, t, T["notclose"] + 0.3)
def footer(d):
    for i, s in enumerate(cfg["footer"]): d.text((CX, 1380 + i * 24), s, font=F("Regular", 20), fill=MUTED, anchor="mm")
def frame(t, captions=True):
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    if COVER: s1(img, d, 99); d.rectangle([0, 500, W, 560], fill=BG)
    elif t < T["s2"]: s1(img, d, t)
    elif t < T["s3"]: s2(img, d, t)
    elif t < T["s4"]: s3(img, d, t)
    elif t < T["s5"]: s4(img, d, t)
    else: s5(img, d, t)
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
add(pop(), 0.05, P); add(pop(800, 300), T["vis"], P); add(pop(1000, 300), T["vis"] + 0.15, P)
for k in ("s2", "s3", "s5"): add(whoosh(), T[k] - 0.15, 0.22)
for k in ("clue1", "ppl_a", "ppl_b", "gap"): add(pop(), T[k], P * 0.8)
k = T["race"]
while k < T["b_val"]: add(pop(1500, 900, 0.03), k, P * 0.15); k += 0.12
add(thud(), T["a_val"], P); add(chime(), T["b_val"], 0.3)
for i in range(cfg["blocks"]): add(pop(1200, 500, 0.06), T["blocks"] + i * (T["blocks_end"] - T["blocks"]) / cfg["blocks"], P * 0.4)
add(thud(), T["every"], P * 0.6); add(thud(), T["notclose"], P)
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
