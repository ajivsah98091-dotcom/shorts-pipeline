"""qa_voice.py (2026-11-05, after the EP11 cut-off voice): python3 qa_voice.py final.mp4 voice_used.mp3 raw_voice.mp3 script.txt
Fails if the voice was cut: (1) voice_used shorter than raw by > 0.3 s (internal pauses/words removed),
(2) final video shorter than voice + 0.2 s (tail cut), (3) abrupt level drops inside the voice (chopped word),
(4) transcript of the FINAL audio misses > 5% of the script words. RULE: never run silenceremove/atempo on a voiceover;
only trim leading silence. Control speed with script length, not audio processing."""
import sys, re, subprocess, numpy as np, difflib
final, used, raw, script = sys.argv[1:5]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def load(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,dtype=np.int16).astype(float)/32768
ok = True
du, dr, dfin = dur(used), dur(raw), dur(final)
r1 = dr - du <= 0.3; print(f"1 voice length {du:.2f}s vs raw {dr:.2f}s -> {'PASS' if r1 else 'FAIL (audio was cut/sped up)'}"); ok &= r1
r2 = dfin >= du + 0.2; print(f"2 final {dfin:.2f}s vs voice {du:.2f}s -> {'PASS' if r2 else 'FAIL (tail cut)'}"); ok &= r2
sr = 16000
def env(x): return 20*np.log10(np.sqrt(np.convolve(x**2, np.ones(80)/80, 'same'))+1e-9)
V, R = load(used), load(raw)
best = (0, -2)                                   # align voice to raw (leading trim offset) by correlation
for o in range(0, min(int(2.5*sr), len(R)-5*sr), 8):
    c = np.corrcoef(R[o:o+5*sr], V[:5*sr])[0, 1]
    if c > best[1]: best = (o, c)
off = best[0]; ev, er = env(V), env(R)
new_drops = []
for i in range(400, len(ev)-int(0.3*sr), 80):
    if ev[i-80] > -32 and ev[i+80] < -48:           # abrupt drop in the voice used
        j = i + off
        if j+80 >= len(er) or er[j+80] > ev[i+80] + 6:  # raw take does NOT drop there -> audio was cut
            new_drops.append(round(i/sr, 2))
r3 = len(new_drops) == 0; print(f"3 abrupt drops NOT in raw take (compared to aligned raw, offset {off/sr:.3f}s): {new_drops} -> {'PASS' if r3 else 'FAIL (chopped word)'}"); ok &= r3
from faster_whisper import WhisperModel
m = WhisperModel("base.en", device="cpu", compute_type="int8")
def hear(f):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','/tmp/_qa.wav'])
    segs,_ = m.transcribe('/tmp/_qa.wav', language='en'); return " ".join(x.text for x in segs)
NUM = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion point percent dollar dollars".split())  # "dollar(s)" is transcribed as "$"
CONN = set("and a half by x times".split())   # S17: connectors inside spoken numbers ("eight and a half by eleven" is heard as "8.5 x 11")
def norm(s):
    t = re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("-", " ")).split()
    isnum = [(w in NUM) or any(c.isdigit() for c in w) for w in t]
    return [w for i, w in enumerate(t) if not isnum[i] and not (w in CONN and any(isnum[max(0, i-2):i+3]))]
def recall(a, b): return sum(k.size for k in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / max(1, len(a))
hf, hr = norm(hear(final)), norm(hear(raw))
ra = recall(hr, hf); r4 = ra >= 0.95
print(f"4 raw-take words heard in final: {ra*100:.0f}% -> {'PASS' if r4 else 'FAIL (words lost vs raw take)'}"); ok &= r4
rs = recall(norm(open(script).read()), hf); r5 = rs >= 0.90
print(f"5 script words (numbers excluded) heard in final: {rs*100:.0f}% -> {'PASS' if r5 else 'FAIL'}"); ok &= r5
print("RESULT:", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
