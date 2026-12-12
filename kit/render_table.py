"""10,000 Futures - ANSWER-FIRST TABLE Short renderer (v1, 2026-10-25). Same palette/fonts/pop SFX/safe zone as render_compare.py.
Why: reels that win for small accounts show the WHOLE answer table from frame 1 (title + all rows visible), then emphasise rows as the voice reaches them.
Usage: python3 render_table.py config.json out.mp4 [preview_t1,t2,...]   (system python3, PYTHONPATH unset)
Outputs out.mp4 (voice + SFX, NO outro) and out_cover.png (frame at cfg['cover'], default question+0.6). Then QA with qa_firstframe.py and run finish.sh.
Config adds "captions": {"words": "words.json", "y": 1170, "size": 62} -> burned-in word-by-word captions (mandatory for every video since 2026-10-25).
Config: title, subtitle, assumption, cols[3], rows[{emoji,label,sub,time,interest,color(red|gold|green),t}] (t = second the voice reaches the row; row 0 should be 0.0),
        question, question2, ab[row indexes for A/B badges], footer[lines], voice, pop_gain, cover, timing{question,end}."""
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
ROWBG, ROWHI = (22, 29, 43), (32, 43, 66)
COL = {"red": RED, "gold": GOLD, "green": GREEN}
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
def emoji(img, ch, cx, cy, px, t=99, t0=-10):
    s = pop_scale(t, t0)
    if s <= 0: return
    e = spr(ch, max(4, int(px * s))); img.alpha_composite(e, (max(0, int(cx - e.width / 2)), max(0, int(cy - e.height / 2))))
def fit(s, w, size, maxw):
    while size > 10 and F(w, size).getlength(s) > maxw: size -= 1
    return size
def text(d, xy, s, w, size, col, maxw=860, anchor="mm", scale=1.0):
    size = fit(s, w, size, maxw) * scale
    d.text(xy, s, font=F(w, size), fill=col, anchor=anchor)
CX = 502
CAP = Captions(cfg["captions"]["words"], y=cfg["captions"].get("y", 1170), size=cfg["captions"].get("size", 62)) if cfg.get("captions") else None
T = cfg["timing"]; rows = cfg["rows"]; total = T["end"]; Q = T["question"]
RY0, RH, RS = 570, 120, 140        # first row top, row height, row spacing
LABX, TIMEX, INTX = 160, 600, 825
def frame(t):
    img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
    text(d, (CX, 330), cfg["title"], "ExtraBold", 62, FG)           # hook: fully visible on frame 1
    text(d, (CX, 405), cfg["subtitle"], "Bold", 40, GOLD)
    text(d, (CX, 452), cfg["assumption"], "Regular", 26, MUTED)
    text(d, (LABX, 535), cfg["cols"][0], "Bold", 24, MUTED, maxw=250, anchor="lm")
    text(d, (TIMEX, 535), cfg["cols"][1], "Bold", 24, MUTED, maxw=230)
    text(d, (INTX, 535), cfg["cols"][2], "Bold", 24, MUTED, maxw=200)
    act = max(i for i, r in enumerate(rows) if r["t"] <= t) if t < Q else None
    for i, r in enumerate(rows):
        top = RY0 + i * RS; cy = top + RH // 2; col = COL[r["color"]]
        hi = (act == i) or (t >= Q and i in cfg.get("ab", []))
        ocol = GOLD if t >= Q else col
        d.rounded_rectangle([70, top, 935, top + RH], radius=26, fill=ROWHI if hi else ROWBG, outline=ocol if hi else None, width=5)
        u = (t - r["t"]) / 0.28
        sc = 1 + 0.18 * np.sin(np.pi * u) if (act == i and r["t"] > 0 and 0 <= u <= 1) else 1.0
        if t >= Q and i in cfg.get("ab", []):
            k = cfg["ab"].index(i); s = pop_scale(t, Q + 0.15 * k)
            if s > 0:
                rad = int(36 * s); d.ellipse([105 - rad, cy - rad, 105 + rad, cy + rad], fill=GOLD)
                d.text((105, cy), "AB"[k], font=F("Black", 44 * s), fill=BG, anchor="mm")
        else:
            emoji(img, r["emoji"], 105, cy, 60)
        text(d, (LABX, cy - (16 if r.get("sub") else 0)), r["label"], "ExtraBold", 38, FG, maxw=270, anchor="lm")
        if r.get("sub"): text(d, (LABX, cy + 28), r["sub"], "Regular", 24, MUTED, maxw=270, anchor="lm")
        text(d, (TIMEX, cy), r["time"], "Black", 58, col, maxw=230, scale=sc)
        text(d, (INTX, cy), r["interest"], "Black", 50, col, maxw=190, scale=sc)
    if CAP: CAP.draw(d, t)          # burned-in captions (rule: every video)
    if t >= Q:
        s = pop_scale(t, Q)
        text(d, (CX, 1255), cfg["question"], "ExtraBold", 58, GOLD, scale=s)
        if t >= Q + 0.6:
            text(d, (CX - 20, 1318), cfg["question2"], "Bold", 42, FG)
            emoji(img, "\U0001F447", CX + 20 + F("Bold", 42).getlength(cfg["question2"]) / 2 + 20, 1318, 46, t, Q + 0.6)
    for i, line in enumerate(cfg["footer"]):
        d.text((CX, 1388 + i * 24), line, font=F("Regular", 18), fill=MUTED, anchor="mm")
    return img.convert("RGB")
if len(sys.argv) > 3:
    for pt in sys.argv[3].split(","):
        frame(float(pt)).save(out.replace(".mp4", f"_{pt}.png"))
    sys.exit()
frame(cfg.get("cover", Q + 0.6)).save(out.replace(".mp4", "_cover.png"))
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
P = cfg.get("pop_gain", 0.55)
add(thud(), 0.05, P * 0.8)
for i, r in enumerate(rows):
    if i: add(pop(800 + 80 * i, 300), r["t"], P)
add(chime(), rows[-1]["t"] + 0.05, 0.3)
add(pop(), Q, P)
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
