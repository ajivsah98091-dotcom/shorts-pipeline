ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; rm -rf ~/kit/real_test; mkdir -p ~/kit/real_test
/tmp/real/v/bin/python /home/user/real/factory.py 210 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|TEX|MODEL" | cut -c1-500 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test 12,40,64,84,100,116,128,142,158,176,192,208 40 24 | grep -E "FRAME|rror"
