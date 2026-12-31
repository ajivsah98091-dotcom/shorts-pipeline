"""Hot air over the ground: python3 heat.py <folder with f_0001.jpg ..> <first> <pictures>   strongest at the horizon, changes the files"""
import cv2,numpy as np,sys
D,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rng=np.random.default_rng(3); base=rng.standard_normal((900,240)).astype(np.float32)
A=cv2.GaussianBlur(base,(0,0),3.2); B=cv2.GaussianBlur(base[::-1].copy(),(0,0),5.5); A/=A.std(); B/=B.std()
for f in range(n):
    p=f"{D}/f_{a+f:04d}.jpg"; im=cv2.imread(p); H,W=im.shape[:2]; y=int(f*5.2); g=lambda M,s:cv2.resize(M[int(y*s):int(y*s)+270],(W,H),interpolation=cv2.INTER_CUBIC)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); w=np.exp(-((yy/H-.62)/.24)**2)*W/1920; dx=g(A,1)*3.2*w+g(B,.6)*2.3*w; dy=g(B,1)*2.0*w
    cv2.imwrite(p,cv2.remap(im,xx+dx,yy+dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),[1,95])
