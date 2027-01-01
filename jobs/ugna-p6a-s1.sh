ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/ugna-p6a-s1
/tmp/real/v/bin/python /home/user/real/ugna_p6a.py 197 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|MODEL" | cut -c1-900 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/ugna-p6a-s1 10,28,42,48,58,66,85,102,135,155,175,192 50 32 | grep -E "FRAME|rror"
