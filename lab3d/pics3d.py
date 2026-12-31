"""pics3d: still pictures become a film (since 2026-12-31, first use: mm_12). Figures (mask <name>_m.png) move apart from the background, breathing, dust, light rays, flicker, shakes; pieces of a picture can fly.
  from pics3d import *;  F=Film("<folder of the pictures>",seconds)
  F.shot(t0,t1,"kings",(cx,cy,w),(cx,cy,w), mask=True, par=.03, dust=40, flick=0, gain=1, shake=[(t,strength)], fx=function(img,t,u)->img)     crop in pixels of the 1152x2048 picture, w = visible width (1152 = all)
  F.render("f")   writes f/f_0001.jpg ... 1080x1920, 24 pictures a second"""
import cv2,math,os,random,numpy as np
FPS=24; W,H=1080,1920
def ease(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def fill(im,m,r=61):
    """the place behind a figure, filled from its edges"""
    k=6; s=cv2.resize(im,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA); q=cv2.dilate(cv2.resize(m,(s.shape[1],s.shape[0])),np.ones((max(3,r//k),)*2)); f=cv2.inpaint((s*255).astype(np.uint8),(q>.03).astype(np.uint8),6,cv2.INPAINT_TELEA).astype(np.float32)/255; f=cv2.GaussianBlur(f,(0,0),2.2); f=cv2.resize(f,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)
    n=np.random.default_rng(3).normal(0,.012,im.shape[:2]).astype(np.float32); a=cv2.GaussianBlur(cv2.dilate((m>.03).astype(np.float32),np.ones((r//2,)*2)),(0,0),7)[...,None]; return im*(1-a)+(f+n[...,None])*a
def patch(im,m,shift=210,g=15):
    """like fill, for thin things on earth or sky: soft colours from the edges, fine grain copied from beside it"""
    q=cv2.dilate((m>.05).astype(np.uint8),np.ones((g,g))); s=cv2.resize(im,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); f=cv2.inpaint((s*255).astype(np.uint8),cv2.resize(q,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA).astype(np.float32)/255; f=cv2.resize(f,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC); h=im-cv2.GaussianBlur(im,(0,0),9); qq=q.astype(np.float32); d=np.zeros_like(im); left=np.ones(im.shape[:2],np.float32)
    for k in (shift,-shift,2*shift,-2*shift,shift//2,-shift//2): v=np.roll(h,k,1); ok=left*(1-np.roll(qq,k,1)); d+=v*ok[...,None]; left-=ok
    a=cv2.GaussianBlur(qq,(0,0),3)[...,None]; return im*(1-a)+(cv2.GaussianBlur(f,(0,0),5)+d)*a
class Film:
    def __init__(s,D,sec): s.D=D; s.n=int(round(sec*FPS)); s.S=[]; s.C={}
    def pic(s,n):
        if n not in s.C: s.C[n]=cv2.resize(cv2.imread(f"{s.D}/{n}.jpg"),(1152,2048),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        return s.C[n]
    def mask(s,n): m=cv2.imread(f"{s.D}/{n}_m.png",0); m=cv2.resize(m,(1152,2048),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; return np.clip((cv2.GaussianBlur(m,(0,0),1.2)-.35)*2.2,0,1)
    def shot(s,t0,t1,n,A,B,**k): s.S.append((t0,t1,n,A,B,k)); return s
    def view(s,im,c,rot=0,flags=cv2.INTER_CUBIC,border=cv2.BORDER_REFLECT):
        cx,cy,w=c; z=W/w; M=cv2.getRotationMatrix2D((cx,cy),rot,z); M[0,2]+=W/2-cx; M[1,2]+=H/2-cy; return cv2.warpAffine(im,M,(W,H),flags=flags,borderMode=border)
    def frame(s,i):
        t=i/FPS; q=[x for x in s.S if x[0]-1e-6<=t<x[1]-1e-6] or [s.S[-1]]; t0,t1,n,A,B,k=q[0]; u=(t-t0)/(t1-t0); e=ease(u)*.5+u*.5; c=[a+(b-a)*e for a,b in zip(A,B)]; h=c[2]*H/W
        for ts,g in k.get("shake",[]):
            d=t-ts
            if 0<=d<.45: f=g*math.exp(-d*9); c[0]+=f*math.sin(d*95); c[1]+=f*math.cos(d*78)
        c[0]=min(max(c[0],c[2]/2),1152-c[2]/2) if c[2]<1152 else 576; c[1]=min(max(c[1],h/2),2048-h/2) if h<2048 else 1024
        if "draw" in k: im=k["draw"](s,t,u,c)
        elif k.get("mask"):
            key=("bg",n)
            if key not in s.C: m=s.mask(n); s.C[key]=(fill(s.pic(n),m),m)
            bg,m=s.C[key]; p=k.get("par",.03); b=s.view(bg,(c[0]+(u-.5)*p*c[2],c[1],c[2]*(1+p*.6))); br=1+.004*math.sin(t*2.1); f=(c[0]-(u-.5)*p*.6*c[2],c[1]+2*math.sin(t*1.7),c[2]*(1-p*.5*u)/br); fg=s.view(s.pic(n),f,k.get("sway",.35)*math.sin(t*1.3)); a=s.view(m,f,k.get("sway",.35)*math.sin(t*1.3),cv2.INTER_LINEAR)[...,None]; im=b*(1-a)+fg*a
        else: im=s.view(s.pic(n),c)
        if k.get("flick"): im=im*(1+k["flick"]*(.5*math.sin(t*9.7)+.35*math.sin(t*17.3+1)+.3*math.sin(t*5.1)))
        if k.get("dust"):
            r=random.Random(n); d=np.zeros((H//2,W//2),np.float32)
            for _ in range(k["dust"]): x,y,R,vx,vy,al,p=r.random(),r.random(),r.uniform(.8,3.2),r.uniform(-.03,.05),r.uniform(-.05,-.006),r.uniform(.08,.36),r.random()*6; cv2.circle(d,(int(((x+vx*t+.012*math.sin(t+p))%1)*W/2),int(((y+vy*t)%1)*H/2)),int(R+.5),al*(.6+.4*math.sin(t*2+p)),-1,cv2.LINE_AA)
            im=im+cv2.resize(cv2.GaussianBlur(d,(0,0),1.3),(W,H))[...,None]*np.array(k.get("dustcol",(.55,.78,1.)),np.float32)*.8
        if "fx" in k: im=k["fx"](im,t,u)
        if not hasattr(s,"vg"): y,x=np.mgrid[-1:1:H*1j,-1:1:W*1j]; s.vg=(1-.30*np.clip(x*x*.55+y*y*.6-.25,0,1)).astype(np.float32)[...,None]
        im=im*k.get("gain",1)*s.vg; f0=k.get("fadein",0)
        if f0 and t-t0<f0: im=im*((t-t0)/f0)
        if k.get("flash") and t-t0<.25: im=im+(1-(t-t0)/.25)**2*k["flash"]
        return (np.clip(im,0,1)*255).astype(np.uint8)
    def render(s,o,only=None):
        os.makedirs(o,exist_ok=True)
        for i in (only or range(s.n)): cv2.imwrite(f"{o}/f_{i+1:04d}.jpg",s.frame(i),[1,95])
def strikes(im,segs,times,fly=.13,dist=1500,sun=None):
    """arrows that hit the ground: segs = [((x,y) feather end,(x,y) tip)] in the picture; before their time they are gone, then they fly in along their own line"""
    M=[]; yy,xx=np.mgrid[0:2048,0:1152].astype(np.float32)
    for (ax,ay),(bx,by) in segs: L=math.hypot(bx-ax,by-ay); dx,dy=(bx-ax)/L,(by-ay)/L; p=(xx-ax)*dx+(yy-ay)*dy; d=np.abs((xx-ax)*dy-(yy-ay)*dx); m=np.where((p>-14)&(p<L+6)&((d<15)|((p>20)&(p<L*.30)&(d<78))),1,0).astype(np.float32); M.append((m,dx,dy,(cv2.GaussianBlur(((p>-10)&(p<L)&(d<6.5)).astype(np.float32),(0,0),1.2),((p>20)&(p<L*.30)&(d<78))|(d<9.5))))
    U=np.clip(sum(q[0] for q in M),0,1); bg=patch(im,cv2.dilate(U,np.ones((13,13))))
    if sun:      # (cx,cy,rx,ry): colours of the round sun and of the sky, row by row, where the arrows were
        W0=np.zeros((2048,1152),np.float32)
        for (ax,ay),(bx,by) in segs: L=math.hypot(bx-ax,by-ay); dx,dy=(bx-ax)/L,(by-ay)/L; p=(xx-ax)*dx+(yy-ay)*dy; d=np.abs((xx-ax)*dy-(yy-ay)*dx); W0[(p>-30)&(p<L+16)&((d<26)|((p>10)&(p<L*.36)&(d<92)))]=1
        cx,cy,rx,ry=sun; e=np.hypot((xx-cx)/rx,(yy-cy)/ry); hor=int(cy+ry*.72); rows=[]
        for ins in (e<.95,e>1.06):
            c=np.full((2048,3),np.nan,np.float32)
            for y in range(hor+60): v=im[y][ins[y]&(W0[y]<.5)]; c[y]=np.median(v,0) if len(v)>25 else np.nan
            for ch in range(3): g=np.where(~np.isnan(c[:,ch]))[0]; c[:,ch]=np.interp(np.arange(2048),g,c[g,ch])
            rows.append(cv2.GaussianBlur(c,(1,41),0,sigmaY=12)[:,None])
        near=np.clip((1.16-e)/.06,0,1)*np.clip((yy-cy+ry*1.12)/20,0,1); k=np.clip((1.0-e)*rx/14+.5,0,1)[...,None]; syn=rows[1]*(1-k)+rows[0]*k+np.random.default_rng(2).normal(0,.012,(2048,1152,1)).astype(np.float32); a=cv2.GaussianBlur(cv2.dilate(W0,np.ones((9,9))),(0,0),7)*np.clip((hor-yy)/60+.5,0,1)*near; bg=bg*(1-a[...,None])+syn*a[...,None]; diff=np.abs(im-bg).max(2); key=np.clip((diff-.05)/.10,0,1); S=[(np.maximum(cv2.GaussianBlur(m*np.where(n,key,0).astype(np.float32),(0,0),.8),0),dx,dy,l) for m,dx,dy,(l,n) in M]
    def draw(F,t,u,c):
        o=bg.copy()
        for (a,dx,dy,l),ts in zip(S,times):
            d=ts-t
            if d>fly: continue
            k=max(0,d/fly)*dist; A=np.float32([[1,0,-dx*k],[0,1,-dy*k]]); f,q=(im,a) if k==0 else (cv2.warpAffine(im,A,(1152,2048)),cv2.warpAffine(np.maximum(l,a),A,(1152,2048)))
            if k==0 and t-ts<.35: j=5*math.exp(-(t-ts)*10)*math.sin((t-ts)*110); R=cv2.getRotationMatrix2D((0,0),0,1); R[0,2]=j; q=cv2.warpAffine(a,np.float32(R),(1152,2048)); f=cv2.warpAffine(im,np.float32(R),(1152,2048))
            o=o*(1-q[...,None])+f*(.3 if k else 1)*q[...,None]
        if all(t-ts>.4 for ts in times): o=im
        return F.view(o,c)
    return draw
