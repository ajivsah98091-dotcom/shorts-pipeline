#!/usr/bin/env python3
"""satmap: satellite map films for Shorts (Ajiv, 2026-12-30: maps like geoglobe_tales): real pictures of the Earth, coloured and hatched countries, big tilted labels, growing borders and routes, flags, and a dive from a continent down to single houses.
  from satmap import *;  m=Map(w=1080,h=1920,fps=24)
  m.cam([(t,lon,lat,zoom,bearing,pitch),..])   zoom like on web maps: 3.5 continent, 6 country, 12 town, 18 houses; pitch 0 = straight down, 45 = tilted. Between two times the camera flies softly, zoom runs evenly
  m.country("ESP",t0,t1,color=ORANGE,hatch=False,alpha=.62)      m.border("ESP","FRA",t0,t1,d=.8)    the common border draws itself
  m.label("SPAIN",lon,lat,t0,t1,size=.9)   size 1 = 110 px; lies tilted on the map      m.line([(lon,lat),..],t0,t1,d=1,color=YELLOW,w=6)     m.area([(lon,lat),..],t0,t1,color,hatch)
  m.flag("fr",lon,lat,t0,t1)   m.arrow((lon,lat),(lon,lat),t0,t1)      m.pin(lon,lat,t0,t1)
  m.close("nl")    sharp aerial photos for zoom 14 and more: nl (PDOK, CC BY 4.0), us (USGS, public domain)
  IN A DAILY EPISODE: file lab3d/ep/<folder>/sat.py = the lines above, times in seconds of the VIDEO, last line  m.shot(t0,t1) : these pictures replace the ones of scene.py (satshots.py does it by itself in the render)
  m.render("out.mp4",seconds)  -> also prints m.credit(): this line must stand in the caption
Pictures: NASA Blue Marble (sea and far view), Sentinel-2 cloudless 2016 by EOX (CC BY 4.0). NEVER use Google Earth, Bing, Esri or the 2018+ years of Sentinel-2 cloudless: not free for channels that earn money. Runner only (needs the internet)."""
import cv2,gzip,json,math,os,subprocess,urllib.request,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None; HERE=os.path.dirname(os.path.abspath(__file__)); CACHE=os.environ.get("SATMAP_CACHE","/tmp/satmap"); os.makedirs(CACHE,exist_ok=True)
ORANGE,BLUE,RED,GREEN,YELLOW,WHITE=(245,128,32),(70,110,215),(215,45,45),(40,160,90),(255,222,40),(255,255,255)
SRC=dict(s2=("https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg",14,"Sentinel-2 cloudless - https://s2maps.eu by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016 & 2017)"),
 nl=("https://service.pdok.nl/hwh/luchtfotorgb/wmts/v1_0/Actueel_orthoHR/EPSG:3857/{z}/{x}/{y}.jpeg",19,"Luchtfoto: Beeldmateriaal Nederland / PDOK (CC BY 4.0)"),
 us=("https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/tile/{z}/{y}/{x}",16,"Imagery: USGS The National Map"))
def merc(lon,lat): s=math.sin(math.radians(max(-85.05,min(85.05,lat)))); return (lon+180)/360,.5-math.log((1+s)/(1-s))/(4*math.pi)
def _font(sz):
    for f in(*__import__("glob").glob("/usr/share/fonts/**/InterDisplay-Black.otf",recursive=True),"/usr/share/fonts/opentype/inter/InterDisplay-Black.otf","/usr/share/fonts/opentype/inter/Inter-Black.otf",HERE+"/../kit/fonts/Inter-Black.otf","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(f): return ImageFont.truetype(f,sz)
    return ImageFont.load_default(sz)
def ease(k): k=max(0,min(1,k)); return k*k*(3-2*k)
class Map:
    def __init__(s,w=1080,h=1920,fps=24): s.w,s.h,s.fps=w,h,fps; s.K=[]; s.L=[]; s.near=None; s.used=set(); s.asked=s.lost=0; s.mem={}; s.C=json.load(gzip.open(HERE+"/maps/countries10m.json.gz","rt")); s.bm=None
    # ---------- pictures ----------
    def _tile(s,src,z,x,y):
        n=2**z; x%=n
        if not 0<=y<n: return None
        k=(src,z,x,y)
        if k in s.mem: return s.mem[k]
        p=f"{CACHE}/{src}_{z}_{x}_{y}.jpg"; im=None; s.asked+=1
        if not os.path.exists(p):
            for i in range(3):
                try: b=urllib.request.urlopen(urllib.request.Request(SRC[src][0].format(z=z,x=x,y=y),headers={"User-Agent":"shorts-pipeline map (github.com/ajivsah98091-dotcom/shorts-pipeline)"}),timeout=30).read(); open(p,"wb").write(b); break
                except Exception as e: err=e
            else: print("no tile",k,repr(err)[:90])
        if os.path.exists(p): im=cv2.imread(p)
        if im is None: s.lost+=1
        if im is not None and im.shape[0]!=256: im=cv2.resize(im,(256,256),interpolation=cv2.INTER_AREA)
        if im is not None: s.used.add(src)
        s.mem[k]=im; return im
    def _far(s):
        """NASA Blue Marble in web map projection, as wide as zoom 5 or 6 allows"""
        if s.bm is None:
            f=next((x for x in(CACHE+"/bm21600.jpg",HERE+"/maps/earth/day.jpg") if os.path.exists(x) and os.path.getsize(x)>1e6)); im=cv2.imread(f); W=16384 if im.shape[1]>10000 else 8192; ys=(np.arange(W)+.5)/W; lat=np.degrees(np.arctan(np.sinh(math.pi*(1-2*ys)))); my=((90-lat)/180*im.shape[0]-.5).astype(np.float32); mx=((np.arange(W)+.5)/W*im.shape[1]-.5).astype(np.float32); o=np.empty((W,W,3),np.uint8)
            for a in range(0,W,2048): o[a:a+2048]=cv2.remap(im,np.repeat(mx[None],min(2048,W-a),0),np.repeat(my[a:a+2048,None],W,1),cv2.INTER_CUBIC)
            s.bm=o; s.used.add("bm")
        return s.bm
    # ---------- camera ----------
    def cam(s,K): s.K=[(*k,*(0,)*(6-len(k))) for k in K]; return s
    def at(s,t):
        K=s.K
        if t<=K[0][0]: c=K[0][1:]
        elif t>=K[-1][0]: c=K[-1][1:]
        else:
            i=max(j for j in range(len(K)) if K[j][0]<=t); a,b=K[i],K[i+1]; k=ease((t-a[0])/(b[0]-a[0])); z=a[3]+(b[3]-a[3])*k; xa,ya=merc(a[1],a[2]); xb,yb=merc(b[1],b[2])
            q=k if abs(b[3]-a[3])<.5 else (2**-a[3]-2**-z)/(2**-a[3]-2**-b[3])      # the place moves as fast as the zoom allows: the target never leaves the picture
            x,y=xa+(xb-xa)*q,ya+(yb-ya)*q; return x,y,z,a[4]+(b[4]-a[4])*k,a[5]+(b[5]-a[5])*k
        x,y=merc(c[0],c[1]); return x,y,c[2],c[3],c[4]
    def H(s,c):
        """map (0..1) -> picture"""
        x,y,z,b,p=c; sc=256*2**z*s.w/1080*2; b,p=math.radians(b),math.radians(p); f=1.6*s.h; T=np.array([[1,0,-x],[0,1,-y],[0,0,1.]]); S=np.diag([sc,sc,1.]); R=np.array([[math.cos(b),math.sin(b),0],[-math.sin(b),math.cos(b),0],[0,0,1.]]); P=np.array([[f,0,0],[0,f*math.cos(p),0],[0,-math.sin(p),f]]); C=np.array([[1,0,s.w/2],[0,1,s.h/2],[0,0,1.]]); return C@P@R@S@T
    @staticmethod
    def pt(H,P): q=np.c_[np.asarray(P,float).reshape(-1,2),np.ones(np.asarray(P).size//2)]@H.T; return q[:,:2]/q[:,2:]
    @staticmethod
    def cut(H,P,closed):
        """points on the map -> pieces on the picture; everything behind the camera is cut off (else it comes back mirrored)"""
        q=np.c_[np.asarray(P,float),np.ones(len(P))]@H.T; e=460.; inn=q[:,2]>e; out=[]; cur=[]; n=len(q)
        if inn.all(): return [q[:,:2]/q[:,2:]]
        if not inn.any(): return []
        for i in range(n):
            if inn[i]: cur.append(q[i])
            j=(i+1)%n
            if (closed or i<n-1) and inn[i]!=inn[j]: k=(e-q[i,2])/(q[j,2]-q[i,2]); cur.append(q[i]+(q[j]-q[i])*k)
            if not closed and i<n-1 and inn[i] and not inn[j]: out.append(cur); cur=[]
        if cur: out.append(cur)
        return [np.array(c)[:,:2]/np.array(c)[:,2:] for c in out if len(c)>1]
    def _ground(s,H,c):
        z=c[2]+1; q=s.pt(np.linalg.inv(H),[(0,0),(s.w,0),(s.w,s.h),(0,s.h),(s.w/2,0),(s.w/2,s.h)]); lo,hi=q.min(0),q.max(0)
        def layer(src,Z):
            n=2**Z; x0,y0=int(math.floor(lo[0]*n)),int(math.floor(lo[1]*n)); x1,y1=int(math.floor(hi[0]*n)),int(math.floor(hi[1]*n)); x1=min(x1,x0+23); y1=min(y1,y0+31); J=[(x,y) for y in range(y0,y1+1) for x in range(x0,x1+1)]
            with ThreadPoolExecutor(12) as ex: T=list(ex.map(lambda q_:s._tile(src,Z,*q_),J))
            M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256,3),np.uint8); ok=0
            for (x,y),t in zip(J,T):
                if t is not None: M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=t; ok+=1
            A=np.array([[1/(256*n),0,x0/n],[0,1/(256*n),y0/n],[0,0,1.]]); G=H@A; o=cv2.warpPerspective(M,G,(s.w,s.h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); m=cv2.warpPerspective(cv2.GaussianBlur(cv2.erode(((M.max(2)>0)&(cv2.boxFilter(M.min(2),-1,(25,25))<246)).astype(np.float32),np.ones((31,31))),(0,0),12),G,(s.w,s.h)) if src!="s2" else 1.; return o,m      # outside the country the aerial photo is white: soft edge to the satellite picture
        def pyr(src):
            """two neighbouring zoom levels, mixed: nothing jumps"""
            top=SRC[src][1]; Z=min(z,top); a=int(math.floor(Z)); k=Z-a; o,m=layer(src,a)
            if k>.02 and a<top: o2,m2=layer(src,a+1); w=ease((k-.15)/.7); o=o*(1-w)+o2*w; m=m*(1-w)+m2*w
            return o,m
        out=None
        if z<10.4:
            F=s._far(); n=F.shape[0]; lv=max(0,int(math.floor(math.log2(max(1,n/(256*2**z)))))); key=("bm",lv)
            if key not in s.mem: s.mem[key]=F if lv==0 else cv2.resize(F,(n>>lv,)*2,interpolation=cv2.INTER_AREA)
            G=s.mem[key]; g=G.shape[0]; out=cv2.warpPerspective(G,H@np.diag([1/g,1/g,1.]),(s.w,s.h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); hsv=out/255; out=np.clip((hsv**.86)*255*1.06+np.array([10,8,2],np.float32),0,255); wt=np.clip((out[...,0:1]-out[...,2:3]-20)/50,0,1); out=out*(1-wt)+wt*np.stack([out[...,0]*.62+8,out[...,1]*.80+14,out[...,2]*.70],-1)      # sea: teal instead of bright blue
        if z>5.2:
            o,_=pyr("s2"); o=np.clip(((o/255)**.80)*255*1.03,0,255)
            if out is None: out=o
            else:
                w=ease((z-5.2)/1.2); sea=np.clip((out[...,0]-out[...,2]-14)/22,0,1); sea=cv2.GaussianBlur(sea,(0,0),2)*(1-ease((z-8.8)/1.5)); a=(w*(1-sea))[...,None]; out=out*(1-a)+o*a
        if s.near and z>13.2: o,m=pyr(s.near); w=ease((z-13.2)/1.0)*(m[...,None] if hasattr(m,"shape") else m); out=out*(1-w)+o*w
        return out
    # ---------- things on the map ----------
    def _add(s,z,f): s.L.append((z,len(s.L),f)); return s
    @staticmethod
    def vis(t,t0,t1,d=.35): return ease((t-t0)/d)*(1-ease((t-t1+d)/d)) if t0-.01<=t<=t1+.01 else 0
    def _fill(s,rings,t0,t1,color,hatch,alpha,d=.5,edge=True):
        R=[np.array([merc(*p) for p in r]) for r in rings]; col=np.array(color[::-1],np.float32)
        def f(img,H,t,c):
            v=s.vis(t,t0,t1,d)
            if v<=0: return img
            m=np.zeros((s.h,s.w),np.uint8); Q=[]
            for q in [x for r in R for x in s.cut(H,r,True)]:
                if q[:,0].max()<0 or q[:,1].max()<0 or q[:,0].min()>s.w or q[:,1].min()>s.h: continue
                Q.append(np.round(np.clip(q,-30000,30000)*16).astype(np.int32))
            if not Q: return img
            cv2.fillPoly(m,Q,255,cv2.LINE_AA,4); a=m.astype(np.float32)/255*v
            if hatch: Y,X=np.mgrid[0:s.h,0:s.w]; st=np.clip(1.6*np.sin((X+Y)*2*math.pi/26)+.5,0,1).astype(np.float32); a_=a*(.50+.42*st)
            else: a_=a*alpha
            g=img.mean(2,keepdims=True)/255; tinted=np.clip(col*(.55+.95*g),0,255); img=img*(1-a_[...,None])+tinted*a_[...,None]
            if edge: e=np.zeros((s.h,s.w),np.uint8); cv2.polylines(e,Q,True,255,2,cv2.LINE_AA,4); e=(e.astype(np.float32)/255*v*.55)[...,None]; img=img*(1-e)+np.clip(col*1.25+30,0,255)*e
            return img
        return s._add(1,f)
    def country(s,k,t0,t1,color=ORANGE,hatch=False,alpha=.62): return s._fill([r for p in s.C[k]["p"] for r in p],t0,t1,color,hatch,alpha)
    def area(s,P,t0,t1,color=ORANGE,hatch=True,alpha=.5): return s._fill(P if isinstance(P[0][0],(list,tuple)) else [P],t0,t1,color,hatch,alpha)
    def line(s,P,t0,t1,d=1.0,color=YELLOW,w=7,z=3):
        R=np.array([merc(*p) for p in P]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(R,axis=0).T))]
        def f(img,H,t,c):
            if not t0<=t<=t1: return img
            k=ease((t-t0)/d)*L[-1]; i=int(np.searchsorted(L,k)); q=R[:max(1,i)]
            if 0<i<len(R): q=np.r_[q,[R[i-1]+(R[i]-R[i-1])*(k-L[i-1])/max(1e-15,L[i]-L[i-1])]]
            if len(q)<2: return img
            q=[np.round(np.clip(x,-30000,30000)*16).astype(np.int32) for x in s.cut(H,q,False)]; v=1-ease((t-t1+.3)/.3)
            for col,ww,a in(((0,0,0),w+5,.35),(color[::-1],w,1)): e=np.zeros((s.h,s.w),np.uint8); cv2.polylines(e,q,False,255,ww,cv2.LINE_AA,4); e=(e.astype(np.float32)/255*a*v)[...,None]; img=img*(1-e)+np.array(col,np.float32)*e
            return img
        return s._add(z,f)
    def border(s,a,b,t0,t1,d=.9,color=WHITE,w=6):
        B={p for q in s.C[b]["p"] for r in q for p in map(tuple,r)}; best=[]
        for q in s.C[a]["p"]:
            for r in q:
                r=[tuple(p) for p in r]; on=[p in B for p in r]
                if not any(on): continue
                i0=on.index(False) if False in on else 0; r=r[i0:]+r[:i0]; on=on[i0:]+on[:i0]; cur=[]; 
                for p,o in zip(r+[None],on+[False]):
                    if o: cur.append(p)
                    else:
                        if len(cur)>1: best.append(cur)
                        cur=[]
        for c in best: s.line(c,t0,t1,d,color,w)
        return s
    def _pic(s,im,lon,lat,t0,t1,flat=True,pop=True,z=5,wpx=None):
        """a picture (RGBA) that lies on the map; keeps its size on the screen"""
        a=np.array(im).astype(np.float32); a[...,:3]=a[...,:3][...,::-1]; hh,ww=a.shape[:2]; P=np.array(merc(lon,lat))
        def f(img,H,t,c):
            v=s.vis(t,t0,t1,.25)
            if v<=0: return img
            q=s.pt(H,[P])[0]; k=1 if not pop else .82+.18*min(1,(t-t0)/.22)+.05*math.sin(math.pi*min(1,(t-t0)/.35)); pi=math.radians(c[4]*.75 if flat else 0); f0=1.6*s.h
            M=np.array([[k,0,-k*ww/2],[0,k,-k*hh/2],[0,0,1.]]); T=np.array([[f0,0,0],[0,f0*math.cos(pi),0],[0,-math.sin(pi),f0]]); G=np.array([[1,0,q[0]],[0,1,q[1]],[0,0,1.]])@T@M
            if not(-ww<q[0]<s.w+ww and -hh<q[1]<s.h+hh): return img
            o=cv2.warpPerspective(a,G,(s.w,s.h),flags=cv2.INTER_LINEAR); al=o[...,3:]/255*v; return img*(1-al)+o[...,:3]*al/np.maximum(1e-3,1) if 0 else img*(1-al)+np.where(o[...,3:]>0,o[...,:3],0)*al
        return s._add(z,f)
    def label(s,txt,lon,lat,t0,t1,size=1.0,color=WHITE):
        F=_font(int(110*size*s.w/1080)); b=F.getbbox(txt); p=34; W,H_=b[2]-b[0]+2*p,b[3]-b[1]+2*p; sh=Image.new("RGBA",(W,H_),(0,0,0,0)); ImageDraw.Draw(sh).text((p-b[0]+4,p-b[1]+9),txt,font=F,fill=(0,0,0,150)); from PIL import ImageFilter; sh=sh.filter(ImageFilter.GaussianBlur(6)); base=Image.new("RGBA",(W,H_),(*color,0)); l=Image.new("RGBA",(W,H_),(*color,0)); ImageDraw.Draw(l).text((p-b[0],p-b[1]),txt,font=F,fill=(*color,255)); return s._pic(Image.alpha_composite(sh,l),lon,lat,t0,t1)
    FL=dict(fr=("v",[(0,38,84),(255,255,255),(206,17,38)]),be=("v",[(20,20,20),(253,218,36),(239,51,64)]),it=("v",[(0,146,70),(255,255,255),(206,43,55)]),ie=("v",[(22,155,98),(255,255,255),(255,136,62)]),nl=("h",[(174,28,40),(255,255,255),(33,70,139)]),de=("h",[(0,0,0),(221,0,0),(255,206,0)]),at=("h",[(200,16,46),(255,255,255),(200,16,46)]),pl=("h",[(255,255,255),(220,20,60)]))
    def flag(s,k,lon,lat,t0,t1,size=1.0):
        d,C=s.FL[k]; W,H_=int(230*size),int(153*size); im=Image.new("RGBA",(W+12,H_+12),(255,255,255,255)); D=ImageDraw.Draw(im); n=len(C)
        for i,c in enumerate(C): D.rectangle((6+W*i//n,6,5+W*(i+1)//n,5+H_) if d=="v" else (6,6+H_*i//n,5+W,5+H_*(i+1)//n),fill=(*c,255))
        return s._pic(im,lon,lat,t0,t1,z=6)
    def arrow(s,a,b,t0,t1,d=.5,color=WHITE,w=7):
        A,B=np.array(merc(*a)),np.array(merc(*b))
        def f(img,H,t,c):
            v=s.vis(t,t0,t1,.2); 
            if v<=0: return img
            p,q=s.pt(H,[A,B]); q=p+(q-p)*ease((t-t0)/d); e=np.zeros((s.h,s.w),np.uint8); cv2.arrowedLine(e,tuple(int(x) for x in p),tuple(int(x) for x in q),255,w,cv2.LINE_AA,tipLength=min(.4,34/max(30,np.hypot(*(q-p))))); e=(e.astype(np.float32)/255*v)[...,None]; return img*(1-e)+np.array(color[::-1],np.float32)*e
        return s._add(4,f)
    def pin(s,lon,lat,t0,t1,color=RED,r=20):
        P=np.array(merc(lon,lat))
        def f(img,H,t,c):
            v=s.vis(t,t0,t1,.2)
            if v<=0: return img
            q=tuple(int(x) for x in s.pt(H,[P])[0]); o=img.copy(); u=(t-t0)%1.2/1.2; cv2.circle(o,q,int(r*(1+2.6*u)),tuple(float(x) for x in color[::-1]),4,cv2.LINE_AA); o=img*(u)+o*(1-u); cv2.circle(o,q,r,(255.,255.,255.),-1,cv2.LINE_AA); cv2.circle(o,q,int(r*.68),tuple(float(x) for x in color[::-1]),-1,cv2.LINE_AA); return img*(1-v)+o*v
        return s._add(4,f)
    def close(s,k): s.near=k; return s
    # ---------- film ----------
    def frame(s,t):
        c=s.at(t); H=s.H(c); im=s._ground(H,c)
        for _,_,f in sorted(s.L,key=lambda q:q[:2]): im=f(im,H,t,c)
        if not hasattr(s,"vg"): Y,X=np.mgrid[-1:1:s.h*1j,-1:1:s.w*1j]; s.vg=(1-.20*np.clip(X*X*.6+Y*Y*.8-.35,0,1))[...,None].astype(np.float32)
        if len(s.mem)>5000: s.mem={k:v for k,v in s.mem.items() if k[0]=="bm"}
        return np.clip(im*s.vg,0,255).astype(np.uint8)
    def credit(s): return " | ".join((["Earth pictures: NASA Earth Observatory"] if "bm" in s.used else [])+[SRC[k][2] for k in SRC if k in s.used])
    def shot(s,t0,t1):
        """daily episode: writes the pictures f_XXXX.jpg of these seconds into the folder of the render"""
        D=os.environ.get("SAT_FRAMES"); st=[float(x) for x in os.environ.get("SAT_STILLS","").split(",") if x]
        if not D: raise SystemExit("start with satshots.py")
        if not 1<=t1-t0<=8: raise SystemExit(f"satellite shot of {t1-t0:.1f} s: 1 to 8 s are allowed")
        N=int(os.environ.get("SAT_N","99999")); F=[int(round(t*s.fps))+1 for t in st] if st else range(int(round(t0*s.fps))+1,min(N,int(round(t1*s.fps)))+1)
        for f in F: cv2.imwrite(f"{D}/f_{f:04d}.jpg",s.frame((f-1)/s.fps),[1,95])
        if s.lost>max(4,.03*s.asked): print(f"SAT: {s.lost} of {s.asked} map pictures did not load"); raise SystemExit(3)
        print(f"SAT ok {t0}-{t1} s, {len(F)} pictures"); open(D+"/../sat_credit.txt","a").write(s.credit()+"\n")
    def render(s,out,sec,only=None):
        if only: [cv2.imwrite(f"{out}_{t:05.2f}.jpg",s.frame(t),[1,90]) for t in only]; print("CREDIT",s.credit()); return
        p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{s.w}x{s.h}","-r",str(s.fps),"-i","-","-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",out],stdin=subprocess.PIPE)
        for i in range(int(round(sec*s.fps))): p.stdin.write(s.frame(i/s.fps).tobytes())
        p.stdin.close(); p.wait(); print("SATMAP",out,"CREDIT",s.credit())
