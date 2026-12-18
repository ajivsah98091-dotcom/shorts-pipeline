"""python3 words_fix.py words.json script.txt -> caption spelling from the script (S37). Whisper sometimes writes "Chanseller" or "poor wax".
Only one-to-one swaps of similar words; timings, numbers and word count never change."""
import sys, json, re, difflib
W = json.load(open(sys.argv[1])); S = re.sub(r"\[[^\]]*\]", " ", open(sys.argv[2], encoding="utf-8").read()).split()
n = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("\u2019", "'"))
a, b = [n(w["w"]) for w in W], [n(s) for s in S]; done = []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op != "replace" or i2 - i1 != j2 - j1: continue
    for i, j in zip(range(i1, i2), range(j1, j2)):
        if re.search(r"\d", a[i]) or difflib.SequenceMatcher(None, a[i], b[j]).ratio() < 0.5: continue
        done.append(f"{W[i]['w']}->{S[j]}"); W[i]["w"] = S[j]
json.dump(W, open(sys.argv[1], "w")); print("WORDS_FIXED", ", ".join(done) or "none")
