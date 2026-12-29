#!/bin/bash
# GitHub runner: ONE Hindi take for a LONG video, natural pauses (.18 inside, .38 after a sentence), no faster tempo:  bash ~/kit/voice_long_hi.sh <folder in kit/v3d> "<voice url>" [seconds]
set -e; K=~/kit/v3d/$1; [ -s "$K/script.txt" ]; pip install -q faster-whisper numpy
[ -s "$K/raw.mp3" ] || { curl -sfL --retry 3 -o "$K/raw.mp3" "$2"; echo "elevenlabs 6EphsklDopDQ6eRkwNHT Shardul K" > "$K/voice_source.txt"; }
rm -rf "$K/long"; ffmpeg -v error -y -i "$K/raw.mp3" -af "silenceremove=start_periods=1:start_threshold=-60dB" "$K/voice.mp3"
python3 ~/kit/words_hi.py "$K/voice.mp3" "$K/script.txt" "$K/words.json"
python3 "$REPO/lab3d/retime.py" "$K" "${3:-999}" voice pause=.18 beat=.38
python3 -c "
import json;w=json.load(open('$K/words.json'));print('DUR',w['dur'],'last word',w['words'][-1]['e']);print('PACE %.0f words a minute'%(len(w['words'])/w['dur']*60));print(' '.join(x['w']+'@%.1f'%x['s'] for x in w['words']))"
ffmpeg -hide_banner -i "$K/voice.mp3" -af volumedetect -f null - 2>&1 | grep -E "mean|max"
