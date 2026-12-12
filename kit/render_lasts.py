"""10,000 Futures - 'How long does $X last?' Short renderer (safe-zone layout).
Usage: ~/venv/bin/python render_lasts.py config.json out.mp4
v2 (2026-10-24): fills the cross-platform safe zone (top 14%, bottom 25%, left 6%, right 13%), bigger chart + fonts, auto y-scale. v1 kept as render_lasts_v1.py.
Timings (seconds) come from the voiceover word timestamps; the video is built around the voice.
Outputs: out.mp4 (voice + sfx, NO outro), out_cover.png. Then run finish.sh to append the outro.
v3 (2026-10-25): frame-1 hook overlay (optional keys hook, hook_sub, hook_size, hook_until; default "<final broke>% GO BROKE").
Config keys: start, spend, safe_spend, years, mu, vol, seed, question, voice, pop_gain, footer,
             safe_label, timing{move_start,sim_start,y15,y20,y30,result,safe,question,end}
"""
import json, sys, subprocess, wave
from functools import lru_cache
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib import font_manager
from matplotlib.animation import FuncAnimation, FFMpegWriter
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image, ImageDraw, ImageFont

for f in font_manager.findSystemFonts() + font_manager.findSystemFonts("/home/user/outro/inter/extras/otf"):
    if "Inter" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams["font.family"] = "Inter"

cfg = json.load(open(sys.argv[1]))
out = sys.argv[2]
T = cfg["timing"]
total = T["end"]
FPS = 30
BG, FG, MUTED = "#0E1420", "#F2F4F8", "#8A93A6"
GREEN, RED, GOLD = "#3DDC97", "#FF5C6C", "#FFD166"
N = 10_000
years = cfg["years"]; months = years * 12
start, spend = cfg["start"], cfg["spend"]

def simulate(spend_m, seed):
    rng = np.random.default_rng(seed)
    mu, sig = cfg["mu"], cfg["vol"]
    mm = np.log(1 + mu) / 12 - 0.5 * (sig / np.sqrt(12)) ** 2
    ms = sig / np.sqrt(12)
    r = np.exp(rng.normal(mm, ms, (N, months)))
    bal = np.zeros((N, months + 1)); bal[:, 0] = start
    for t in range(months):
        bal[:, t + 1] = np.maximum((bal[:, t] - spend_m) * r[:, t], 0)
    return bal

bal = simulate(spend, cfg.get("seed", 11))
broke_pct = (bal <= 0).mean(axis=0) * 100
safe_bal = simulate(cfg["safe_spend"], cfg.get("seed", 11))
safe_ok = (safe_bal[:, -1] > 0).mean() * 100
final_broke = broke_pct[-1]
med = np.median(bal, axis=0)
rng = np.random.default_rng(3)
sample = rng.choice(N, 90, replace=False)
x = np.arange(months + 1) / 12
kt = [T.get("move_start", 0.0), T["y15"], T["y20"], T["y30"]]
ky = [0, years / 2, years * 2 / 3, years]
def year_at(t):
    return float(np.interp(t, kt, ky))

EMOJI_FONT = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
@lru_cache(None)
def sprite(ch):
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=EMOJI_FONT, embedded_color=True)
    return np.asarray(im.crop(im.getbbox()))
def pop_scale(t, t0, dur=0.28):
    if t < t0: return 0.0
    u = min(1.0, (t - t0) / dur)
    return (0.4 + 0.6 * u) + 0.22 * np.sin(np.pi * u)
def money(v):
    if v >= 1e6: return f"${v/1e6:.1f}M"
    return f"${v/1e3:,.0f}K" if v >= 1e3 else f"${v:,.0f}"

fig = plt.figure(figsize=(10.8, 19.2), dpi=100, facecolor=BG)
# v2 layout: safe zone = top 14%, bottom 25%, left 6%, right 13% (Meta/TikTok/YouTube union)
ax = fig.add_axes([0.15, 0.43, 0.69, 0.285], facecolor=BG)
_top = np.percentile(bal[sample].max(axis=1), 80) * 1.05
_step = 250e3 if _top < 2e6 else 500e3
ymax = max(start * 1.6, np.ceil(_top / _step) * _step)
live = []
CX = 0.465
def emoji(ch, xf, yf, t0, t, size=1.0):
    s = pop_scale(t, t0)
    if s <= 0: return
    ab = AnnotationBbox(OffsetImage(sprite(ch), zoom=size * s), (xf, yf), xycoords="figure fraction", frameon=False)
    fig.add_artist(ab); live.append(ab)
def ptext(xf, yf, s, t0, t, **kw):
    if t < t0: return
    a = 1.0 if t0 <= 0 else min(1.0, (t - t0) / 0.2)   # v3: frame-1 text fully visible
    fig.text(xf, yf, s, ha="center", va="center", alpha=a, parse_math=False, **kw)

steps = []
for lvl in range(5, int(final_broke) + 1, 5):
    m = int(np.argmax(broke_pct >= lvl))
    steps.append(float(np.interp(m / 12, ky, kt)))

def draw(i):
    t = i / FPS
    for a in list(fig.texts): a.remove()
    while live: live.pop().remove()
    ax.clear(); ax.set_facecolor(BG)
    yr = year_at(t); k = int(round(yr * 12))
    ptext(CX + 0.03, 0.835, f"{money(start)} · spend ${spend:,}/mo", 0, t, color=FG, fontsize=41, fontweight="bold")
    emoji("💰", 0.095, 0.835, 0.05, t, 0.40)
    ptext(CX, 0.797, cfg.get("title2", "How long does it last?"), 0, t, color=GOLD, fontsize=33, fontweight="bold")
    # v3 HOOK OVERLAY (retention lesson 2026-10-25): the scary result is on screen from frame 1 until hook_until (default 2.0 s)
    hk_until = cfg.get("hook_until", 2.0)
    if t < hk_until:
        ha = 1.0 if t < hk_until - 0.3 else max(0.0, (hk_until - t) / 0.3)
        fig.text(0.465, 0.585, cfg.get("hook", f"{final_broke:.0f}% GO BROKE"), ha="center", va="center", parse_math=False,
                 color=RED, fontsize=cfg.get("hook_size", 92), fontweight="black", alpha=ha,
                 bbox=dict(boxstyle="round,pad=0.25", fc=BG, ec="none", alpha=0.85 * ha))
        fig.text(0.465, 0.535, cfg.get("hook_sub", "after 30 years"), ha="center", va="center", parse_math=False,
                 color=FG, fontsize=38, fontweight="bold", alpha=ha)
    bp = broke_pct[k]
    bounce = max([pop_scale(t, s0) for s0 in steps if s0 <= t] + [1.0]) if steps else 1.0
    bounce = bounce if any(0 <= t - s0 < 0.28 for s0 in steps) else 1.0
    emoji("💀", 0.20, 0.748, 0.0, t, 0.50 * bounce)
    fig.text(0.50, 0.748, f"Broke: {bp:.0f}%", ha="center", va="center", parse_math=False,
             color=RED if bp >= 0.5 else MUTED, fontsize=60 * bounce, fontweight="black")
    
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(colors=MUTED, labelsize=20, length=0)
    ax.set_xlim(0, years); ax.set_ylim(-0.02 * ymax, ymax)
    ax.yaxis.set_major_formatter(lambda v, _: "$0" if v == 0 else money(v))
    ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(500e3 if ymax > 1.2e6 else 250e3))
    ax.xaxis.set_major_formatter(lambda v, _: f"yr {int(v)}")
    ax.grid(axis="y", color="#232B3B", lw=1.5)
    ax.axhline(0, color=RED, lw=2, alpha=0.6)
    for p in sample:
        path = bal[p, :k + 1]; dead = path[-1] <= 0
        ax.plot(x[:k + 1], path, color=RED if dead else GREEN, lw=1.9 if dead else 1.4, alpha=0.6 if dead else 0.25)
    ax.plot(x[:k + 1], med[:k + 1], color=FG, lw=5)
    ax.plot(x[k], med[k], "o", color=FG, ms=12)
    ax.text(0.03, 0.96, f"Year {int(yr)}", transform=ax.transAxes, ha="left", va="top", color=MUTED, fontsize=30, fontweight="bold")
    emoji("🎲", 0.80, 0.748, T["sim_start"], t, 0.28)
    if t >= T["result"]:
        ptext(0.37, 0.386, f"${spend:,}/mo", T["result"], t, color=FG, fontsize=36, fontweight="bold")
        ptext(0.66, 0.386, f"{final_broke:.0f}% broke", T["result"], t, color=RED, fontsize=36, fontweight="black")
        emoji("💀", 0.12, 0.386, T["result"], t, 0.34)
        ptext(0.37, 0.346, f"${cfg['safe_spend']:,}/mo", T["safe"], t, color=FG, fontsize=36, fontweight="bold")
        ptext(0.66, 0.346, f"{safe_ok:.0f}% safe", T["safe"], t, color=GREEN, fontsize=36, fontweight="black")
        emoji("✅", 0.12, 0.346, T["safe"], t, 0.34)
        ptext(0.37, 0.322, cfg.get("safe_label", "Morningstar safe rate: 3.7%"), T["safe"], t, color=MUTED, fontsize=19)
    ptext(CX - 0.03, 0.289, cfg["question"], T["question"], t, color=GOLD, fontsize=36, fontweight="bold")
    emoji("🤔", 0.82, 0.289, T["question"], t, 0.30)
    fig.text(CX, 0.257, cfg.get("footer", "Simulation, not financial advice. Sources: Morningstar 2025, Trinity study."),
             ha="center", color=MUTED, fontsize=14)

if cfg.get("preview_at") is not None:
    for pt in cfg["preview_at"]:
        draw(int(pt * FPS)); fig.savefig(out.replace(".mp4", f"_{pt}.png"), facecolor=BG)
    sys.exit()
silent = out.replace(".mp4", "_silent.mp4")
FuncAnimation(fig, draw, frames=int(total * FPS)).save(silent, writer=FFMpegWriter(fps=FPS, bitrate=6000, extra_args=["-pix_fmt", "yuv420p"]))
draw(int((total - 0.1) * FPS)); fig.savefig(out.replace(".mp4", "_cover.png"), facecolor=BG)
SR = 44100
track = np.zeros(int(SR * total) + SR)
def add(sig, at, gain):
    i = int(at * SR); track[i:i + len(sig)] += sig[: len(track) - i] * gain
def env(n, k=6, attack=0.003):
    e = np.exp(-np.linspace(0, k, n)); a = int(attack * SR); e[:a] *= np.linspace(0, 1, a); return e
def pop(f0=900, f1=280, d=0.11):
    n = int(d * SR); f = np.linspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n) + np.random.default_rng(2).normal(size=n) * env(n, 40) * 0.35
def thud():
    n = int(0.18 * SR); f = np.linspace(180, 60, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 5)
def chime():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * fr * tt) * a for fr, a in ((880, 1), (1320, .5), (1760, .25)))
    return s / 1.75 * np.exp(-tt * 3) * np.minimum(1, tt / 0.01)
def whoosh():
    n = int(0.6 * SR); s = np.convolve(np.random.default_rng(1).normal(size=n), np.ones(60) / 60, "same")
    return s / np.abs(s).max() * np.sin(np.linspace(0, np.pi, n)) ** 2
P = cfg.get("pop_gain", 0.55)
add(pop(), 0.05, P); add(whoosh(), T["sim_start"], 0.30); add(pop(1000, 350), T["sim_start"], P)
for s0 in steps: add(pop(700, 200), s0, P); add(thud(), s0, P * 0.6)
add(pop(), T["result"], P); add(chime(), T["safe"], 0.35); add(pop(), T["question"], P)
pcm = (np.clip(track[: int(SR * total)], -1, 1) * 32767).astype(np.int16)
sfx = out.replace(".mp4", "_sfx.wav")
with wave.open(sfx, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", silent, "-i", sfx, "-i", cfg["voice"], "-filter_complex",
                "[1:a][2:a]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", out], check=True)
print(json.dumps({"broke_final": round(final_broke, 1), "safe_ok": round(safe_ok, 1), "steps": len(steps), "seconds": total}))
