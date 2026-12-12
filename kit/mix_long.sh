#!/bin/bash
# mix_long.sh v1 (2026-11-07) — long-form (16:9) version of mix_std.sh. Same chain (voice loudnorm -16, music, final -15 LUFS / TP -1.5, 44.1 kHz AAC 192k, no ducking)
# but the 45 s music_std.mp3 is crossfade-looped (3 s) to the full length, and sits 2 dB lower (-5.1 dB) because long-form viewers listen for minutes.
set -e
IN="$1"; OUT="$2"; M=~/kit/music_std.mp3; T=$(mktemp -d)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
N=$(python3 -c "import math;print(max(1,math.ceil(($D+3)/42)))")
cp "$M" $T/loop.mp3; ffmpeg -loglevel error -y -i "$M" -ar 44100 -ac 2 $T/acc.wav
for i in $(seq 2 $N); do ffmpeg -loglevel error -y -i $T/acc.wav -i "$M" -filter_complex "[1:a]aresample=44100,aformat=channel_layouts=stereo[b];[0:a][b]acrossfade=d=3:c1=tri:c2=tri" $T/acc2.wav && mv $T/acc2.wav $T/acc.wav; done
FO=$(python3 -c "print(round($D-2.0,2))")
ffmpeg -loglevel error -y -i "$IN" -i $T/acc.wav -filter_complex "[0:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=44100[v];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=-5.1dB,atrim=0:$D,afade=t=out:st=$FO:d=2[m];[v][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$OUT"
rm -rf $T; echo "MIX_LONG OK $OUT ($D s, $N loops)"
