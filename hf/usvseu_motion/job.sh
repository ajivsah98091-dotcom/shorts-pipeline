set -e
cd ~/hf/usvseu_motion; export DO_NOT_TRACK=1
npx hyperframes render --output main.mp4 --fps 30 > render.log 2>&1
bash ~/kit/mix_std.sh main.mp4 final.mp4 > mix.log 2>&1
cp final.mp4 ~/kit/usvseu_19m/final.mp4
cd ~/kit/usvseu_19m; P=$PWD
python3 ~/kit/qa_firstframe.py $P/final.mp4 32 > qa_ff.log 2>&1 || echo FF_NONZERO >> qa_ff.log
bash ~/kit/qa_all.sh $P/final.mp4 $P/voice.mp3 $P/raw.mp3 $P/script.txt > qa.log 2>&1 || echo QA_NONZERO >> qa.log
ffmpeg -v error -y -ss 0 -i final.mp4 -frames:v 1 -q:v 2 cover.jpg
echo QA_DONE >> qa.log
