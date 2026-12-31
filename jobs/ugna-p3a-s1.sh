ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/ugna-p3a-s1
/tmp/real/v/bin/python /home/user/real/ugna_p3a.py 222 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|MODEL" | cut -c1-900 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/ugna-p3a-s1 5,18,28,45,60,85,120,145,165,180,200,218 50 32 | grep -E "FRAME|rror"
