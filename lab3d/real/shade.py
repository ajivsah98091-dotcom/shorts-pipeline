"""Mahadev only as a silhouette: everything dark becomes really dark, small shines inside it vanish, so that no face can be read against the light. The dark blue sky stays.
python3 shade.py <folder with f_0001.jpg ..> <first> <pictures>"""
import cv2,numpy as np,sys
D,a,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))
for f in range(n):
    p=f"{D}/f_{a+f:04d}.jpg"; im=cv2.imread(p).astype(np.float32)/255; m=cv2.GaussianBlur(im,(0,0),1.6); l=m.max(2); u=np.clip((l-.30)/.26,0,1); u=u*u*(3-2*u)
    sky=np.clip(((m[...,0]-m[...,2])/np.maximum(m[...,0],.02)-.40)/.12,0,1)*np.clip((m[...,0]-.07)/.05,0,1); u=np.maximum(u,sky)
    near=cv2.morphologyEx(u,cv2.MORPH_OPEN,K); near=cv2.dilate(near,np.ones((9,9))); s=.10+.90*cv2.GaussianBlur(np.minimum(u,near),(0,0),1.2); cv2.imwrite(p,(np.clip(im*s[...,None],0,1)*255).astype(np.uint8),[1,95])
