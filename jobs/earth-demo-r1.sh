ln -sfn "$REPO/lab3d" /home/user/lab3d; W=$(mktemp -d); cd $W; sudo apt-get install -y -qq libxi6 libxxf86vm1 libxfixes3 libxrender1 libgl1 libegl1 libxkbcommon0 libsm6 libice6 >/dev/null 2>&1
pip install -q uv; uv venv -q --python 3.13 v; uv pip install -q --python v/bin/python bpy==5.3.1 numpy pillow; v/bin/python "$REPO/kit/earth_test/scene.py" 2>&1 | grep -E "SCENE|rror"
cat > r.py <<'P'
import bpy,sys,addon_utils; addon_utils.enable("cycles"); bpy.ops.wm.open_mainfile(filepath="scene.blend"); S=bpy.context.scene; S.render.resolution_percentage=50; S.cycles.samples=16
for f in range(1,S.frame_end+1): S.frame_set(f); S.render.filepath=f"//f/{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
P
v/bin/python r.py >/dev/null 2>&1; ls f | wc -l; S="$REPO/lab3d/sounds"; ffmpeg -y -v error -framerate 24 -i f/%04d.jpg -stream_loop -1 -i "$S/wind-1.mp3" -vf scale=1080:-2:flags=lanczos -af "volume='0.12+0.9*exp(-pow((t-6.4)/0.6,2))':eval=frame" -shortest -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -movflags +faststart earth_demo.mp4; echo $W/earth_demo.mp4 >> "$PUBLISH"
