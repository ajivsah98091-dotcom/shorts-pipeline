#!/bin/bash
# bash lab3d/real/clip.sh <job id> "<scene.py frames>"   full render of a scene (18 machines) -> Release <job id>/final.mp4
cd "$(git rev-parse --show-toplevel)"; exec 9>/tmp/save.lock; flock 9; echo "$2" > lab3d/real/jobs/$1.txt; rm -rf lab3d/real/__pycache__; git add lab3d/real; git commit -qm "$1: render

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KnRUJ2Qd6euUZH8GtZmKJ4"
for i in 1 2 3 4 5; do git pull -q --rebase --autostash origin main && git push -q origin HEAD:main && break; sleep 4; done; git log origin/main -1 --format=%s
