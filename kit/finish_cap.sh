#!/bin/bash
# finish_cap.sh v1 (2026-10-28): finish.sh v2 (original 10,000-futures outro) + burned-in captions over the outro voice.
# usage: finish_cap.sh main_with_captions.mp4 final.mp4   (main video must already carry its own captions; its last frame must be caption-free)
set -e
bash ~/kit/finish.sh "$1" /tmp/fc_raw.mp4 >/dev/null
D=~/kit/outro2; unset PYTHONPATH
[ -s $D/outro_words.json ] || python3 ~/kit/words.py $D/outro_voice.mp3 $D/outro_words.json
MD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
python3 - "$MD" <<PY
import json,sys
off=float(sys.argv[1]); w=json.load(open("$D/outro_words.json"))
for x in w: x["s"]+=off; x["e"]+=off
json.dump(w,open("/tmp/fc_words.json","w"))
PY
python3 ~/kit/burn_captions.py /tmp/fc_raw.mp4 /tmp/fc_words.json "$2" ${CAP_Y:-1170} ${CAP_SIZE:-62}
ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
