"""10,000 Futures - burned-in word-by-word CAPTIONS (v1, 2026-10-25). Used by render_table.py (built in) and burn_captions.py (any finished main.mp4).
words.json = [{"w":"Pay","s":0.0,"e":0.16}, ...] from words.py (faster-whisper word timestamps of the final voice track).
Style: UPPERCASE Inter ExtraBold, white, current word GOLD, dark outline, 1-4 words per chunk, centred at x=502, inside the safe zone (x 65-940).
IMPORTANT: put the caption band where no other text is (default y=1170 in render_table). Platforms hide the bottom 25% (y>1440) and top 14% (y<269)."""
import json
from functools import lru_cache
from PIL import ImageFont
FD = "/home/user/.fonts/extras/otf/"
GOLD, WHITE, OUTLINE = (255, 209, 102), (242, 244, 248), (8, 12, 20)
@lru_cache(None)
def _F(s): return ImageFont.truetype(FD + "Inter-ExtraBold.otf", max(10, int(s)))
def load_words(path):
    out = []
    for w in json.load(open(path)):
        t = w["w"].strip()
        if not t: continue
        if out and (t[0] in ",.!?%:;'" ):
            out[-1]["w"] += t; out[-1]["e"] = w["e"]
        else:
            out.append({"w": t, "s": float(w["s"]), "e": float(w["e"])})
    return out
def chunks(words, max_words=3, max_chars=22):
    res, cur = [], []
    for w in words:
        cur.append(w)
        text = " ".join(x["w"] for x in cur)
        end_punct = w["w"][-1] in ".?!:;,"
        if len(cur) >= max_words or len(text) >= max_chars or end_punct:
            res.append(cur); cur = []
    if cur: res.append(cur)
    out = []
    for i, c in enumerate(res):
        s = c[0]["s"]; e = c[-1]["e"] + 0.2
        if i + 1 < len(res):
            nxt = res[i + 1][0]["s"]
            e = min(max(e, c[-1]["e"] + 0.05), nxt) if nxt - c[-1]["e"] < 0.6 else e
        out.append({"words": c, "s": s, "e": e})
    return out
class Captions:
    def __init__(self, words_path, y=1170, size=62, cx=502, maxw=860):
        self.ch = chunks(load_words(words_path)); self.y = y; self.size = size; self.cx = cx; self.maxw = maxw
    def draw(self, d, t):
        cur = next((c for c in self.ch if c["s"] - 0.02 <= t < c["e"]), None)
        if not cur: return
        ws = [w["w"].upper() for w in cur["words"]]
        size = self.size
        while size > 24 and sum(_F(size).getlength(w) for w in ws) + _F(size).getlength(" ") * (len(ws) - 1) > self.maxw: size -= 2
        f = _F(size); sp = f.getlength(" ")
        total = sum(f.getlength(w) for w in ws) + sp * (len(ws) - 1)
        x = self.cx - total / 2
        act = max([i for i, w in enumerate(cur["words"]) if w["s"] <= t] or [0])
        for i, w in enumerate(ws):
            d.text((x, self.y), w, font=f, fill=GOLD if i == act else WHITE, anchor="lm", stroke_width=7, stroke_fill=OUTLINE)
            x += f.getlength(w) + sp
