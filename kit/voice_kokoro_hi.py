"""HINDI TEST VOICE for previews only (2026-12-31), never for a posted video: python3 voice_kokoro_hi.py script.txt raw.mp3 [hm_omega] [pace]
Free open-source voice (S37, 2026-12-18): python3 voice_kokoro.py script.txt raw.mp3 [voice=bm_george]
Kokoro-82M v1.0 (Apache 2.0, commercial use OK) on the CPU via kokoro-onnx. No account, key or credits.
Writes one take: never cut, stretched or sped up afterwards. [tags] from ElevenLabs prompts are dropped (Kokoro would read them aloud).
Default bm_george: clearest of 6 voices on scripts #35, #37, #38 (whisper heard 96-98% of the words; am_michael 87-100%, it swallowed
one-word item openers such as "Luck?"). At PACE 0.93 it reads 45-60 words in about 25-27 s, like the old Theo take."""
import sys, os, re, hashlib, subprocess, urllib.request
script, out = sys.argv[1:3]; voice = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else "bm_george"
BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
DIR = os.path.expanduser("~/.cache/huggingface/kokoro"); os.makedirs(DIR, exist_ok=True)
FILES = {"kokoro-v1.0.onnx": "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5",
         "voices-v1.0.bin": "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d"}
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
for name, want in FILES.items():
    p = os.path.join(DIR, name)
    for _ in range(3):
        if os.path.exists(p) and sha(p) == want: break
        try: urllib.request.urlretrieve(BASE + name, p)
        except OSError as e: print("download retry:", e)
    else:
        if not (os.path.exists(p) and sha(p) == want): sys.exit(f"FAIL: Kokoro model file {name} missing or wrong checksum")
from kokoro_onnx import Kokoro
# Tone only (no cuts, no speed change): matches Theo's spectrum, so the standard music bed does not cover the voice.
# Without it the voice gate failed on the mixed video (85% of words heard): Kokoro has ~4 dB more bass and ~5 dB less 1-3 kHz.
PACE = 0.93   # Kokoro's own speaking pace while it generates (not audio stretching): about Theo's 26 s for script #38
TONE = "highpass=f=80,bass=g=-6:f=220:w=0.7,equalizer=f=2200:t=q:w=0.8:g=4,treble=g=-3:f=5000,volume=-2dB"
import numpy as np
PACE = float(sys.argv[4]) if len(sys.argv) > 4 else 1.1
L = [re.sub(r"\s+", " ", x).strip() for x in open(script, encoding="utf-8") if x.strip()]
k = Kokoro(os.path.join(DIR, "kokoro-v1.0.onnx"), os.path.join(DIR, "voices-v1.0.bin"))
if voice not in k.get_voices(): sys.exit(f"FAIL: unknown Kokoro voice {voice}")
A = []
for x in L: a, sr = k.create(x, voice=voice, speed=PACE, lang="hi"); A += [a, np.zeros(int(.16*sr), np.float32)]
audio = np.concatenate(A)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", TONE, "-ar", "44100", "-b:a", "128k", out],
               input=audio.astype("float32").tobytes(), check=True)
print(f"KOKORO_OK {voice} {len(audio)/sr:.2f}s")
