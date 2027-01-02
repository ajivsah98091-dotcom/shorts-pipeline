# 2027-01-02: story 12 with English captions, a quotation ends its line
set -e; pip install -q numpy pillow opencv-python-headless; cd "$REPO/lab3d/ep/mm_12_arrow_pillow"; PICS="$REPO/kit/v3d/mm_12_arrow_pillow/pics" python3 film.py /tmp/fin; cd $(mktemp -d)
python3 "$REPO/lab3d/comp3d.py" "$REPO/lab3d/ep/mm_12_arrow_pillow" /tmp/fin film.mp4; python3 "$REPO/lab3d/long_music.py" mm_12_arrow_pillow film.mp4 m.mp4
ffmpeg -v error -y -i m.mp4 -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -af "loudnorm=I=-14:TP=-1.5,aresample=44100" -c:a aac -b:a 192k -movflags +faststart final.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 final.mp4; mkdir -p "$REPO/kit/real_test/$JOB"; ffmpeg -v error -y -i final.mp4 -vf "fps=1.2,scale=190:338,tile=10x6" -frames:v 1 "$REPO/kit/real_test/$JOB/frames.jpg"; echo "$PWD/final.mp4" >> "$PUBLISH"
