set -e
cd ~/hf/mortgage; export DO_NOT_TRACK=1
date +%s > t0
npx hyperframes render --output main.mp4 --fps 30 > render.log 2>&1
date +%s > t1
bash ~/kit/mix_std.sh main.mp4 final.mp4 > mix.log 2>&1
cp final.mp4 ~/kit/mortgage_1111/final.mp4
cd ~/kit/mortgage_1111
P=$PWD; bash ../qa_all.sh $P/final.mp4 $P/voice.mp3 $P/raw.mp3 $P/script.txt > qa.log 2>&1 || echo QA_NONZERO >> qa.log
ffmpeg -v error -y -ss 0 -i final.mp4 -frames:v 1 -q:v 2 cover.jpg
echo QA_DONE >> qa.log
