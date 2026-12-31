"""sfx_find.py <list.txt>     NEW REAL SOUNDS for the library, free, on the GitHub runner (Ajiv, 2026-12-31: use Openverse, Clipwing/skills and Leonxlnx/earshot for sound effects).
One line per sound:   name | hit or run | search words | what it must sound like (one plain English sentence)
   train_pass | hit | train passing by | a train passing by on rails
1. Openverse (WordPress, Freesound and others): recordings with licence CC0 only   2. earshot listens to every candidate, compares it with the sentence and checks that it is a real recording
3. the best one is cut, saved in lab3d/sounds and entered in lab3d/sounds/extra.json with author, link and licence: from then on it is a normal name in sound3d.py   4. nothing fits: earshot makes the sound itself (marked "made")
Job:  bash ~/kit/sfx_job.sh <list.txt>     Look at the table in the log. At most 8 names per job get a search; the others are made by earshot for now ("made"). Start the same list again on another day: only names without a recording are searched."""
import json,os,re,subprocess,sys,time,urllib.parse,urllib.request
import numpy as np
from earshot import api
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),"sounds")+"/"; X=D+"extra.json"; DB=json.load(open(X)) if os.path.exists(X) else {}; SR=44100; UA={"User-Agent":"shorts-pipeline (github.com/ajivsah98091-dotcom/shorts-pipeline), few requests a day"}; W="/tmp/sfx/"; os.makedirs(W,exist_ok=True)
GOOD=2.0; MAX=8; asked=0; blocked=False      # Openverse without an account allows only few searches: 8 per job, and at the first "too many requests" we stop asking. Never go around this limit with more machines or jobs at the same time
def get(u,n=3):
    for i in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=45).read()
        except Exception as e:
            err=e
            if "429" in str(e):
                global blocked; h=getattr(e,"headers",{}) or {}; print("   LIMIT reached, retry after:",h.get("Retry-After"),{k:v for k,v in h.items() if "ratelimit" in k.lower()})
                if "api.openverse.org" in u: blocked=True
                return None
            time.sleep(5*(i+1))
    print("   no answer:",str(err)[:90],u[:90]); return None
def search(q,kind):
    global asked
    if blocked or asked>=MAX: return []
    asked+=1
    b=get("https://api.openverse.org/v1/audio/?"+urllib.parse.urlencode(dict(q=q,license="cc0",page_size=20,mature="false"))); R=json.loads(b)["results"] if b else []; lo,hi=(150,20000) if kind=="hit" else (5000,240000); R=[r for r in R if r.get("license")=="cc0" and lo<=(r.get("duration") or 0)<=hi and r.get("url")]; w=set(q.lower().split()); R.sort(key=lambda r:-len(w&set(re.findall("[a-z]+",(r.get("title") or "").lower())))); return R[:6]
def pcm(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(np.float64)
def cut(x,kind):
    """hit: from just before the first loud moment until it has died away, at most 4 s; run: the 14 s with the most even loudness"""
    k=int(.02*SR)
    if len(x)<4*k: return None
    e=np.array([np.sqrt(np.mean(x[i:i+k]**2)) for i in range(0,len(x)-k,k)])+1e-7; pk=e.max()
    if pk<1e-3: return None
    if kind=="hit":
        a=max(0,int(np.argmax(e>.12*pk))-2); b=len(e); q=0
        for i in range(a+5,len(e)):
            q=q+1 if e[i]<.03*pk else 0
            if q>=18: b=i-10; break
        x=x[a*k:min(b*k,a*k+4*SR)]; f=min(len(x)//4,int(.12*SR)); x=x.copy(); x[-f:]*=np.linspace(1,0,f)
    else:
        n=int(14/.02)
        if len(e)>n: v=[np.std(np.log(e[i:i+n])) for i in range(0,len(e)-n,25)]; i=int(np.argmin(v))*25; x=x[i*k:(i+n)*k]
    return x/np.abs(x).max()*.9
def write(x,f): subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-",*(["-c:a","libmp3lame","-q:a","3"] if f.endswith("mp3") else []),f],input=x.astype(np.float32).tobytes(),check=True)
def judge(f,desc):
    m=api.match(f,desc); z=float(m.get("z",m["matches"][0]["z"] if "matches" in m else 0)); 
    try: p=float(api.realness(f)["p_real"])
    except Exception as e: p=.5; print("   realness:",str(e)[:80])
    return z,p
T=[]
for l in open(sys.argv[1]):
    if not l.strip() or l[0]=="#": continue
    name,kind,q,desc=[x.strip() for x in l.split("|")]; assert kind in("hit","run") and re.fullmatch("[a-z_0-9]+",name),l; print("==",name,"-",desc,flush=True); C=[]
    if DB.get(name,{}).get("source")=="recording": T.append((name,"HAVE IT",DB[name]["fit"],1,DB[name]["title"])); continue
    for i,r in enumerate(search(q,kind)):
        b=get(r["url"],2); time.sleep(1)
        if not b or len(b)<2000: continue
        f=f"{W}{name}_{i}"; open(f+".src","wb").write(b); x=cut(pcm(f+".src"),kind)
        if x is None or len(x)<.08*SR: continue
        write(x,f+".wav"); z,p=judge(f+".wav",desc); C.append((z if p>.35 else z-3,z,p,x,r)); print(f"   z {z:+.1f} real {p:.2f} {len(x)/SR:4.1f} s  {(r.get('title') or '')[:60]}",flush=True)
    time.sleep(6 if asked<MAX and not blocked else 0); C.sort(key=lambda c:-c[0])
    if C and C[0][0]>=GOOD:
        s,z,p,x,r=C[0]; f=f"ov_{name}"; write(x,D+f+".mp3"); DB[name]=dict(kind=kind,files=f,source="recording",title=r.get("title"),by=r.get("creator"),link=r.get("foreign_landing_url"),licence="CC0",fit=round(z,1),about=desc); T.append((name,"RECORDING",z,p,r.get("title")))
    else:
        f=f"es_{name}"; m=api.make(desc,out=W+f+".wav",**({"dur":12} if kind=="run" else {})); fs=[a for a in os.listdir(W) if a.startswith(f) and a.endswith(".wav")]; x=pcm(W+fs[0]) if fs else None
        if x is None: T.append((name,"NOTHING",0,0,"")); continue
        z,p=judge(W+fs[0],desc)
        if z<GOOD: T.append((name,"NOTHING",z,p,"best recording z %+.1f"%(C[0][1] if C else -9))); continue
        write(x/np.abs(x).max()*.9,D+f+".mp3"); DB[name]=dict(kind=kind,files=f,source="made",title="earshot",by="earshot (MIT)",link="https://github.com/Leonxlnx/earshot",licence="own",fit=round(z,1),about=desc); T.append((name,"MADE",z,p,"earshot"))
    json.dump(DB,open(X,"w"),indent=1,ensure_ascii=False,sort_keys=True)
print("\nNEW SOUNDS"); [print(f"{n:16s} {a:10s} fit {z:+.1f} real {p:.2f}  {t}") for n,a,z,p,t in T]
