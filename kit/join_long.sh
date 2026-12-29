#!/bin/bash
# GitHub runner: joins finished parts of a long video.  bash ~/kit/join_long.sh <render id of part 1> <id of part 2> ...   (each id = a Release with final.mp4)
set -e; W=$(mktemp -d); cd "$W"; L=(); for i in "$@"; do gh release download "$i" -R "$GITHUB_REPOSITORY" -p final.mp4 -O "$i.mp4"; L+=("$i.mp4"); done
python3 "$REPO/lab3d/long.py" join final.mp4 "${L[@]}"; echo "$W/final.mp4" >> "$PUBLISH"
