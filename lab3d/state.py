#!/usr/bin/env python3
"""Keeps the queue line of the current story up to date and saves safely. One line per story in lab3d/queue.md:
  NN STAGE run=.. slot=YYYY-MM-DD job=.. upload=.. post=.. ep=.. start=.. seen=.. title="..."
Stages: open > BUILDING > RENDERING > RENDERED > DRAFTED > PUBLISHING > SCHEDULED | UNKNOWN (result unclear) | HELD | FAILED | STOPPED | POSTED
  state.py next <run>                 what this run must do: NEW, RESUME, BUSY or NONE (NEW and RESUME claim the story)
  state.py check NN <run>             exit 0 only if the story still belongs to this run (use before render, draft, publish)
  state.py slot NN <run>              keeps the slot, or moves it to the next free 18:30 if it has passed or is taken; prints it
  state.py ep                         next free episode number
  state.py set NN <run> STAGE k=v ..  new stage + details, committed and pushed at once
  state.py save "message" path ..     commits only these paths (plus queue and logs) and pushes
  state.py meta                       videos that still need their Instagram + Facebook post (until 2027-01-23)
  state.py meta NN <metricool id>     remembers that post; refuses a second one
  state.py done NN <run> k=v ..       SCHEDULED + one row with the production numbers in kit/video_log.csv + run log"""
# CH=mm python3 lab3d/state.py ..     the same for mythical_Minds: lab3d/queue_mm.md, slots Tuesday, Thursday, Saturday 15:00 Berlin (19:30 in India), post = the Metricool id
# CH=10kf python3 lab3d/state.py ..   the same for 10,000 Futures: lab3d/queue_10kf.md, one slot a day 18:30 from 2026-12-27, from 2027-01-04 only Monday, Wednesday, Friday, post = the Metricool id
import csv,datetime as D,glob,io,os,re,shlex,subprocess,sys
from zoneinfo import ZoneInfo
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); K10=os.environ.get("CH")=="10kf"; MM=os.environ.get("CH")=="mm"; HM="15:00" if MM else "18:30"; Q="lab3d/queue_mm.md" if MM else "lab3d/queue_10kf.md" if K10 else "lab3d/queue.md"; TZ=ZoneInfo("Europe/Berlin")
LEDGER="kit/mm_ledger.md" if MM else "kit/topic_ledger.md" if K10 else "kit/usvseu_ledger.md"; NAME="MM 3D" if MM else "10K 3D" if K10 else "3D"; DAYS=(1,3,5) if MM else range(7); LAST="2027-01-23" if MM else "2027-01-22" if K10 else "9999"
LOGS=[Q,"lab3d/GUIDE_MM.md" if MM else "lab3d/GUIDE_10KF.md" if K10 else "lab3d/GUIDE.md",LEDGER,"kit/video_log.csv","kit/builder_runlog.md"]
OPEN_STAGES=("BUILDING","RENDERING","RENDERED","DRAFTED","PUBLISHING","UNKNOWN"); FIXED={"09":"2027-01-14"} if MM else {} if K10 else {"06":"2027-02-01"}
now=lambda:D.datetime.now(TZ) if not os.environ.get("NOW") else D.datetime.fromisoformat(os.environ["NOW"]).replace(tzinfo=TZ)
def git(*a,ok=False):
    r=subprocess.run(["git",*a],capture_output=True,text=True,env={**os.environ,"GIT_EDITOR":"true"})
    if r.returncode and not ok: sys.exit(f"git {a[0]} failed: {(r.stderr or r.stdout).strip()[-400:]}")
    return r
def parse(l):
    if not re.match(r"\d\d \S",l): return None
    p=shlex.split(l); return p[0],p[1],dict(x.split("=",1) for x in p[2:] if "=" in x)
def fmt(n,s,k): return " ".join([n,s]+[f'{a}="{b}"' if re.search(r"[^\w.:#/+-]",b) else f"{a}={b}" for a,b in k.items() if b!=""])
def load(): return open(Q).read().split("\n")
def rows(): return [r for r in map(parse,load()) if r]
def find(n):
    for r in rows():
        if r[0]==n: return r
    sys.exit(f"story {n} is not in the queue")
def write(n,s,k):
    old=load(); new=[fmt(n,s,k) if (r:=parse(l)) and r[0]==n else l for l in old]
    assert len(new)==len(old)>(3 if MM else 9 if K10 else 30) and sum(x!=y for x,y in zip(old,new))<=1,"queue would be damaged, nothing written"
    open(Q+".tmp","w").write("\n".join(new)); os.replace(Q+".tmp",Q)
def push(msg,paths,line=None):
    """commit only these paths; on a clash take the newest version, put our own queue line back in, try again"""
    git("add","--",*[p for p in paths if os.path.exists(p)])
    if git("diff","--cached","--quiet",ok=True).returncode==0: return
    big=[p for p in git("diff","--cached","--name-only").stdout.split("\n") if p and os.path.exists(p) and (os.path.getsize(p)>8_000_000 or re.search(r"\.(mp4|mov|blend1?|key|env|zip)$",p))]
    if big: git("reset","-q"); sys.exit(f"not saved, these files do not belong in the public project: {big}")
    git("commit","-qm",msg)
    for i in range(4):
        r=git("pull","-q","--rebase","--autostash","origin","main",ok=True)
        if r.returncode:
            bad=git("diff","--name-only","--diff-filter=U").stdout.split()
            if bad==[Q] and line: git("checkout","--ours","--",Q); write(*line); git("add",Q); r=git("rebase","--continue",ok=True)
            if r.returncode or bad!=[Q]:
                git("rebase","--abort",ok=True); sys.exit(f"SAVE CLASH in {bad}: nothing is lost, the commit is local. Run git pull, redo that small change, save again.")
        if git("push","-q","origin","HEAD:main",ok=True).returncode==0: return
    sys.exit("PUSH FAILED four times: the commit is only local. Do not go on to publishing.")
def owner(n,run):
    git("pull","-q","--rebase","--autostash","origin","main",ok=True); r=find(n)
    if r[2].get("run")!=run: sys.exit(f"NOT YOURS: story {n} belongs to run {r[2].get('run')}. Stop this run, change nothing.")
    return r
def taken(but=None): return {r[2]["slot"] for r in rows() if "slot" in r[2] and r[0]!=but and r[1] not in ("FAILED","STOPPED","open")}
def free(first,but=None,days=3):
    for i in range(days+1):
        d=(first+D.timedelta(i)).isoformat()
        if d<=LAST and (first+D.timedelta(i)).weekday() in ((0,2,4) if K10 and d>="2027-01-04" else DAYS) and d not in taken(but) and D.datetime.fromisoformat(d+"T"+HM).replace(tzinfo=TZ)>now()+D.timedelta(minutes=30): return d
def stamp(k): k["seen"]=now().strftime("%Y-%m-%dT%H:%M"); return k
def main(a):
    c=a[0]
    if c=="ep":
        t="\n".join(l for l in open(LEDGER) if "NOT POSTED" not in l); print(max([int(x) for x in re.findall(r"MM #(\d+)" if MM else r"10KF #(\d+)" if K10 else r"^- EP(\d+)",t,re.M)]+[int(r[2]["ep"]) for r in rows() if r[2].get("ep","").isdigit()])+1); return
    if c=="save": push(a[1],a[2:]+LOGS); print("saved"); return
    if c=="meta":
        if K10 or MM: sys.exit("meta is only for US vs Europe")
        git("pull","-q","--rebase","--autostash","origin","main",ok=True)
        if len(a)==3:
            n,s,k=find(a[1])
            if s!="SCHEDULED": sys.exit(f"story {n} is {s}: only a video that is scheduled on YouTube gets a Metricool post")
            if k.get("meta",a[2])!=a[2]: sys.exit(f"story {n} already has Metricool post {k['meta']}: never a second one")
            k["meta"]=a[2]; write(n,s,k); push(f"{NAME} {n}: Instagram + Facebook",[Q],(n,s,k)); print(fmt(n,s,k)); return
        due=[(k["slot"],n,k) for n,s,k in rows() if s=="SCHEDULED" and "meta" not in k and "2026-12-24"<=k["slot"]<="2027-01-23" and D.datetime.fromisoformat(k["slot"]+"T"+HM).replace(tzinfo=TZ)>now()+D.timedelta(minutes=15)]
        for d,n,k in sorted(due): print(f"DUE {n} slot={d}T18:30 instagram=TRIAL_REEL (GUIDE.md, TRIAL REELS; facebook stays REEL) job={k.get('job')} file={'final_de.mp4 (German)' if k['slot']>='2027-01-04' else 'final.mp4'} folder={(glob.glob(f'lab3d/ep/{n}_*') or ['?'])[0]} title={k.get('title')}")
        if not due: print("NOTHING DUE")
        return
    if c=="next":
        run=a[1]; git("pull","-q","--rebase","--autostash","origin","main",ok=True)
        for n,s,k in rows():
            if s in OPEN_STAGES:
                age=(now()-D.datetime.fromisoformat(k.get("seen","2026-01-01T00:00")).replace(tzinfo=TZ)).total_seconds()/3600
                if age<3 and k.get("run")!=run: print(f"BUSY: story {n} is {s}, touched {age:.1f} h ago by run {k.get('run')}. Stop."); return
                k["run"]=run; stamp(k); write(n,s,k); push(f"{NAME} {n}: resumed by {run}",[Q],(n,s,k)); print("RESUME",fmt(n,s,k)); return
        slot=free((now()+D.timedelta(1)).date(),days=2)
        if not slot: print("NONE: every slot of the next 3 days is taken or there is no posting day"+(" (last one: 2027-01-22)" if K10 else "")); return
        for n,s,k in rows():
            if s=="open" and FIXED.get(n,slot)==slot:
                k={"run":run,"slot":slot,"start":now().strftime("%Y-%m-%dT%H:%M")}; stamp(k); write(n,"BUILDING",k); push(f"{NAME} {n}: building for {slot}",[Q],(n,"BUILDING",k)); print("NEW",fmt(n,"BUILDING",k)); return
        print("NONE: no open story left"); return
    n,run=a[1],a[2]; _,s,k=owner(n,run)
    if c=="check": print("yours:",fmt(n,s,k)); return
    if c=="slot":
        t=D.datetime.fromisoformat(k["slot"]+"T"+HM).replace(tzinfo=TZ)
        if t<now()+D.timedelta(minutes=30) or k["slot"] in taken(n):
            new=free(now().date(),n,7) or sys.exit("no free slot in the next 6 days"); print("slot moved from",k["slot"]); k["slot"]=new; stamp(k); write(n,s,k); push(f"{NAME} {n}: slot {new}",[Q],(n,s,k))
        print(k["slot"]+"T"+HM+":00"+now().replace(year=int(k["slot"][:4]),month=int(k["slot"][5:7]),day=int(k["slot"][8:])).strftime("%z")[:3]+":00"); return
    new=dict(x.split("=",1) for x in a[3:] if "=" in x)
    if c=="set":
        st=a[3]; assert st in OPEN_STAGES+("HELD","FAILED","STOPPED","POSTED"),"unknown stage"
        if "post" in k and "post" in new and new["post"]!=k["post"]: sys.exit(f"story {n} already has post {k['post']}: use that one, never a second draft")
        if st=="RENDERING" and run>="2026-12-31T06":   # hook gate (Ajiv, 2026-12-30), rule: kit/HOOK_STORY.md
            E=glob.glob(f"lab3d/ep/{'mm_' if MM else '10k_' if K10 else ''}{n}_*/")
            if not E: sys.exit(f"story {n} has no folder in lab3d/ep yet")
            if any(subprocess.run([sys.executable,"kit/hook_gate.py",e]).returncode for e in E if not e.endswith("_en/")): sys.exit("NOT RENDERING: the hook card did not pass, stage unchanged. Rule: kit/HOOK_STORY.md")
            if not MM and any(subprocess.run([sys.executable,"kit/fit_gate.py",e]).returncode for e in E if not e.endswith("_en/")): sys.exit("NOT RENDERING: decide about map and speaking person first (spec.json \"fit\"), stage unchanged. Rule: lab3d/GUIDE.md, section MAP AND SPEAKING PERSON")
        if st=="RENDERING" and not K10 and run>="2027-01-03":   # translated captions (Ajiv, 2027-01-02): mythical_Minds English, US vs Europe also a German version for Instagram and Facebook
            E=glob.glob(f"lab3d/ep/{'mm_' if MM else ''}{n}_*/")
            if not E or any(subprocess.run([sys.executable,"lab3d/caps.py",e]).returncode for e in E if not e.endswith("_en/")): sys.exit("NOT RENDERING: translated captions are missing or wrong, stage unchanged. Rule: lab3d/GUIDE.md, section TRANSLATED CAPTIONS")
        k.update(new); stamp(k); write(n,st,k); push(f"{NAME} {n}: {st}",[Q],(n,st,k)); print(fmt(n,st,k)); return
    if c=="done":
        k.update({x:y for x,y in new.items() if x in("title","url","ep","post")}); mins=int((now()-D.datetime.fromisoformat(k["start"]).replace(tzinfo=TZ)).total_seconds()/60) if "start" in k else ""
        for x in("run","seen","upload","start"): k.pop(x,None)
        write(n,"SCHEDULED",k); note="; ".join([f"slot={k['slot']} {HM}",f"job={k.get('job','')}",f"post={k.get('post','')}",f"minutes={mins}"]+[f"{x}={y}" for x,y in new.items() if x not in("title","url","ep","post")])
        b=io.StringIO(); csv.writer(b,lineterminator="\n").writerow([k["slot"],"mm" if MM else "10kf" if K10 else "usvseu",k.get("ep",""),k.get("title",""),"3d_story","","","","","","",note])
        if f"post={k.get('post','-')}" not in open("kit/video_log.csv").read(): open("kit/video_log.csv","a").write(b.getvalue()); open("kit/builder_runlog.md","a").write(f"{D.datetime.now(D.timezone.utc):%Y-%m-%dT%H:%MZ} {NAME if K10 or MM else '3D daily'}: scheduled #{k.get('ep','')} for {k['slot']} {HM} ({note})\n")
        push(f"{NAME} {n}: scheduled #{k.get('ep','')} for {k['slot']}",LOGS,(n,"SCHEDULED",k)); print(fmt(n,"SCHEDULED",k)); return
    sys.exit(__doc__)
main(sys.argv[1:] or sys.exit(__doc__))
