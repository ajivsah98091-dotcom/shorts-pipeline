#!/bin/bash
# GitHub-runner: the whole US vs EU episode in one job. Usage (the only line of jobs/usvseu-<NN>-<try>.sh):
#   bash ~/kit/usvseu_job.sh <NN> "<S23 REASON>" "<kokoro | ElevenLabs voice URL | empty on re-runs>" [snapshot times]
# voice_in -> usvseu_snap (build, follow band, lint, 6 snapshots -> kit/usvseu_<NN>/snap.jpg) -> usvseu_render (render, mix, QA,
# frames.jpg, cover.jpg; final.mp4 + cover.jpg to the Release -> jobs/<id>.urls). Exit 0 only if every QA gate passed.
set -e
N="$1"; R="$2"; U="$3"; T="$4"
bash ~/kit/voice_in.sh ~/kit/usvseu_$N "$U"
bash ~/kit/usvseu_snap.sh "$N" "$R" "$T"
bash ~/kit/usvseu_render.sh "$N"
