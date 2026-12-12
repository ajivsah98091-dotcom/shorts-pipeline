#!/bin/bash
# qa_audio.sh file.mp4 -> RESULT: PASS only if AAC 44100 Hz, decodes without errors, loudness -16..-12 LUFS
F="$1"; SR=$(ffprobe -v error -select_streams a -show_entries stream=sample_rate -of csv=p=0 "$F"); C=$(ffprobe -v error -select_streams a -show_entries stream=codec_name -of csv=p=0 "$F")
ERR=$(ffmpeg -v error -i "$F" -f null - 2>&1 | wc -l); I=$(ffmpeg -hide_banner -i "$F" -map 0:a -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print $2}')
echo "audio: $C $SR Hz, decode errors $ERR, loudness $I LUFS"
if [ "$C" = aac ] && [ "$SR" = 44100 ] && [ "$ERR" = 0 ] && python3 -c "import sys;sys.exit(0 if -16<=float('$I')<=-12 else 1)"; then echo "AUDIO RESULT: PASS"; else echo "AUDIO RESULT: FAIL"; exit 1; fi
