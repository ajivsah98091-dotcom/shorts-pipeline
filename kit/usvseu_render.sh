#!/bin/bash
# GitHub-runner step 2 for a US vs EU episode (after usvseu_snap.sh in the same or an earlier job). Usage (inside jobs/<id>.sh):
#   bash ~/kit/usvseu_render.sh <NN>
# Does: hyperframes render -> mix_std.sh -> qa_all + qa_motion -> cover.jpg + 6-frame montage frames.jpg (frame 0 ... last frame)
# and adds final.mp4 + cover.jpg to $PUBLISH (public GitHub Release URLs land in jobs/<id>.urls). Exit 1 if any QA gate fails.
set -e
N="$1"; P=~/hf/usvseu${N}L; K=~/kit/usvseu_$N
[ -f "$P/index.html" ] || { echo "FAIL: run usvseu_snap.sh first (no index.html)"; exit 1; }
grep -q 'id="eband"\|id="ebandc"' "$P/index.html" || { echo "FAIL: follow band missing (endcard.py --band)"; exit 1; }
cd "$P"; rm -f main.mp4
T0=$(date +%s); npx --no-install hyperframes render --output main.mp4 --fps 30 > render.log 2>&1 || { tail -30 render.log; echo "FAIL: render"; exit 1; }
echo "RENDER_SECS $(( $(date +%s)-T0 ))"
bash ~/kit/mix_std.sh main.mp4 "$K/final.mp4"
cd "$K"; set +e
echo "$K/final.mp4" >> "$PUBLISH"
bash ~/kit/qa_all.sh "$K/final.mp4" "$K/voice.mp3" "$K/raw.mp3" "$K/script.txt" | tee qa.log; QA=${PIPESTATUS[0]}
if [ "$QA" != 0 ]; then echo "== qa details"; for q in "qa_firstframe.py $K/final.mp4 32" "qa_voice.py $K/final.mp4 $K/voice.mp3 $K/raw.mp3 $K/script.txt"; do echo "-- $q"; python3 ~/kit/$q 2>&1 | tail -12; done | tee -a qa.log; fi
python3 ~/kit/qa_motion.py "$K/final.mp4" | tee qa_motion.log; QM=${PIPESTATUS[0]}
set -e
ffmpeg -v error -y -ss 0 -i final.mp4 -frames:v 1 -q:v 2 cover.jpg
D=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration -of csv=p=0 final.mp4)   # picture length: the audio can run 0.2 s longer, and a grab after the last frame is empty
rm -rf /tmp/fr && mkdir -p /tmp/fr; i=0
for t in $(python3 -c "d=$D;print(' '.join(f'{x:.2f}' for x in [0,d*0.2,d*0.45,d*0.7,d-2.2,d-0.15]))"); do
  ffmpeg -v error -y -ss "$t" -i final.mp4 -frames:v 1 -q:v 3 "/tmp/fr/f$i.jpg"; i=$((i+1)); done
montage /tmp/fr/f0.jpg /tmp/fr/f1.jpg /tmp/fr/f2.jpg /tmp/fr/f3.jpg /tmp/fr/f4.jpg /tmp/fr/f5.jpg -tile 3x2 -geometry 360x640+6+6 -background '#222' frames.jpg
echo "$K/cover.jpg" >> "$PUBLISH"
echo "LENGTH $D"; [ "$QA" = 0 ] && [ "$QM" = 0 ] && echo "RENDER_QA: PASS" || { echo "RENDER_QA: FAIL (qa_all=$QA qa_motion=$QM) - do not post"; exit 1; }
