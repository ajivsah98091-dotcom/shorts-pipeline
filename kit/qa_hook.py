"""HOOK QA (FORMAT.md H1-H10, 2026-11-01).
Usage: python3 qa_hook.py words.json config.json [main.mp4]
FAIL if: first spoken word starts after 0.35 s | no number ($, EUR, digit, or number word) in the first 10 spoken words AND none in a t=0 text item |
no on-screen text item at t=0 | t=0 hook text longer than 7 words | config has no "hooks" list with a winner scoring >= 8.
WARN if: first spoken sentence > 12 words | a silent gap > 0.6 s inside the first 3 s | main video > 35 s. Runs qa_firstframe.py on the mp4."""
import sys, json, re, subprocess, os
NUMW = {"one","two","three","four","five","six","seven","eight","nine","ten","eleven","twelve","fifteen","twenty","thirty","forty","fifty",
        "sixty","seventy","eighty","ninety","hundred","thousand","million","billion","trillion","half","double","zero"}
def hasnum(s): return bool(re.search(r"[\d$€£%]", s)) or any(w.strip(".,?!:;").lower() in NUMW for w in s.split())
words = json.load(open(sys.argv[1])); cfg = json.load(open(sys.argv[2])); mp4 = sys.argv[3] if len(sys.argv) > 3 else None
if isinstance(words, dict): words = words.get("words", [])
fails, warns = [], []
w0 = words[0]["s"] if words else 99
if w0 > 0.35: fails.append(f"first spoken word at {w0:.2f}s (max 0.35s) - cut the lead-in")
first10 = " ".join(w["w"] for w in words[:10])
t0_texts = []
for sc in cfg.get("scenes", [])[:1]:
    for it in sc.get("items", []):
        if it.get("type") in ("text", "typed") and float(it.get("t", 9)) <= 0.05: t0_texts.append(it.get("s", ""))
if cfg.get("hook"): t0_texts.append(cfg["hook"])
if not t0_texts: fails.append("no on-screen hook text at t=0 (H2)")
for s in t0_texts:
    if len(s.split()) > 7: fails.append(f"hook text too long ({len(s.split())} words > 7): {s!r}")
if not hasnum(first10) and not any(hasnum(s) for s in t0_texts): fails.append(f"no number in the first 10 spoken words or the hook text (H1): {first10!r}")
sent = []
for w in words:
    sent.append(w["w"])
    if w["w"][-1:] in ".?!": break
if len(sent) > 12: warns.append(f"first spoken sentence is {len(sent)} words (<= 12): {' '.join(sent)!r}")
for a, b in zip(words, words[1:]):
    if b["s"] > 3.0: break
    if b["s"] - a["e"] > 0.6: warns.append(f"dead air {b['s']-a['e']:.2f}s at {a['e']:.2f}s inside the first 3 s")
hooks = cfg.get("hooks", [])
if not hooks: fails.append('config has no "hooks" list (write 5 candidates + H6 scores)')
elif max(float(h.get("score", 0)) for h in hooks) < 8: fails.append("best hook scores < 8/10 (H6) - rewrite")
if mp4 and os.path.exists(mp4):
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]))
    if d > 35: warns.append(f"main video {d:.1f}s > 35s - tighten")
    r = subprocess.run(["python3", os.path.expanduser("~/kit/qa_firstframe.py"), mp4, "35"], capture_output=True, text=True)
    print(r.stdout.strip())
    if r.returncode != 0: fails.append("qa_firstframe: hook not visible on frame 0")
for f in fails: print("FAIL:", f)
for w in warns: print("WARN:", w)
print("RESULT:", "PASS" if not fails else "FAIL"); sys.exit(0 if not fails else 1)
