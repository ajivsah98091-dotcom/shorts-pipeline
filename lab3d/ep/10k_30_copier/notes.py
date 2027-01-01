"""Invented notes (own designs): animals and things instead of people, no country, no bank, no signature. Ring layout is random, not the real pattern.
1 mm = 40 px. Writes note_<name>_{front,back,rings}.png, page.png, page_rings.png"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
K=2; W,H=3120,1320; F="/System/Library/Fonts/Supplemental/"
def sc(v): return [sc(q) for q in v] if isinstance(v,(list,tuple)) else v*K
class Dr:      # draws in base units, K times larger on the picture
    def __init__(s,im): s.d=ImageDraw.Draw(im)
    def line(s,p,fill,width=2): s.d.line([tuple(q) for q in sc(p)] if isinstance(p[0],(tuple,list)) else sc(p),fill=fill,width=max(1,round(width*K)))
    def rect(s,p,**k): k["width"]=round(k.get("width",1)*K); s.d.rectangle(sc(p),**k)
    def ell(s,p,**k): k["width"]=round(k.get("width",1)*K); s.d.ellipse(sc(p),**k)
    def text(s,xy,t,f,size,fill,i=0,st=0,bg=None): s.d.text(sc(xy),t,font=ImageFont.truetype(F+f,round(size*K),index=i),fill=fill,anchor="mm",stroke_width=round(st*K),stroke_fill=bg)
def paper(seed,tint):
    r=np.random.default_rng(seed); y,x=np.mgrid[0:H*K,0:W*K].astype("float32")/K; g=np.exp(-(((x-W*.5)/900.)**2+((y-H*.5)/620.)**2))
    b=np.array([234,230,207.],"float32")+g[...,None]*np.array(tint,"float32"); b+=r.normal(0,3,(H*K,W*K,1)); im=Image.fromarray(b.clip(0,255).astype("uint8")); d=Dr(im)
    for _ in range(420):
        x0,y0,a=r.uniform(0,W),r.uniform(0,H),r.uniform(0,6.3); d.line([x0,y0,x0+22*math.cos(a),y0+22*math.sin(a)],[(170,60,60),(60,80,150),(150,140,110)][r.integers(3)],1.5)
    return im
def rose(d,cx,cy,R,k,n,col,w=2,amp=.16,inner=.25,sx=1):
    for j in range(n):
        f=inner+(1-inner)*j/(n-1); d.line([(cx+sx*R*f*(1+amp*math.sin(k*a+j*.55))*math.cos(a),cy+R*f*(1+amp*math.sin(k*a+j*.55))*math.sin(a)) for a in [t/720*2*math.pi for t in range(721)]],col,w)
def frame(d,ink):
    d.rect([60,60,W-60,H-60],outline=ink,width=10); d.rect([150,150,W-150,H-150],outline=ink,width=5)
    for y in(105,H-105):
        for j in range(6): d.line([(x,y+32*math.sin(x/38+j*math.pi/3)) for x in range(70,W-70,6)],ink,1.6)
    for x in(105,W-105):
        for j in range(6): d.line([(x+32*math.sin(y/38+j*math.pi/3),y) for y in range(70,H-70,6)],ink,1.6)
# ---- engraved pictures: a grey picture turned into lines of changing width
def motif(name,s=1000):
    im=Image.new("L",(s,s),60); d=ImageDraw.Draw(im); q=lambda *a:[v*s/100 for v in a]
    P=lambda pts,c: d.polygon([(x*s/100,y*s/100) for x,y in pts],fill=c)
    if name=="cat":
        d.ellipse(q(18,72,82,130),fill=120); P([(24,44),(25,10),(47,27)],165); P([(76,44),(75,10),(53,27)],165); P([(28,36),(29,18),(41,28)],95); P([(72,36),(71,18),(59,28)],95)
        d.ellipse(q(20,22,80,80),fill=190); im=im.filter(ImageFilter.GaussianBlur(s*.008)); d=ImageDraw.Draw(im)
        d.ellipse(q(36,54,64,77),fill=238)
        for x in(36,64):
            d.ellipse(q(x-8,40,x+8,54),fill=250); d.ellipse(q(x-3,40.5,x+3,53.5),fill=5); d.ellipse(q(x-1.5,42.5,x+1,45),fill=255); d.arc(q(x-8.6,39.3,x+8.6,55),180,360,fill=5,width=s//70)
        P([(46,57),(54,57),(50,62)],20); d.line(q(50,62,50,66),fill=10,width=s//90)
        d.arc(q(42,60,50,69),10,170,fill=10,width=s//80); d.arc(q(50,60,58,69),10,170,fill=10,width=s//80)
        for a,b in((58,55),(62,62),(66,69)): d.line(q(38,a,10,b),fill=252,width=s//130); d.line(q(62,a,90,b),fill=252,width=s//130)
        for x in(43,50,57): d.line(q(x,24,50+(x-50)*.7,34),fill=70,width=s//45)
        P([(50,84),(32,76),(32,93)],30); P([(50,84),(68,76),(68,93)],30); d.ellipse(q(46,80,54,88),fill=10)
    if name=="teapot":
        d.ellipse(q(24,36,76,82),fill=185); P([(70,52),(90,34),(95,38),(74,70)],165); d.arc(q(6,42,34,74),60,300,fill=165,width=s//16); d.ellipse(q(36,29,64,42),fill=130); d.ellipse(q(45,21,55,31),fill=210); d.rectangle(q(36,80,64,85),fill=120); d.ellipse(q(33,42,50,58),fill=240)
        im=im.filter(ImageFilter.GaussianBlur(s*.008))
    if name=="boat":
        P([(52,10),(52,66),(20,66)],225); P([(56,20),(56,66),(84,66)],190); P([(14,70),(88,70),(74,86),(28,86)],130); d.rectangle(q(52,8,55,72),fill=10)
        for y in(88,93,98): d.line([(x*s/100,(y+1.5*math.sin(x/4+y))*s/100) for x in range(0,101)],fill=200,width=s//60)
        im=im.filter(ImageFilter.GaussianBlur(s*.004))
    if name=="hill":
        d.ellipse(q(58,14,80,36),fill=250); P([(0,86),(36,26),(66,86)],170); P([(36,26),(27,42),(36,38),(45,44)],245); P([(38,86),(70,46),(104,86)],125); d.rectangle(q(0,84,100,100),fill=90); im=im.filter(ImageFilter.GaussianBlur(s*.005))
    a=np.asarray(im).astype("float32")/255; y,x=np.mgrid[0:s,0:s]; a=a*(1-.28*((x/s-.38)**2+(y/s-.35)**2)**.5*1.6) if name=="cat" else a
    ln=lambda u,p:.5+.5*np.cos(u*2*math.pi/p); bend=10*np.sin(x/s*7)+14*np.cos(y/s*5)
    m=ln(y+bend,s/85)>a*1.22+.02; m|=(a<.42)&(ln(x*.7+y*.7+bend,s/85)>a*2.3)
    return Image.fromarray((m*255).astype("uint8")).resize((s*2,s*2),Image.LANCZOS)
def back_rest(x,y,cx,cy,pts,gap): return all(math.hypot(x-a,y-b)>gap for a,b in pts) and not(abs(x-cx)<560 and abs(y-cy)<320) and math.hypot(x-360,y-330)>240 and math.hypot(x-W+360,y-H+330)>240
R0=22     # ring: about 1.1 mm across
FIVE=[(0,0),(112,62),(232,8),(322,104),(180,168)]     # own random layout
def zeros(d,g,pts,gold,tens):
    for x,y in pts:
        d.text((x-R0-15-(16 if len(tens)>1 else 0),y),tens,"Georgia Bold.ttf",62,gold); d.ell([x-R0,y-R0,x+R0,y+R0],outline=gold,width=8.5); g.ell([x-R0-1,y-R0-1,x+R0+1,y+R0+1],outline=255,width=10.5)
def make(name,num,sign,pic,ink,gold,tint,seed,word):
    random.seed(seed); cx,cy=W/2,H/2; soft=tuple(int(a*.35+150) for a in ink); bg=(236,232,208); tens=num[:-1]
    for side in("front","back"):
        im=paper(seed+(side=="back"),tint); d=Dr(im); gl=Image.new("L",(W*K,H*K),0); g=Dr(gl)
        for i in range(46): d.line([(x,170+i*22+20*math.sin(x/210+i*.35)) for x in range(155,W-150,12)],soft,1.5)
        frame(d,ink)
        if side=="front":
            d.ell([cx-480,cy-480,cx+480,cy+480],fill=(226,226,200),outline=ink,width=9); rose(d,cx,cy,425,24,7,gold,5,.05,.86)
            r=365; p=motif(pic).resize((r*2*K,r*2*K),Image.LANCZOS); m=Image.new("L",p.size,0); ImageDraw.Draw(m).ellipse([0,0,p.size[0]-1,p.size[1]-1],fill=255); base=Image.new("RGB",p.size,(232,229,206)); base.paste(ink,(0,0),p); im.paste(base,(int((cx-r)*K),int((cy-r)*K)),m); d=Dr(im); d.ell([cx-r,cy-r,cx+r,cy+r],outline=ink,width=8)
            for x in(590,W-590): rose(d,x,cy+10,250,9,16,soft,2.5,.12,.3,1.3); d.text((x,cy),sign+num,"Bodoni 72.ttc",(470 if len(sign+num)<3 else 350),ink,2,12,bg)
            d.text((590,250),word,"Copperplate.ttc",96,ink,1,9,bg); d.text((W-590,H-250),"SAMPLE  NOTE","Copperplate.ttc",76,ink,1,9,bg)
            zeros(d,g,[(900+a*.9,1010+b*.55) for a,b in FIVE],gold,tens) if name!="us" else None
        else:
            rose(d,cx,cy,330,16,30,ink,2.6,.12,.14,1.55); d.text((cx,cy),word,"Bodoni 72.ttc",250,ink,2,16,bg)
            for x,y in((360,330),(W-360,H-330)): d.text((x,y),num,"Bodoni 72.ttc",330,ink,2,10,bg)
            ox,oy=560,900; pts=[(ox+a,oy+b) for a,b in FIVE]; n=0
            while n<6000 and len(pts)<46:
                x,y=random.uniform(235,W-235),random.uniform(215,H-215); n+=1
                if back_rest(x,y,cx,cy,pts,150) and not(ox-120<x<ox+440 and oy-120<y<oy+290): pts.append((x,y))
            zeros(d,g,pts,gold,tens)
        im.save(f"note_{name}_{side}.jpg",quality=93); gl.resize((W,H),Image.LANCZOS).save(f"note_{name}_{side}_rings.png")
import sys; w_=sys.argv[1]
if w_=='us': make("us","20","","cat",(34,62,48),(212,150,22),(-26,-4,-34),4,"TWENTY")
if w_=='eu': make("eu","50","€","boat",(28,52,110),(225,140,20),(-34,-20,6),7,"FIFTY")
if w_=='gb': make("gb","10","£","teapot",(120,48,34),(214,138,16),(4,-26,-34),11,"TEN")
if w_=='xx': make("xx","100","","hill",(86,40,104),(216,146,20),(-14,-34,2),15,"HUNDRED")
if w_=='rest':
    # the plain page with only five rings; 1700 x 1200 tenths of mm -> 30 px per mm
    w,h=5100,3600; r=np.random.default_rng(5); a=np.full((h,w,3),(240,238,232.),"float32")+r.normal(0,2.2,(h,w,1)); im=Image.fromarray(a.clip(0,255).astype("uint8")); g=Image.new("L",(w,h),0); d=ImageDraw.Draw(im); e=ImageDraw.Draw(g)
    for x,y in FIVE: X,Y=w/2+(x-165)*4.4,h/2+(y-84)*4.4; q=105; d.ellipse([X-q,Y-q,X+q,Y+q],outline=(196,72,0),width=46); e.ellipse([X-q-1,Y-q-1,X+q+1,Y+q+1],outline=255,width=48)
    im.save("page.jpg",quality=94); g.save("page_rings.png")
    # macro print, 300 px per mm, 15 x 13 mm: paper, fine lines, the small gold 2s; the rings are real geometry on top
    M=300; w,h=15*M,20*M
    for nm,two in(("macro20",1),("macro0",0)):
        b=np.zeros((h,w,3),"float32")+np.array([222,229,190.],"float32"); im=Image.fromarray((b+r.normal(0,2,(h,w,1))).clip(0,255).astype("uint8")); d=ImageDraw.Draw(im)
        for k in range(-4,40): d.line([(x,k*.55*M+M*.35*math.sin(x/M/5+k*.35)) for x in range(0,w,20)],fill=(186,200,164),width=9)
        if two:
            f=ImageFont.truetype(F+"Georgia Bold.ttf",int(62/40*M))
            for x,y in FIVE: d.text((w/2+((x-165-37)/40)*M,h/2+((y-84)/40)*M),"2",font=f,fill=(206,142,16),anchor="mm")
        im.save(nm+".jpg",quality=93)
    # wall calendar
    im=Image.new("RGB",(1400,2000),(244,241,232)); d=ImageDraw.Draw(im); p=motif("hill").resize((1240,1240)).crop((0,150,1240,1000)); base=Image.new("RGB",p.size,(232,229,206)); base.paste((40,84,58),(0,0),p); im.paste(base,(80,90)); ft=lambda n,z,i=0:ImageFont.truetype(F+n,z,index=i)
    d.text((700,1040),"ENGLAND",font=ft("Copperplate.ttc",110,1),fill=(40,60,50),anchor="mm"); d.text((700,1290),"2002",font=ft("Bodoni 72.ttc",470,2),fill=(170,36,28),anchor="mm")
    for k in range(31): d.text((170+k%7*177,1560+k//7*88),str(k+1),font=ft("Georgia.ttf",62),fill=(170,36,28) if k%7==6 else (50,50,50),anchor="mm")
    im.save("calendar.jpg",quality=93)
