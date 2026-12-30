ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; W=$(mktemp -d); cd $W; /tmp/real/v/bin/python /home/user/real/rbox_talk.py 104 2>&1 | grep -E "SAVED|rror" | head -3
cat > r.py <<'P'
import bpy,sys,addon_utils; addon_utils.enable("cycles"); bpy.ops.wm.open_mainfile(filepath="/tmp/real/scene.blend"); S=bpy.context.scene; S.render.resolution_percentage=55; S.cycles.samples=22
for f in range(1,105): S.frame_set(f); S.render.filepath=f"//../../"+"" if 0 else sys.argv[1]+f"/{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
P
mkdir f; /tmp/real/v/bin/python r.py $W/f >/dev/null 2>&1; ls f | wc -l; ffmpeg -y -v error -framerate 24 -i f/%04d.jpg -i "$REPO/kit/v3d/10k_26_syrup_heist/voice.mp3" -vf scale=1080:-2:flags=lanczos -t 4.33 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart speaking_person.mp4; echo $W/speaking_person.mp4 >> "$PUBLISH"
