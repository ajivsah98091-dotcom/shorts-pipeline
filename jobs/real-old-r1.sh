ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/real-old-r1
/tmp/real/v/bin/python /home/user/real/oldman.py 162 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|TEX|MODEL" | cut -c1-500 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/real-old-r1 6,18,30,46,66,80,92,108,120,132,146,160 40 24 | grep -E "FRAME|rror"
