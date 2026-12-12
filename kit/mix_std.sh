#!/bin/bash
# mix_std.sh v1 (2026-11-05) — THE sound standard for BOTH channels (10,000 Futures + US vs Europe).
# Usage: bash ~/kit/mix_std.sh <video_with_voice_and_sfx.mp4> <out.mp4>
# Voice is NOT edited here (no silenceremove/atempo). Music = ElevenLabs "intense cinematic underscore" (ptl2), from 0 s,
# -3.1 dB after loudnorm (measured result ~-3.6 dB vs track, voice ~2 dB above music in pauses), no ducking, final -15 LUFS, 44.1 kHz AAC 192k.
set -e
IN="$1"; OUT="$2"; M=~/kit/music_std.mp3
[ -s "$M" ] || curl -sf -o "$M" https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/4daf17aa-14d8-4503-80d1-99551a9228b5.mp3
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
FO=$(python3 -c "print(round($D-1.5,2))")
ffmpeg -loglevel error -y -i "$IN" -i "$M" -filter_complex "[0:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=44100[v];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=-3.1dB,atrim=0:$D,afade=t=out:st=$FO:d=1.5[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$OUT"
echo "MIX_STD OK $OUT"
