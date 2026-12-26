set -e
K="$REPO/kit/v3d/mm_01_ram_stone"
curl -fsSL --retry 3 -o "$K/raw.mp3" "https://elevenlabsusercontent.com/database/workspace/0a95cc3c310f4b549dd4139c93261054/content_generation/7e8kwVDrVLC9CJioP9DW/oqZZuIPSKtqYIwZquYb4/content.mp3?Expires=1798416000&KeyName=assets-cdn-key-1&Signature=UCtxR84Mai_mihok9_-CQz5K1EM="
echo elevenlabs > "$K/voice_source.txt"
ffmpeg -v error -y -i "$K/raw.mp3" -af "silenceremove=start_periods=1:start_threshold=-60dB" -b:a 192k "$K/voice.mp3"
python3 -c "import faster_whisper" 2>/dev/null || pip install -q faster-whisper
K="$K" python3 - <<'PY'
import os,json
from faster_whisper import WhisperModel
K=os.environ["K"]; m=WhisperModel("medium",compute_type="int8"); s,i=m.transcribe(K+"/voice.mp3",language="hi",word_timestamps=True,beam_size=5,initial_prompt="राम, हनुमान, वानर सेना, लंका, पत्थर, समुद्र")
w=[{"w":x.word.strip(),"s":round(x.start,3),"e":round(x.end,3)} for g in s for x in g.words]; json.dump({"dur":i.duration,"words":w},open(K+"/words.json","w"),ensure_ascii=False); print(" ".join(f"{x['w']}@{x['s']:.2f}" for x in w))
PY
