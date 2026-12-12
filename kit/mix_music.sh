#!/bin/bash
# mix_music.sh in.mp4 music.mp3 out.mp4  (Ajiv 2026-11-04: audio MUST be 44.1 kHz stereo AAC; loudnorm upsamples to 192k -> resample after it)
set -e
IN="$1"; MUS="$2"; OUT="$3"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
ffmpeg -loglevel error -y -i "$IN" -i "$MUS" -filter_complex "[1:a]aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-24:TP=-3,aresample=44100,volume=-5dB,atrim=0:$D,afade=t=in:d=0.05,afade=t=out:st=$(python3 -c "print($D-1.5)"):d=1.5[m];[0:a]aresample=44100,aformat=channel_layouts=stereo,asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$OUT"
bash ~/kit/qa_audio.sh "$OUT"
