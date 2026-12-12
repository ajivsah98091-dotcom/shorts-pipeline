"""Usage: unset PYTHONPATH; python3 words.py voice.mp3 words.json  -> word timestamps for captions (faster-whisper base.en)."""
import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("base.en", compute_type="int8")
segs, _ = m.transcribe(sys.argv[1], word_timestamps=True)
json.dump([{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for s in segs for w in s.words], open(sys.argv[2], "w"))
print("words:", len(json.load(open(sys.argv[2]))))
