# the finished video of mm-04-r2 + its own devotional music (Ajiv asked for it in the chat, 2026-12-30); the picture is copied unchanged
set -e; pip install -q numpy pillow; cd "$REPO/lab3d"; E=ep/mm_04_hanuman_pearls; T=/tmp/ep4; rm -rf $T; cp -r $E $T; cp $E/post_anchors.json $T/anchors.json; cp "$REPO/kit/v3d/mm_04_hanuman_pearls/music.mp3" $T/
curl -sfL --retry 3 -o in.mp4 "https://github.com/$GITHUB_REPOSITORY/releases/download/mm-04-r2/final.mp4"
python3 - $T 1.35 <<'P'
import sys,json; sys.path.insert(0,"."); import sound3d
T,vol=sys.argv[1:3]; s=json.load(open(T+"/spec.json")); s["own_music"]=["music.mp3",float(vol)]; json.dump(s,open(T+"/spec.json","w")); A=json.load(open(T+"/anchors.json")); sound3d.mix(T,A["frames"]/A["fps"],"sound.wav",A["sounds"])
P
ffmpeg -y -v error -i in.mp4 -i sound.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
python3 motioncheck.py final.mp4 $T; ffmpeg -hide_banner -i final.mp4 -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (I|T)"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of csv=p=0 final.mp4
echo "$REPO/lab3d/final.mp4" >> "$PUBLISH"
