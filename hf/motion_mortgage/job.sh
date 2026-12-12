set -e
cd ~/hf/motion_mortgage; export DO_NOT_TRACK=1
npx hyperframes render --output main.mp4 --fps 30 > render.log 2>&1
bash ~/kit/mix_std.sh main.mp4 final.mp4 > mix.log 2>&1
cp final.mp4 ~/kit/motion_mortgage/final.mp4
cd ~/kit/motion_mortgage; P=$PWD
bash ../qa_all.sh $P/final.mp4 $P/voice.mp3 $P/raw.mp3 $P/script.txt > qa.log 2>&1 || echo QA_NONZERO >> qa.log
echo QA_DONE >> qa.log
