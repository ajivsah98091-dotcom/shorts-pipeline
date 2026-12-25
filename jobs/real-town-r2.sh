ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/real-town-r2
/tmp/real/v/bin/python /home/user/real/town.py 192 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|TEX|MODEL" | cut -c1-500 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/real-town-r2 8,16,24,40,56,72,90,104,122,146,162,184 40 24 | grep -E "FRAME|rror"
