#!/bin/bash
# GitHub runner: a clip with missing pictures (one machine hung) gets them afterwards.  bash $REPO/lab3d/real/fillframes.sh <clip release> <commit of the render> <scene.py> <pictures> <machine number k of 18>
set -e; W=$(mktemp -d); cd "$W"; git -C "$REPO" fetch -q --depth 1 origin "$2"; mkdir s f; git -C "$REPO" archive "$2" lab3d/real | tar x -C s; ln -sfn "$W/s/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1
/tmp/real/v/bin/python /home/user/real/$3 $4 2>&1 | grep -E "SAVED|rror"; L=$(python3 -c "print(','.join(str(f) for f in range($5+1,$4+1,18)))"); echo "missing $L"
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend new "$L" 75 40 | grep -E "FRAME|rror"
gh release download "$1" -R "$GITHUB_REPOSITORY" -p final.mp4 -O c.mp4; ffmpeg -y -v error -i c.mp4 -q:v 1 f/a_%04d.jpg
python3 - "$4" "$5" <<'P'
import sys,os,subprocess
n,k=int(sys.argv[1]),int(sys.argv[2]); miss=set(range(k+1,n+1,18)); i=1; os.makedirs("o",exist_ok=True)
for f in range(1,n+1):
    if f in miss: subprocess.run(["ffmpeg","-y","-v","error","-i",f"new/f_{f:04d}.jpg","-vf","scale=1920:-2:flags=lanczos","-q:v","1",f"o/f_{f:04d}.jpg"],check=True)
    else: os.rename(f"f/a_{i:04d}.jpg",f"o/f_{f:04d}.jpg"); i+=1
print("old pictures used",i-1,"new",len(miss))
P
ffmpeg -y -v error -framerate 24 -i o/f_%04d.jpg -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart final.mp4; echo "$W/final.mp4" >> "$PUBLISH"
