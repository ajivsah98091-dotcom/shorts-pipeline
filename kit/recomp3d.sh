#!/bin/bash
# GitHub runner: puts captions, labels and sound on an already rendered 3D episode again, without rendering (about 3 min).
# The only line of jobs/<id>.sh:  bash ~/kit/recomp3d.sh <number of the video3d run> <episode folder>
set -e
R="$REPO/lab3d"; W=$(mktemp -d); cd "$W"
gh run download "$1" -R "$GITHUB_REPOSITORY" -D dl; mkdir f; mv dl/fr-*/*.jpg f/; cp -r "$R/ep/$2" ep; cp dl/anchors/anchors.json ep/
fc-list | grep -q InterDisplay-Black || { sudo apt-get update -qq; sudo apt-get install -y -qq fonts-inter; } >/dev/null; python3 -c "import PIL" 2>/dev/null || pip install -q pillow
python3 "$R/comp3d.py" ep f "$W/final.mp4"
python3 "$R/motioncheck.py" "$W/final.mp4" ep "$W/motion.jpg" || true
echo "$W/final.mp4" >> "$PUBLISH"
