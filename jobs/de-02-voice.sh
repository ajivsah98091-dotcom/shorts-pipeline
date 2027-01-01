K=$REPO/kit/v3d/de_02_kiosk_becher; mkdir -p $K; cd $K
B="https://elevenlabsusercontent.com/database/workspace/0a95cc3c310f4b549dd4139c93261054/content_generation"
curl -sfL --retry 3 -o erz.mp3 "$B/0V6gRQfKh0QyMiLckfFC/3LuAaHM6YyyOLrBT3yeR/content.mp3?Expires=1798927200&KeyName=assets-cdn-key-1&Signature=Gswn7JxkgJZKo-BD4JFiIYfa15g="
curl -sfL --retry 3 -o becher.mp3 "$B/4UcJudzNqbxPYlQtPbx3/1iDNCw8RbPJQwBJeh4lT/content.mp3?Expires=1798927200&KeyName=assets-cdn-key-1&Signature=DoS3f9eXtPiTo4poAyryv4tccfY="
curl -sfL --retry 3 -o kiosk.mp3 "$B/ryOicbOGkOzMP5fi7yMD/G7bYsJ05cCWCXNn7njK0/content.mp3?Expires=1798927200&KeyName=assets-cdn-key-1&Signature=OyovGxwwerfr6EHbHjWQHZZNi0s="
python3 - <<'P'
import json
from faster_whisper import WhisperModel
m=WhisperModel("medium",compute_type="int8")
for n in("erz","becher","kiosk"):
    s,_=m.transcribe(n+".mp3",language="de",word_timestamps=True,beam_size=5,condition_on_previous_text=False); W=[dict(w=w.word.strip(),s=round(w.start,3),e=round(w.end,3)) for g in s for w in g.words]
    json.dump(W,open(n+".json","w"),ensure_ascii=False); print(n," ".join(f"{w['w']}@{w['s']}" for w in W))
P
