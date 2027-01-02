"""A night picture that is too dark for a phone: lifts the dark and middle tones, keeps black black and the lights as they are.  python3 lift.py <folder with f_0001.jpg ..> <first> <pictures> [strength 1.0]"""
import cv2,numpy as np,sys
D,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); k=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
for f in range(n):
    p=f"{D}/f_{a+f:04d}.jpg"; im=cv2.imread(p).astype(np.float32)/255; l=im.max(2); b=cv2.GaussianBlur(l,(0,0),12); g=1+k*1.15*np.exp(-b/.28)*np.clip(l/.035,0,1); cv2.imwrite(p,(np.clip(im*g[...,None],0,1)*255).astype(np.uint8),[1,95])
