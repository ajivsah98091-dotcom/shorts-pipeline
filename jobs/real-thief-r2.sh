ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; rm -rf ~/kit/real_test; mkdir -p ~/kit/real_test
/tmp/real/v/bin/python /home/user/real/thief.py 197 2>&1 | grep -vE "^Info|^Fra|^$|OBJ import|WARN|Deprec|use_nodes|INFO" | cut -c1-500 | tail -60
/tmp/real/v/bin/python /home/user/real/still.py /tmp/real/scene.blend ~/kit/real_test 2,24,50,66,76,92,104,112,118,130,140,190 40 24 | grep -E "FRAME|rror"
