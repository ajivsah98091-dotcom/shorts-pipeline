"""10,000 Futures QA: is the HOOK visible on frame 1?  (retention lesson 2026-10-25)
Usage: python3 qa_firstframe.py file.mp4|file.png [max_main_seconds=45]
Checks frame at t=0.00 (and 0.10 s for mp4): text-like bright pixels in the hook zone (y 269-1100, x 65-940)
must be >= MIN_PX and the bright region must be >= MIN_H px tall (a real headline, not just axis labels/footer).
Also warns if the main video (no outro) is longer than max_main_seconds. Exit code 1 = FAIL."""
import sys, subprocess, tempfile, os
import numpy as np
from PIL import Image
MIN_PX, MIN_H = 7000, 90
def load(path, t):
    if path.lower().endswith(".png"): return Image.open(path).convert("RGB")
    tmp = tempfile.mktemp(suffix=".png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", path, "-frames:v", "1", tmp], check=True)
    im = Image.open(tmp).convert("RGB"); os.remove(tmp); return im
def check(im):
    a = np.asarray(im).astype(int)
    a = a[90:900, 100:1820] if a.shape[1] > a.shape[0] else a[269:1100, 65:940]   # 16:9 long-form zone vs 9:16 Shorts zone
    mx, mn = a.max(axis=2), a.min(axis=2)
    bright = (mx > 170) | (((mx - mn) > 90) & (mx > 140))   # white/gold/red/green text, not muted grey (138,147,166) or grid
    bright = bright & ~((abs(a[:,:,0]-138) < 12) & (abs(a[:,:,1]-147) < 12) & (abs(a[:,:,2]-166) < 12))
    ys = np.where(bright.sum(axis=1) > 3)[0]
    h = (ys.max() - ys.min()) if len(ys) else 0
    return int(bright.sum()), int(h)
path = sys.argv[1]; maxd = float(sys.argv[2]) if len(sys.argv) > 2 else 45.0
ok = True
for t in ([0.0, 0.1] if path.lower().endswith(".mp4") else [0.0]):
    px, h = check(load(path, t)); good = px >= MIN_PX and h >= MIN_H; ok &= good
    print(f"frame t={t:.2f}s: hook pixels={px} (min {MIN_PX}), height={h}px (min {MIN_H}) -> {'PASS' if good else 'FAIL: hook not visible on frame 1'}")
if path.lower().endswith(".mp4"):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]))
    print(f"duration {d:.1f}s (main video without outro should be <= {maxd:.0f}s): {'OK' if d <= maxd else 'WARN: long - tighten the script unless the story truly needs it'}")
print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
