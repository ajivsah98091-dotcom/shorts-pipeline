"""python comp3d.py <episode folder> <frames folder> <out.mp4>
Adds word-synced captions, labels that follow 3D objects, voice, music and sounds. Reads script.txt, words.json, anchors.json, spec.json, voice.mp3."""
import json,os,sys,re,glob,subprocess,difflib
from PIL import Image,ImageDraw,ImageFont,ImageFilter
E,FD,OUT=sys.argv[1:4]; ROOT=os.path.dirname(os.path.abspath(__file__)); K=os.path.join(ROOT,"..","kit"); W,H=1080,1920
A=json.load(open(E+"/anchors.json")); sp=json.load(open(E+"/spec.json")); fps,N,an=A["fps"],A["frames"],A["anchors"]
def font(w,s):
    p=glob.glob(f"/usr/share/fonts/**/InterDisplay-{w}.otf",recursive=True)+glob.glob(f"/usr/share/fonts/**/Inter-{w}.otf",recursive=True)+["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    return ImageFont.truetype(p[0],s)
# --- captions: the script's own words, on the timing of the recording
n=lambda x:re.sub(r"[^a-z0-9]","",x.lower()); S=open(E+"/script.txt").read().split(); T=json.load(open(E+"/words.json"))["words"]
MATCH=difflib.SequenceMatcher(None,[n(x) for x in S],[n(x["w"]) for x in T],autojunk=False).ratio()
st=[None]*len(S); en=[None]*len(S)
for t,i,j,k,l in difflib.SequenceMatcher(None,[n(x) for x in S],[n(x["w"]) for x in T],autojunk=False).get_opcodes():
    if j==i: continue
    a=T[k]["s"] if k<len(T) else T[-1]["e"]; b=T[l-1]["e"] if l>k else (T[k]["s"] if k<len(T) else T[-1]["e"])
    for q in range(i,j):
        if t=="equal": st[q],en[q]=T[k+q-i]["s"],T[k+q-i]["e"]
        else: st[q]=a+(b-a)*(q-i)/(j-i); en[q]=a+(b-a)*(q-i+1)/(j-i)
ch=[]; cur=[]
for i,x in enumerate(S):
    if cur and (len(cur)>=4 or len(" ".join(S[c] for c in cur)+" "+x)>17): ch.append(cur); cur=[]
    cur.append(i)
    if x[-1] in ".?!:,;": ch.append(cur); cur=[]
if cur: ch.append(cur)
i=1
while i<len(ch):   # no lonely last word when it still fits on the line before
    a=" ".join(S[c] for c in ch[i-1]); b=" ".join(S[c] for c in ch[i])
    if len(ch[i])==1 and a[-1] not in ".?!:" and len(a+" "+b)<=22: ch[i-1]+=ch.pop(i)
    else: i+=1
caps=[[st[c[0]]," ".join(S[i] for i in c).upper().rstrip(",;")] for c in ch]
caps=[(a,(caps[i+1][0] if i+1<len(caps) else N/fps),tx) for i,(a,tx) in enumerate(caps)]
caps=[(a,min(b,en[ch[i][-1]]+.55),tx) for i,(a,b,tx) in enumerate(caps)]
hot={n(x) for x in sp.get("hot",[])}
def pop(k): k=max(0,min(1,k)); return 1-(1-k)**3
_c={}
def capimg(tx,z):
    if (tx,z) in _c: return _c[tx,z]
    s=104
    while font("Black",s).getlength(tx)>W-110: s-=4
    f=font("Black",int(s*z)); wd=int(f.getlength(tx)); im=Image.new("RGBA",(wd+80,230)); x=40
    d=ImageDraw.Draw(im); d.text((x,121),tx,font=f,fill=(0,0,0,220),anchor="lm",stroke_width=8,stroke_fill=(0,0,0,220)); im=im.filter(ImageFilter.GaussianBlur(8)); d=ImageDraw.Draw(im)
    for w_ in tx.split(" "):
        d.text((x,115),w_,font=f,fill=(255,209,64) if n(w_) in hot else "white",anchor="lm",stroke_width=5,stroke_fill=(14,18,30)); x+=f.getlength(w_+" ")
    _c[tx,z]=im; return im
lf=font("Bold",42); CY=sp.get("caption_y",1430)
ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-vf","unsharp=5:5:0.5","-c:v","libx264","-crf","17","-preset","medium","-pix_fmt","yuv420p","v.mp4"],stdin=subprocess.PIPE)
miss=[f for f in range(1,N+1) if not os.path.exists(f"{FD}/f_{f:04d}.jpg")]
assert len(miss)==0,("missing frames",miss[:20])
for f in range(1,N+1):
    t=(f-1)/fps; im=Image.open(f"{FD}/f_{f:04d}.jpg").convert("RGB").resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(im,"RGBA"); used=[]
    for k,tx,a,b,h in sp.get("labels",[]):
        if a<=t<b:
            p=pop((t-a)/.25)*pop((b-t)/.18); x,y,z=an[k][f-1]
            if z<0: continue
            tw=lf.getlength(tx); pw=(tw+56)*p; ph=72; x=max(56,min(W-150-tw-56,x*W)); y=max(250,min(CY-170,y*H))
            for u in used:
                if abs(u-y)<84: y=u+84
            used.append(y)
            if pw<30: continue
            d.rounded_rectangle((x,y-ph/2,x+pw,y+ph/2),36,fill=(255,209,64,250) if h else (255,255,255,240))
            if p>.8: d.text((x+28,y),tx,font=lf,fill=(18,22,34),anchor="lm")
    for a,b,tx in caps:
        if a<=t<b:
            z=[.88,.97,1.0][min(2,int((t-a)*fps))]; q=capimg(tx,z); im.paste(q,((W-q.width)//2,CY-115),q)
    ff.stdin.write(im.tobytes())
ff.stdin.close(); assert ff.wait()==0
# --- sound: voice in front, music under it, effects on the action
dur=N/fps; inp=["-i","v.mp4","-i",E+"/voice.mp3","-stream_loop","-1","-i",sp.get("music") or K+"/music_std.mp3"]; fl=["[1]volume=1.7[v]",f"[2]volume=.20,atrim=0:{dur:.2f},afade=t=out:st={dur-.8:.2f}:d=0.8[m]"]; mix="[v][m]"
for i,(s,t,v) in enumerate(sp.get("sfx",[])):
    inp+=["-i",f"{K}/sfx/{s}.wav"]; fl.append(f"[{i+3}]atrim=0:1.2,volume={v},adelay={int(t*1000)}:all=1[s{i}]"); mix+=f"[s{i}]"
fl.append(f"{mix}amix=inputs={2+len(sp.get('sfx',[]))}:normalize=0,alimiter=limit=.9,loudnorm=I=-14:TP=-1.5,aresample=44100[o]")
subprocess.check_call(["ffmpeg","-y","-v","error",*inp,"-filter_complex",";".join(fl),"-map","0:v","-map","[o]","-t",f"{dur:.2f}","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT])
# --- checks
info=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration,size:stream=codec_type,width,height","-of","json",OUT]))
D=float(info["format"]["duration"]); v=float(subprocess.check_output(["ffprobe","-v","0","-show_entries","format=duration","-of","csv=p=0",E+"/voice.mp3"]))
vs=[s for s in info["streams"] if s["codec_type"]=="video"][0]; ok=vs["width"]==1080 and vs["height"]==1920 and len(info["streams"])==2 and D>=en[-1]+.1 and 20<D<60 and MATCH>.7   # below .7 the word timing belongs to another recording
print("QA3D:","PASS" if ok else "FAIL",f"video {D:.1f}s voice {v:.1f}s last word {en[-1]:.1f}s size {int(info['format']['size'])//1000000} MB captions {len(caps)} words matched {MATCH:.2f}"); sys.exit(0 if ok else 1)
