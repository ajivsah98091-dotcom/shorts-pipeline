set -e
cd ~/hf/usvseu_list; export DO_NOT_TRACK=1
npx hyperframes render --output main.mp4 --fps 30 > render.log 2>&1
bash ~/kit/mix_std.sh main.mp4 final.mp4 > mix.log 2>&1
cp final.mp4 ~/kit/usvseu_99/final.mp4
cd ~/kit/usvseu_99; P=$PWD
python3 ~/kit/qa_firstframe.py $P/final.mp4 32 > qa_ff.log 2>&1 || echo FF_NONZERO >> qa_ff.log
ffmpeg -v error -y -ss 0 -i final.mp4 -frames:v 1 -q:v 2 cover.jpg
echo QA_DONE >> qa.log
python3 ~/kit/qa_motion.py ~/kit/usvseu_99/final.mp4 > ~/kit/usvseu_99/qa_motion.log 2>&1
