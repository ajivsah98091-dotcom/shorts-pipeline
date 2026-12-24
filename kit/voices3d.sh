#!/bin/bash
# GitHub runner: free Kokoro voices for several 3D episodes in one job:  bash ~/kit/voices3d.sh <folder> <folder> ...
set -e; F=0
for f in "$@"; do echo "=== $f"; bash ~/kit/voice3d.sh "$f" 2>&1 | grep -v -i "notice\|onnxruntime" || F=1; [ -s ~/kit/v3d/$f/words.json ] || F=1; done; exit $F
