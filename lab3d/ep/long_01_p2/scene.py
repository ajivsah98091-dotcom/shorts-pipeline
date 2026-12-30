"""LONG 01, part 2: London burns, the law, the king, the warships. Sets along x: 0 city from above, 300 bakery, 400 alley, 500 ash city, 700 seal, 800 bricks fly in, 900 torch, 1000 terrace, 1050 flowers, 1100 scrolls, 1200 crown, 1230 throne, 1260 small tree, 1300 oak falls, 1500 warship, 1700 forest goes, 1900 tiles, 2000 bricklayer, 2100 cushion."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from long01 import *
END=44.125-1/24; q=random.Random(2)
CUT=[2.40,4.15,5.95,7.45,9.35,11.45,13.20,15.30,17.10,18.70,20.40,22.65,24.20,25.90,27.50,29.50,31.15,32.60,33.65,35.60,38.90,41.40]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17,c18,c19,c20,c21,c22=CUT; brickobj()
LM=[lhouse(seed=i,pl=("plast","plast2","plast3")[i%3],lit=.32,fl=3).mesh("l%d"%i) for i in range(5)]; LD=[lhouse(seed=i,pl=("plast","plast2","plast3")[i%3],lit=0,fl=3).mesh("ld%d"%i) for i in range(5)]
def church(h=16):
    b=B(); b.box(0,6,3.6,6.4,12,7.2,"bstone"); r=B(); roof(r,12,6.4,0,3.4,"slate",.2,"x",7); b.add(r,(0,6,7.2),PI/2); b.box(0,-1.6,h/2,4.4,4.4,h,"bstone"); b.box(0,-1.6,h+.15,4.9,4.9,.4,"bstone"); [b.box(sx*2.1,-1.6+sy*2.1,h+.8,.5,.5,1.3,"bstone") for sx in(-1,1) for sy in(-1,1)]; b.cyl(0,-1.6,h+3.2,1.7,6,"slatez",8,.05); b.box(0,-3.83,h-2.4,1.1,.08,2.2,"hole"); b.box(-2.23,-1.6,h-2.4,.08,1.1,2.2,"hole"); b.box(0,-3.85,1.6,1.5,.1,3.0,"oakbz"); return b
# ================= A: the city from above, at night (x=0) =================
A1,A2,A3=(0,c1),(c2,c3),(c4,c5); AA=[A1,A2,A3]
with Set(*AA):
    ground("ga",(0,50,0),400,260,"cobble"); P=city(0,8,17,LM,y0=0,seed=3); church().obj("CHU",(17,24.6,0),bev=0); hills(0,170,420,60,14,"ash2",AA,3); m_("moon",(1,1,.9),.6,Emission_Color=(.95,.95,.80,1),Emission_Strength=1.6); visible(ball("moon",(-42,115,50),4.2,"moon"),[A1])
    F0=(-2.3,15.8)   # the bakery
    def ff(sp,t0,v,s,lim,sd,base=0):
        qq=random.Random(sd)
        for x,y,rz in P:
            d=math.hypot(x-F0[0],(y-F0[1])*.9); t=t0+max(0,d-base)/v
            if d>lim or t>sp[1]-.2 or qq.random()<.12: continue
            fire([(x+qq.uniform(-1.4,1.4),y+(-1 if rz==0 else 1)*qq.uniform(-1.2,2.6),qq.uniform(8.2,9.8),1) for _ in range(2)]+[(x+qq.uniform(-1.3,1.3),y+(-3.5 if rz==0 else 3.5),qq.uniform(3.2,6.4),.7)],s,[sp],grow=(t,t+.7) if t>sp[0]+.02 else None,k=2,seed=int(x*3+y*7+sd))
    ff(A2,c2-1.0,7.5,2.6,17,1); ff(A3,c4-3.0,17,3.6,90,2)
    [visible(box("wl",(F0[0]+dx,11.05,z),(1.0,.05,1.0),"lit",0),[A1]) for dx in(-1.1,1.1) for z in(1.5,)]; firelight(F0[0],9.4,1.8,260,[A1],.3,1)
    firelight(F0[0],F0[1]-4,15,9000,[A2],3,2); firelight(F0[0]+7,F0[1]-8,13,4000,[A2],3,3); smoke(F0[0],F0[1],11,[A2],n=16,h=16,s=4.5,col="black",w=4,drift=(3,1)); sparks(F0[0],F0[1],10,[A2],n=160,r0=6,r=.06,up=4,seed=2)
    for i,(x,y) in enumerate(((-18,14),(0,10),(18,16),(-10,42),(12,46))): firelight(x,y,17,9000,[A3],4,5+i)
    for i,(x,y) in enumerate(((-20,20),(-4,34),(14,18),(26,48))): smoke(x,y,11,[A3],n=11,h=22,s=6.5,col="black",w=7,drift=(5,2),seed=i)
    sparks(0,8,9,[A3],n=300,r0=22,r=.09,up=5,seed=5)
snd("bell",.9,.45,pitch=.6); snd("bell",1.9,.35,pitch=.6); snd("dog",1.35,.25)
# ================= B: the bakery catches fire (x=300) =================
BB=[(c1,c2)]; X=300
with Set(*BB):
    ground("gl",(X,10,0),160,60,"cobble"); [inst("lh",LM[i%5],(X+(i-3)*4.65,3.2,0)) for i in range(7) if i!=3]; lhouse(seed=21,lit=0,pl="plast").obj("BAK",(X,3.2,0)); b=B(); b.box(X+2.05,.35,2.62,.08,1.3,.08,"nail"); b.obj("arm_"); SG=empty("SIGN",(X+2.05,-.1,2.55)); b=B(); b.box(0,0,-.42,.07,.85,.62,"oakby"); b.cyl(0,0,-.42,.20,.12,"cut",18,rot=(0,PI/2,0)); [b.box(0,.12*k,-.42,.14,.03,.34,"oldx") for k in(-1,0,1)]; [b.box(0,.3*s,-.06,.015,.015,.14,"nail") for s in(-1,1)]; b.obj("sgn").parent=SG; SG.scale=(1.5,)*3; keys(SG,"rotation_euler",[(c1+.4*i,(.10*(-1)**i,0,0)) for i in range(6)])
    box("gw",(X+1.0,.555,1.45),(1.53,.02,.93),"lit",0); fire([(X-1.75+.2*i,.42,1.95,.7) for i in range(5)]+[(X+.45+.28*i,.50,1.05,.9) for i in range(5)]+[(X-1.8+.4*i,.25,2.3,1) for i in range(10)],1.35,BB,k=2,seed=15)
    fire([(X-1.7+.38*i,-.05,3.4,1) for i in range(10)],1.3,BB,grow=(c1+.0,c1+.8),k=2,seed=18); fire([(X-1.8+.4*i,-.35,5.3,1) for i in range(10)],1.5,BB,grow=(c1+.5,c1+1.5),k=2,seed=19); firelight(X,-1.8,2.2,420,BB,.5,11); firelight(X,-2.2,5.0,420,BB,.5,12,grow=(c1,c1+1.2)); sparks(X,.0,2.6,BB,n=170,r0=1.8,seed=9,up=2.8); smoke(X,.1,5.2,BB,n=16,h=7,s=1.7,col="black",w=2)
snd("glass_heavy",c1+.45,1.1); snd("creak",c1+.9,.7); snd("wood_heavy",c1+1.3,.7,pitch=.7)
# ================= C: wall to wall (x=400): the fire jumps over the alley =================
CC=[(c3,c4)]; X=400
with Set(*CC):
    ground("gc",(X,20,0),60,90,"cobble")
    for i in range(-1,9): inst("la",LM[i%5],(X-4.35,1+i*4.65,0),PI/2); inst("la",LM[(i*3+1)%5],(X+4.35,-.8+i*4.65,0),-PI/2)
    fire([(X-1.05,2+i*.55,z,1) for i in range(12) for z in(5.2,7.4)],1.55,CC,k=2,seed=31); fire([(X-1.7,1.6+i*.6,2.5,.8) for i in range(10)],1.3,CC,k=1.5,seed=32)
    fire([(X+1.05,1.6+i*.62,z,1) for i in range(11) for z in(5.1,7.3)],1.45,CC,grow=(c3+.30,c3+1.3),k=2,seed=33); sparks(X-.6,4.5,5.5,CC,n=260,r0=2.4,seed=33,up=1.6,wind=2.4,r=.028); smoke(X,6,8.5,CC,n=12,h=7,s=2.0,col="black",w=2.5); firelight(X-.2,3.2,4.6,520,CC,.5,21); firelight(X,8.5,5.5,420,CC,.6,22); firelight(X,.2,2.2,160,CC,.6,23)
snd("creak",c3+.35,.9); snd("plank",c3+.9,.8,pitch=.7)
# ================= D: the city is gone (x=500) =================
DD=[(c5,c6)]; X=500
with Set(*DD):
    terrain("ASHC",X,42,150,110,170,lambda x,y,N:.18+.35*N.noise((x*.22,y*.22,1))+.14*N.noise((x*.8,y*.8,3))+.05*N.noise((x*2.4,y*2.4,5)),"ash"); CM=[chimney(h).mesh("cm%d"%i) for i,h in enumerate((5.2,6.4,4.4))]; b=B(); hills(X,140,340,60,13,"ash2",DD,3)
    for i in range(110):
        x,y=X+q.uniform(-48,48),2.5+80*q.random()**1.35
        if abs(x-X-1.0)<1.6+.03*y and y<26: continue
        inst("cm",CM[i%3],(x,y,.05),q.choice((0,PI/2,PI,-PI/2))+q.uniform(-.1,.1))
    for i in range(190):
        x,y=X+q.uniform(-26,26),-3+46*q.random()**1.3; a=q.uniform(0,PI); L=q.uniform(1,3.2); b.bar((x-L/2*math.cos(a),y-L/2*math.sin(a),.15),(x+L/2*math.cos(a),y+L/2*math.sin(a),q.uniform(.2,1.5)),.18,.18,"charx")
    b.obj("beams",bev=0); c=B(); c.box(0,0,7,4.4,4.4,14,"bstone"); c.box(0,-2.24,11.4,1.1,.08,2.2,"hole"); c.box(0,-2.24,1.6,1.5,.1,3.0,"hole"); [c.box(s*3.2,5,2.2+.8*s,.7,10,4.4+1.6*s,"bstone") for s in(-1,1)]; c.obj("ruin",(X+9,36,0),bev=0)
    for i,(x,y) in enumerate(((-9,9),(7,13),(-3,24),(17,28),(-22,30),(3,6))): smoke(X+x,y,.5,DD,n=8,h=8,s=1.7,col="grey",w=1.2,drift=(1.8,.4),per=3.6,seed=i)
    g=person("LK","cBr","cBk","brim"); walk(g,c5,c6,(X+.2,1.6),(X+.9,3.6),step="step_gravel",vol=.5); GONE=empty("GONE",(X-2.0,14,8.4))
# ================= E: a new law, the seal (x=700) =================
EE=[(c6,c7)]; X=700
with Set(*EE):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cGr",0); e=parchment("LAW",(X,.05,.012),.62,.80,9,False); e.rotation_euler=(-PI/2,0,.05); ts=c6+.80
    w=lathe("waxp",[(.004,.0),(.070,.0),(.085,.006),(.080,.014),(.062,.018),(.004,.018)],"wax",(X+.15,-.20,.016),n=30); keys(w,"scale",[(c6,(.72,.72,1.3)),(ts,(.72,.72,1.3)),(ts+.10,(1.08,1.08,.8))])
    H=hand("HS","cRd",1.0); st_=[cyl("stk",(0,0,.0),.020,.10,"oakbz",.026,n=20),lathe("stp",[(.004,-.085),(.052,-.085),(.056,-.075),(.050,-.055),(.020,-.045),(.018,-.03)],"goldp",n=30)]; parent(st_,H); [setattr(o,"location",o.location+Vector((0,0,.02))) for o in st_]
    lk(H,[(c6,(X+.17,-.20,.42)),(ts,(X+.15,-.20,.098)),(ts+.32,(X+.15,-.20,.098)),(c7,(X+.21,-.18,.27))],"SINE"); H.rotation_euler=(0,-.25,-.15); q5=random.Random(3)
    s2=[lathe("se1",[(.036,.0),(.042,.004),(.036,.006)],"wax",(X+.15,-.20,.030),n=30)]+[ball("se2",(X+.15+.018*math.cos(a),-.20+.018*math.sin(a),.032),.007,"wax",seg=10) for a in[i*2*PI/6 for i in range(6)]]+[ball("se3",(X+.15,-.20,.032),.010,"wax",seg=10)]; [visible(o,[(ts,c7)]) for o in s2]
    b=B(); b.cyl(X-.52,.14,.045,.055,.09,"nail",18,.045); b.bar((X-.52,.14,.06),(X-.40,.28,.36),.006,.006,"snowy"); b.poly([(X-.49,.18,.16),(X-.39,.26,.38),(X-.42,.31,.36),(X-.52,.20,.18)],[(0,1,2,3)],"snowy"); b.obj("ink_",bev=.002); cd=cyl("candle",(X+.58,.30,.10),.030,.20,"cCr",n=20); fire([(X+.58,.30,.20,1)],.10,EE,seed=3); firelight(X+.58,.20,.30,3.0,EE,.04,3)
snd("wood_heavy",ts,1.2,pitch=1.1); snd("squish",ts+.03,.5); snd("paper",c6+.2,.5)
# ================= F: bricks fly in front of the wood (x=800) =================
FF=[(c7,c9)]; X=800
with Set(*FF):
    ground("gf",(X,10,0),200,90,"cobble"); [inst("sf",LD[i%5],(X+(i-3)*4.65+(.95 if i>3 else -.95),4.0,0)) for i in range(7) if i!=3]
    W_,H_=6.2,5.9; b=B(); n=int(H_/.22); [b.box(X,2.0,.11+i*.22,W_,.10,.215,"oldx") for i in range(n)]; b.box(X,4.4,H_/2,W_-.05,4.8,H_,"hole"); r=B(); roof(r,W_,4.9,H_,2.4,"slate",.18); b.add(r,(X,4.4,0)); [b.box(X+s*W_/2,1.96,H_/2,.18,.2,H_,"oldz") for s in(-1,1)]
    OP=[(-1.95,1.60,1.1,1.45),(1.95,1.60,1.1,1.45),(-1.95,4.35,1.1,1.35),(0,4.35,1.1,1.35),(1.95,4.35,1.1,1.35)]
    for x,z,w,h in OP: win(b,X+x,1.80,z,w,h,-1,"whtz","pane",bars=(1,2))
    door(b,X,1.80,.12,1.05,2.15,m="doorU"); OP.append((0,1.20,1.30,2.45)); b.obj("WH",bev=.008)
    bw,bh=.50,.185; me=[]; 
    for i in range(3): bb=B(); bb.box(0,0,0,bw-.022,.17,bh-.020,"bricksolid%d"%i); me.append(bb.mesh("bk%d"%i))
    rows=int(H_/bh); L_=[]; K=0; box("mort",(X,1.905,H_/2),(W_+.1,.05,H_),"conc0",0); keys(bpy.data.objects["mort"],"scale",[(c7,(1,1,.001)),(c7+.25,(1,1,.05)),(16.35,(1,1,1.0))],"LINEAR"); keys(bpy.data.objects["mort"],"location",[(c7,(X,1.905,0)),(c7+.25,(X,1.905,.05*H_/2)),(16.35,(X,1.905,H_/2))],"LINEAR")
    for j in range(rows):
        t0=c7+.12+(16.30-c7-.1)*j/rows
        for i in range(-1,int(W_/bw)+1):
            x=-W_/2+(i+.5+(.5 if j%2 else 0))*bw; x0,x1=max(-W_/2-.02,x-bw/2),min(W_/2+.02,x+bw/2); z=(j+.5)*bh
            for ox,oz,ow,oh in OP:   # keep the windows free, cut bricks at their sides
                if abs(z-oz)<oh/2+.08:
                    if x0<ox-ow/2-.06<x1: x1=ox-ow/2-.06
                    elif x0<ox+ow/2+.06<x1: x0=ox+ow/2+.06
                    elif ox-ow/2-.06<=x0 and x1<=ox+ow/2+.06: x1=x0
            if x1-x0<.05: continue
            o=inst("bk",me[q.randrange(3)],(X,0,0)); o.scale=((x1-x0)/bw,1,1); p=Vector((X+(x0+x1)/2,1.80,z)); t=t0+q.uniform(-.08,.10); a=p+Vector((q.uniform(-1.4,1.4),-q.uniform(2.0,3.4),q.uniform(1.5,3.2))); keys(o,"location",[(t-.42,a),(t-.10,p+Vector((0,-.35,.05))),(t,p)]); keys(o,"rotation_euler",[(t-.42,(q.uniform(-3,3),q.uniform(-3,3),q.uniform(-2,2))),(t-.10,(0,0,0))]); visible(o,[(max(c7,t-.42),c9)]); K+=1
    for i in range(16): snd("stone",c7+.12+i*.20,.7,pitch=1.2+.1*(i%3))
# ================= G: the torch does nothing (x=900) =================
GG=[(c9,c10)]; X=900
with Set(*GG):
    ground("gg",(X,10,0),120,60,"cobble"); [bhouse(5.2,5,3,i+3,wall=("bred","bbrown","bmod")[i%3]).obj("bh",(X+(i-2)*5.25,4.9,0),bev=.006) for i in range(5)]
    g=person("TM","cBr","cBk","brim"); stand(g,c9,X-1.62,1.55,-.95); T=torch("TO"); T.parent=g["elR"]; T.location=(0,.57,-.53); T.rotation_euler=(-1.98,0,0); arms(g,c9,(.1,0,.2),(.9,.0,.55)); arms(g,c9+.35,(.1,0,.2),(1.12,.0,.42)); keys(g["head"],"rotation_euler",[(c9,(0,0,-.1)),(c9+1.0,(0,0,-.1)),(c9+1.3,(-.25,0,.5)),(c10,(-.25,0,.5))]); f=fire([(0,0,-.02,1)],.55,GG,par=T,k=3,seed=5)
    for o in f: keys(o,"scale",[(c9,o.scale.copy()),(c9+.85,o.scale.copy()),(c9+1.3,(.02,.02,.02))])
    smoke(X-.92,2.05,1.55,GG,n=7,h=2.0,s=.34,col="grey",w=.06,per=1.5,drift=(.1,0),fade_in=(c9+.9,c9+1.2)); firelight(X-.95,1.75,1.75,75,GG,.12,3); firelight(X-2.2,-.2,2.2,60,GG,.6,4,(1,.7,.5))
snd("fire_near",c9+.1,.9,dur=.8); snd("steam",c9+1.0,.7)
# ================= H: prettier (x=1000, 1050) =================
HH=[(c10,c11)]; X=1000
with Set(*HH):
    ground("gh",(X,10,0),160,60,"slab0"); ground("gh2",(X,-4.2,-.05),160,7,"cobble"); [bhouse(5.2,5,3,i+3,wall=("bred","bmod","bred")[i%3],dr=("doorU","sagez","oakbz")[i%3]).obj("bh",(X+(i-3)*5.25,4.9,0),bev=.006) for i in range(7)]
    g=person("GM","cBl","cBk","tricorn" if False else "brim"); h=[lathe("wig",[(.120,.02),(.150,.0),(.158,.08),(.140,.17),(.10,.21)],"snowy",n=28)]; h[0].parent=g["head"]; h[0].location=(0,-.035,-.02); cp=lathe("coat",[(.17,1.0),(.21,.86),(.26,.55),(.255,.53)],"cBl",n=36,sy=.86); cp.parent=g["root"]; walk(g,c10,c10+1.0,(X-1.9,.35),(X-.15,.35),stop=True,step="step_stone"); r=g["root"]; keys(r,"rotation_euler",[(c10+1.0,r.rotation_euler.copy()),(c10+1.3,(0,0,-.35))]); keys(g["head"],"rotation_euler",[(c10+1.0,(0,0,0)),(c10+1.35,(.35,0,0)),(c11,(.38,0,.1))])
    g2=person("GW","cRd","cBk","bonnet",skirt="cCr"); walk(g2,c10,c11,(X+3.4,1.0),(X+2.0,1.0))
X=1050; H2=[(c11,c12)]
with Set(*H2):
    ground("gh",(X,10,0),160,60,"slab0"); bhouse(5.2,5,3,1,wall="bred",dr="doorU").obj("bh",(X,4.9,0)); [bhouse(5.2,5,3,i+4,wall="bbrown").obj("bh",(X+(i-1.5)*5.25+(2.62 if i>1 else -2.62),4.9,0)) for i in(0,1,2,3)]; WN=[(x,f) for f in(0,1) for x in(-5.2*.31,0,5.2*.31)]; dq=random.Random(1); dxx=dq.choice((-1,1))*5.2*.31
    k=0
    for x,f in WN:
        if f==0 and abs(x-dxx)<.3: continue
        e=empty("fb%d"%k,(X+x,2.18,f*2.75+.80)); b=B(); b.box(0,0,0,1.15,.26,.24,"oakbx"); o=b.obj("fbx",bev=.012); P_=[o]; q7=random.Random(k)
        for i in range(26): P_.append(ball("fl",(q7.uniform(-.52,.52),q7.uniform(-.15,.10),.16+q7.uniform(-.02,.20)),q7.uniform(.055,.095),q7.choice(("flower","flower","foli","foli2","snowy","butterx")),seg=10))
        parent(P_,e); t=c11+.25+.17*k; keys(e,"scale",[(t,(.001,)*3),(t+.16,(1.12,)*3),(t+.26,(1,)*3)]); snd("wood_light",t+.12,.7); snd("leaves",t+.16,.4); k+=1
    for s in(-1,1):   # two small trees in pots roll in beside the door
        e=empty("pt%d"%s,(X+dxx+s*.95,1.75,0)); parent([lathe("pp",[(.14,0),(.20,.30),(.22,.32),(.20,.34),(.004,.33)],"pot",n=28),cyl("ptr",(0,0,.55),.025,.5,"bark"),ball("pb1",(0,0,.98),.27,"foli",seg=20),ball("pb2",(0,0,1.36),.17,"foli2",seg=18)],e); keys(e,"scale",[(c11+1.15,(.001,)*3),(c11+1.32,(1.1,)*3),(c11+1.42,(1,)*3)]); 
    snd("pot",c11+1.3,.8); PB=empty("BIRD",(0,0,0)); parent([ball("b1",(0,0,.07),.065,"tR",(1.4,.9,.95)),ball("b2",(.075,0,.145),.042,"tR"),box("b3",(.125,0,.142),(.035,.012,.012),"tO",.003),box("b4",(-.11,0,.075),(.11,.05,.012),"cBk",.004)],PB); PB.scale=(1.6,)*3; keys(PB,"location",[(c11+.9,(X+3.4,.6,4.4)),(c11+1.65,(X+.15,2.06,3.80)),(c12,(X+.15,2.06,3.80))]); snd("wings",c11+1.4,.6); snd("bird",c11+1.85,.6)
# ================= I: the older order under the new one (x=1100) =================
II=[(c12,c14)]; X=1100
with Set(*II):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cGr",0); m_("parch2",(.56,.40,.20),.9); bump(M["parch2"],10,.7,.008)
    n_=empty("NEW",(X-.31,0,.030)); a_=parchment("NW",(.31,0,0),.62,.80,9,True,(-PI/2,0,.04)); a_.parent=n_; o_=parchment("OL",(X+.02,.02,.010),.60,.78,8,False,(-PI/2,0,-.05))
    for o in kids(o_):
        if o.type=="MESH": o.data=o.data.copy(); [o.data.materials.__setitem__(i,M["parch2"]) for i,m in enumerate(o.data.materials) if m.name.startswith("parch")]
    cr=crown("CRS",.42,(X+.18,-.24,.020)); [setattr(o,"data",o.data) for o in cr.children]
    tl=c12+.70; keys(n_,"rotation_euler",[(c12,(0,0,0)),(tl,(0,0,0)),(tl+.75,(0,-1.9,0))]); keys(n_,"location",[(tl,(X-.31,0,.030)),(tl+.75,(X-.62,0,.12)),(c13+.0,(X-.9,0,.10))]); H=hand("HP","cRd",1.0); H.rotation_euler=(0,-.2,PI*.0)
    lk(H,[(c12,(X+.55,-.02,.16)),(tl-.05,(X+.31,-.05,.045)),(tl+.25,(X+.13,-.05,.34)),(tl+.75,(X-.42,-.05,.62)),(c13,(X-.5,-.05,.70))]); q9=random.Random(6)
    jet("dst",(X,0,.03),(0,0,.25),.30,110,.0035,tl+.3,c14,[(tl+.3,c14)],life=1.4,r0=.32,floor=-1,stretch=1,g=.05,m="ash")
    b=B(); [b.cyl(X+.62+.07*(i%3),.28+.0*i,.05+.075*(i//3),.036,.55,"parch",16,rot=(PI/2,0,.1)) for i in range(5)]; b.obj("rolls",bev=.003); cyl("candle",(X-.60,.42,.10),.030,.20,"cCr",n=20); fire([(X-.60,.42,.20,1)],.10,II,seed=3); firelight(X-.60,.30,.32,3.0,II,.04,3)
snd("paper",tl,1); snd("paper",tl+.45,.8); snd("page",c13+.25,.7); snd("breath",c13+.6,.4)
# ================= J: the king (x=1200 crown, 1230 throne, 1260 tree) =================
J1=[(c14,c15)]; X=1200
with Set(*J1):
    b=B(); b.box(X,0,.45,.9,.7,.9,"bstone"); b.box(X,0,.93,1.05,.85,.07,"goldp"); b.obj("ped"); cu=box("cus",(X,0,1.05),(.62,.50,.18),"cRd",.085,6); [ball("tas",(X+a*.30,c*.24,1.04),.035,"goldp",seg=14) for a in(-1,1) for c in(-1,1)]; CR=crown("CR",1.75,(X,0,1.115)); keys(CR,"rotation_euler",[(c14,(0,0,-.5)),(c15,(0,0,.9))],"LINEAR"); box("wl",(X,3,2),(16,.1,7),"cPl",0); [box("col",(X+x,2.6,2),(.5,.5,7),"bstone",.05) for x in(-3.4,-1.7,1.7,3.4)]; light("SPOT","sp",(X-1.2,-1.6,3.2),(X,0,1.15),130,(1,.82,.55),J1,spot_size=.6,shadow_soft_size=.1); KING=empty("KIN",(X+.52,0,1.55))
J2=[(c15,c16)]; X=1230
with Set(*J2):
    b=B(); [b.box(X-9+1.0*i+.5,3-6+j*1.0,-.03,.985,.985,.06,("slab0","slab1")[(i+j)%2]) for i in range(18) for j in range(18)]; b.box(X,1.5,.0,1.9,9,.02,"cRd"); b.box(X,-2.6,.14,4.6,2.6,.30,"bstone"); b.box(X,11.5,3.6,18,.3,7.4,"plast2"); [b.box(X+x,11.3,3.4,1.5,.12,4.2,"pane") for x in(-4.6,0,4.6)]
    for s in(-1,1): [b.cyl(X+s*4.6,-1+i*3.4,3.5,.36,7.2,"bstone",20) for i in range(4)]; [b.box(X+s*4.6,-1+i*3.4,.2,.95,.95,.45,"bstone") for i in range(4)]
    b.obj("hall",bev=.01); t=B(); t.box(X,-2.45,.85,.86,.12,1.10,"oakbz"); t.box(X,-2.52,.88,.66,.03,.85,"cRd"); t.prism([(X-.46,1.38),(X+.46,1.38),(X,1.62)],-2.52,-2.38,"goldp"); [t.box(X+s*.46,-2.1,.95,.10,.8,.09,"goldp") for s in(-1,1)]; [t.cyl(X+s*.45,-2.45,1.48,.055,.22,"goldp",12) for s in(-1,1)]; t.box(X,-2.05,.70,.86,.80,.16,"cRd"); t.obj("throne",(0,0,0))
    g=person("KG","cPl","cBk",None,eye=False,cape="cRd"); r=g["root"]; r.location=(X,-1.50,.28); keys(r,"location",[(c15,(X,-1.50,.28))]); crown("CRK",1.12,(0,.0,.16)).parent=g["head"]; col=lathe("erm",[(.10,1.52),(.20,1.46),(.255,1.36),(.24,1.30)],"snowy",n=36,sy=.9); col.parent=r
    arms(g,c15,(.2,-.2,.3),(.4,.1,.6)); arms(g,c15+.55,(.2,-.2,.3),(1.75,.15,.25)); arms(g,c16,(.2,-.2,.3),(1.62,.05,.22)); sc=cyl("scr",(0,.02,-.31),.022,.30,"parch",rot=(0,PI/2,0),n=16); sc.parent=g["elR"]
    for i,(x,y,ck,h) in enumerate(((-2.0,2.4,"cBl","brim"),(-1.1,3.6,"cGr","cap"),(1.15,2.7,"cOc","brim"),(2.2,3.9,"cTl",None),(-2.6,4.8,"cBr","brim"),(3.0,5.4,"cRd","cap"))): p=person("CT%d"%i,ck,"cBk",h); stand(p,c15,X+x,y,PI+.18*x/2); bend(p,[(c15,0),(c15+.75+.05*i,0),(c15+1.25+.05*i,.62),(c16,.66)]); arms(p,c15,(0,0,.1),(0,0,.1)); arms(p,c15+1.25,(.2,0,.4),(.5,-.2,1.0))
snd("cloth",c15+.45,.8); snd("cloth",c15+1.1,.7); snd("step_stone",c15+1.2,.4)
J3=[(c16,c17)]; X=1260
with Set(*J3):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cPl",0); crown("CR3",1.35,(X-.40,.30,.02)); e=empty("TT",(0,0,0)); o=inst("tt",tree_(1),(0,0,-.165),.5,.055); o.parent=e; b=B(); stump(b,0,0,0,.34); sm=b.mesh("stm"); [inst("sts",sm,(X+x,y,0),x*9,.085) for x,y in((-.12,-.10),(.13,.20),(.32,.02),(-.02,.14),(.40,.26),(-.22,-.02))]
    [inst("t2",tree_(i%3),(X+x,y,0),i,.055) for i,(x,y) in enumerate(((.52,.16),(-.62,-.02),(.22,.36)))]; H=hand("HT","cPl",1.0); H.rotation_euler=(0,-.25,-.10); tg_=c16+.42; P1=(X+.10,-.06,.165)
    lk(H,[(c16,(X+.22,-.04,.25)),(tg_,P1),(tg_+.12,P1),(tg_+.85,(X+.06,-.10,.33)),(c17,(X+.05,-.11,.34))]); lk(e,[(c16,P1),(tg_+.12,P1),(tg_+.85,(X+.06,-.10,.33)),(c17,(X+.05,-.11,.34))]); keys(e,"rotation_euler",[(tg_+.12,(0,0,0)),(tg_+.9,(.05,.12,.9))])
snd("wood_light",tg_,.7); snd("leaves",tg_+.15,.6)
# ================= K: an oak falls (x=1300) =================
KK=[(c17,c18)]; X=1300
with Set(*KK):
    ground("gk",(X,20,0),200,120,"foli2"); forest(X-40,X+40,7,50,90,KK,"leaf",(1.2,1.8),3); tf=c17+.12; e=empty("FALL",(X-.6,2.5,.42)); b=B(); b.cyl(0,0,1.7,.42,3.5,"trunk",16,.34); b.cyl(0,0,-.02,.40,.06,"cut",16); b.obj("tk").parent=e; o=inst("ftr",tree_(0),(0,0,.0),.3,1.75); o.parent=e; b=B(); stump(b,X-.6,2.5,.0,.44); b.obj("st")
    keys(e,"rotation_euler",[(c17,(0,-.10,0)),(tf+1.02,(0,-1.50,.0))],"QUAD"); [setattr(k,"easing","EASE_IN") for fc in fcurves(e) for k in fc.keyframe_points]
    for i,(x,ck) in enumerate(((X+1.2,"cRd"),)): g=person("AX%d"%i,ck,"cBr","cap"); stand(g,c17,x,1.9,PI*.42); ax=empty("ax"); b=B(); b.box(0,0,.0,.045,.045,.95,"freshz"); b.box(0,.10,.40,.035,.24,.15,"nailb"); b.obj("axo",bev=.006).parent=ax; ax.parent=g["elR"]; ax.location=(0,.05,-.30); ax.rotation_euler=(-1.2,0,0); arms(g,c17,(.7,0,.5),(.8,0,.5)); keys(g["head"],"rotation_euler",[(c17,(.1,0,.2)),(c18,(-.1,0,.3))])
    jet("chips",(X-.5,2.2,.45),(1.2,-.8,1.6),.9,70,.028,c17-.5,c17+.25,KK,life=.9,r0=.2,floor=0,stretch=1.2,m="cut")
snd("chop",c17+.05,1.1); snd("creak",c17+.30,1.1,pitch=.7); snd("twig",c17+.65,1); snd("leaves",c17+.95,1.2); snd("ground",c17+1.12,1.3,pitch=.8)
# ================= L: the warship (x=1500) =================
LL=[(c18,c19)]; X=1500
with Set(*LL):
    ocean("oceanA",(.006,.11,.16)); sea("SEA",X,c18,c19,.75,"oceanA",150); S1=ship("WS",(X,9,0)); S1.rotation_euler=(0,0,.75); keys(S1,"location",[(c18,(X-2.6,10,-.1)),(c19,(X+.6,10.6,.25))],"SINE"); keys(S1,"rotation_euler",[(c18,(.05,.03,.78)),(c19,(-.03,-.05,.82))]); S2=ship("WS2",(X-20,46,0)); S2.rotation_euler=(0,0,.8); S3=ship("WS3",(X+26,58,0)); S3.rotation_euler=(0,0,.8)
snd("wave",c18+.1,.8); snd("boat_wood",c18+.05,1,dur=.95)
# ================= M: the forest goes (x=1700) =================
MM=[(c19,c20)]; X=1700
with Set(*MM):
    HZ=lambda x,y:max(0,(y-10)*.11)+.9*noise.noise((x*.06,y*.06,2))*min(1,max(0,(y-4)/8)); terrain("HL",X,50,170,120,90,lambda x,y,N:HZ(x,y),"lawn"); q8=random.Random(12); b=B(); P=[]
    while len(P)<230:
        x,y=X+q8.uniform(-50,50),4+62*q8.random()**1.2
        if any((x-a)**2+(y-c)**2<4.4 for a,c in P): continue
        P.append((x,y))
    for i,(x,y) in enumerate(P):
        z=HZ(x,y); o=inst("mt",tree_(i%3) if i%5 else pine_(i%3),(x,y,z-.05),q8.uniform(0,6),q8.uniform(.9,1.3)); t=c19+.10+.9*(x-X+50)/100+.32*(y/66)+q8.uniform(-.06,.06); stump(b,x,y,z-.02,.30)
        if i%37==0: continue
        a=q8.uniform(-.4,.4); keys(o,"rotation_euler",[(t,(0,0,0)),(t+.42,(a,1.45,0))],"QUAD"); [setattr(k,"easing","EASE_IN") for fc in fcurves(o) for k in fc.keyframe_points]; visible(o,[(c19,t+.50)])
    b.obj("stumps",bev=0)
for i in range(7): snd("creak" if i%2 else "leaves",c19+.35+.2*i,.8,pitch=.8); snd("ground",c19+.5+.2*i,.6) if i%2 else None
# ================= N: five of a hundred (x=1900) =================
NN=[(c20,c21)]; X=1900
with Set(*NN):
    bump(m_("tabN",(.42,.27,.15),.6),30,.08); box("tn",(X,6,-.22),(90,60,.2),"tabN",0); q8=random.Random(5); K=0; KEEP=((2,1),)
    for j in range(4):
        for i in range(5):
            x,y=X-4.4+i*2.2,j*2.2; t=c20+.10+.05*(i+j); e=empty("ti%d%d"%(i,j),(x,y,0)); ti=box("tl",(0,0,0),(2.06,2.06,.24),"lawn",.04); ti.parent=e; g_=(i,j) in KEEP
            for k in range(7): o=inst("mt",tree_(k%3) if k%3 else pine_(k%3),(x-.62+.62*(k%3)+q8.uniform(-.1,.1),y-.6+.6*(k//3)+q8.uniform(-.1,.1),.11),q8.uniform(0,6),q8.uniform(.15,.20)); 
            if True:
                for o in [o for o in bpy.data.objects if o.name.startswith("mt") and abs(o.location.x-x)<1 and abs(o.location.y-y)<1 and o.location.z==0.10999999940395355]:
                    if not g_: td=36.40+.045*(abs(i-2)+abs(j-1))+q8.uniform(0,.12); s0=o.scale.copy(); keys(o,"scale",[(td,s0),(td+.16,(.001,)*3)]); visible(o,[(c20,td+.17)])
            if g_: [keys(o,"scale",[(37.24,o.scale.copy()),(37.40,o.scale*1.35),(37.6,o.scale*1.2)]) for o in bpy.data.objects if o.name.startswith("mt") and abs(o.location.x-x)<1 and abs(o.location.y-y)<1 and abs(o.location.z-.11)<.001]
            if g_: keys(e,"location",[(37.24,(x,y,0)),(37.42,(x,y,.22)),(37.6,(x,y,.12))]); TIL=e; [keys(o,"location",[(37.24,o.location.copy()),(37.42,o.location+Vector((0,0,.22))),(37.6,o.location+Vector((0,0,.12)))]) for o in bpy.data.objects if o.name.startswith("mt") and abs(o.location.x-x)<1 and abs(o.location.y-y)<1 and abs(o.location.z-.11)<.001]
    BRI=empty("BRI",(X,2.0,1.9))
for i in range(5): snd("leaves",36.45+.1*i,.7)
snd("wood_heavy",37.45,.9)
# ================= O: the bricklayer (x=2000) =================
OO=[(c21,c22)]; X=2000
with Set(*OO):
    ground("go",(X,10,0),160,90,"lawn"); hills(X,46,160,40,9,"foli",OO,4); b=B(); bs=[]; rw=9
    for j in range(rw):
        for i in range(-22,23):
            x=X+(i+(.5 if j%2 else 0))*.225
            if j==rw-1 and x>X+.10: continue
            b.box(x,0,.035+j*.075,.213,.10,.064,"bricksolid%d"%q.randrange(3))
    b.box(X,0,rw*.075/2-.01,9.9,.085,rw*.075-.03,"conc0"); b.obj("wal",bev=.004); jz=.035+(rw-1)*.075; tb=[c21+.62,c21+1.62]
    for n_,t in enumerate(tb):
        bb=B(); bb.box(0,0,0,.213,.10,.064,"bricksolid%d"%n_); o=bb.obj("nb",bev=.004); x=X+(.0 if rw%2 else .1125)+.225*(n_+1)-.0; x=X+.225*(n_+1)-(0 if (rw-1)%2==0 else .1125); H=hand("HB%d"%n_,"cBr",1.0); H.rotation_euler=(0,-.30,.05); P0=Vector((x,-.0,jz)); 
        keys(o,"location",[(t-.50,P0+Vector((.30,-.12,.32))),(t,P0),(t+.1,P0)]); keys(o,"rotation_euler",[(t-.5,(.1,.25,.4)),(t,(0,0,0))]); up=Vector((.01,0,.045)); lk(H,[(t-.50,P0+Vector((.30,-.12,.32))+up),(t,P0+up),(t+.16,P0+up),(t+.44,P0+Vector((.42,-.10,.34)))]); visible(H,[(max(c21,t-.5),t+.44)]); visible(o,[(max(c21,t-.5),c22)]); snd("stone",t,1.1,pitch=1.15); snd("sprinkle",t+.05,.35)
        mo=box("mor",(x,0,jz-.030),(.21,.095,.018),"conc1",.006); visible(mo,[(max(c21,t-.75),c22)])
# ================= P: a plank on a cushion (x=2100) =================
PP=[(c22,45)]; X=2100
with Set(*PP):
    b=B(); b.box(X,0,.45,1.3,.8,.9,"bstone"); b.box(X,0,.93,1.45,.95,.07,"goldp"); b.obj("ped"); box("cus",(X,0,1.06),(1.05,.62,.20),"cRd",.095,6); [ball("tas",(X+a*.52,c*.30,1.05),.040,"goldp",seg=14) for a in(-1,1) for c in(-1,1)]; e=empty("PL",(X,0,1.205)); b=B(); b.box(0,0,0,.92,.20,.055,"freshx"); b.obj("plk",bev=.006).parent=e; tp=c22+.45; keys(e,"location",[(c22,(X,0,1.55)),(tp,(X,0,1.195)),(tp+.1,(X,0,1.205))]); keys(e,"rotation_euler",[(c22,(0,.05,-.25)),(tp,(0,0,.12)),(45,(0,0,.20))])
    box("wl",(X,3,2),(18,.1,7),"cTl",0); [box("col",(X+x,2.6,2),(.5,.5,7),"bstone",.05) for x in(-3.6,-1.9,1.9,3.6)]; light("SPOT","sp",(X-1.0,-1.6,3.4),(X,0,1.15),150,(1,.84,.58),PP,spot_size=.6,shadow_soft_size=.08)
    for s in(-1,1):   # two guards
        g=person("GD%d"%s,"cRd","cBk","brim"); stand(g,c22,X+s*1.55,.35,PI-s*.15); sp=B(); sp.cyl(0,0,1.15,.018,2.3,"oakbz",10); sp.cyl(0,0,2.42,.05,.26,"nailb",4,.002); sp.obj("spr",(X+s*1.28,.10,0),bev=0); arms(g,c22,(.1,0,.1) if s>0 else (.45,-.1,.75),(.1,0,.1) if s<0 else (.45,.1,.75)); keys(g["head"],"rotation_euler",[(c22+.6,(0,0,0)),(c22+1.1,(.1,0,s*.55)),(45,(.1,0,s*.55))])
    jet("glit",(X,0,1.35),(0,0,.12),.25,26,.006,c22+.4,45,[(c22+.4,45)],life=1.5,r0=.45,floor=-9,stretch=1,g=.02,m="gold")
snd("cloth",c22+.45,1); snd("wood_light",c22+.47,.7)
# ================= light, camera =================
mood([(0,"night"),(c5,"grey"),(c6,"inside"),(c7,"day"),(c9,"dusk"),(c10,"day"),(c12,"inside"),(c17,"noon"),(c18,"noon"),(c19,"day"),(c20,"studiob"),(c21,"day"),(c22,"inside")])
fstop([(0,8),(c6,10),(c7,8),(c12,10),(c14,7),(c16,10),(c17,8),(c21,9),(c22,8)])
X=0
shots([(0,(-5,-27,4.4),(0,10,8.6),(-2.5,-24,4.2),(.8,10,8.6)),
 (c1,(299.0,-7.8,2.2),(300.1,1,3.1),(299.4,-6.8,2.2),(300.1,1,3.3)),
 (c2,(4,-10,23),(-2,17,5),(1.5,-13,26),(-1.5,18,4)),
 (c3,(400.05,-4.6,1.7),(400.0,6,5.6),(400.0,-3.2,1.7),(400.0,6.5,5.9)),
 (c4,(-7,-27,25),(0,34,3),(2,-30,28),(0,34,3)),
 (c5,(500.0,-7.5,4.6),(500.5,16,2.6),(500.7,-5.2,3.8),(500.5,16,2.9)),
 (c6,(699.82,-1.02,.78),(700.03,-.08,.06),(699.95,-.86,.66),(700.08,-.10,.05)),
 (c7,(798.6,-6.9,2.2),(800,1.8,2.75),(799.4,-7.4,2.4),(800,1.8,2.85)),
 (c8,(801.9,-4.6,2.0),(800.4,1.8,3.1),(801.2,-5.8,2.3),(800.1,1.8,3.0)),
 (c9,(898.4,-1.6,1.55),(899.35,2.0,1.45),(898.7,-1.15,1.5),(899.35,2.0,1.45)),
 (c10,(1000.0,-4.6,1.5),(1000.1,2.2,1.95),(999.9,-3.8,1.5),(1000.0,2.2,1.9)),
 (c11,(1050.9,-3.6,1.9),(1050.05,2.4,2.45),(1050.2,-4.4,2.0),(1050.0,2.4,2.5)),
 (c12,(1099.9,-1.10,.95),(1100.02,.0,.05),(1099.95,-1.02,.90),(1100.0,.0,.06)),
 (c13,(1100.25,-.86,.62),(1100.05,-.06,.02),(1100.15,-.74,.54),(1100.08,-.10,.02)),
 (c14,(1199.7,-1.75,1.62),(1200.0,0,1.20),(1199.95,-1.45,1.50),(1200.0,0,1.20)),
 (c15,(1231.5,-5.0,2.45),(1230.15,.6,1.45),(1231.1,-4.5,2.35),(1230.15,.6,1.50)),
 (c16,(1259.9,-.98,.52),(1260.05,0,.17),(1259.95,-.84,.50),(1260.05,0,.21)),
 (c17,(1301.0,-5.6,1.6),(1298.9,3,2.2),(1300.3,-5.9,1.7),(1298.2,3,1.8)),
 (c18,(1503,-13.5,3.2),(1500.0,10,5.6),(1502,-13.0,3.0),(1500.6,10,5.8)),
 (c19,(1700,-9,6.5),(1700,18,2.6),(1700,-10,7.8),(1700,18,2.4)),
 (c20,(1900,-5.8,5.6),(1900,3.2,-.1),(1900.3,-4.4,4.4),(1900,2.9,.1)),
 (c21,(1999.65,-1.05,1.02),(2000.18,.02,.55),(1999.85,-.92,.96),(2000.26,.02,.55)),
 (c22,(2099.6,-3.0,1.75),(2100,.1,1.18),(2099.9,-2.3,1.60),(2100,.1,1.18))],END)
cut_holds(CUT)
finish(END,{"SEP":(empty("SEPA",(-1.5,6,13.6)),(0,0,0)),"GON":(GONE,(0,0,0)),"KIN":(KING,(0,0,0)),"BRI":(BRI,(0,0,0))})
