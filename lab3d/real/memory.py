"""A picture that is remembered: soft glow, a little gold, dark edge.  python3 memory.py <folder with f_0001.jpg ..> <first> <pictures>"""
import cv2,numpy as np,sys
D,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
for f in range(n):
    p=f"{D}/f_{a+f:04d}.jpg"; im=cv2.imread(p).astype(np.float32)/255; H,W=im.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); hi=np.clip(im-.42,0,1); g=cv2.GaussianBlur(hi,(0,0),38)*1.5+cv2.GaussianBlur(hi,(0,0),9)*.7; o=1-(1-im)*(1-np.clip(g,0,1)); l=o.mean(2,keepdims=True); o=l+(o-l)*.72; o=o*np.array([.86,1.0,1.10],np.float32)*1.06; r=((xx-W/2)/(W/2))**2*.55+((yy-H/2)/(H/2))**2*.45; v=np.clip(1-.62*np.clip(r-.18,0,1)**1.1,0,1)[...,None]; fl=1+.35*max(0,1-f/5); o=o*v*fl; cv2.imwrite(p,(np.clip(o,0,1)*255).astype(np.uint8),[1,95])
