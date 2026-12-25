ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/real-cafe-r2
/tmp/real/v/bin/python /home/user/real/cafe.py 226 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|TEX|MODEL" | cut -c1-500 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/real-cafe-r2 8,28,50,66,78,92,112,130,150,168,184,206 40 24 | grep -E "FRAME|rror"
