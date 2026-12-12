import subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
O = "/home/user/outro/"
FONT = O + "inter/extras/otf/Inter-%s.otf"
BG, FG, MUTED, GOLD = (14, 20, 32), (242, 244, 248), (138, 147, 166), (255, 209, 102)
W, H, FPS, DUR = 1080, 1920, 30, 6.0
D = 116
CX = int(0.45 * W)
rows = [("youtube", "10,000 Futures"), ("instagram", "@10000futuressimulated"),
        ("tiktok", "@10000futuressimulated"), ("facebook", "10.000 Zukünfte"),
        ("threads", "@futures10000"), ("pinterest", "@10000futuressimulated")]
icons = {k: Image.open(O + f"icon_{k}.png").convert("RGBA") for k, _ in rows}
f_head = ImageFont.truetype(FONT % "Bold", 50)
f_sub = ImageFont.truetype(FONT % "Medium", 30)
f_name = ImageFont.truetype(FONT % "SemiBold", 42)
f_cta = ImageFont.truetype(FONT % "Black", 50)
f_tag = ImageFont.truetype(FONT % "Medium", 22)
tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
widest = max(tmp.textlength(n, font=f_name) for _, n in rows)
left = int(CX - (D + 34 + widest) / 2)
ROW_T = [0.35 + 0.28 * i for i in range(6)]
CTA_T = 2.25
def pop(t, t0, dur=0.28):
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur)
    return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def text_layer(txt, font, fill, alpha):
    w = int(tmp.textlength(txt, font=font)) + 20; h = font.size + 30
    L = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((10, h // 2), txt, font=font, fill=fill + (int(255 * alpha),), anchor="lm")
    return L
def frame(t):
    im = Image.new("RGBA", (W, H), BG + (255,)); dr = ImageDraw.Draw(im)
    a = min(1.0, t / 0.3)
    dr.text((CX, 300), "Find 10,000 Futures", font=f_head, fill=FG + (int(255 * a),), anchor="mm")
    dr.text((CX, 355), "One question. Real numbers. Every day.", font=f_sub, fill=MUTED + (int(255 * a),), anchor="mm")
    y = 435
    for (k, name), t0 in zip(rows, ROW_T):
        s = pop(t, t0)
        if s > 0:
            d = max(2, int(D * s))
            im.alpha_composite(icons[k].resize((d, d), Image.LANCZOS), (left + (D - d) // 2, y + (D - d) // 2))
            ta = min(1.0, (t - t0) / 0.2); tl = text_layer(name, f_name, FG, ta)
            im.alpha_composite(tl, (left + D + 24 + int(30 * (1 - ta)), y + D // 2 - tl.height // 2))
        y += D + 30
    y += 25
    s = pop(t, CTA_T, 0.32)
    if s > 0:
        if t > CTA_T + 0.6: s = 1 + 0.035 * np.sin(2 * np.pi * 1.2 * (t - CTA_T - 0.6))
        L = text_layer("Like · Share · Follow · Subscribe", f_cta, GOLD, 1.0)
        L = L.resize((max(2, int(L.width * s)), max(2, int(L.height * s))), Image.LANCZOS)
        im.alpha_composite(L, (CX - L.width // 2, y + 30 - L.height // 2))
    dr.text((CX, 1428), "AI voice · clone of creator", font=f_tag, fill=MUTED, anchor="mm")
    return im.convert("RGB")
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-pix_fmt", "yuv420p", "-b:v", "6000k", O + "outro_silent_t.mp4"], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait()
frame(DUR - 0.05).save(O + "outro_last_t.png")
SR = 44100; track = np.zeros(int(SR * DUR) + SR)
def add(sig, at, g):
    i = int(at * SR); track[i:i + len(sig)] += sig[: len(track) - i] * g
def env(n, k=6, attack=0.003):
    e = np.exp(-np.linspace(0, k, n)); a = int(attack * SR); e[:a] *= np.linspace(0, 1, a); return e
def popsnd(f0=900, f1=280, d=0.11):
    n = int(d * SR); f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n) + np.random.default_rng(2).normal(size=n) * env(n, 40) * 0.35
def chime():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * fr * tt) * a for fr, a in ((880, 1), (1320, .5), (1760, .25)))
    return s / 1.75 * np.exp(-tt * 3) * np.minimum(1, tt / 0.01)
for i, t0 in enumerate(ROW_T): add(popsnd(800 + 60 * i, 260 + 20 * i), t0, 0.28)
add(popsnd(1100, 350), CTA_T, 0.36); add(chime(), CTA_T, 0.20)
pcm = (np.clip(track[: int(SR * DUR)], -1, 1) * 32767).astype(np.int16)
with wave.open(O + "outro_sfx_t.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
