"""look3d: glow (bloom), warm colour grading and a soft dark edge on the finished picture, before captions. Since 2026-12-29, Ajiv asked about these effects.
Switched on per video in spec.json: "look":{"bloom":0.5,"warm":0.6,"vig":0.22}   (missing = picture stays as it is). Test on one picture: python3 look3d.py in.jpg out.jpg"""
from PIL import Image,ImageFilter,ImageChops,ImageEnhance
_c={}
def grade(im,L):
    if not L: return im
    b,w,v=L.get("bloom",.5),L.get("warm",.6),L.get("vig",.22); W,H=im.size; k=W/1080
    if b:   # only light parts glow, in two sizes
        s=im.resize((W//4,H//4),Image.BILINEAR).point([max(0,min(255,int((x-176)*2.6))) for x in range(256)]*3)
        g=ImageChops.screen(s.filter(ImageFilter.GaussianBlur(5*k)),s.filter(ImageFilter.GaussianBlur(20*k)).point(lambda x:int(x*.8))).point(lambda x:int(x*b)).resize((W,H),Image.BICUBIC); im=ImageChops.screen(im,g)
    if w:   # soft S curve, warm lights, cool shadows
        def lut(c):
            o=[]
            for x in range(256): u=x/255; y=u+(.10*(u*u*(3-2*u)-u)); hi=u*u; lo=(1-u)**2*u*3; o.append(max(0,min(255,int(255*(y+w*(hi*(.030,.006,-.045)[c]+lo*(-.012,.0,.016)[c]))+.5))))
            return o
        im=ImageEnhance.Color(im.point(lut(0)+lut(1)+lut(2))).enhance(1+.10*w)
    if v:
        if (W,H,v) not in _c:
            m=Image.new("L",(54,96)); m.putdata([int(255*(1-v*max(0,min(1,(((x-26.5)/54*1.1)**2+((y-47.5)/96*1.35)**2)**.5*1.45-.42))**1.4)) for y in range(96) for x in range(54)]); _c[W,H,v]=Image.merge("RGB",[m.resize((W,H),Image.BICUBIC)]*3)
        im=ImageChops.multiply(im,_c[W,H,v])
    return im
if __name__=="__main__":
    import sys; grade(Image.open(sys.argv[1]).convert("RGB"),{"bloom":.5,"warm":.6,"vig":.22}).save(sys.argv[2],quality=92)
