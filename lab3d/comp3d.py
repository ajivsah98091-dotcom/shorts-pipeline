"""python comp3d.py <episode folder> <frames folder> <out.mp4>
Adds word-synced captions, labels that follow 3D objects, voice and the real sounds of the picture. Reads script.txt, words.json, anchors.json, spec.json, voice.mp3."""
import json,os,sys,re,glob,random,subprocess,difflib
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import look3d
from caps import phrases,german
E,FD,OUT=sys.argv[1:4]; ROOT=os.path.dirname(os.path.abspath(__file__)); K=os.path.join(ROOT,"..","kit"); W,H=1080,1920
A=json.load(open(E+"/anchors.json")); sp=json.load(open(E+"/spec.json")); WIDE=bool(sp.get("wide")); W,H=(1920,1080) if WIDE else (W,H); fps,N,an=A["fps"],A["frames"],A["anchors"]
# spec.json "end_card":{"s":3.5,"y":300,"lines":[["PIXIE KIOSK",110,1],["Alt-Nied 19",84,0]],"photos":["photo1.jpg"]}: the last picture stays s seconds (slow zoom) with paper strips and real photos from the episode folder (only photos we may use)
EC=sp.get("end_card"); RN=N; N+=int(EC["s"]*fps) if EC else 0
# Ajiv, 2026-12-24: "apply this new format on each and every video including the 10 futures"
if not WIDE and not(1<=len(sp.get("head",[]))<=2): sys.exit('QA3D: FAIL spec.json has no paper headline: add "head" (one or two short lines) and "head_end", see "Paper look" in lab3d/GUIDE.md')
if "where" not in sp and not os.path.basename(os.path.abspath(E)).startswith("10k_"): sys.exit('QA3D: FAIL spec.json has no country tags: add "where" [[0,"us"],[12.3,"de"],...], see "Paper look" in lab3d/GUIDE.md')
HI=sp.get("lang")=="hi"   # Hindi voice: spec.json "lang":"hi"
# Language of the captions when it is not the language of the voice. Hindi voice: always English (Ajiv, 2027-01-02). CAPS=de python3 comp3d.py .. = German version of an English video (Instagram and Facebook of US vs Europe):
# captions_de.txt, and in spec.json "head_de":["ZEILE 1","ZEILE 2"] and "labels_de":{"English label":"German label"}
CAPS=os.environ.get("CAPS","") or ("en" if HI and sp.get("captions")!="hi" else "")   # spec.json "captions":"hi" = Hindi captions as before the rule (only long_mm_02)
try: P=phrases(E,CAPS) if CAPS else []; sp=german(sp) if CAPS=="de" else sp
except ValueError as e: sys.exit(f"QA3D: FAIL {e}")
def font(w,s):
    if HI: return ImageFont.truetype(f"{K}/fonts/NotoSansDevanagari-{'Black' if w=='Black' else 'Bold'}.ttf",s)
    p=glob.glob(f"/usr/share/fonts/**/InterDisplay-{w}.otf",recursive=True)+glob.glob(f"/usr/share/fonts/**/Inter-{w}.otf",recursive=True)+["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    return ImageFont.truetype(p[0],s)
# --- captions: the script's own words, on the timing of the recording
n=(lambda x:re.sub(r"[।,.?!…\s]","",x)) if HI else (lambda x:re.sub(r"[^a-z0-9]","",x.lower())); S=open(E+"/script.txt").read().split(); T=json.load(open(E+"/words.json"))["words"]
MATCH=difflib.SequenceMatcher(None,[n(x) for x in S],[n(x["w"]) for x in T],autojunk=False).ratio()
st=[None]*len(S); en=[None]*len(S)
for t,i,j,k,l in difflib.SequenceMatcher(None,[n(x) for x in S],[n(x["w"]) for x in T],autojunk=False).get_opcodes():
    if j==i: continue
    a=T[k]["s"] if k<len(T) else T[-1]["e"]; b=T[l-1]["e"] if l>k else (T[k]["s"] if k<len(T) else T[-1]["e"])
    for q in range(i,j):
        if t=="equal": st[q],en[q]=T[k+q-i]["s"],T[k+q-i]["e"]
        else: st[q]=a+(b-a)*(q-i)/(j-i); en[q]=a+(b-a)*(q-i+1)/(j-i)
# Translated captions (Ajiv, 2027-01-02): the voice stays, the captions are another language, the word being spoken is yellow. captions_en.txt / captions_de.txt, one phrase per line: words of script.txt | translation
if CAPS:
    i=0; S2,st2,en2=[],[],[]
    for k_,eng in P:   # the translated words share the time of their phrase, long words get more of it
        a,b=st[i],en[i+k_-1]; i+=k_; g=[len(x)+2 for x in eng]; q=0
        if len(eng)/max(.01,b-a)>5: print(f"CAPTION FAST {len(eng)/max(.01,b-a):.1f} words a second: {' '.join(eng)}")
        for x,w in zip(eng,g): S2.append(x); st2.append(a+(b-a)*q/sum(g)); q+=w; en2.append(a+(b-a)*q/sum(g))
    S,st,en=S2,st2,en2
ch=[]; cur=[]
for i,x in enumerate(S):
    if cur and (len(cur)>=(8 if WIDE else 4) or len(" ".join(S[c] for c in cur)+" "+x)>(36 if WIDE else 24 if CAPS=="de" else 17)): ch.append(cur); cur=[]
    cur.append(i)
    if x.rstrip('"”')[-1:] in tuple(".?!:,;।"): ch.append(cur); cur=[]
if cur: ch.append(cur)
i=1
while i<len(ch):   # no lonely last word when it still fits on the line before
    a=" ".join(S[c] for c in ch[i-1]); b=" ".join(S[c] for c in ch[i])
    if len(ch[i])==1 and a.rstrip('"”')[-1:] not in tuple(".?!:।") and len(a+" "+b)<=(42 if WIDE else 25 if CAPS=="de" else 22): ch[i-1]+=ch.pop(i)
    else: i+=1
caps=[[st[c[0]]," ".join(S[i] for i in c).rstrip(",;।" if HI and not CAPS else ",;")] for c in ch]
if CAPS!="de": caps=[[a,tx.upper()] for a,tx in caps]   # German: smaller letters and normal spelling (Ajiv, 2027-01-02)
caps=[(a,(caps[i+1][0] if i+1<len(caps) else N/fps),tx) for i,(a,tx) in enumerate(caps)]
caps=[(a,min(b,en[ch[i][-1]]+.55),tx,[st[c] for c in ch[i]]) for i,(a,b,tx) in enumerate(caps)]
hot={n(x) for x in sp.get("hot",[])}
def pop(k): k=max(0,min(1,k)); return 1-(1-k)**3
_c={}
cfont=(lambda s:ImageFont.truetype(f"{K}/fonts/InterDisplay-Black.otf",s)) if CAPS else (lambda s:font("Black",s))   # bundled font: the Devanagari font has no English letters
def capimg(tx,z,on=None):   # on = number of the word being spoken (yellow); None = the old way, yellow key words
    if (tx,z,on) in _c: return _c[tx,z,on]
    s=(56 if WIDE else 76) if CAPS=="de" else 74 if WIDE else 104
    while cfont(s).getlength(tx)>W-110: s-=4
    f=cfont(int(s*z)); wd=int(f.getlength(tx)); im=Image.new("RGBA",(wd+80,230)); x=40
    d=ImageDraw.Draw(im); d.text((x,121),tx,font=f,fill=(0,0,0,220),anchor="lm",stroke_width=8,stroke_fill=(0,0,0,220)); im=im.filter(ImageFilter.GaussianBlur(8)); d=ImageDraw.Draw(im)
    for i_,w_ in enumerate(tx.split(" ")):
        d.text((x,115),w_,font=f,fill=(255,209,64) if (n(w_) in hot if on is None else i_==on) else "white",anchor="lm",stroke_width=5,stroke_fill=(14,18,30)); x+=f.getlength(w_+" ")
    _c[tx,z,on]=im; return im
# --- paper look (2026-12-24, from the older papercraft videos): headline in the first seconds, country tag with flag, labels as paper strips
# spec.json: "head":["LINE ONE","LINE TWO"], "head_end":2.4, "where":[[second,"us"|"de"|"both"|""],...]; "both" = USA tag left and GERMANY tag right, for a side-by-side picture. Yellow labels (last value 1) take the country's colour.
CREAM,GOLD,BLUE=(240,235,224),(246,196,92),(150,176,255); INK=(20,24,38); PC={"us":BLUE,"de":GOLD,"":GOLD,"both":GOLD}; PN={"us":"USA","de":"DEUTSCHLAND" if CAPS=="de" else "GERMANY"}; _p={}
def paper(tx,size,bg,ang,flag=None):
    k=(tx,size,bg,ang,flag)
    if k in _p: return _p[k]
    r=random.Random(tx); f=font("Black",size); fw=int(size*1.12) if flag else 0; w=int(f.getlength(tx)+size*.8+fw+(size*.22 if flag else 0)); h=int(size*1.46); M=34
    im=Image.new("RGBA",(w+2*M,h+2*M)); m=Image.new("L",im.size); top=[(M+x,M+r.uniform(-1.6,1.6)) for x in range(0,w,26)]+[(M+w+r.uniform(-3,3),M)]
    right=[(M+w+r.uniform(-4,4),M+y) for y in range(12,h,12)]; bot=[(M+x,M+h+r.uniform(-1.6,1.6)) for x in range(w,0,-26)]+[(M+r.uniform(-3,3),M+h)]; left=[(M+r.uniform(-4,4),M+y) for y in range(h-12,0,-12)]
    ImageDraw.Draw(m).polygon(top+right+bot+left,fill=255); m=m.filter(ImageFilter.GaussianBlur(.6))
    sh=Image.new("L",im.size); sh.paste(m,(5,9)); im.paste((8,10,20),(0,0),sh.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.55)))
    g=Image.effect_noise(im.size,16).filter(ImageFilter.GaussianBlur(.8)); im.paste(Image.merge("RGB",[g.point(lambda v,c=c:max(0,min(255,int(c+(v-128)*.55)))) for c in bg]),(0,0),m)
    x=M+int(size*.4)
    if flag: q=Image.open(f"{K}/flags/{flag}.png").convert("RGBA").resize((fw,fw),Image.LANCZOS); im.alpha_composite(q,(x,M+(h-fw)//2)); x+=fw+int(size*.22)
    ImageDraw.Draw(im).text((x,M+h/2),tx,font=f,fill=INK,anchor="lm"); _p[k]=im.rotate(ang,Image.BICUBIC,expand=True); return _p[k]
def fit(tx,size,room):
    while font("Black",size).getlength(tx)+size*.8>room: size-=2
    return size
_ph={}
def photo(fn,i,n):
    if fn not in _ph:
        a=Image.open(E+"/"+fn).convert("RGB"); w=int(W*(.80,.50,.42)[min(n,3)-1]); a=a.resize((w,int(w*a.height/a.width)),Image.LANCZOS); b=Image.new("RGBA",(w+36,a.height+36),(250,247,240,255)); b.paste(a,(18,18)); _ph[fn]=b.rotate((-2.5,2,-1.5)[i%3],Image.BICUBIC,expand=True)
    return _ph[fn]
def put(im,q,cx,cy,z=1.0):
    if z<.05: return
    if z<.995: q=q.resize((max(1,int(q.width*z)),max(1,int(q.height*z))),Image.BILINEAR)
    im.paste(q,(int(cx-q.width/2),int(cy-q.height/2)),q)
HEAD=sp.get("head",[]); HE=sp.get("head_end",2.4); WH=sp.get("where",[]); HS=fit(max(HEAD,key=lambda x:font("Black",100).getlength(x)),104 if WIDE else 118,sp.get("head_w",930)) if HEAD else 0
def country(t):
    c,since="",0
    for a,w in WH:
        if a<=t+1e-6: c,since=w,a
    return c,since
def overlay(im,t):
    c,since=country(t)
    if c=="both":
        k=1 if since==0 else pop((t-since)/.22)
        for g,a in(("us",-2.0),("de",2.0)): q=paper(PN[g],60,PC[g],a,g); put(im,q,64+q.width/2-34 if g=="us" else W-64-q.width/2+34,232-(1-k)*150)
    elif c:
        q=paper(PN[c],60,PC[c],-2.0,c); k=1 if since==0 else pop((t-since)/.22); put(im,q,64+q.width/2-34,232-(1-k)*150)
    if HEAD and t<HE+.3:
        o=max(0,(t-HE)/.3)**2
        for i,l in enumerate(HEAD): q=paper(l,HS,CREAM if i==0 else GOLD,(-1.6,1.2)[i%2]); put(im,q,sp.get("head_x",W/2)+(-1 if i==0 else 1)*o*(1600 if WIDE else 1150),sp.get("head_y",130 if WIDE else 384)+i*HS*1.28)
lf=font("Bold",42); CY=sp.get("caption_y",950 if WIDE else 1430); CYA=sp.get("caption_y_at",[])   # [[from s, to s, y],...]: captions elsewhere for a moment, e.g. when they would hide a speaking mouth
ONLY=[int(x) for x in os.environ.get("STILLS","").split(",") if x]   # STILLS=1,40,90 python comp3d.py ep frames outfolder  -> only these pictures
ff=None if ONLY else subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-vf","unsharp=5:5:0.5","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
miss=[f for f in ONLY or range(1,RN+1) if f<=RN and not os.path.exists(f"{FD}/f_{f:04d}.jpg")]
assert len(miss)==0,("missing frames",miss[:20])
for f in ONLY or range(1,N+1):
    t=(f-1)/fps; im=Image.open(f"{FD}/f_{min(f,RN):04d}.jpg").convert("RGB").resize((W,H),Image.LANCZOS)
    if f>RN:
        u=(f-RN)/max(1,N-RN); z=1+.05*(1-(1-u)**2); bw,bh=W/z,H/z; im=im.resize((W,H),Image.BICUBIC,box=((W-bw)/2,(H-bh)*.75,(W+bw)/2,(H-bh)*.75+bh))
    im=im; im=look3d.grade(im,sp.get("look")); d=ImageDraw.Draw(im,"RGBA"); used=[]
    for k,tx,a,b,h in sp.get("labels",[]):
        if a<=t<b:
            p=pop((t-a)/.25)*pop((b-t)/.18); x,y,z=an[k][f-1]
            if z<0: continue
            q=paper(tx,sp.get("label_size",58 if HI else 40),PC[country(t)[0]] if h else CREAM,(1.6,-1.4)[len(tx)%2]); x=max(50+q.width/2,min(W-120-q.width/2,x*W+q.width/2-34)); y=max(70 if WIDE else 300,min(CY-(110 if WIDE else 170),y*H+sp.get("label_dy",{}).get(k,0)))
            for u in ([] if country(t)[0]=="both" else used):   # side by side: the two labels stand next to each other
                if abs(u-y)<92: y=u+92
            used.append(y); put(im,q,x,y,p)
    overlay(im,t)
    if f>RN:
        e=t-RN/fps; y=EC.get("y",300)
        for i,ph in enumerate(EC.get("photos",[])):   # real photos as paper prints, next to each other in the lower half
            q=photo(ph,i,len(EC["photos"])); k=pop((e-.5-.25*i)/.3)
            if k>0: put(im,q,W*(i+1)/(len(EC["photos"])+1) if len(EC["photos"])<3 else W*(.24+.26*i),EC.get("photo_y",1250)+(-30,40)[i%2],k)
        for i,(tx,z,h) in enumerate(EC["lines"]):
            k=pop((e-.05-.16*i)/.25); q=paper(tx,z,GOLD if h else CREAM,(-1.2,1.0)[i%2]); y+=z*.73
            if k>0: put(im,q,W/2,y,k)
            y+=z*.73+14
    for a,b,tx,ws in caps:
        if a<=t<b:
            z=[.88,.97,1.0][min(2,int((t-a)*fps))]; q=capimg(tx,z,max(0,sum(x<=t+1e-6 for x in ws)-1) if CAPS else None); im.paste(q,((W-q.width)//2,next((y for u,v,y in CYA if u<=a<v),CY)-115),q)
    if ONLY: im.save(f"{OUT}/c_{f:04d}.jpg",quality=90); continue
    ff.stdin.write(im.tobytes())
if ONLY: sys.exit(0)
ff.stdin.close(); assert ff.wait()==0
# --- sound: the voice and the real sounds of the picture, no music (Ajiv, 2026-12-26). See sound3d.py
import sound3d
dur=N/fps; EV,GAPS=sound3d.mix(E,dur,"sound.wav",[[x[0],x[1],x[2]*sp.get("snd_gain",{}).get(x[0],1),*x[3:]] for x in A.get("sounds",[])])   # spec.json "snd_gain":{"step_stone":2} = this sound louder everywhere, without a new render
subprocess.check_call(["ffmpeg","-y","-v","error","-i","v.mp4","-i","sound.wav","-map","0:v","-map","1:a","-t",f"{dur:.2f}","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT])
sound3d.sheet(E,EV,OUT,dur,"sound.jpg")
# --- checks
info=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration,size:stream=codec_type,width,height","-of","json",OUT]))
D=float(info["format"]["duration"]); v=float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",E+"/voice.mp3"]))
vs=[s for s in info["streams"] if s["codec_type"]=="video"][0]; ok=vs["width"]==W and vs["height"]==H and len(info["streams"])==2 and D>=en[-1]+.1 and 20<D<60 and MATCH>.7   # below .7 the word timing belongs to another recording
print("QA3D:","PASS" if ok else "FAIL",f"video {D:.1f}s voice {v:.1f}s last word {en[-1]:.1f}s size {int(info['format']['size'])//1000000} MB captions {len(caps)} words matched {MATCH:.2f}"); sys.exit(0 if ok else 1)
