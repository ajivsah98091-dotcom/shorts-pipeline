# story 11: join the realistic clips, add captions, voice, music and sounds
set -e; cd "$REPO"; sudo apt-get install -y -qq fonts-inter >/dev/null; mkdir -p /tmp/w
python3 lab3d/real/join.py /tmp/w/fr real-thief-c2:194 real-fac-c2:210 real-cafe-c2:56 real-cafe-c1:57-226 real-old-c2:162 real-town-c2:192 real-end-c1:130
python3 -c "import json; P=lambda x,y:[[x,y,1]]*1114; json.dump(dict(fps=24,frames=1114,anchors=dict(T=P(.10,.20),C=P(.12,.30),L=P(.10,.22))),open('lab3d/ep/10k_11_toy_money/anchors.json','w'))"
python3 lab3d/comp3d.py lab3d/ep/10k_11_toy_money /tmp/w/fr /tmp/w/full.mp4
ffmpeg -y -v error -i /tmp/w/full.mp4 -c:v libx264 -preset medium -b:v 13M -maxrate 18M -bufsize 26M -pix_fmt yuv420p -c:a copy -movflags +faststart /tmp/w/final.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of csv /tmp/w/final.mp4; echo /tmp/w/final.mp4 >> "$PUBLISH"
