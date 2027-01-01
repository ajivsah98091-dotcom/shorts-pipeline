ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/ugna-p5a-s2
/tmp/real/v/bin/python /home/user/real/ugna_p5a.py 327 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|MODEL" | cut -c1-900 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/ugna-p5a-s2 45,100,113,124,160,196,212,240,275 50 32 | grep -E "FRAME|rror"
