ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/real-end-r1
/tmp/real/v/bin/python /home/user/real/end.py 130 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|TEX|MODEL" | cut -c1-500 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/real-end-r1 6,20,34,46,60,68,80,92,104,116,124,130 40 24 | grep -E "FRAME|rror"
