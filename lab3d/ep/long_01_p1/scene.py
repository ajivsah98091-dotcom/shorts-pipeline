"""LONG 01, part 1: houses burned for their nails, 94 of 100, paper houses, London. Sets along x: 0 house at dusk, 100 ashes, 200 falling frame, 300 bowl of nails, 600 suburb, 900 hundred houses, 1100 Europeans, 1200 paper house, 1300 sticks, 1400 London street, 1500 bakery."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from long01 import *
END=30.5-1/24; q=random.Random(1)
CUT=[1.72,3.80,4.60,5.66,8.05,9.95,11.95,14.20,16.25,18.36,20.35,22.45,23.80,25.65,27.62,29.05]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16=CUT
FM=nailmesh(.105); FN=nailmesh(.105,"naill")
# ================= A: the empty house at dusk (x=0) =================
A=[(0,c1),(c2,c4)]
with Set(*A):
    ground("ga",(0,10,0),260,150,"meadow"); whouse().obj("HA",(0,0,0)); hills(0,62,240,50,15,"foli2",A,2)
    forest(-60,60,14,44,70,A,"mix",(.9,1.5),1,keep=lambda x,y:abs(x)<9 and y<20)
    b=B(); [b.box(-7.5+i*1.5,-6.2+.12*math.sin(i*2),.55,.12,.12,1.1,"oldz") for i in range(-4,2)]; [b.box(-6.75+i*1.5,-6.2,z,1.55,.06,.12,"oldx",(0,.02*math.sin(i*3+z*9),0)) for i in range(-4,1) for z in(.45,.85)]; b.obj("fence")
    # full fire (0 to 1.72, and behind the watchers)
    B_=[(0,c1),(c3,c4)]; RIDGE=[(x,.0,5.35,1.15) for x in(-3.1,-2.3,-1.5,-.7,.1,.9,2.6,3.2)]; SLOPE=[(x,-1.5+.35*math.sin(x*3),4.05+.18*math.sin(x*3),.95) for x in(-2.9,-2.0,-1.0,.1,1.1,2.1,3.0)]; WINS=[(sx*2.1+dx,-2.46,1.42,.72) for sx in(-1,1) for dx in(-.3,.05,.32)]; EAVE=[(x,-2.75,2.95,.55) for x in(-2.3,-1.9,1.9,2.4,.2)]
    fire(RIDGE+SLOPE,1.7,B_,k=3,seed=1); fire(WINS+EAVE,1.35,B_,k=2,seed=2); fire([(3.35,y,1.5,.8) for y in(-1.2,-.9,1.0)]+[(3.4,0,3.9,.9)],1.3,B_,k=2,seed=3)
    for sx in(-1,1): o=box("glw",(sx*2.1,-2.432,1.85),(.94,.01,1.24),"lit",0); visible(o,B_)
    smoke(.6,.4,6.6,B_,n=20,h=9,s=2.1,col="black",drift=(1.6,.5),w=2.2); sparks(0,-.3,5.6,B_,n=130,r0=2.6,r=.026,seed=3); sparks(0,-2.6,3.0,B_,n=50,r0=2.4,r=.018,seed=4,up=1.7)
    firelight(0,-4.6,3.0,620,B_,1.0,1); firelight(0,-1.2,7.0,420,B_,1.0,2); firelight(-2.1,-3.0,1.8,70,B_,.3,3); firelight(2.1,-3.0,1.8,70,B_,.3,4)
snd("wood_heavy",.62,.7,pitch=.6)
# the torch: a man holds it to the dry wood at the corner
with Set((c2,c3)):
    g=person("LI","cBr","cBk","brim"); stand(g,c2,-4.35,-3.15,-PI*.27); T=torch("TO"); T.parent=g["elR"]; T.location=(0,.47,-.42); T.rotation_euler=(-1.0,0,0); arms(g,c2,(.15,0,.2),(.75,.0,.62)); arms(g,c2+.32,(.15,0,.2),(1.02,.0,.50)); arms(g,c3,(.15,0,.2),(1.02,0,.50)); head_=g["head"]
    fire([(0,0,-.02,1)],.42,[(c2,c3)],par=T,k=2,seed=5); b=B(); [b.bar((-3.35+q.uniform(-.45,.45),-2.72+q.uniform(-.25,.2),.02),(-3.25+q.uniform(-.25,.35),-2.55+q.uniform(-.05,.1),q.uniform(.5,.95)),.03,.03,"oldx") for _ in range(26)]; b.obj("brush",bev=0)
    fire([(-3.3+.17*i,-2.72,.15+.05*i,.9) for i in range(-2,4)],.95,[(c2,c3)],grow=(c2-.30,c3-.25),k=2,seed=6); fire([(-3.0+.2*i,-2.55,.9+.28*i,.7) for i in range(4)],.9,[(c2,c3)],grow=(c2+.05,c3-.05),k=2,seed=16); firelight(-3.6,-3.5,1.3,120,[(c2,c3)],.25,5,grow=(c2-.2,c3)); firelight(-3.6,-3.2,1.7,25,[(c2,c3)],.15,7)
    snd("match",c2+.10,1); snd("fire_near",c2+.35,.9,dur=.9)
# they wait: three people from behind
with Set((c3,c4)):
    for i,(x,h,ck,sk) in enumerate(((-2.0,"brim","cBr",None),(-.95,"bonnet","cRd","cBk"),(1.65,"cap","cGr",None))):
        g=person("W%d"%i,ck,"cBk",h,skirt=sk); stand(g,c3,x,-9.0+.3*(i%2),.10*(1-i)); arms(g,c3,(.1,0,.15),(.1,0,.15)); keys(g["head"],"rotation_euler",[(c3,(0,0,0)),(c3+.6,(.08,0,.25*(1-i))),(c4,(0,0,.1))])
    # ================= B: grey ashes in the morning (x=100) =================
BB=[(c1,c2),(c4,c5)]; X=100
def ashz(x,y,N=noise): d=math.hypot((x-X)/5.2,(y-3.0)/5.0); return -.02+max(0,1-d**2.2)*(.16+.13*N.noise((x*.9,y*.9,2))+.07*N.noise((x*2.6,y*2.6,5))+.025*N.noise((x*9,y*9,1)))
with Set(*BB):
    ground("gb",(X,10,-.03),260,150,"meadow"); terrain("ASH",X,3.2,15,14,150,lambda x,y,N:ashz(x,y),"ash"); hills(X,62,240,50,15,"foli2",BB,2); forest(X-60,X+60,16,44,70,BB,"mix",(.9,1.5),1)
    chimney(5.4).obj("CHB",(X+1.75,5.6,.05)); b=B()
    for i in range(30):
        x,y=X+q.uniform(-4.4,4.4),q.uniform(1.4,7.5); a=q.uniform(0,PI); L=q.uniform(.7,2.4); z=ashz(x,y); 
        if math.hypot(x-X,y)<1.2 or (abs(x-X-1.75)<1.3 and y>4.6): continue
        b.bar((x-L/2*math.cos(a),y-L/2*math.sin(a),z+.02),(x+L/2*math.cos(a),y+L/2*math.sin(a),z+q.uniform(.05,.55)),q.uniform(.08,.17),q.uniform(.08,.17),"charx")
    for x,y,h in((X-3.1,5.4,2.1),(X-3.1,1.9,1.2),(X+3.4,2.2,1.6),(X-1.0,5.9,1.4)): b.bar((x,y,0),(x+.12,y+.05,h),.17,.17,"charx")
    b.obj("beams",bev=.01); smoke(X-1.8,4.6,.3,BB,n=9,h=4.5,s=.8,col="white",drift=(.7,.2),per=4.2,w=1.4); smoke(X+2.6,3.4,.3,BB,n=6,h=3.5,s=.55,col="white",drift=(.6,.2),per=4.0,seed=3)
# one hand lifts one nail
with Set((c1,c2)):
    NY=.02; z0=ashz(X,NY)+.0; q2=random.Random(8); b=B()
    for i in range(130): x,y=X+q2.uniform(-.55,.55),q2.uniform(-.30,.75); r=q2.uniform(.006,.022); b.box(x,y,ashz(x,y)+r*.2,r*2.4,r*1.6,r,q2.choice(("charx","ash2","ash","chary")),(q2.uniform(-.5,.5),q2.uniform(-.5,.5),q2.uniform(0,3)))
    b.obj("crumbs",bev=.002)
    for i in range(7): x,y=X+(-.30,-.21,.27,.36,-.10,.18,-.36)[i],(.10,.26,.16,.34,.36,-.02,.42)[i]; o=inst("nx",FM,(x,y,ashz(x,y)+.012),q2.uniform(0,6),1,PI/2-.12); 
    H=hand("HN","cBr",.9); n=inst("NL",nailmesh(.115),(0,0,-.095)); n.parent=H; n.rotation_euler=(0,.05,.4); H.rotation_euler=(0,.10,-.35); gz=z0+.045
    lk(H,[(c1,(X+.05,NY-.01,gz+.055)),(c1+.30,(X,NY,gz)),(c1+.52,(X,NY,gz)),(c1+1.15,(X-.01,NY-.02,gz+.150)),(c2,(X-.015,NY-.03,gz+.165))]); keys(H,"rotation_euler",[(c1+.52,(0,.10,-.35)),(c1+1.2,(0,-.10,-.15)),(c2,(0,-.05,.05))])
    n.parent=None; n.location=(X,NY,gz-.095); n.rotation_euler=(.25,.18,.4); lk(n,[(c1+.52,(X,NY,gz-.095)),(c1+1.15,(X-.01,NY-.02,gz+.055)),(c2,(X-.015,NY-.03,gz+.070))]); keys(n,"rotation_euler",[(c1+.52,(.25,.18,.4)),(c1+1.15,(.02,.05,.9)),(c2,(.0,-.04,1.5))])
    jet("dust",(X,NY,gz+.05),(0,0,-.05),.12,60,.0028,c1+.55,c1+1.5,[(c1+.55,c2)],life=.5,r0=.025,floor=z0-.02,stretch=1,m="ash")
snd("ground",c1+.30,.35,pitch=1.5); snd("sprinkle",c1+.62,.7); snd("metal_light",c1+.95,.7)
# they pick through the ashes
with Set((c4,c5)):
    for i,(x,y,rz,ck,h,sk) in enumerate(((X-2.5,1.6,-.5,"cBr","brim",None),(X-.35,2.5,.6,"cRd","bonnet","cBk"),(X+1.3,1.2,.9,"cGr","cap",None),(X+3.3,3.1,2.4,"cOc","brim",None))):
        g=person("P%d"%i,ck,"cBk",h,skirt=sk); r=g["root"]; stand(g,c4,x,y,rz,ashz(x,y)-.02); d=.25*i
        for k,v in((0,.95),(.7,1.18),(1.3,.90),(1.9,1.15),(2.4,1.0)): bend(g,[(c4+k,v if not sk else v*.92)]); arms(g,c4+k,(.95+.12*math.sin(k*4+i),0,.25),(.95-.25*math.sin(k*4+i),0,.35))
        if sk: g["hipL"].hide_render=True
    b=B(); b.cyl(0,0,.16,.20,.32,"oldz",18,.25); b.cyl(0,0,.33,.265,.03,"nail",18); b.obj("bucket",(X+.55,1.75,ashz(X+.55,1.75)-.02),bev=.004); o=heap("hb",FM,60,.20,.07,(X+.55,1.75,ashz(X+.55,1.75)+.29),3)
    n=inst("nt",nailmesh(.13),(X+.62,1.70,1.0)); keys(n,"location",[(c4+1.05,(X+.95,1.5,.55)),(c4+1.25,(X+.74,1.62,.78)),(c4+1.50,(X+.57,1.74,ashz(X+.5,1.7)+.36))]); keys(n,"rotation_euler",[(c4+1.05,(0,0,0)),(c4+1.5,(3,5,1))]); visible(n,[(c4+1.05,c5)]); snd("metal_light",c4+1.5,.8)
snd("step_gravel",c4+.25,.5); snd("step_gravel",c4+.95,.5); snd("sprinkle",c4+1.85,.5)
# ================= C: the frame falls (x=200) =================
CC=[(c5,c6)]; X=200
with Set(*CC):
    ground("gc",(X,10,0),260,150,"meadow"); hills(X,62,240,50,15,"foli2",CC,2); forest(X-60,X+60,16,44,60,CC,"mix",(.9,1.5),1); chimney(5.4).obj("CHC",(X+1.9,.9,0)); tf=c5+.62
    def beam(p,L,w,ax,ang,delay,name="bm",tilt=0):
        e=empty(name,p); o=box(name+"o",(0,0,L/2),(w,w,L),"charz",.02); o.parent=e; F_=fire([(0,-.08,L*u,.55) for u in(.35,.7,.98)],1.0,CC,par=e,k=1.6,seed=int(p[0]*10+p[1]*7)); t=tf+delay
        keys(e,"rotation_euler",[(c5,(tilt,0,0)),(t,(tilt+.02,0,0) if ax==0 else (tilt,.02,0)),(t+.72,tuple((tilt if j==0 else 0)+(ang if j==ax else 0) for j in range(3)))],"QUAD")
        for fc in fcurves(e): [setattr(k,"easing","EASE_IN") for k in fc.keyframe_points]
        return e
    for i,x in enumerate((-3.1,-1.9,-.75,.75,1.9,3.1)): beam((X+x,-2.3,0),2.9,.17,0,1.45 if i%2 else 1.38,.10*i,"b1%d"%i); beam((X+x,2.3,0),2.9,.17,0,-1.40,.12+.07*i,"b2%d"%i)
    RF=empty("RF",(X,0,2.9)); b=B(); b.box(0,0,2.3,6.6,.17,.17,"charx"); [b.box(0,s*2.3,.05,6.5,.18,.18,"charx") for s in(-1,1)]; [b.bar((x,s*2.4,.05),(x,0,2.3),.13,.13,"charx") for x in(-3.1,-1.9,-.75,.75,1.9,3.1) for s in(-1,1)]; [b.box(x,-1.2+.1*x%1,1.2,1.5,.9,.05,"chary",(.78,0,0)) for x in(-2.4,1.2)]; o=b.obj("rfo"); o.parent=RF
    fire([(x,s*.9*(1+j),2.2-1.05*j,.9) for x in(-3,-2,-1,0,1,2,3) for j,s in((0,-.2),(1,-1))],1.35,CC,par=RF,k=2,seed=9); keys(RF,"location",[(c5,(X,0,2.9)),(tf,(X,0,2.86)),(tf+.55,(X-.25,-.15,-.05))],"QUAD"); keys(RF,"rotation_euler",[(c5,(0,0,0)),(tf,(.0,.02,0)),(tf+.55,(.08,-.13,.05))],"QUAD")
    for o in(RF,):
        for fc in fcurves(o): [setattr(k,"easing","EASE_IN") for k in fc.keyframe_points]
    fire([(X+q.uniform(-3.4,3.4),q.uniform(-2.6,1.8),.05,1) for _ in range(16)],1.35,CC,k=2,seed=10); smoke(X,0,2.6,CC,n=18,h=9,s=2.2,col="black",w=2.5); sparks(X,-.6,1.2,CC,n=90,r0=2.6,seed=6); sparks(X,-.8,.4,[(tf+.5,c6)],n=420,up=5.2,spread=3.0,r0=2.8,r=.03,seed=7,t0=tf+.5)
    firelight(X,-4.6,2.6,700,CC,1.0,8); firelight(X,0,4.6,380,CC,1.0,9)
    snd("creak",tf-.35,1); snd("wood_heavy",tf+.15,.9,pitch=.7); snd("wood_heavy",tf+.55,1.5,pitch=.5); snd("plank",tf+.80,1,pitch=.7); snd("wood",tf+1.0,.8,pitch=.7)
# ================= D: the nails are treasure (x=300) =================
DD=[(c6,c7)]; X=300
with Set(*DD):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,6,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,3.2,1.4),(14,.1,5),"cBr",0)
    lathe("bowl",[(.07,0),(.10,.004),(.155,.045),(.185,.095),(.190,.110),(.178,.110),(.150,.055),(.004,.022)],"oakbx",(X,0,0),n=56); heap("H1",FN,150,.115,.045,(X,0,.080),4,.30); heap("H1b",FN,60,.125,.012,(X,0,.108),6,.12)
    q3=random.Random(4)
    for i in range(34):
        t=c6+.02+i*.045; a=q3.uniform(0,6.28); r=.05*q3.random(); o=inst("nf",FN,(X,0,.5)); z1=.140+.02*q3.random()-r*.2; keys(o,"location",[(t,(X+.05+r*.3*math.cos(a),r*.3*math.sin(a),.62)),(t+.27,(X+r*math.cos(a),r*math.sin(a),z1)),(t+.36,(X+r*1.05*math.cos(a),r*1.05*math.sin(a),z1-.012))],"QUAD"); keys(o,"rotation_euler",[(t,(q3.uniform(0,6),q3.uniform(0,6),0)),(t+.36,(PI/2+q3.uniform(-.3,.3),q3.uniform(0,6),q3.uniform(0,6)))],"LINEAR"); visible(o,[(max(c6,t),c7)])
        if i%4==0: snd("coins_hit" if i%8 else "metal_light",t+.27,.75)
    for i,(x,y) in enumerate(((-.27,-.10),(.30,-.06),(.25,.13),(-.33,.10))): inst("no",FN,(X+x,y,.012),1.1*i+.4,1,PI/2-.10)
    light("SPOT","key",(X-.8,-.7,1.2),(X,0,.08),95,(1,.66,.32),DD,spot_size=.75,shadow_soft_size=.05); light("AREA","rim",(X+.9,.9,.7),(X,0,.1),30,(1,.74,.40),DD,size=.5)
# ================= E: a giant nail and the suburb (x=600) =================
EE=[(c7,c9)]; X=600
with Set(*EE):
    ground("ge",(X,60,0),420,260,"lawn"); SM=[suburb(c).mesh("s") for c in("blu","wht","butter","sage")]; th=12.56
    b=B(); [b.box(X,yy,.012,300,7,.03,"asph") for yy in(-1.5,41.5,84.5)]; [b.box(X,yy+s*4.6,.03,300,1.5,.05,"conc0") for yy in(-1.5,41.5,84.5) for s in(-1,1)]; [b.box(X-146+i*4,yy,.035,1.8,.14,.01,"butterx") for i in range(74) for yy in(-1.5,41.5,84.5)]; b.obj("road",bev=0)
    HS=[]
    for r_,(y,rz) in enumerate(((14.5,0),(26.5,PI),(57.5,0),(69.5,PI),(100,0))):
        for i in range(-5,6):
            x=X+i*19.5+(3 if r_%2 else -2); o=inst("hs",SM[(i*3+r_*2)%4],(x,y,0),rz); HS.append((o,abs(i),r_)); b=B(); s_=1 if rz==0 else -1
            b.box(x+s_*6.4,y-s_*8.4,.02,3.6,9.6,.04,"conc1"); b.obj("dw",bev=0)
    for o,i,r_ in HS:
        if r_==0 and i<2: d=.12+.05*i; keys(o,"location",[(th,o.location.copy()),(th+d,o.location+Vector((0,0,.5))),(th+d+.16,o.location.copy())])
    forest(X-100,X+100,8,110,90,EE,"leaf",(.8,1.15),4,keep=lambda x,y:any(abs(y-a)<8.0 for a in(-1.5,41.5,84.5)) or any(abs(y-a)<7.2 and abs(((x-X+2+(-3-2 if k%2 else 0))+9.75)%19.5-9.75)<11 for k,a in enumerate((14.5,26.5,57.5,69.5,100))))
    NB=inst("NBIG",nailmesh(5.2,"naill"),(X,4.6,0)); bevel(NB,.03); keys(NB,"location",[(c7,(X,4.6,2.6)),(th,(X,4.6,-1.0))],"QUAD",-1); [setattr(k,"easing","EASE_IN") for fc in fcurves(NB) for k in fc.keyframe_points]; NB.rotation_euler=(.05,.09,.5)
    b=B(); [b.box(X+.55*math.cos(a)*q.uniform(.7,1.4),4.6+.55*math.sin(a)*q.uniform(.7,1.4),.04,q.uniform(.12,.3),q.uniform(.12,.3),q.uniform(.08,.2),"earth",(a,a*2,a)) for a in[i*.42 for i in range(15)]]; e=b.obj("clods"); visible(e,[(th,c9)])
    jet("clod",(X,4.6,.1),(0,0,2.6),1.9,130,.05,th,th+.12,[(th,c9)],life=1.3,r0=.4,floor=0,stretch=1,m="earth"); snd("ground",th,1.5,pitch=.7); snd("metal_heavy",th,1.1,pitch=.6)
# ================= F: 100 houses (x=900) =================
FF=[(c9,c11)]; X=900
bump(m_("tabF",(.025,.15,.19),.6),30,.08); m_("greyh",(.36,.38,.41),.8)
def toy(m,rf):
    b=B(); b.box(0,0,.35,.95,.80,.70,m+"x" if m+"x" in M else m); b.prismx([(-.40,.70),(.40,.70),(0,1.18)],-.475,.475,m+"x" if m+"x" in M else m); [b.box(0,s*.27,.985-.005,1.10,.66,.06,rf,(-s*.876,0,0)) for s in(-1,1)]; b.box(-.18,-.41,.22,.20,.03,.44,"oakbz"); b.box(.20,-.41,.38,.24,.03,.22,"pane"); b.box(.27,.12,1.13,.13,.13,.34,"bred" if m!="greyh" else m); return b.mesh("toy")
with Set(*FF):
    box("tf",(X,6,-.1),(90,60,.2),"tabF",0); TW=toy("fresh","freshy"); TG=toy("greyh","greyh"); GR=[17,38,52,66,71,95]; k=0
    LAB=empty("LAB",(X,7.6,2.9))
    for j in range(10):
        for i in range(10):
            x=X-6.75+i*1.5; y=j*1.5; t=c9-.42+.03*i+.05*j; d=(i+j)*.028; o=inst("tg",TG,(x,y,0)); keys(o,"scale",[(t-.1,(.001,)*3),(t+.12,(1.08,)*3),(t+.22,(1,)*3)]); tw=18.42+d
            if k in GR: keys(o,"location",[(tw,(x,y,0)),(tw+.3,(x,y,-.22))])
            else:
                visible(o,[(c9,tw+.10)]); keys(o,"rotation_euler",[(tw,(0,0,0)),(tw+.12,(0,0,PI*.5))]); w=inst("tw",TW,(x,y,0)); visible(w,[(tw+.10,c11)]); keys(w,"rotation_euler",[(tw+.10,(0,0,-PI*.5)),(tw+.32,(0,0,0))]); keys(w,"location",[(tw+.08,(x,y,0)),(tw+.2,(x,y,.42)),(tw+.36,(x,y,0))])
            k+=1
    for i in range(6): snd("wood_light",c9+.15+.13*i,.6); snd("wood",18.55+.11*i,.8)
# ================= G: Europeans laugh (x=1100) =================
GG=[(c11,c12)]; X=1100
with Set(*GG):
    ground("gg",(X,10,0),160,60,"cobble")
    for i in range(-3,4): b=bhouse(5.2,5,2,i+7,wall=("bstone","plast3","bbrown")[i%3],dr=("doorB_","sagez","doorU")[i%3] if i%3 else "oakbz"); b.obj("eh",(X+i*5.25,8.5,0),bev=.0)
    b=B(); b.box(X,-.2,.42,3.4,.55,.84,"bstone"); b.box(X,-.2,.88,3.6,.70,.10,"bstone"); b.obj("wall"); PHh,PHd=paperhouse("PHA",(X+.74,-.32,.93),1.35,"paper")
    for i,(x,ck,h) in enumerate(((X-1.15,"cBl","cap"),(X+.12,"cPl",None),(X+1.35,"cGr","brim"))):
        g=person("L%d"%i,ck,"cBk",h,hair="hair2"); stand(g,c11,x,.62,PI+(-.25,0,.25)[i]); r=g["root"]
        for j in range(11):
            t=c11+j*.2; u=math.sin(j*PI+i); keys(g["head"],"rotation_euler",[(t,(.20+.13*(-1)**(j+i),0,.05))]); r.location[2]=.020*(1+(-1)**(j+i)); r.keyframe_insert("location",frame=fr(t)); 
            arms(g,t,(1.05+.06*(-1)**j,.35,1.5) if i!=2 else (1.0,.3,1.5+.08*(-1)**j),((1.0,.35,1.5-.1*(-1)**j) if i!=0 else (1.0,.42,.35+.05*(-1)**j)))
    snd("breath",c11+.35,.6); snd("breath",c11+1.1,.6); snd("cloth",c11+.8,.5)
# ================= H: paper house, flicked over (x=1200) =================
HH=[(c12,c13)]; X=1200
with Set(*HH):
    box("tb",(X,1.0,-.03),(9,5,.06),"oakx",0); box("wb",(X,2.6,1.5),(12,.1,4),"wallU",0); e,D=paperhouse("PH",(X,0,.0),1.0); tf=c12+.52; H=hand("HF","cBl",.9); H.rotation_euler=(0,-.15,.12); lk(H,[(c12,(X+.40,-.03,.21)),(c12+.28,(X+.36,-.03,.20)),(tf,(X+.155,-.02,.20)),(tf+.35,(X+.34,-.03,.25)),(c13,(X+.37,-.03,.26))])
    A_=dict(f=(0,1.50),b=(0,1.45),l=(0,1.48),r=(0,-.6))
    for k,v in(("f",1.52),("b",1.50),("l",1.50),("r",-1.38)): keys(D[k],"rotation_euler",[(tf,(0,0,0)),(tf+.10,(v*.12,0,0)),(tf+.42,(v,0,0))],"QUAD")
    keys(D["rf"],"location",[(tf,(0,0,.334)),(tf+.40,(-.09,-.19,.016))],"QUAD"); keys(D["rf"],"rotation_euler",[(tf,(math.atan2(.13,.12),0,0)),(tf+.40,(.03,0,.12))],"QUAD"); keys(D["rb"],"location",[(tf,(0,0,.334)),(tf+.44,(-.17,.02,.022))],"QUAD"); keys(D["rb"],"rotation_euler",[(tf,(-math.atan2(.13,.12),0,0)),(tf+.44,(-.02,.05,-.2))],"QUAD")
    snd("page",tf,1); snd("paper",tf+.12,1); snd("card",tf+.42,.8)
# ================= I: a house of sticks (x=1300) =================
II=[(c13,c14)]; X=1300
with Set(*II):
    ground("gi",(X,10,0),160,90,"lawn"); forest(X-40,X+40,12,34,40,II,"leaf",(.8,1.2),7); W=empty("STK",(X,0,0)); q4=random.Random(9); b=B()
    def st(p,q_,r=.028): m=q4.choice(("oldx","oakbx","oldx","freshx")); j=lambda v:tuple(a+q4.uniform(-.05,.05) for a in v); b.bar(j(p),j(q_),r*2,r*2,m)
    for i in range(13): x=-1.05+i*.175; [st((x,s*.75,0),(x,s*.75,1.05)) for s in(-1,1) if not(s<0 and 4<i<8)]; [st((x,s*.92,.98),(x,0,1.80)) for s in(-1,1)]
    for z in(.25,.6,.98): [st((s*1.05,-.75,z),(s*1.05,.75,z)) for s in(-1,1)]; st((-1.1,.75,z),(1.1,.75,z)); st((-1.1,-.78,z),(-.35,-.78,z)); st((.35,-.78,z),(1.1,-.78,z))
    for i in range(7): y=-.6+i*.2; [st((s*1.05,y,0),(s*1.05,y,1.0+.75*(1-abs(y)/.75))) for s in(-1,1)]
    st((-1.2,0,1.80),(1.2,0,1.80),.035); o=b.obj("sticks",bev=.006); o.parent=W
    for t,a in((c13,0),(c13+.3,.0),(24.44,.13),(24.75,-.15),(25.05,.17),(25.35,-.10),(c14,.05)): keys(W,"rotation_euler",[(t,(0,a,0))]); 
    sh=[(24.44,.13),(24.75,-.15),(25.05,.17),(25.35,-.10)]; [snd("creak" if i%2==0 else "wood_light",t,.8) for i,(t,a) in enumerate(sh)]
    PB=empty("BIRD",(0,0,0)); parent([ball("b1",(0,0,.07),.065,"bird_" if "bird_" in M else "cBl",(1.4,.9,.95)),ball("b2",(.075,0,.145),.042,"cBl"),box("b3",(.125,0,.142),(.035,.012,.012),"tO",.003),box("b4",(-.11,0,.075),(.11,.05,.012),"cBk",.004)],PB); PB.scale=(1.5,)*3; keys(PB,"location",[(c13,(X+1.0,-.3,2.4)),(24.40,(X+.30,0,1.86)),(24.75,(X+.02,0,1.87)),(25.05,(X+.55,0,1.86)),(25.35,(X+.2,0,1.87)),(c14,(X+.4,0,1.86))]); snd("wings",c13+.15,.6); snd("bird",24.9,.6)
# ================= J: London, a street of wood (x=1400) =================
JJ=[(c14,c15)]; X=1400
LM=[lhouse(seed=i,pl=("plast","plast2","plast3")[i%3],lit=0,fl=3+(i%4==1)).mesh("l%d"%i) for i in range(6)]
with Set(*JJ):
    ground("gj",(X,20,0),160,120,"cobble"); LONA=empty("LONA",(X+3.6,6,5.4))
    for i in range(-3,12): inst("lh",LM[i%6],(X-7.4-.10*math.sin(i*2),1+i*4.65,0),PI/2); inst("lh",LM[(i*5+2)%6],(X+7.4+.12*math.sin(i),-1.5+i*4.65,0),-PI/2)
    [inst("lh",LM[(i+3)%6],(X-9+i*4.6,58,0)) for i in range(5)]
    for i,(x,y0,y1,ck,h,sk) in enumerate(((X-1.5,3,8,"cRd","bonnet","cCr"),(X+1.3,13,8.5,"cBr","brim",None),(X-.3,22,17,"cBl","brim",None),(X+2.2,6,12,"cGr","cap",None))): g=person("lp%d"%i,ck,"cBk",h,skirt=sk); walk(g,c14,c15,(x,y0-.0),(x+.3,y0+(y1-y0)*.55),step="step_stone",vol=.35,arms=True)
    b=B(); b.box(0,0,.75,1.5,1.0,.10,"oldx"); [b.box(0,s*.5,1.0,1.5,.05,.45,"oldx") for s in(-1,1)]; [b.cyl(0,s*.62,.55,.55,.07,"oakbz",20,rot=(PI/2,0,0)) for s in(-1,1)]; [b.box(-1.2,s*.35,.78,1.2,.06,.06,"oakbx") for s in(-1,1)]; [b.cyl(-.45+.45*i,.0,1.05,.2,.5,"oakbz",14) for i in range(3)]; b.obj("cart",(X+2.6,7.5,0),1.5)
# ================= K: the bakery at night (x=1500 inside, x=1540 outside) =================
KK=[(c15,c16)]; X=1500
def loaf(b,x,y,z,s=1): b.cyl(x,y,z+.05*s,.12*s,.10*s,"cut",14,.09*s)
with Set(*KK):
    b=B(); [b.box(X-4+.45*i,0,-.03,.435,7,.06,"oakby") for i in range(18)]; b.obj("fl",bev=.004); b=B(); b.box(X,2.2,1.6,9,.2,3.4,"bbrown"); b.box(X-.1,1.75,.45,2.5,.9,.9,"bred"); b.box(X-.1,1.80,1.95,2.5,.85,1.2,"bred")
    for s in(-1,1): b.box(X-.1+s*.90,1.75,1.12,.70,.9,.48,"bred")
    b.box(X-.1,2.10,1.12,1.2,.2,.5,"hole"); b.box(X-.1,1.28,1.44,1.5,.12,.16,"bstone"); b.box(X-.1,1.22,.93,1.5,.22,.08,"bstone"); [b.box(X-4+i*1.9,2.05,1.6,.2,.2,3.4,"oakbz") for i in range(5)]; b.box(X,1.0,3.05,9,.25,.25,"oakbx"); b.obj("oven")
    b=B(); b.box(X+2.3,.7,.80,1.6,.8,.07,"oldx"); [b.box(X+2.3+a*.7,.7+c*.3,.4,.08,.08,.8,"oldz") for a in(-1,1) for c in(-1,1)]; [loaf(b,X+1.75+i*.27,.55+.25*(i%2),.83,1.1) for i in range(5)]; b.box(X-2.6,1.6,1.7,1.6,.4,.06,"oldx"); [loaf(b,X-3.1+i*.30,1.55,1.73,1) for i in range(4)]; b.obj("bread",bev=.01)
    b=B(); [b.bar((X+.35+.13*(i%5)+.04*(i//5),.35+.05*(i%2),.06+.11*(i//5)),(X+.55+.13*(i%5),1.05,.06+.11*(i//5)),.09,.09,"oldx") for i in range(15)]; [b.bar((X+.1+q.uniform(-.3,.5),.25+q.uniform(-.2,.5),.01),(X+.1+q.uniform(-.3,.6),.3+q.uniform(-.2,.6),q.uniform(.02,.10)),.012,.012,"cut") for _ in range(70)]; b.obj("wood",bev=.006)
    for i in range(6): o=ball("cb",(X-.1+(i-2.5)*.17,1.75,.99),.085,"ember",seg=12)
    fire([(X-.1+(i-2)*.2,1.72,.97,.9) for i in range(5)],.46,KK,k=2,seed=12); firelight(X-.1,1.15,1.25,55,KK,.2,3); firelight(X-.1,-.6,1.9,45,KK,.6,6)
    E_=ball("EMB",(0,0,0),.040,"ember",seg=14); t0=c15+.12; keys(E_,"location",[(c15,(X+.02,1.28,1.01)),(t0,(X+.05,1.18,1.01)),(t0+.12,(X+.10,1.02,.98)),(t0+.42,(X+.18,.72,.06)),(t0+.52,(X+.20,.66,.13)),(t0+.62,(X+.22,.60,.07)),(c16,(X+.27,.52,.07))],"LINEAR"); snd("wood_light",t0+.42,.8); snd("wood_light",t0+.62,.4)
    fire([(X+.25+.12*i,.52+.05*(i%2),.03,1) for i in range(-1,4)],.75,KK,grow=(t0+.62,c16+.15),k=2,seed=14); sparks(X+.3,.55,.08,[(t0+.42,c16)],n=50,r0=.08,r=.006,up=.9,spread=.5,seed=8,t0=t0+.42); firelight(X+.3,.30,.35,16,[(t0+.6,c16)],.1,7,grow=(t0+.5,c16)); snd("fire_near",t0+.75,.8,dur=.6)
LL=[(c16,31)]; X=1540
with Set(*LL):
    ground("gl",(X,10,0),160,60,"cobble"); [inst("lh",LM[i%6],(X+(i-3)*4.65,3.2,0)) for i in range(7) if i!=3]
    b=lhouse(seed=21,lit=0,pl="plast"); b.obj("BAK",(X,3.2,0)); b=B(); b.box(X+2.05,.35-.0,2.62,.08,1.3,.08,"nail"); b.obj("arm_"); SG=empty("SIGN",(X+2.05,-.1,2.55)); b=B(); b.box(0,0,-.42,.07,.85,.62,"oakby"); b.cyl(0,0,-.42,.20,.12,"cut",18,rot=(0,PI/2,0)); [b.box(0,.12*k,-.42,.14,.03,.34,"oldx") for k in(-1,0,1)]; [b.box(0,.3*s,-.06,.015,.015,.14,"nail") for s in(-1,1)]; b.obj("sgn").parent=SG; SG.scale=(1.5,)*3; keys(SG,"rotation_euler",[(c16+.4*i,(.10*(-1)**i,0,0)) for i in range(5)])
    # the shop window: glow, then flames break out
    lb=lhouse(seed=21,lit=0); dx=random.Random(21); T0=c16+.38
    for x,z,w,h in((X+1.0,1.45,1.55,.95),): 
        o=box("gw",(x,.555,z),(w-.02,.02,h-.02),"lit",0); visible(o,LL)
    fire([(X-1.75+.2*i,.42,1.95,.55) for i in range(5)]+[(X+.45+.28*i,.50,1.05,.8) for i in range(5)],1.25,LL,grow=(c16-.25,c16+.75),k=2,seed=15); fire([(X-1.8+.4*i,.25,2.3,1) for i in range(10)],1.2,LL,grow=(c16+.45,c16+1.6),k=1.5,seed=18); firelight(X,-1.4,1.8,330,LL,.5,11,grow=(c16-.7,c16+.8)); sparks(X,.2,1.8,LL,n=120,r0=1.5,seed=9,up=2.2); smoke(X,.3,2.8,LL,n=14,h=7,s=1.4,col="black",w=1.8)
    snd("glass_heavy",c16+.30,1); snd("fire_near",c16+.3,1,dur=1.1); snd("creak",c16+.75,.5)
# ================= light, camera =================
mood([(0,"dusk"),(c1,"morning"),(c2,"dusk"),(c4,"morning"),(c5,"dusk"),(c6,"inside"),(c7,"day"),(c9,"studiob"),(c11,"grey"),(c12,"studio"),(c13,"day"),(c14,((.72,.80,.98),1.35,(.80,.88,.95),(.30,.55,.90),1.1,(1,.88,.70),4.6,(-3.5,-3.5,10))),(c15,"inside"),(c16,"night")])
fstop([(0,8),(c1,9),(c2,8),(c6,9),(c7,8),(c9,8),(c12,9),(c13,8),(c15,8)])
X=1400
shots([(0,(1.4,-13.2,1.9),(.2,0,3.35),(.7,-11.0,1.9),(.1,0,3.3)),
 (c1,(99.90,-.62,.40),(100.02,.05,.235),(99.93,-.55,.34),(100.0,.05,.265)),
 (c2,(-6.9,-5.9,1.55),(-3.75,-2.9,1.10),(-6.5,-5.5,1.6),(-3.55,-2.8,1.25)),
 (c3,(.2,-13.6,1.75),(.1,-2,2.9),(.1,-12.7,1.75),(.1,-2,3.0)),
 (c4,(98.9,-2.9,1.75),(100.3,2.4,1.0),(99.5,-2.1,1.65),(100.3,2.4,.95)),
 (c5,(198.6,-11.4,1.8),(200,0,2.35),(199.2,-10.2,1.6),(200,0,2.0)),
 (c6,(299.93,-.78,.50),(300,0,.10),(300.03,-.62,.40),(300,0,.10)),
 (c7,(598.4,-2.6,1.0),(600.25,5.0,2.35),(598.7,-4.6,1.3),(600.1,5,2.3)),
 (c8,(600,-20,11),(600,26,1),(600,-30,25),(600,30,0)),
 (c9,(900,-7.4,5.8),(900,4.6,-.4),(900.5,-6.6,5.4),(900,4.6,-.4)),
 (c10,(897.2,-5.6,4.6),(900.2,4.6,.2),(898.6,-6.4,5.4),(900,5.2,.2)),
 (c11,(1100.3,-3.1,1.55),(1100.05,.6,1.28),(1100.1,-2.6,1.50),(1100.05,.6,1.28)),
 (c12,(1199.86,-.92,.40),(1200.03,0,.13),(1199.92,-.82,.38),(1200.02,0,.10)),
 (c13,(1298.7,-3.9,1.35),(1300.05,0,.98),(1299.2,-3.5,1.35),(1300.05,0,.98)),
 (c14,(1400.2,-10.5,2.0),(1400.2,10,3.9),(1400.1,-7.6,2.1),(1400.2,12,4.0)),
 (c15,(1499.45,-2.0,1.35),(1500.2,1.2,.85),(1499.75,-1.35,.95),(1500.3,.8,.52)),
 (c16,(1539.0,-7.4,1.9),(1540.1,1,2.45),(1539.4,-6.2,1.9),(1540.1,1,2.5))],END)
cut_holds(CUT)
finish(END,{"G94":(LAB,(0,0,0)),"LON":(LONA,(0,0,0))})
