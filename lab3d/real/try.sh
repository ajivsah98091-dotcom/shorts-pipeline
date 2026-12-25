#!/bin/bash
# bash lab3d/real/try.sh <job id> "<scene.py frames>" "<f1,f2,...>" [minutes]   stills of a scene on the runner -> /tmp/m_<job id>.png (several may run at once)
cd "$(git rev-parse --show-toplevel)"; exec 9>/tmp/save.lock; flock 9
sed -e "s#SCENE#$2#" -e "s#FRAMES#$3#" -e "s#JOBID#$1#g" lab3d/real/job_template.txt > jobs/$1.sh
rm -rf lab3d/real/__pycache__; git add lab3d/real jobs/$1.sh; git commit -qm "realistic scene stills $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KnRUJ2Qd6euUZH8GtZmKJ4"
for i in 1 2 3 4 5; do git pull -q --rebase --autostash origin main && git push -q origin HEAD:main && break; sleep 4; done; git log -1 --format=%s; flock -u 9
END=$(( $(date +%s) + ${4:-20}*60 ))
while [ "$(date +%s)" -lt "$END" ]; do      # one at a time pulls
  sleep 15; git ls-remote -q origin main >/dev/null; flock 9; git fetch -q origin main; if git cat-file -e origin/main:jobs/$1.status 2>/dev/null; then git pull -q --rebase --autostash origin main; flock -u 9; break; fi; flock -u 9
done
[ -f jobs/$1.status ] || { echo "NOT READY: no new pictures"; exit 3; }
grep -vE "MODEL|^(Log|Will)" jobs/$1.log | tail -25; python3 lab3d/real/mt.py $1
