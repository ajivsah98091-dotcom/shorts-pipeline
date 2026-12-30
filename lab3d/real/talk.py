"""Realistic people who speak: mouth shapes from the MakeHuman packs visemes02 + faceunits01 (CC0), driven by words.json. exec after base.py.
b = body mesh of human(). T=talker(b); T.say(words,t0) ; T.blink() ; T.face(t,{"browInnerUp":.4}) . Works for English, German, Hindi (Devanagari)."""
import json,re,glob,os,random,math,subprocess
FP="/tmp/real/packs/face"
def _get():
    if os.path.isdir(FP): return
    os.makedirs(FP); 
    for n in("visemes02","faceunits01"):
        for h in("files","files1"):
            if subprocess.run(["curl","-sfL","-m","60",f"https://{h}.makehumancommunity.org/functional/{n}.zip","-o",f"/tmp/{n}.zip"]).returncode==0: subprocess.run(["unzip","-qo",f"/tmp/{n}.zip","-d",f"{FP}/{n}"]); break
        else: print("no pack",n)
VIS=dict(sil="sil",PP="pbm",FF="fv",TH="",DD="td",kk="kgc",CH="j",SS="sz",nn="n",RR="r",aa="a",E="e",I="iy",O="o",U="uw")
def text2vis(w):
    """letters -> list of (mouth shape, weight in time)"""
    w=w.lower(); o=[]; i=0
    D={"प":"PP","फ":"PP","ब":"PP","भ":"PP","म":"PP","व":"FF","त":"DD","थ":"DD","द":"DD","ध":"DD","ट":"DD","ठ":"DD","ड":"DD","ढ":"DD","क":"kk","ख":"kk","ग":"kk","घ":"kk","ह":"aa","च":"CH","छ":"CH","ज":"CH","झ":"CH","श":"CH","ष":"CH","स":"SS","न":"nn","ण":"nn","ल":"nn","र":"RR","य":"I","अ":"aa","आ":"aa","ा":"aa","इ":"I","ई":"I","ि":"I","ी":"I","उ":"U","ऊ":"U","ु":"U","ू":"U","ए":"E","ऐ":"E","े":"E","ै":"E","ओ":"O","औ":"O","ो":"O","ौ":"O"}
    if re.search(r"[\u0900-\u097f]",w):
        for k,c in enumerate(w):
            if c not in D: continue
            o.append((D[c],.7 if c in "ािीुूेैोौआईऊएओ" or c in "अइउऐऔ" else .45))
            if "क"<=c<="ह" and (k+1>=len(w) or not("\u093e"<=w[k+1]<="\u094d")) and k+1<len(w): o.append(("aa",.35))
        return o or [("aa",1)]
    for pat,v,d in (): pass
    R=[("sch","CH",.5),("tion","CH",.6),("igh","aa",.7),("ough","O",.7),("ou","aa",.6),("ow","O",.6),("oo","U",.7),("ee","I",.7),("ea","I",.6),("ai","E",.6),("ay","E",.6),("ei","aa",.6),("eu","O",.6),("th","TH",.4),("sh","CH",.45),("ch","CH",.45),("ph","FF",.4),("wh","U",.35),("qu","U",.4),("ck","kk",.35),("ng","nn",.4)]
    L=dict(p="PP",b="PP",m="PP",f="FF",v="FF",w="U",t="DD",d="DD",k="kk",g="kk",c="kk",q="kk",x="kk",j="CH",s="SS",z="SS",n="nn",l="nn",r="RR",a="aa",e="E",i="I",o="O",u="U",y="I",h="aa"); L.update({"ä":"E","ö":"O","ü":"U","ß":"SS"})
    w=re.sub(r"[^a-zäöüß]","",w)
    if len(w)>3 and w.endswith("e"): w=w[:-1]
    while i<len(w):
        for p,v,d in R:
            if w.startswith(p,i): o.append((v,d)); i+=len(p); break
        else: v=L[w[i]]; o.append((v,.65 if w[i] in "aeiouyäöü" else .38)); i+=1
    return o or [("aa",1)]
class talker:
    def __init__(s,b,fps=24):
        _get(); s.b=b; s.fps=fps; s.K={}; ts=sorted(glob.glob(FP+"/**/*.target*",recursive=True)); print("FACE TARGETS",[os.path.basename(x).split(".")[0] for x in ts])
        for p in ts:
            n=os.path.basename(p).split(".")[0]
            try: TargetService.load_target(b,p,weight=0,name=n); k=b.data.shape_keys.key_blocks.get(n); s.K[n]=k
            except Exception as e: print("target failed",n,e)
        s.low={re.sub(r"[^a-z]","",k.lower()).replace("viseme",""):k for k in s.K}
    def key(s,n):
        q=re.sub(r"[^a-z]","",n.lower()); k=s.low.get(q) or next((v for a,v in s.low.items() if a.endswith(q)),None); return s.K.get(k) if k else None
    def put(s,n,t,v):
        k=s.key(n)
        if k: k.value=v; k.keyframe_insert("value",frame=1+t*s.fps)
        return bool(k)
    def say(s,words,t0=0,amp=.85):
        ev=[]
        for w in words:
            V=text2vis(w["w"]); tot=sum(d for _,d in V); t=w["s"]-t0; k=(min(w["e"],w["s"]+.62)-w["s"])/tot
            for v,d in V: ev.append((v,t,t+d*k)); t+=d*k
        mis={v for v,_,_ in ev if not s.key(v)}; print("MOUTH",len(ev),"shapes, missing:",mis); used={v for v,_,_ in ev}
        for v in used:      # every shape: soft in, hold, soft out; neighbours overlap a little
            P={0:0.0}
            for x,a,b in ev:
                if x!=v or b<0: continue
                m=(a+b)/2; g=amp*({"PP":1.05,"FF":.9,"aa":.80,"O":.85,"U":.85,"E":.75,"I":.70}.get(v,.55)); a0=max(0,a-.055)
                for t,y in((a0,0),(m,g),(b+.055,0)):
                    q=round(t*s.fps); P[q]=max(P.get(q,0),y)
            k=s.key(v)
            if k:
                for q in sorted(P): k.value=P[q]; k.keyframe_insert("value",frame=1+q)
        return ev
    def blink(s,end,seed=1):
        r=random.Random(seed); t=r.uniform(.6,1.4)
        while t<end:
            for n in("eyeBlinkLeft","eyeBlinkRight"): [s.put(n,t+d,v) for d,v in((-.08,0),(0,1),(.05,1),(.17,0))]
            t+=r.uniform(1.8,3.6)
    def face(s,t,D,d=.25):
        for n,v in D.items():
            k=s.key(n)
            if k: k.keyframe_insert("value",frame=1+t*s.fps); k.value=v; k.keyframe_insert("value",frame=1+(t+d)*s.fps)
