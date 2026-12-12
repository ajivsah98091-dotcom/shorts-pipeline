#!/bin/bash
# GitHub-runner: bring in ONE ElevenLabs take (VI0-VI2). Usage: bash ~/kit/voice_in.sh <episode_dir> "<voice URL>"
# raw.mp3 = the untouched take; voice.mp3 = raw with ONLY leading silence trimmed (never atempo/silenceremove inside); words.json via words.py.
# Skips the download when raw.mp3 is already there (re-runs never need a new take).
set -e
K="$1"; U="$2"; mkdir -p "$K"
if [ ! -s "$K/raw.mp3" ]; then
  [ -n "$U" ] || { echo "FAIL: no raw.mp3 and no voice URL"; exit 1; }
  curl -sfL --retry 3 -o "$K/raw.mp3" "$U" || { echo "FAIL: voice download (URL expired? ElevenLabs URLs last ~2 h: get a fresh full_res_url with creative_get_generations, never a new take)"; exit 1; }
fi
[ -s "$K/voice.mp3" ] || ffmpeg -v error -y -i "$K/raw.mp3" -af "silenceremove=start_periods=1:start_threshold=-60dB" "$K/voice.mp3"
[ -s "$K/words.json" ] || python3 ~/kit/words.py "$K/voice.mp3" "$K/words.json"
echo "VOICE_OK raw $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$K/raw.mp3")s voice $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$K/voice.mp3")s words $(python3 -c "import json;print(len(json.load(open('$K/words.json'))))")"
python3 -c "import json;print('WORDS', ' '.join(f\"{w['w']}@{w['s']:.2f}\" for w in json.load(open('$K/words.json'))))"
