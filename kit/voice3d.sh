#!/bin/bash
# GitHub runner: free Kokoro voice for a 3D episode. The only line of jobs/<id>.sh:  bash ~/kit/voice3d.sh <folder>
# Reads kit/v3d/<folder>/script.txt, writes voice.mp3 and words.json ({"dur","words"}, the form lab3d/comp3d.py needs) next to it.
set -e
K=~/kit/v3d/$1; [ -s "$K/script.txt" ] || { echo "FAIL: $K/script.txt missing"; exit 1; }
rm -f "$K"/raw.mp3 "$K"/voice.mp3 "$K"/words.json; bash ~/kit/voice_in.sh "$K" kokoro
python3 - "$K" <<'P'
import json,subprocess,sys
k=sys.argv[1]; w=json.load(open(k+"/words.json")); w=w["words"] if isinstance(w,dict) else w
d=float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",k+"/voice.mp3"]))
json.dump({"dur":round(d,2),"words":[{"w":x["w"],"s":round(x["s"],2),"e":round(x["e"],2)} for x in w]},open(k+"/words.json","w"))
print("VOICE3D ok",round(d,2),"s",len(w),"words"); sys.exit(0 if 22<=d<=57 else "FAIL: the voice must be 22 to 57 seconds long: change the script")
P
rm -f "$K/raw.mp3"
