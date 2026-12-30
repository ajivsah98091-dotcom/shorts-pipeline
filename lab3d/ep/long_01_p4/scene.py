"""LONG 01, part 4: Chicago burns, brick and stone, why not Europe, the line on the map. Sets along x: 0 town by day, 200 boards, 300 ember, 400 dry earth, 500 well, 700 town burns, 1000 lake shore, 1100 two laws, 1200 brick house rises, 1400 wave of brick, 1700 family, 1800 purse, 1900 map, 2000 villa and cottage, 2100 roof."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from long01 import *
END=41.917-1/24; q=random.Random(4)
CUT=[1.60,3.00,5.05,6.55,7.85,9.40,11.60,14.00,16.15,18.65,21.65,23.00,25.15,27.05,29.20,31.30,33.30,35.00,36.90,38.95]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17,c18,c19,c20=CUT; brickobj(); CM=cmeshes()
# ================= A: a whole city of wood (x=0) =================
AA=[(0,c1)]; X=0
with Set(*AA):
    q7=random.Random(3)
    for k,(x,y,rz,r_) in enumerate(chicago(X,"dry",roads="dirt")): inst("ch",CM[(k*5+r_)%6],(x+q7.uniform(-.2,.2),y,0),rz)
    b=B(); [b.box(X+cx,y,.12,19,1.5,.12,"oldy") for cx in(-48,-24,0,24,48) for y in(.55,21.4,27.6,48.4,54.6)]; b.obj("walks",bev=0)
    for i,(x0,x1,y) in enumerate(((-6,-3,24.2),(5,1,25.4),(9,12,23.8),(-9,-5,-2.0),(3,8,-3.4))): g=person("CP%d"%i,("cRd","cBl","cGr","cOc","cBr")[i],"cBk",("bonnet","top","brim","cap","brim")[i],skirt="cCr" if i==0 else None); walk(g,0,c1,(X+x0,y),(X+x1*.5+x0*.5,y))
# ================= B: thin, dry wood (x=200) =================
BB=[(c1,c2)]; X=200
with Set(*BB):
    ground("gb",(X,4,0),60,40,"dry"); b=B(); [b.box(X,1.2,.09+i*.165,7,.03,.18,"old"+"x",(.085,0,0)) for i in range(14)]; b.box(X,1.4,1.2,7,.3,2.5,"hole"); b.box(X+1.5,1.14,1.25,.12,.10,2.5,"oldz"); [b.box(X-3+.21*i,.3,.05,.20,1.5,.06,"oldy") for i in range(30)]; b.obj("wall",bev=.004)
    for i in range(5):   # splits in the boards
        x=X-1.2+i*.55; o=box("sp",(x,1.166+0*i,.50+.165*(i%4)+.02),(.42+.1*(i%2),.012,.010),"hole",0); keys(o,"scale",[(c1+.12*i,(.02,1,.3)),(c1+.12*i+.35,(1,1,1))])
    for i in range(5): inst("nh",nailmesh(.05,"rusty"),(X-1.4+.7*i,1.172,.56+.33*(i%3)),0,1,PI/2)
    q5=random.Random(2); b=B(); [b.poly([(x,y,.09),(x+.012,y,.09),(x+q5.uniform(-.1,.1),y+q5.uniform(-.1,.1),.09+q5.uniform(.15,.45))],[(0,1,2)],"cut") for x,y in((X+q5.uniform(-2.2,2.2),q5.uniform(.85,1.1)) for _ in range(150))]; b.obj("straw",bev=0)
    for i in range(12): o=box("lf",(0,0,0),(.07,.05,.004),("cOc","cBr","cRd")[i%3],0); a=Vector((X-2.6+i*.12,q5.uniform(.3,.9),.16)); t=c1+q5.uniform(-.8,.5); lk(o,[(t+.12*k,a+Vector((.34*k,.05*math.sin(k),.10+.14*abs(math.sin(k*1.3+i))))) for k in range(14)]); keys(o,"rotation_euler",[(t+.12*k,(k*.9,k*.7,k*.4)) for k in range(14)])
snd("creak",c1+.15,.7,pitch=1.3); snd("creak",c1+.75,.6,pitch=1.5); snd("leaves",c1+.4,.7)
# ================= C: one spark (x=300) =================
CC=[(c2,c3)]; X=300
with Set(*CC):
    b=B(); [b.box(X-3+.165*i,.6,.0,.155,4,.05,"oldy") for i in range(37)]; b.obj("deck",bev=.004); ground("gb",(X,6,-.05),60,40,"dry"); b=B(); [b.box(X,2.7,.09+i*.165,9,.03,.18,"oldx",(.085,0,0)) for i in range(16)]; b.box(X,2.9,1.4,9,.3,2.8,"hole"); b.obj("wall",bev=.004); q5=random.Random(4); b=B(); [b.bar((X+q5.uniform(-.16,.16),.0+q5.uniform(-.10,.12),.032),(X+q5.uniform(-.18,.18),.0+q5.uniform(-.12,.14),.035+q5.uniform(.0,.05)),.006,.006,"cut") for _ in range(90)]; b.obj("strw",bev=0)
    E_=ball("EMB",(0,0,0),.014,"ember",(1.3,.9,.7),12); P=[(X-.95,.25,.95),(X-.62,.12,.60),(X-.42,.2,.66),(X-.20,.05,.36),(X-.10,.10,.30),(X+.0,.0,.065)]; T=[c2,c2+.28,c2+.50,c2+.78,c2+.95,c2+1.22]; lk(E_,list(zip(T,P))); jet("tr",(X,0,.07),(.05,0,.35),.22,40,.0035,c2+1.22,c3,[(c2+1.2,c3)],life=.8,r0=.03,floor=0,stretch=1.4,g=-.2,m="ember")
    fire([(X+.02+.05*i,.02*(i%2),.045,1) for i in(-1,0,1,2)],.22,CC,grow=(c2+1.40,c3+.1),k=2,seed=3); firelight(X,-.02,.14,1.6,[(c2+1.2,c3)],.03,3,grow=(c2+1.2,c3)); firelight(X-.3,-.4,.7,3.0,CC,.15,5,(1,.7,.5))
snd("wind",c2+.05,.5,dur=1.1); snd("fire_near",c2+1.45,.7,dur=.55)
# ================= D: a bone-dry summer (x=400, 500) =================
DD=[(c3,c4)]; X=400
with Set(*DD):
    m=rockmat("crackm",(.62,.45,.27),(.46,.32,.19),None,1.2,.02); cells=[]; q5=random.Random(6); b=B(); ground("gb",(X,20,-.10),200,120,"earth"); n=17
    for j in range(24):   # plates of dry earth
        for i in range(-16,17):
            s_=.62; cx,cy=X+(i+(.5 if j%2 else 0))*s_+q5.uniform(-.09,.09),-1.6+j*s_*.86+q5.uniform(-.08,.08); r=.33; k=7; h=q5.uniform(-.015,.02); P=[(r*q5.uniform(.86,1.04)*math.cos(2*PI*a/k),r*q5.uniform(.86,1.04)*math.sin(2*PI*a/k)) for a in range(k)]; V=[(cx+x,cy+y,h) for x,y in P]+[(cx+x*1.03,cy+y*1.03,-.12) for x,y in P]; b.poly(V,[tuple(range(k))]+[(a,(a+1)%k,(a+1)%k+k,a+k)[::-1] for a in range(k)],"crackm")
    o=b.obj("cracks",bev=.02); ground("gb2",(X,72,-.02),260,110,"dry")
    b=B(); [b.bar((X+x,y,0),(X+x+q5.uniform(-.2,.2),y,q5.uniform(.4,1.1)),.012,.012,"cut") for x,y in((q5.uniform(-14,14),q5.uniform(6,20)) for _ in range(300))]; b.obj("grass",bev=0); [inst("ch",CM[i%6],(X-16+i*6.2,40,0),0) for i in range(7)]; SN=ball("sun",(X+9,60,17),2.6,"moon" if "moon" in M else "lit2"); Y71=empty("Y71",(X-2.6,12,4.6))
    # a dead tree and a rolling dry bush
    b=B(); 
    def br(p,d,L,r,n):
        e=p+d*L; b.bar(p,e,r*2,r*2,"trunk")
        if n: [br(e,(d+Vector((q5.uniform(-.8,.8),q5.uniform(-.5,.5),q5.uniform(-.1,.5)))).normalized(),L*.72,r*.62,n-1) for _ in range(3)]
    br(Vector((X+4.4,9,0)),Vector((.05,0,1)),1.5,.13,4); b.obj("dead",bev=0); tw=B(); 
    for i in range(46): a=Vector((q5.gauss(0,1),q5.gauss(0,1),q5.gauss(0,1))).normalized()*.42; c_=Vector((q5.gauss(0,1),q5.gauss(0,1),q5.gauss(0,1))).normalized()*.42; tw.bar(a,c_,.012,.012,"cut")
    o=tw.obj("tumble",bev=0); lk(o,[(c3+.1*k,(X-4.5+.48*k,3.2,.42+.16*abs(math.sin(k*.9)))) for k in range(17)]); keys(o,"rotation_euler",[(c3,(0,0,0)),(c4+.1,(0,10,1))],"LINEAR")
snd("crow",c3+.4,.6); snd("twig",c3+.9,.5)
EE=[(c4,c5)]; X=500
with Set(*EE):
    ground("gb",(X,20,0),200,120,"dry"); [inst("ch",CM[(i+2)%6],(X-13+i*6.2,14,0),0) for i in range(6)]; n=16; b=B()
    for j in range(4): [b.box(X+.72*math.cos(2*PI*(i+.5*(j%2))/n),.72*math.sin(2*PI*(i+.5*(j%2))/n),.12+j*.21,.27,.20,.195,"bstone",(0,0,2*PI*(i+.5*(j%2))/n+PI/2)) for i in range(n)]
    [b.box(X+s*.92,0,1.15,.12,.12,2.3,"oldz") for s in(-1,1)]; b.box(X,0,2.22,2.1,.14,.12,"oldx"); b.cyl(X,0,1.95,.09,1.75,"oakbz",14,rot=(0,PI/2,0)); r=B(); roof(r,2.3,1.5,2.3,.6,"shin",.15,"x",4); b.add(r,(X,0,0)); b.obj("well",bev=.012); cyl("wh",(X,0,.02),.62,.04,"hole")
    BK=empty("BK",(X,0,1.0)); b=B(); n=18; V=[(r_*math.cos(2*PI*i/n),r_*math.sin(2*PI*i/n),z) for r_,z in((.17,-.17),(.22,.17),(.195,.17),(.15,-.14)) for i in range(n)]; b.poly(V,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(3) for i in range(n)]+[tuple(range(3*n,4*n)),tuple(range(n))[::-1]],"oldz"); [b.cyl(0,0,z,r_,.02,"nail",18) for z,r_ in((-.10,.187),(.08,.212))]; o=b.obj("bko",bev=0); o.parent=BK; o=curve("hd",[(.21*math.cos(a),0,.16+.20*math.sin(a)) for a in[PI*i/12 for i in range(13)]],.010,"nail"); o.parent=BK; rp=pole("rope",.012,"cut"); PZ=lambda t:.55+.62*smoothstep((t-c4)/.62)
    for f in range(fr(c4),fr(c5)+1): t=(f-1)/FPS; z=PZ(t); BK.location=(X,0,z); BK.rotation_euler=(1.75*smoothstep((t-c4-.62)/.45),0,.15); [BK.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
    link2(rp,lambda t:(X,0,PZ(t)+.34*math.cos(1.75*smoothstep((t-c4-.62)/.45))),lambda t:(X,0,1.95),c4,c5); jet("dust",(X,-.25,1.12),(0,-.2,-.1),.12,60,.010,c4+.85,c5,[(c4+.85,c5)],life=.7,r0=.08,floor=0,stretch=1,m="dry")
snd("creak",c4+.1,.9); snd("wood",c4+.95,.7); snd("sprinkle",c4+1.0,.7)
# ================= E: Chicago burns (x=700) =================
FF=[(c5,c6)]; F2=[(c6,c7)]; X=700
with Set(*FF,*F2):
    HS=chicago(X,"dirt",roads="mud"); CL=cmeshes(.35)
    for k,(x,y,rz,r_) in enumerate(HS): inst("ch",CL[(k*5+r_)%6],(x,y,0),rz)
    qq=random.Random(1)
    for x,y,rz,r_ in HS:
        if x>X+44 or qq.random()<.1: continue
        t=c5-1.6+(x-X+72)/62+qq.uniform(0,.35); s_=1 if rz else -1
        fire([(x+qq.uniform(-1.5,1.5),y+qq.uniform(-2.5,2.5),qq.uniform(5.2,7.4),1) for _ in range(2)]+[(x+qq.uniform(-1.5,1.5),y+s_*3.9,qq.uniform(2.2,4.4),.7)],3.4,FF,grow=(t,t+.6) if t>c5 else None,k=2,seed=int(x+y*3)) if t<c6 else None
    for i,(x,y) in enumerate(((-30,14),(-8,24),(16,14),(-20,50),(10,55))): firelight(X+x,y,15,9500,FF,4,5+i,grow=(c5-.5,c5+1.0) if x>5 else None)
    for i,(x,y) in enumerate(((-36,20),(-14,12),(8,30),(-20,60),(20,56))): smoke(X+x,y,9,FF,n=10,h=20,s=6,col="black",w=7,drift=(9,2),seed=i)
    sparks(X-10,12,8,FF,n=320,r0=24,r=.085,up=4,seed=5,wind=5)
    # street level: along the street y=24.5, looking to +x
    for x,y,rz,r_ in HS:
        if r_ not in(1,2) or not(X-32<x<X+60): continue
        s_=1 if rz else -1; fy=y+s_*3.95; fire([(x+dx,fy,z,1) for dx in(-1.8,-.8,.3,1.4) for z in(2.6,5.0)],2.0,F2,k=1.6,seed=int(x*2+y)); fire([(x+dx,y+s_*1.5,6.6,1.2) for dx in(-1,.6)],2.4,F2,k=2,seed=int(x*5+y))
    for i in range(5): firelight(X-24+i*13,24.5,3.6,1500,F2,1.0,30+i)
    sparks(X-22,24.5,4.5,F2,n=300,r0=5.5,r=.035,up=1.6,seed=15,wind=4.5); [smoke(X-10+i*12,24.5+(-1)**i*7,8,F2,n=8,h=10,s=3.4,col="black",w=2,drift=(4,0),seed=i) for i in range(4)]; B17=empty("B17",(X-6,24.5,8.6))
snd("wind",c5+.05,1,dur=1.45); snd("wood_heavy",c5+.9,1.1,pitch=.5); snd("bell",c5+.35,.5,pitch=.7); snd("wood_heavy",c6+.8,1.2,pitch=.5); snd("plank",c6+1.0,.9,pitch=.7); snd("glass_heavy",c6+1.5,.8)
# ================= F: the lake shore (x=1000) =================
GG=[(c7,c8)]; X=1000
with Set(*GG):
    ocean("oceanG",(.05,.09,.11)); sea("SEAG",X,c7,c8,.22,"oceanG",120,y0=1.2); BZ=lambda x,y:.40-.10*(y+2)+.05*noise.noise((x*.6,y*.6,0)); terrain("BE",X,-1,90,20,100,lambda x,y,N:BZ(x,y),"sandy"); b=B(); q5=random.Random(8)
    for i in range(70):
        x=X-49+i*1.4; h=q5.uniform(.5,1.7)*(1.7 if i%9==0 else 1); w_=q5.uniform(.5,1.3); b.prism([(x-w_/2,0),(x+w_/2,0),(x+w_/2,h*q5.uniform(.3,.9)),(x+q5.uniform(-.2,.2)*w_,h*q5.uniform(.9,1.3)),(x-w_/2,h*q5.uniform(.4,.9))],60,61,"charz")
    b.box(X,62,.5,120,3,1.2,"charx"); b.obj("skyline",bev=0); [smoke(X-34+i*13+3*(i%2),60,1,GG,n=17,h=13+3*(i%3),s=4.4,col="dark",w=2.4,drift=(5,0),per=4.7+.5*(i%3),seed=i) for i in range(6)]
    b=B()
    def z(x,y): return BZ(X+x,y)
    # trunks, a bed, a chair, a clock, a lamp: what people carried out
    for x,y,w_,m in((-2.7,.2,1.0,"oakbx"),(-2.6,.25,.8,"oldx"),(1.9,-.3,1.05,"tarredx")): zz=z(x,y)+(.30 if m!="oldx" else .86); b.box(X+x,y,zz,w_,.6,.55,m); [b.box(X+x+k*w_*.32,y-.31,zz,.05,.02,.56,"goldp") for k in(-1,1)]
    zz=z(-.4,1.3); b.box(X-.4,1.3,zz+.45,2.0,1.1,.12,"oakbx"); b.box(X-.4,1.3,zz+.62,1.9,1.0,.24,"whtx"); b.box(X-1.42,1.3,zz+.75,.08,1.1,1.3,"oakby"); b.box(X+.62,1.3,zz+.55,.08,1.1,.8,"oakby"); b.box(X-1.05,1.3,zz+.82,.45,.8,.16,"snowy"); b.box(X+.15,1.3,zz+.77,1.0,1.04,.08,"cRd")
    zz=z(3.3,.4); [b.box(X+3.3+a*.2,.4+c*.2,zz+.24,.05,.05,.48,"oakbz") for a in(-1,1) for c in(-1,1)]; b.box(X+3.3,.4,zz+.50,.48,.48,.05,"oakbx"); b.box(X+3.3,.62,zz+.85,.46,.05,.65,"oakbx")
    zz=z(-4.3,1.0); b.box(X-4.3,1.0,zz+.95,.48,.36,1.9,"oakbz"); b.cyl(X-4.3,.80,zz+1.60,.17,.03,"cCr",24,rot=(PI/2,0,0)); b.box(X-4.3,.78,zz+1.66,.015,.02,.12,"ink"); b.box(X-4.26,.78,zz+1.60,.09,.02,.015,"ink"); b.box(X-4.3,.81,zz+.85,.26,.02,.75,"pane"); b.obj("stuff",bev=.012)
    for i,(x,y,ck,h,sk) in enumerate(((-1.7,3.0,"cBl","bonnet","cBk"),(2.9,2.7,"cBr","cap",None),(3.6,2.9,"cGr","bonnet","cBr"),(5.8,3.0,"cOc","brim",None))): g=person("SH%d"%i,ck,"cBk",h,skirt=sk,s=.98); stand(g,c7,X+x,y,.1-.1*i,z(x,y)); keys(g["head"],"rotation_euler",[(c7,(0,0,.2)),(c7+1.4,(0,0,-.1)),(c8,(-.1,0,-.2))])
    P90=empty("P90",(X+.4,3,3.1))
snd("wave",c7+.5,.6); snd("wave",c7+1.8,.5); snd("clock",c7+.9,.5); snd("clock",c7+1.9,.5)
# ================= G: exactly what London did (x=1100) =================
HH=[(c8,c9)]; X=1100
with Set(*HH):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cGr",0); a_=parchment("LAWL",(X-.40,.05,.012),.56,.72,8,False,(-PI/2,0,.06)); m_("papw",(.84,.80,.70),.8); b_=parchment("LAWC",(X+.40,.05,.012),.56,.72,8,False,(-PI/2,0,-.05)); [o.data.materials.__setitem__(i,M["papw"]) for o in kids(b_) if o.type=="MESH" for i,m in enumerate(o.data.materials) if m.name.startswith("parch")]
    def seal(x,y,sp): 
        s2=[lathe("waxp",[(.004,.0),(.070,.0),(.085,.006),(.080,.014),(.062,.018),(.004,.018)],"wax",(x,y,.016),n=30),lathe("se1",[(.036,.0),(.042,.004),(.036,.006)],"wax",(x,y,.034),n=30)]+[ball("se2",(x+.018*math.cos(a),y+.018*math.sin(a),.036),.007,"wax",seg=10) for a in[i*2*PI/6 for i in range(6)]]; [visible(o,sp) for o in s2]; return s2
    seal(X-.24,-.18,HH); ts=c8+.86; w=lathe("waxq",[(.004,.0),(.070,.0),(.085,.006),(.080,.014),(.004,.016)],"wax",(X+.52,-.18,.016),n=30); keys(w,"scale",[(c8,(.72,.72,1.3)),(ts,(.72,.72,1.3)),(ts+.10,(1.08,1.08,.8))]); s2=[lathe("se1",[(.036,.0),(.042,.004),(.036,.006)],"wax",(X+.52,-.18,.030),n=30)]+[ball("se2",(X+.52+.018*math.cos(a),-.18+.018*math.sin(a),.032),.007,"wax",seg=10) for a in[i*2*PI/6 for i in range(6)]]; [visible(o,[(ts,c9)]) for o in s2]
    H=hand("HS","cBk",1.0); st_=[cyl("stk",(0,0,.02),.020,.10,"oakbz",.026,n=20),lathe("stp",[(.004,-.065),(.052,-.065),(.056,-.055),(.050,-.035),(.020,-.025),(.018,-.01)],"goldp",n=30)]; parent(st_,H); H.rotation_euler=(0,-.25,-.15); lk(H,[(c8,(X+.56,-.18,.42)),(ts,(X+.52,-.18,.078+.02)),(ts+.32,(X+.52,-.18,.098)),(c9,(X+.62,-.14,.30))])
    LDN=empty("LDN",(X-.52,.50,.10)); CHI=empty("CHI",(X+.28,.50,.10)); cyl("candle",(X,.52,.10),.030,.20,"cCr",n=20); fire([(X,.52,.20,1)],.10,HH,seed=3); firelight(X,.40,.34,4,HH,.04,3)
snd("wood_heavy",ts,1.2,pitch=1.1); snd("squish",ts+.03,.5)
# ================= H: brick and stone rise (x=1200), the wave (x=1400) =================
II=[(c9,c10)]; X=1200
with Set(*II):
    ground("gb",(X,20,0),200,140,"ash2"); [inst("cmn",chimney(4.4+i%3).mesh("cm%d"%i),(X-22+i*7.5+(3 if i>2 else 0),12+3*(i%3),0),0) for i in range(7)]; fl=3; H_=2.9
    for f in range(fl):   # three floors fall into place
        for k,(x,wl) in enumerate(((X-3.6,"bred"),(X+3.6,"bstone"))):
            t=(16.95 if k==0 else 17.35)+.0+.27*f-(0.25 if k==0 else 0); b=B(); W=6.4; b.box(0,3,H_/2,W,6,H_,wl); b.box(0,-.05,H_-.08,W+.12,.24,.18,"bstone" if k==0 else "whtx"); 
            for x_ in(-2.1,0,2.1):
                if f==0 and x_==0: door(b,0,-.0,.12,1.1,2.2,m="doorU" if k==0 else "oakbz"); continue
                win(b,x_,0,1.5,1.0,1.65,-1,"whtz","pane",bars=(1,1)); b.box(x_,-.06,2.46,1.3,.14,.18,"bstone" if k==0 else "whtx")
            if f==fl-1: b.box(0,-.14,H_+.18,W+.3,.45,.36,"bstone" if k==0 else "whtx"); b.box(0,3,H_+.35,W,6,.3,wl)
            o=b.obj("flr",bev=.010); z0=f*H_; keys(o,"location",[(t-.42,(x,1,z0+8)),(t,(x,1,z0)),(t+.07,(x,1,z0+.10)),(t+.14,(x,1,z0))],"QUAD"); easein(o); visible(o,[(max(c9,t-.42),c10)]); snd("stone",t,1.1,pitch=.55+.08*f); 
    g=person("BM","cBl","cBk","top"); stand(g,c9,X-.0,-1.7,0); keys(g["head"],"rotation_euler",[(c9,(0,0,.3)),(17.0,(0,0,.3)),(17.6,(.4,0,-.2)),(c10,(.45,0,-.3))])
JJ=[(c10,c12)]; X=1400
BM=[bhouse(5.2,7,2+(i%2),i+3,wall=("bred","bstone","bbrown","bmod")[i%4],dr=("doorU","sagez","oakbz")[i%3]).mesh("bm%d"%i) for i in range(5)]
with Set(*JJ):
    HS=chicago(X,"ash2",roads="cobble"); ORD=sorted(HS,key=lambda h:(h[0]-X)+.25*h[1]+q.uniform(-3,3)); ORD=[h for h in ORD if -52<h[0]-X<56]
    for k,(x,y,rz,r_) in enumerate(ORD):
        t=c10-.55+3.2*((x-X+52)/96)+q.uniform(-.1,.1); cm=inst("cmk",CMk if False else chimney(4.6).mesh("cmk") if k==0 else bpy.data.meshes["cmk"],(x+1,y,0),rz); 
        if t<21.45: o=inst("bw",BM[(k*3)%5],(x,y,0),rz); keys(o,"scale",[(t,(1,1,.01)),(t+.2,(1,1,1.08)),(t+.3,(1,1,1))]); visible(o,[(max(c10,t),c12)]); visible(cm,[(c10,t+.15)]) if t+.15>c10 else visible(cm,[(-1,-.5)])
        if k%6==0 and c10<t<21.3: snd("stone",t+.2,.8,pitch=.7)
    # the last house comes half out of the ground, stops, sinks back
    L1=(X+11.2,-6.5); o=inst("lasth",BM[0],(L1[0],L1[1],0),0); keys(o,"location",[(c11,(L1[0],L1[1],-4.6)),(c11+.32,(L1[0],L1[1],-2.9)),(c11+.55,(L1[0],L1[1],-3.0)),(c11+1.15,(L1[0],L1[1],-8.3)),(c12,(L1[0],L1[1],-8.6))]); visible(o,[(c11,c12)]); smoke(L1[0],L1[1]-2.8,.1,[(c11,c12)],n=12,h=1.2,s=1.1,col="grey",w=3.0,per=1.1,drift=(.4,-.5))
snd("stone",c11+.30,1.2,pitch=.5); snd("ground",c11+.85,1.3,pitch=.6)
# ================= I: they had lost everything (x=1700), the purse (x=1800) =================
KK=[(c12,c13)]; X=1700
with Set(*KK):
    ground("gb",(X,20,0),200,140,"ash2"); CK=chimney(4.6).mesh("ck"); [inst("ck",CK,(X+x,y,0),rz) for x,y,rz in((-12,13,0),(-6.5,9,.2),(9.5,12,0),(15,16,.3),(3.5,18,0),(-18,18,0),(21,11,0))]; b=B(); [b.bar((X+q.uniform(-14,14),y,.08),(X+q.uniform(-14,14),y+q.uniform(-1,1),q.uniform(.1,.5)),.16,.16,"charx") for y in[4+i*.7 for i in range(16)]]; b.obj("bmsx",bev=0)
    pl=B(); [pl.box(X+2.6+(i-3)*.34+(j%2)*.1,2.6+k*.36,.10+j*.185,.32,.33,.175,"bricksolid%d"%q.randrange(3)) for j in range(6) for i in range(7) for k in range(2)]; pl.obj("pile",bev=.008); sg=B(); sg.box(X+2.7,2.35,1.62,1.3,.05,.62,"freshx"); sg.box(X+2.7,2.42,1.4,.07,.07,.7,"oldz"); sg.obj("sgn",bev=.008); [cyl("cn",(X+2.36+i*.17,2.315,1.62),.070,.02,"goldp",rot=(PI/2,0,0),n=24) for i in range(5)]
    F_=[]
    for i,(x0,x1,y0,y1,ck,h,sk,s_) in enumerate(((-2.2,.55,-1.6,1.2,"cBr","brim",None,1),(-3.0,-.25,-1.8,1.1,"cRd","bonnet","cBk",.95),(-2.6,.15,-2.1,.75,"cGr","cap",None,.62))): g=person("FM%d"%i,ck,"cBk",h,skirt=sk,s=s_); walk(g,c12,c12+1.35,(X+x0,y0),(X+x1,y1),stop=True,step="step_gravel" if i<2 else None,vol=.5); keys(g["head"],"rotation_euler",[(c12+1.3,(0,0,0)),(c12+1.7,(-.28,0,.1*(i-1))),(c13,(-.30,0,.1*(i-1)))])
    smoke(X-8,14,.4,KK,n=8,h=7,s=1.6,col="grey",w=1.4,drift=(1.6,.3),per=3.6)
LL=[(c13,c14)]; X=1800
with Set(*LL):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oldy") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cTl",0); b=B()
    for lv in range(5):
        for i in range(4-(lv%2)): b.box(X+.42+(i-1.5+.5*(lv%2))*.225,.12,.034+lv*.068,.213,.10,.064,"bricksolid%d"%q.randrange(3))
    b.obj("bks",bev=.004); PU=empty("PU",(X-.22,-.02,.40)); lathe("pur",[(.012,-.17),(.055,-.165),(.090,-.12),(.095,-.06),(.060,-.005),(.050,.0),(.066,.022),(.060,.024),(.044,.0)],"tan",n=30).parent=PU; curve("strp",[(.053*math.cos(a),.053*math.sin(a),0) for a in[i*2*PI/20 for i in range(20)]],.006,"cRd",True).parent=PU; t0=c13+.55; keys(PU,"rotation_euler",[(c13,(0,0,0)),(c13+.25,(0,0,0)),(t0,(0,2.75,0)),(t0+.2,(0,2.6,0)),(t0+.32,(0,2.9,0)),(t0+.44,(0,2.65,0)),(t0+.56,(0,2.9,0)),(c14,(0,2.8,0))]); H=hand("HP","cBr",.95); H.rotation_euler=(0,-.1,PI); lk(H,[(c13,(X-.275,-.02,.36)),(t0,(X-.25,-.02,.43)),(c14,(X-.25,-.02,.43))])
    for i,(dt,x) in enumerate(((.02,-.17),(.34,-.12))): o=lathe("cn",[(.0,0),(.026,0),(.028,.002),(.028,.007),(.026,.009),(.0,.009)],"goldp",(0,0,0),n=28); t=t0+dt; lk(o,[(t,(X-.19,-.02,.36)),(t+.24,(X+x,-.10-.05*i,.012)),(t+.32,(X+x+.02,-.12-.05*i,.045)),(t+.42,(X+x+.05,-.14-.05*i,.004))],"QUAD"); keys(o,"rotation_euler",[(t,(1.2,0,0)),(t+.24,(1.0,.5,0)),(t+.42,(0,0,0))]); visible(o,[(t,c14)]); snd("coin",t+.24,1.1); snd("coin",t+.42,.5)
snd("coin_bag",c13+.35,.5); snd("cloth",t0+.35,.6)
# ================= J: the line on the map (x=1900) =================
MM=[(c14,c19)]; X=1900
with Set(*MM):
    b=B(); [b.box(X-4+.5*i,0,-.05,.485,7,.06,"oakby") for i in range(17)]; b.obj("table",bev=.006); box("bw",(X,4.2,1.4),(20,.1,6),"cGr",0); m_("mapp",(.78,.67,.47),.85); bump(M["mapp"],9,.3,.004); m_("lakeb",(.10,.30,.42),.6); m_("redl",(.80,.03,.02),.5,Emission_Color=(1,.03,.01,1),Emission_Strength=.35); box("mp",(X,.25,-.012),(3.7,2.5,.016),"mapp",.004)
    b=B(); [b.box(X-1.75+i*.25,.25,-.002,.028,2.4,.004,"parch") for i in range(12)]; [b.box(X-.45,-.9+i*.25,-.0025,2.7,.028,.004,"parch") for i in range(10)]; b.obj("grid",bev=0); plate("lk",[[(X+1.02,-1.0),(X+1.85,-1.0),(X+1.85,1.5),(X+1.12,1.5),(X+1.18,1.0),(X+1.05,.5),(X+1.16,.0),(X+1.0,-.5)]],.006,"lakeb",(0,0,0),.001); curve("riv",crom([(X+1.1,.55,.001),(X+.6,.52,.001),(X+.35,.55,.001),(X+.22,.95,.001),(X-.05,1.45,.001)],6),.016,"lakeb"); curve("riv",crom([(X+.35,.55,.001),(X+.18,.2,.001),(X+.05,-.3,.001),(X-.35,-.95,.001)],6),.016,"lakeb")
    LP=crom([(X+1.02,-.42,.008),(X+.4,-.46,.008),(X-.30,-.44,.008),(X-.62,-.38,.008),(X-.66,.2,.008),(X-.64,.88,.008),(X-.3,.98,.008),(X+.4,.98,.008),(X+1.12,1.00,.008)],8); ln=curve("LINE",LP,.013,"redl"); tL0,tL1=27.62,29.10
    for t,v in((tL0,0.0),(tL1,1.0)): ln.data.bevel_factor_end=v; ln.data.keyframe_insert("bevel_factor_end",frame=1+t*FPS)
    lin(ln.data); H=hand("HL","cBk",1.0); pn=cyl("pn",(.012,0,.055),.011,.26,"cRd",.004,rot=(PI-.35,0,.3),n=14); pn.parent=H; pn.location=(-.012,.005,.055); D=[0]; [D.append(D[-1]+math.dist(a,b_)) for a,b_ in zip(LP,LP[1:])]
    for f in range(fr(c14),fr(c15)+1):
        t=(f-1)/FPS; u=max(0,min(1,(t-tL0)/(tL1-tL0)))*D[-1]; i=next((j for j in range(len(D)-1) if u<=D[j+1]),len(D)-2); w=(u-D[i])/max(1e-6,D[i+1]-D[i]); p=Vector(LP[i]).lerp(Vector(LP[i+1]),w); lift=.25*max(0,1-(t-c14)/.4)+.2*max(0,(t-tL1)/.1)*0; H.location=p+Vector((.012,.0,.075+lift)); H.rotation_euler=(0,-.3,-.45); H.keyframe_insert("location",frame=f); H.keyframe_insert("rotation_euler",frame=f)
    visible(H,[(c14,c15)]); 
    TB=toy("bred","slatex").mesh("tb"); TS=toy("bstone","slatex").mesh("ts"); TW=toy("freshx","freshy").mesh("tw"); q8=random.Random(5); INS=[];OUT=[]
    for i in range(14):
        for j in range(10):
            x,y=X-1.62+i*.25-.0,-.775+j*.25; 
            if x>X+.93 or (abs(x-X-.35)<.30 and abs(y-.55)<.09 and x>X+.30): continue
            ins=x>X-.60 and -.40<y<.93; (INS if ins else OUT).append((x,y))
    WD=set(q8.sample(range(len(INS)),11))
    for k,(x,y) in enumerate(INS):
        if any(math.hypot(x-(X+a),y-b_)<.10 for a,b_ in((.35,.55),(.25,.9),(.18,.2),(.05,-.3),(.6,.52),(.85,.53))): continue
        t=30.35+.75*q8.random(); wd=k in WD; o=inst("tI",TB if q8.random()<.7 else TS,(x,y,0),q8.choice((0,PI/2,0)),.150); pop(o,t,.22,.150); visible(o,[(t,c19 if not wd else 34.35+.09*(k%11))])
        if wd: t2=34.30+.09*(k%11); o2=inst("tX",TW,(x,y,0),0,.165); keys(o2,"scale",[(t2,(.05,.05,.05)),(t2+.12,(.205,)*3),(t2+.24,(.180,)*3)]); visible(o2,[(t2,c19)]); snd("wood_light",t2+.1,.7)
    for x,y in OUT: t=32.05+.80*q8.random(); o=inst("tO",TW,(x,y,0),q8.choice((0,PI/2,0)),.140); pop(o,t,.22,.140); visible(o,[(t,c19)])
for i in range(5): snd("stone",30.42+.15*i,.7,pitch=1.4); snd("wood_light",32.12+.16*i,.8)
snd("pen",tL0,1); snd("pen",tL0+.5,1); snd("pen",tL0+1.0,1)
# ================= K: not the fancy choice (x=2000) =================
NN=[(c19,c20)]; X=2000
with Set(*NN):
    ground("gn",(X,20,0),200,140,"lawn"); forest(X-45,X+45,20,46,40,NN,"leaf",(1.2,1.7),4); b=B(); w=9.5; b.box(-1.2+0,6,3.9,w,7,7.8,"bstone"); b.box(-1.2,2.35,7.9,w+.6,.9,.5,"whtx"); b.box(-1.2,2.2,.25,w+.4,1.4,.5,"bstone"); x0=-1.2
    for f in(0,1): [win(b,x0+x,2.48,2.0+f*3.5,1.05,2.0,-1,"whtz","pane",bars=(1,2)) for x in(-3.6,-2.0,2.0,3.6)]
    [b.cyl(x0+x,1.55,3.9,.26,6.8,"whtz",22,.22) for x in(-1.25,-.42,.42,1.25)]; b.prism([(x0-1.9,7.45),(x0+1.9,7.45),(x0,8.7)],1.0,2.4,"whtx"); b.box(x0,1.6,7.35,3.7,1.4,.25,"whtx"); door(b,x0,2.46,.5,1.3,2.8,m="doorU"); [b.box(x0,1.0-.3*i,.40-.12*i,3.6+.4*i,.32,.14,"bstone") for i in range(4)]; b.box(x0,6,8.4,w+.2,7.2,.8,"slatex"); b.obj("villa",(X-4.6,0,0),bev=.012)
    whouse(5.0,4.2,2.6,2.0,"fresh","shin","whtz","oakbz","pane",True,(-1.6,1.6),True).obj("cott",(X+5.2,3.4,0),bev=.008); b=B(); [b.box(X+2.2+i*.42,-.3,.42,.09,.03,.80,"whtz") for i in range(15)]; [b.box(X+5.2,-.27,z,6.2,.03,.07,"whtx") for z in(.25,.62)]; b.obj("fence",bev=.004)
    smoke(X+6.7,3.7,6.4,NN,n=7,h=3,s=.6,col="white",w=.1,drift=(.6,.1),per=2.6); g=person("FA","cPl","cBk","top"); walk(g,c19,c20,(X-1.4,-1.2),(X+.6,-1.2),step="step_stone",vol=.4); keys(g["head"],"rotation_euler",[(c19,(0,0,0)),(c19+.8,(.12,0,.5)),(c20,(.12,0,.6))])
# ================= L: a roof over the family (x=2100) =================
OO=[(c20,43)]; X=2100
with Set(*OO):
    ground("gn",(X,20,0),200,140,"meadow"); hills(X,60,220,50,10,"foli2",OO,4); forest(X-50,X+50,16,44,46,OO,"mix",(1.1,1.7),9); w,d,h,g_=5.6,4.4,2.6,2.0; b=B(); b.box(0,0,.14,w+.1,d+.1,.36,"bstone"); z0=.30
    n=round(h/.17); [b.box(0,d/2,z0+.17*(i+.5),w,.10,.185,"freshx") for i in range(n)]; [b.box(s*w/2,0,z0+.17*(i+.5),.10,d,.185,"freshy") for s in(-1,1) for i in range(n)]
    for i in range(n):   # the front with a door and two windows
        z=z0+.17*(i+.5)
        for a,c in((-2.8,-2.25),(-1.15,-.55),(.55,1.15),(2.25,2.8)): b.box((a+c)/2,-d/2,z,c-a,.10,.185,"freshx")
        if not(.85<z-z0<2.1): [b.box(s*1.70,-d/2,z,1.12,.10,.185,"freshx") for s in(-1,1)]
        if z-z0>2.05: b.box(0,-d/2,z,1.12,.10,.185,"freshx")
    for s in(-1,1): win(b,s*1.70,-d/2-.02,z0+1.48,1.02,1.20,-1,"whtz","lit2",bars=(1,1))
    b.box(0,0,z0+.0,w,d,.05,"oldy"); [b.box(k*.55,-d/2-.02,z0+1.05,.10,.14,2.1,"whtz") for k in(-1,1)]; b.box(0,-d/2-.02,z0+2.13,1.25,.14,.12,"whtx"); b.obj("walls",(X,0,0),bev=.006); r=B(); roof(r,w,d,0,g_,"shin",.32,trim="whtx"); r.prismx([(-d/2,0),(d/2,0),(0,g_-.05)],-w/2-.03,w/2+.03,"freshy"); rf=r.obj("roof",bev=.006); tr=40.44; keys(rf,"location",[(c20,(X,0,z0+h+2.6)),(tr,(X,0,z0+h)),(tr+.08,(X,0,z0+h+.07)),(tr+.16,(X,0,z0+h))],"QUAD"); easein(rf)
    for i,(x,y,ck,h_,sk,s_) in enumerate(((-.42,-3.1,"cBr","brim",None,1),(.42,-3.15,"cRd","bonnet","cCr",.95),(.02,-3.5,"cGr","cap",None,.60),(-.98,-3.4,"cOc","bonnet","cBl",.52))): g=person("FY%d"%i,ck,"cBk",h_,skirt=sk,s=s_); stand(g,c20,X+x,y,PI+(.15 if x<0 else -.15)); keys(g["head"],"rotation_euler",[(c20,(.5,0,.1)),(tr,(.35,0,.1)),(tr+.5,(0,0,-.1*(i-1))),(43,(0,0,-.1*(i-1)))]); [arms(g,t,(0,0,.1),(0,0,.1) if t<tr+.4 else (0,.0,.1)) for t in(c20,tr+.4)]
    arms(g,tr+.45,(0,0,.1),(0,0,.1)); [arms(g,tr+.6+.15*k,(2.6,-.35-.2*(k%2),.2),(2.6,.35+.2*(k%2),.2)) for k in range(6)]
    firelight(X,-.5,1.6,140,[(c20,43)],.4,3,(1,.66,.32),grow=(tr-.1,tr+.4)); firelight(X-1.5,-6.0,3.2,260,OO,1.0,5,(1,.75,.5))
snd("wood_heavy",tr,1.5,pitch=.6); snd("wood",tr+.16,.7,pitch=.8)
# ================= light, camera =================
mood([(0,"morning"),(c1,"day"),(c2,"dusk"),(c3,"noon"),(c5,"dusk"),(c7,"grey"),(c8,"inside"),(c9,"grey"),(c13,"studiob"),(c14,"studio"),(c19,"day"),(c20,"dusk")])
fstop([(0,8),(c2,9),(c3,8),(c8,10),(c9,8),(c13,10),(c14,10),(c19,8)])
shots([(0,(-3,-17,15),(0,26,1.5),(0,-14,13),(1,26,1.5)),
 (c1,(199.2,-2.0,.95),(200.2,1.1,.72),(199.6,-1.6,.90),(200.2,1.1,.72)),
 (c2,(299.72,-1.15,.44),(299.80,.1,.30),(299.88,-.72,.32),(300.0,.05,.10)),
 (c3,(400.3,-3.9,1.25),(400.2,10,2.2),(400.1,-3.3,1.15),(400.2,10,2.1)),
 (c4,(499.0,-3.5,1.75),(500.05,0,1.22),(499.3,-2.8,1.65),(500.05,0,1.18)),
 (c5,(691,-24,21),(696,26,3),(694,-28,24),(698,26,3)),
 (c6,(670,24.0,2.0),(690,24.6,4.8),(673,24.2,2.0),(692,24.6,4.8)),
 (c7,(998.8,-5.6,2.3),(1000.0,4,1.75),(999.8,-5.0,2.2),(1000.2,4,1.75)),
 (c8,(1099.92,-1.12,.82),(1100.02,.02,.04),(1100.05,-1.0,.72),(1100.05,.02,.04)),
 (c9,(1199.0,-12.5,2.6),(1200,1,4.3),(1199.7,-11.4,2.4),(1200,1,4.3)),
 (c10,(1395,-19,19),(1400,26,1),(1399,-22,21),(1403,26,1)),
 (c11,(1409.4,-19.0,2.8),(1411.2,-8,1.9),(1409.8,-18.0,2.6),(1411.2,-8,1.5)),
 (c12,(1698.6,-5.8,1.9),(1700.4,2.2,1.30),(1699.0,-4.6,1.8),(1700.7,2.2,1.25)),
 (c13,(1799.95,-1.12,.42),(1800.03,0,.23),(1800.0,-.98,.38),(1800.03,0,.21)),
 (c14,(1899.8,-2.05,1.62),(1900.02,.16,.0),(1899.95,-1.85,1.55),(1900.05,.18,.0)),
 (c15,(1899.95,-1.75,1.25),(1900.18,.22,.0),(1900.15,-1.45,1.05),(1900.22,.24,.0)),
 (c16,(1899.2,-1.95,1.15),(1899.75,.05,.0),(1898.9,-1.75,1.05),(1899.65,.05,.0)),
 (c17,(1900.3,-1.35,1.35),(1900.15,.22,.0),(1900.2,-1.15,1.20),(1900.12,.24,.0)),
 (c18,(1900.55,-.85,.80),(1900.12,.24,.0),(1900.35,-.75,.72),(1900.10,.26,.0)),
 (c19,(1999.8,-12.4,2.4),(2000.0,3,3.0),(2000.6,-11.0,2.3),(2000.6,3,2.9)),
 (c20,(2098.6,-10.6,1.9),(2100,0,2.7),(2099.4,-8.6,1.7),(2100,0,2.25))],END)
cut_holds(CUT)
finish(END,{"Y71":(Y71,(0,0,0)),"B17":(B17,(0,0,0)),"P90":(P90,(0,0,0)),"LDN":(LDN,(0,0,0)),"CHI":(CHI,(0,0,0))})
