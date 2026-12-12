"""10,000 Futures - render_spread.py (v1, 2026-10-28). "Same plan, different luck" Monte Carlo Short: SCENE-BY-SCENE reveal
(Ajiv 2026-10-28: never show the whole result dashboard at once; reveal one element at a time, synced to the voice).
Scenes (each replaces the previous): 1 hook (two bars, friend's grows 5x) -> 2 the 10,000 savers + inputs + shuffled real years ->
3 outcome histogram builds, P10 then P90 pop -> 4 crash timing (year 2 vs year 24) -> 5 takeaway.
Hook text is fully opaque on frame 1; first visual pops at 0.3 s. Captions built in (cfg captions.y, default 1170).
Usage: python3 render_spread.py config.json out.mp4 [t1,t2,...] (preview PNGs) ; writes out_cover.png (cfg cover).
Data: cfg returns_json = {"yrs":[...],"real":[...]} annual real total returns (Damodaran NYU, S&P 500 1928-2025)."""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from captions import Captions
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
def pop_scale(t, t0, dur=0.28):
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur); return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def emoji(img, ch, cx, cy, px, t, t0):
    s = pop_scale(t, t0)
    if s <= 0: return
    r = raw(ch); px = max(4, int(px * s)); e = r.resize((max(1, int(r.width * px / r.height)), px), Image.LANCZOS)
    img.alpha_composite(e, (int(cx - e.width / 2), int(cy - e.height / 2)))
def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def text(d, xy, s, w, size, col, t, t0, maxw=860, anchor="mm", popit=True):
    if t < t0: return
    while size > 10 and F(w, size).getlength(s) > maxw: size -= 1
    if popit and t0 > 0: size = size * min(1.12, pop_scale(t, t0))
    d.text(xy, s, font=F(w, max(8, size)), fill=col, anchor=anchor)
def chip(d, cx, cy, s, col, t, t0, size=40):
    if t < t0: return
    sc = min(1.1, pop_scale(t, t0)); f = F("ExtraBold", size * sc); w = f.getlength(s) + 44 * sc; h = size * 1.6 * sc
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=h / 2, outline=col, width=4, fill=(24, 32, 48))
    d.text((cx, cy), s, font=f, fill=col, anchor="mm")
CX = 502
T = cfg["t"]; END = cfg["end"]
D = json.load(open(cfg["returns_json"])); real = np.array(D["real"]); yrs = D["yrs"]
PMT, Y = cfg["pmt"], cfg["years"]
rng = np.random.default_rng(cfg.get("seed", 10000))
R = real[rng.integers(0, len(real), (10000, Y))]; M = (1 + R) ** (1 / 12) - 1; wealth = np.zeros(10000)
for y in range(Y):
    for k in range(12): wealth = (wealth + PMT) * (1 + M[:, y])
P10, P50, P90 = np.percentile(wealth, [10, 50, 90])
print(json.dumps({"P10": round(P10), "P50": round(P50), "P90": round(P90), "below_paid": float((wealth < PMT * 12 * Y).mean())}), file=sys.stderr)
XMAX = 1_500_000; NB = 30; HX0, HX1, HY0, HTOP = 112, 892, 1010, 680
counts = np.histogram(np.minimum(wealth, XMAX - 1), bins=NB, range=(0, XMAX))[0]
def hx(v): return HX0 + min(v, XMAX) / XMAX * (HX1 - HX0)
def path(rets):
    w, pts = 0.0, [0.0]
    for r in rets:
        m = (1 + r) ** (1 / 12) - 1
        for k in range(12): w = (w + PMT) * (1 + m); pts.append(w)
    return np.array(pts)
g = cfg["steady"]; base = path([g] * Y); ca = [g] * Y; ca[1] = -0.30; cb = [g] * Y; cb[23] = -0.30
PA, PB = path(ca), path(cb)
COVER = False
cap = Captions(cfg["words"], y=cfg.get("cap_y", 1170), size=cfg.get("cap_size", 62))
shuffle_rng = np.random.default_rng(7)
SH = [shuffle_rng.integers(0, len(real), 4) for _ in range(200)]
def card(d, cx, cy, i, t, t0):
    if t < t0: return
    r = real[i]; col = GREEN if r >= 0 else RED; sc = min(1.08, pop_scale(t, t0))
    w, h = 170 * sc, 74 * sc
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=14, fill=(24, 32, 48), outline=col, width=3)
    d.text((cx, cy - 13 * sc), str(yrs[i]), font=F("Bold", 24 * sc), fill=MUTED, anchor="mm")
    d.text((cx, cy + 16 * sc), f"{r*100:+.0f}%".replace("-", "−"), font=F("ExtraBold", 32 * sc), fill=col, anchor="mm")
def footer(d, lines):
    for i, s in enumerate(lines): d.text((CX, 1393 + i * 25), s, font=F("Regular", 20), fill=MUTED, anchor="mm")
def scene1(img, d, t):
    text(d, (CX, 330), cfg["hook"], "Black", 84, FG, t, 0)
    text(d, (CX, 428), cfg["hook2"], "Black", 84, GOLD, t, 0)
    base_y, bh = 1040, 100
    for cx, lab, col, grow in ((330, "YOU", RED, False), (680, "FRIEND", GREEN, True)):
        if t < T["bars"]: continue
        h = bh * min(1, pop_scale(t, T["bars"]))
        if grow and t >= T["grow"]: h = bh + bh * 4.2 * ease((t - T["grow"]) / 0.8)
        d.rounded_rectangle([cx - 105, base_y - h, cx + 105, base_y], radius=16, fill=col)
        d.text((cx, base_y + 40), lab, font=F("ExtraBold", 40), fill=col, anchor="mm")
        d.text((cx, base_y - h - 30), "$500/mo", font=F("Bold", 30), fill=MUTED, anchor="mm")
    if t >= T["five"]:
        sz = 150 * min(1.15, pop_scale(t, T["five"])); d.text((680, 800), "5×", font=F("Black", sz), fill=BG, anchor="mm")
    d.line([(160, 1040), (850, 1040)], fill=GRID, width=3)
def scene2(img, d, t):
    n = int(10000 * ease((t - T["count"]) / (T["count_end"] - T["count"]))) if t >= T["count"] else 0
    text(d, (CX, 318), f"{n:,} SAVERS", "Black", 80, FG, t, T["s2"])
    text(d, (CX, 398), "same plan · random luck", "Bold", 38, MUTED, t, T["s2"])
    if n:
        a = np.zeros((300, 760, 3), np.uint8); a[:] = BG
        k = np.arange(n); r, c = k // 125, k % 125
        ys, xs = (r * 3.75).astype(int), (c * 6.08).astype(int)
        for dy in range(2):
            for dx in range(3): a[np.minimum(ys + dy, 299), np.minimum(xs + dx, 759)] = GOLD
        img.paste(Image.fromarray(a), (122, 460))
    chip(d, 330, 830, "$500 / MONTH", GOLD, t, T["pmt"])
    chip(d, 680, 830, "25 YEARS", GOLD, t, T["pmt"] + 0.35)
    text(d, (CX, 920), "REAL US STOCK RETURNS 1928–2025", "ExtraBold", 38, FG, t, T["nyu"])
    text(d, (CX, 966), "S&P 500, after inflation · NYU Stern (Damodaran)", "Regular", 26, MUTED, t, T["nyu"])
    if t >= T["cards"]:
        if t < T["random"]: idx = [yrs.index(1928 + j) for j in range(4)]
        else: idx = SH[int((t - T["random"]) / 0.13) % len(SH)]
        for j, i in enumerate(idx): card(d, 205 + j * 198, 1060, int(i), t, T["cards"] + j * 0.12)
    if t >= T["random"]: text(d, (870, 1006), "\U0001F3B2", "Bold", 1, FG, t, 99)  # placeholder (emoji drawn below)
def scene3(img, d, t):
    if COVER:
        text(d, (CX, 318), cfg["cover_title"], "Black", 80, FG, t, 0); text(d, (CX, 405), cfg["cover_sub"], "Black", 64, GOLD, t, 0)
    else:
        text(d, (CX, 318), "HOW THEY ENDED", "Black", 80, FG, t, T["s3"])
    col_sub = GOLD if t >= T["today"] else MUTED
    if not COVER: text(d, (CX, 398), "after 25 years · in today's dollars", "Bold", 36, col_sub, t, T["s3"], popit=False)
    u = ease((t - T["s3"] - 0.1) / (T["p10"] - T["s3"] - 0.3)); bw = (HX1 - HX0) / NB
    for b in range(NB):
        h = counts[b] / counts.max() * (HY0 - HTOP - 60) * min(1, max(0, u * 1.6 - b / NB * 0.6))
        x0 = HX0 + b * bw; mid = (b + 0.5) * XMAX / NB
        col = (70, 82, 104)
        if t >= T["p10"] and mid < P10: col = RED
        if t >= T["p90"] and mid > P90: col = GREEN
        if h > 0: d.rectangle([x0 + 2, HY0 - h, x0 + bw - 2, HY0], fill=col)
    if t < T["p10"]:
        fr = np.random.default_rng(int(t * FPS))
        for _ in range(26):
            x = HX0 + fr.random() * (HX1 - HX0); y = 470 + fr.random() * 420; d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=GOLD)
    d.line([(HX0, HY0), (HX1, HY0)], fill=MUTED, width=3)
    for v, s in ((0, "$0"), (500_000, "$500K"), (1_000_000, "$1M"), (1_500_000, "$1.5M+")):
        d.text((hx(v), HY0 + 30), s, font=F("Bold", 26), fill=MUTED, anchor="mm")
    if t >= T["p10"]:
        x = hx(P10); d.line([(x, 500), (x, HY0)], fill=RED, width=5)
        text(d, (x + 16, 510), "UNLUCKY 10%", "ExtraBold", 36, RED, t, T["p10"], anchor="lm", maxw=360)
        text(d, (x + 16, 565), "UNDER $180K", "Black", 52, RED, t, T["p10"], anchor="lm", maxw=370)
    if t >= T["p90"]:
        x = hx(P90); d.line([(x, 500), (x, HY0)], fill=GREEN, width=5)
        text(d, (x + 16, 510), "LUCKY 10%", "ExtraBold", 36, GREEN, t, T["p90"], anchor="lm", maxw=330)
        text(d, (x + 16, 565), "OVER $900K", "Black", 52, GREEN, t, T["p90"], anchor="lm", maxw=330)
CX0, CX1, CY0, CY1, VMAX = 150, 880, 950, 490, 400_000
def cxy(m, v): return (CX0 + m / (Y * 12) * (CX1 - CX0), CY0 - v / VMAX * (CY0 - CY1))
def curve(d, p, u, col, w):
    n = max(2, int(len(p) * u)); pts = [cxy(m, p[m]) for m in range(n)]; d.line(pts, fill=col, width=w, joint="curve")
def scene4(img, d, t):
    text(d, (CX, 318), "THE LAST YEARS DECIDE", "Black", 72, GOLD, t, T["s4"])
    text(d, (CX, 398), "same −30% crash, different timing", "Bold", 36, MUTED, t, T["crashA"])
    d.line([(CX0, CY0), (CX1, CY0)], fill=MUTED, width=3)
    for yy in (0, 5, 10, 15, 20, 25): d.text((cxy(yy * 12, 0)[0], CY0 + 28), f"yr {yy}", font=F("Bold", 24), fill=MUTED, anchor="mm")
    for v in (100_000, 200_000, 300_000, 400_000):
        y = cxy(0, v)[1]; d.line([(CX0, y), (CX1, y)], fill=GRID, width=1); d.text((CX0 - 10, y), f"${v//1000}K", font=F("Regular", 22), fill=MUTED, anchor="rm")
    curve(d, base, ease((t - T["s4"]) / 1.4), (90, 100, 125), 4)
    if t >= T["crashA"]:
        curve(d, PA, ease((t - T["crashA"]) / 1.6), GOLD, 7); x, y = cxy(24, PA[24]); emoji(img, "\U0001F4A5", x, y - 40, 60, t, T["yr2"])
        text(d, (300, 1022), "CRASH IN YEAR 2", "Bold", 28, MUTED, t, T["yr2"]); text(d, (300, 1102), "−$16K", "Black", 46, GOLD, t, T["tiny"])
    if t >= T["crashB"]:
        curve(d, PB, ease((t - T["crashB"]) / 1.2), RED, 7)
        if t >= T["yr24"]: x, y = cxy(23 * 12 + 11, PB[23 * 12 + 11]); emoji(img, "\U0001F4A5", x, y - 50, 80, t, T["yr24"])
        text(d, (700, 1022), "CRASH IN YEAR 24", "Bold", 28, MUTED, t, T["yr24"]); text(d, (700, 1102), "−$128K", "Black", 52, RED, t, T["every"])
def scene5(img, d, t):
    text(d, (CX, 360), "YOU CAN'T CHOOSE", "Black", 70, FG, t, T["s5"])
    text(d, (CX, 440), "YOUR LUCK", "Black", 70, RED, t, T["s5"] + 0.3)
    emoji(img, "\U0001F3B2", CX, 580, 130, t, T["s5"] + 0.3)
    text(d, (CX, 750), "YOU CAN CHOOSE", "Black", 64, FG, t, T["can"])
    text(d, (CX, 830), "HOW MUCH RISK YOU CARRY", "ExtraBold", 50, GOLD, t, T["risk"])
    text(d, (CX, 895), "right before you need the money", "Bold", 40, FG, t, T["before"])
    if t >= T["risk"]:
        y = 1010; d.rounded_rectangle([170, y - 12, 834, y + 12], radius=12, fill=(40, 50, 70))
        d.rounded_rectangle([170, y - 12, 502, y + 12], radius=12, fill=GOLD)
        d.ellipse([502 - 26, y - 26, 502 + 26, y + 26], fill=FG)
        d.text((170, y + 50), "LOWER RISK", font=F("Bold", 26), fill=MUTED, anchor="lm"); d.text((834, y + 50), "HIGHER RISK", font=F("Bold", 26), fill=MUTED, anchor="rm")
def frame(t, captions=True):
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    if t < T["s2"]: scene1(img, d, t); fl = cfg["footer"]
    elif t < T["s3"]:
        scene2(img, d, t); fl = cfg["footer"]
        if t >= T["random"]: emoji(img, "\U0001F3B2", 905, 990, 60, t, T["random"])
    elif t < T["s4"]: scene3(img, d, t); fl = cfg["footer"]
    elif t < T["s5"]: scene4(img, d, t); fl = cfg["footer4"]
    else: scene5(img, d, t); fl = cfg["footer5"]
    footer(d, fl)
    if captions: cap.draw(d, t)
    return img.convert("RGB")
if len(sys.argv) > 3:
    COVER = True; frame(cfg["cover"], captions=False).save(out.replace(".mp4", "_cover.png")); COVER = False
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
add(pop(), 0.05, P); add(pop(800, 300), T["bars"], P); add(whoosh(), T["grow"], 0.25); add(pop(1100, 400), T["five"], P)
for k in ("s2", "s3", "s4", "s5"): add(whoosh(), T[k] - 0.15, 0.25)
for j in range(10): add(pop(1300, 600, 0.05), T["count"] + j * (T["count_end"] - T["count"]) / 10, P * 0.25)
add(pop(), T["pmt"], P); add(pop(), T["pmt"] + 0.35, P); add(pop(700, 300), T["nyu"], P * 0.8)
for j in range(4): add(pop(1000, 500, 0.06), T["cards"] + j * 0.12, P * 0.4)
k = T["random"]
while k < T["s3"] - 0.1: add(pop(1500, 900, 0.03), k, P * 0.18); k += 0.13
add(thud(), T["p10"], P); add(pop(600, 200), T["p10"], P * 0.8); add(chime(), T["p90"], 0.35)
add(pop(), T["crashA"], P * 0.7); add(thud(), T["yr2"], P * 0.5); add(pop(), T["crashB"], P * 0.7); add(thud(), T["yr24"], P * 1.1); add(pop(600, 200), T["every"], P)
add(pop(), T["s5"], P); add(pop(), T["can"], P); add(chime(), T["risk"], 0.25)
pcm = (np.clip(track[: int(SR * END)], -1, 1) * 32767).astype(np.int16)
sfx = out.replace(".mp4", "_sfx.wav")
with wave.open(sfx, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
COVER = True; frame(cfg["cover"], captions=False).save(out.replace(".mp4", "_cover.png")); COVER = False
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", sfx, "-i", cfg["voice"], "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-b:v", "6000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
    "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(int(END * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait(); print(json.dumps({"seconds": END, "rc": p.returncode}))
