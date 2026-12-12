#!/bin/bash
# qa_all.sh (2026-11-07, S15 G10) — THE upload gate. Usage: bash ~/kit/qa_all.sh final.mp4 voice.mp3 raw.mp3 script.txt [--long]
# All must PASS: frame-0 hook, voice integrity, motion (no static stretch), loudness -15 +/-1 LUFS, 44.1 kHz audio, length.
V="$1"; VO="$2"; RAW="$3"; SC="$4"; LONG="$5"; F=0; cd "$(dirname "$0")"
run(){ name="$1"; shift; out=$("$@" 2>&1); r=$?; echo "$out" | grep -E "RESULT|->" | tail -1 | sed "s/^/[$name] /"; [ $r -ne 0 ] && F=1; }
run frame0 python3 qa_firstframe.py "$V" $([ "$LONG" = "--long" ] && echo 900 || echo 32)
run voice  python3 qa_voice.py "$V" "$VO" "$RAW" "$SC"
run motion python3 qa_motion.py "$V"
I=$(ffmpeg -v info -i "$V" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
SR=$(ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate -of csv=p=0 "$V")
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
python3 -c "import sys;ok=abs($I+15)<=1;print(f'[loudness] {$I} LUFS -> '+('PASS' if ok else 'FAIL'));sys.exit(0 if ok else 1)" || F=1
[ "$SR" = "44100" ] && echo "[audio] $SR Hz -> PASS" || { echo "[audio] $SR Hz -> FAIL (must be 44100)"; F=1; }
if [ "$LONG" != "--long" ]; then python3 -c "import sys;d=$D;ok=20<=d<=32;print(f'[length] {d:.1f}s -> '+('PASS' if ok else 'FAIL (20-32 s)'));sys.exit(0 if ok else 1)" || F=1; fi
[ $F -eq 0 ] && echo "QA_ALL: PASS" || echo "QA_ALL: FAIL — do not upload"; exit $F
