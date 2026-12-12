set -e
cd ~/hf/usvseu25L; export DO_NOT_TRACK=1
npx hyperframes render --output main.mp4 --fps 30 > render.log 2>&1
bash ~/kit/mix_std.sh main.mp4 final.mp4 > mix.log 2>&1
cp final.mp4 ~/kit/usvseu_25/final.mp4
cd ~/kit/usvseu_25; P=$PWD
python3 ~/kit/qa_firstframe.py $P/final.mp4 32 > qa_ff.log 2>&1 || echo FF_NONZERO >> qa_ff.log
ffmpeg -v error -y -ss 0 -i final.mp4 -frames:v 1 -q:v 2 cover.jpg
echo QA_DONE >> qa.log
python3 ~/kit/qa_motion.py ~/kit/usvseu_25/final.mp4 > ~/kit/usvseu_25/qa_motion.log 2>&1 || true
bash ~/kit/qa_all.sh /home/user/kit/usvseu_25/final.mp4 /home/user/kit/usvseu_25/voice.mp3 /home/user/kit/usvseu_25/raw.mp3 /home/user/kit/usvseu_25/script.txt > /home/user/kit/usvseu_25/qa_all.log 2>&1 || true
echo JOB_DONE >> /home/user/kit/usvseu_25/qa.log
