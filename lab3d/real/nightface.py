"""nightface.py <faces folder>     poet_1.jpg (the only face of the poet, Ajiv 2026-12-31) relit by an oil lamp -> poet_night.jpg + poet_night_m.png. The lamp comes from t_sing.jpg."""
import numpy as np,cv2,sys
D=sys.argv[1]+"/"; a=cv2.imread(D+"poet_1.jpg").astype(np.float32)/255; H,W=a.shape[:2]; m=cv2.resize(cv2.imread(D+"poet_1_m.png",0),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255; t=cv2.imread(D+"t_sing.jpg").astype(np.float32)/255
Y,X=np.mgrid[0:H,0:W].astype(np.float32); lum=a.mean(2); hard=(cv2.GaussianBlur(m,(0,0),3)>.5).astype(np.uint8); p=cv2.copyMakeBorder(hard,1,1,1,1,cv2.BORDER_REPLICATE); dist=cv2.distanceTransform(cv2.copyMakeBorder(hard,90,90,90,90,cv2.BORDER_REPLICATE),cv2.DIST_L2,5)[90:-90,90:-90]
al=np.clip((dist-3)/7,0,1)
band=(dist<75)&((Y<392)|((X>1430)&(X<1500)&(Y>640)&(Y<745)))          # around the hair: bright pixels there are the old daylight background
bright=(band&(hard>0)&(cv2.GaussianBlur(lum,(0,0),1.5)>.30)).astype(np.uint8); nc,lab=cv2.connectedComponents(bright); edge=set(np.unique(lab[(dist>0)&(dist<5)]))-{0}      # only spots that touch the outside, never the forehead
out=cv2.dilate(np.isin(lab,list(edge)).astype(np.uint8)*(dist<48).astype(np.uint8),np.ones((5,5))); al=np.where(out>0,0,al); al=cv2.GaussianBlur(al.astype(np.float32),(0,0),1.5)
lin=a**2.2; lx,ly=250.,960.; d=np.hypot(X-lx,Y-ly); fall=1/(1+(d/820)**2.4); side=np.clip(1.2-(X-840)/640,.05,1.2); side=cv2.GaussianBlur(side,(0,0),40)
cloth=cv2.GaussianBlur(np.clip((lum-.42)/.2,0,1)*np.clip((Y-760)/60,0,1),(0,0),16); L=fall*side*(1-.62*cloth); rim=np.clip(1-dist/60,0,1)*np.clip((1000-X)/200,0,1)*(Y>380)
n=lin*L[...,None]*np.array([.20,.52,1.10],np.float32)*2.7*(1+.5*rim[...,None])+lin*np.array([.022,.013,.009],np.float32)
bg=np.array([.0011,.0007,.0006],np.float32)+np.exp(-(d/330)**2)[...,None]*np.array([.0012,.006,.018],np.float32); bg=np.broadcast_to(bg,a.shape).copy()
c=t[870:H,110:545]**2.2; h,w=c.shape[:2]; x0,y0=70,H-h; f=np.clip(np.minimum(np.minimum(X[:h,:w]/40,(w-X[:h,:w])/14),Y[:h,:w]/30),0,1); hand=(X[:h,:w]+110>505)&(Y[:h,:w]+870<985); f=np.where(hand,0,f)[...,None]
bg[y0:H,x0:x0+w]+=c*f*1.1; o=bg*(1-al[...,None])+n*al[...,None]
g=np.zeros_like(a); g[y0:H,x0:x0+w]=np.clip(c-.4,0,1)*f*np.array([.30,.62,1.0],np.float32); o+=cv2.GaussianBlur(g,(0,0),75)*1.3+cv2.GaussianBlur(g,(0,0),20)*.45
o=np.clip(o,0,1)**(1/2.2)+np.random.default_rng(1).normal(0,.006,(H,W,1)); cv2.imwrite(D+"poet_night.jpg",(np.clip(o,0,1)*255).astype(np.uint8),[1,95]); cv2.imwrite(D+"poet_night_m.png",(al*255).astype(np.uint8))
