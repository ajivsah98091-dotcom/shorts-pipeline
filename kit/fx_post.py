"""10,000 Futures / US vs Europe - fx_post.py (v1, 2026-10-30). FREE post-effects on a finished main.mp4 (no AI credits).
1) EARTH ZOOM background: in a time window, pixels of the plain background colour (BG #0E1420) are replaced (soft key) by a
   NASA Blue Marble globe (public domain, ~/kit/fx/globe_*.jpg) that zooms from orbit toward a point; several legs cross-fade
   (e.g. USA -> Europe). Text/emoji/charts stay on top untouched; globe darkened so captions stay readable.
2) FLIP transitions: card-flip (horizontal squeeze through 0) centred on given scene-change times.
cfg json: {"in":"main.mp4","out":"main_fx.mp4","earth":{"start":0,"end":6.0,"dim":0.5,"legs":[
   {"img":"/home/user/kit/fx/globe_west_2048.jpg","t0":0,"t1":3.2,"z0":1.0,"z1":1.7,"px":0.42,"py":0.40},
   {"img":"/home/user/kit/fx/globe_east_2048.jpg","t0":3.0,"t1":6.0,"z0":1.4,"z1":2.4,"px":0.30,"py":0.22}],"fade_out":0.5},
   "flips":[6.0,15.6], "flip_dur":0.5}
Usage: python3 fx_post.py fx.json [preview_t1,preview_t2...]  (preview writes fx_<t>.png). Audio copied unchanged."""
import json, sys, subprocess
from functools import lru_cache
import numpy as np
from PIL import Image
cfg = json.load(open(sys.argv[1])); W, H, FPS = 1080, 1920, 30
BG = np.array([14, 20, 32], np.float32)
@lru_cache(None)
def globe(path):
    im = Image.open(path).convert("RGB"); P = im.width // 2          # pad with space-black so zoom boxes never leave the image
    out = Image.new("RGB", (im.width + 2 * P, im.height + 2 * P), (0, 0, 0)); out.paste(im, (P, P)); return out, im.width, P
def leg_frame(L, t):
    im, S, P = globe(L["img"]); u = min(1, max(0, (t - L["t0"]) / max(0.01, L["t1"] - L["t0"]))); u = u * u * (3 - 2 * u)
    z = L["z0"] * (L["z1"] / L["z0"]) ** u
    base = max(W, H) * 1.0            # globe width at z=1 ~ 1920 px tall frame cover
    vw, vh = S / z * W / base, S / z * H / base       # crop size in source pixels
    cx = P + S * (0.5 + (L["px"] - 0.5) * u); cy = P + S * (0.5 + (L["py"] - 0.5) * u)
    box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    return np.asarray(im.resize((W, H), Image.BILINEAR, box=box), np.float32)
def earth_bg(t):
    E = cfg["earth"]; acc = None; wsum = 0
    for L in E["legs"]:
        if t < L["t0"] - 0.0001 or t > L["t1"] + 0.0001: continue
        w = 1.0
        for O in E["legs"]:
            if O is L: continue
            if O["t0"] < L["t1"] and O["t0"] > L["t0"] and t > O["t0"]: w *= max(0, 1 - (t - O["t0"]) / (L["t1"] - O["t0"]))
        f = leg_frame(L, t); acc = f * w if acc is None else acc + f * w; wsum += w
    if acc is None: return None
    bg = acc / max(wsum, 1e-6) * E.get("dim", 0.5)
    fo = E.get("fade_out", 0.5)
    if t > E["end"] - fo: a = max(0, (E["end"] - t) / fo); bg = bg * a + BG * (1 - a)
    return bg
def key(frame, bg):
    d = np.abs(frame - BG).sum(axis=2, keepdims=True)
    a = np.clip((d - 14) / 30, 0, 1)                  # 0 = background pixel -> show globe
    return frame * a + bg * (1 - a)
def flip(frame, t):
    D = cfg.get("flip_dur", 0.5)
    for tc in cfg.get("flips", []):
        if abs(t - tc) < D / 2:
            s = abs(np.cos(np.pi * (t - tc + D / 2) / D)); s = max(s, 0.02)
            im = Image.fromarray(frame.astype(np.uint8)); w = max(2, int(W * s)); sq = im.resize((w, H), Image.BILINEAR)
            out = Image.new("RGB", (W, H), tuple(int(x) for x in BG)); out.paste(sq, ((W - w) // 2, 0))
            arr = np.asarray(out, np.float32); return arr * (0.55 + 0.45 * s) + BG * (0.45 - 0.45 * s)
    return frame
def process(frame, t):
    E = cfg.get("earth")
    if E and E["start"] <= t < E["end"]:
        bg = earth_bg(t)
        if bg is not None: frame = key(frame, bg)
    return flip(frame, t)
def read_frame_at(t):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", cfg["in"], "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
if len(sys.argv) > 2:
    for pt in sys.argv[2].split(","):
        t = float(pt); Image.fromarray(np.clip(process(read_frame_at(t), t), 0, 255).astype(np.uint8)).save(f"fx_{pt}.png")
    sys.exit()
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", cfg["in"], "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", cfg["in"], "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-b:v", "8000k", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", cfg["out"]], stdin=subprocess.PIPE)
n = 0; FS = W * H * 3
while True:
    buf = dec.stdout.read(FS)
    if len(buf) < FS: break
    t = n / FPS; f = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
    enc.stdin.write(np.clip(process(f, t), 0, 255).astype(np.uint8).tobytes()); n += 1
enc.stdin.close(); enc.wait(); print(json.dumps({"frames": n, "rc": enc.returncode}))
