"""python3 dejump.py in.mp4 <episode folder with anchors.json> out.mp4 [seconds of cuts whose first picture must be repaired, 4.60,31.10]
Repairs single wrong pictures beside a cut in a finished video without a new render: before the cut = the picture before it, after the cut = the picture after it."""
import subprocess,sys,json
from PIL import Image,ImageChops,ImageStat
V,E,O=sys.argv[1:4]; FORCE=[float(x) for x in sys.argv[4].split(",") if x] if len(sys.argv)>4 else []; A=json.load(open(E+"/anchors.json")); W,H=1080,1920; n=W*H*3; fps=24
p=subprocess.Popen(["ffmpeg","-v","error","-i",V,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE); T=[]
small=[]
while True:
    b=p.stdout.read(n)
    if len(b)<n: break
    small.append(Image.frombytes("RGB",(W,H),b).crop((0,0,W,1240)).convert("L").resize((108,124)))
D=lambda a,b:ImageStat.Stat(ImageChops.difference(small[a],small[b])).mean[0]
m={}
for c in A["cuts"]:
    r=round(c*fps); b4=sorted(D(i-1,i) for i in range(r-6,r-1))[2]; af=sorted(D(i-1,i) for i in range(r+2,r+7))[2]
    x,y=D(r-2,r-1),D(r,r+1); s=f"{c:.2f} before {x:.1f} (normal {b4:.1f}) after {y:.1f} (normal {af:.1f})"
    if x>1.8*b4+.6: m[r-1]=r-2; s+=" -> fix before"
    if y>1.8*af+.6 or any(abs(c-q)<.03 for q in FORCE): m[r]=r+1; s+=" -> fix after"
    print(s)
p=subprocess.Popen(["ffmpeg","-v","error","-i",V,"-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
q=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-c:v","libx264","-crf","15","-preset","medium","-pix_fmt","yuv420p",O],stdin=subprocess.PIPE)
prev=None; i=0; N=len(small); hold=None
cur=p.stdout.read(n)
while len(cur)==n:
    nxt=p.stdout.read(n); out=cur
    if m.get(i)==i-1: out=prev
    if m.get(i)==i+1: out=nxt
    q.stdin.write(out); prev=cur; cur=nxt; i+=1
q.stdin.close(); q.wait(); print("frames",i,"fixed",len(m))
