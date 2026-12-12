"""Burn captions into ANY finished 1080x1920 main.mp4 (no outro yet).  Usage: python3 burn_captions.py in.mp4 words.json out.mp4 [y=1170] [size=62]
Pick y where no other on-screen text sits (view a frame first)."""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from captions import Captions
src, wj, out = sys.argv[1:4]; y = int(sys.argv[4]) if len(sys.argv) > 4 else 1170; size = int(sys.argv[5]) if len(sys.argv) > 5 else 62
W, H, FPS = 1080, 1920, 30
cap = Captions(wj, y=y, size=size)
rd = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-vf", f"fps={FPS},scale={W}:{H}", "-"], stdout=subprocess.PIPE)
wr = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", src,
    "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-b:v", "6000k", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
i = 0
while True:
    b = rd.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    im = Image.frombuffer("RGB", (W, H), b).copy(); cap.draw(ImageDraw.Draw(im), i / FPS)
    wr.stdin.write(im.tobytes()); i += 1
wr.stdin.close(); wr.wait(); print("frames", i, "rc", wr.returncode)
