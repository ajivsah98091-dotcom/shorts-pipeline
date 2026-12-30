"""10k 18 The tank that was not full of salad oil. Sets: harbour with 138 tanks (x 0), kitchen (KX, four times life size), pipes under the ground (PX), office (OX), bank (BX), table with paper and map (DX), bank square (ZX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
from people3d import *
from map3d import flatmap
END=43.0
C_=[0,3.88,5.82,7.12,9.42,10.80,13.30,16.17,17.45,19.72,21.25,22.95,25.20,26.70,29.05,30.75,33.15,34.95,38.85,40.72,43.4]
def sp(i,j=None): return [(C_[i],C_[(i if j is None else j)+1])]
KX,PX,OX,BX,DX,ZX=200,300,400,460,520,600
HOOK,WIDE_,CLIMB,HATCH,MISS,KIT1,KIT2,DOWN,ALL,NEXT,PIT1,PIT2,PIT3,WHY,LOAN,MILL,CLUE,PAPER,FELL,LAST=[sp(i) for i in range(20)]
KIT=sp(5,6); PIT=sp(10,12); BANK=sp(14,15); DESK=sp(16,17); HARB=sp(0,4)+sp(7,9)+sp(19); CUT=HOOK+MISS+DOWN+LAST
R0,H0,ZR,ZW,ZO=1.7,2.92,3.02,2.46,2.64   # tank radius, wall, roof, top of the water, top of the oil
# ---------- materials ----------
def grad(n,stops,e,vary=0):
    """colour by height (object z), glows a little"""
    m=mat(n,(1,1,1),.35); N=m.node_tree; b=N.nodes["Principled BSDF"]; tc=N.nodes.new("ShaderNodeTexCoord"); s=N.nodes.new("ShaderNodeSeparateXYZ"); r=N.nodes.new("ShaderNodeValToRGB"); mr=N.nodes.new("ShaderNodeMapRange"); mr.inputs["From Max"].default_value=ZW
    r.color_ramp.elements[0].color=(*stops[0],1); r.color_ramp.elements[1].color=(*stops[1],1); N.links.new(tc.outputs["Object"],s.inputs[0]); N.links.new(s.outputs[2],mr.inputs["Value"]); N.links.new(mr.outputs[0],r.inputs[0])
    for k in("Base Color","Emission Color"): N.links.new(r.outputs[0],b.inputs[k])
    b.inputs["Emission Strength"].default_value=e; M[n]=m
grad("wtr",((.004,.05,.26),(.02,.42,.85)),.75)
m_("wfr",(.02,.30,.85),.04,Alpha=.10); m_("glas",(.70,.88,.95),.04,Alpha=.10,Coat_Weight=.5); m_("glae",(.85,.95,1),.1,Alpha=.55); m_("wat4",(.01,.26,.80),.04,Alpha=.38)
m_("oil",(1.0,.50,.0),.14,Coat_Weight=.6,Emission_Color=(1,.40,.0,1),Emission_Strength=.22); m_("oild",(.98,.46,.0),.25,Emission_Color=(1,.38,.0,1),Emission_Strength=.10)
m_("tnk",(.86,.87,.86),.38,Coat_Weight=.3); m_("tnkb",(.70,.73,.76),.4); m_("tin_",(.40,.43,.47),.5); m_("rail",(.93,.66,.08),.4); m_("txt",(.80,.30,.02),.4); m_("hol",(.02,.02,.025),.7)
m_("fsh",(.95,.07,.01),.3,Emission_Color=(1,.06,.0,1),Emission_Strength=.22); m_("fshl",(1.0,.40,.10),.4,Emission_Color=(1,.3,.05,1),Emission_Strength=.15); m_("bub",(.8,.95,1),.05,Alpha=.6,Emission_Color=(.6,.9,1,1),Emission_Strength=.5)
bump(m_("sea_",(.015,.15,.26),.12,Coat_Weight=.4),1.6,1,.10); bump(m_("quay",(.40,.39,.37),.9),12,.3); m_("hull",(.55,.05,.03),.4); m_("hull2",(.03,.05,.09),.4); m_("cloud",(1,1,1),1,Emission_Color=(.9,.95,1,1),Emission_Strength=.55)
m_("stk",(.72,.05,.03),.35); m_("stkw",(.95,.93,.88),.4); m_("rop",(.75,.55,.28),.8); m_("lem",(.95,.72,.03),.5); m_("tom",(.75,.04,.02),.25,Coat_Weight=.6); m_("lett",(.20,.50,.08),.6); m_("lett2",(.36,.64,.14),.6); m_("bowl",(.86,.84,.78),.25,Coat_Weight=.5); m_("tilw",(.80,.86,.84),.25,Coat_Weight=.4); m_("cork",(.60,.38,.18),.8)
m_("skyw",(.55,.75,1),.6,Emission_Color=(.45,.68,1,1),Emission_Strength=1.0); m_("hil",(.25,.48,.18),.9,Emission_Color=(.2,.45,.12,1),Emission_Strength=.3)
m_("gbill",(1.0,.52,.02),.45,Emission_Color=(1,.42,.0,1),Emission_Strength=.14); m_("gbilld",(.72,.34,.02),.5); m_("lens",(.8,.92,1),.03,Alpha=.16,Coat_Weight=1.0); m_("pap2",(.93,.92,.88),.8); m_("inkg",(.25,.27,.32),.8)
for i,c in enumerate([(.62,.60,.56),(.57,.55,.52),(.66,.64,.60)]): bump(m_("sto%d"%i,c,.8),24,.25,.004)
for n,c in dict(pin=(.10,.12,.22),plum=(.30,.05,.20)).items(): fabric_(n,c)
def P3(a,r,z,x=0,y=0): a=math.radians(a); return (x+r*math.sin(a),y-r*math.cos(a),z)
def arc(name,a0,a1,r,z0,z1,m,th=.05,n=None):
    """curved wall between two angles (0 = front, + = right)"""
    n=n or max(4,int(abs(a1-a0)/4)); v=[];f=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for rr in((r,r-th) if th else (r,)):
            for z in(z0,z1): v.append(P3(a,rr,z))
    k=4 if th else 2
    for i in range(n):
        b=i*k; f.append((b,b+k,b+k+1,b+1))
        if th: f+=[(b+2,b+3,b+k+3,b+k+2),(b+1,b+k+1,b+k+3,b+3),(b,b+2,b+k+2,b+k)]
    if th: f+=[(0,1,3,2),(n*k,n*k+2,n*k+3,n*k+1)]
    o=mesh_(name,v,f,m); es=o.modifiers.new("e","EDGE_SPLIT"); es.split_angle=math.radians(40); return o
def disc(name,r,z0,z1,m,loc=(0,0,0),n=72): return lathe(name,[(.001,z0),(r-.02,z0),(r,z0+.01),(r,z1-.01),(r-.02,z1),(.001,z1)],m,loc,n=n)
def drop(s,cx=0,cy=0,n=26): return [(cx,cy+1.0*s)]+[(cx+s*.62*math.cos(a),cy+s*(-.25+.62*math.sin(a))) for a in[math.radians(28-k*(236/(n-1))) for k in range(n)]]
def bend(o,r,z):
    """wrap a flat thing (text, plate standing in the x-z plane) round the tank"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); ev=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(ev); T=o.matrix_world.copy()
    for q in me.vertices:
        p=T@q.co; a=p.x/r; rr=r-p.y; q.co=(rr*math.sin(a),-rr*math.cos(a),p.z+z)
    n=bpy.data.objects.new(o.name+"b",me); C.objects.link(n); bpy.data.objects.remove(o); return n
OPEN=62
def sign(r=R0+.012):
    t1=text3d("sg1","SALAD",(0,0,0),.62,"txt",.012); t2=text3d("sg2","OIL",(0,0,-.62),.62,"txt",.012); d=plate("sg3",[drop(.26)],.02,"oild",(0,0,-.98),.004,rot=(PI/2,0,0)); return [bend(t,r,1.98) for t in(t1,t2,d)]
def ladder(a=80,z1=ZR+.75):
    P=[]
    for s in(-1,1): P.append(rope("ld",[P3(a+s*7,R0+.16,z) for z in(0,1,2,ZR-.1,z1)],.022,.022,"rail"))
    v=[];f=[]
    for i in range(int((ZR)/.27)+1): tube(v,f,[P3(a-7,R0+.16,.18+i*.27),P3(a+7,R0+.16,.18+i*.27)],.016,8)
    return P+[mesh_("lr",v,f,"rail")]
def roof(hatch=True,rail=True):
    P=[lathe("rf",[(R0+.05,H0-.03),(R0+.07,H0),(R0+.05,H0+.04),(.4,ZR),(.01,ZR+.005)],"tnkb",n=72)]
    if rail:
        for z in(.42,.80): v=[];f=[]; tube(v,f,[P3(a,R0-.06,ZR+z) for a in range(96,265,6)],.016,8); P.append(mesh_("rl",v,f,"rail"))
        P+=[cyl("rp",P3(a,R0-.06,ZR+.38),.014,.84,"rail",n=8,bev=0) for a in range(96,265,24)]
    return P
HX,HY=.42,-.78   # the hatch
def hatch(e,lidkeys=None):
    P=[lathe("hc",[(.20,ZR-.05),(.20,ZR+.14),(.225,ZR+.14),(.225,ZR+.17),(.175,ZR+.17),(.175,ZR-.02)],"tin_",(HX,HY,0),n=36),cyl("hh",(HX,HY,ZR+.005),.176,.02,"hol",n=36,bev=0)]
    L=empty("lid",(HX,HY+.22,ZR+.18)); parent([lathe("hl",[(.01,.045),(.18,.03),(.23,.01),(.235,-.012),(.01,-.012)][::-1],"rail",(0,-.22,0),n=36),box("hk",(0,-.40,.05),(.14,.03,.03),"tin_",.01)],L); parent(P+[L],e); return L
def tank_cut(name,x,y,front=True,ladd=True,oil=True):
    """one tank with an open front: everything hangs on the empty e, parts in the dict"""
    e=empty(name,(x,y,0)); g=dict(e=e)
    P=[arc("wa",OPEN,360-OPEN,R0,0,H0,"tnk"),arc("in",OPEN-2,362-OPEN,R0-.07,.02,ZW,"wtr",0),disc("fl",R0-.07,.0,.03,"wtr"),arc("up",OPEN,360-OPEN,R0-.058,ZW,H0,"tin_",0)]+roof(rail=True)
    for z in(.06,1.0,1.95,H0-.10): P.append(arc("bd",OPEN,360-OPEN,R0+.03,z-.035,z+.035,"tnkb",.03))
    for s in(-1,1): P.append(box("ed",P3(s*OPEN,R0-.025,H0/2),(.05,.09,H0),"tin_",.004,rot=(0,0,math.radians(s*OPEN))))
    P.append(arc("ba",-OPEN,OPEN,R0+.03,0,.07,"tnkb",.06)); P.append(arc("tb",-OPEN,OPEN,R0+.03,H0-.12,H0,"tnkb",.06))
    g["water"]=arc("wf",-OPEN,OPEN,R0-.06,.07,ZW,"wfr",0); P.append(g["water"])
    g["oil"]=disc("oi",R0-.062,0,ZO-ZW,"oil",(0,0,ZW)); P.append(g["oil"])
    if ladd: P+=ladder()
    parent(P,e); g["lid"]=hatch(e); return g
# ---------- a closed light tank, made once, used 137 times ----------
def tank_light(col="tnk"):
    e=empty("TL"); parent([lathe("a",[(R0,0),(R0,H0)],col,n=36),lathe("b",[(R0+.05,H0-.03),(R0+.05,H0+.03),(.4,ZR),(.01,ZR+.01)],"tnkb",n=36),cyl("c",(HX,HY,ZR+.06),.21,.16,"tin_",n=16,bev=0)]+[lathe("d",[(R0+.0,z-.035),(R0+.03,z-.03),(R0+.03,z+.03),(R0,z+.035)],"tnkb",n=36) for z in(.06,1.0,1.95)]+ladder(80,ZR+.6)+[plate("dr",[drop(.42)],.02,"oild",(0,-R0-.01,1.55),.004,rot=(PI/2,0,0))],e); return bake("TL",e)
TL=tank_light()
def fish(name):
    """swims towards -x"""
    e=empty(name); b=ball("b",(0,0,0),.20,"fsh",(1.25,.50,.80),24); T=empty(name+"T",(.22,0,0)); parent([plate("t",[[(0,.0),(.10,.12),(.24,.19),(.20,0),(.24,-.19),(.10,-.12)]],.03,"fshl",(0,0,0),.008,rot=(PI/2,0,0))],T)
    parent([b,T,plate("f",[[(-.10,.12),(.0,.25),(.13,.20),(.12,.10)]],.03,"fshl",(0,0,0),.008,rot=(PI/2,0,0)),plate("g",[[(-.03,-.10),(.06,-.24),(.12,-.10)]],.03,"fshl",(0,0,0),.008,rot=(PI/2,0,0)),lathe("s",[(.150,-.02),(.153,0),(.150,.02)],"fshl",(-.03,0,0),n=30,sy=.63,rot=(0,PI/2,0))]+[ball("w",(-.145,s*.072,.045),.046,"signw",(1,.6,1),16) for s in(-1,1)]+[ball("p",(-.158,s*.095,.047),.024,"ink",(1,.6,1),12) for s in(-1,1)]+[ball("m",(-.243,0,-.045),.022,"mouth",(.6,1,.8),12)],e); e["T"]=T.name; return e
def swim(o,L,t0,t1):
    """L=[(t,(x,y,z),heading)] heading 0 = towards -x, PI = towards +x"""
    lk(o,[(t,p) for t,p,h in L]); rk(o,[(t,(0,.06*math.sin(t*5),h)) for t,p,h in L]); T=bpy.data.objects[o["T"]]; rk(T,[(t0+i*.13,(0,0,.45*(1 if i%2 else -1))) for i in range(int((t1-t0)/.13)+1)])
def bubbles(x,y,z,t0,n,spans,seed=1,h=1.2,top=ZW-.06):
    q=random.Random(seed)
    for i in range(n):
        o=ball("bb",(0,0,0),q.uniform(.018,.045),"bub",seg=10); t=t0+i*q.uniform(.07,.16); d=max(.2,(top-z)/1.5); xx=x+q.uniform(-.06,.06)
        lk(o,[(t,(xx,y,z)),(t+d*.33,(xx+.05,y,z+(top-z)*.33)),(t+d*.66,(xx-.04,y,z+(top-z)*.66)),(t+d,(xx,y,top))],"LINEAR"); sk(o,[(t,.05),(t+.12,1),(t+d-.03,1),(t+d+.05,.01)],"LINEAR"); visible(o,[(max(t,a),min(t+d+.05,b)) for a,b in spans if max(t,a)<min(t+d+.05,b)])
def stick(name,L):
    """origin = lower end"""
    e=empty(name); n=int(L/.2); P=[cyl("s",(0,0,(i+.5)*L/n),.024,L/n,"stk" if i%2 else "stkw",n=14,bev=0) for i in range(n)]+[ball("k",(0,0,L),.045,"stk",seg=14)]; parent(P,e); return e

# ========== HARBOUR ==========
box("land",(0,48,-.10),(150,112,.2),"quay",0); boxes("slabs",[(-15+i*2.0,-7+j*2.0,.0,1.985,1.985,.05,(i*7+j*3)%2) for i in range(17) for j in range(9)],["conc0","conc1"],.008)
q=random.Random(3); FIELD=[(x*5.0,0) for x in(-2,-1,1,2,3)]+[((i-5.5)*5.0,(j+1)*5.4) for j in range(11) for i in range(12)]; assert len(FIELD)==137
for x,y in FIELD: o=inst("tk",TL,(x,y,0),0); visible(o,HARB)
sea=box("sea",(0,-60,-1.3),(260,104,.2),"sea_",0); boxes("qw",[(-40+i*1.6,-7.95,-.62,1.57,.5,1.3,i%2) for i in range(50)],["conc0","quay"],.02); boxes("qe",[(-40+i*3.2,-7.85,.06,3.17,.6,.18,0) for i in range(25)],["rail"],.02)
[parent([],None) for _ in()]
for x in(-7.4,-3.2,4.4,8.6): lathe("bo",[(.16,0),(.15,.05),(.11,.10),(.11,.30),(.19,.36),(.19,.42),(.10,.46),(.01,.47)],"iron",(x,-7.2,.02),n=24)
T1=tank_cut("T1",0,0); visible(T1["water"],HARB); 
PN=empty("PN"); parent([arc("pa",-OPEN-.8,OPEN+.8,R0+.012,.0,H0-.10,"tnk",.05)]+[arc("pb",-OPEN-.8,OPEN+.8,R0+.034,z-.035,z+.035,"tnkb",.03) for z in(.42,)]+[o for o in sign(R0+.014)],PN)
W0,W1=.55,1.50; lk(PN,[(0,(0,0,0)),(W0,(0,0,0))]); keys(PN,"location",[(W0,(0,0,0)),(W1,(0,0,-2.98)),(3.8,(0,0,-2.98)),(C_[1],(0,0,0)),(9.3,(0,0,0)),(C_[4],(0,0,-2.98)),(17.4,(0,0,-2.98)),(C_[8],(0,0,0)),(21.2,(0,0,0)),(C_[19],(0,0,-2.98)),(43.2,(0,0,-2.98))]); snd("stone",W0+.04,1.2,pitch=.5); snd("metal_heavy",W0,.9,pitch=.6); snd("thud",W1-.03,1.5,pitch=.55)
visible(PN,[(0,W1+.05)]+sp(1,3)+sp(8,9))
light("POINT","wl",(0,-.75,1.5),(0,0,0),34,(.55,.8,1),CUT,shadow_soft_size=.5); light("AREA","wl2",(0,-3.8,2.3),(0,0,1.6),32,(.85,.93,1),CUT,shape="DISK",size=1.6)
FI=fish("FI")
swim(FI,[(0,(1.02,-.80,1.55),0),(1.0,(1.0,-.80,1.6),0),(1.75,(.72,-.95,1.85),0),(2.3,(.28,-1.05,1.90),0),(2.75,(-.15,-1.10,1.98),.35),(3.2,(-.25,-1.10,1.95),1.2),(3.5,(-.24,-1.10,1.98),1.45),(3.85,(-.30,-1.10,1.95),1.3)],0,4)
visible(FI,[(W0,C_[1])]+MISS+DOWN+LAST)
# the inspector
IN=person("IN","wine","navyc",hat="fedora",hm="ochr",tie="sblu",glasses=True,length=.72,mus=True)
IS=HOOK+sp(1,4)+NEXT+LAST; TU=cyl("tu",(0,0,0),.017,.085,"skin",n=12); IX,IY=-.12,-.62
ST=stick("ST",1.45); visible(ST,sp(0)+sp(3,4)+NEXT); SL=stick("SL",3.5); kn=[lathe("kn",[(.03,-.10),(.045,-.09),(.045,.09),(.03,.10)],"rop",(0,0,1.45+.05),n=16)]; parent(kn,SL); visible(SL,LAST)
TIP=cyl("tip",(0,0,.11),.031,.24,"oil",n=14); TIP.parent=ST
mouth(IN,smile=HOOK+WIDE_+CLIMB+[(7.12,8.85)]+MISS+NEXT+[(C_[19],41.85)],open=[(8.85,9.42),(41.85,43.4)])
# 0 the hook: thumbs up, stick in one hand, the wall slides away
hz=PI+.30; stance(IN,0,IX,IY,ZR,hz); [stance(IN,t,IX,IY,ZR+z,hz) for t,z in((.14,.07),(.28,0),(.55,0),(.70,.05),(.84,0),(3.86,0))]
ts=[(0,ZR+1.10),(.22,ZR+1.05),(1.2,ZR+1.05),(1.5,ZR+1.20),(1.8,ZR+1.05),(2.5,ZR+1.05),(2.75,ZR+1.16),(3.0,ZR+1.05),(3.86,ZR+1.05)]
lk(ST,[(t,(HX,HY,z-1.42)) for t,z in ts]); reach(IN,"L",[(t,(HX-.04,HY-.03,z-.02)) for t,z in ts])
th=[(0,(-.52,-.95,ZR+1.05)),(.26,(-.62,-1.0,ZR+1.42)),(.42,(-.62,-1.0,ZR+1.34)),(1.3,(-.62,-1.0,ZR+1.36)),(1.5,(-.62,-1.02,ZR+1.44)),(1.7,(-.62,-1.0,ZR+1.36)),(2.7,(-.62,-1.0,ZR+1.36)),(2.85,(-.62,-1.02,ZR+1.44)),(3.0,(-.62,-1.0,ZR+1.36)),(3.86,(-.62,-1.0,ZR+1.36))]
reach(IN,"R",th); lk(TU,[(t,(p[0]+.0,p[1]-.02,p[2]+.075)) for t,p in th]); visible(TU,HOOK)
look(IN,[(0,(-.05,0,-.25)),(.5,(-.05,0,-.2)),(1.5,(.08,.06,-.2)),(2.2,(-.05,-.06,-.25)),(3.2,(-.12,0,-.2)),(3.86,(-.12,.05,-.2))]); snd("cloth",.12,.5)
bubbles(-.55,-1.15,.5,1.9,9,HOOK,2); snd("bubbles",2.0,.6); snd("bubbles",2.9,.5)
# 1 he walks along the quay to the ladder
lk(ST,[(C_[1],(0,0,-9)),(7.0,(0,0,-9))]); walk(IN,C_[1],5.78,(-2.9,-5.9),(1.55,-4.1),step="step_stone",vol=.6); reach(IN,"L",[(t,(0,0,0)) for t in()])
CB=box("CB",(0,0,0),(.26,.02,.34),"dkw",.006); cp=box("cp",(0,-.014,-.01),(.22,.006,.28),"paper",0); cp.parent=CB; CB.parent=IN["shL"]; CB.location=(-.02,.04,-.42); CB.rotation_euler=(0,0,PI/2); visible(CB,WIDE_)
def ship(x,y):
    e=empty("SH",(x,y,-1.2)); n=20; v=[];f=[]
    for i in range(n+1):
        u=i/n; w=1.7*min(1,max(.04,math.sin(PI*min(1,.18+u))**.5 if u>.35 else 1)) if u<.98 else .06; zt=1.5+1.0*max(0,u-.6)**1.4*2.2
        v+=[(-6+12*u,-w*.75,-.4),(-6+12*u,-w,zt),(-6+12*u,w,zt),(-6+12*u,w*.75,-.4)]
    for i in range(n): b=i*4; f+=[(b,b+4,b+5,b+1),(b+1,b+5,b+6,b+2),(b+2,b+6,b+7,b+3)]
    f+=[(0,1,2,3),(n*4,n*4+3,n*4+2,n*4+1)]
    parent([mesh_("h",v,f,"hull"),box("c1",(-3.3,0,2.5),(3.0,2.4,2.1),"tnk",.08),box("c2",(-3.1,0,4.1),(2.0,2.0,1.2),"tnk",.08),box("cr",(-3.1,0,4.8),(2.3,2.3,.12),"hull2",.03),cyl("fu",(-4.2,0,5.2),.42,1.5,"hull",.36),cyl("fb",(-4.2,0,5.7),.43,.35,"hull2",.40),cyl("ma",(2.4,0,3.3),.07,4,"rail")]+[box("w",(-3.1+i*.55,-1.02,4.2),(.34,.03,.42),"glass",.01) for i in(-1,0,1)]+[cyl("ph",(-4.2+i*.8,-1.21,2.6),.17,.04,"glass",rot=(PI/2,0,0),n=20) for i in range(3)]+[box("dk",(1.2+i*1.3,0,1.75),(1.0,1.6,.5),"rop",.04) for i in range(2)],e); return e
SH=ship(-7.0,-12.4); SH.rotation_euler[2]=PI-.12; visible(SH,sp(0,4)+ALL); lk(SH,[(C_[1],(-6.8,-12.4,-1.2)),(4.9,(-7.0,-12.4,-1.10)),(5.8,(-7.2,-12.4,-1.2))]); 
def gull(x,y,z,s,ph,spans,vx=1.2):
    e=empty("gu"); parent([ball("b",(0,0,0),.10,"signw",(.8,2.0,.7),14)],e)
    for k in(-1,1): w=plate("w",[[(0,-.10),(k*.42,-.06),(k*.72,.10),(k*.40,.07),(0,.10)][::k]],.02,"stkw",(k*.05,0,.02),.004); w.parent=e; rk(w,[(spans[0][0]+i*.17,(0,k*(-.55 if (i+ph)%2 else .30),0)) for i in range(int((spans[0][1]-spans[0][0])/.17)+2)])
    e.scale=(s,)*3; a,b=spans[0]; lk(e,[(a,(x,y,z)),(b,(x+vx*(b-a),y+.3,z+.25))],"LINEAR"); e.rotation_euler[2]=-PI/2 if vx>0 else PI/2; visible(e,spans)
gull(-1.6,-8.5,3.6,.8,0,WIDE_,-.9); gull(1.0,-8.0,4.3,.7,1,WIDE_,-1.0); gull(-9,-6,9,1.3,0,ALL,2.5); gull(-4,-3,8.4,1.1,1,ALL,2.5); snd("seagull",4.1,.7); snd("seagull",18.1,.6)
for i,(x,y,z,s) in enumerate(((-17,75,17,3.2),(9,85,24,4.2),(30,70,15,3),(-40,80,26,4))): 
    qq=random.Random(i); e=empty("cl",(x,y,z)); parent([ball("c",(qq.uniform(-1.6,1.6)*s,0,qq.uniform(0,.5)*s),qq.uniform(.5,.9)*s,"cloud",(1.2,1,.8),14) for k in range(9)],e); visible(e,HARB); [setattr(o,"visible_shadow",False) for o in kids(e)]
# 2 up the ladder
LA=80; lx,ly,_=P3(LA,R0+.52,0); lz=math.atan2(-lx,ly)+PI   # looks at the tank
lz=math.atan2(-(0-lx),(0-ly)); z0,z1=.55,1.72; n=6
for i in range(n+1):
    t=C_[2]+(7.08-C_[2])*i/n; z=z0+(z1-z0)*i/n; stance(IN,t,lx,ly,z,lz)
for k,s in(("L",0),("R",1)):
    X=[]; Y=[]
    for i in range(n+1):
        t=C_[2]+(7.08-C_[2])*i/n; z=z0+(z1-z0)*i/n; up=(i+s)%2; hh=P3(LA+(-7 if s==0 else 7)*(1),R0+.18,z+(1.72 if up else 1.42)); X.append((t,hh)); limb(IN,"hip"+k,[(t,((.95 if not up else .35),0,0))]); limb(IN,"kn"+k,[(t,((-1.35 if not up else -.45),0,0))])
    reach(IN,k,X)
look(IN,[(C_[2],(.35,0,0)),(7.05,(.35,0,0))]); [snd("metal_light",C_[2]+.05+i*.21,.6,pitch=.7) for i in range(6)]
# 3 opens the hatch, looks in, the stick goes in and comes out gold
hx,hy=-.22,-.80; hz=-PI/2; T=T1["lid"]
[stance(IN,t,hx,hy,ZR,hz,l,s) for t,l,s in((C_[3],.62,.30),(7.30,.66,.34),(7.72,.35,.20),(8.2,.35,.2),(8.42,.72,.30),(8.66,.70,.30),(8.92,.20,.06),(9.38,.18,.04))]
rk(T,[(0,(-1.95,0,0)),(3.8,(-1.95,0,0)),(C_[1],(0,0,0)),(7.28,(0,0,0)),(7.70,(-2.05,0,0)),(7.80,(-1.9,0,0)),(43.2,(-1.95,0,0))]); snd("latch",7.24,.8); snd("creak",7.32,.7,dur=.4,pitch=1.1); snd("metal_plate_heavy",7.72,.9)
reach(IN,"L",[(C_[3],(HX-.10,HY-.16,ZR+.24)),(7.28,(HX-.10,HY-.16,ZR+.24)),(7.50,(HX-.10,HY+.02,ZR+.62)),(7.72,(HX-.16,HY+.12,ZR+.62)),(8.0,(HX-.3,HY+.1,ZR+.8)),(8.42,(HX-.20,HY+.20,ZR+.22)),(8.7,(HX-.20,HY+.20,ZR+.22)),(8.92,(hx+.18,hy+.28,ZR+.95)),(9.38,(hx+.18,hy+.28,ZR+.95))])
sz=[(C_[3],-.5,.35),(8.10,-.5,.35),(8.36,0,.1),(8.46,0,.02),(8.60,0,-.52),(8.66,0,-.52),(8.92,0,.42),(9.10,0,.40),(9.38,0,.44)]
hp=[]; sk_=[]
for t,a,z in((C_[3],0,ZR+.02),(8.05,0,ZR+.02),(8.30,0,ZR+.30),(8.44,0,ZR+.20),(8.62,0,ZR-.48),(8.70,0,ZR-.48),(8.95,0,ZR+.36),(9.38,0,ZR+.42)):
    xx,yy=(HX-.12,HY-.42) if t<8.1 else ((HX,HY-.01) if t<8.9 else (HX-.13,HY-.03)); sk_.append((t,(xx,yy,z))); hp.append((t,(xx-.03,yy-.03,z+(1.0 if t<8.9 else .98))))
lk(ST,sk_); reach(IN,"R",hp); sk(TIP,[(0,1),(3.8,1),(C_[3],.01),(8.60,.01),(8.64,1),(40,1)]); look(IN,[(C_[3],(-.25,0,0)),(8.3,(-.3,0,0)),(8.70,(-.35,0,0)),(8.95,(-.45,0,-.15)),(9.38,(-.42,0,-.2))]); snd("drip",8.62,.8); snd("splash",8.6,.35); snd("drip",9.15,.9)
for i,t in enumerate((9.0,9.2)): d=ball("dp",(HX,HY-.01,ZR+.3),.022,"oil",(1,1,1.3),12); lk(d,[(t,(HX-.13,HY-.03,ZR+.35)),(t+.18,(HX-.12,HY-.03,ZR+.02))],"QUAD"); visible(d,[(t,t+.18)])
# 4 so what did he miss: cut open, the stick only just reaches the gold
mz=[(C_[4],.62),(9.72,.62),(10.02,-.42),(10.22,-.42),(10.62,.40),(10.78,.42)]
stance(IN,C_[4],IX,IY,ZR,PI+.45); stance(IN,10.78,IX,IY,ZR,PI+.45); lk(ST,[(t,(HX,HY,ZR+z)) for t,z in mz]); reach(IN,"L",[(t,(HX-.04,HY-.03,ZR+z+1.12)) for t,z in mz]); reach(IN,"R",[(C_[4],(-.55,-.85,ZR+.72)),(10.78,(-.55,-.85,ZR+.72))]); look(IN,[(C_[4],(-.35,0,.15)),(10.78,(-.35,0,.15))])
swim(FI,[(C_[4],(-1.0,-1.05,1.25),PI),(9.9,(-.45,-1.10,1.75),PI),(10.25,(.02,-1.10,2.05),PI),(10.5,(.05,-1.10,2.08),PI*.62),(10.78,(.05,-1.10,2.06),PI*.5)],C_[4],C_[5]); snd("drip",10.0,1.0); bubbles(.25,-1.15,1.0,9.5,7,MISS,5); snd("bubbles",9.6,.6)
# 7 under that, just water: down through the tank
swim(FI,[(C_[7],(1.1,-1.0,1.35),0),(16.8,(.35,-1.05,1.22),0),(17.42,(-.55,-1.05,1.05),0)],C_[7],C_[8]); bubbles(-.5,-1.1,.4,16.2,10,DOWN,8); bubbles(.6,-1.0,.3,16.35,8,DOWN,9); snd("bubbles",16.3,.7); snd("swim",16.8,.6)
FJ=fish("FJ"); swim(FJ,[(C_[7],(-1.1,-.7,.75),PI),(17.42,(.5,-.75,.62),PI)],C_[7],C_[8]); FJ.scale=(.7,)*3; visible(FJ,DOWN)
# 9 he will notice at the next one: he points to it
nx,ny=.75,-.75; stance(IN,C_[9],nx,ny,ZR,-PI/2-.5); [stance(IN,t,nx,ny,ZR+z,-PI/2-.5) for t,z in((20.35,0),(20.48,.07),(20.62,0),(21.2,0))]
pt=[(C_[9],(1.05,-1.12,ZR+1.0)),(20.15,(1.05,-1.12,ZR+1.0)),(20.50,(1.22,-1.02,ZR+1.36)),(20.75,(1.22,-1.02,ZR+1.30)),(21.2,(1.22,-1.02,ZR+1.34))]
reach(IN,"R",pt); SK=[(C_[9],1.05,0)]+[(20.15+.35*i/8,1.05-.93*(i/8),1.35*(.5-.5*math.cos(PI*i/8))) for i in range(9)]+[(20.75,.12,1.45),(21.2,.12,1.40)]
def lerp_pt(t): 
    for (a,p),(b,q_) in zip(pt,pt[1:]):
        if a<=t<=b: u=.5-.5*math.cos(PI*(t-a)/(b-a)); return [x+(y-x)*u for x,y in zip(p,q_)]
    return list(pt[-1][1])
hP=[lerp_pt(t) for t,g_,a_ in SK]; lk(ST,[(t,(p[0]-math.sin(a_)*g_,p[1]-.03,p[2]-math.cos(a_)*g_)) for (t,g_,a_),p in zip(SK,hP)]); rk(ST,[(0,(0,0,0))]+[(t,(0,a_,0)) for t,g_,a_ in SK]+[(40.0,(0,0,0))]); reach(IN,"L",[(C_[9],(.95,-.45,ZR+.80)),(21.2,(.95,-.45,ZR+.80))])
look(IN,[(C_[9],(0,0,-.9)),(20.2,(0,0,-.9)),(20.45,(-.05,0,.05)),(20.9,(-.05,0,.05)),(21.1,(-.05,0,-.5))]); snd("cloth",20.3,.6); snd("step_stone",20.62,.6)
# 19 the last picture = the first one, with a longer stick
stance(IN,C_[19],IX,IY,ZR,PI+.30); [stance(IN,t,IX,IY,ZR+z,PI+.30,l) for t,z,l in((41.2,0,0),(41.62,0,.10),(42.02,0,.22),(42.12,.09,.05),(42.26,0,0),(42.95,0,0))]
lz_=[(C_[19],2.44),(41.18,2.40),(41.50,1.72),(41.62,1.72),(41.98,.42),(42.08,.50),(42.95,.44)]; lk(SL,[(t,(HX,HY,z)) for t,z in lz_])
hL=[(C_[19],1.25),(41.18,1.20),(41.50,.62),(41.62,1.15),(41.98,.60),(42.1,.75),(42.95,.72)]; reach(IN,"L",[(t,(HX-.04,HY-.03,ZR+z)) for t,z in hL]); reach(IN,"R",[(t,(HX-.05,HY-.05,ZR+z+.22)) for t,z in hL[:4]]+[(41.98,(HX-.05,HY-.05,ZR+.82)),(42.18,(-.52,-.90,ZR+1.22)),(42.95,(-.50,-.90,ZR+1.18))])
look(IN,[(C_[19],(-.1,0,.1)),(41.3,(-.3,0,.2)),(42.0,(-.45,0,.25)),(42.2,(-.25,0,.05)),(42.95,(-.4,0,.2))])
swim(FI,[(C_[19],(-.9,-1.05,1.55),PI),(41.5,(-.45,-1.08,1.50),PI),(41.95,(-.12,-1.10,1.35),PI),(42.2,(-.20,-1.10,1.45),PI*.75),(42.95,(-.18,-1.12,1.52),PI*.5)],C_[19],END+.2); bubbles(HX,-1.1,.6,41.8,10,LAST,12); snd("splash",41.22,.8); snd("wood",41.98,1.2,pitch=.8); snd("bubbles",42.05,.8)
show(IN,IS,smile=HOOK+WIDE_+CLIMB+[(7.12,8.85)]+MISS+NEXT+[(C_[19],41.98)],open=[(8.85,9.42),(41.98,43.4)])
light("SUN","sun",(-5,-7,7.5),(0,0,0),3.6,(1,.94,.84),HARB,angle=.12)
visible(CB,WIDE_); visible(ST,HOOK+sp(3,4)+NEXT)
LNJ=empty("LNJ",(-.9,-7.4,3.35)); L138=empty("L138",(0,18,6.0))

# ========== KITCHEN (four times life size) ==========
K=KX; box("kc",(K,.3,-.12),(12,4.4,.24),"honL",.03); box("kf",(K,-1.95,-1.6),(12,.1,2.8),"tilw",.02); boxes("kt",[(K-5+i*.62,2.45,.31+j*.62,.60,.06,.60,(i+j)%2) for i in range(17) for j in range(3)],["tilw","bowl"],.015); box("kw",(K,2.62,5),(14,.1,10),"wmo",0)
boxes("kwf",[(K+.9+s*1.45,2.42,3.9,.20,.30,3.4,0) for s in(-1,1)]+[(K+.9,2.40,3.9+s*1.65,3.3,.34,.22,0) for s in(-1,1)]+[(K+.9,2.45,3.9,.09,.1,3.2,0),(K+.9,2.45,4.0,2.8,.1,.09,0)],["wht"],.02); box("ks",(K+.9,2.52,3.9),(2.8,.02,3.2),"skyw",0); plate("kh",[[(-1.4,-1.6),(1.4,-1.6),(1.4,-.55),(.7,-.2),(0,-.5),(-.8,-.05),(-1.4,-.4)]],.02,"hil",(K+.9,2.50,3.9),.002,rot=(PI/2,0,0))
for s in(-1,1): boxes("ku",[(K+.9+s*(1.15-i*.12),2.22-.05*(i%2),4.2,.13,.08,3.1,0) for i in range(5)],["wrd"],.03)
box("ksh",(K-1.9,2.25,3.1),(1.9,.6,.10),"honL",.02); [lathe("kj",[(.16,0),(.20,.03),(.20,.42),(.14,.50),(.15,.54),(.15,.62),(.01,.63)],m,(K-2.55+i*.45,2.2,3.15),n=22) for i,m in enumerate(("sred","ochr","sblu","visg"))]
lathe("kb",[(.25,0),(.35,.03),(.75,.42),(.80,.52),(.76,.52),(.66,.36),(.05,.10)],"bowl",(K+1.55,1.10,0),n=40); q=random.Random(4)
for i in range(26): a=q.uniform(0,6.3); r=q.uniform(0,.6); ball("kl",(K+1.55+r*math.cos(a),1.10+r*math.sin(a),.48+q.uniform(0,.22)*(1-r)),q.uniform(.14,.22),("lett","lett2","lett2","tom")[i%4 if i%3 else 1],(1,1,.45) if i%4!=3 else (.8,.8,.8),12)
for x,y,r,m in((-1.15,.75,.26,"tom"),(-.85,1.25,.27,"tom"),(-1.65,1.15,.25,"lem"),(-1.35,.35,.22,"lem")): ball("kv",(K+x,y,r*.92),r,m,(1.0 if m=="tom" else 1.25,1,.92),24)
RG,HG,WG=.50,1.62,1.12
lathe("gl",[(RG-.06,0),(RG-.04,.02),(RG+.02,HG)],"glas",(K,0,0),n=56); lathe("gb",[(RG-.08,.0),(RG-.055,.01),(RG-.05,.10),(.01,.10)],"glae",(K,0,0),n=48); v=[];f=[]; tube(v,f,[((RG+.02)*math.cos(a),(RG+.02)*math.sin(a),HG) for a in[2*PI*i/60 for i in range(61)]],.018,8); parent([mesh_("gr",v,f,"glae")],empty("gre",(K,0,0)))
gw=lathe("gw",[(RG-.075,.10),(RG-.035,WG-.01),(RG-.05,WG),(.01,WG)],"wat4",(K,0,0),n=56)
for n_ in[o for o in S.objects if o.location.x==K and o.name.startswith(("gl","gw"))]: n_.visible_shadow=False
OL=lathe("ol",[(.01,0),(RG-.052,0),(RG-.045,.02),(RG-.043,.98),(RG-.05,1),(.01,1)],"oil",(K,0,WG-.01),n=56); keys(OL,"scale",[(10.8,(1,1,.001)),(12.7,(1,1,.001)),(13.5,(.985,.985,.04)),(14.9,(1,1,.17)),(17,(1,1,.17))]); visible(OL,[(12.72,C_[7])]); rk(OL,[(13.4,(0,0,0))]+[(13.6+i*.21,(.05*(-1)**i*(1-i/14),.045*(-1)**(i//2)*(1-i/14),0)) for i in range(12)]); LO=empty("LO",(K+.62,0,WG+.10)); LW=empty("LW",(K+.62,0,.62))
BO=empty("BO",(K,0,0)); parent([lathe("b1",[(.085,0),(.10,-.02),(.10,-.12),(.085,-.14),(.085,-.42),(.13,-.55),(.27,-.80),(.29,-.95),(.29,-1.85),(.25,-1.92),(.01,-1.92)],"glas",n=36),lathe("b2",[(.07,-.10),(.07,-.43),(.115,-.56),(.25,-.81),(.27,-.96),(.27,-1.83),(.23,-1.89),(.01,-1.89)],"oil",n=36),lathe("b3",[(.292,-1.05),(.297,-1.06),(.297,-1.62),(.292,-1.63)],"pap2",n=36),plate("b4",[drop(.17)],.012,"oild",(0,-.300,-1.33),.003,rot=(PI/2,0,0))],BO)
HK=hand("HK","forg",1.6); HK.scale=(3.4,)*3; HK.parent=BO; HK.location=(.0,-.30,-.95); HK.rotation_euler=(PI/2,PI/2-.10,-.12)
TP,TE=11.92,13.02; lk(BO,[(C_[5],(K+1.35,-.05,2.75)),(11.35,(K+.75,-.05,2.55)),(11.85,(K+.16,0,2.02)),(TE,(K+.16,0,2.0)),(13.28,(K+.35,0,2.3))]); rk(BO,[(C_[5],(0,-1.30,0)),(11.35,(0,-1.40,0)),(11.88,(0,-1.78,0)),(TE-.1,(0,-1.85,0)),(13.28,(0,-1.35,0))]); visible(BO,KIT1)
SR=lathe("sr",[(.050,0),(.034,-.25),(.028,-.6),(.030,-.90)],"oil",(K+.15,0,2.0),n=16); keys(SR,"scale",[(TP,(1,1,.01)),(TP+.12,(1,1,1)),(TE,(1,1,1)),(TE+.02,(1,1,1)),(TE+.10,(.05,.05,1))]); visible(SR,[(TP,TE+.10)]); snd("pour",TP+.10,1.1,dur=.95); snd("bubbles",12.3,.6)
q=random.Random(11)
for i in range(20):
    r=q.uniform(.055,.115); t=TP+.14+(i if i<17 else i-7)*.065; o=ball("bl",(0,0,0),r,"oil",(1,1,.92),18); x,y=q.uniform(-.24,.24),q.uniform(-.26,.12); zd=q.uniform(.26,.72); tu=t+q.uniform(.5,.75); te=max(tu+q.uniform(1.0,1.5),13.62+i*.05) if i<17 else 15.1+(i-17)*.36; tm=(tu+te)/2
    lk(o,[(t,(K+.13,0,WG-.02)),(t+.16,(K+.13+x*.4,y*.4,zd+.22)),(tu,(K+x,y,zd)),(tm,(K+x*1.1,y,(zd+WG)/2)),(te,(K+x*1.2,y*1.1,WG-.03)),(te+.3,(K+x*1.2,y*1.1,WG+.05))]); sk(o,[(t,(.6,.6,1.2)),(t+.16,(.8,.8,1.2)),(tu,(1.08,1.08,.9)),(tm,(.95,.95,1.08)),(te,(1.1,1.1,.8)),(te+.3,(1.0,1.0,.55))]); visible(o,[(t,C_[7])])
snd("drip",13.45,.6); snd("drip",13.9,.5); snd("bubbles",13.6,.5)
light("AREA","k1",(K-3.2,-4.2,5.2),(K,0,.9),390,(1,.92,.80),KIT,shape="DISK",size=2.2); light("AREA","k2",(K+3.8,-3.2,3.2),(K,.2,.9),120,(.80,.90,1),KIT,shape="DISK",size=3); light("AREA","k3",(K+.2,1.9,3.2),(K,0,.7),80,(.85,.95,1),KIT,shape="DISK",size=1.6)

# ========== PIPES UNDER THE GROUND ==========
P=PX; TY,FY=1.35,-1.15; XA,XB=P-4.1,P+4.1; TA=tank_cut("TA",XA,TY,ladd=False); TB=tank_cut("TB",XB,TY,ladd=False)
boxes("pg",[(P-14+i*1.0,FY+.60+j*1.2,-.07,.985,1.185,.14,(i+j)%2) for i in range(29) for j in range(7)],["conc0","conc1"],.01); box("pg2",(P,30,-.12),(120,46,.2),"quay",0); box("pe",(P,3.35,-2.7),(34,9,5.1),"earth",.0); box("pe1",(P,FY+.012+4.4,-.27),(34,8.8,.26),"gravel",0)
q=random.Random(5)
for i in range(110): x=P+q.uniform(-9,9); z=q.uniform(-4.2,-.45); ball("ps",(x,FY+.02,z),q.uniform(.05,.15),"peb%d"%(i%3),(1.2,.6,.8),10)
for i in range(10):
    for j in range(3): o=inst("tk",TL,(P+(i-4.5)*5+1.2,8.5+j*5.4,0),0); visible(o,PIT)
YP=FY-.24; RP=.17
MAIN=[(XA+1.55,TY-.7,2.55),(XA+2.05,FY+.15,2.55),(XA+2.05,YP,2.45),(XA+2.05,YP,-.62),(P-1.0,YP,-.62),(P-1.0,YP,-1.45),(P-.05,YP,-1.45),(P-.05,YP,-.62),(P+.95,YP,-.62),(P+.95,YP,-1.45),(P+1.55,YP,-1.45),(P+1.55,YP,-.62),(XB-2.05,YP,-.62),(XB-2.05,YP,2.45),(XB-2.05,FY+.15,2.55),(XB-1.50,TY-.7,2.55),(XB-1.05,TY-.95,2.55)]
def rounded(P_,r=.24,n=6):
    o=[Vector(P_[0])]
    for a,b,c in zip(P_,P_[1:],P_[2:]):
        a,b,c=map(Vector,(a,b,c)); u=(a-b).normalized(); w=(c-b).normalized(); rr=min(r,(a-b).length*.45,(c-b).length*.45); p,s=b+u*rr,b+w*rr
        o+=[(1-t)**2*p+2*t*(1-t)*b+t*t*s for t in[i/n for i in range(n+1)]]
    return o+[Vector(P_[-1])]
MP=rounded(MAIN); CL=[0]
for a,b in zip(MP,MP[1:]): CL.append(CL[-1]+(b-a).length)
LT=CL[-1]
def at(s):
    s=min(max(s,0),LT-1e-4); i=next(i for i in range(len(CL)-1) if s<CL[i+1]); return MP[i].lerp(MP[i+1],(s-CL[i])/(CL[i+1]-CL[i])),(MP[i+1]-MP[i]).normalized()
def pipe(name,L,m,r=RP): v=[];f=[]; tube(v,f,L,r,18); f=f[:-2]; return mesh_(name,v,f,m)
pipe("mp",MP,"glas"); 
def flange(p,d): o=cyl("fg",tuple(p),RP+.05,.06,"rail",n=24); o.rotation_euler=Vector(d).to_track_quat("Z","Y").to_euler(); return o
for s in[i*LT/19 for i in range(1,19)]: flange(*at(s))
for i,L in enumerate(([(P-6,YP+.12,-1.95),(P-2.4,YP+.12,-1.95),(P-2.4,YP+.12,-1.15),(P-1.6,YP+.12,-1.15),(P-1.6,YP+.12,-2.3),(P+.45,YP+.12,-2.3),(P+.45,YP+.12,-1.05),(P+2.3,YP+.12,-1.05),(P+2.3,YP+.12,-2.0),(P+6,YP+.12,-2.0)],[(P-6,YP+.14,-2.75),(P-.5,YP+.14,-2.75),(P-.5,YP+.14,-1.95),(P+1.3,YP+.14,-1.95),(P+1.3,YP+.14,-2.75),(P+6,YP+.14,-2.75)])): pipe("dp%d"%i,rounded(L),("pipeb","tnkb")[i],.12)
WH=empty("WH",(P-1.9,YP-.10,-1.55)); parent([curve("w",[(.24*math.cos(a),0,.24*math.sin(a)) for a in[2*PI*i/28 for i in range(28)]],.03,"stk",True),box("w1",(0,0,0),(.46,.03,.04),"stk",.01),box("w2",(0,0,0),(.04,.03,.46),"stk",.01)],WH); 
# the oil runs: a gold thread whose end has eyes
cu=bpy.data.curves.new("go","CURVE"); cu.dimensions="3D"; cu.bevel_depth=RP-.035; cu.bevel_resolution=4; s_=cu.splines.new("POLY"); s_.points.add(len(MP)-1)
for p,k in zip(s_.points,MP): p.co=(*k,1)
s_.use_smooth=True; GO=bpy.data.objects.new("go",cu); C.objects.link(GO); cu.materials.append(M["oil"]); cu.bevel_factor_mapping_end="SPLINE"
sA=next(CL[i] for i in range(len(MP)) if MP[i].z<-.5); sM=next(CL[i] for i in range(len(MP)) if MP[i].x>P-1.02); sB=next(CL[i] for i in range(len(MP)) if MP[i].x>XB-2.06)
RUN=[(C_[10],.15),(21.70,.9),(22.35,sA+.1),(C_[11],sM-.25),(23.35,sM+.35),(24.9,sB-1.3),(C_[12],sB+.5),(25.42,LT-.35),(25.5,LT)]
def pos_s(t): 
    for (a,x),(b,y) in zip(RUN,RUN[1:]):
        if a<=t<=b: return x+(y-x)*(t-a)/(b-a)
    return LT if t>25 else 0
GH=empty("GH"); parent([ball("gh",(0,0,0),RP-.030,"oil",(1,1,1),20)]+[ball("ge",(s*.062,-.115,.055),.062,"signw",(1,.7,1.1),16) for s in(-1,1)]+[ball("gp",(s*.062+.018,-.158,.060),.030,"ink",(1,.6,1.1),12) for s in(-1,1)]+[ball("gm",(.0,-.135,-.050),.030,"mouth",(1.2,.5,.6),12)],GH)
for f_ in range(fr(C_[10]),fr(25.55)+1):
    t=(f_-1)/FPS; s=pos_s(t); p,d=at(s); cu.bevel_factor_end=max(.001,(s-.03)/LT); cu.keyframe_insert("bevel_factor_end",frame=f_); GH.location=p; GH.rotation_euler=(0,.18*math.sin(t*13),0); GH.keyframe_insert("location",frame=f_); GH.keyframe_insert("rotation_euler",frame=f_)
for i_ in(cu,GH): lin(i_)
visible(GO,PIT); visible(GH,[(C_[10],25.50)])
keys(TA["oil"],"scale",[(C_[10],(1,1,1)),(24.0,(1,1,.25))]); keys(TB["oil"],"scale",[(C_[10],(.02,.02,.1)),(25.36,(.02,.02,.1)),(25.60,(.55,.55,.35)),(26.05,(1,1,1)),(27,(1,1,1))]); keys(TB["oil"],"location",[(25.36,(-1.0,-.75,ZW)),(26.05,(0,0,ZW)),(27,(0,0,ZW))]); visible(TB["oil"],[(25.38,C_[13])])
EY=empty("EY",(XB+.05,TY-R0+.10,ZO)); parent([ball("e1",(s*.16,0,-.10),.14,"signw",(1,.8,1.15),20) for s in(-1,1)]+[ball("e2",(s*.16,-.095,-.085),.066,"ink",(1,.5,1.1),14) for s in(-1,1)]+[ball("e3",(0,-.02,-.215),.045,"mouth",(1,.8,1),12)],EY); ex=XB-.45; lk(EY,[(26.0,(ex,TY-1.30,ZO)),(26.05,(ex,TY-1.30,ZO)),(26.22,(ex,TY-1.66,ZO+.03)),(26.30,(ex,TY-1.61,ZO+.0)),(26.45,(ex,TY-1.61,ZO)),(26.55,(ex,TY-1.61,ZO+.03)),(26.66,(ex,TY-1.61,ZO))]); rk(EY,[(26.25,(0,0,0)),(26.42,(0,0,-.55)),(26.66,(0,0,-.55))]); visible(EY,[(26.02,C_[13])])
IP=person("IP","wine","navyc",hat="fedora",hm="ochr",tie="sblu",glasses=True,length=.72,mus=True); IYP=FY+.42
walk(IP,C_[10],C_[11]-.05,(P-1.55,IYP),(P-.35,IYP),step="step_stone",vol=.8); walk(IP,C_[11],C_[12]-.05,(P-.95,IYP),(P+.15,IYP),step="step_stone",vol=.4); walk(IP,C_[12],26.35,(XB-3.6,IYP),(XB-2.72,IYP),stop=True,step="step_stone",vol=.7,seen=(25.6,26.7)); limb(IP,"head",[(C_[12],(0,0,0)),(26.3,(0,0,0)),(26.5,(.45,0,-.1)),(26.68,(.45,0,-.1))]); show(IP,PIT)
snd("pour",22.0,.9,dur=.9); snd("bubbles",23.0,.8); snd("pour",23.05,1.0,dur=1.9); snd("water_pour",25.36,.9,dur=.7)
for x,n_ in((XA,"a"),(XB,"b")): light("POINT","pw"+n_,(x,TY-.75,1.5),(0,0,0),34,(.55,.8,1),PIT,shadow_soft_size=.5)
light("AREA","pe",(P,-5.5,-.8),(P,0,-1.2),170,(1,.93,.84),PIT,shape="RECTANGLE",size=9,size_y=1.2); light("SUN","psun",(-5,-7,7.5),(0,0,0),3.4,(1,.94,.84),PIT,angle=.12)
FP=fish("FP"); swim(FP,[(C_[12],(XB+1.0,TY-1.0,1.35),0),(26.0,(XB+.3,TY-1.05,1.30),0),(26.66,(XB-.2,TY-1.05,1.45),0)],C_[12],C_[13]); visible(FP,PIT3)

# ========== OFFICE ==========
def roomB(x,wall,panel,win=None,yb=2.3,w=7.0):
    boxes("rf",[(x-w/2+i*.30,0,-.03,.292,6.4,.06,0) for i in range(int(w/.30)+1)],["flw"],.005); L=[(x,yb+.1,2.4,w,.2,5.2,0)]
    if win: a,b,c,d=win; L=[((x-w/2+x+a)/2,yb+.1,2.4,a+w/2,.2,5.2,0),((x+b+x+w/2)/2,yb+.1,2.4,w/2-b,.2,5.2,0),(x+(a+b)/2,yb+.1,c/2,b-a,.2,c,0),(x+(a+b)/2,yb+.1,(d+5)/2,b-a,.2,5-d,0)]
    boxes("rw",L,[wall],0); boxes("rp",[(x-w/2+.32+i*.64,yb-.02,.50,.60,.05,.92,0) for i in range(int(w/.64))]+[(x,yb-.04,1.00,w,.11,.07,0),(x,yb-.03,.06,w,.09,.12,0)],[panel],.010)
    if win: boxes("rwf",[(x+q_,yb-.03,(c+d)/2,.11,.16,d-c+.2,0) for q_ in(a,b)]+[(x+(a+b)/2,yb-.03,q_,b-a+.2,.18,.11,0) for q_ in(c,d)]+[(x+(a+b)/2,yb+.05,(c+d)/2,.04,.04,d-c,0),(x+(a+b)/2,yb+.05,(c+d)/2,b-a,.04,.04,0)],["wht"],.008)
O=OX; roomB(O,"wbl","dkw",(-1.05,1.05,1.12,2.72)); box("og",(O,20,-1.6),(60,34,.1),"quay",0)
for i in range(6):
    for j in range(3): o=inst("tk",TL,(O+(i-2.5)*4.6+.8*j,10+j*6,-.75),0); visible(o,WHY)
box("od",(O,.10,.86),(2.7,.95,.08),"dkw",.02); box("od2",(O,.10,.42),(2.4,.75,.82),"dkv",.02); lathe("ob",[(.06,0),(.09,.01),(.20,.12),(.215,.15),(.20,.15),(.17,.10),(.01,.03)],"bowl",(O-.36,-.06,.90),n=36); q=random.Random(6)
for i in range(22): a=q.uniform(0,6.3); r=q.uniform(0,.16); ball("ol",(O-.36+r*math.cos(a),-.06+r*math.sin(a),1.035+q.uniform(0,.05)*(1-r)),q.uniform(.035,.055),("lett","lett2","lett2","tom")[i%4],(1,1,.5) if i%4!=3 else (.8,.8,.8),10)
boxes("opp",[(O+.95,.20,.905+i*.012,.30+.01*(i%2),.40,.010,0) for i in range(9)],["papr"],.001); lampc("olm",O+.0,.9,2.95,WHY,18)
BS=person("BS","forg","forg",hat=None,hair="hair",tie="sred",mus=True); show(BS,WHY+BANK,smile=[(C_[13],27.5)]+BANK,frown=[(27.5,28.3)],open=[(28.3,C_[14])]); BY=.86
stance(BS,C_[13],O+.10,BY,0,PI); [stance(BS,t,O+.10,BY,z,PI) for t,z in((27.60,0),(27.75,.03),(28.0,0),(29.0,0))]
bk=[(C_[13],(O+.40,.36,1.13)),(26.95,(O+.40,.36,1.13)),(27.35,(O+.34,.34,1.46)),(27.65,(O+.34,.34,1.44)),(28.05,(O+.44,.36,1.38)),(28.7,(O+.42,.36,1.42)),(29.0,(O+.44,.36,1.40))]
reach(BS,"L",[(t,(x+.04,y,z)) for t,(x,y,z) in bk]); reach(BS,"R",[(C_[13],(O-.18,.40,1.02)),(27.60,(O-.18,.40,1.02)),(28.0,(O-.42,.42,1.42)),(28.7,(O-.42,.42,1.38)),(29.0,(O-.42,.42,1.40))]); look(BS,[(C_[13],(-.15,0,-.3)),(27.2,(-.1,0,-.25)),(27.7,(0,0,-.1)),(28.1,(0,.22,.05)),(28.6,(0,.18,.1)),(29.0,(0,.22,.05))])
OB=empty("OB"); parent([lathe("b1",[(.034,.33),(.034,.30),(.030,.29),(.030,.20),(.075,.12),(.078,-.10),(.07,-.13),(.01,-.13)],"glas",n=28),lathe("b2",[(.001,.24),(.025,.24),(.026,.19),(.069,.115),(.072,-.095),(.065,-.12),(.01,-.12)],"oil",n=28),cyl("b3",(0,0,.345),.028,.05,"cork",n=18),lathe("b4",[(.079,-.07),(.081,-.065),(.081,.06),(.079,.065)],"pap2",n=28),plate("b5",[drop(.042)],.006,"oild",(0,-.083,-.0),.001,rot=(PI/2,0,0))],OB)
for o in kids(OB):
    if o.name.startswith("b1"): o.visible_shadow=False
lk(OB,[(t,(x,y-.09,z)) for t,(x,y,z) in bk]); rk(OB,[(C_[13],(0,0,0)),(27.35,(0,.10,0)),(27.7,(0,-.10,0)),(28.05,(0,.22,0)),(29.0,(0,.15,0))]); visible(OB,WHY); snd("glass",26.98,.7); snd("cloth",27.8,.5)
inlight("oi",O,WHY,125,(1,.84,.62),50,(.66,.80,1)); light("SUN","osun",(-4,-6,8),(0,0,0),2.6,(1,.92,.8),WHY,angle=.2)

# ========== BANK: a picture of a tank goes over, gold comes back ==========
B=BX; roomB(B,"wgr","dkw",None); visible(box("bc",(B,.32,1.0),(.84,1.6,.10),"dkw",.02),LOAN); visible(boxes("bc2",[(B,.32,.47,.64,1.4,.94,0)]+[(B-.17+.34*i,-.40,.48,.28,.05,.74,0) for i in range(2)],["dkv"],.015),LOAN); visible(box("be",(B,-.05,1.0),(2.7,.95,.10),"dkw",.02),MILL); visible(boxes("be2",[(B,-.05,.47,2.5,.75,.94,0)]+[(B-.9+.6*i,-.45,.48,.50,.05,.74,0) for i in range(4)],["dkv"],.015),MILL)
boxes("bs",[(B+x,2.18,1.85,.50,.12,.98,0) for x in(-2.0,-1.1,1.1,2.0)],["dkw"],.02); [boxes("bsd",[(B+x,2.10,1.55+k*.30,.40,.03,.24,0) for k in range(3)],["hon"],.01) for x in(-2.0,-1.1,1.1,2.0)]; lathe("bcl",[(.30,0),(.30,.05),(.27,.06),(.27,.04),(.01,.04)],"brass",(B,2.2,2.25),n=40,rot=(PI/2,0,0)); cyl("bcf",(B,2.16,2.25),.27,.02,"pap2",rot=(PI/2,0,0)); box("bh1",(B+.0,2.13,2.33),(.02,.02,.17),"ink",.004); box("bh2",(B+.055,2.13,2.27),(.12,.02,.02),"ink",.004,rot=(0,-.4,0)); lampc("blm",B,.8,2.75,BANK,30)
BN=person("BN","pin","pin",hat=None,hair="hair2",tie="ochr",glasses=True); show(BN,BANK,smile=LOAN,open=MILL)
def gbundle(): e=empty("gb"); parent([box("b",(0,0,0),(.21,.10,.048),"gbill",.005),box("b2",(0,0,0),(.05,.103,.052),"pap2",.003),box("b3",(-.066,0,.0245),(.034,.05,.002),"gbilld",0),box("b4",(.066,0,.0245),(.034,.05,.002),"gbilld",0)],e); return bake("GB",e)
GB=gbundle()
stance(BS,C_[14],B-.76,.32,0,-PI/2); stance(BS,30.70,B-.76,.32,0,-PI/2,.06); stance(BN,C_[14],B+.76,.32,0,PI/2); stance(BN,30.70,B+.76,.32,0,PI/2,.06)
SHT=empty("SHT"); parent([box("s",(0,0,0),(.42,.32,.008),"pap2",.002),plate("s1",[[(-.10,-.09),(.10,-.09),(.10,.07),(.06,.095),(-.06,.095),(-.10,.07)]],.006,"tnkb",(0,0,.006),.001),plate("s2",[drop(.045)],.006,"oil",(0,-.005,.011),.001)],SHT); SHT.rotation_euler=(.0,0,0); pz=1.056
sh=[(C_[14],(B-.18,.14,pz)),(29.25,(B-.18,.14,pz)),(29.75,(B+.16,.14,pz)),(30.7,(B+.16,.14,pz))]; lk(SHT,sh); visible(SHT,LOAN); snd("card_slide",29.28,1.0)
reach(BS,"R",[(t,(p[0]-.20,p[1]+.02,pz+.055)) for t,p in sh[:3]]+[(30.05,(B-.36,.16,pz+.06)),(30.7,(B-.36,.16,pz+.06))])
gs=[(C_[14],(B+.22,.56,pz)),(29.80,(B+.22,.56,pz)),(30.35,(B-.18,.56,pz)),(30.7,(B-.18,.56,pz))]; GS=empty("GS"); 
for i in range(4):
    for j in range(2): o=inst("g",GB,((j-.5)*.0,(j-.5)*.115,.028+i*.053),.03*(i%2)); o.parent=GS
lk(GS,gs); visible(GS,LOAN); reach(BN,"R",[(t,(p[0]+.17,p[1]-.02,pz+.12)) for t,p in gs]); reach(BN,"L",[(C_[14],(B+.38,.12,pz+.06)),(29.8,(B+.34,.12,pz+.06)),(30.7,(B+.34,.12,pz+.06))]); reach(BS,"L",[(C_[14],(B-.38,.58,pz+.06)),(30.2,(B-.38,.58,pz+.08)),(30.5,(B-.34,.58,pz+.10)),(30.7,(B-.34,.58,pz+.10))]); snd("paper_money",29.85,1.1); snd("card_slide",29.9,.6)
look(BS,[(C_[14],(-.2,0,.1)),(29.9,(-.2,0,.1)),(30.4,(-.28,0,.25)),(30.7,(-.28,0,.25))]); look(BN,[(C_[14],(-.1,0,-.1)),(29.6,(-.28,0,-.2)),(30.7,(-.2,0,-.2))])
# 15 more than 150 million: it rains gold until only his head looks out
stance(BS,C_[15],B-.05,.72,0,PI); [stance(BS,30.8+i*.32,B-.05,.72,(.05 if i%2 else 0),PI) for i in range(1,8)]; reach(BS,"L",[(C_[15]+i*.32,(B+.52,.52,1.62+(.14 if i%2 else 0))) for i in range(8)]); reach(BS,"R",[(C_[15]+i*.32,(B-.62,.52,1.76-(.14 if i%2 else 0))) for i in range(8)]); look(BS,[(C_[15],(.2,0,0)),(31.6,(.25,.1,0)),(32.4,(.0,-.1,0)),(33.1,(.05,0,0))])
stance(BN,C_[15],B+1.05,.95,0,PI*.80); stance(BN,33.1,B+1.05,.95,0,PI*.80); reach(BN,"L",[(C_[15],(B+1.25,.60,1.05)),(33.1,(B+1.25,.60,1.05))]); reach(BN,"R",[(C_[15],(B+.78,.62,1.2)),(33.1,(B+.78,.62,1.2))]); look(BN,[(C_[15],(-.05,0,.3)),(33.1,(-.1,0,.5))])
ZC=1.05; q=random.Random(8); SPOT=[]
for lv in range(8):
    nx=8-lv; ny=5-lv//2-(lv>5)
    for i in range(nx):
        for j in range(ny): SPOT.append((lv,((i-(nx-1)/2)*.275+q.uniform(-.015,.015),-.10+(j-(ny-1)/2)*.143+q.uniform(-.01,.01),ZC+.032+lv*.066)))
SPOT.sort(key=lambda s:s[0]+q.uniform(0,.9)); n=len(SPOT); T0,T1_=30.80,32.75
for i,(lv,p) in enumerate(SPOT):
    o=inst("gm",GB,(B+p[0],p[1],p[2]),q.uniform(-.12,.12),1.24); te=T0+(T1_-T0)*(i/n)**.85
    if i<26: visible(o,MILL); continue
    lk(o,[(te-.34,(B+p[0]*1.25,p[1],p[2]+2.6)),(te,(B+p[0],p[1],p[2]))],"QUAD"); 
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.easing="EASE_IN"
    rk(o,[(te-.34,(q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1))),(te,(0,0,q.uniform(-.12,.12)))]); visible(o,[(max(C_[15],te-.34),C_[16])])
    if i%9==0: snd("paper_money",te,.8)
[snd("thud_soft",t,.7) for t in(31.0,31.5,32.0,32.5,32.78)]
inlight("bi",B,BANK,130,(1,.86,.64),55,(.66,.80,1)); L150=empty("L150",(B,.5,2.42))

# ========== TABLE: the clue ==========
D=DX; box("dt",(D,1,-.10),(14,12,.2),"plk",0); boxes("dtb",[(D-6+i*.9,1,.004,.885,12,.02,0) for i in range(14)],["dkw"],.008)
def drum():
    e=empty("dr"); parent([lathe("d",[(.150,0),(.165,.01),(.168,.05),(.160,.06),(.160,.19),(.168,.20),(.168,.23),(.160,.24),(.160,.37),(.168,.38),(.165,.42),(.150,.43),(.148,.415),(.01,.415)],"oil",n=24),cyl("b",(.07,0,.425),.025,.02,"tin_",n=12,bev=0)],e); return bake("DRM",e)
DRM=drum(); py=1.15
PS=empty("PS",(D,py,.02)); parent([box("p",(0,0,0),(2.5,2.0,.02),"pap2",.004),text3d("pt","OIL",(-.70,.55,.012),.34,"inkg",.003,rot=(0,0,0)),plate("pd",[drop(.15)],.006,"oild",(-.05,.68,.014),.001)]+[boxes("pl",[(-.1+.0*i,.28-i*.18,.012,1.9 if i%3 else 1.5,.035,.004,0) for i in range(7)],["inkg"],0)],PS); PDR=next(o for o in kids(PS) if o.name.startswith('pd')); sk(PDR,[(C_[16],1),(34.00,1),(34.10,.01),(34.90,.01),(C_[17],1),(38.8,1)])
# 16 the magnifying glass finds it
MG=empty("MG"); v=[];f=[]; tube(v,f,[(.42*math.cos(a),.42*math.sin(a),0) for a in[2*PI*i/60 for i in range(61)]],.045,12); parent([mesh_("mr",v,f,"brass"),cyl("ml",(0,0,0),.40,.015,"lens",n=56),cyl("mh",(.80,-.30,0),.055,.80,"dkv",rot=(PI/2,0,PI/2-.36),n=20)],MG); GD=plate("gd",[drop(.24)],.02,"oil",(0,0,-.02),.004); GD.parent=MG; sk(GD,[(C_[16],.02),(34.02,.02),(34.30,1.12),(34.42,1.0),(34.9,1.0)]); visible(MG,CLUE); 
HM=hand("HM","forg" if False else "gry",1.4); HM.scale=(2.6,)*3; HM.parent=MG; HM.location=(1.02,-.40,.0); HM.rotation_euler=(0,0,-.36)
lk(MG,[(C_[16],(D+1.0,py-1.15,.42)),(33.6,(D+.45,py-.35,.36)),(33.95,(D+.25,py+.25,.34)),(34.25,(D-.05,py+.46,.32)),(34.9,(D-.06,py+.49,.32))]); visible(MG,CLUE); snd("card_slide",33.3,.7); snd("paper",33.9,.5)
# 17 on paper: a pile of barrels, higher than that of the whole country
mp=flatmap("US",(D,-1.02,.02),"usa",3.5,2.2); mp.rise("USA",36.50,.35,.10,"mapC"); mp.done(PAPER)
def pile(x,y,z0,nx,ny,nl,t0,t1,dz=None,name="co"):
    N=nx*ny*nl; k=0
    for l in range(nl):
        for j in range(ny):
            for i in range(nx):
                o=inst(name,DRM,(x+(i-(nx-1)/2)*.345,y+(j-(ny-1)/2)*.345,z0+l*.432),R.uniform(0,6)); te=t0+(t1-t0)*k/N; b=tuple(o.location)
                K=[(te-.30,(b[0],b[1],b[2]+3.0)),(te,b)] if dz is None else [(C_[17],b),(dz[0],b),(dz[1],(b[0],b[1],b[2]+dz[2]))]
                lk(o,K,"QUAD" if dz is None else "SINE")
                if dz is None:
                    for fc in fcurves(o):
                        for q_ in fc.keyframe_points: q_.easing="EASE_IN"
                visible(o,[(max(C_[17],te-.30),C_[18])] if dz is None else PAPER)
                if dz is None and k%4==0: snd("tin",te,.55,pitch=.7)
                k+=1
c=mp.pt(-97.5,38.6); ZU=.02+mp.thick+.10; pile(D+.0,py+.10,.03,3,3,4,35.25,36.55); pile(D+c.x,-1.02+c.y,ZU,4,3,2,37.05,38.0,None,"cu")
light("AREA","d1",(D-3.0,-3.2,5.6),(D,.4,.3),560,(1,.88,.70),DESK,shape="DISK",size=1.6); light("AREA","d2",(D+3.6,-2.6,4),(D,.2,.6),190,(.72,.84,1),DESK,shape="DISK",size=2.4); box("dw",(D,7.0,3),(20,.2,8),"wgr",0)
for i,(x,m,h) in enumerate(((-2.5,"wrd",1.5),(-2.05,"ochr",1.3),(-1.62,"sblu",1.6),(1.75,"visg",1.4),(2.2,"wrd",1.6),(2.62,"ochr",1.35))): box("bk",(D+x,3.3,h/2),(.38,1.0,h),m,.03); boxes("bkl",[(D+x,2.79,h*.75,.30,.02,.05,0),(D+x,2.79,h*.25,.30,.02,.05,0)],["wht"],0)
LCO=empty("LCO",(D+.05,py-.1,2.02)); LUS=empty("LUS",(D+c.x+.98,-1.72,.35))

# ========== SQUARE: 51 bankers fall for it ==========
Z=ZX; paving("zp",Z-9,Z+9,-6,40,1.0,.8,["slab0","slab1","slab2","slab3"],off=.5); BYZ=17.5
boxes("zs",[(Z,BYZ-1.6+i*.35,.12+i*.24,11-.5*i,.9,.24,i%3) for i in range(4)],["sto0","sto1","sto2"],.02); box("zb",(Z,BYZ+2.6,3.6),(10,3,7.2),"sto2",.02); boxes("ze",[(Z,BYZ+.6,6.4,10.6,2.4,.9,0),(Z,BYZ+.5,6.95,11.0,2.7,.25,1)],["sto0","sto2"],.03); plate("zt",[[(-5.5,0),(5.5,0),(0,1.9)]],2.4,"sto1",(Z,BYZ+.6,7.05),.02,rot=(PI/2,0,0)); text3d("zn","BANK",(Z,BYZ-.62,6.02),.80,"gold",.04)
for i in range(6): x=Z-4.4+i*1.76; lathe("zc",[(.48,0),(.48,.18),(.40,.25),(.36,.5),(.31,4.6),(.36,4.7),(.46,4.8),(.46,5.0)],"sto2",(x,BYZ,.96),n=26)
box("zd",(Z,BYZ+1.08,2.3),(1.5,.1,2.8),"doorU",.02); [box("zw",(Z+x,BYZ+1.08,2.9),(1.0,.1,2.0),"glass",.02) for x in(-3.5,-1.76,1.76,3.5)]
for i,(x,y,s) in enumerate(((-7.6,13,1.2),(7.8,12,1.3),(-8.2,8,1.0),(8.4,7,1.05),(-9.5,18,1.6),(9.6,18,1.6))):
    cyl("tt",(Z+x,y,1.1*s),.13*s,2.4*s,"bark",.09*s,n=12); qq=random.Random(i); [ball("tf",(Z+x+qq.uniform(-.8,.8)*s,y+qq.uniform(-.6,.6)*s,(2.7+qq.uniform(0,1.3))*s),qq.uniform(.6,.95)*s,("foli","foli2")[k%2],seg=16) for k in range(8)]
for i,(x0,w,h,m) in enumerate(((-15.5,8,7.5,"sdC"),(15.5,8,8.5,"sdA"))):
    box("zh",(Z+x0,16,h/2),(w,6,h),m,.02); boxes("zhw",[(Z+x0+(-2.6+k*1.3),12.97,1.8+l*2.1,.75,.06,1.2,0) for k in range(5) for l in range(3)],["glass"],0)
def bnk(name,**k):
    g=person(name,hat="fedora",**k); 
    for n_ in("frown","open"): bpy.data.objects.remove(g[n_])
    g["shL"].rotation_euler=(.72,.10,.25); g["elL"].rotation_euler=(.95,0,0); g["shR"].rotation_euler=(.72,-.10,-.25); g["elR"].rotation_euler=(.95,0,0); sh_=box("sh",(0,.43,1.20),(.26,.015,.34),"pap2",.003,rot=(-.5,0,0)); dd=plate("sd",[drop(.055)],.006,"oil",(0,.424,1.19),.001,rot=(PI/2-.5,0,PI)); dd.location=(0,.440,1.205); d2=plate("sd2",[drop(.075)],.006,"oil",(0,.4185,1.196),.001,rot=(PI/2-.5,0,0)); parent([sh_,dd,d2],g["root"]); return bake(name,g["root"])
BK=[bnk("BK%d"%i,**k) for i,k in enumerate((dict(coat="gry",legs="gry",hm="gry",tie="wine"),dict(coat="navyc",legs="navyc",hm="blck",tie="ochr",mus=True),dict(coat="tweed",legs="tweed",hm="tweed",tie="sblu",glasses=True),dict(coat="lgry",legs="lgry",hm="navyc",tie="sred"),dict(coat="forg",legs="gry",hm="tweed",tie="ochr",hair="hair2")))]
# a snake of 51: the path runs from the front to the steps
SN=crom([(Z-1.15,-1.6,0),(Z+.3,-.9,0),(Z+1.3,.7,0),(Z+.6,2.4,0),(Z-1.2,3.7,0),(Z-2.6,5.3,0),(Z-1.4,7.1,0),(Z+1.0,8.1,0),(Z+3.1,9.4,0),(Z+2.6,11.3,0),(Z+.4,12.3,0),(Z-2.0,13.3,0)],16); sl=[0]
for a,b in zip(SN,SN[1:]): sl.append(sl[-1]+math.dist(a,b))
def snake(s):
    i=next((i for i in range(len(sl)-1) if s<sl[i+1]),len(sl)-2); u=(s-sl[i])/(sl[i+1]-sl[i]); a,b=Vector(SN[i]),Vector(SN[i+1]); return a.lerp(b,u),(b-a).normalized()
NB=51; TF0=39.55
for i in range(NB):
    p,d=snake((i+.2)*(sl[-1]-.1)/NB); rz=math.atan2(d.y,d.x)-PI/2; e=empty("BE",tuple(p)); e.rotation_euler=(0,0,rz); o=inst("bk",BK[(i*3+i//5)%5],(0,0,0),0,R.uniform(.96,1.04)); o.parent=e; tf=TF0+i*.0205; th_=1.10 if i<NB-1 else 1.5
    K=[(C_[18],(0,0,0))]; q=random.Random(i)
    if i>3: a=C_[18]+.12+i*.009; K+=[(a,(0,0,0)),(a+.12,(-.10,0,0)),(a+.26,(0,0,0))]
    K=[k for k in K if k[0]<tf-.02]+[(tf,(0,0,0)),(tf+.10,(-.18,0,0)),(tf+.30,(-th_,0,0)),(tf+.38,(-th_+.05,0,0)),(tf+.46,(-th_,0,0))]; rk(o,K); visible(o,FELL)
    if i%5==0: snd("thud",tf+.28,1.0 if i<20 else .6,pitch=.9)
    pp=inst("pp",BK[0],(0,0,-50)) if False else None
FG=hand("FG","forg",1.2); FG.rotation_euler=(0,0,PI+.9); lk(FG,[(C_[18],(Z-2.5,-2.9,1.45)),(39.30,(Z-2.1,-2.55,1.42)),(TF0,(Z-1.36,-1.86,1.40)),(39.70,(Z-1.30,-1.80,1.40)),(40.2,(Z-2.2,-2.7,1.45))]); visible(FG,[(C_[18],40.2)]); snd("cloth",39.4,.6)
light("SUN","zsun",(-6,-6,5.5),(0,0,0),3.7,(1,.86,.68),FELL,angle=.08)

# ---------- light and sky ----------
daylight(((0,.46,1.0),(C_[5],.26,.8),(C_[7],.46,1.0),(C_[13],.24,1.0),(C_[14],.22,.8),(C_[18],.42,1.0),(C_[19],.46,1.0)),sky=(.15,.42,1))
# ---------- camera ----------
K,P,O,B,D,Z=KX,PX,OX,BX,DX,ZX
def track(x0,x1): return x0,x1
shots([
 (0,       (.75,-8.5,3.35),(.02,0,3.42),            (.15,-7.8,3.15),(.02,0,3.38)),
 (C_[1],   (5.6,-2.5,2.0),(-1.75,-6.9,1.50),    (5.0,-2.45,1.9),(-.75,-6.2,1.45)),
 (C_[2],   (4.6,-3.8,1.6),(1.85,-.45,1.75),       (4.3,-3.6,2.9),(1.85,-.45,2.65)),
 (C_[3],   (1.55,-3.55,4.75),(.08,-.70,3.72),     (1.05,-3.05,4.55),(.16,-.72,3.86)),
 (C_[4],   (.55,-6.6,3.05),(.05,0,2.55),          (.25,-5.4,2.75),(.08,0,2.50)),
 (C_[5],   (K-.35,-4.6,2.25),(K+.42,.2,1.42),     (K-.05,-3.9,2.05),(K+.30,.1,1.25)),
 (C_[6],   (K-.30,-3.0,1.55),(K,0,.84),           (K+.18,-2.65,1.50),(K,0,.90)),
 (C_[7],   (.10,-4.9,2.95),(0,0,2.55),            (.0,-4.7,1.35),(0,0,1.05)),
 (C_[8],   (-3.0,-11.5,5.2),(0,6,2.0),            (-2.0,-15.5,17.5),(0,17,-1.0)),
 (C_[9],   (-1.3,-5.0,4.75),(1.9,-.3,3.60),       (-.9,-4.3,4.65),(2.3,-.3,3.62)),
 (C_[10],  (P-1.35,-7.4,1.1),(P-1.35,0,.32),      (P-1.0,-6.8,.8),(P-1.0,0,.15)),
 (C_[11],  (P-1.0,-4.2,-.55),(P-1.0,0,-.95),      (P+1.75,-4.2,-.55),(P+1.75,0,-.95)),
 (C_[12],  (XB-1.2,-7.2,2.4),(XB-1.05,1,1.55),     (XB-1.25,-6.6,2.55),(XB-1.20,1,1.72)),
 (C_[13],  (O+.35,-2.15,1.66),(O+.02,.8,1.32),    (O+.05,-1.75,1.62),(O+.03,.8,1.34)),
 (C_[14],  (B+.25,-2.75,1.80),(B,.3,1.30),        (B-.05,-2.45,1.72),(B-.0,.3,1.30)),
 (C_[15],  (B+.30,-2.75,1.70),(B,.4,1.34),        (B-.05,-2.45,1.85),(B,.4,1.42)),
 (C_[16],  (D+.25,py-2.3,3.0),(D+.05,py-.05,.10),(D-.05,py-1.2,2.35),(D-.05,py+.35,.12)),
 (C_[17],  (D+1.0,-3.0,3.0),(D+.0,py-.1,.80),      (D-.30,-5.2,4.3),(D+.0,-.05,.62)),
 (C_[18],  (Z-.6,-5.0,3.0),(Z+.1,3,1.25),        (Z-.1,-5.2,4.2),(Z+.1,4,1.1)),
 (C_[19],  (.75,-7.9,3.30),(.02,0,2.86),            (.15,-6.7,2.85),(.02,0,2.58)),
],END)
cam.dof.aperture_fstop=8
cut_holds(C_[1:-1])
finish(END,{"NJ":(LNJ,(0,0,0)),"TK":(L138,(0,0,0)),"MI":(L150,(0,0,0)),"CO":(LCO,(0,0,0)),"US":(LUS,(0,0,0)),"LO":(LO,(0,0,0)),"LW":(LW,(0,0,0))},exposure=-.12)
