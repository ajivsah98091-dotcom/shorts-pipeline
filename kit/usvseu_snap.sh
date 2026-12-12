#!/bin/bash
# GitHub-runner step 1 for a US vs EU list episode (S25/S31/S32). Usage (inside jobs/<id>.sh):
#   bash ~/kit/usvseu_snap.sh <NN> "<S23 REASON>" [times]
# Needs: ~/hf/usvseu<NN>L/build.py (copy of ~/hf/usvseu_list with the EDIT block filled, KIT='/home/user/kit/usvseu_<NN>')
#        ~/kit/usvseu_<NN>/voice.mp3 + words.json.
# Does: template assets + voice -> build.py -> endcard --band at BAND_T -> lint -> snapshots -> ~/kit/usvseu_<NN>/snap.jpg (3x2 montage).
# Default snapshot times: frame 0, item 1 (German side), item 3, item 6, band, last frame (must equal frame 0).
set -e
N="$1"; R="$2"; TIMES="$3"; P=~/hf/usvseu${N}L; K=~/kit/usvseu_$N
[ -f "$P/build.py" ] || { echo "FAIL: $P/build.py missing (cp -r ~/hf/usvseu_list $P and fill the EDIT block)"; exit 1; }
[ -f "$K/voice.mp3" ] && [ -f "$K/words.json" ] || { echo "FAIL: $K/voice.mp3 or words.json missing"; exit 1; }
mkdir -p "$P/assets"; cp -n ~/hf/usvseu_list/assets/* "$P/assets/" 2>/dev/null || true
cp "$K/voice.mp3" "$P/assets/voice.mp3"
cd "$P"; rm -f index.html; find . -maxdepth 1 -name '*.html' -delete
python3 build.py | tee build.out
BT=$(grep -o "'BAND_T', [0-9.]*\|BAND_T [0-9.]*" build.out | grep -o '[0-9.]*$' | tail -1)
[ -n "$BT" ] || { echo "FAIL: no BAND_T in build output"; exit 1; }
python3 ~/kit/endcard.py "$P" usvseu "$BT" "$R" --band
npx --no-install hyperframes lint 2>&1 | tail -15
if [ -z "$TIMES" ]; then
  TIMES=$(python3 - "$BT" <<'PY'
import re,sys,ast
o=open('build.out').read(); D=float(re.search(r"'D', ([0-9.]+)|D ([0-9.]+)",o).group(1) or 0) if re.search(r"'D', ([0-9.]+)",o) else float(re.search(r" D ([0-9.]+)",o).group(1))
it=ast.literal_eval(re.search(r"items (\[[^\]]*\])",o).group(1)); bt=float(sys.argv[1])
t=[0, it[0]+1.3, it[2]+1.3, it[5]+1.3, bt+0.6, D-0.05]
print(','.join(f'{min(max(x,0),D-0.05):.2f}' for x in t))
PY
)
fi
echo "SNAP_TIMES $TIMES"; rm -rf snap
npx --no-install hyperframes snapshot --at "$TIMES" -o snap 2>&1 | tail -5
ls snap/frame-*.png | sort -V | head -6 > /tmp/snaps.txt
montage $(cat /tmp/snaps.txt) -tile 3x2 -geometry 360x640+6+6 -background '#222' "$K/snap.jpg"; rm -f "$K"/snap-[0-9].jpg
echo "SNAP_OK BAND_T $BT -> $K/snap.jpg"
