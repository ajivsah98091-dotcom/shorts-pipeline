"""LONG 01, part 6: which one is better, pull out a brick, two cities in one wall. Sets along x: 0 two models, 200 earthquake, 400 fire, 600 tornado, 700 roof flies, 800 strap, 900 brick house, 1000 the wall close, 1100 the bricks fall, 1300 half London half Chicago."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from long01 import *
END=37.708-1/24; q=random.Random(6)
CUT=[3.00,6.55,9.00,12.50,14.95,18.05,21.90,23.65,25.10,26.60,29.85,32.00,34.30]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13=CUT; brickobj()
# ================= A: two models on a table (x=0) =================
AA=[(0,c1)]; X=0
with Set(*AA):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cTl",0)
    mw=whouse(6.0,4.6,2.8,2.2,"fresh","shin","whtz","oakbz","pane",True,(-2.0,2.0),True).mesh("mw"); 
    def bh(w=6.0,d=4.6,h=2.8,g=2.2):
        b=B(); b.box(0,0,(h+.3)/2,w,d,h+.3,"bred"); b.prismx([(-d/2,h+.3),(d/2,h+.3),(0,h+.3+g)],-w/2,w/2,"bred"); roof(b,w,d,h+.3,g,"slate",trim="whtx"); door(b,0,-d/2-.02,.3,m="doorU"); [win(b,x,-d/2-.01,1.85,.95,1.25,-1,"whtz","pane",bars=(1,2)) for x in(-2.0,2.0)]; [win(b,s*(w/2+.01),y,1.85,.85,1.2,s,"whtz","pane","y",(1,2)) for s in(-1,1) for y in(-1.1,1.1)]; b.box(w*.3,.25,h+.3+g*.95,.8,.8,g*1.15,"bred"); return b
    mb=bh().mesh("mb"); 
    for i,(me,x) in enumerate(((mw,-.36),(mb,.36))):
        tt=empty("tt%d"%i,(X+x,0,.03)); ds=cyl("dsk",(0,0,-.005),.30,.03,"oldx",n=48); ds.parent=tt; o=inst("md",me,(0,0,.012),0,.072); o.parent=tt; keys(tt,"rotation_euler",[(0,(0,0,(-.9,.9)[i])),(2.2,(0,0,(.35,-.35)[i])),(c1,(0,0,(.55,-.55)[i]))]); keys(tt,"location",[(0,(X+x,0,.03)),(1.02+.10*i,(X+x,0,.03)),(1.22+.1*i,(X+x,0,.09)),(1.40+.1*i,(X+x,0,.03))]); snd("wood" if i==0 else "stone",1.40+.1*i,.8)
snd("creak",.25,.5)
# ================= B: the earth shakes (x=200) =================
BB=[(c1,c2)]; X=200
with Set(*BB):
    SH=empty("SH",(X,0,0)); G=[]; g_=B(); g_.box(0,10,-.05,200,140,.10,"meadow"); g_.obj("grd",bev=0).parent=SH; o=inst("wh",mw,(0,3.4,0)); bevel(o,.008); HE_=empty("HE",(0,0,0)); 
    # the light house bends a little and comes back: lattice by shearing three slices is not needed, the whole house tilts from its base
    o.parent=HE_; HE_.parent=SH; tr=[tree_(i%3) for i in range(3)]; TT=[]
    for i,(x,y,s) in enumerate(((-8.5,8,1.5),(-5.6,12,1.4),(7.4,9,1.6),(11,13,1.5),(-13,14,1.6),(3,16,1.5),(16,10,1.4))): t=inst("tq",tr[i%3],(x,y,0),i,s); t.parent=SH; TT.append(t)
    b=B(); [b.box(5.2+i*.5,.6,.42,.09,.03,.8,"whtz") for i in range(14)]; [b.box(8.5,.62,z,7,.03,.07,"whtx") for z in(.25,.62)]; b.obj("fn",bev=.004).parent=SH; ts=c1+.45; te=c1+3.0
    for f in range(fr(c1),fr(c2)+1):
        t=(f-1)/FPS; u=max(0,min(1,(t-ts)/.35))*max(0,min(1,(te-t)/.6)); SH.location=(X+.16*u*math.sin(t*31),.05*u*math.sin(t*23+1),.045*u*math.sin(t*37)); SH.keyframe_insert("location",frame=f); HE_.rotation_euler=(.008*u*math.sin(t*25),.050*u*math.sin(t*17),0); HE_.keyframe_insert("rotation_euler",frame=f)
        for i,x in enumerate(TT): x.rotation_euler=(0,.07*u*math.sin(t*15+i),i); x.keyframe_insert("rotation_euler",frame=f)
    # a crack runs through the grass
    P=[(-9+i*.9,-.9+.45*math.sin(i*1.9)+.05*i,.0) for i in range(22)]
    for i,(a,c) in enumerate(zip(P,P[1:])): b=B(); w1=.05+.10*math.sin(PI*i/21); w2=.05+.10*math.sin(PI*(i+1)/21); b.poly([(a[0],a[1]-w1,.004),(c[0],c[1]-w2,.004),(c[0],c[1]+w2,.004),(a[0],a[1]+w1,.004)],[(0,1,2,3)],"hole"); o=b.obj("crk",bev=0); o.parent=SH; visible(o,[(ts+.10+.035*i,c2)])
    for i in range(9): o=box("tile",(0,0,0),(.36,.24,.04),"shinx",.008); t=ts+.5+.2*i; x=-2.6+.65*i; o.parent=SH; lk(o,[(t,(x,.75,3.25)),(t+.62,(x+.1,.20,.05)),(t+.70,(x+.1,.12,.12)),(t+.80,(x+.12,.05,.05))],"QUAD"); keys(o,"rotation_euler",[(t,(.7,0,0)),(t+.62,(3,1,.4)),(t+.8,(3.14,0,.6))]); visible(o,[(t,c2)]); snd("china" if i%2 else "wood_light",t+.62,.5) if i%2==0 else None
snd("ground",ts,1.2,pitch=.5); snd("ground",ts+.7,1,pitch=.45); snd("creak",ts+.35,1,pitch=.7); snd("creak",ts+1.2,1,pitch=.8); snd("ground",ts+1.5,.9,pitch=.5); snd("dishes",ts+.9,.7)
# ================= C: a city fire (x=400) =================
CC=[(c2,c3)]; X=400
with Set(*CC):
    ground("gc",(X,10,0),200,140,"dirt"); BM=bhouse(6.2,6,3,2,wall="bred",dr="doorU"); BM.obj("bh",(X,4.0,0),bev=.008); CH=[chouse(5,7.5,2,i,m,lit=.6).mesh("ch%d"%i) for i,m in enumerate(("fresh","old","butter"))]
    for i,(x,y) in enumerate(((-6.6,4.6),(6.6,4.6),(-12.4,4.8),(12.4,4.8),(-18,5),(18,5))): inst("cf",CH[i%3],(X+x,y,0)); fire([(X+x+dx,y-3.95,z,1) for dx in(-1.7,-.6,.5,1.6) for z in(2.4,4.8)],1.9,CC,k=2,seed=i); fire([(X+x+dx,y-1.5,6.4,1.2) for dx in(-1.2,0,1.2)],2.4,CC,k=2,seed=i+9); smoke(X+x,y,8,CC,n=10,h=9,s=2.8,col="black",w=2,drift=(1.5,0),seed=i); firelight(X+x*.9,-1.8,3.4,900,CC,.8,i)
    sparks(X,1.0,3,CC,n=260,r0=6.5,r=.032,up=2.4,seed=3,wind=1.2); 
    for i in range(12):   # burning pieces hit the brick and go out
        t=c2-.2+.21*i; x=q.uniform(-2.4,2.4); z=q.uniform(2.2,6.8); o=ball("em",(0,0,0),.06,"ember",(1.4,1,.8),10); sd=-1 if i%2 else 1; lk(o,[(t,(X+sd*6,-2.2,z+1.2)),(t+.34,(X+x,.94,z)),(t+.85,(X+x+.1*sd,.80,z-2.0))],"LINEAR"); keys(o,"scale",[(t+.34,(1,1,1)),(t+.8,(.05,.05,.05))]); visible(o,[(max(c2,t),min(c3,t+.85))])
snd("wood_heavy",c2+.9,1,pitch=.55); snd("glass_heavy",c2+1.5,.8)
# ================= D: a really strong tornado (x=600) =================
DD=[(c3,c4)]; X=600
def tornado(loc,sp,H=26,seed=0,k=1.0,col="dark"):
    smoke(0,0,-900,[(-2,-1.9)],n=1,col=col); q=random.Random(seed); T=empty("TOR",loc); R_=lambda u:(.8+6.5*u**1.7)*k
    for j in range(4):
        e=empty("tr%d"%j,(0,0,0)); e.parent=T
        for i in range(36): u=(i+q.random())/36; a=i*2.4+j; r=R_(u)*q.uniform(.45,.85); o=bpy.data.objects.new("sm",_puffs(col)[i%3]); C.objects.link(o); o.visible_shadow=False; o.parent=e; o.location=(r*math.cos(a)+1.6*math.sin(u*3.2)*k,r*math.sin(a),H*u); o.scale=(R_(u)*.62+.35,R_(u)*.62+.35,H/36*1.6+R_(u)*.12); o.rotation_euler=(0,.2,a); visible(o,sp)
        [keys(e,"rotation_euler",[(a,(0,0,j)),(b_,(0,0,j+(b_-a)*(5.5+j*1.3)))],"LINEAR") for a,b_ in sp]
        for i in range(26): u=q.random()**1.6; a=q.uniform(0,6.28); r=R_(u)*q.uniform(1.0,1.6)+.6; o=box("db",(r*math.cos(a),r*math.sin(a),H*u*.7+.3),(q.uniform(.2,.9),.08,q.uniform(.1,.3)),q.choice(("oldx","charx","freshx","shinx")),0,rot=(q.uniform(0,3),q.uniform(0,3),a)); o.parent=e; visible(o,sp)
    return T
import long01 as L1
def _puffs(col): return L1._SM[col]
with Set(*DD):
    ground("gd",(X,20,0),300,200,"meadow"); forest(X-60,X+60,24,60,60,DD,"leaf",(1.1,1.7),4); T=tornado((X+13,24,0),DD,30,2,1.15); lk(T,[(c3,(X+17,24,0)),(c4,(X+8.5,16,0))]); w,d,h=7.2,5.4,3.0; b=B(); b.box(0,d/2,h/2,w,.24,h,"bred"); b.box(-w/2,0,h/2,.24,d,h,"bred"); b.box(w/2,0,h*.32,.24,d,h*.64,"bred"); b.box(0,0,.05,w,d,.1,"oldx"); b.prismx([(-d/2,h),(d/2,h),(0,h+2.2)],-w/2-.12,-w/2+.12,"bred"); r=B(); roof(r,w*.62,d,h,2.2,"slate",.3,trim="whtx"); b.add(r,(-w*.19,0,0)); b.box(-1.0,1.2,.45,1.9,.85,.5,"cRd"); b.box(-1.0,1.6,.85,1.9,.2,.6,"cRd"); b.box(1.7,1.9,1.0,.9,.4,1.9,"oakbz"); b.obj("obh",(X,3.6,0),bev=.01)
    tf=c3+1.45   # the front wall falls out in pieces
    for i,(a,c) in enumerate(((-3.6,-1.3),(-1.3,1.1),(1.1,3.6))):
        e=empty("fw%d"%i,(X,3.6-d/2,0)); b=B(); cx=(a+c)/2; ww=c-a-.02
        if i==1: b.box(cx-ww*.5+.30,0,(h-.6)/2,.6,.24,h-.6,"bred"); b.box(cx+ww*.5-.30,0,(h-.6)/2,.6,.24,h-.6,"bred"); b.box(cx,0,h-.3,ww,.24,.6,"bred"); door(b,cx,-.12,.1,1.1,2.1,m="doorU")
        else: b.box(cx,0,.5,ww,.24,1.0,"bred"); b.box(cx,0,h-.3,ww,.24,.6,"bred"); [b.box(cx+s*(ww/2-.30),0,(1.0+h-.6)/2,.6,.24,h-1.6,"bred") for s in(-1,1)]; win(b,cx,-.12,1.7,ww-1.25,1.35,-1,"whtz","pane",bars=(1,1))
        b.obj("fwo",bev=.01).parent=e; t=tf+(.30,.0,.16)[i]; keys(e,"rotation_euler",[(c3,(0,0,0)),(t-.3,(0,0,0)),(t-.1,(-.05,0,0)),(t+.02,(.06,0,0)),(t+.62,(1.52,0,.04*(i-1))),(t+.72,(1.47,0,.04*(i-1))),(t+.8,(1.52,0,.04*(i-1)))],"QUAD"); easein(e); snd("stone",t+.62,1.4,pitch=.5); snd("stone",t+.75,1,pitch=.7)
    for i in range(40): bb=B(); bb.box(0,0,0,.24,.12,.09,"bricksolid%d"%(i%3)); o=bb.obj("lb",bev=.004); t=tf+q.uniform(.2,.75); x=X+q.uniform(-3.4,3.4); a=(x,.9,q.uniform(1.2,2.9)); e_=(x+q.uniform(-.6,.6),q.uniform(-4.4,-1.4),.05); lk(o,[(t,a),(t+.45,e_),(t+.55,(e_[0],e_[1]-.2,.16)),(t+.65,(e_[0],e_[1]-.35,.05))],"QUAD"); keys(o,"rotation_euler",[(t,(0,0,0)),(t+.65,(q.uniform(3,6),q.uniform(1,4),q.uniform(0,4)))]); visible(o,[(t,c4)])
    smoke(X,-.5,.2,[(tf+.62,c4)],n=22,h=1.8,s=1.5,col="grey",w=3.6,per=1.5,drift=(1.6,-.8),fade_in=(tf+.6,tf+.75)); 
    for i in range(26): o=box("lv",(0,0,0),(.12,.09,.006),("fol3","cOc","foli")[i%3],0); z=q.uniform(.4,5); y=q.uniform(-4.5,0); t=c3+q.uniform(-1,3.2); lk(o,[(t+.1*k,(X-9+1.9*k,y+.3*math.sin(k+i),z+.35*math.sin(k*1.1+i))) for k in range(11)],"LINEAR"); keys(o,"rotation_euler",[(t,(0,0,0)),(t+1.0,(9,7,5))],"LINEAR"); visible(o,[(max(c3,t),min(c4,t+1.0))]) if t+1.0>c3+.05 and t<c4-.05 else visible(o,[(-1,-.5)])
snd("creak",c3+1.1,1,pitch=.7); snd("wind",c3+.02,.9,dur=3.4)
# ================= E: the roof goes (x=700) =================
EE=[(c4,c5)]; X=700
with Set(*EE):
    ground("ge",(X,20,0),300,200,"meadow"); forest(X-60,X+60,20,60,60,EE,"leaf",(1.1,1.7),5); w,d,h,g_=6.2,4.8,2.8,2.2; b=B(); clap(b,w,d,.30,h,"wht",.17); b.box(0,0,.14,w+.1,d+.1,.36,"bstone"); door(b,0,-d/2-.03,.3,m="doorU"); [win(b,x,-d/2-.02,1.85,.95,1.25,-1,"whtz","pane",bars=(1,1)) for x in(-2.0,2.0)]; [win(b,s*(w/2+.02),y,1.85,.85,1.2,s,"whtz","pane","y",(1,1)) for s in(-1,1) for y in(-1.1,1.1)]; b.obj("wl",(X,3.6,0),bev=.008)
    r=B(); roof(r,w,d,0,g_,"slate",.32,trim="whtx"); r.prismx([(-d/2,0),(d/2,0),(0,g_-.05)],-w/2-.02,w/2+.02,"whty"); RF=empty("RFE",(X,3.6,3.1)); r.obj("rf",bev=.006).parent=RF; t0=c4+.55; lk(RF,[(c4,(X,3.6,3.1)),(t0,(X,3.6,3.1)),(t0+.18,(X,3.6,3.32)),(t0+.34,(X,3.6,3.14)),(t0+.52,(X,3.6,3.42)),(t0+1.0,(X+1.2,4.2,5.3)),(c5,(X+6.5,8,9.6))]); keys(RF,"rotation_euler",[(t0,(0,0,0)),(t0+.18,(.05,-.03,0)),(t0+.34,(0,0,0)),(t0+.52,(.09,-.05,0)),(t0+1.0,(.35,-.30,.15)),(c5,(.9,-1.0,.6))]); T=tornado((X-16,34,0),EE,30,5,1.0); lk(T,[(c4,(X-18,36,0)),(c5,(X-9,30,0))])
    for i in range(34): o=box("lv",(0,0,0),(.13,.09,.006),("fol3","cOc","foli","oldx")[i%4],0); z=q.uniform(.4,5); y=q.uniform(-4.0,1); t=c4+q.uniform(-1,2.2); lk(o,[(t+.1*k,(X-9+1.9*k,y+.3*math.sin(k+i),z+.35*math.sin(k*1.1+i))) for k in range(11)],"LINEAR"); keys(o,"rotation_euler",[(t,(0,0,0)),(t+1.0,(9,7,5))],"LINEAR"); visible(o,[(max(c4,t),min(c5,t+1.0))]) if t+1.0>c4+.05 and t<c5-.05 else visible(o,[(-1,-.5)])
snd("creak",t0-.1,1.1,pitch=.6); snd("wood_heavy",t0+.34,1.2,pitch=.7); snd("plank",t0+.6,1.2,pitch=.6)
# ================= F: the little strap (x=800) =================
FF=[(c5,c6)]; X=800
with Set(*FF):
    b=B(); [b.box(X+k*.60,0,-.45,.05,.12,1.0,"freshz") for k in(-2,-1,0,1,2)]; b.box(X,0,.075,4.4,.13,.05,"freshx"); b.box(X,0,.125,4.4,.13,.05,"freshx"); [b.box(X,.075,-.88+i*.19,4.4,.02,.18,"oldx") for i in range(6)]; b.obj("wallf",bev=.004); R3=empty("R3",(X,0,.15)); b=B()
    for k in(-2,-1,0,1,2): b.bar((k*.60+.052,-.62,-.29),(k*.60+.052,1.3,.62),.05,.14,"freshx")
    [b.bar((-2.0,-.55+i*.30,-.16+i*.142),(2.0,-.55+i*.30,-.16+i*.142),.27,.02,"oldx") for i in range(3,6)]; b.obj("raf",bev=.004).parent=R3; tg0=c5+.75
    lk(R3,[(c5,(X,0,.15)),(c5+.18,(X,0,.19)),(c5+.34,(X,0,.152)),(c5+.48,(X,0,.20)),(tg0-.05,(X,0,.15))]+[(tg0+.40+.22*k,(X,0,.150+(.010 if k%2 else 0))) for k in range(10)])
    for k in(-1,0,1):
        S3=empty("S3%d"%k,(X+k*.60+.02,-.072,0)); b=B(); b.box(0,0,.02,.038,.006,.40,"nailb"); b.poly([(-.019,-.003,.22),(.019,-.003,.22),(.050,-.003,.33),(.012,-.003,.33),(-.019,.003,.22),(.019,.003,.22),(.050,.003,.33),(.012,.003,.33)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],"nailb"); b.obj("s3o",bev=.0015).parent=S3; t=tg0+.12*abs(k)+.02*k; lk(S3,[(c5,(X+k*.60+.02,-.75,.10)),(t-.35,(X+k*.60+.02,-.65,.08)),(t,(X+k*.60+.02,-.072,0))]); visible(S3,[(t-.35,c6)])
        for j,z in enumerate((-.14,-.07,.0,.07,.14,.29)):
            n=inst("ns",nailmesh(.06,"naill"),(0,0,0),0,1.1,-PI/2); tn=t+.06+.07*j; x=X+k*.60+.02+(.030 if j==5 else 0); lk(n,[(tn-.08,(x,-.30,z)),(tn,(x,-.026+.0,z))]); visible(n,[(max(c5,tn-.08),c6)]); snd("hammer",tn,.7) if k==0 else None
    STR=empty("STR",(X+.12,-.08,.10)); hills(X,60,220,50,10,"foli2",FF,4).location=(0,0,-2.5); ground("gf3",(X,20,-3),300,200,"meadow"); T=tornado((X+14,44,-3),FF,34,7,1.1); lk(T,[(c5,(X+17,46,-3)),(c6,(X+9,42,-3))])
    for i in range(26): o=box("lv",(0,0,0),(.035,.025,.002),("fol3","cOc","foli")[i%3],0); z=q.uniform(-.5,.7); y=q.uniform(-.7,-.25); t=c5+q.uniform(-.5,2.9); lk(o,[(t+.05*k,(X-1.6+.32*k,y,z+.05*math.sin(k*1.1+i))) for k in range(11)],"LINEAR"); keys(o,"rotation_euler",[(t,(0,0,0)),(t+.5,(9,7,5))],"LINEAR"); visible(o,[(max(c5,t),min(c6,t+.5))]) if t+.5>c5+.05 and t<c6-.05 else visible(o,[(-1,-.5)])
snd("wood",c5+.34,1.1,pitch=.8); snd("wood",tg0-.05,1.1,pitch=.8); snd("metal_light",tg0,.9); [snd("creak",tg0+.7+.6*k,.7) for k in range(3)]
# ================= G: an ordinary brick house (x=900) =================
def usbrick(front=True,half=None):
    """American house with a brick skin. front=False: without the front bricks, the wooden frame is seen"""
    b=B(); w,d,h,g_=9.6,6.4,2.9,2.5; z0=.25; b.box(0,0,.11,w+.35,d+.35,.28,"conc0"); b.box(0,d/2-.05,z0+h/2,w,.12,h,"bmod")
    for s in(-1,1): b.box(s*(w/2+.02),0,z0+h/2,.12,d+.05,h,"bmod")
    r=B(); roof(r,w,d,z0+h,g_,"slate",.42,"x",11,.05,"whtx"); b.add(r); q_=B(); clap(q_,w,d,z0+h,.01,"wht",.2,g_); b.add(q_)
    for s in(-1,1): win(b,s*(w/2+.02+.04),0,1.75,1.1,1.3,s,"whtz","pane","y",(1,1)); win(b,s*(w/2+.03),0,z0+h+.75,.8,.8,s,"whtz","pane","y",(1,1))
    b.box(w*.31,1.0,z0+h+g_*.98,.95,.75,2.4,"bmod"); b.box(w*.31,1.0,z0+h+g_*.98+1.25,1.1,.9,.14,"bstone"); return b,w,d,h,z0
OPN=[(-3.2,1.75,1.7,1.45),(3.1,1.75,1.7,1.45),(-.15,1.38,1.15,2.27)]
def fronts(b,w,d,h,z0,lit="pane"):
    """windows and door in the wooden wall, standing a little proud so that they fit the brick skin too"""
    y=-d/2-.12
    for x,z,ww,hh in OPN[:2]: b.box(x,y+.10,z,ww+.14,.24,hh+.14,"whtz"); win(b,x,y-.02,z,ww,hh,-1,"whtz",lit,bars=(2,1)); 
    x,z,ww,hh=OPN[2]; b.box(x,y+.10,z,ww+.12,.24,hh+.05,"whtz"); door(b,x,y-.02,z0,ww-.12,2.12,m="doorU"); b.box(x,y-.6,.10,2.0,1.1,.22,"conc0")
def framewall(b,w,d,h,z0,x0=None,x1=None,step=.42):
    x0=-w/2 if x0 is None else x0; x1=w/2 if x1 is None else x1; y=-d/2; n=int((x1-x0)/step)
    for i in range(int(h/.24)): b.box((x0+x1)/2,y+.13,z0+.12+i*.242,x1-x0,.03,.235,"oldx")
    for i in range(n+1):
        x=x0+.03+(x1-x0-.06)*i/n; hit=[o for o in OPN if abs(x-o[0])<o[2]/2+.02]
        if not hit: b.box(x,y+.05,z0+h/2,.055,.13,h,"freshz")
        else:
            o=hit[0]; top=o[1]+o[3]/2+.12; bot=o[1]-o[3]/2-.12; b.box(x,y+.05,(top+z0+h)/2,.055,.13,z0+h-top,"freshz"); (b.box(x,y+.05,(bot+z0)/2,.055,.13,bot-z0,"freshz") if bot>z0+.2 else None)
    for z in(z0+.03,z0+h-.04,z0+h-.10): b.box((x0+x1)/2,y+.05,z,x1-x0,.14,.055,"freshx")
    for o in OPN:
        if x0<o[0]<x1: [b.box(o[0],y+.045,o[1]+s*(o[3]/2+.11),o[2]+.2,.15,.07,"freshx") for s in((-1,1) if o[1]-o[3]/2>.6 else (1,))]; [b.box(o[0]+s*(o[2]/2+.10),y+.045,z0+h/2,.06,.15,h,"freshz") for s in(-1,1)]
def yard(X,sp,sd=4):
    ground("gy",(X,30,0),300,200,"lawn"); b=B(); b.box(X,-10.2,.012,300,6.4,.03,"asph"); b.box(X,-6.1,.03,300,1.4,.05,"conc0"); b.box(X-.15,-4.2,.03,1.3,3.0,.05,"conc1"); b.obj("rd",bev=0); q=random.Random(sd)
    for i in(-2,-1,1,2): inst("ns_",SUB[abs(i)%2 if i>0 else 1-abs(i)%2],(X+i*17.5,3.4,0))
    [inst("bk_",SUB[i%2],(X-52+i*17.5,30,0),PI) for i in range(7)]; forest(X-60,X+60,12,24,26,sp,"leaf",(1.0,1.4),sd); forest(X-90,X+90,42,60,60,sp,"leaf",(1.2,1.7),sd+1); [inst("tf",tree_(i),(X+x,y,0),i,s) for i,(x,y,s) in enumerate(((-7.6,-3.6,1.0),(8.4,-3.2,1.1)))]
    for x in(-4.6,-3.9,-3.2,-2.5,-1.8,1.6,2.3,3.0,3.7,4.4): ball("bush",(X+x,-3.62 if abs(x)>1.2 else -3.6,.26),.30,"foli" if int(x*10)%2 else "foli2",(1.1,.8,.95),16) if sp[0][0]<c10-.01 else None
SUB=[suburb(c).mesh("sub"+c) for c in("sage","wht")]
GG=[(c6,c7)]; X=900
with Set(*GG):
    yard(X,GG); b,w,d,h,z0=usbrick(); b.box(0,-d/2-.05,z0+h/2,w+.14,.12,h,"bmod"); fronts(b,w,d,h,z0); [b.box(o[0],-d/2-.13,o[1]+o[3]/2+.16,o[2]+.45,.06,.17,"bstone") for o in OPN[:2]]; b.obj("UB",(X,0,0),bev=.008); fl=empty("FLG",(X+2.0,-3.3,2.6))
    PB=empty("BIRD",(0,0,0)); parent([ball("b1",(0,0,.07),.065,"tR",(1.4,.9,.95)),ball("b2",(.075,0,.145),.042,"tR"),box("b3",(.125,0,.142),(.035,.012,.012),"tO",.003),box("b4",(-.11,0,.075),(.11,.05,.012),"cBk",.004)],PB); PB.scale=(2.2,)*3; lk(PB,[(c6,(X+7,-4,5.2)),(c6+1.2,(X+1.9,-3.7,3.10)),(c7,(X+1.9,-3.7,3.10))]); g=person("WK","cBl","cTl",None,hair="hair2"); walk(g,c6,c7,(X-6.4,-6.1),(X-1.6,-6.1),step="step_stone",vol=.5)
snd("wings",c6+.9,.6); snd("bird",c6+1.7,.7)
# ================= H: pull out a brick (x=1000) =================
HH=[(c7,c10)]; X=1000
with Set(*HH):
    bw,bh_,dp=.215,.066,.10; px,pz=X,1.05; b=B(); rows=26; hz=.0; GAPY=.026
    def bz(j): return pz+(j-13)*.0755
    for j in range(rows):
        for i in range(-13,14):
            x=px+(i+(.5 if (j-13)%2 else 0))*.2265
            if j==13 and i==0: continue
            if x>px+.95: continue   # the wall is cut open at the right side
            b.box(x,0,bz(j),bw,dp,bh_,"bricksolid%d"%q.randrange(3))
    m0=b.obj("bwall",bev=.004); b=B()
    for j in range(rows+1): b.box(px-.70,.006,bz(j)-.03775,3.50,dp-.022,.0125,"conc0")
    for j in range(rows):
        for i in range(-13,14):
            x=px+(i+(.5 if (j-13)%2 else 0))*.2265+.11325
            if x<px+.95 and not(j==13 and i in(-1,0)): b.box(x,.006,bz(j),.013,dp-.022,.066,"conc0")
    b.obj("mort",bev=0); b=B(); y0=dp/2+GAPY; [b.box(px-.55,y0+.012,.06+.19*i,4.4,.024,.186,"freshx") for i in range(12)]; [b.box(px-2.6+.42*i,y0+.024+.055,1.05,.045,.10,2.2,"freshz") for i in range(11)]; b.box(px-.55,y0+.13+.012,1.05,4.4,.02,2.3,"plast3"); b.obj("woodw",bev=.003); ground("gh_",(X,0,-.02),60,40,"lawn")
    [b_ for b_ in()]; bb=B(); bb.box(0,0,0,bw,dp,bh_,"bricksolid0"); BR=bb.obj("BR",bev=.004); BR.location=(px,0,pz); t0=c7+.45; H=hand("HBR","cBl",1.0); H.rotation_euler=(0,.0,-PI/2+.0); hp=lambda y:(px,y-dp/2+.035,pz+.015)
    lk(BR,[(t0,(px,0,pz)),(t0+.18,(px,-.018,pz)),(t0+.30,(px,-.022,pz)),(t0+.80,(px+.01,-.20,pz)),(c8-.02,(px+.14,-.36,pz+.05)),(c8+.35,(px+.6,-.7,pz+.1))]); keys(BR,"rotation_euler",[(t0,(0,0,0)),(t0+.15,(0,0,.04)),(t0+.30,(0,0,-.03)),(t0+.80,(0,0,0)),(c8,(.1,.1,-.3))]); lk(H,[(c7,(px+.02,-.30,pz+.05)),(t0-.08,hp(0)),(t0,hp(0)),(t0+.18,hp(-.018)),(t0+.30,hp(-.022)),(t0+.80,(px+.01,-.20-dp/2+.035,pz+.015)),(c8-.02,(px+.14,-.36-dp/2+.035,pz+.065)),(c8+.35,(px+.6,-.8,pz+.12))]); visible(H,[(c7,c8)]); visible(BR,[(c7,c8)])
    jet("dst",(px,-.05,pz+.02),(0,-.25,.1),.18,90,.0035,t0+.1,t0+.7,[(t0+.1,c8)],life=.8,r0=.05,floor=.0,stretch=1,m="conc1")
    # a pencil slips into the gap, then a hand knocks on the wood
    pcl=empty("PCL",(0,0,0)); b=B(); b.cyl(0,0,.09,.0055,.18,"tO",6); b.cyl(0,0,-.008,.0055,.016,"cut",6,.0008); b.obj("pco",bev=0).parent=pcl; ex=px+.99; gy=dp/2+GAPY/2; lk(pcl,[(c8,(ex-.05,gy-.02,bz(25)+.26)),(c8+.50,(ex-.10,gy,bz(25)+.10)),(c8+.95,(ex-.10,gy,bz(25)-.06)),(c9,(ex-.10,gy,bz(25)-.06))]); H2=hand("HP2","cBl",.9); H2.rotation_euler=(0,-.5,.45); lk(H2,[(c8,(ex-.05,gy-.02,bz(25)+.40)),(c8+.50,(ex-.10,gy,bz(25)+.24)),(c8+.95,(ex-.10,gy,bz(25)+.08)),(c9,(ex-.10,gy,bz(25)+.08))]); visible(H2,[(c8,c9)]); visible(pcl,[(c8,c9)]); GAP=empty("GAP",(ex-.02,gy,bz(25)+.05))
    fk=fist("FK","cBl",1.2); fk.rotation_euler=(0,0,-1.15); kn=[c9+.42,c9+.66,c9+.90]; q0=(px+1.18,y0-.012,1.30); lk(fk,[(c9,(q0[0]+.12,q0[1]-.22,q0[2]))]+[x for t in kn for x in((t-.11,(q0[0]+.03,q0[1]-.075,q0[2])),(t,q0),(t+.04,(q0[0]+.005,q0[1]-.02,q0[2])))]+[(c10,(q0[0]+.08,q0[1]-.15,q0[2]))]); visible(fk,[(c9,c10)]); [snd("wood",t,1.2) for t in kn]; b=B(); 
    firelight(px+1.6,-.8,1.7,9,[(c9,c10)],.2,3,(1,.86,.7))
snd("stone",t0+.05,.9,pitch=1.2); snd("sprinkle",t0+.25,.8); snd("stone",t0+.75,.7,pitch=1.3); snd("pen",c8+.70,.8)
# ================= I: the bricks fall away (x=1100) =================
II=[(c10,c11)]; X=1100
def skin(X,w,d,h,z0,spans,fall=None,x0=None,x1=None):
    """front wall of single bricks; fall=(start, seconds): they drop"""
    BW,BH=.42,.125; me=[]; 
    for i in range(3): bb=B(); bb.box(0,0,0,BW-.02,.10,BH-.016,"bricksolid%d"%i); me.append(bb.mesh("sk%d"%i))
    y=-d/2-.10; rows=int(h/BH)+1; W=w+.14; O=[]; q=random.Random(9)
    for j in range(rows):
        z=z0+(j+.5)*BH
        if z>z0+h: continue
        for i in range(-1,int(W/BW)+2):
            x=-W/2+(i+.5+(.5 if j%2 else 0))*BW; a,c=max(-W/2,x-BW/2),min(W/2,x+BW/2)
            for ox,oz,ow,oh in OPN:
                if abs(z-oz)<oh/2+.10:
                    l,r=ox-ow/2-.07,ox+ow/2+.07
                    if a<l<c: c=l
                    elif a<r<c: a=r
                    elif l<=a and c<=r: c=a
            if x0 is not None: a=max(a,x0+(.21 if j%2 else 0))
            if x1 is not None: c=min(c,x1+(.21 if j%2 else 0))
            if c-a<.07: continue
            o=inst("sk",me[q.randrange(3)],(X+(a+c)/2,y,z)); o.scale=((c-a)/BW,1,1); O.append((o,(a+c)/2,z)); visible(o,spans)
    if fall:
        for o,x,z in O:
            t=fall[0]+fall[1]*min(1,math.hypot(x-1.0,(z-1.5)*1.2)/6.0)+q.uniform(0,.10); p=Vector(o.location); T=math.sqrt(2*z/9.8)*1.15+.08; e=(p.x+q.uniform(-.35,.35),p.y-.35-q.uniform(0,1.5)*(z/3+.25),.06+q.uniform(0,.26)); keys(o,"location",[(t,p),(t+T,(e[0],p.y+(e[1]-p.y)*.8,p.z)),],"LINEAR"); 
            for fc in fcurves(o):   # gravity only on the height
                if fc.data_path=="location" and fc.array_index==2: fc.keyframe_points[1].co.y=e[2]; fc.keyframe_points[0].interpolation="QUAD"; fc.keyframe_points[0].easing="EASE_IN"; fc.update()
            keys(o,"rotation_euler",[(t,(0,0,0)),(t+T,(q.uniform(.5,4.5),q.uniform(-1.5,1.5),q.uniform(-1.5,1.5)))],"LINEAR")
    return O
with Set(*II):
    yard(X,II); b,w,d,h,z0=usbrick(); framewall(b,w,d,h,z0); fronts(b,w,d,h,z0); b.obj("UF",(X,0,0),bev=.006); tb=c10+.12; skin(X,w,d,h,z0,II,(tb,1.35)); smoke(X,-4.2,.1,[(tb+.6,c11)],n=16,h=1.3,s=1.0,col="grey",w=4.0,per=1.6,drift=(.5,-.5),fade_in=(tb+.6,tb+.9))
for i in range(13): snd("stone",tb+.35+.13*i,1.1 if i<9 else .8,pitch=.75+.12*(i%4))
snd("wood_heavy",tb+2.35,.8,pitch=.8)
m_("litw",(.45,.20,.06),.6,Emission_Color=(1,.38,.07,1),Emission_Strength=.75)
# ================= J: two cities in one wall (x=1300) =================
JJ=[(c11,39)]; X=1300
with Set(*JJ):
    ground("gj",(X,30,0),300,200,"cobble"); b,w,d,h,z0=usbrick(); framewall(b,w,d,h,z0,.0,None); fronts(b,w,d,h,z0,"litw"); b.box(-w/4,-d/2+.05,z0+h/2,w/2,.10,h,"oldx"); b.obj("UH",(X,0,0),bev=.006); skin(X,w,d,h,z0,JJ,None,None,-.72)
    BL=[bhouse(5.2,5,3,i+3,wall=("bred","bbrown","bmod")[i%3],lit=.35).mesh("bl%d"%i) for i in range(3)]; CL=[chouse(5,7.5,2,i,m,shop=i==1,lit=.35).mesh("cl%d"%i) for i,m in enumerate(("fresh","old","butter"))]
    [inst("bl",BL[i%3],(X-9.2-i*5.25,5.5+.0*i,0)) for i in range(6)]; [inst("bl",BL[(i+1)%3],(X-3.2-i*5.25,15.5,0)) for i in range(7)]; [inst("cl",CL[i%3],(X+9.4+i*6.0,6.0,0)) for i in range(6)]; [inst("cl",CL[(i+2)%3],(X+3.0+i*6.0,17,0)) for i in range(7)]
    LDN=empty("LDNA",(X-10,2,6.4)); CHI=empty("CHIA",(X+8.6,2,6.0)); firelight(X-7,-7.5,3.2,900,JJ,.8,2,(1,.80,.58)); firelight(X+7,-7.5,3.2,900,JJ,.8,3,(1,.80,.58)); firelight(X,-1,1.7,60,JJ,.4,4,(1,.72,.40))
    smoke(X+2.98,1.0,8.0,JJ,n=9,h=4,s=.8,col="white",w=.12,drift=(.9,.2),per=2.8)
    g=person("LG","cBl","cBk","brim"); h_=[lathe("wig",[(.120,.02),(.150,.0),(.158,.08),(.140,.17),(.10,.21)],"snowy",n=28)]; h_[0].parent=g["head"]; h_[0].location=(0,-.035,-.02); cp=lathe("coat",[(.17,1.0),(.21,.86),(.26,.55),(.255,.53)],"cBl",n=36,sy=.86); cp.parent=g["root"]; walk(g,c11,c13+1.3,(X-9.6,-3.9),(X-1.75,-4.3),stop=True,step="step_stone",vol=.5,seen=(c11,c12)); g2=person("CG","cBr","cBk","top"); walk(g2,c11,c13+1.3,(X+11.6,-3.9),(X+1.45,-4.3),stop=True,step="step_stone",vol=.5,seen=(c12,c13+1.2))
    for a_,rz in((g,-.35),(g2,.35)): z0_=a_["root"].rotation_euler[2]; keys(a_["root"],"rotation_euler",[(c13+1.3,(0,0,z0_)),(c13+1.8,(0,0,rz))])
    # one last nail stands in the wood of the door step, and one brick lies beside it
    bb=B(); bb.box(0,0,0,.42,.10,.109,"bricksolid0"); o=bb.obj("lastb",bev=.006); lb=(X-.95,-3.9,.10); lk(o,[(c13-.1,(lb[0],lb[1],1.0)),(c13+.35,lb),(c13+.43,(lb[0],lb[1],.16)),(c13+.5,lb)],"QUAD"); easein(o); visible(o,[(c13-.1,39)])
    for i in range(24): o=ball("sp",(0,0,0),.022,"ember",seg=8); t=c11+q.uniform(-1.5,6.5); x=X+q.uniform(-11,11); y=q.uniform(-5,4); lk(o,[(t,(x,y,.4)),(t+2.6,(x+q.uniform(-.8,1.4),y,6.5))],"LINEAR"); keys(o,"scale",[(t,(.2,)*3),(t+.6,(1,)*3),(t+2.6,(.05,)*3)]); visible(o,[(max(c11,t),min(38.5,t+2.6))])
snd("stone",c13+.35,.9,pitch=1.0); snd("step_stone",c11+.4,.01)
# ================= light, camera =================
mood([(0,"studio"),(c1,"day"),(c2,"dusk"),(c3,((.52,.58,.62),.62,(.55,.60,.56),(.20,.25,.28),1.0,(.95,.95,.85),1.3,(-4,-6,7))),(c6,"day"),(c11,((.40,.42,.66),1.05,(1.0,.42,.17),(.07,.11,.32),.95,(1,.62,.40),1.6,(-3,-7,4)))])
fstop([(0,10),(c1,8),(c5,10),(c6,8),(c7,10),(c10,8)])
shots([(0,(-.10,-1.60,.62),(0,0,.20),(.06,-1.38,.55),(0,0,.21)),
 (c1,(198.2,-7.6,2.0),(200.0,3,2.4),(198.9,-6.9,1.9),(200.1,3,2.4)),
 (c2,(398.9,-9.4,2.1),(400,3,3.6),(399.6,-8.4,2.0),(400,3,3.7)),
 (c3,(597.0,-9.6,2.2),(601.0,4,2.6),(597.8,-8.8,2.1),(600.8,4,2.4)),
 (c4,(697.6,-8.8,1.8),(700.3,4,3.1),(698.0,-9.6,1.7),(701.0,4,3.7)),
 (c5,(799.45,-1.35,.40),(800.05,0,.10),(799.72,-.88,.30),(800.06,0,.10)),
 (c6,(896.8,-12.6,2.0),(900,0,2.6),(898.6,-9.4,1.9),(900.2,0,2.3)),
 (c7,(999.60,-1.05,1.22),(1000.02,.0,1.05),(999.72,-.92,1.18),(1000.05,.0,1.05)),
 (c8,(1001.85,-.42,2.42),(1000.92,.05,1.96),(1001.72,-.30,2.34),(1000.92,.05,1.97)),
 (c9,(1001.95,-1.05,1.62),(1000.98,.10,1.30),(1001.75,-.95,1.55),(1001.05,.10,1.30)),
 (c10,(1097.4,-10.2,2.1),(1100.1,-1,1.9),(1098.4,-9.0,2.0),(1100.1,-1,1.9)),
 (c11,(1295.6,-9.6,2.0),(1294.6,1,3.2),(1294.9,-8.8,2.0),(1294.2,1,3.3)),
 (c12,(1304.4,-9.6,2.0),(1305.2,1,3.1),(1305.1,-8.8,2.0),(1305.6,1,3.2)),
 (c13,(1300.0,-8.6,1.8),(1300,0,2.3),(1300.0,-15.5,3.4),(1300,0,3.2))],END)
cut_holds(CUT)
finish(END,{"STR":(STR,(0,0,0)),"GAP":(GAP,(0,0,0)),"LDN":(LDN,(0,0,0)),"CHI":(CHI,(0,0,0))})
