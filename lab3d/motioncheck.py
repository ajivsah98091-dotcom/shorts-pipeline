"""python motioncheck.py final.mp4 <episode folder> [strip.jpg]   A list of moments to LOOK at, never a stop sign.
Finds: jumps that are not a planned cut, one-frame flashes, still or black stretches, and the voice against voice.mp3.
strip.jpg: first the flagged moments (5 pictures each), then every planned cut (2 before, 2 after)."""
import array,json,subprocess,sys,os
from PIL import Image,ImageChops,ImageStat,ImageDraw
V,E=sys.argv[1:3]; OUT=sys.argv[3] if len(sys.argv)>3 else None; A=json.load(open(E+"/anchors.json")); fps=A["fps"]; cuts=A.get("cuts",[]); W,H=90,100
d=subprocess.run(["ffmpeg","-v","error","-i",V,"-vf",f"crop=iw:ih*0.62:0:0,scale={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True).stdout
F=[Image.frombytes("L",(W,H),d[i:i+W*H]) for i in range(0,len(d)-W*H+1,W*H)]; df=lambda a,b:ImageStat.Stat(ImageChops.difference(a,b)).mean[0]
D=[0]+[df(F[i-1],F[i]) for i in range(1,len(F))]; flag=[]
near=lambda i:any(abs(i-round(c*fps))<=2 for c in cuts)
for i in range(3,len(F)-2):
    around=sorted(D[max(1,i-4):i]+D[i+1:i+5])
    if not near(i) and D[i]>5 and D[i]>3.0*around[len(around)//2]+1: flag.append((i,"jump"))
    if D[i]>4 and df(F[i-1],F[i+1])<.45*D[i]: flag.append((i,"flash"))
for c in cuts:   # the picture just before and just after a cut must belong to its shot (2026-12-29: camera jumped one picture before the cut)
    r=round(c*fps)
    for i,o in((r-1,D[max(1,r-6):r-1]),(r+1,D[r+2:r+7])):
        if 0<i<len(F) and o and D[i]>3 and D[i]>2.5*sorted(o)[len(o)//2]+1: flag.append((i,"jump beside a cut"))
run=0
for i in range(1,len(F)+1):
    if i<len(F) and D[i]<.12: run+=1
    else:
        if run>=.5*fps: flag.append((i-run,f"still for {run/fps:.1f} s"))
        run=0
dark=[i for i,f in enumerate(F) if ImageStat.Stat(f).mean[0]<14]
if dark: flag.append((dark[0],f"black, {len(dark)} pictures"))
def env(p):
    a=array.array("h",subprocess.run(["ffmpeg","-v","error","-i",p,"-vn","-af","highpass=f=300,lowpass=f=3000","-ac","1","-ar","8000","-f","s16le","-"],capture_output=True).stdout)
    return [sum(map(abs,a[i:i+80])) for i in range(0,len(a)-79,80)]
x,y=env(E+"/voice.mp3"),env(V); n=min(len(x),len(y))-60
def corr(k):
    a=x[50:n]; b=y[50+k:n+k]; ma,mb=sum(a)/len(a),sum(b)/len(b); return sum((p-ma)*(q-mb) for p,q in zip(a,b))/((sum((p-ma)**2 for p in a)*sum((q-mb)**2 for q in b))**.5+1)
k=max(range(-40,41),key=corr); c=corr(k); flag.sort()
print(f"MOTION: {len(cuts)} planned cuts, voice shift {k*10:+d} ms (match {c:.2f}){' <- LOOK: voice not in sync' if abs(k)>5 or c<.4 else ''}")
print("LOOK AT: "+("; ".join(f"{i/fps:.2f} s {w}" for i,w in flag[:14]) or "nothing unusual"))
if OUT:
    rows=[([i-2,i-1,i,i+1,i+2],f"{i/fps:.2f}s {w}",(255,90,90)) for i,w in flag[:8]]+[([r-2,r-1,r,r+1],f"cut {c:.2f}s",(255,255,255)) for c in cuts for r in [round(c*fps)]]
    need=sorted({min(max(f,0),len(F)-1) for r in rows for f in r[0]}); tw,th=108,192
    raw=subprocess.run(["ffmpeg","-v","error","-i",V,"-vf","select='"+"+".join(f"eq(n,{f})" for f in need)+f"',scale={tw}:{th}","-vsync","0","-pix_fmt","rgb24","-f","rawvideo","-"],capture_output=True).stdout
    P={f:Image.frombytes("RGB",(tw,th),raw[j*tw*th*3:(j+1)*tw*th*3]) for j,f in enumerate(need) if len(raw)>=(j+1)*tw*th*3}; cols=3; cw=5*(tw+3)+12
    im=Image.new("RGB",(cols*cw,((len(rows)+cols-1)//cols)*(th+24)),(20,20,24)); dr=ImageDraw.Draw(im)
    for j,(fr,tx,col) in enumerate(rows):
        X,Y=j%cols*cw,j//cols*(th+24); dr.text((X+4,Y+4),tx,fill=col)
        for q,f in enumerate(fr):
            f=min(max(f,0),len(F)-1)
            if f in P: im.paste(P[f],(X+q*(tw+3),Y+20))
    im.save(OUT,quality=82)
