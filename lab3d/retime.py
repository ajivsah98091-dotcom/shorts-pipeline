"""retime: makes a finished story shorter without a new voice and without touching scene.py (Ajiv, 2026-12-26: "Make this 55 sec into 45. Currently it's slow").
python3 retime.py <episode folder> <seconds> voice [...]     BEFORE a scene is built: only the voice and words.json (the normal way for a new story)
python3 retime.py <episode folder> <seconds> [pause=.15] [beat=.22] [keep=17.13:.34,22.9:.34]     keep = longer pauses before a reveal (start of the pause in the old voice)
1. The voice: the pauses get short, then the whole voice a little faster (tempo, same pitch). Above 1.12 it says so: then cut a sentence instead.
2. Every cut moves with its word; inside a shot the picture runs evenly faster (no jerks). words.json, labels, beds and sfx move too.
The files of the long version stay in <episode>/long/; run it again any time, it always starts from there. scene.py keeps its old seconds: finish() reads timemap.json."""
import json,os,sys,shutil,subprocess,re
import numpy as np
E=sys.argv[1]; GOAL=float(sys.argv[2]); o=dict(x.split("=",1) for x in sys.argv[3:] if "=" in x); PA=float(o.get("pause",.15)); BE=float(o.get("beat",.22)); KEEP=[tuple(map(float,x.split(":"))) for x in o.get("keep","").split(",") if x]; TAIL=.45
L=E+"/long"; os.makedirs(L,exist_ok=True); SR=44100
for f in("voice.mp3","words.json","spec.json"):
    if os.path.exists(f"{E}/{f}") and not os.path.exists(f"{L}/{f}"): shutil.copy(f"{E}/{f}",f"{L}/{f}")
W=json.load(open(L+"/words.json")); sp=json.load(open(L+"/spec.json")) if os.path.exists(L+"/spec.json") else {}; VO="voice" in sys.argv; src=open(E+"/scene.py").read() if not VO else ""; CUTS=[] if VO else json.loads(re.search(r"cut_holds\((\[[^\]]*\])\)",src).group(1)); END=max(w["e"] for w in W["words"])+.4 if VO else float(re.search(r"\bEND\s*=\s*([\d.]+)",src).group(1))
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",L+"/voice.mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
log=subprocess.run(["ffmpeg","-i",L+"/voice.mp3","-af","silencedetect=n=-38dB:d=0.12","-f","null","-"],capture_output=True,text=True).stderr
P=[(float(e)-float(d),float(e)) for e,d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)",log)]
last=max(w["e"] for w in W["words"]); P=[p for p in P if p[1]<last]
ends=[w["e"] for w in W["words"] if w["w"].rstrip('"')[-1:] in ".?!:।"]
cutsv=[]   # (from, to) taken out of the old voice
for s,e in P:
    k=next((v for t,v in KEEP if abs(t-s)<.12),None); k=k if k is not None else (BE if any(s-.35<x<e+.05 for x in ends) else PA)
    if e-s>k: cutsv.append((s+k*.55,e-k*.45))
last_=max((s for s,e in [(float(x)-float(d),float(x)) for x,d in re.findall(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)",log)] if s>last-.4),default=last)
out=[];t=0;f=int(.006*SR)
def seg(x): x=x.copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x
for s,e in cutsv+[(last_+.12,len(a)/SR)]: out.append(seg(a[int(t*SR):int(s*SR)])); t=e
v=np.concatenate(out); T=(len(v)/SR-.12)/(GOAL-TAIL)
print(f"pauses out: {sum(e-s for s,e in cutsv):.1f} s, tempo {T:.3f}"+("  TOO FAST: shorten the pauses more or cut a sentence" if T>1.12 else "")); T=max(T,1.0)
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af",f"atempo={T:.4f}","-b:a","192k",E+"/voice.mp3"],input=v.astype(np.float32).tobytes(),check=True)
def vm(x):   # old second -> new second, voice
    return (x-sum(max(0,min(x,e)-s) for s,e in cutsv))/T
NEW=round(vm(last_)+TAIL,2)
if VO:   # before the scene is built: only the voice and its words
    json.dump({"dur":NEW,"words":[dict(w,s=round(vm(w["s"]),3),e=round(vm(w["e"]),3)) for w in W["words"]]},open(E+"/words.json","w")); print("new length",NEW,"(END of the new scene)"); sys.exit(0)
K=[(0,0)]+[(vm(c+.04)-.04,c) for c in CUTS]+[(NEW,END)]
for x in o.get("fix","").split(","):   # fix=16.95:17.6 -> what happens at 16.95 in the scene comes with what is said at 17.6
    if x: p,q=map(float,x.split(":")); K.append((vm(q),p))
K.sort(); xs,ys=zip(*K); assert all(q>p for p,q in zip(xs,xs[1:])) and all(q>p for p,q in zip(ys,ys[1:])),K
pm=lambda x:float(np.interp(x,ys,xs)); sl=lambda x:next(((q[1]-p[1])/(q[0]-p[0]) for p,q in zip(K,K[1:]) if p[1]<=x<q[1]),1)
W2=[dict(w,s=round(vm(w["s"]),3),e=round(vm(w["e"]),3)) for w in W["words"]]; json.dump({"dur":NEW,"words":W2},open(E+"/words.json","w"))
sp["head_end"]=round(pm(sp["head_end"]),2); sp["labels"]=[[k,x,round(pm(s),2),round(pm(e),2),h] for k,x,s,e,h in sp.get("labels",[])]
if sp.get("where"): sp["where"]=[[round(pm(s),3),c] for s,c in sp["where"]]
sp["beds"]=[[round(pm(b[0]),3)]+b[1:] for b in sp.get("beds",[])]; S=[]
for e in sp.get("sfx",[]):
    e=list(e); q=pm(e[1])
    if len(e)>3 and "dur" in e[3]: e[3]=dict(e[3],dur=round(max(.1,pm(min(END,e[1]+e[3]["dur"]))-q),2))
    e[1]=round(q,3); S.append(e)
sp["sfx"]=S; json.dump({"new":[round(x,4) for x in xs],"old":list(ys),"cuts":CUTS,"end":NEW},open(E+"/timemap.json","w"))
rest={k:x for k,x in sp.items() if k not in("beds","sfx","labels")}; open(E+"/spec.json","w").write(json.dumps(rest,ensure_ascii=False)[:-1]+',\n"labels": '+json.dumps(sp["labels"])+',\n"beds": '+json.dumps(sp["beds"])+',\n"sfx": [\n'+",\n".join(json.dumps(e) for e in S)+"\n]}\n")
print("new length",NEW); print("speed of the picture per shot:",", ".join(f"{c:g}s x{sl(c+.01):.2f}" for c in [0]+CUTS))
print("word: the picture that belongs to it is early (-) or late (+):",", ".join(f"{w['w']} {pm(w['s'])-vm(w['s']):+.2f}" for w in W["words"] if abs(pm(w["s"])-vm(w["s"]))>.22))
