ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/ugna-p4b-s1
/tmp/real/v/bin/python /home/user/real/ugna_p4b.py 447 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|MODEL" | cut -c1-900 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/ugna-p4b-s1 15,60,110,150,175,215,240,285,335,358,385,410,440 50 32 | grep -E "FRAME|rror"
