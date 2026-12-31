ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p ~/kit/real_test/ugna-p2a-s3
/tmp/real/v/bin/python /home/user/real/ugna_p2a.py 380 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO|PALM|MODEL" | cut -c1-900 | tail -40
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test/ugna-p2a-s3 45,130,240,275,308,335,365,350 50 32 | grep -E "FRAME|rror"
