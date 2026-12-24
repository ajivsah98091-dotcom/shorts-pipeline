#!/bin/bash
# bash lab3d/wait3d.sh <id> [minutes=9]  -> waits for lab3d/jobs/<id>.status, pulls it and prints it (exit 3 = still rendering, call again)
cd "$(git rev-parse --show-toplevel)"; END=$(( $(date +%s)+${2:-9}*60 ))
while [ "$(date +%s)" -lt "$END" ]; do git fetch -q origin main; git show FETCH_HEAD:lab3d/jobs/$1.status 2>/dev/null && { git pull -q --rebase --autostash origin main; exit 0; }; sleep 20; done
echo "still rendering"; exit 3
