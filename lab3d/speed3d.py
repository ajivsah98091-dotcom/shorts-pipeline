"""python speed3d.py <episode folder> <factor>   Plays finished pictures faster (1.125 = 24 -> 27 pictures a second), without rendering again.
Divides all times in anchors.json (cuts, sounds) and spec.json (beds, labels, head_end, where, sfx); in git the spec keeps the times of the render.
voice.mp3 and words.json must already be in the NEW times. Used by kit/recomp3d.sh (third value)."""
import json,sys
E,k=sys.argv[1],float(sys.argv[2]); r=lambda v:round(v/k,3)
a=json.load(open(E+"/anchors.json")); f=a["fps"]*k; a["fps"]=int(f) if abs(f-round(f))<1e-6 else f; a["cuts"]=[r(c) for c in a.get("cuts",[])]
def ev(e):
    e=list(e); e[1]=r(e[1])
    if len(e)>3 and "dur" in e[3]: e[3]={**e[3],"dur":r(e[3]["dur"])}
    return e
a["sounds"]=[ev(e) for e in a.get("sounds",[])]; json.dump(a,open(E+"/anchors.json","w"))
s=json.load(open(E+"/spec.json")); s["beds"]=[[r(b[0]),*b[1:]] for b in s.get("beds",[])]; s["where"]=[[r(b[0]),*b[1:]] for b in s.get("where",[])]
s["labels"]=[[l[0],l[1],r(l[2]),r(l[3]),*l[4:]] for l in s.get("labels",[])]; s["sfx"]=[ev(e) for e in s.get("sfx",[])]
if "head_end" in s: s["head_end"]=r(s["head_end"])
json.dump(s,open(E+"/spec.json","w"),ensure_ascii=False); print(f"SPEED x{k}: {a['fps']} pictures a second, {a['frames']/a['fps']:.1f} s")
