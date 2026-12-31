#!/bin/bash
# bash lab3d/real/utry.sh <job id> "<scene.py frames>" "<f1,f2>"   wide stills of a Ugna scene on the runner -> scratch picture /tmp/m_<id>.png
cd "$(git rev-parse --show-toplevel)"; sed -e "s#SCENE#$2#" -e "s#FRAMES#$3#" -e "s#JOBID#$1#g" lab3d/real/job_ugna.txt > jobs/$1.sh
rm -rf lab3d/real/__pycache__; CH=mm python3 lab3d/state.py save "Ugna realistic stills $1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01KnRUJ3hNgiMNjNC3zBQYi6" lab3d/real/*.py lab3d/real/*.sh lab3d/real/job_ugna.txt jobs/$1.sh | tail -1
for i in $(seq 1 ${4:-32}); do sleep 16; git fetch -q origin main; git show FETCH_HEAD:jobs/$1.status >/dev/null 2>&1 && break; done
git pull -q --rebase --autostash origin main; [ -f jobs/$1.status ] || { echo "NOT READY"; exit 3; }
tail -25 jobs/$1.log | cut -c1-900; python3 - $1 <<'P'
import sys,glob
from PIL import Image
g=sorted(glob.glob(f"kit/real_test/{sys.argv[1]}/f_*.jpg")); c=2 if len(g)>1 else 1; w,h=960,540; m=Image.new("RGB",(c*w,-(-len(g)//c)*h))
for i,x in enumerate(g): m.paste(Image.open(x).resize((w,h)),(i%c*w,i//c*h))
m.save(f"/tmp/m_{sys.argv[1]}.png"); print("montage",len(g))
P
