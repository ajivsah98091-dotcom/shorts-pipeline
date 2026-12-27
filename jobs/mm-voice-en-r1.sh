set -e
K="$REPO/kit/v3d/mm_01_en"; mkdir -p "$K"
curl -fsSL --retry 3 -o "$K/raw.mp3" "https://elevenlabsusercontent.com/database/workspace/0a95cc3c310f4b549dd4139c93261054/content_generation/LCzPkqeNue70u7P24KEI/ZuXVJPCmCojhyfXGI94B/content.mp3?Expires=1798430400&KeyName=assets-cdn-key-1&Signature=D_35lOnMPZZK19Df1kKqvnTgPgk="
echo "elevenlabs Harish aGuBWLaNShdrIEnSEUY4" > "$K/voice_source.txt"
ffmpeg -v error -y -i "$K/raw.mp3" -af "silenceremove=start_periods=1:start_threshold=-60dB" -b:a 192k "$K/voice.mp3"
python3 -c "import faster_whisper" 2>/dev/null || pip install -q faster-whisper
K="$K" python3 - <<'PY'
import os,json
from faster_whisper import WhisperModel
K=os.environ["K"]; m=WhisperModel("small.en",compute_type="int8"); s,i=m.transcribe(K+"/voice.mp3",word_timestamps=True,beam_size=5,initial_prompt="Lord Ram, Hanuman, Lanka, monkey army")
w=[{"w":x.word.strip(),"s":round(x.start,3),"e":round(x.end,3)} for g in s for x in g.words]; json.dump({"dur":i.duration,"words":w},open(K+"/words.json","w")); print(" ".join(f"{x['w']}@{x['s']:.2f}" for x in w))
PY
