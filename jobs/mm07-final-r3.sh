#!/bin/bash
set -e; set -- 53208176183 mm_07_one_grain
R="$REPO/lab3d"; W=$(mktemp -d); cd "$W"
gh run download 53208176183 -R "$GITHUB_REPOSITORY" -D dl; mkdir f; mv dl/fr-*/*.jpg f/; cp -r "$R/ep/$2" "$2"; cp dl/anchors/anchors.json "$2/"; python3 "$2/fixsound.py" "$2/anchors.json"
[ ! -f "$2/sat.py" ] && [ ! -f "$2/mapcast.json" ] || { python3 "$R/satshots.py" "$2" f "$(ls f | wc -l)"; cat sat_credit.txt; }      # map shots again: the stored pictures are the ones without them
[ -z "$3" ] || python3 "$R/speed3d.py" "$2" "$3"
fc-list | grep -q InterDisplay-Black || { sudo apt-get update -qq; sudo apt-get install -y -qq fonts-inter; } >/dev/null; python3 -c "import PIL,numpy" 2>/dev/null || pip install -q pillow numpy
python3 "$R/comp3d.py" "$2" f "$W/final.mp4"
python3 "$R/motioncheck.py" "$W/final.mp4" "$2" "$W/motion.jpg" || true
cp sound.jpg "$REPO/jobs/$2-sound.jpg" 2>/dev/null || true
echo "$W/final.mp4" >> "$PUBLISH"
