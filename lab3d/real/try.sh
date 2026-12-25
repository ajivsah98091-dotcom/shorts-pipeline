#!/bin/bash
# bash lab3d/real/try.sh <job id> "<scene.py frames>" "<f1,f2,...>"   stills of a scene on the runner -> /tmp/m_<job id>.png
cd "$(git rev-parse --show-toplevel)"; sed -e "s#SCENE#$2#" -e "s#FRAMES#$3#" -e "s#JOBID#$1#g" lab3d/real/job_template.txt > jobs/$1.sh
flock /tmp/save.lock env CH=10kf python3 lab3d/state.py save "realistic scene stills $1" lab3d/real jobs/$1.sh; bash ci/wait.sh $1 ${4:-9} >/dev/null; echo "exit $?"; [ -f jobs/$1.status ] || { echo "NOT READY: no new pictures"; exit 3; }; grep -vE "MODEL|^(Log|Will)" jobs/$1.log | tail -25; for i in 1 2 3 4 5 6; do [ -n "$(ls kit/real_test/$1/*.jpg 2>/dev/null)" ] && break; sleep $((RANDOM%6+2)); git pull -q --rebase --autostash origin main; done; python3 lab3d/real/mt.py $1
