#!/bin/bash
# finish_table5.sh v1 (2026-10-28): append the 5 s TABLE-LANE outro (R9) to ANY non-simulation main video that already has captions.
# usage: finish_table5.sh main.mp4 final.mp4   (builds ~/kit/outro2/outro5_table.mp4 once, exactly like make_table_video.sh v2)
set -e; unset PYTHONPATH; K=~/kit; O=$K/outro2; mkdir -p $O
OV=$O/outro_table_voice.mp3; OW=$O/ow_t.json; OUT5=$O/outro5_table.mp4
[ -s "$OV" ] || curl -sf -o "$OV" "https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/b65c8982-6832-4a95-a3a0-6272124c3a42.mp3"
[ -s "$OW" ] || python3 $K/words.py "$OV" "$OW"
if [ ! -s "$OUT5" ]; then
  python3 $K/outro_anim_table5.py
  python3 - <<PY
import json
w=json.load(open("$OW")); i=[k for k,x in enumerate(w) if x["w"].lower().startswith("follow")][0]; t0=w[i]["s"]
json.dump([{"w":x["w"],"s":round(x["s"]-t0+0.15,3),"e":round(x["e"]-t0+0.15,3)} for x in w[i:]],open("$O/ow5.json","w")); open("$O/t0.txt","w").write(str(max(0,t0-0.1)))
PY
  ffmpeg -loglevel error -y -ss $(cat $O/t0.txt) -i "$OV" -af "adelay=150|150" -t 4.85 $O/v5.wav
  ffmpeg -loglevel error -y -i /home/user/outro/outro5_silent.mp4 -i /home/user/outro/outro5_sfx.wav -i $O/v5.wav -filter_complex "[1:a]volume=0.7[s];[2:a][s]amix=inputs=2:duration=longest:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t 5.0 $O/slide5_nocap.mp4
  python3 $K/burn_captions.py $O/slide5_nocap.mp4 $O/ow5.json "$OUT5" 1215 60
fi
[ -z "$1" ] && exit 0
ffmpeg -loglevel error -y -i "$1" -i "$OUT5" -filter_complex "[0:v]fps=30,scale=1080:1920,setsar=1[v0];[0:a]aformat=sample_rates=44100:channel_layouts=stereo[a0];[1:v]fps=30,scale=1080:1920,setsar=1[v1];[1:a]aformat=sample_rates=44100:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -b:v 6000k -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
