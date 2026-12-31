set -e
E="$REPO/lab3d/ep/test_mm12_preview"; pip install -q "kokoro-onnx==0.4.9" faster-whisper numpy soundfile; python3 "$REPO/kit/voice_kokoro_hi.py" "$E/script.txt" "$E/raw.mp3" hm_omega 1.12
ffmpeg -v error -y -i "$E/raw.mp3" -af "silenceremove=start_periods=1:start_threshold=-60dB" "$E/voice.mp3"; python3 ~/kit/words_hi.py "$E/voice.mp3" "$E/script.txt" "$E/words.json"; python3 -c "
import json;w=json.load(open('$E/words.json'));print('DUR',w['dur']);print(' '.join(x['w']+'@%.2f'%x['s'] for x in w['words']))"; cd "$REPO"; git add "$E"
O="$REPO/kit/v3d/mm_12_arrow_pillow/pics"; pip install -q pillow "rembg[cpu]"; cd $(mktemp -d); B="https://d8j0ntlcm91z4.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze"
while read n f; do curl -sfL --retry 3 -o $n.png "$B/hf_20261231_$f.png"; done <<'E'
pillow_2 114543_97021c22-717b-4def-aa13-b6ea6a4eea73
headrest 114613_5d20ccd1-1cc8-4687-9302-0145463a41ae
kings 114638_96b8dea9-d7d6-4491-98ae-d3b7716cd69c
tear 114712_4574bff4-7cb7-4e04-a6a0-e8b371454927
bow 114737_f037f869-1476-4f29-9ce3-29c0e1a1d491
death 114803_3d5e0b3e-75dc-4f2e-9d0a-a22c840b06c1
night 114829_834a9de8-261b-479a-bfd1-f31f7668cb8d
sunrise_2 114900_7ba422eb-47d3-4aa2-9007-643b22a3ab30
ganga 114953_63177c40-2ccb-48ec-a1af-c1265a9af4f3
hanging 115026_a00a6511-b8c2-4e15-8b85-976de12fddc1
healers 115107_3f8baf69-3697-40ee-b8b9-8cc0b9cb07e9
boon 115203_95dd18ab-14a5-42cd-930a-f12813243093
E
python3 - <<'E'
import glob,os
from PIL import Image
O=os.environ["REPO"]+"/kit/v3d/mm_12_arrow_pillow/pics/"
for p in glob.glob("*.png"): Image.open(p).convert("RGB").save(O+p[:-4]+".jpg",quality=92)
from rembg import remove,new_session
s=new_session("isnet-general-use")
for n in ("pillow_1","pillow_2","kings","arjuna_1","face_1","hanging","headrest","healers","death"):
    remove(Image.open(O+n+".jpg"),session=s,only_mask=True).resize((576,1024)).save(O+n+"_m.png"); print("mask",n)
E
