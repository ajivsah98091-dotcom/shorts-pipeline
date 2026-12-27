#!/bin/bash
# GitHub runner: brings in ONE Hindi ElevenLabs take, times the words, shortens the pauses:  bash ~/kit/voice_mm.sh <folder in kit/v3d> "<voice url>" [seconds, default 39]
set -e; K=~/kit/v3d/$1; [ -s "$K/script.txt" ]; pip install -q faster-whisper numpy
[ -s "$K/raw.mp3" ] || { curl -sfL --retry 3 -o "$K/raw.mp3" "$2"; echo "elevenlabs 6EphsklDopDQ6eRkwNHT Shardul K" > "$K/voice_source.txt"; }
rm -rf "$K/long"; ffmpeg -v error -y -i "$K/raw.mp3" -af "silenceremove=start_periods=1:start_threshold=-60dB" "$K/voice.mp3"
python3 ~/kit/words_hi.py "$K/voice.mp3" "$K/script.txt" "$K/words.json"
python3 "$REPO/lab3d/retime.py" "$K" "${3:-39}" voice pause=.10 beat=.20
python3 -c "
import json;w=json.load(open('$K/words.json'));print('DUR',w['dur'],'last word',w['words'][-1]['e']);print('PACE %.0f words a minute'%(len(w['words'])/w['dur']*60));print(' '.join(x['w']+'@%.1f'%x['s'] for x in w['words']))"
ffmpeg -hide_banner -i "$K/voice.mp3" -af volumedetect -f null - 2>&1 | grep -E "mean|max"
