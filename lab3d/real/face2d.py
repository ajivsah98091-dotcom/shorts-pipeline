"""A still face picture becomes a living shot: man cut out (matte *_m.png), moved against the background, breathing, small head movement, dust or lamp flicker.
python3 face2d.py <faces folder> <name> <frames> <out folder> "<cx,cy,width from>" "<cx,cy,width to>" [dust=60] [flick=0] [warm=1.0] [seed=1]   (crop in pixels of the 2048x1152 picture)"""
import cv2,numpy as np,sys,os,math,random
D,n,N,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]; A,B=[tuple(map(float,x.split(","))) for x in sys.argv[5:7]]; kw=dict(x.split("=") for x in sys.argv[7:]); dust=int(kw.get("dust",60)); flick=float(kw.get("flick",0)); warm=float(kw.get("warm",1)); rnd=random.Random(int(kw.get("seed",1))); par=float(kw.get("par",.022)); gain=float(kw.get("gain",1))
im=cv2.imread(f"{D}/{n}.jpg").astype(np.float32)/255; H,W=im.shape[:2]; m=cv2.resize(cv2.imread(f"{D}/{n}_m.png",0),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; m=np.clip((cv2.GaussianBlur(m,(0,0),2.6)-.42)*2.4,0,1)
hole=cv2.dilate((m>.02).astype(np.float32),np.ones((61,61))); w=1-hole; bg=im.copy(); acc=im*w[...,None]; wt=w.copy()     # fill the place behind the person from its edges
for s in(8,24,70,180): a=cv2.GaussianBlur(im*w[...,None],(0,0),s); b=cv2.GaussianBlur(w,(0,0),s); k=np.clip(b*30,0,1)*(wt<.5); fill=a/np.maximum(b,1e-4)[...,None]; acc=np.where((k>.3)[...,None]&(wt<.5)[...,None],fill,acc); wt=np.where((k>.3)&(wt<.5),1,wt)
hs=cv2.GaussianBlur(hole,(0,0),9)[...,None]; bg=im*(1-hs)+cv2.GaussianBlur(np.where(hole[...,None]>0,acc,im),(0,0),7)*hs
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32); ys,xs=np.where(m>.5); top=ys.min(); hx=xs[ys<top+300].mean(); neck=top+.60*(1152-top)
P=[(rnd.random(),rnd.random(),rnd.uniform(1.2,5.5),rnd.uniform(-.02,.02),rnd.uniform(-.035,-.006),rnd.uniform(.05,.22),rnd.random()*6) for _ in range(dust)]; os.makedirs(out,exist_ok=True)
for f in range(N):
    t=f/24; u=f/max(1,N-1); u=u*u*(3-2*u)*.6+u*.4; cx,cy,w_=[a+(b-a)*u for a,b in zip(A,B)]; k=w_/1920
    X=cx+(xx-960)*k; Y=cy+(yy-540)*k; b_=cv2.remap(bg,(X+(u-.5)*2*par*w_).astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    fall=np.clip((Y-neck)/220,0,1); fall=fall*fall*(3-2*fall); br=math.sin(t*2.1); an=math.radians(.55*math.sin(t*1.15+.5))*(1-fall); dx,dy=X-hx,Y-neck; Xf=hx+dx*np.cos(an)-dy*np.sin(an)-(u-.5)*par*.5*w_; Yf=neck+dx*np.sin(an)+dy*np.cos(an)+3.0*br*fall+1.6*math.sin(t*1.7)*(1-fall)
    fg=cv2.remap(im,Xf.astype(np.float32),Yf.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=cv2.remap(m,Xf.astype(np.float32),Yf.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]; o=b_*(1-a)+fg*a
    if flick: o=o*(1+flick*(.5*math.sin(t*9.7)+.35*math.sin(t*17.3+1)+.3*math.sin(t*5.1)))
    d=np.zeros((1080,1920),np.float32)
    for x,y,r,vx,vy,al,p in P: cv2.circle(d,(int(((x+vx*t+.01*math.sin(t+p))%1)*1920),int(((y+vy*t)%1)*1080)),int(r+.5),al*(.6+.4*math.sin(t*2+p)),-1,cv2.LINE_AA)
    if dust: o=o+cv2.GaussianBlur(d,(0,0),2.2)[...,None]*np.array([.62,.80,1.0],np.float32)*.8
    v=1-.30*(((xx-960)/960)**2*.6+((yy-540)/540)**2*.4); o=o*v[...,None]*gain*np.array([1/warm**.5,1,warm**.5],np.float32); cv2.imwrite(f"{out}/f_{f+1:04d}.jpg",(np.clip(o,0,1)*255).astype(np.uint8),[1,94])
