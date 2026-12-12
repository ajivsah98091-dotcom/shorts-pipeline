import subprocess, re, io
import numpy as np
from PIL import Image, ImageDraw, ImageChops
D, SS = 116, 4; S = D*SS
def glyph(name, color, size):
    svg = open(f"svg/{name}.svg").read()
    svg = re.sub(r"<svg ", f'<svg fill="{color}" ', svg, 1)
    png = subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size)], input=svg.encode(), capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA")
def disc(fill):
    im = Image.new("RGBA", (S, S), (0,0,0,0)); ImageDraw.Draw(im).ellipse((0,0,S-1,S-1), fill=fill); return im
def center(base, g, dx=0, dy=0):
    base.alpha_composite(g, ((S-g.width)//2+dx, (S-g.height)//2+dy))
def mask(im):
    m = Image.new("L", (S,S), 0); ImageDraw.Draw(m).ellipse((0,0,S-1,S-1), fill=255)
    a = ImageChops.multiply(im.getchannel("A"), m); im.putalpha(a); return im.resize((D,D), Image.LANCZOS)
out = {}
b = disc((255,255,255,255)); center(b, glyph("youtube", "#FF0000", int(S*.64))); out["youtube"] = mask(b)
# instagram gradient
y, x = np.mgrid[0:S, 0:S]; t = np.clip((x/S*0.5 + (1-y/S)*0.5)*0  + ((S-y)+ (S-x))/ (2*S) , 0, 1)
stops = [(0,(81,91,212)),(0.3,(129,52,175)),(0.55,(221,42,123)),(0.78,(245,133,41)),(1,(254,218,117))]
t = 1 - (x + (S-y)) / (2*S)  # top-right=0(purple) .. bottom-left=1(yellow)
rgb = np.zeros((S,S,3))
for c in range(3):
    rgb[...,c] = np.interp(t, [s[0] for s in stops], [s[1][c] for s in stops])
g = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA")
center(g, glyph("instagram", "#FFFFFF", int(S*.56))); out["instagram"] = mask(g)
b = disc((0,0,0,255)); n = int(S*.54); o = int(S*.022)
center(b, glyph("tiktok", "#25F4EE", n), -o, -o); center(b, glyph("tiktok", "#FE2C55", n), o, o); center(b, glyph("tiktok", "#FFFFFF", n)); out["tiktok"] = mask(b)
b = disc((255,255,255,255)); center(b, glyph("facebook", "#0866FF", S)); out["facebook"] = mask(b)
b = disc((0,0,0,255)); center(b, glyph("threads", "#FFFFFF", int(S*.56))); out["threads"] = mask(b)
b = disc((255,255,255,255)); center(b, glyph("pinterest", "#E60023", S)); out["pinterest"] = mask(b)
for k, v in out.items(): v.save(f"icon_{k}.png")
row = Image.new("RGB", (6*130, 130), (14,20,32))
for i, k in enumerate(out): row.paste(out[k], (i*130+7, 7), out[k])
row.save("icons_row.png")
