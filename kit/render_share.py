"""render_share.py (v1, 2026-10-29) - polished SHARE OUTRO for the US vs Europe channel (Ajiv: "keep the sharing outro very fine").
Appends a short (default 2.6 s) silent-voice share card to a finished main.mp4: last frame freezes, dims + blurs,
a card rises with a paper-plane icon, "SEND THIS TO" + a gold, topic-specific line (+ optional emoji) and a small share pill.
Soft whoosh + chime SFX. Safe zone respected (x 65-940, y 269-1440). No voice, no follow request (follow goes in the caption).
Usage: python3 render_share.py main.mp4 out.mp4 "SOMEONE WHO NEEDS A VACATION" [emoji] [dur]"""
import sys, subprocess, wave, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out, line2 = sys.argv[1], sys.argv[2], sys.argv[3]
emo = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else None
DUR = float(sys.argv[5]) if len(sys.argv) > 5 else 2.6
W, H, FPS = 1080, 1920, 30
FG, MUTED, GOLD, CARD, EDGE = (242, 244, 248), (138, 147, 166), (255, 209, 102), (22, 30, 46), (60, 72, 96)
FD = "/home/user/.fonts/extras/otf/"
F = lambda w, s: ImageFont.truetype(FD + f"Inter-{w}.otf", int(s))
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
tmp = out + "_tmp"; os.makedirs(tmp, exist_ok=True)
dur_src = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode())
subprocess.run(["ffmpeg", "-y", "-v", "error", "-sseof", "-0.3", "-i", src, "-frames:v", "1", f"{tmp}/last.png"], check=True)
last = Image.open(f"{tmp}/last.png").convert("RGB").resize((W, H))
blur = last.filter(ImageFilter.GaussianBlur(18))
def ease(u): u = min(1, max(0, u)); return 1 - (1 - u) ** 3
def back(u):  # ease-out-back for a gentle overshoot
    u = min(1, max(0, u)); c = 1.4; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def emoji_img(ch, px):
    im = Image.new("RGBA", (260, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=EF, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((int(im.width * px / im.height), px), Image.LANCZOS)
def plane(d, cx, cy, s, col):  # paper-plane share icon
    p = [(-1.0, 0.05), (1.0, -0.75), (0.35, 0.85), (0.05, 0.25)]
    d.polygon([(cx + x * s, cy + y * s) for x, y in p], fill=col)
    d.polygon([(cx + x * s, cy + y * s) for x, y in [(0.05, 0.25), (1.0, -0.75), (-0.1, 0.62)]], fill=tuple(int(c * 0.72) for c in col))
def wrap(d, txt, font, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
CX = 502  # centre of safe zone (65-940)
def frame(t):
    a = ease(t / 0.35)
    img = Image.blend(last, blur, a)
    img = Image.blend(img, Image.new("RGB", (W, H), (8, 12, 20)), 0.55 * a)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    u = back((t - 0.1) / 0.45); rise = int((1 - u) * 140); alpha = int(255 * ease((t - 0.1) / 0.3))
    x0, x1, y0 = 95, 910, 560 + rise
    nl = len(wrap(d, line2, F("Black", 64), 740)); y1 = y0 + 335 + nl * 78 + (130 if emo else 40)
    d.rounded_rectangle((x0, y0, x1, y1), 44, fill=CARD + (alpha,), outline=EDGE + (alpha,), width=3)
    # icon circle with pulse
    pulse = 1 + 0.08 * math.sin(max(0, t - 0.8) * 2 * math.pi * 1.2) * (t > 0.8)
    r = int(70 * pulse * min(1, back((t - 0.25) / 0.4)))
    if r > 2:
        d.ellipse((CX - r, y0 + 120 - r, CX + r, y0 + 120 + r), fill=GOLD + (alpha,))
        plane(d, CX - 4, y0 + 122, r * 0.55, (14, 20, 32))
    f1 = F("Bold", 44); f2 = F("Black", 64)
    d.text((CX, y0 + 245), "SEND THIS TO", font=f1, fill=FG + (alpha,), anchor="mm")
    lines = wrap(d, line2, f2, 740)
    a2 = int(255 * ease((t - 0.45) / 0.3))
    for i, ln in enumerate(lines):
        d.text((CX, y0 + 335 + i * 78), ln, font=f2, fill=GOLD + (a2,), anchor="mm")
    yb = y0 + 335 + len(lines) * 78 + 20
    img = img.convert("RGBA"); img.alpha_composite(lay)
    if emo and t > 0.7:
        e = emoji_img(emo, int(84 * min(1, back((t - 0.7) / 0.35)))); img.alpha_composite(e, (CX - e.width // 2, yb))
    # share pill below card
    d2 = ImageDraw.Draw(img); a3 = int(255 * ease((t - 0.9) / 0.3))
    if a3 > 0:
        pw, ph, py = 330, 78, y1 + 70
        pill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dp = ImageDraw.Draw(pill)
        dp.rounded_rectangle((CX - pw // 2, py, CX + pw // 2, py + ph), 39, outline=FG + (a3,), width=3)
        plane(dp, CX - 95, py + ph // 2, 20, FG + (a3,))
        dp.text((CX + 22, py + ph // 2), "SHARE", font=F("ExtraBold", 38), fill=FG + (a3,), anchor="mm")
        img.alpha_composite(pill)
    return img.convert("RGB")
n = int(round(DUR * FPS))
for i in range(n): frame(i / FPS).save(f"{tmp}/f{i:04d}.png")
frame(1.6).save(out.replace(".mp4", "_share_preview.png"))
# SFX: soft whoosh at 0, chime at 0.45
SR = 44100; sig = np.zeros(int(SR * DUR))
nw = int(SR * 0.45); tt = np.arange(nw) / SR
noise = np.random.default_rng(1).standard_normal(nw); noise = np.convolve(noise, np.ones(40) / 40, "same")
sig[:nw] += 0.25 * noise * np.sin(np.pi * tt / 0.45) ** 2
for f, st in ((1318.5, 0.45), (1975.5, 0.53)):
    nc = int(SR * 0.9); tc = np.arange(nc) / SR; s0 = int(SR * st)
    sig[s0:s0 + nc] += 0.18 * np.sin(2 * np.pi * f * tc) * np.exp(-tc * 5)[: len(sig[s0:s0 + nc])] if s0 + nc <= len(sig) else 0
sig = np.clip(sig, -1, 1)
with wave.open(f"{tmp}/sfx.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((sig * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%04d.png", "-i", f"{tmp}/sfx.wav",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-ar", "44100", "-ac", "2", "-shortest", f"{tmp}/share.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-i", f"{tmp}/share.mp4", "-filter_complex",
    "[0:v]fps=30,format=yuv420p[v0];[1:v]fps=30,format=yuv420p[v1];[0:a]aresample=44100,aformat=channel_layouts=stereo[a0];[1:a]aresample=44100,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print("done", out, round(dur_src + DUR, 2), "s")
