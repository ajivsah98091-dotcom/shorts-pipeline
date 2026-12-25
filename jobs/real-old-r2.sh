ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/real-old-r2
/tmp/real/v/bin/python /home/user/real/oldman.py 162 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|TEX|MODEL" | cut -c1-500 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/real-old-r2 10,30,46,66,80,96,112,122,132,142,152,161 40 24 | grep -E "FRAME|rror"
