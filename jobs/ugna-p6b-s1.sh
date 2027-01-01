ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/ugna-p6b-s1
/tmp/real/v/bin/python /home/user/real/ugna_p6b.py 255 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|MODEL" | cut -c1-900 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/ugna-p6b-s1 8,24,38,52,68,85,105,120,135,165,195,215,245 50 32 | grep -E "FRAME|rror"
