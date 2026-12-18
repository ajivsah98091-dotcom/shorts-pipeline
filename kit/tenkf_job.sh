#!/bin/bash
# GitHub-runner: a whole 10,000 Futures motion episode in one job. Usage (the only line of jobs/10kf-<name>-<try>.sh):
#   bash ~/kit/tenkf_job.sh <name e.g. lunch_1119> "<S23 REASON>" "<kokoro | ElevenLabs voice URL | empty on re-runs>" [T|auto] [snapshot times]
# Project ~/hf/<name> (copied from ~/hf/motion_mortgage or the latest 10KF project; build.py reads /home/user/kit/<name>/words.json and
# assets/voice.mp3), episode files ~/kit/<name> (script.txt, story.md ...).
# T = end-card start (S21/S23) = start of the spoken "Tomorrow" minus 0.2 s; "auto" finds it in words.json.
# Does: voice_in -> build.py -> endcard.py 10kf -> lint -> snapshots (kit/<name>/snap.jpg) -> render -> mix_std -> qa_firstframe,
# qa_voice, qa_all, qa_motion -> cover.jpg + frames.jpg; final.mp4 + cover.jpg to the Release. Exit 0 only if every gate passed.
set -e
N="$1"; R="$2"; U="$3"; T="${4:-auto}"; TIMES="$5"; P=~/hf/$N; K=~/kit/$N
[ -f "$P/build.py" ] || { echo "FAIL: $P/build.py missing"; exit 1; }
bash ~/kit/voice_in.sh "$K" "$U"
mkdir -p "$P/assets"; cp "$K/voice.mp3" "$P/assets/voice.mp3"
cd "$P"; find . -maxdepth 1 -name '*.html' -delete
python3 build.py | tee build.out
if [ "$T" = auto ]; then T=$(python3 -c "
import json;W=json.load(open('$K/words.json'));t=[w['s'] for w in W if w['w'].strip(' .,:!?').lower()=='tomorrow']
print(round(t[-1]-0.2,2) if t else '')"); [ -n "$T" ] || { echo "FAIL: no spoken 'Tomorrow' in words.json - pass T"; exit 1; }; fi
python3 ~/kit/endcard.py "$P" 10kf "$T" "$R"
npx --no-install hyperframes lint 2>&1 | tail -8
D=$(grep -o 'data-composition-id="main"[^>]*data-duration="[0-9.]*"' index.html | grep -o '[0-9.]*"$' | tr -d '"')
[ -n "$TIMES" ] || TIMES=$(python3 -c "d=$D;t=$T;print(','.join(f'{x:.2f}' for x in [0,d*0.18,d*0.4,d*0.62,t+0.6,d-0.1]))")
echo "SNAP_TIMES $TIMES (end card T=$T)"; rm -rf snap
npx --no-install hyperframes snapshot --at "$TIMES" -o snap 2>&1 | tail -3
montage $(ls snap/frame-*.png | sort -V | head -6) -tile 3x2 -geometry 360x640+6+6 -background '#222' "$K/snap.jpg"
rm -f main.mp4; T0=$(date +%s)
npx --no-install hyperframes render --output main.mp4 --fps 30 > render.log 2>&1 || { tail -30 render.log; echo "FAIL: render"; exit 1; }
echo "RENDER_SECS $(( $(date +%s)-T0 ))"
bash ~/kit/mix_std.sh main.mp4 "$K/final.mp4"
cd "$K"; echo "$K/final.mp4" >> "$PUBLISH"; set +e
python3 ~/kit/qa_firstframe.py "$K/final.mp4" 32 > qa_ff.log 2>&1; Q1=$?
python3 ~/kit/qa_voice.py "$K/final.mp4" "$K/voice.mp3" "$K/raw.mp3" "$K/script.txt" > qa_voice.log 2>&1; Q2=$?
bash ~/kit/qa_all.sh "$K/final.mp4" "$K/voice.mp3" "$K/raw.mp3" "$K/script.txt" > qa_all.log 2>&1; Q3=$?
python3 ~/kit/qa_motion.py "$K/final.mp4" > qa_motion.log 2>&1; Q4=$?
set -e; tail -n 3 qa_ff.log; tail -n 7 qa_voice.log; cat qa_all.log; tail -n 2 qa_motion.log
ffmpeg -v error -y -ss 0 -i final.mp4 -frames:v 1 -q:v 2 cover.jpg; echo "$K/cover.jpg" >> "$PUBLISH"
rm -rf /tmp/fr && mkdir -p /tmp/fr; i=0
for t in $(python3 -c "d=$D;t=$T;print(' '.join(f'{x:.2f}' for x in [0,d*0.25,d*0.5,d*0.75,t+0.6,d-0.15]))"); do
  ffmpeg -v error -y -ss "$t" -i final.mp4 -frames:v 1 -q:v 3 "/tmp/fr/f$i.jpg"; i=$((i+1)); done
montage /tmp/fr/f*.jpg -tile 3x2 -geometry 360x640+6+6 -background '#222' frames.jpg
echo "LENGTH $(ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4)"
[ $((Q1+Q2+Q3+Q4)) = 0 ] && echo "RENDER_QA: PASS" || { echo "RENDER_QA: FAIL (firstframe=$Q1 voice=$Q2 all=$Q3 motion=$Q4) - do not post"; exit 1; }
