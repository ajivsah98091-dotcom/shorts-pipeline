#!/bin/bash
# GitHub runner: finished video + its own music track (only when Ajiv asks for music in a video) + repair of wrong pictures beside a cut, no new render
# bash "$REPO/lab3d/post_music.sh" <episode folder> <render job id> "<music url or ->" <volume, 1 = quiet> [cuts for dejump.py]
set -e; pip install -q numpy pillow; cd "$REPO/lab3d"; E=ep/$1; KM="$REPO/kit/v3d/$1/music.mp3"
[ -s "$KM" ] || curl -sfL --retry 3 -o "$KM" "$3"
curl -sfL --retry 3 -o in.mp4 "https://github.com/$GITHUB_REPOSITORY/releases/download/$2/final.mp4"
T=/tmp/ep_$1; rm -rf $T; cp -r $E $T; cp $E/post_anchors.json $T/anchors.json; cp "$KM" $T/music.mp3
python3 dejump.py in.mp4 $T v.mp4 "${5:-}"
python3 - $T "$4" <<'P'
import sys,json; sys.path.insert(0,"."); import sound3d
T,vol=sys.argv[1:3]; s=json.load(open(T+"/spec.json")); s["own_music"]=["music.mp3",float(vol)]; json.dump(s,open(T+"/spec.json","w")); A=json.load(open(T+"/anchors.json")); sound3d.mix(T,A["frames"]/A["fps"],"sound.wav",A["sounds"])
P
ffmpeg -y -v error -i v.mp4 -i sound.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
python3 motioncheck.py final.mp4 $T; ffmpeg -hide_banner -i final.mp4 -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (I|T)"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of csv=p=0 final.mp4
echo "$REPO/lab3d/final.mp4" >> "$PUBLISH"
