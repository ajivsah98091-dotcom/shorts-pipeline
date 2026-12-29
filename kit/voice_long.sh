#!/bin/bash
# GitHub runner: ONE ElevenLabs take for a long video:  bash ~/kit/voice_long.sh <folder in kit/v3d> "<voice url>"   -> raw.mp3 (untouched), voice.mp3, words.json {"dur","words"}
set -e; K=~/kit/v3d/$1; [ -s "$K/script.txt" ]; bash ~/kit/voice_in.sh "$K" "$2" | grep -v ^WORDS
python3 - "$K" <<'P'
import json,subprocess,sys,re,difflib
k=sys.argv[1]; w=json.load(open(k+"/words.json")); w=w["words"] if isinstance(w,dict) else w
d=float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",k+"/voice.mp3"]))
json.dump({"dur":round(d,2),"words":[{"w":x["w"],"s":round(x["s"],2),"e":round(x["e"],2)} for x in w]},open(k+"/words.json","w"))
n=lambda t:re.sub(r"[^a-z0-9]","",t.lower()); a=[n(x) for x in open(k+"/script.txt").read().split()]; b=[n(x["w"]) for x in w]; m=difflib.SequenceMatcher(None,a,b,autojunk=False)
print("VOICE_LONG",round(d,1),"s",len(b),"words heard,",len(a),"in the script, match %.2f"%m.ratio())
for t,i,j,p,q in m.get_opcodes():
    if t!="equal": print("  script:"," ".join(a[i:j]),"| heard:"," ".join(b[p:q]),"@%.1f"%w[min(p,len(w)-1)]["s"])
P
