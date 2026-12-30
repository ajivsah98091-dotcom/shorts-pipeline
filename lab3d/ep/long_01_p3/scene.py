"""LONG 01, part 3: America, forest, the price of a nail, ships and beams, the machine, the balloon frame, Chicago. Sets along x: 0 shore, 100 old forest, 300 endless forest, 600 logs, 700 chest, 800 blacksmith, 900 burning house, 1000 ribs and frame, 1100 joint, 1200 raising, 1300 machine, 1400 coins, 1500 workshop, 1600 frame, 1800 sky, 2000 Chicago."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from long01 import *
END=49.5-1/24; q=random.Random(3)
CUT=[2.05,3.45,5.30,6.60,8.25,9.65,12.15,14.25,16.20,18.70,21.85,23.85,26.05,28.95,31.20,33.40,34.80,38.20,40.40,42.35,44.40,45.75,47.60]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17,c18,c19,c20,c21,c22,c23=CUT
FN=nailmesh(.105,"naill"); FB=nailmesh(.105,"nailb")
# ================= A: step off a ship (x=0) =================
AA=[(0,c1)]
with Set(*AA):
    ocean("oceanA",(.006,.13,.17)); sea("SEA",0,0,c1,.30,"oceanA",130,y0=1.5); BZ=lambda x,y:.42-.16*(y+1)-.004*(x*x)*.02+.05*noise.noise((x*.5,y*.5,0)); terrain("BE",0,-2,90,18,100,lambda x,y,N:BZ(x,y),"sandy")
    s_=ship("SH",(-4.5,13.5,.0),1.0,False); s_.rotation_euler=(0,0,.30); keys(s_,"rotation_euler",[(0,(.02,0,.30)),(1.0,(-.015,.008,.30)),(c1,(.015,0,.30))]); PA,PB=Vector((1.7,10.6,2.55)),Vector((3.4,2.4,BZ(3.4,2.4)+.05)); b=B(); b.bar(PA,PB,.95,.07,"freshx"); [b.bar(PA.lerp(PB,(i+.5)/14)+Vector((-.42,-.08,.06)),PA.lerp(PB,(i+.5)/14)+Vector((.42,.08,.06)),.05,.05,"oakbx") for i in range(14)]; b.obj("plank")
    def fz(x,y): u=(y-PB.y)/(PA.y-PB.y); return BZ(x,y) if u<0 else PB.z+(PA.z-PB.z)*min(1,u)+.04
    for i,(ck,h,sk,u0,u1) in enumerate((("cRd","brim",None,.42,-.30),("cBl","bonnet","cCr",.66,.05),("cGr","cap",None,.92,.36))):
        P=lambda u:tuple((PB+(PA-PB)*u)[:2]); g=person("SA%d"%i,ck,"cBk",h,skirt=sk); walk(g,0,c1,P(u0),P(u1),step="step_wood" if i else "step_wood",vol=.55); on_slope(g,fz)
        if i==0: b=ball("bag",(.26,-.02,.62),.17,"tan",(.8,1,1.15)); b.parent=g["root"]
    b=B(); [b.cyl(5.6+.75*i,1.0+.3*i,BZ(5.6,1)+.42,.30,.84,"oakbz",18,.27) for i in range(2)]; b.box(-1.2,.2,BZ(-1.2,.2)+.32,1.0,.7,.62,"oldx"); b.obj("cargo")
snd("wave",.35,.6); snd("seagull",.8,.5); snd("boat_wood",.05,.6,dur=1.8)
# ================= B: old forest (x=100), endless (x=300) =================
BB=[(c1,c2)]; X=100
with Set(*BB):
    ground("gb",(X,40,0),200,140,"foli2"); q2=random.Random(4); b=B(); TP=[]
    for i in range(150):
        x,y=X+q2.uniform(-34,34),1.5+60*q2.random()
        if abs(x-X-.4)<1.7+.02*y and y<14 or any(math.hypot(x-a,y-c)<2.7 for a,c in TP): continue
        TP.append((x,y)); r=q2.uniform(.42,.85); b.cyl(x,y,9,r*1.15,18,"trunk",14,r*.8); [b.bar((x,y,.5),(x+1.1*math.cos(a),y+1.1*math.sin(a),0),.30,.35,"trunk") for a in(0.3,1.8,3.4,5.0)]
    b.obj("trunks",bev=0); [inst("cr",tree_(i%3),(x+q2.uniform(-1,1),y,8.5+q2.uniform(0,2)),i,2.7) for i,(x,y) in enumerate(TP)]
    [inst("fern",tree_(i%3),(X+q2.uniform(-9,9),q2.uniform(1.5,12),-.75),i,.24) for i in range(26)]
    g=person("MN","cRd","cBk","brim"); walk(g,c1,c1+1.0,(X+.4,-.2),(X+.45,1.2),stop=True,step="step_grass"); keys(g["head"],"rotation_euler",[(c1,(0,0,0)),(c1+.35,(0,0,0)),(c1+1.1,(.62,0,.1)),(c2,(.65,0,.1))])
    for i in range(3): light("SPOT","ray%d"%i,(X-8+i*7,6+4*i,16),(X-1+i*1.5,3+3*i,0),2600,(1,.88,.62),BB,spot_size=.35,shadow_soft_size=.2)
EE=[(c2,c3)]; X=300
with Set(*EE):
    HE=lambda x,y:3.5*noise.noise((x*.02,y*.02,4))+(max(0,y-110)*.10); terrain("TE",X,120,460,300,90,lambda x,y,N:HE(x,y),"foli2"); q3=random.Random(8)
    for j in range(34):
        for i in range(-26,27):
            y=-8+j*4.4+max(0,j-14)**1.7*.55; dx=4.6*(1+.018*max(0,j-10)); x=X+i*dx+(j%2)*2.2+q3.uniform(-1,1)
            if abs(x-X)>16+y*.85: continue
            inst("e",pine_(i%3) if (i*7+j*5)%4==0 else tree_((i+j)%3),(x,y+q3.uniform(-1,1),HE(x,y)-.3),q3.uniform(0,6),q3.uniform(1.0,1.5)*(1+.012*j))
    for i in range(7):
        e=empty("bd%d"%i,(0,0,0)); b=B(); b.poly([(0,0,0),(.9,.35,.25),(1.0,-.05,.20)],[(0,1,2)],"cBk"); b.poly([(0,0,0),(-.9,.35,.25),(-1.0,-.05,.20)],[(0,2,1)],"cBk"); o=b.obj("bdo",bev=0); o.parent=e; a=Vector((X-9+i*1.6,26+2.0*abs(i-3),19-.4*abs(i-3))); lk(e,[(c2,a),(c3,a+Vector((8,11,2.2)))],"LINEAR"); keys(o,"scale",[(c2+.11*k+.03*i,(1,1,1.5 if k%2 else -.6)) for k in range(20)])
snd("crow",c2+.6,.35); snd("bird",c1+.6,.6); snd("leaves",c2+.2,.6)
# ================= C: wood is cheap (x=600) =================
CC=[(c3,c4)]; X=600
with Set(*CC):
    ground("gc",(X,10,0),160,90,"meadow"); forest(X-50,X+50,12,40,90,CC,"mix",(1.2,1.8),5); LG=B(); LG.cyl(0,0,0,.30,3.4,"trunk",18,rot=(PI/2,0,0)); [LG.cyl(0,s*1.705,0,.275,.02,"cut",18,rot=(PI/2,0,0)) for s in(-1,1)]; lg=LG.mesh("log"); k=0
    for lv in range(4):
        for i in range(7-lv):
            x=X-1.86+(i+lv*.5)*.62; z=.30+lv*.535; o=inst("lg",lg,(x,2.4,z),0); 
            if lv<2: continue
            t=c3+.10+.11*k; keys(o,"location",[(t,(x+.7,2.4,z+1.9)),(t+.26,(x,2.4,z)),],"QUAD"); easein(o); visible(o,[(max(c3,t-.02),c4)]); snd("wood_heavy",t+.26,.8,pitch=.75+.05*(k%3)); k+=1
    g=person("LW","cGr","cBr","cap"); stand(g,c3,X+2.7,1.2,PI*.62); arms(g,c3,(0,0,.1),(1.0,.2,.5)); arms(g,c3+.5,(0,0,.1),(1.5,.2,.3)); arms(g,c4,(0,0,.1),(1.3,.2,.4)); b=B(); [stump(b,X+x,y,0,.34) for x,y in((-3.4,.6),(-4.6,3.2),(3.9,3.6),(4.8,.9))]; b.obj("sts")
# ================= D: the chest (x=700) =================
DD=[(c4,c6)]; X=700
with Set(*DD):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"oakby") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cTl",0); w,d,h=.56,.36,.24; b=B(); [b.box(X,s*d/2,h/2,w,.022,h,"oakbx") for s in(-1,1)]; [b.box(X+s*w/2,0,h/2,.022,d,h,"oakby") for s in(-1,1)]; [b.box(X+s*w*.36,-d/2-.012,h/2,.035,.008,h,"naill") for s in(-1,1)]; b.box(X,0,.13,w-.02,d-.02,.02,"cRd"); b.obj("chest",bev=.005)
    L=empty("LID",(X,d/2,h)); b=B(); n=8; P=[(-d/2+d/2*math.cos(PI*i/n)-0,(d*.36)*math.sin(PI*i/n)) for i in range(n+1)]; b.prismx([(y,z) for y,z in P],-w/2-.01,w/2+.01,"oakbx"); [b.prismx([(y*1.0+(-.004 if y<-.18 else .004),z*1.05+.002) for y,z in P],s*w*.36-.018,s*w*.36+.018,"naill") for s in(-1,1)]; b.obj("lido",bev=.004).parent=L; keys(L,"rotation_euler",[(c4,(0,0,0)),(c5+.10,(0,0,0)),(c5+.62,(-1.85,0,0)),(c5+.8,(-1.78,0,0))])
    LK=empty("LOCK",(X,-d/2-.028,h-.035)); b=B(); b.box(0,0,-.025,.085,.028,.075,"goldp"); b.box(0,-.016,-.03,.010,.004,.026,"ink"); b.obj("lko",bev=.006).parent=LK; o=curve("shk",[(.026*math.cos(a),0,.012+.030*math.sin(a)) for a in[PI*i/10 for i in range(11)]],.007,"nailb"); o.parent=LK; keys(LK,"rotation_euler",[(c4,(0,0,0)),(c4+.55,(0,.0,0)),(c4+.65,(0,.16,0)),(c4+.78,(0,-.13,0)),(c4+.90,(0,.08,0)),(c4+1.05,(0,0,0))]); lk(LK,[(c5-.10,(X,-d/2-.028,h-.035)),(c5+.10,(X+.05,-d/2-.06,.045)),(c5+.2,(X+.06,-d/2-.07,.030))]); 
    H=hand("HD","cBr",.95); H.rotation_euler=(0,-.2,-.35); lk(H,[(c4,(X+.40,-.34,.30)),(c4+.50,(X+.045,-.225,h-.05)),(c4+1.0,(X+.045,-.225,h-.05)),(c5-.10,(X+.42,-.36,.30)),(c5,(X+.6,-.4,.36))]); visible(H,[(c4,c5)])
    n=inst("NV",nailmesh(.20,"naill"),(X+.02,-.02,.145),0); keys(n,"rotation_euler",[(c5,(PI/2-.0,.0,PI/2)),(c5+.55,(PI/2,0,PI/2)),(c5+1.15,(.12,.05,.5)),(c6,(.10,.05,1.4))]); lk(n,[(c5,(X-.10,-.02,.155)),(c5+.55,(X-.10,-.02,.155)),(c5+1.15,(X+.0,-.03,.26)),(c6,(X+.0,-.03,.27))]); firelight(X,-.02,.20,4.5,[(c5+.12,c6)],.05,3,(1,.72,.30),grow=(c5+.1,c5+.6)); firelight(X-.5,-.6,.8,5,DD,.1,9,(1,.75,.5))
    jet("glit",(X,0,.2),(0,0,.16),.2,40,.0035,c5+.35,c6,[(c5+.35,c6)],life=1.2,r0=.14,floor=-9,stretch=1,g=.02,m="gold")
snd("latch",c4+.62,.9); snd("latch",c4+.80,.7); snd("unlock",c5-.06,1); snd("creak",c5+.18,1)
# ================= E: every nail by hand (x=800) =================
FF=[(c6,c7)]; X=800
with Set(*FF):
    ground("gs",(X,3,0),30,30,"mud"); b=B(); b.box(X,3.2,2,14,.3,4.4,"bbrown"); b.box(X-1.7,2.4,.55,1.9,1.3,1.1,"bred"); b.box(X-1.7,2.7,2.6,1.7,.9,2.6,"bred"); b.box(X-1.7,2.2,1.12,1.4,.9,.05,"hole"); [b.box(X-4+i*2.2,2.95,2,.22,.25,4.2,"oakbz") for i in range(6)]; b.box(X+1.6,2.95,1.6,1.8,.12,.10,"oakbx"); [b.bar((X+1.0+.3*i,2.85,1.55),(X+1.0+.3*i,2.85,.95+.12*(i%3)),.035,.035,"naill") for i in range(5)]; b.obj("smithy",bev=.01); fire([(X-1.7+(i-2)*.25,2.1,1.12,.9) for i in range(5)],.75,FF,k=2,seed=2); firelight(X-1.5,1.5,1.6,120,FF,.25,2)
    anvil((X,0,0)); b=B(); b.cyl(X+.75,.45,.26,.24,.52,"oldz",18,.21); b.obj("tub"); heap("hh",FN,40,.12,.05,(X+.75,.45,.50),2)
    zN=1.035; n=inst("hot",nailmesh(.17,"hotn") if "hotn" in M else None,(X-.02,0,zN)) if False else None
    m_("hotn",(1,.30,.04),.5,Emission_Color=(1,.22,.015,1),Emission_Strength=3.2); n=inst("hot",nailmesh(.20,"hotn"),(X+.10,-.0,zN),0,1,PI/2); n.rotation_euler=(PI/2,0,-PI/2)
    tq=empty("tong",(X+.12,0,zN)); b=B(); [b.bar((0,s*.012,0),(.52,s*.045,.05),.016,.016,"nail") for s in(-1,1)]; b.obj("tgo").parent=tq; HL=hand("HTG","cBr",.9); HL.location=(X+.60,0,zN+.05); HL.rotation_euler=(0,-.12,0)
    HM=empty("HMP",(X-.02,.62,zN+.17)); hm=hammer("HAM",.42); hm.parent=HM; hm.location=(0,-.62,-.10); hm.rotation_euler=(0,0,PI/2); fi=hand("HHM","cBr",.9); fi.parent=HM; fi.location=(0,-.24,-.075); fi.rotation_euler=(0,-.05,PI/2); hits=[c6+.35,c6+.98,c6+1.60,c6+2.20]; K_=[(c6,(-.50,0,0))]
    for i,t in enumerate(hits): K_+=[(t-.12,(-.80,0,0)),(t,(0,0,0)),(t+.06,(-.05,0,0)),(t+.32,(-.75,0,0))]; snd("clang" if i%2 else "hammer",t,1.1); jet("sk%d"%i,(X-.02,0,zN+.02),(0,-.3,1.4),1.7,70,.006,t,t+.07,[(t,min(c7,t+.6))],life=.5,r0=.03,floor=.9,stretch=3,seed=i,m="ember"); keys(n,"scale",[(t,(1+.10*i,1,1-.0*i)),(t+.04,(1+.10*(i+1),1,1))])
    keys(HM,"rotation_euler",[(t,(-a[0],0,0)) for t,a in K_],"QUAD"); light("AREA","kf",(X-1.2,-1.8,2.4),(X,0,1),35,(1,.8,.6),FF,size=.8)
# ================= F: that's why they burn the empty houses (x=900) =================
GG=[(c7,c8)]; X=900
with Set(*GG):
    ground("ga",(X,10,0),260,150,"meadow"); whouse().obj("HA",(X,0,0)); hills(X,62,240,50,15,"foli2",GG,2); forest(X-60,X+60,14,44,70,GG,"mix",(.9,1.5),1,keep=lambda x,y:abs(x-X)<9 and y<20)
    fire([(X+x,0,5.35,1.15) for x in(-3.1,-2.3,-1.5,-.7,.1,.9,2.6,3.2)]+[(X+x,-1.5+.35*math.sin(x*3),4.05,.95) for x in(-2.9,-2.0,-1.0,.1,1.1,2.1,3.0)],1.8,GG,k=3,seed=1); fire([(X+sx*2.1+dx,-2.46,1.42,.8) for sx in(-1,1) for dx in(-.3,.05,.32)]+[(X+x,-2.75,2.95,.6) for x in(-2.6,-2.1,-1.6,1.6,2.1,2.6)],1.35,GG,k=2,seed=2); [box("glw",(X+sx*2.1,-2.432,1.85),(.94,.01,1.24),"lit",0) for sx in(-1,1)]
    smoke(X+.6,.4,6.6,GG,n=18,h=9,s=2.1,col="black",drift=(1.6,.5),w=2.2); sparks(X,-.3,5.6,GG,n=130,r0=2.6,r=.026,seed=3); firelight(X,-4.6,3.0,620,GG,1.0,1); firelight(X,-1.2,7.0,420,GG,1.0,2)
    g=person("BK","cGr","cBk","brim"); stand(g,c7,X-2.35,-9.2,.18); b=B(); b.cyl(0,0,.0,.17,.30,"oldz",18,.21); [b.cyl(0,0,z,.215 if z>0 else .185,.02,"nail",18) for z in(-.09,.09)]; o=b.obj("bkt",bev=.003); o.parent=g["elR"]; o.location=(0,0,-.55); arms(g,c7,(0,.1,.1),(.05,.15,.05)); keys(g["head"],"rotation_euler",[(c7,(0,0,-.1)),(c7+.9,(.1,0,.2)),(c8,(.1,0,.2))])
snd("wood_heavy",c7+.9,.9,pitch=.6)
# ================= G: built like ships (x=1000) =================
HH=[(c8,c9)]; X=1000
with Set(*HH):
    ground("gg",(X,10,0),200,110,"meadow"); forest(X-50,X+50,16,44,60,HH,"mix",(1,1.6),6); b=B()
    for i in range(12):   # ribs of a hull
        x=X-9.0+i*.66; u=i/11; w=1.9*math.sin(PI*(.18+.70*u))**.7; pr=None
        for k in range(13): a=-PI/2+PI*k/12; p=(x,3+w*math.sin(a),2.7-2.3*math.cos(a)**.8 if abs(a)<PI/2-.01 else 2.7); (b.bar(pr,p,.17,.17,"oakbx") if pr else None); pr=p
    b.box(X-5.4,3,.33,8.4,.28,.34,"oakbx"); [b.box(X-9.4+i*1.6,3,.10,.3,1.5,.22,"oldy") for i in range(6)]; [b.bar((X-9,3+s*1.86,2.3),(X-1.8,3+s*1.5,2.3),.12,.16,"oakbx") for s in(-1,1)]; b.obj("ribs",bev=.012); hv=heavy(6.0,4.4,2.7,2.1); hv.obj("HV",(X+4.8,3,0),bev=.014)
    for i,(x,y,ck,h) in enumerate(((X-5.0,-.6,"cBl","cap"),(X+3.6,-.8,"cOc","brim"))): g=person("GB%d"%i,ck,"cBk",h); stand(g,c8,x,y,.15-.3*i); [arms(g,c8+.32*k,(.1,0,.1),(1.1+.55*(k%2),0,.5)) for k in range(7)]; hm=hammer("hm%d"%i,.40); hm.parent=g["elR"]; hm.location=(0,.40,-.30); hm.rotation_euler=(0,0,-PI/2); hm.scale=(1.5,)*3
for k in range(3): snd("hammer",c8+.32+.64*k,.6)
# ================= H: the joint (x=1100) =================
II=[(c9,c10)]; X=1100
with Set(*II):
    b=B(); [b.box(X-3+.5*i,0,-.55,.485,6,.06,"oakby") for i in range(13)]; b.obj("floorj",bev=.006); box("bw",(X,3.4,1.4),(16,.1,6),"cBr",0); T=.30; b=B(); b.box(X,0,-.24,T,T,.60,"freshz"); b.box(X,0,.62,T,T,.52,"freshz"); [b.box(X,s*(T/2-.045),.21,T,.09,.31,"freshz") for s in(-1,1)]; b.box(X-T/2+.02,0,.21,.04,T-.02,.31,"freshz"); b.obj("post",bev=.006)
    MV=empty("MV",(X,0,.21)); b=B(); b.box(1.15,0,0,2.0,T,.30,"freshx"); b.box(.05,0,0,.22,.115,.295,"freshx"); o=b.obj("bm",bev=.005); o.parent=MV; tj=c9+1.30; keys(MV,"location",[(c9,(X+.85,0,.21)),(c9+.15,(X+.78,0,.21)),(tj,(X+.0,0,.21)),(c10,(X+.0,0,.21))],"QUAD"); easein(MV)
    pg=cyl("peg",(X+.03,-.40,.21),.026,.34,"oakbz",rot=(PI/2,0,0),n=16); t1,t2=c9+1.75,c9+2.12; lk(pg,[(c9,(X+.03,-.62,.21)),(c9+1.45,(X+.03,-.62,.21)),(c9+1.62,(X+.03,-.30,.21)),(t1,(X+.03,-.30,.21)),(t1+.04,(X+.03,-.18,.21)),(t2,(X+.03,-.18,.21)),(t2+.04,(X+.03,-.05,.21))],"LINEAR"); visible(pg,[(c9+1.3,c10)]); hl=cyl("hol",(X+.03,-.1515,.21),.030,.002,"hole",rot=(PI/2,0,0),n=20,bev=0)
    ml=empty("ML",(0,0,0)); b=B(); b.cyl(0,-.12,0,.085,.24,"oldy",20,rot=(PI/2,0,0)); b.bar((0,-.12,0),(.60,-.22,-.10),.035,.035,"freshx"); b.obj("mlo",bev=.008).parent=ml; lk(ml,[(c9+1.45,(X+.5,-1.0,.3)),(t1-.10,(X+.03,-.80,.23)),(t1,(X+.03,-.47,.21)),(t1+.04,(X+.03,-.35,.21)),(t2-.14,(X+.03,-.72,.23)),(t2,(X+.03,-.35,.21)),(t2+.04,(X+.03,-.225,.21)),(c10,(X+.1,-.6,.26))],"LINEAR"); visible(ml,[(c9+1.45,c10)])
snd("wood",c9+.75,.5); snd("wood_heavy",tj,1.3,pitch=.8); snd("wood_heavy",t1,1.1,pitch=1.1); snd("wood_heavy",t2,1.1,pitch=1.2)
# ================= I: a master and strong friends (x=1200) =================
JJ=[(c10,c11)]; X=1200
with Set(*JJ):
    ground("gj",(X,10,0),200,110,"meadow"); forest(X-55,X+55,18,46,60,JJ,"mix",(1,1.6),7); W,Hh=6.6,3.3; b=B(); b.box(X,3.2,.12,W+.6,5.0,.24,"bstone"); [b.box(X,1.0+i*.5,.27,W+.4,.485,.06,"freshx") for i in range(10)]; b.obj("base")
    for y in(5.4,): h_=B(); [h_.box(x,0,Hh/2,.26,.26,Hh,"oakbz") for x in(-W/2,0,W/2)]; h_.box(0,0,Hh,W+.4,.26,.26,"oakbx"); [h_.bar((x,0,Hh-.95),(x+e*.95,0,Hh-.05),.16,.16,"oakbx") for x,e in((-W/2,1),(0,1),(0,-1),(W/2,-1))]; h_.obj("bent1",(X,y,.3)); m2=h_.mesh("bent")
    BT=empty("BT",(X,1.15,.30)); o=inst("bent2",m2,(0,0,0)); bevel(o,.014); o.parent=BT; b=B(); 
    ang=lambda t:-1.12*(1-smoothstep((t-c10)/2.55)); [setattr(BT,"rotation_euler",(-ang((f-1)/FPS)*1.0,0,0)) or BT.keyframe_insert("rotation_euler",frame=f) for f in range(fr(c10),fr(c11)+1)]
    tip=lambda x,z:(lambda t:(X+x,1.15-z*math.sin(-ang(t)),.30+z*math.cos(ang(t))))
    for i,x in enumerate((-2.9,-1.75,-.6,.6,1.75,2.9)):
        g=person("RP%d"%i,("cRd","cBl","cGr","cOc","cTl","cBr")[i],"cBk",("cap","brim",None,"brim","cap",None)[i]); r=g["root"]
        for f in range(fr(c10),fr(c11)+1,2): t=(f-1)/FPS; u=smoothstep((t-c10)/2.55); pose(g,f,u*9+i,.45,False); r.location=(X+x,-3.4+1.45*u,-.0); r.rotation_euler=(-.20,0,0); r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f)
        arms(g,c10,(1.55,-.05,.25),(1.55,.05,.25)); arms(g,c11,(1.75,-.05,.15),(1.75,.05,.15)); p=pole("pk%d"%i,.028,"freshx"); link2(p,lambda t,x=x:(X+x,-3.05+1.45*smoothstep((t-c10)/2.55),1.30+.10*smoothstep((t-c10)/2.55)),(lambda tt:(lambda t:tt(t)))(tip(x,Hh-.35)),c10,c11)
    g=person("MA","cPl","cBk","top"); stand(g,c10,X+4.7,-1.4,PI*.42); [arms(g,c10+.4*k,(0,.0,.1),(1.6+.45*(k%2),.15,.15)) for k in range(9)]
snd("creak",c10+.25,1,pitch=.7); snd("creak",c10+1.2,1,pitch=.6); snd("wood_heavy",c10+2.55,1.4,pitch=.55); [snd("step_grass",c10+.3+.45*i,.4) for i in range(5)]
# ================= J: the machine (x=1300) =================
KK=[(c11,c12)]; X=1300
with Set(*KK):
    b=B(); [b.box(X-4+.5*i,1,-.03,.485,8,.06,"oldy") for i in range(17)]; b.box(X,3.6,2.2,16,.2,4.6,"bred"); [b.box(X-5+i*2.5,3.45,2.5,1.4,.06,1.8,"pane") for i in range(5)]; b.box(X,.4,.32,1.9,.9,.64,"nail"); b.box(X-.45,.4,.95,.55,.7,.75,"cTl"); b.box(X+.35,.4,.80,.9,.42,.36,"nail"); b.box(X-.45,.4,1.40,.75,.80,.14,"nail"); [b.box(X+s*.8,-.02+.85*k,.05,.25,.20,.12,"nail") for s in(-1,1) for k in(0,1)]; b.poly([(X+.75,.22,.80),(X+1.25,.22,.48),(X+1.25,.58,.48),(X+.75,.58,.80)],[(0,1,2,3)],"nailb"); b.obj("mach",bev=.014)
    WH=empty("WH",(X-.55,-.12,.98)); P=[ring(B(),.46,.55,.10,"cRd",56,ax="y").obj("wr",bev=.008),cyl("wh",(0,0,0),.09,.16,"goldp",rot=(PI/2,0,0))]+[box("sp",(0,0,0),(.98,.05,.05),"cRd",.01,rot=(0,a,0)) for a in(0,PI/3,2*PI/3)]+[cyl("kn",(.36,-.10,0),.035,.16,"oakbz",rot=(PI/2,0,0),n=16)]; parent(P,WH); keys(WH,"rotation_euler",[(c11,(0,0,0)),(c12,(0,11,0))],"LINEAR"); RM=box("ram",(X+.35,.4,1.12),(.26,.34,.34),"goldp",.02)
    for k in range(17): t=c11+.06+.12*k; keys(RM,"location",[(t-.06,(X+.35,.4,1.16)),(t,(X+.35,.4,1.02))],"LINEAR")
    b=B(); b.cyl(X+1.62,.40,.22,.27,.46,"freshz",22,.29); [b.cyl(X+1.62,.40,z,.30,.03,"nail",22) for z in(.08,.36)]; b.obj("keg",bev=.004); heap("kh",nailmesh(.20,"nailb"),60,.17,.07,(X+1.62,.40,.47),2)
    for k in range(32): t=c11-.25+.068*k; o=inst("nf",FB,(0,0,0)); o.scale=(2.4,)*3; y=.36+q.uniform(-.1,.1); lk(o,[(t,(X+.85,y,.78)),(t+.10,(X+1.18,y-.05,.86)),(t+.20,(X+1.44,y,.88)),(t+.34,(X+1.62+q.uniform(-.1,.1),y,.48))]); keys(o,"rotation_euler",[(t,(0,PI/2,0)),(t+.34,(q.uniform(-3,3),q.uniform(-4,4),q.uniform(-3,3)))]); visible(o,[(max(c11,t),max(c11+.05,t+.36))]) if t+.36>c11 else setattr(o,"hide_render",True)
for k in range(8): snd("metal_heavy",c11+.06+.24*k,.6,pitch=1.2); snd("coins_hit",c11+.18+.24*k,.5)
# ================= K: the price drops (x=1400) =================
LL=[(c12,c14)]; X=1400
with Set(*LL):
    box("tk",(X,2,-.05),(16,9,.1),"tabK" if "tabK" in M else "cTl",0); box("wk",(X,5,2),(20,.1,9),"cTl",0); n=inst("NP",nailmesh(.62,"naill"),(X-.42,0,.0)); bevel(n,.006); n.location=(X-.42,0,.62); n.rotation_euler=(PI,0,.4); b=lathe("cu_",[(.10,0),(.12,.0),(.12,.02),(.05,.03)],"oakbz",(X-.42,0,-.0),n=30); keys(n,"rotation_euler",[(c12,(PI,0,.4)),(c14,(PI,0,1.6))],"LINEAR")
    CO=[lathe("co%d"%i,[(.0,0),(.145,0),(.152,.006),(.152,.048),(.145,.054),(.118,.054),(.114,.048),(.0,.048)],"goldp",(X+.36+q.uniform(-.008,.008),q.uniform(-.008,.008),.056*i),n=44) for i in range(10)]; T_=[24.20,24.45,24.68,25.15,25.38,25.62,26.55,26.80,27.05]
    for i,t in enumerate(T_):
        o=CO[9-i]; s=1 if i%2 else -1; p=Vector(o.location); lk(o,[(t,p),(t+.16,p+Vector((.42+.1*s,-.18,.20))),(t+.34,p+Vector((.80+.12*s,-.42,-p.z-.45)))],"QUAD"); keys(o,"rotation_euler",[(t,(0,0,0)),(t+.34,(1.5*s,2.4,0))]); visible(o,[(c12,t+.36)]); snd("coin",t+.03,.9,pitch=1.1-.03*i)
    TEN=empty("TEN",(X+.55,0,.30)); keys(CO[0],"scale",[(27.33,(1,1,1)),(27.45,(1.22,)*3),(27.62,(1.1,)*3)])
# ================= L: somebody (x=1500) =================
MM=[(c14,c16)]; X=1500
with Set(*MM):
    b=B(); [b.box(X-4+.5*i,0,-.03,.485,7,.06,"oldy") for i in range(17)]; n=16; [b.box(X,2.4,.13+i*.26,10,.10,.25,"oldx") for i in range(14)]; b.obj("room_",bev=.004); b=B(); win(b,X-.0,2.33,1.72,1.5,1.35,-1,"oakbz","lit",bars=(2,2)); b.box(X+.1,.95,.92,2.6,.9,.08,"freshx"); [b.box(X+.1+a*1.15,.95+c*.35,.45,.12,.12,.9,"oldz") for a in(-1,1) for c in(-1,1)]; [b.bar((X+2.2+.16*i,2.1,0),(X+2.35+.16*i,2.28,2.7),.05,.12,"freshx") for i in range(6)]; b.bar((X-2.3,1.9,.12),(X-1.0,1.7,.12),.24,.24,"oakbx"); b.obj("bench"); cyl("candle",(X+1.05,1.05,1.05),.032,.18,"cCr",n=18); fire([(X+1.05,1.05,1.14,1)],.13,MM,seed=4); firelight(X+1.05,.9,1.35,26,MM,.06,3); light("AREA","win",(X,2.1,1.7),(X,0,1.0),26,(1,.62,.30),MM,size=1.3)
    g=person("SB","cBk","cBk","brim",eye=False); stand(g,c14,X-.35,.38,.10); arms(g,c14,(.15,0,.25),(.2,0,.3)); arms(g,c14+.7,(.15,0,.25),(.2,0,.3)); arms(g,c14+1.15,(.2,0,.4),(2.0,-.25,1.55)); arms(g,c15-.02,(.2,0,.4),(2.0,-.25,1.55)); keys(g["head"],"rotation_euler",[(c14,(-.1,0,0)),(c14+.8,(-.1,0,-.3)),(c14+1.4,(.10,0,.28)),(c15,(.1,0,.3))])
    arms(g,c15,(.7,.1,.6),(.7,-.1,.6)); arms(g,c16,(.7,.1,.6),(.7,-.1,.6)); keys(g["head"],"rotation_euler",[(c15+.0,(-.35,0,0)),(c16,(-.35,0,.1))])
    # a tiny frame grows on the bench
    P=Pieces((0,0,0)); frame(3.0,2.2,1.5,1.1,"fresh",.5,.07,.10,False,P); R_=empty("MINI",(X+.10,.86,.955)); R_.scale=(.21,)*3; tt=c15-.0
    for i,o in enumerate(P.o): o.parent=R_; p=Vector(o.location); t=tt+.05+1.35*i/len(P.o); lk(o,[(t,p+Vector((0,-.2,2.2))),(t+.18,p)]); visible(o,[(max(c15,t),c16)])
for i in range(9): snd("wood_light",c15+.2+.15*i,.6)
snd("cloth",c14+.95,.6)
# ================= M: heavy falls, thin flies in, it floats (x=1600) =================
N1,N2,N3=(c16,c17),(c17,c18),(c18,c20); X=1600
def prairie(x,sp,seed=0):
    ground("gp",(x,20,0),320,200,"meadow"); q5=random.Random(seed); hills(x,95,300,50,7,"foli2",sp,seed+3); forest(x-70,x+70,46,70,34,sp,"leaf",(1,1.6),seed)
with Set(N1,(c17,c19),(c21,c22)): prairie(X,[N1,(c17,c19),(c21,c22)])
with Set(N1):
    hv=heavy(6.0,4.4,2.7,2.1); e=empty("HE",(X,2.2,0)); o=hv.obj("HVo",(0,-2.2,0),bev=.014); o.parent=e; th=c16+.30; keys(e,"rotation_euler",[(c16,(.0,0,0)),(th,(.04,0,0)),(th+.68,(1.52,0,0)),(th+.80,(1.44,0,0)),(th+.92,(1.52,0,0))],"QUAD"); easein(e); keys(e,"location",[(th,(X,2.2,0)),(th+.68,(X,4.4,.25))]); smoke(X,4.5,.2,[(th+.62,c17)],n=14,h=1.4,s=1.3,col="white",w=3.2,per=1.4,drift=(1.2,-1),fade_in=(th+.62,th+.72))
snd("creak",c16+.25,1,pitch=.6); snd("wood_heavy",th+.68,1.6,pitch=.45); snd("plank",th+.86,1,pitch=.6)
with Set(N2):
    P=Pieces((X,0,0),0); frame(b=P); NP=len(P.o); q6=random.Random(2)
    for i,o in enumerate(P.o):
        p=Vector(o.location); t=c17+.05+(37.75-c17-.35)*(i/NP)**.9; a=p+Vector((q6.choice((-1,1))*q6.uniform(3,6),q6.uniform(-3.5,1),q6.uniform(2,4.5))); lk(o,[(t,a),(t+.30,p)],"SINE"); e0=o.rotation_euler.copy(); keys(o,"rotation_euler",[(t,(e0.x+q6.uniform(-1.5,1.5),e0.y+q6.uniform(-1.5,1.5),e0.z+q6.uniform(-1,1))),(t+.30,tuple(e0))]); visible(o,[(max(c17,t),c18)])
for i in range(17): snd("plank" if i%3 else "wood",c17+.35+.17*i,.7,pitch=1.2); 
for t in(37.30,37.50,37.70,37.90): snd("hammer",t,.8)
FRM=frame().mesh("FRM")
with Set((c18,c19)):
    e=empty("FL1",(X,0,0)); o=inst("fr1",FRM,(0,0,0)); bevel(o,.006); o.parent=e; t0=38.75; keys(e,"location",[(c18,(X,0,0)),(t0,(X,0,0)),(t0+.55,(X+.1,0,.55)),(c19,(X+.5,0,3.0))]); keys(e,"rotation_euler",[(t0,(0,0,0)),(t0+.3,(0,.05,0)),(t0+.8,(.03,-.05,.03)),(c19,(-.02,.06,.08))])
    for i,(x,ck,h,sk) in enumerate(((-4.3,"cRd","bonnet","cCr"),(-3.6,"cBl","brim",None),(4.2,"cGr","cap",None))): g=person("LU%d"%i,ck,"cBk",h,skirt=sk); stand(g,c18,X+x,-1.4+.5*i,-.7 if x<0 else .8); keys(g["head"],"rotation_euler",[(t0+.2,(0,0,0)),(t0+.8,(.45,0,0)),(c19,(.65,0,0))]); arms(g,t0+.2,(0,0,.1),(0,0,.1)); arms(g,t0+.9,(.4,-.2,1.2) if i else (1.9,-.3,1.4),(.5,.1,1.0) if i else (1.9,.3,1.4))
    blades("gr",[(X+q.uniform(-14,14),q.uniform(-5,16),0,q.uniform(.25,.5),q.uniform(0,3),q.uniform(0,6)) for _ in range(1500)],"blade",4,.02,.3)
snd("creak",38.75,1); snd("wind",38.9,.8,dur=3.3); snd("breath",39.5,.4)
X=1800
with Set((c19,c21)):
    ground("gsk",(X,60,-34),900,700,"meadow"); [ball("cl",(X+x+dx,y,z+dz),r,"snowy",(1.6,1,.62),20) for x,y,z in((-22,48,6),(15,60,13),(34,46,-3),(-40,64,15),(-4,80,-2)) for dx,dz,r in((0,0,4),(4.6,-.8,3),(-4.4,-.9,2.8),(1.5,1.6,3))]
    [inst("vt",tree_(i%3),(X+q.uniform(-90,90),q.uniform(20,200),-34),i,q.uniform(1.4,2.2)) for i in range(150)]
    e=empty("FL2",(X,0,0)); o=inst("fr2",FRM,(0,0,-1.6)); bevel(o,.006); o.parent=e; keys(e,"location",[(c19,(X-1.6,0,-1.4)),(c20,(X+.9,0,.5)),(c21,(X+.3,0,.6))]); keys(e,"rotation_euler",[(c19,(.03,.07,-.25)),(c19+1,(-.03,-.06,-.12)),(c20,(.0,.03,.0)),(c20+1.0,(.0,-.04,.10)),(c21,(0,.03,.2))])
    BA=empty("BAL",(X,0,0)); n=24; PR=[(.55,0),(1.4,.9),(2.9,2.5),(3.9,4.4),(4.15,6.0),(3.7,7.7),(2.6,9.1),(1.2,9.9),(.05,10.1)]; PR=[(p[0],p[2]) for p in crom([(a,0,z) for a,z in PR],5)]; b=B(); fabric_("balA",(.62,.06,.035)); fabric_("balB",(.86,.76,.54))
    for i in range(n): loft(b,[[(r*math.cos(2*PI*k/n),r*math.sin(2*PI*k/n),z) for k in(i,i+1)] for r,z in PR],"balA" if (i//2)%2 else "balB",caps=False)
    me=b.mesh("bal"); me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); o=inst("balo",me,(0,0,0)); o.parent=BA; b=B(); [b.bar((.5*math.cos(a),.5*math.sin(a),.05),(sx*2.9,sy*2.1,-4.2),.03,.03,"cCr") for a,sx,sy in((.7,1,1),(2.4,-1,1),(3.9,-1,-1),(5.5,1,-1))]; b.obj("rps",bev=0).parent=BA; BA.parent=FL2 if False else e; lk(BA,[(c20,(0,0,16)),(c20+.62,(0,0,7.35)),(c20+.74,(0,0,7.55)),(c21,(0,0,7.5))]); visible(BA,[(c20,c21)]); BLA=empty("BLA",(X+4.2,0,3.2))
snd("cloth",c20+.25,1); snd("creak",c20+.62,.9); snd("bird",c19+.7,.4)
X=1600
with Set((c21,c22)):
    e=empty("FL3",(X,0,0)); o=inst("fr3",FRM,(0,0,0)); bevel(o,.006); o.parent=e; tl=c21+.34; keys(e,"location",[(c21,(X,0,1.3)),(tl,(X,0,0)),(tl+.1,(X,0,.10)),(tl+.2,(X,0,0))],"QUAD"); easein(e); g=person("PU","cBl","cBr","brim"); walk(g,c21,c21+.75,(X-5.2,-1.2),(X-3.75,-.9),stop=True); arms(g,c21+.5,(0,0,.1),(0,0,.1)); arms(g,c21+.85,(1.35,0,.2),(1.45,0,.15)); keys(g["root"],"rotation_euler",[(c21+.75,g["root"].rotation_euler.copy()),(c21+.95,Vector(g["root"].rotation_euler)+Vector((-.14,0,0))),(c21+1.1,Vector(g["root"].rotation_euler)+Vector((-.06,0,0))),(c21+1.25,Vector(g["root"].rotation_euler)+Vector((-.16,0,0)))])
snd("wood_heavy",tl,1.4,pitch=.8); snd("plank",tl+.14,.9); snd("wood",c21+.95,.9)
# ================= N: Chicago fills up (x=2000) =================
OO=[(c22,51)]; X=2000
with Set(*OO):
    ground("gch",(X,60,0),420,300,"meadow"); b=B(); [b.box(X+x,70,.02,5.2,170,.04,"dry") for x in(-36,-12,12,36)]; [b.box(X,y,.025,150,5.2,.04,"dry") for y in(-2.5,24.5,51.5,78.5)]; b.obj("strs",bev=0); CM=[chouse(5,7.5,1+(i%3>0),i,("fresh","old","wht","butter","blu","fresh")[i],shop=i in(1,4)).mesh("c%d"%i) for i in range(6)]; K=0; q7=random.Random(3)
    water=box("lake",(X+95,60,.03),(90,300,.06),"pud",0)
    HS=[]
    for r_,(y,rz) in enumerate(((5.2,0),(16.8,PI),(32.2,0),(43.8,PI),(59.2,0),(70.8,PI),(86,0))):
        for cx in(-48,-24,0,24,48):
            for i in range(3): HS.append((X+cx+(i-1)*6.2+(0),y,rz,r_))
    q7.shuffle(HS); HS.sort(key=lambda h:h[3]*.5+abs(h[0]-X)*.02+q7.random()*2.2)
    for k,(x,y,rz,r_) in enumerate(HS):
        t=c22-.25+3.2*(k/len(HS))**.85; o=inst("ch",CM[q7.randrange(6)],(x,y,0),rz); keys(o,"scale",[(t,(1,1,.01)),(t+.20,(1,1,1.10)),(t+.30,(1,1,1))]); visible(o,[(max(c22,t),51)])
        if k%7==0 and t>c22: snd("wood" if k%2 else "plank",t+.2,.7,pitch=1.0+.1*(k%3))
    for i,(x0,x1,y) in enumerate(((-9,-3,-1.6),(8,3,-3.4),(16,22,-2.0),(-3,2.5,-3.0))): g=person("CP%d"%i,("cRd","cBl","cGr","cOc")[i],"cBk",("bonnet","top","brim","cap")[i],skirt="cCr" if i==0 else None); walk(g,c22,50,(X+x0,y),(X+x1,y),step="step_gravel" if i<2 else None,vol=.35,seen=(c22,49.2))
    CHI=empty("CHI",(X-4,26,11))
# ================= light, camera =================
mood([(0,"morning"),(c1,"street"),(c2,"morning"),(c3,"day"),(c4,"inside"),(c7,"dusk"),(c8,"day"),(c9,"studio"),(c10,"noon"),(c11,"studio"),(c12,"studiob"),(c14,"inside"),(c16,"day"),(c19,"noon"),(c21,"day"),(c22,"day")])
fstop([(0,8),(c4,9),(c6,8),(c9,9),(c10,8),(c12,8),(c14,8)])
shots([(0,(5.6,-5.6,2.1),(1.2,8,2.5),(4.9,-4.6,2.0),(1.4,8,2.3)),
 (c1,(100.0,-5.4,1.1),(100.3,4,2.6),(100.1,-4.6,1.0),(100.3,4,4.4)),
 (c2,(300,-16,13),(300,40,7),(300,-2,21),(300,60,8)),
 (c3,(598.4,-3.9,1.7),(600.25,2,1.25),(598.9,-3.4,1.6),(600.25,2,1.25)),
 (c4,(699.7,-1.35,.66),(700.03,0,.16),(699.85,-1.15,.56),(700.03,0,.17)),
 (c5,(700.12,-1.02,.72),(700.0,0,.20),(700.04,-.84,.62),(700.0,0,.23)),
 (c6,(799.2,-1.55,1.55),(800.12,.1,1.02),(799.35,-1.32,1.45),(800.10,.1,1.05)),
 (c7,(897.0,-13.2,1.6),(899.5,-1,2.9),(897.4,-12.2,1.6),(899.6,-1,3.0)),
 (c8,(1000.2,-9.2,2.0),(1000.0,3,2.1),(999.8,-8.0,2.1),(1000.0,3,2.2)),
 (c9,(1099.55,-1.55,.95),(1100.35,0,.22),(1099.68,-1.35,.75),(1100.22,0,.22)),
 (c10,(1202.2,-10.4,2.4),(1200.3,1,1.9),(1201.2,-9.6,2.1),(1200.2,1,2.0)),
 (c11,(1300.3,-2.7,1.45),(1300.55,.4,.78),(1300.7,-2.2,1.3),(1300.7,.4,.74)),
 (c12,(1399.98,-1.55,.62),(1400.02,0,.32),(1400.0,-1.42,.58),(1400.02,0,.31)),
 (c13,(1400.25,-1.35,.50),(1400.05,0,.27),(1400.1,-1.12,.44),(1400.03,0,.27)),
 (c14,(1498.9,-2.9,1.65),(1499.95,1,1.38),(1499.2,-2.3,1.6),(1499.9,1,1.42)),
 (c15,(1500.55,-.55,1.62),(1500.10,.86,1.12),(1500.42,-.35,1.50),(1500.10,.86,1.12)),
 (c16,(1598.0,-9.0,2.3),(1600.0,2,2.2),(1598.6,-7.4,2.2),(1600,3.0,1.2)),
 (c17,(1597.6,-8.0,2.2),(1600,0,2.35),(1599.0,-8.6,2.4),(1600,0,2.45)),
 (c18,(1599.4,-9.6,1.5),(1600.0,0,2.5),(1599.4,-10.2,1.3),(1600.2,0,3.7)),
 (c19,(1799.0,-10.8,-2.6),(1799.8,0,.9),(1800.0,-11.4,-2.8),(1800.2,0,1.4)),
 (c20,(1800.0,-26.0,1.5),(1800.4,0,5.4),(1800.3,-27.5,1.7),(1800.4,0,5.7)),
 (c21,(1597.8,-8.2,1.9),(1599.4,0,1.9),(1597.5,-7.4,1.8),(1599.2,0,1.9)),
 (c22,(1998,-14,13),(2000,24,1.0),(2000.5,-19,18),(2000,27,1.0)),
 (c23,(2002.4,-8.6,2.0),(2000.6,8,3.1),(2001.4,-7.4,2.0),(2000.6,8,3.2))],END)
cut_holds(CUT)
finish(END,{"TEN":(TEN,(0,0,0)),"BAL":(BLA,(0,0,0)),"CHI":(CHI,(0,0,0))})
