"""10,000 Futures - render_story.py (v1, 2026-10-30). PSYCHOLOGY-FIRST story Short (FIX 3): feeling -> relief -> reframe -> trick -> calm.
Scene-by-scene (R10): each scene replaces the previous one; every element pops at the word that names it.
Hook text is fully opaque on frame 1, first visual pops at 0.1 s. Captions built in (cfg cap_y, default 1170). No outro.
Scene element types (cfg "scenes": [{"start":s, "items":[...]}]):
  {"type":"text","t":..,"s":"TEXT","y":..,"size":..,"w":"ExtraBold","col":"gold|fg|red|green|muted","pop":true,"strike":t2}
  {"type":"emoji","t":..,"ch":"😣","x":..,"y":..,"px":..,"pulse":false}
  {"type":"warn","t":..,"x":..,"y":..,"r":..}            amber glowing check-engine style warning light
  {"type":"faces","t":..,"n":10,"cols":5,"ch":"🙂","alt":"😬","k":6,"t2":..,"y":..}   grid; first k switch to alt at t2
  {"type":"phone","t":..,"name_t":..,"name":"CAR BROKE 🚗","y":..}   savings-account card, name types in
  {"type":"jar","t":..,"coins":[t1,t2,..],"step":20,"y":..}   jar + coin drops + counter
v8: + "typed" {"type":"typed","t","s","x","y","size","col","cps":14,"until","bell":true,"snd_g","mute"} typewriter reveal of key info with typewriter sound + bell (~/kit/sfx/typewriter*.wav); v6 (2026-10-30, STANDARD FORMAT): + "anim" {"type":"anim","t","ch","px":560,"x","y" | "x0","x1","y0","y1","dur","until","bob":true,"pop":true,"speed"} big animated Google Noto emoji (CC BY 4.0, cached in ~/kit/anim, static Noto SVG fallback); any item may have "until"; cfg "size":[1920,1080] for landscape/long videos (CX, captions adapt); v5: + "fly" {"type":"fly","t","ch","x0","y0","x1","y1","dur","px","wobble","hide_after"} moving emoji; v4: cfg "sfx_mode":"minimal" (pops only on items/bar rows with "sfx": true, softer whoosh) and env AUDIO_ONLY=<video> to remix audio without re-rendering frames; v3 (2026-10-30): + "image" {"type":"image","t","path","x","y","w","zoom":0.05,"dur"} (AI illustration, soft edges, fade+slow zoom; t=0 = fully visible on frame 1);
v2: + "bars" {"type":"bars","y":..,"rows":[{"label","v":0-1,"txt","col","t"}]} and "count" {"type":"count","t","from","to","fmt":"${:.0f}B","dur","y","size","col"}.
Usage: python3 render_story.py config.json out.mp4 [preview_t1,...]. Writes out_cover.png (cfg "cover" items drawn as a static scene).
Palette BG #0E1420 / FG #F2F4F8 / muted #8A93A6 / green #3DDC97 / red #FF5C6C / gold #FFD166, safe zone x 65-940, y 269-1440."""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from captions import Captions
cfg = json.load(open(sys.argv[1])); out = sys.argv[2]
W, H = cfg.get("size", [1080, 1920]); FPS = 30   # v6: "size": [1920,1080] for long/landscape videos
BG = (14, 20, 32)
COL = {"fg": (242, 244, 248), "muted": (138, 147, 166), "green": (61, 220, 151), "red": (255, 92, 108), "gold": (255, 209, 102), "amber": (255, 170, 40)}
CARD, GRID = (24, 32, 48), (35, 43, 59)
FD = "/home/user/.fonts/extras/otf/"
CX = cfg.get("cx", 502 if W < H else W // 2)
@lru_cache(None)
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", max(8, int(s)))
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
@lru_cache(None)
def raw(ch):
    im = Image.new("RGBA", (260, 160), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=EF, embedded_color=True)
    return im.crop(im.getbbox())
@lru_cache(None)
def spr(ch, px):
    r = raw(ch); return r.resize((max(1, int(r.width * px / r.height)), px), Image.LANCZOS)
def ps(t, t0, dur=0.28):
    if t0 <= 0: return 1.0
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur); return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def emoji(img, ch, cx, cy, px, t, t0, pulse=False):
    s = ps(t, t0)
    if s <= 0: return
    if pulse and t > t0 + 0.3: s *= 1 + 0.05 * np.sin((t - t0) * 6)
    e = spr(ch, max(4, int(px * s))); img.alpha_composite(e, (int(cx - e.width / 2), int(cy - e.height / 2)))
def fit(s, w, size, maxw=860):
    while size > 10 and F(w, size).getlength(s) > maxw: size -= 1
    return size
def text(d, x, y, s, w, size, col, t, t0, pop=False, strike=None):
    if t < t0: return
    size = fit(s, w, size)
    if pop: size = size * min(1.15, ps(t, t0))
    if size < 6: return
    f = F(w, size); d.text((x, y), s, font=f, fill=col, anchor="mm", stroke_width=3, stroke_fill=(8, 12, 20))
    if strike is not None and t >= strike:
        L = f.getlength(s); u = min(1, (t - strike) / 0.3)
        d.line([(x - L / 2 - 10, y), (x - L / 2 - 10 + (L + 20) * u, y)], fill=COL["red"], width=max(6, int(size / 9)))
def warn(img, x, y, r, t, t0):
    s = ps(t, t0)
    if s <= 0: return
    glow = 0.75 + 0.25 * np.sin((t - t0) * 7)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    R = r * 1.6 * s; gd.ellipse([x - R, y - R, x + R, y + R], fill=COL["amber"] + (int(110 * glow),))
    g = g.filter(ImageFilter.GaussianBlur(40)); img.alpha_composite(g)
    d = ImageDraw.Draw(img); rr = r * s
    d.rounded_rectangle([x - rr * 1.25, y - rr, x + rr * 1.25, y + rr], radius=int(rr * 0.35), fill=(30, 22, 10), outline=COL["amber"], width=6)
    emoji(img, "⚠️", x, y - rr * 0.12, int(rr * 1.05), t, 0)
    text(d, x, y + rr * 0.72, "CHECK ENGINE", "ExtraBold", rr * 0.22, COL["amber"], t, 0)
def faces(img, it, t):
    n, cols = it["n"], it["cols"]; rows = int(np.ceil(n / cols)); cell = 150; y0 = it["y"] - cell * (rows - 1) / 2
    for i in range(n):
        r, c = divmod(i, cols); x = CX - cell * (cols - 1) / 2 + c * cell; y = y0 + r * cell
        t0 = it["t"] + i * 0.05
        alt = i < it["k"] and t >= it["t2"] + i * 0.06
        if alt:
            emoji(img, it["alt"], x, y, 120, t, it["t2"] + i * 0.06)
        else:
            emoji(img, it["ch"], x, y, 120, t, t0)
def phone(img, d, it, t):
    s = ps(t, it["t"])
    if s <= 0: return
    y = it["y"]; w2, h2 = 300 * min(s, 1.0), 300 * min(s, 1.0)
    d.rounded_rectangle([CX - w2, y - h2, CX + w2, y + h2], radius=40, fill=CARD, outline=GRID, width=4)
    if s < 0.95: return
    text(d, CX, y - 210, "NEW SAVINGS ACCOUNT", "Bold", 34, COL["muted"], t, 0)
    d.rounded_rectangle([CX - 250, y - 150, CX + 250, y - 40], radius=18, fill=(14, 20, 32), outline=COL["gold"], width=3)
    name = it["name"]; nt = it["name_t"]
    if t >= nt:
        k = min(len(name), int((t - nt) / 0.06) + 1); shown = name[:k]
        cur = "|" if k < len(name) and int(t * 4) % 2 == 0 else ""
        text(d, CX, y - 95, shown.replace("🚗", "").strip() + cur, "ExtraBold", 52, COL["gold"], t, nt)
        if k >= len(name): emoji(img, "🚗", CX, y + 70, 120, t, nt + 0.06 * len(name))
    else:
        text(d, CX, y - 95, "Name: ____", "Bold", 40, COL["muted"], t, 0)
def jar(img, d, it, t):
    if t < it["t"]: return
    y = it["y"]; emoji(img, "🫙", CX, y, 330, t, it["t"])
    n = sum(1 for c in it["coins"] if t >= c + 0.35)
    for i, c in enumerate(it["coins"]):
        if t >= c:
            u = min(1, (t - c) / 0.35); yy = y - 330 + u * (300 - i * 28); emoji(img, "🪙", CX + (i % 2) * 40 - 20, yy, 90, t, 0)
    if n: text(d, CX + 260, y - 120, f"${n * it['step']}", "Black", 70, COL["green"], t, 0)

def bars(d, it, t):
    x0 = it.get("x0", 120); BW = it.get("w", 780); y = it["y"]; gap = it.get("gap", 190)
    for i, r in enumerate(it["rows"]):
        if t < r["t"]: continue
        yy = y + i * gap; u = min(1.0, (t - r["t"]) / 0.6); u = 1 - (1 - u) ** 3
        text(d, x0, yy - 52, r["label"], "Bold", 36, COL["muted"], t, r["t"]) if False else None
        f = F("Bold", 46); d.text((x0, yy - 62), r["label"], font=f, fill=COL["fg"], anchor="lm")
        d.rounded_rectangle([x0, yy - 25, x0 + BW, yy + 65], radius=18, fill=GRID)
        w = max(1, BW * r["v"] * u)
        d.rounded_rectangle([x0, yy - 25, x0 + w, yy + 65], radius=18, fill=COL[r.get("col", "gold")])
        if u > 0.5:
            fv = F("Black", 84); outside = x0 + w + 20 + fv.getlength(r["txt"]) < x0 + BW + 40
            if outside: d.text((x0 + w + 20, yy + 20), r["txt"], font=fv, fill=COL[r.get("col", "gold")], anchor="lm", stroke_width=3, stroke_fill=(8, 12, 20))
            else: d.text((x0 + w - 20, yy + 20), r["txt"], font=fv, fill=COL["fg"], anchor="rm", stroke_width=3, stroke_fill=(8, 12, 20))
def vbars(img, d, it, t):   # v14 (2026-11-06): slower visible fill (dur, default 1.1 s), value counts up with the bar ("to"+"fmt"), icon/flag rides on top
    base = it.get("base", 1080); hmax = it.get("hmax", 640); bw = it.get("bw", 210)
    for r in it["rows"]:
        if t < r["t"]: continue
        dur = r.get("dur", it.get("dur", 1.1))
        u = min(1.0, (t - r["t"]) / dur); u = 1 - (1 - u) ** 3
        x = r["x"]; h = max(6, hmax * r["v"] * u); col = COL[r.get("col", "gold")]
        d.rounded_rectangle([x - bw / 2, base - h, x + bw / 2, base], radius=22, fill=col)
        txt = r["fmt"].format(r["to"] * u) if "to" in r and "fmt" in r else r["txt"]
        text(d, x, base - h - 58, txt, "Black", r.get("size", 88), col, t, r["t"])
        ic = r.get("flag") or r.get("icon")
        if ic: emoji(img, ic, x, base - h - 160, r.get("icon_px", 104), t, r["t"])
        d = ImageDraw.Draw(img)
        d.text((x, base + 38), r["label"], font=F("Bold", 40), fill=COL["fg"], anchor="mm")
def count(d, it, t):
    if t < it["t"]: return
    if it.get("until") is not None and t >= it["until"]: return
    u = min(1.0, (t - it["t"]) / max(0.01, it.get("dur", 1.0))); u = 1 - (1 - u) ** 3
    v = it["from"] + (it["to"] - it["from"]) * u
    text(d, it.get("x", CX), it["y"], it["fmt"].format(v), "Black", it.get("size", 150), COL[it.get("col", "gold")], t, it["t"], it.get("pop", False))

@lru_cache(None)
def loadimg(path, w):
    im = Image.open(path).convert("RGBA"); h = int(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    # soft vignette edges so the illustration melts into the background
    m = Image.new("L", im.size, 0); md = ImageDraw.Draw(m); r = int(min(im.size) * 0.08)
    md.rounded_rectangle([r, r, im.width - r, im.height - r], radius=r * 2, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(r)); im.putalpha(Image.composite(im.split()[3], Image.new("L", im.size, 0), m))
    return im
def image(img, it, t):
    t0 = it["t"]
    if t < t0: return
    u = 1.0 if t0 <= 0 else min(1.0, (t - t0) / 0.35)
    z = it.get("zoom", 0.05) * min(1.0, (t - max(t0, 0)) / max(0.1, it.get("dur", 6.0)))
    w = int(it.get("w", 760) * (0.92 + 0.08 * u) * (1 + z))
    im = loadimg(it["path"], w)
    if u < 1:
        a = im.split()[3].point(lambda v: int(v * u)); im = im.copy(); im.putalpha(a)
    x = int(it.get("x", CX) - im.width / 2); y = int(it["y"] - im.height / 2)
    img.alpha_composite(im, (max(-im.width + 1, x), max(-im.height + 1, y)) if x >= 0 and y >= 0 else (0, 0)) if False else _paste(img, im, x, y)
def _paste(img, im, x, y):
    cx0, cy0 = max(0, -x), max(0, -y); crop = im.crop((cx0, cy0, min(im.width, W - x), min(im.height, H - y)))
    img.alpha_composite(crop, (max(0, x), max(0, y)))

def fly(img, it, t):
    t0 = it["t"]; dur = it.get("dur", 0.8)
    if t < t0: return
    if it.get("hide_after") and t > t0 + dur + it["hide_after"]: return
    u = min(1.0, (t - t0) / dur); u = 1 - (1 - u) ** 3
    x = it["x0"] + (it["x1"] - it["x0"]) * u; y = it["y0"] + (it["y1"] - it["y0"]) * u
    if it.get("wobble"): y += 12 * np.sin((t - t0) * 9)
    emoji(img, it["ch"], x, y, it.get("px", 110), t, 0)

# ---- animated Noto emoji (Google, CC BY 4.0) with static Noto SVG fallback ----
import os, subprocess
ANIM_DIR = os.path.expanduser("~/kit/anim")
def _code(ch): return "_".join(f"{ord(c):x}" for c in ch if ord(c) != 0xfe0f)
@lru_cache(None)
def anim_frames(ch):
    os.makedirs(ANIM_DIR, exist_ok=True); c = _code(ch); f = f"{ANIM_DIR}/{c}.webp"
    if not os.path.exists(f):
        subprocess.run(["curl", "-sf", "-o", f, f"https://fonts.gstatic.com/s/e/notoemoji/latest/{c}/512.webp"])
    fr, du = [], []
    try:
        im = Image.open(f)
        for i in range(getattr(im, "n_frames", 1)):
            im.seek(i); fr.append(im.convert("RGBA").copy()); du.append(max(20, im.info.get("duration", 40) or 40) / 1000)
    except Exception:
        png = f"{ANIM_DIR}/{c}.png"
        if not os.path.exists(png):
            sv = f"{ANIM_DIR}/{c}.svg"
            subprocess.run(["curl", "-sf", "-o", sv, f"https://cdn.jsdelivr.net/gh/googlefonts/noto-emoji@v2.042/svg/emoji_u{c}.svg"])
            subprocess.run(["rsvg-convert", "-w", "512", "-h", "512", "-o", png, sv])
        try: fr, du = [Image.open(png).convert("RGBA")], [1.0]
        except Exception:
            r = raw(ch); fr, du = [r.resize((512, int(512 * r.height / r.width)), Image.LANCZOS)], [1.0]
        print("ANIM fallback(static):", ch, c)
    return fr, du, sum(du)
@lru_cache(None)
def custom_frames(path):   # v10: "img": square RGBA png used like an emoji sprite
    return [Image.open(path).convert("RGBA")], [1.0], 1.0
@lru_cache(maxsize=600)
def anim_sprite(ch, i, px):
    if ch.endswith(".png"): return custom_frames(ch)[0][0].resize((px, px), Image.LANCZOS)
    return anim_frames(ch)[0][i].resize((px, px), Image.LANCZOS)
def anim(img, it, t):
    t0 = it["t"]
    if t < t0: return
    if it.get("until") is not None and t >= it["until"]: return
    fr, du, tot = (custom_frames(it["img"]) if it.get("img") else anim_frames(it["ch"]))
    lt = ((t - t0) * it.get("speed", 1.0)) % tot; i = 0
    while i < len(du) - 1 and lt >= du[i]: lt -= du[i]; i += 1
    if it.get("frame") is not None: i = min(int(it["frame"]), len(fr) - 1)   # v9: freeze on one animation frame
    s = ps(t, t0) if it.get("pop", True) else 1.0
    md = it.get("dur", 0.0); u = 1.0 if not md else min(1.0, (t - t0) / md); u = 1 - (1 - u) ** 3
    x = it.get("x0", it.get("x", CX)) + (it.get("x1", it.get("x0", it.get("x", CX))) - it.get("x0", it.get("x", CX))) * u
    y = it.get("y0", it.get("y", 600)) + (it.get("y1", it.get("y0", it.get("y", 600))) - it.get("y0", it.get("y", 600))) * u
    if it.get("bob", True): y += 10 * np.sin((t - t0) * 2.2)
    px = max(8, int(it.get("px", 560) * s) // 8 * 8)
    e = anim_sprite(it.get("img") or it["ch"], i, px); _paste(img, e, int(x - px / 2), int(y - px / 2))
def typed(d, it, t):
    t0 = it["t"]
    if t < t0: return
    if it.get("until") is not None and t >= it["until"]: return
    full = it["s"]; n = min(len(full), int((t - t0) * it.get("cps", 14)) + 1)
    shown = full[:n]
    size = fit(full, "Black", it.get("size", 150)); f = F("Black", size)
    x = it.get("x", CX); y = it["y"]; L = f.getlength(full)
    d.text((x - L / 2, y), shown, font=f, fill=COL[it.get("col", "gold")], anchor="lm", stroke_width=3, stroke_fill=(8, 12, 20))
    if n < len(full) or int((t - t0) * 2.5) % 2 == 0:   # blinking cursor while typing, then 2.5 Hz blink
        cx = x - L / 2 + f.getlength(shown) + 8
        if n < len(full) or t < t0 + len(full) / it.get("cps", 14) + 1.2:
            d.rectangle([cx, y - size * 0.42, cx + max(6, size * 0.07), y + size * 0.42], fill=COL[it.get("col", "gold")])
def draw_items(img, items, t):
    d = ImageDraw.Draw(img)
    for it in items:
        ty = it["type"]
        if it.get("until") is not None and t >= it["until"] and ty not in ("count", "anim"): continue
        if ty == "anim": anim(img, it, t)
        elif ty == "typed": typed(d, it, t)
        elif ty == "text": text(d, it.get("x", CX), it["y"], it["s"], it.get("w", "ExtraBold"), it.get("size", 64), COL[it.get("col", "fg")], t, it["t"], it.get("pop", False), it.get("strike"))
        elif ty == "emoji": emoji(img, it["ch"], it.get("x", CX), it["y"], it.get("px", 200), t, it["t"], it.get("pulse", False))
        elif ty == "warn": warn(img, it.get("x", CX), it["y"], it.get("r", 160), t, it["t"])
        elif ty == "faces": faces(img, it, t)
        elif ty == "phone": phone(img, d, it, t)
        elif ty == "jar": jar(img, d, it, t)
        elif ty == "image": image(img, it, t)
        elif ty == "fly": fly(img, it, t)
        elif ty == "bars": bars(d, it, t)
        elif ty == "vbars": vbars(img, d, it, t)
        elif ty == "count": count(d, it, t)
        d = ImageDraw.Draw(img)
cap = Captions(cfg["words"], y=cfg.get("cap_y", 1170 if W < H else H - 150), size=cfg.get("cap_size", 62 if W < H else 64), cx=CX, maxw=cfg.get("cap_maxw", 860 if W < H else 1500))
scenes = cfg["scenes"]; total = cfg["end"]
def frame(t, captions=True):
    img = Image.new("RGBA", (W, H), BG + (255,))
    k = max(i for i, s in enumerate(scenes) if s["start"] <= t) if t >= scenes[0]["start"] else 0
    draw_items(img, scenes[k]["items"], t)
    d = ImageDraw.Draw(img)
    for i, line in enumerate(cfg["footer"]):
        d.text((CX, 1398 + i * 25), line, font=F("Regular", 20), fill=COL["muted"], anchor="mm")
    if captions: cap.draw(d, t)
    return img.convert("RGB")
def cover():
    img = Image.new("RGBA", (W, H), BG + (255,)); draw_items(img, cfg["cover"], 99.0); return img.convert("RGB")
if len(sys.argv) > 3:
    for pt in sys.argv[3].split(","):
        frame(float(pt)).save(out.replace(".mp4", f"_{pt}.png"))
    cover().save(out.replace(".mp4", "_cover.png")); sys.exit()
cover().save(out.replace(".mp4", "_cover.png"))
SR = 44100; track = np.zeros(int(SR * total) + SR)
def add(sig, at, gain):
    i = int(at * SR); track[i:i + len(sig)] += sig[: len(track) - i] * gain
def env(n, k=6, attack=0.003):
    e = np.exp(-np.linspace(0, k, n)); a = int(attack * SR); e[:a] *= np.linspace(0, 1, a); return e
def pop(f0=900, f1=280, dd=0.11):
    n = int(dd * SR); f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n) + np.random.default_rng(2).normal(size=n) * env(n, 40) * 0.35
def chime():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * fr * tt) * a for fr, a in ((880, 1), (1320, .5), (1760, .25)))
    return s / 1.75 * np.exp(-tt * 3) * np.minimum(1, tt / 0.01)
def whoosh():
    n = int(0.5 * SR); s = np.convolve(np.random.default_rng(1).normal(size=n), np.ones(60) / 60, "same")
    return s / np.abs(s).max() * np.sin(np.linspace(0, np.pi, n)) ** 2
def coin():
    n = int(0.25 * SR); tt = np.arange(n) / SR; return (np.sin(2 * np.pi * 2100 * tt) + 0.5 * np.sin(2 * np.pi * 3150 * tt)) * np.exp(-tt * 18)
P = cfg.get("pop_gain", 0.5)
# v7: situational sound library (ElevenLabs SFX, ~/kit/sfx/<name>.wav): item "snd":"cash" (+"snd_g" gain, "snd_dt" offset) replaces the pop;
#     cfg "sounds":[{"t":7.2,"n":"coins","g":0.5}] for free-standing hits. Names: ls ~/kit/sfx/*.wav
SFX_DIR = os.path.expanduser("~/kit/sfx")
@lru_cache(None)
def snd(name):
    with wave.open(f"{SFX_DIR}/{name}.wav") as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
        if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    return a
def add_snd(name, at, g):
    try: add(snd(name), max(0, at), g)
    except Exception as e: print("SFX missing:", name, e)
MIN = cfg.get("sfx_mode") == "minimal"   # v4: minimal = soft whoosh per scene + pops only on items with "sfx": true
for i, sc in enumerate(scenes):
    if i: add(whoosh(), max(0, sc["start"] - 0.12), 0.10 if MIN else 0.22)
    for it in sc["items"]:
        if it["type"] == "typed" and not it.get("mute"):   # v8: typewriter sound for typed key info
            dur = len(it["s"]) / it.get("cps", 14)
            try:
                tw = snd(it.get("tw", "typewriter")).copy(); k = min(len(tw), int(dur * SR) + int(0.05 * SR))
                tw = tw[:k]; fo = min(k, int(0.08 * SR)); tw[k - fo:] *= np.linspace(1, 0, fo)
                add(tw, it["t"], it.get("snd_g", 0.45))
                if it.get("bell", True): add_snd("typewriter_bell", it["t"] + dur + 0.05, it.get("bell_g", 0.35))
            except Exception as e: print("SFX missing typewriter", e)
            continue
        if it.get("snd"):
            for nm in ([it["snd"]] if isinstance(it["snd"], str) else it["snd"]): add_snd(nm, it["t"] + it.get("snd_dt", 0), it.get("snd_g", 0.5))
            continue
        if MIN and not it.get("sfx"): continue
        if it["t"] > 0.05: add(pop(), it["t"], P)
        if it["type"] == "faces": add(pop(1200, 500, 0.08), it["t2"], P * 0.6)
        if it["type"] == "phone": add(pop(1300, 600, 0.06), it["name_t"], P * 0.5)
        if it["type"] == "bars":
            for r in it["rows"]:
                if not MIN or r.get("sfx"): add(pop(700, 250, 0.12), r["t"], P)
        if it["type"] == "jar":
            for c in it["coins"]: add(coin(), c + 0.33, 0.35)
if not MIN: add(pop(), 0.1, P)
for c in cfg.get("chimes", []): add(chime(), c, 0.35)
for s_ in cfg.get("sounds", []): add_snd(s_["n"], s_["t"], s_.get("g", 0.5))
pcm = (np.clip(track[: int(SR * total)], -1, 1) * 32767).astype(np.int16)
sfx = out.replace(".mp4", "_sfx.wav")
with wave.open(sfx, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
import os
if os.environ.get("AUDIO_ONLY"):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.environ["AUDIO_ONLY"], "-i", sfx, "-i", cfg["voice"], "-filter_complex",
        "[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-movflags", "+faststart", out]); print(json.dumps({"audio_only": True, "rc": r.returncode})); sys.exit()
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", sfx, "-i", cfg["voice"], "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-b:v", "6000k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
    "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(int(total * FPS)):
    p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait()
print(json.dumps({"seconds": total, "frames": int(total * FPS), "rc": p.returncode}))
