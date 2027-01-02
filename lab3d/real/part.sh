#!/bin/bash
# GitHub runner: puts a realistic part together with captions and sounds.  bash $REPO/lab3d/real/part.sh <episode in lab3d/ep> <piece> <piece> ...
# piece = clip:<release id>:<pictures>[:<first picture>[:heat|memory|shade[:x0,y0,x1,y1]|lift]]  or  face:<name>:<pictures>:<cx,cy,w from>:<cx,cy,w to>[:dust=60:flick=0...]   (the pieces must add up to 24 x length of the part)
set -e; EP="$REPO/lab3d/ep/$1"; shift; W=$(mktemp -d); mkdir "$W/f"; cd "$W"; pip install -q numpy pillow opencv-python-headless; k=0
for p in "$@"; do IFS=: read -r T A N R1 R2 R3 <<<"$p"; mkdir -p x; rm -f x/*
  if [ "$T" = clip ]; then gh release download "$A" -R "$GITHUB_REPOSITORY" -p final.mp4 -O c.mp4 --clobber; ffmpeg -y -v error -i c.mp4 -q:v 1 x/f_%04d.jpg; S=${R1:-1}
  else python3 "$REPO/lab3d/real/face2d.py" "$REPO/kit/v3d/long_mm_02_ugna/faces" "$A" "$N" x "$R1" "$R2" ${R3//:/ }; S=1; fi
  [ "$T:$R2" = clip:memory ] && python3 "$REPO/lab3d/real/memory.py" x "$S" "$N"
  [ "$T:$R2" = clip:shade ] && python3 "$REPO/lab3d/real/shade.py" x "$S" "$N" "$R3"   # Mahadev: pure silhouette, no readable face
  [ "$T:$R2" = clip:lift ] && python3 "$REPO/lab3d/real/lift.py" x "$S" "$N" 1.7   # dark night picture, brighter for phones
  [ "$T:$R2" = clip:heat ] && python3 "$REPO/lab3d/real/heat.py" x "$S" "$N"
  H=$(ls x | wc -l); [ "$H" -ge $((S+N-1)) ] || { echo "PIECE TOO SHORT $p has $H"; exit 1; }
  for i in $(seq 1 "$N"); do mv "x/$(printf 'f_%04d.jpg' $((S+i-1)))" "f/$(printf 'f_%04d.jpg' $((k+i)))"; done; k=$((k+N)); echo "PIECE $p -> $k"; done
V=$(ffprobe -v 0 -show_entries format=duration -of csv=p=0 "$EP/voice.mp3"); echo "pictures $k = $(python3 -c "print(round($k/24,3))") s, voice $V"
cp -r "$EP" ep; python3 -c "import json; k=$k; sp=json.load(open('ep/spec.json')).get('spots',{}); json.dump({'fps':24,'frames':k,'anchors':{n:[[x,y,1]]*k for n,(x,y) in sp.items()},'sounds':[]},open('ep/anchors.json','w'))"; python3 "$REPO/lab3d/comp3d.py" ep f final.mp4 || true; test -s final.mp4
mkdir -p "$REPO/kit/real_test/$JOB"; cp sound.jpg "$REPO/kit/real_test/$JOB/sound.jpg" || true; echo "$W/final.mp4" >> "$PUBLISH"
