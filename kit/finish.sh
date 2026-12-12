#!/bin/bash
# v2 (2026-10-25): the outro voice plays over the main video's FROZEN LAST FRAME; the follow slide (icons + CTA, with pops)
# appears only AFTER the outro voice has finished. usage: finish.sh main.mp4 final.mp4   (v1 kept as finish_v1.sh)
set -e
D=~/kit/outro2; mkdir -p $D
VOICE=$D/outro_voice.mp3; SLIDE=$D/outro_slide.mp4
[ -s "$VOICE" ] || curl -sf -o "$VOICE" https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/0d0ff285-f481-4333-b3e0-f694022eb39b.mp3
[ -s "$SLIDE" ] || curl -sf -o "$SLIDE" https://d2ol7oe51mr4n9.cloudfront.net/user_3COSEmBpTuzboEx29RoNS4J3yze/b78b870d-bfef-4454-98ce-ed6fcad9b38e.mp4
VD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VOICE")
ffmpeg -loglevel error -y -i "$1" -i "$VOICE" -i "$SLIDE" -filter_complex \
"[0:v]fps=30,scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=$VD[v0];[0:a]aformat=sample_rates=44100:channel_layouts=stereo[a0];[1:a]aformat=sample_rates=44100:channel_layouts=stereo[a1];[a0][a1]concat=n=2:v=0:a=1[am];[2:v]fps=30,scale=1080:1920,setsar=1[v2];[2:a]aformat=sample_rates=44100:channel_layouts=stereo[a2];[v0][am][v2][a2]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -b:v 6000k -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$2"
