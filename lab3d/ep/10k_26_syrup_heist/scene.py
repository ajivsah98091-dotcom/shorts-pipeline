"""10k 26 The barrel that wobbles. Sets: warehouse (x 0), studio wall (x around SX_), yard at night (x around TX_)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
from mathutils import Matrix,Euler
END=54.65; B0,B1=60,120; H=.88; RB=.29; T3=2.79   # studio x, yard x, barrel height, radius, floor of the top layer
# ---------- materials ----------
m_("drum",(.60,.028,.018),.27,Coat_Weight=.6); m_("rimb",(.72,.74,.76),.25,Metallic=.9); m_("lab",(.90,.86,.74),.6); m_("syr",(.62,.16,.0),.10,Coat_Weight=1.0,Emission_Color=(1,.22,.0,1),Emission_Strength=.12)
m_("syd",(.66,.18,.0),.12,Emission_Color=(1,.24,.0,1),Emission_Strength=.15); m_("wat",(.03,.36,.80),.05,Coat_Weight=1.0,Emission_Color=(.02,.30,.9,1),Emission_Strength=.35); m_("ins",(.10,.012,.01),.6)
bump(m_("floorc",(.46,.45,.43),.7),30,.12); bump(m_("navy2",(.035,.10,.20),.9),40,.1); bump(m_("wallw",(.62,.55,.44),.9),40,.1); m_("beam",(.16,.22,.30),.5,Metallic=.4); m_("lampw",(1,.95,.8),.5,Emission_Color=(1,.86,.62,1),Emission_Strength=5)
fabric_("shirt",(.10,.24,.42)); fabric_("trou",(.10,.10,.12)); fabric_("vest",(.95,.42,.03)); m_("hat",(.92,.90,.84),.25,Coat_Weight=.7); fabric_("black",(.022,.022,.028)); fabric_("thp",(.05,.05,.065)); m_("tyr",(.02,.02,.022),.8); m_("bat",(.90,.60,.22),.7); m_("pan",(.42,.18,.05),.75); m_("plate",(.88,.88,.86),.25,Coat_Weight=.6)
bump(m_("floors",(.055,.12,.22),.75),30,.1); m_("hosg",(.06,.36,.09),.45); m_("bill",(.70,.36,.02),.6); m_("billb",(.85,.62,.20),.6); m_("butt",(.95,.80,.35),.4); m_("blu",(.05,.2,1),.3,Emission_Color=(.05,.2,1,1),Emission_Strength=9); m_("wood1",(.50,.33,.17),.7); m_("steelt",(.10,.18,.30),.3,Coat_Weight=.8)
# ---------- barrels ----------
PROF=[(.265,0),(.285,.012),(.29,.03),(.284,.05),(.284,.27),(.297,.285),(.297,.305),(.284,.32),(.284,.56),(.297,.575),(.297,.595),(.284,.61),(.284,.83),(.29,.85),(.285,.868),(.27,.872)]
def drop(s): return [(0,1.0*s)]+[(s*.62*math.cos(a),s*(-.25+.62*math.sin(a))) for a in[math.radians(28-k*(236/22)) for k in range(23)]]
def meshdrum(n=40,low=False):
    P=PROF if not low else [PROF[i] for i in(0,2,4,5,6,7,8,9,10,11,12,13,15)]; v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in P for i in range(n)]; f=[];mi=[]
    for k in range(len(P)-1):
        for i in range(n): j=(i+1)%n; f.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i)); mi.append(1 if k in((0,1) if not low else (0,)) or k>=len(P)-(4 if not low else 2) else 0)
    f+=[tuple(range(n))[::-1],tuple((len(P)-1)*n+i for i in range(n))]; mi+=[1,1]
    # label: a curved cream patch with a gold drop on the front (-y)
    b=len(v); m=8
    for z in(.345,.535): v+=[((.293 if low else .2865)*math.sin(a),-(.293 if low else .2865)*math.cos(a),z) for a in[math.radians(-34+68*k/m) for k in range(m+1)]]
    for k in range(m): f.append((b+k,b+k+1,b+m+2+k,b+m+1+k)); mi.append(2)
    b=len(v); D=drop(.075); v+=[((.297 if low else .289)*math.sin(x/.289),-(.297 if low else .289)*math.cos(x/.289),.437+z) for x,z in D]; f.append(tuple(range(b,b+len(D)))[::-1]); mi.append(3)
    me=bpy.data.meshes.new("drum"); me.from_pydata(v,[],f)
    for q in("drum","rimb","lab","syr"): me.materials.append(M[q])
    for p,k in zip(me.polygons,mi): p.material_index=k; p.use_smooth=len(p.vertices)<6
    me.update(); return me
MH,ML=meshdrum(56),meshdrum(20,True)
def barrel(name,loc,rz=0,low=False):
    o=link(bpy.data.objects.new(name,ML if low else MH)); o.location=loc; o.rotation_euler[2]=rz
    if not low: e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=math.radians(50)
    return o
def bung(par,x=.13,y=-.10):
    c=cyl("bg",(x,y,.884),.045,.026,"rimb"); c.parent=par; return c
def rows(name,loc,nx,ny,nz=1,dx=.64,dy=.64,low=True):
    o=barrel(name,loc,0,low)
    for n,d in((nx,(dx,0,0)),(ny,(0,dy,0)),(nz,(0,0,.93))):
        if n>1: a=o.modifiers.new("a","ARRAY"); a.count=n; a.use_relative_offset=False; a.use_constant_offset=True; a.constant_offset_displace=d
    return o
# ---------- people ----------
def man(name):
    g=figure(name,"shirt","trou","none_"); hp=[lathe("ht",[(.150,.128),(.152,.140),(.121,.148),(.118,.185),(.100,.225),(.060,.250),(.01,.258)],"hat",sy=1.12),box("hb",(0,.0,.250),(.026,.15,.022),"hat",.009)]; parent(hp,g["head"]); eyes(g)
    prof=[(.176,.84),(.182,.93),(.176,1.03),(.196,1.18),(.207,1.30),(.188,1.41)]; parent([lathe("ve",prof,"vest",sy=.68)]+[lathe("rf",[(a+.004,z),(b+.004,z+.05)],"refl",sy=.68) for a,b,z in((.180,.180,.95),(.194,.203,1.17))],g["root"]); return g
def thief(name):
    g=figure(name,"black","thp","none_"); parent([lathe("bn",[(.110,.120),(.118,.135),(.116,.170),(.100,.225),(.058,.262),(.01,.272)],"black",sy=1.05),lathe("bc",[(.119,.118),(.124,.130),(.122,.158),(.117,.165)],"thp",sy=1.05)],g["head"]); eyes(g,True); return g
def put(g,t,x,y,z,rz,rx=0,ry=0):
    r=g["root"]; r.location=(x,y,z); r.rotation_euler=(rx,ry,rz); [r.keyframe_insert(p,frame=fr(t)) for p in("location","rotation_euler")]
def limb(g,k,L): keys(g[k],"rotation_euler",L)
def legs(g,t,hip=0,kn=0):
    for k in("L","R"): g["hip"+k].rotation_euler=(hip,0,0); g["kn"+k].rotation_euler=(kn,0,0); [g[q+k].keyframe_insert("rotation_euler",frame=fr(t)) for q in("hip","kn")]
def hold(o,ts):
    """constant from these seconds on (cuts)"""
    for fc in fcurves(o):
        for k in fc.keyframe_points:
            if any(abs(k.co.x-(fr(t)-1))<.6 for t in ts): k.interpolation="CONSTANT"
# ========== WAREHOUSE ==========
box("fl",(0,6,-.05),(60,40,.1),"floorc",0); box("bw",(0,17.2,5),(60,.3,10.4),"wallw",0)
for x in range(-28,30,4): box("co",(x,16.95,5),(.35,.3,10),"beam",.02)
for x in range(-26,30,4): box("wi",(x,17.0,7.6),(2.4,.08,1.6),"lampw",0); box("wf",(x,16.95,7.6),(.08,.1,1.7),"beam",0)
for y in(-1,5,11): box("bm",(0,y,8.6),(60,.25,.35),"beam",.02)
for x in range(-24,28,6):
    for y in(2,8): cyl("lm",(x,y,7.7),.42,.28,"beam",.10); cyl("lmb",(x,y,7.55),.36,.03,"lampw",bev=0); cyl("lr",(x,y,8.2),.02,.8,"beam",n=8,bev=0)
rows("A1",(-14*.64,0,0),29,14,3); rows("A2",(-12.5-13*.64,0,0),14,14,4); rows("A3",(12.2,0,0),16,14,4)
# top layer near the hook: a hole for the man's path
rows("T1",(-14*.64,.64*3,T3),29,4); NB=[barrel("nb",(x,0,T3),0) for x in(-.74,.74)]; rows("T2",(-14*.64,0,T3),12,1); rows("T3",(3*.64,0,T3),12,1); rows("T4",(-14*.64,.64,T3),14,1); rows("T4b",(.64,.64,T3),14,1); rows("T5",(-14*.64,.64*7,T3),29,7)
[visible(o,[(0,4.75),(51.75,55)]) for o in NB]
HK=barrel("HERO",(0,0,T3)); BGH=bung(HK); visible(HK,[(0,4.75),(51.75,55)])
def wob(o,base,L,man_=None,t1=None):
    """rock on the rim. L=[(second, tilt in rad, turns per second)]; the tilt direction swings left and right with a little circle"""
    ph=.9
    for f in range(fr(L[0][0]),fr(L[-1][0])+1):
        t=(f-1)/FPS; a,b=next(((p,q) for p,q in zip(L,L[1:]) if p[0]-.03<=t<=q[0]+.03)); u=(t-a[0])/(b[0]-a[0]); am=a[1]+(b[1]-a[1])*u; ph+=2*math.pi*(a[2]+(b[2]-a[2])*u)/FPS
        tx,ty=am*math.sin(ph),am*.35*math.cos(ph); th=math.hypot(tx,ty); d=Vector((tx,ty,0)).normalized() if th>1e-6 else Vector((1,0,0)); Rm=Matrix.Rotation(th,3,Vector((-d.y,d.x,0))); p=d*RB; o.location=Vector(base)+p-Rm@p; o.rotation_euler=Rm.to_euler()
        for q in("location","rotation_euler"): o.keyframe_insert(q,frame=f)
        if man_ and t<t1: r=man_["root"]; r.location=Vector(o.location)+Rm@Vector((0,0,H)); r.rotation_euler=(-ty*.6,tx*-.5,math.pi+.15); [r.keyframe_insert(q,frame=f) for q in("location","rotation_euler")]
    lin(o)
IN=man("IN"); r_=IN["root"]
wob(HK,(0,0,T3),[(0,.15,1.5),(1.2,.19,1.6),(2.4,.24,1.7),(3.1,.27,1.8),(3.5,.17,2.0),(4.75,.10,2.2)],IN,3.12)
for i in range(0,13): u=i/12; t=3.12+u*.62; r_.location=(.05+1.25*u,-.05-.30*u,T3+H+.75*u-2.6*u*u); r_.rotation_euler=(-.2*u,1.15*u,math.pi+.15); [r_.keyframe_insert(q,frame=fr(3.12)+i+1) for q in("location","rotation_euler")]
for f in range(1,fr(4.0)+1,2):
    a=f/24*2*math.pi*1.55
    for k,s in(("L",-1),("R",1)):
        IN["sh"+k].rotation_euler=(.35*math.sin(a+s),-s*(1.35+.35*math.sin(a*1.0+s*.8)),0); IN["el"+k].rotation_euler=(.35+.2*math.sin(a+s),0,0); IN["hip"+k].rotation_euler=(.18+.10*math.sin(a*2+s),-s*.10,0); IN["kn"+k].rotation_euler=(-.42-.2*math.sin(a*2+s),0,0)
        for q in("sh","el","hip","kn"): IN[q+k].keyframe_insert("rotation_euler",frame=f)
    IN["head"].rotation_euler=(-.35+.1*math.sin(a),.12*math.sin(a),0); IN["head"].keyframe_insert("rotation_euler",frame=f)
visible(r_,[(0,3.85),(4.75,16.05),(44.55,48.6)])
CLP=empty("CLP",(-.02,.02,-.30)); parent([box("cb",(0,.02,0),(.22,.30,.012),"wood1",.004),box("cp",(0,.02,.009),(.19,.25,.004),"signw",0)],CLP); CLP.parent=IN["elL"]; CLP.rotation_euler=(.35,0,0); visible(CLP,[(4.75,12.3)])
# 4.75 wide, 9.45 the count: he walks over the tops
GZ=T3+H
def count(t0,t1,a,b):
    walk(IN,t0,t1,a,b,GZ); 
    for k in("L",): limb(IN,"shL",[(t0,(.75,.1,0)),(t1,(.75,.1,0))]); limb(IN,"elL",[(t0,(1.05,0,0)),(t1,(1.05,0,0))])
put(IN,4.75,-1.6,.64*4,GZ,0); hold(r_,[4.75]); count(4.75,9.4,(-1.6,.64*4),(2.0,.64*4)); put(IN,9.42,-1.5,.64*3,GZ,0); hold(r_,[9.42]); count(9.42,12.35,(-1.5,.64*3),(1.1,.64*3))
limb(IN,"head",[(4.75,(-.35,0,0)),(9.4,(-.35,0,0)),(9.8,(-.55,0,.5)),(10.5,(-.55,0,-.5)),(11.2,(-.55,0,.4)),(12.3,(-.4,0,0))])
for i,x in enumerate((-1.15,-.51,.13,.77)):   # a tick jumps up on every barrel he counts
    ck=curve("tick",[(-.09,0,.07),(-.02,0,0),(.12,0,.17)],.020,"gold"); ck.location=(x,.64*3-.30,GZ+.12); t=9.85+i*.52; visible(ck,[(t,12.35)]); keys(ck,"scale",[(t,(.01,)*3),(t+.12,(1.3,)*3),(t+.22,(1,)*3)])
# ========== STUDIO: navy wall, warm light ==========
box("sf",(B0,-2,-.05),(26,16,.1),"floors",0); box("sw",(B0,2.4,5),(34,.2,10.2),"navy2",0); box("ss",(B0,2.28,.10),(26,.05,.20),"beam",.01)
# 12.4 six hundred pounds: the barrel lands on a scale, he pushes, nothing moves
S1=[(12.35,16.05)]; W=barrel("W",(B0,0,.14)); bung(W); visible(W,S1)
SC=empty("SC",(B0,0,0)); parent([box("s1",(0,0,.07),(.95,.80,.10),"steelt",.02),box("s2",(0,0,.128),(.86,.72,.02),"rimb",.006),box("s3",(-.62,.10,.62),(.06,.06,1.1),"steelt",.015)],SC)
DI=empty("DI",(-.62,.06,1.30)); parent([cyl("d1",(0,0,0),.27,.07,"steelt",rot=(math.pi/2,0,0)),cyl("d2",(0,-.036,0),.235,.01,"signw",rot=(math.pi/2,0,0),bev=0)]+[box("dt",(.20*math.sin(a),-.043,.20*math.cos(a)),(.012,.004,.04),"ink",0,rot=(0,a,0)) for a in[math.radians(-135+27*k) for k in range(11)]],DI); DI.parent=SC
ND=empty("ND",(0,-.05,0)); parent([box("n1",(0,0,.085),(.018,.006,.19),"signr",.002),cyl("n2",(0,0,0),.025,.012,"ink",rot=(math.pi/2,0,0),bev=0)],ND); ND.parent=DI; visible(SC,S1)
keys(ND,"rotation_euler",[(12.4,-2.36),(12.68,-2.36),(12.82,2.3),(12.95,1.55),(13.10,2.05),(13.25,1.80),(13.4,1.9),(16,1.9)],idx=1)
for i in range(8): u=i/7; W.location=(B0,0,.14+1.5*(1-u*u)); W.keyframe_insert("location",frame=fr(12.38)+i)
for i,h in enumerate((.02,.035,.02,0,.008,0)): W.location=(B0,0,.14+h); W.keyframe_insert("location",frame=fr(12.38)+8+i)
lin(W)
put(IN,12.40,B0+2.2,-.05,0,math.pi/2); hold(r_,[12.40]); walk(IN,13.0,13.95,(B0+1.75,-.02),(B0+.98,-.02),0)
for t,x,a in((13.95,.98,.0),(14.25,.96,.40),(14.6,1.0,.46),(14.75,.96,.40),(15.05,1.02,.50),(15.25,.97,.42),(15.6,1.02,.48),(16.0,1.0,.45)): put(IN,t,B0+x,-.02,0,math.pi/2,-a*.0-.0); IN["root"].rotation_euler=(-a,0,math.pi/2); IN["root"].keyframe_insert("rotation_euler",frame=fr(t))
for k,s in(("L",0),("R",math.pi)):
    limb(IN,"sh"+k,[(13.95,(.3,0,0)),(14.2,(1.72,0,0)),(16,(1.72,0,0))]); limb(IN,"el"+k,[(13.95,(.4,0,0)),(14.2,(.12,0,0)),(16,(.10,0,0))])
    for f in range(fr(14.2),fr(16.0),2): a=f*.75+s; IN["hip"+k].rotation_euler=(-.10+.50*math.sin(a),0,0); IN["kn"+k].rotation_euler=(-.25-.25*math.cos(a),0,0); [IN[q+k].keyframe_insert("rotation_euler",frame=f) for q in("hip","kn")]
limb(IN,"head",[(12.4,(0,0,0)),(14.2,(.45,0,0)),(16,(.45,0,0))])
# 16.05 he opens one: empty. 18.5 another one: water.
def pipe(name,prof,m,n=64):
    """lathe without end caps"""
    v=[(a*math.cos(2*math.pi*i/n),a*math.sin(2*math.pi*i/n),z) for a,z in prof for i in range(n)]; f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),m); smooth(o); e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=math.radians(50); return o
def openb(name,x):
    """barrel with an open top: you can look in"""
    e=empty(name,(x,0,0)); parent([lathe("ob",[(r,z) for r,z in PROF[:-1]]+[(.262,.868),(.262,.03),(.01,.03)],"drum",n=64)]+[pipe("or",[(.283,.846),(.291,.858),(.291,.868),(.262,.876),(.258,.866)],"rimb")],e); return e
LIDP=[(.286,0),(.292,.006),(.292,.018),(.27,.022),(.262,.012),(.01,.014)]
def lid(name,loc): e=empty(name,loc); parent([lathe("ld",LIDP,"rimb",n=56),cyl("lk",(.13,-.10,.020),.045,.024,"drum"),box("lh",(0,.0,.03),(.20,.03,.03),"steelt",.01)],e); return e
S2=[(16.05,18.5)]; S3=[(18.5,21.6)]
O1=openb("O1",B0); visible(O1,S2); L1=lid("L1",(B0,0,H-.005)); visible(L1,S2); inn=cyl("inn",(0,0,.035),.258,.01,"ins",bev=0); inn.parent=O1; visible(inn,S2)
O2=openb("O2",B0); visible(O2,S3); L2=lid("L2",(B0,0,H-.005)); visible(L2,S3)
def flip(o,t,s=1):
    for i in range(0,17):
        u=i/16; o.location=(B0+s*1.15*u,.28*u,H-.005+1.35*u-1.6*u*u); o.rotation_euler=(0,s*3.4*u,0); [o.keyframe_insert(q,frame=fr(t)+i) for q in("location","rotation_euler")]
    lin(o)
flip(L1,16.95); flip(L2,19.25,-1)
sp_=empty("SPI",(B0+.05,-.05,.42)); thr=curve("thr",[(0,0,0),(0,0,.33)],.0025,"signw"); parent([thr,ball("sb",(0,0,0),.022,"ink",(1,1,.8)),*[curve("sl",[(0,0,0),(.035*math.cos(a),.035*math.sin(a),.022),(.055*math.cos(a),.055*math.sin(a),-.012)],.003,"ink") for a in[k*math.pi/4+.2 for k in range(8)]]],sp_); visible(sp_,[(17.2,18.5)]); keys(sp_,"location",[(17.2,(B0+.02,-.03,.22)),(18.1,(B0+.02,-.03,.62)),(18.5,(B0+.02,-.03,.60))])
WS=cyl("ws",(B0,0,.80),.259,.012,"wat",n=64,bev=0); visible(WS,S3); keys(WS,"rotation_euler",[(18.5,(0,0,0)),(19.3,(0,0,0)),(19.5,(.05,.09,0)),(19.75,(-.05,-.08,0)),(20.0,(.03,.05,0)),(20.3,(-.02,-.03,0)),(20.7,(0,0,0)),(21.6,(.01,.01,0))])
jet("SPW",(B0,0,.80),(0,-.15,2.0),1.0,1500,.012,19.25,19.75,S3,life=.75,r0=.18,floor=.80,stretch=1.6,seed=3)
for i in range(3):
    t=20.1+i*.42; rg=curve("rg",[(.1*math.cos(a),.1*math.sin(a),0) for a in[k*2*math.pi/40 for k in range(40)]],.0035,"spray",True); rg.location=(B0+.05,-.02,.809); visible(rg,[(t,min(t+.75,21.6))]); keys(rg,"scale",[(t,(.1,.1,1)),(t+.75,(2.2,2.2,1))])
# 21.6 who? a hand with a hose fills a barrel, then the light goes on
S4=[(21.6,24.25)]; TH=thief("TH"); visible(TH["root"],[(21.6,24.25),(38.6,44.5),(48.6,51.75)])
O3=openb("O3",B0-.30); visible(O3,S4); w3=cyl("w3",(B0-.30,0,.5),.259,.012,"wat",n=64,bev=0); visible(w3,S4); keys(w3,"location",[(21.6,(B0-.30,0,.55)),(24.2,(B0-.30,0,.84))])
put(TH,21.6,B0+.42,.30,0,2.35); hold(TH["root"],[21.6]); keys(TH["root"],"rotation_euler",[(21.6,2.25),(23.45,2.25),(23.7,2.95),(24.25,2.95)],idx=2)
legs(TH,21.6); limb(TH,"shL",[(21.6,(.2,.15,0)),(23.5,(.2,.15,0))]); limb(TH,"elL",[(21.6,(.4,0,0))]); limb(TH,"shR",[(21.6,(1.0,-.25,.35)),(23.45,(1.0,-.25,.35)),(23.7,(1.0,-.25,-.20)),(24.25,(1.0,-.25,-.20))]); limb(TH,"elR",[(21.6,(.55,0,0))])
limb(TH,"head",[(21.6,(-.35,0,0)),(23.45,(-.35,0,0)),(23.62,(-.05,0,.05)),(24.2,(-.05,0,.05))])
HZ=empty("HZ",(B0-.22,-.02,1.15)); parent([curve("hs",crom([(0,0,0),(.10,.06,.05),(.26,.16,.02),(.45,.22,-.25),(.62,.30,-.75),(.75,.20,-1.10),(1.2,.05,-1.12),(2.2,.2,-1.12)]),.026,"hosg"),cyl("hn",(-.02,-.01,-.03),.022,.11,"brass",.030,rot=(0,.7,.4))],HZ); visible(HZ,S4)
jet("HW",(B0-.26,-.03,1.10),(-.10,0,-.4),.05,1400,.0085,21.0,24.3,S4,life=.30,r0=.016,floor=.60,stretch=2.6,seed=5)
# ========== 24.25 the yard at night: the truck leaves with the barrels, comes back ==========
YD=[(24.25,26.45),(28.6,31.0)]
box("yf",(B1,0,-.05),(60,40,.1),"asph",0); box("yw",(B1,7.2,3.4),(60,.3,7),"steelt",0)
for i in range(44): box("yc",(B1-13+i*.6,7.02,3.4),(.10,.06,7),"beam",.02)
box("dr",(B1-1.4,7.0,1.75),(4.0,.10,3.5),"lampw",0); box("df",(B1-1.4,6.96,3.58),(4.4,.2,.2),"rimb",.02); [box("dg",(B1-1.4+s*2.1,6.96,1.75),(.2,.2,3.6),"rimb",.02) for s in(-1,1)]
rows("YB",(B1-3.1,6.1,0),2,1,3); rows("YB2",(B1+.1,6.1,0),2,1,3)
for x in(B1-9.5,B1+8): cyl("pl",(x,6.2,2.6),.05,5.2,"beam",n=12); cyl("ph",(x,5.9,5.2),.28,.2,"beam",.08); cyl("pb",(x,5.9,5.09),.22,.03,"lampw",bev=0)
TK=empty("TK",(B1,0,0)); tp=[box("bed",(-.9,0,.86),(4.3,2.0,.12),"wood1",.01),box("fr",(-.2,0,.68),(5.9,.9,.18),"tyr",.02),box("cab",(2.05,0,1.42),(1.45,1.9,1.35),"steelt",.10,5),box("hd",(3.05,0,1.05),(.85,1.75,.75),"steelt",.10,5),box("wsd",(2.72,0,1.76),(.14,1.62,.52),"glass",.02,rot=(0,-.22,0)),box("gr",(3.49,0,1.02),(.04,1.1,.34),"rimb",.02),box("bp",(3.52,0,.62),(.14,1.9,.18),"rimb",.03)]
tp+=[box("sw",(2.0,s*.955,1.72),(.95,.02,.50),"glass",.02) for s in(-1,1)]+[box("rl",(-.9,s*.98,1.06),(4.3,.05,.30),"wood1",.01) for s in(-1,1)]+[ball("hl",(3.50,s*.66,1.06),.11,"lampw",(.4,1,1)) for s in(-1,1)]+[box("tl",(-3.07,s*.75,.80),(.04,.22,.10),"lampr",.01) for s in(-1,1)]
WH=[]
for x in(2.75,-1.55,-2.45):
    for s in(-1,1): w_=empty("wh",(x,s*.86,.45)); parent([cyl("ty",(0,0,0),.45,.28,"tyr",rot=(math.pi/2,0,0),bev=.04),cyl("ri",(0,s*.13,0),.24,.05,"rim",rot=(math.pi/2,0,0))]+[cyl("rh",(.14*math.cos(a),s*.16,.14*math.sin(a)),.035,.01,"tyr",rot=(math.pi/2,0,0),n=12,bev=0) for a in[k*1.257 for k in range(5)]],w_); WH.append(w_)
LOAD=[barrel("lo",(-2.65+i*.62,y,.92),i*.0) for i in range(5) for y in(-.55,.55)]; parent(tp+WH+LOAD,TK); visible(TK,YD)
def drive(t0,t1,x0,x1,ease_="SINE"):
    keys(TK,"location",[(t0,(B1+x0,0,0)),(t1,(B1+x1,0,0))])
    for w_ in WH: keys(w_,"rotation_euler",[(t0,0),(t1,(x1-x0)/.45)],idx=1)
keys(TK,"location",[(24.25,(B1-2.6,2.2,0)),(24.5,(B1-2.3,2.2,0)),(26.45,(B1+6.5,2.2,0)),(28.6,(B1+6.0,2.2,0)),(29.75,(B1-1.4,2.2,0)),(31.0,(B1-1.5,2.2,0))]); hold(TK,[28.6]); 
for w_ in WH: keys(w_,"rotation_euler",[(24.25,0),(24.5,.7),(26.45,20),(28.6,20),(29.75,3.5),(31,3.4)],idx=1); hold(w_,[28.6])
for i,o in enumerate(LOAD):
    b=tuple(o.location)
    for f in list(range(fr(24.25),fr(26.4),3))+list(range(fr(28.6),fr(29.8),3)): o.location=(b[0],b[1],b[2]+max(0,.030*math.sin(f*1.9+i*1.3))); o.keyframe_insert("location",frame=f)
# ========== 26.45 cut open: syrup out, water in ==========
S5=[(26.45,28.6)]
def cutdrum(name,x,a0=205,a1=335):
    """barrel with a window cut out of the front: a0..a1 = the open part in degrees"""
    n=64; v=[];f=[]; A=[math.radians(a1+(360-(a1-a0))*i/n) for i in range(n+1)]; P=PROF; Q=[(r-.022,z) for r,z in P]; W_=n+1
    for S_ in(P,Q): v+=[(r*math.cos(a),r*math.sin(a),z) for r,z in S_ for a in A]
    for k in range(len(P)-1):
        for i in range(n): a=k*W_+i; f.append((a,a+1,a+1+W_,a+W_)); b=a+len(P)*W_; f.append((b,b+W_,b+1+W_,b+1))
        for i in(0,n): a=k*W_+i; b=a+len(P)*W_; f.append((a,a+W_,b+W_,b) if i==0 else (a,b,b+W_,a+W_))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); e=empty(name,(x,0,0)); o=link(bpy.data.objects.new(name+"b",me),"drum"); smooth(o); es=o.modifiers.new("e","EDGE_SPLIT"); es.split_angle=math.radians(50)
    parent([o,cyl("bt",(0,0,.012),.27,.024,"rimb",n=64),pipe("tr",[(.292,.855),(.296,.862),(.296,.876),(.262,.880),(.258,.862)],"rimb")],e); return e
def liquid(name,x,m,L,spans):
    o=cyl(name,(0,0,.5),.262,1,m,n=64,bev=0); o.data.transform(Matrix.Translation((0,0,.5)) if False else Matrix.Identity(4)); o.data.transform(Matrix.Translation((0,0,.5))); o.location=(x,0,.026); keys(o,"scale",[(t,(1,1,max(h,.002))) for t,h in L]); visible(o,spans); return o
CU=cutdrum("CU",B0); visible(CU,S5)
liquid("LS",B0,"syr",[(26.45,.80),(26.55,.80),(27.42,.01),(28.6,.002)],[(26.45,27.5)]); liquid("LW",B0,"wat",[(26.45,.002),(27.55,.002),(28.5,.80),(28.6,.80)],[(27.5,28.6)])
H1=curve("H1",crom([(.03,0,.07),(.02,0,.5),(.03,0,1.0),(.16,0,1.22),(.42,.02,1.16),(.58,.05,.8),(.68,.05,.3),(1.0,.0,.05),(1.8,-.1,.04)]),.034,"syr"); H1.location=(B0,0,0); visible(H1,[(26.45,27.5)]); 
H2=curve("H2",crom([(-.05,0,.98),(-.10,0,1.16),(-.30,.02,1.24),(-.52,.05,.9),(-.62,.05,.3),(-1.0,0,.05),(-1.8,-.1,.04)]),.034,"hosg"); H2.location=(B0,0,0); visible(H2,[(27.42,28.6)]); keys(H2,"location",[(27.42,(B0-.5,0,.4)),(27.6,(B0,0,0))])
jet("JC",(B0-.05,0,.97),(0,0,-.6),.07,1600,.010,27.5,28.6,[(27.5,28.6)],life=.34,r0=.026,floor=.08,stretch=2.4,seed=6)
TN=empty("TN",(B0+.86,.55,0)); parent([lathe("tk",[(.36,0),(.38,.02),(.38,.95),(.36,1.0),(.14,1.10),(.10,1.14)],"rimb"),plate("td",[[(x*2.2,z*2.2) for x,z in drop(.075)]],.012,"syr",(-.12,-.385,.55),.002,rot=(math.pi/2,0,-.12))],TN); visible(TN,S5)
keys(TN,"scale",[(26.5,(1,1,1)),(26.7,(1.04,1.04,.98)),(26.9,(1,1,1.02)),(27.1,(1.04,1.04,.98)),(27.4,(1,1,1))])
# ========== 31.0 pancakes. 32.85 one barrel, one tower of money ==========
S6=[(31.0,32.85)]; PC=empty("PC",(B0,0,0)); parent([box("tb",(0,.2,-.06),(3,1.6,.12),"walnut",.02),lathe("pt",[(.16,0),(.30,.012),(.34,.035),(.33,.038),(.16,.018)],"plate",n=64)]+[lathe("pk",[(.19+.01*(i%2),0),(.215,.012),(.215,.030),(.195,.042),(.01,.043)],"bat" if i%2==0 else "pan",(.012*math.sin(i*2.1),.012*math.cos(i*1.7),.03+.044*i),n=48,sy=1) for i in range(6)]+[box("bu",(.0,.0,.325),(.08,.08,.045),"butt",.012,rot=(0,0,.5))],PC); visible(PC,S6); PC.location=(B0,-.2,.9)
PSY=lathe("psy",[(.02,.0),(.13,-.002),(.165,-.008),(.150,-.018),(.02,-.016)],"syr",n=60); PSY.parent=PC; PSY.location=(0,0,.302); 
for i,vv in enumerate(PSY.data.vertices): a=math.atan2(vv.co.y,vv.co.x); vv.co.x*=1+.16*math.sin(3*a+1)+.10*math.sin(7*a); vv.co.y*=1+.16*math.sin(3*a+1)+.10*math.sin(7*a)
visible(PSY,[(31.45,32.85)]); keys(PSY,"scale",[(31.45,(.1,.1,1)),(32.5,(1.12,1.12,1))])
for a,L_,t in((-1.35,.15,31.85),(-2.3,.20,32.0),(-.55,.12,32.1),(-1.8,.10,32.25)):
    d=curve("dr",[(.17*math.cos(a),.17*math.sin(a),0),(.218*math.cos(a),.218*math.sin(a),-.02),(.226*math.cos(a),.226*math.sin(a),-.06),(.226*math.cos(a),.226*math.sin(a),-.06-L_)],.016,"syr"); d.parent=PC; d.location=(0,0,.298); visible(d,[(t,32.85)]); keys(d,"scale",[(t,(1,1,.05)),(t+.55,(1,1,1))])
jet("JP",(B0,-.2,1.85),(0,0,-.2),.012,1500,.012,30.9,32.9,S6,life=.34,r0=.012,floor=1.20,stretch=3.2,seed=8,m="syd")
S7=[(32.85,36.2)]; V=barrel("V",(B0-.34,0,0)); bung(V); visible(V,S7); keys(V,"rotation_euler",[(32.85,-1.6),(33.6,0),(36.2,.10)],idx=2)
for i in range(20):
    z=.022+i*.044; e=empty("bn",(B0+.33+R.uniform(-.012,.012),R.uniform(-.012,.012),z)); e.rotation_euler[2]=R.uniform(-.06,.06); parent([box("bl",(0,0,0),(.52,.24,.040),"bill",.004),box("bd",(0,0,0),(.07,.244,.043),"billb",.003),box("be",(.0,0,.0205),(.40,.15,.002),"billb",0)],e); t=33.75+i*.052; visible(e,[(t,36.2)]); keys(e,"location",[(t,(e.location.x,e.location.y,z+1.0)),(t+.16,tuple(e.location))],kind="QUAD")
# ========== 36.2 ten thousand of them: row after row sinks away ==========
S8=[(36.2,38.6)]
B2=240; box("fg",(B2,20,-.05),(80,120,.1),"floors",0); box("hz",(B2,60,6),(120,.3,14),"navy2",0)
for j in range(36):
    o=rows("F%d"%j,(B2-7.0,j*.70,0),23,1); t=36.55+j*.066; keys(o,"location",[(36.2,tuple(o.location)),(t,tuple(o.location)),(t+.42,(o.location.x,o.location.y,-1.05))]); visible(o,S8)
# ========== 38.6 the perfect robbery, 41.8 they get lazy ==========
S9=[(38.6,41.8)]; C1=[barrel("c",(B0+x,y,z),a) for x,y,z,a in((-.62,.55,0,0),(.0,.6,0,.1),(.62,.55,0,0),(-.31,.58,.89,0),(.31,.58,.89,0))]; [visible(o,S9) for o in C1]
CS=barrel("cs",(B0+.02,-.02,0),0); visible(CS,S9)
put(TH,38.6,B0+.02,.0,.10,math.pi); hold(TH["root"],[38.6]); 
for k,s in(("L",-1),("R",1)): limb(TH,"hip"+k,[(38.6,(1.45,-s*.12,0))]); limb(TH,"kn"+k,[(38.6,(-1.35,0,0)),(39.4,(-1.1,0,0)),(39.8,(-1.4,0,0)),(40.2,(-1.1,0,0)),(40.6,(-1.4,0,0))]); limb(TH,"sh"+k,[(38.6,(.5,-s*.4,0)),(39.0,(1.2,-s*1.15,0)),(39.3,(1.0,-s*1.5,s*.2)),(40.1,(1.0,-s*1.5,s*.2)),(40.6,(.5,-s*.35,0)),(41.8,(.5,-s*.35,0))]); limb(TH,"el"+k,[(38.6,(.8,0,0)),(39.3,(2.3,0,0)),(40.1,(2.3,0,0)),(40.6,(.9,0,0))])
limb(TH,"head",[(38.6,(-.05,0,0)),(39.3,(.25,0,0)),(40.2,(.2,0,0)),(40.7,(-.05,0,.55)),(41.3,(-.05,0,-.5)),(41.8,(0,0,0))])
S10=[(41.8,44.55)]; hold(TH["root"],[41.8]); put(TH,41.8,B0+.50,.25,0,2.5); hold(TH["root"],[41.8]); O4=openb("O4",B0-.28); visible(O4,S10)
for k in("L","R"): hold(TH["hip"+k],[41.8]); 
legs(TH,41.8); [hold(TH[q+k],[41.8]) for k in("L","R") for q in("hip","kn","sh","el")]; hold(TH["head"],[41.8])
limb(TH,"shR",[(41.8,(1.0,-.2,.3)),(42.9,(1.0,-.2,.3)),(43.2,(1.5,-.7,-.5)),(43.45,(.3,-.3,0)),(44.5,(.25,-.15,0))]); limb(TH,"elR",[(41.8,(.6,0,0)),(43.2,(.3,0,0)),(43.45,(.5,0,0)),(44.5,(.3,0,0))]); limb(TH,"shL",[(41.8,(.2,.15,0)),(43.5,(.2,.15,0)),(43.9,(2.3,.5,0)),(44.5,(2.3,.5,0))]); limb(TH,"elL",[(41.8,(.4,0,0)),(43.5,(.4,0,0)),(43.9,(1.6,0,0)),(44.5,(1.6,0,0))])
limb(TH,"head",[(41.8,(-.35,0,0)),(42.8,(-.35,0,0)),(43.4,(.05,0,.4)),(43.9,(.35,.1,.2)),(44.5,(.35,.1,.2))])
HY=empty("HY",(B0-.20,-.02,1.15)); parent([curve("hs",crom([(0,0,0),(.10,.06,.05),(.26,.16,.02),(.45,.22,-.25),(.62,.30,-.75),(.75,.20,-1.10),(1.2,.05,-1.12),(2.2,.2,-1.12)]),.026,"hosg"),cyl("hn",(-.02,-.01,-.03),.022,.11,"brass",.030,rot=(0,.7,.4))],HY); visible(HY,S10)
keys(HY,"location",[(41.8,(B0-.20,-.02,1.15)),(42.95,(B0-.20,-.02,1.15)),(43.2,(B0+.25,-.35,1.35)),(43.5,(B0+.95,-.5,.62)),(43.6,(B0+1.0,-.5,.52))]); keys(HY,"rotation_euler",[(42.95,(0,0,0)),(43.2,(0,.3,-.4)),(43.5,(0,.9,-.7))])
jet("HD",(B0-.24,-.03,1.10),(-.08,0,-.35),.03,260,.0075,41.2,42.35,S10,life=.30,r0=.008,floor=.60,stretch=2.2,seed=9); jet("HE",(B0-.24,-.03,1.10),(-.02,0,-.1),.01,7,.013,42.3,43.0,S10,life=.5,r0=.004,floor=.3,stretch=1.3,seed=10)
# ========== 44.55 the difference: water stands, empty wobbles ==========
S11=[(44.55,48.6)]; XL,XR=B0-.62,B0+.62; D1=cutdrum("D1",XL); D2=cutdrum("D2",XR); visible(D1,S11); visible(D2,S11); lw=liquid("LL",0,"wat",[(44.5,.80)],S11); lw.parent=D1
keys(lw,"rotation_euler",[(44.6,(0,0,0)),(48.6,(0,0,0))])
hold(r_,[44.55]); put(IN,44.55,B0-.03,.05,0,math.pi/2); hold(r_,[44.55]); hz=math.pi/2
for t,x,rz,lean in((44.55,-.05,hz,0),(45.0,.08,hz,-.30),(45.35,.05,hz,-.36),(45.7,.09,hz,-.32),(46.1,.06,hz,-.36),(46.45,.0,hz,-.05),(46.75,.0,-hz,-.02),(48.6,.0,-hz,-.0)):
    r_.location=(B0+x,.05,0); r_.rotation_euler=(lean,0,rz); [r_.keyframe_insert(q,frame=fr(t)) for q in("location","rotation_euler")]
for k,s in(("L",-1),("R",1)):
    for q in("hip","kn","sh","el"): hold(IN[q+k],[44.55])
    limb(IN,"sh"+k,[(44.55,(.6,0,0)),(44.95,(1.62,0,0)),(46.2,(1.62,0,0)),(46.6,(.4,-s*.1,0))]+([(46.95,(.4,-.1,0)),(47.15,(1.35,0,0)),(47.4,(1.35,0,0)),(47.8,(.6,-1.0,0)),(48.6,(.6,-1.0,0))] if k=="R" else [(47.4,(.4,.1,0)),(47.8,(.6,1.0,0)),(48.6,(.6,1.0,0))])); limb(IN,"el"+k,[(44.55,(.6,0,0)),(44.95,(.15,0,0)),(46.2,(.15,0,0)),(46.6,(.8,0,0)),(47.15,(.35 if k=="R" else .8,0,0)),(47.8,(1.0,0,0))])
    limb(IN,"hip"+k,[(44.55,(0,0,0)),(45.0,(.35 if s<0 else -.35,0,0)),(46.2,(.35 if s<0 else -.35,0,0)),(46.6,(0,0,0)),(48.6,(0,0,0))]); limb(IN,"kn"+k,[(44.55,(0,0,0)),(45.0,(-.45 if s<0 else -.05,0,0)),(46.2,(-.45 if s<0 else -.05,0,0)),(46.6,(0,0,0))])
hold(IN["head"],[44.55]); limb(IN,"head",[(44.55,(0,0,0)),(45,(.3,0,0)),(46.3,(.3,0,0)),(46.8,(-.1,0,0)),(47.3,(-.25,0,0)),(48.6,(-.25,0,0))])
wob(D2,(XR,0,0),[(47.25,.0,1.6),(47.45,.22,1.6),(48.0,.20,1.7),(48.6,.16,1.8)])
# ========== 48.6 eighteen million dollars ==========
S12=[(48.6,51.75)]; PY=[]
for lv,n in enumerate((5,4,3,2)):
    for i in range(n): PY.append(barrel("py",(B0+(i-(n-1)/2)*.61,.35,lv*.885),0)); visible(PY[-1],S12)
put(TH,48.6,B0,.30,4*.885,math.pi); hold(TH["root"],[48.6]); keys(TH["root"],"location",[(48.6,(B0,.30,4*.885)),(48.9,(B0,.30,4*.885+.16)),(49.15,(B0,.30,4*.885)),(49.45,(B0,.30,4*.885+.16)),(49.7,(B0,.30,4*.885)),(51.7,(B0,.30,4*.885))])
for k,s in(("L",-1),("R",1)):
    for q in("hip","kn","sh","el"): hold(TH[q+k],[48.6])
    legs(TH,48.6); limb(TH,"sh"+k,[(48.6,(.2,-s*2.3,0)),(49.15,(.2,-s*1.8,0)),(49.45,(.2,-s*2.5,0)),(50.2,(.2,-s*2.1,0)),(50.7,(.2,-s*2.5,0)),(51.2,(.2,-s*2.1,0)),(51.7,(.2,-s*2.4,0))]); limb(TH,"el"+k,[(48.6,(.2,0,0))])
hold(TH["head"],[48.6]); limb(TH,"head",[(48.6,(.15,0,0)),(51.7,(.15,0,0))])
for i in range(170):   # a rain of gold bills
    q=random.Random(i); x,y,t=B0+q.uniform(-1.9,1.9),q.uniform(-1.3,1.6),q.uniform(48.3,51.6); o=box("gb",(x,y,6),(.17,.08,.004),"bill",0); d=2.3+q.random()*.5; keys(o,"location",[(t-.6,(x,y,6.2)),(t-.6+d,(x+q.uniform(-.4,.4),y,-.1 if y<-.1 else .02))],kind="LINEAR"); keys(o,"rotation_euler",[(t-.6,(q.random()*6,q.random()*6,q.random()*6)),(t-.6+d,(q.random()*9+4,q.random()*9,q.random()*9))],kind="LINEAR"); visible(o,S12)
# ========== 51.75 back to the first picture: caught by a wobble ==========
for t in(51.75,): hold(HK,[51.75])
wob(HK,(0,0,T3),[(51.75,.20,1.5),(52.4,.16,1.6),(53.3,.10,1.9),(54.0,.05,2.3),(54.65,.02,2.5)])
F2=thief("F2"); visible(F2["root"],[(51.75,55)]); F2["root"].rotation_euler=(0,0,math.pi-.05); keys(F2["root"],"location",[(51.75,(0,.66,T3-1.0)),(52.0,(0,.66,T3-1.0)),(52.3,(0,.66,T3+.06)),(52.45,(0,.66,T3)),(54.6,(0,.66,T3))])
for k,s_ in(("L",-1),("R",1)): limb(F2,"sh"+k,[(51.75,(.3,-s_*2.3,0)),(52.3,(.3,-s_*2.45,0)),(52.6,(.3,-s_*2.25,0)),(53.0,(.3,-s_*2.35,0))]); limb(F2,"el"+k,[(51.75,(.25,0,0))])
limb(F2,"head",[(51.75,(.1,0,0)),(52.5,(.05,0,.35)),(52.9,(.05,0,-.35)),(53.35,(-.45,0,-.1)),(54.6,(-.45,0,-.1))])
for i,(x,z) in enumerate(((-1.7,T3+1.7),(1.75,T3+1.9))): pass
DP=ball("DP",(.21,-.20,T3+.86),.036,"wat",(1,1,1.5)); visible(DP,[(52.9,55)]); keys(DP,"scale",[(52.9,(.05,)*3),(53.35,(1,1,1))]); keys(DP,"location",[(53.0,(.205,-.305,T3+.80)),(53.5,(.205,-.312,T3+.72)),(53.85,(.205,-.315,T3+.02))]); 
# ---------- light ----------
ALLW=[(0,12.35),(51.75,55)]; ST=[(12.35,24.25),(26.45,28.6),(31.0,51.75)]
light("SUN","sun",(-5,-7,8),(0,0,0),2.7,(1,.90,.74),[(0,24.25),(26.45,28.6),(31.0,55)],angle=.05)
light("AREA","sk",(B0-2.2,-2.6,3.6),(B0,.2,.6),160,(1,.80,.50),ST,shape="DISK",size=1.4); light("AREA","sr",(B0+2.6,1.6,2.6),(B0,.2,.7),70,(.45,.70,1),ST,shape="DISK",size=1.0)
light("SUN","moon",(6,-6,8),(0,0,0),.9,(.40,.55,1),YD,angle=.08); light("AREA","dl",(B1-1.4,6.6,2.0),(B1-1.4,0,.6),260,(1,.72,.36),YD,shape="RECTANGLE",size=3.4,size_y=3.0)
light("SPOT","pl1",(B1+3,3.5,6),(B1+2.4,2.2,0),500,(1,.75,.42),YD,spot_size=1.5,spot_blend=.6,shadow_soft_size=.2)
pol=light("AREA","pol",(-2.4,-2.2,T3+2.2),(0,.2,T3+.5),0,(.05,.18,1),[(51.75,55)],shape="DISK",size=.8); por=light("AREA","por",(2.4,-2.2,T3+2.2),(0,.2,T3+.5),0,(1,.04,.02),[(51.75,55)],shape="DISK",size=.8)
for i,(l,ph) in enumerate(((pol,0),(por,.25))):
    for k in range(13):
        t=51.95+k*.25+ph*.5; l.data.energy=190 if k%2==0 else 0; l.data.keyframe_insert("energy",frame=fr(t))
    for fc in fcurves(l.data):
        for kp in fc.keyframe_points: kp.interpolation="CONSTANT"
daylight(((0,.62,1.0),(12.35,.42,.8),(24.25,.10,.05),(26.45,.42,.8),(28.6,.10,.05),(31.0,.42,.8),(51.75,.62,1.0)))
# ---------- camera ----------
Z=T3
shots([
 (0,    (.10,-2.05,Z+.95),(.02,.1,Z+.86),      (.04,-1.90,Z+.88),(.02,.1,Z+.84)),
 (4.75, (-7.5,-5.5,3.2),(-1.0,2.6,3.0),        (-3.6,-5.2,5.9),(.6,2.8,3.4)),
 (9.42, (-1.7,-1.35,Z+2.35),(-.75,1.9,Z+1.55),    (.30,-1.55,Z+2.2),(.45,1.9,Z+1.50)),
 (12.35,(B0+.45,-3.1,1.25),(B0+.12,0,.83),     (B0+.25,-2.75,1.15),(B0+.17,0,.80)),
 (16.05,(B0-.25,-1.55,1.75),(B0+.02,0,.66),    (B0-.05,-.72,1.95),(B0+.01,-.01,.50)),
 (18.5, (B0+.45,-1.45,1.70),(B0,0,.70),        (B0+.10,-.80,1.78),(B0,0,.62)),
 (21.6, (B0-.10,-2.1,1.35),(B0-.03,0,1.06),    (B0+.05,-1.85,1.42),(B0+.07,.1,1.18)),
 (24.25,(B1+3.4,-3.9,1.15),(B1-1.6,2.2,.95),    (B1+8.8,-3.2,1.0),(B1+4.9,2.2,.95)),
 (26.45,(B0+.15,-2.55,1.15),(B0+.17,0,.62),    (B0+.02,-2.30,1.05),(B0+.12,0,.60)),
 (28.6, (B1-5.6,-3.6,1.5),(B1+1.6,2.4,.95),     (B1-5.2,-3.1,1.9),(B1-2.2,3.0,1.05)),
 (31.0, (B0+.30,-1.35,1.62),(B0,-.2,1.13),     (B0-.12,-1.12,1.50),(B0,-.2,1.12)),
 (32.85,(B0+.30,-2.45,1.20),(B0+.02,0,.52),    (B0+.05,-2.15,1.05),(B0+.02,0,.52)),
 (36.2, (B2-1.2,-4.3,3.0),(B2+.1,4.2,.1),   (B2+.5,-3.6,3.9),(B2+.1,5.0,.0)),
 (38.6, (B0+.55,-2.75,1.55),(B0+.02,.1,1.12),  (B0-.25,-2.45,1.50),(B0+.02,.1,1.14)),
 (41.8, (B0-.35,-2.35,1.35),(B0+.03,0,1.00),   (B0+.0,-2.2,1.40),(B0+.05,.05,1.06)),
 (44.55,(B0-.30,-3.35,1.35),(B0,0,.84),        (B0+.25,-3.05,1.28),(B0+.05,0,.83)),
 (48.6, (B0-1.3,-5.6,1.5),(B0,.3,2.45),        (B0+.9,-5.1,2.2),(B0,.3,2.55)),
 (51.75,(.20,-2.55,Z+1.25),(.05,.2,Z+1.02),     (.06,-2.25,Z+1.10),(.03,.1,Z+.95)),
],END)
cut_holds([4.75,9.42,12.35,16.05,18.5,21.6,24.25,26.45,28.6,31.0,32.85,36.2,38.6,41.8,44.55,48.6,51.75])
S.render.resolution_x,S.render.resolution_y=720,1280
finish(END,{"QC":(tg,(-.35,0,1.3)),"LB":(W,(.10,-.3,1.12)),"PR":(V,(.95,-.1,1.12)),"NN":(tg,(-.3,0,1.1)),"WT":(D1,(-.25,-.3,1.02)),"EM":(D2,(-.12,-.3,1.02))},exposure=.05)
