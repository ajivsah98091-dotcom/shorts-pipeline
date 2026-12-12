set -e
cd ~/hf/roommate_1123; export DO_NOT_TRACK=1
npx hyperframes render --output main.mp4 --fps 30 > render.log 2>&1
bash ~/kit/mix_std.sh main.mp4 final.mp4 > mix.log 2>&1
cp final.mp4 ~/kit/roommate_1123/final.mp4
cd ~/kit/roommate_1123; P=$PWD
python3 ../qa_firstframe.py $P/final.mp4 32 > qa_ff.log 2>&1 || echo FF_NONZERO >> qa_ff.log
python3 ../qa_voice.py $P/final.mp4 $P/voice.mp3 $P/raw.mp3 $P/script.txt > qa_voice.log 2>&1 || echo QV_NONZERO >> qa_voice.log
bash ../qa_all.sh $P/final.mp4 $P/voice.mp3 $P/raw.mp3 $P/script.txt > qa_all.log 2>&1 || echo QA_NONZERO >> qa_all.log
echo QA_DONE >> qa_all.log
