"""people3d (2026-12-30, taken out of 10k_25): people around 1930 to 1960 with faces, light crowds, hands that reach a point of the world, toss, flut, counter, room light.
After the usual imports:  from people3d import *   person(name,coat,legs,hat=,hm=,tie=,mus=,glasses=..), show(g,spans,smile=..,frown=..,open=..), static/folk (light copies), CR (6 ready ones)
stance(g,t,x,y,z,rz,lean) = stands and bends from the hips; reach(g,"L"|"R",[(t,world point)]) after the last stance/walk: hand on that point, also when the person leans; look(g,[(t,(x,y,z))])"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
def wood2(n,c1,c2,s,rough=.45):
    m=wood(n,c1,c2,0,rough); next(q for q in m.node_tree.nodes if q.type=="MAPPING").inputs["Scale"].default_value=s; M[n]=m; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value=(1,.50,.10,1); b.inputs["Emission Strength"].default_value=.10; return m
wood2("hon",(1.0,.60,.17),(.78,.36,.07),(1.6,22,22)); wood2("honL",(1.0,.62,.20),(.84,.42,.10),(.8,9,9))
m_("prt",(.13,.045,.015),.7); m_("prg",(.05,.17,.08),.7); m_("splt",(1.0,.66,.26),.6,Emission_Color=(1,.55,.15,1),Emission_Strength=.15)
M["plk"]=wood("plk",(.44,.27,.14),(.28,.16,.08),0); M["plv"]=wood("plv",(.36,.22,.12),(.22,.12,.06),2); M["dkw"]=wood("dkw",(.24,.12,.06),(.13,.06,.03),0); M["dkv"]=wood("dkv",(.26,.13,.065),(.14,.065,.035),2); M["flw"]=wood("flw",(.42,.27,.15),(.28,.17,.09),1)
for n,c in dict(sdA=(.34,.46,.44),sdB=(.60,.24,.15),sdC=(.74,.60,.36),sdD=(.36,.42,.52),wgr=(.42,.52,.44),wcr=(.80,.70,.52),wbl=(.36,.50,.58),wrd=(.55,.22,.16),wmo=(.74,.78,.76)).items(): bump(m_(n,c,.85),34,.14)
for i,c in enumerate([(.66,.52,.34),(.60,.46,.30),(.70,.57,.39)]): bump(m_("san%d"%i,c,.9),30,.4,.008)
m_("wht",(.88,.86,.80),.5); m_("iro",(.05,.055,.065),.42,Metallic=.6); m_("grnI",(.03,.13,.10),.35,Metallic=.3,Coat_Weight=.5); m_("bill",(.10,.42,.20),.65); m_("billd",(.05,.25,.11),.65); m_("band",(.90,.84,.66),.7); m_("silv",(.80,.82,.86),.22,Metallic=.85); m_("tyr",(.02,.02,.022),.8); m_("carb",(.03,.05,.09),.2,Coat_Weight=1.0)
m_("glw",(1,.74,.38),.5,Emission_Color=(1,.62,.24,1),Emission_Strength=2.4); m_("sky_",(.70,.80,.88),.6,Emission_Color=(.62,.76,.90,1),Emission_Strength=1.15); m_("fros",(.85,.88,.80),.6,Emission_Color=(.95,.86,.62,1),Emission_Strength=1.25); m_("sil",(.05,.045,.05),.9); m_("sil2",(.16,.14,.13),.9)
bump(m_("wetr",(.12,.105,.095),.32,Coat_Weight=.5),9,.5,.02); m_("rainm",(.80,.90,1),.3,Emission_Color=(.72,.86,1,1),Emission_Strength=.55,Alpha=.55); m_("web",(.90,.92,.95),.8,Emission_Color=(.9,.93,1,1),Emission_Strength=.25)
for n,c in dict(tweed=(.26,.17,.10),navyc=(.05,.09,.20),wine=(.40,.05,.07),forg=(.07,.24,.13),ochr=(.62,.36,.06),gry=(.24,.25,.29),lgry=(.44,.45,.47),blck=(.025,.025,.033),coatw=(.84,.85,.84),teal=(.05,.32,.34),apr=(.84,.82,.76),shirt=(.80,.80,.76),hoodr=(.74,.12,.08)).items(): fabric_(n,c)
m_("mouth",(.16,.02,.02),.6); m_("tooth",(.95,.94,.88),.25); m_("sweat",(.55,.80,1),.05,Emission_Color=(.35,.7,1,1),Emission_Strength=.35); m_("bread",(.72,.36,.11),.75); m_("breadl",(.86,.55,.24),.8); m_("moth",(.72,.66,.54),.8); m_("visg",(.02,.36,.16),.25); m_("lfr",(.82,.28,.04),.6); m_("papr",(.90,.87,.78),.85); m_("envc",(.92,.85,.68),.8); m_("sred",(.74,.05,.04),.6); m_("sblu",(.05,.18,.55),.6)
bump(m_("trk",(.24,.14,.085),.95),18,1,.03); m_("ndl",(.045,.17,.09),.8); m_("ndl2",(.08,.24,.12),.8); m_("ndm",(.16,.30,.25),.9); m_("ndf",(.36,.48,.48),.95); m_("ndw",(.20,.36,.32),.9,Emission_Color=(.20,.36,.33,1),Emission_Strength=.42); m_("ndx",(.42,.55,.56),.95,Emission_Color=(.42,.56,.58,1),Emission_Strength=.55); bump(m_("mosg",(.12,.24,.06),.95),12,1,.05); m_("fern",(.16,.40,.09),.7); bump(m_("hillm",(.42,.54,.56),.95),1,.3,.1)
# ---------- small helpers ----------
def toss(o,t0,t1,p,v,floor,bounce=.35,spin_=(0,0,0),fric=.6,step=2):
    p=list(p); v=list(v); w=list(spin_); r=[0,0,0]; f=fr(t0); dt=1/FPS/4; o.location=p; o.keyframe_insert("location",frame=f); o.rotation_euler=r; o.keyframe_insert("rotation_euler",frame=f)
    while f<fr(t1):
        for _ in range(step*4):
            v[2]-=9.81*dt
            for i in range(3): p[i]+=v[i]*dt; r[i]+=w[i]*dt
            if p[2]<floor:
                p[2]=floor
                if v[2]<-.5: v[2]*=-bounce; v[0]*=fric+.2; v[1]*=fric+.2; w=[q*.6 for q in w]
                else: v[2]=0; k=max(0,1-3.0*dt); v[0]*=k; v[1]*=k; w=[q*k for q in w]
        f+=step; o.location=p; o.rotation_euler=r; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o)
def flut(o,t0,t1,a,b,seed,amp=.18,turn=2.2,flat=None):
    q=random.Random(seed); n=max(2,int((t1-t0)/.17)); ph=q.uniform(0,6.28); L=[];K=[]; rz=q.uniform(0,6.28); w=q.uniform(3.2,4.6)
    for i in range(n+1):
        u=i/n; t=t0+(t1-t0)*u; k=min(1,(1-u)*4) if flat is not None else 1; s=math.sin(w*(t-t0)+ph)*amp*k; L.append((t,(a[0]+(b[0]-a[0])*u+s*math.cos(rz),a[1]+(b[1]-a[1])*u+s*math.sin(rz),a[2]+(b[2]-a[2])*u+abs(s)*.25))); K.append((t,(.75*math.cos(w*(t-t0)+ph)*k+(.0 if flat is not None else .5),.5*math.sin(w*.8*(t-t0)+ph)*k,(rz+turn*(t-t0) if flat is None else flat+(1-u)*turn))))
    lk(o,L); rk(o,K)
def ar(g,k,L):
    X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def arw(g,k,L,x,y,rz,z=0):
    c,s=math.cos(-rz),math.sin(-rz); ar(g,k,[(t,((p[0]-x)*c-(p[1]-y)*s,(p[0]-x)*s+(p[1]-y)*c,p[2]-z)) for t,p in L])
def hop(g,t0,t1,h=.08,d=.36):
    r=g["root"]; x,y,z0=r.location; L=[]; t=t0
    while t+d<t1: L+=[(t,(x,y,z0)),(t+d/2,(x,y,z0+h))]; t+=d
    lk(r,L+[(t,(x,y,z0)),(t1,(x,y,z0))])
PROF=[(.150,.80),(.172,.86),(.165,1.02),(.185,1.18),(.198,1.30),(.180,1.40),(.120,1.47),(.062,1.50)]
def prad(z): return next((a[0]+(b[0]-a[0])*(z-a[1])/(b[1]-a[1]) for a,b in zip(PROF,PROF[1:]) if a[1]<=z<=b[1]),.15)
def chest(rowsL,m,off=.008,name="ch"):
    """a piece of cloth that follows the chest: rows (z, x left, x right)"""
    v=[];f=[]; n=6
    for z,a,b in rowsL:
        for i in range(n+1): x=a+(b-a)*i/n; r=prad(z); v.append((x,.66*math.sqrt(max(1e-4,r*r-x*x))+off,z))
    for j in range(len(rowsL)-1):
        for i in range(n): k=j*(n+1)+i; f.append((k,k+n+1,k+n+2,k+1))
    return mesh_(name,v,f,m)
def person(name,coat,legs="gry",hat=None,hm="tweed",hair="hair",tie=None,skirt=False,apron=None,mus=False,glasses=False,length=.66,shoe="boot"):
    g=figure(name,coat,legs,head=hair,shoe=shoe); eyes(g); H=[ball("ns",(0,.114,.085),.020,"skin",(.8,1,1),12)]; B=[]
    def mo(k): v=[];f=[]; tube(v,f,[(x*.036,.1125-.018*x*x,.046+.014*k*(x*x)) for x in[-1+i/5 for i in range(11)]],.0058,8); return mesh_("sm",v,f,"mouth")
    g["smile"]=mo(1); g["frown"]=mo(-1.1); g["open"]=ball("mo",(0,.100,.040),.028,"mouth",(.85,.45,1.2),14); H+=[g["smile"],g["frown"],g["open"]]
    if hat=="fedora": H+=[lathe("hw",[(.182,.150),(.186,.160),(.130,.166),(.124,.180),(.116,.255),(.095,.285),(.04,.272),(.01,.270)],hm,sy=1.10),lathe("hb",[(.1285,.170),(.1280,.200),(.122,.203)],"blck" if hm!="blck" else "wine",sy=1.08)]
    if hat=="flat": H+=[lathe("hc",[(.120,.135),(.150,.165),(.150,.190),(.110,.215),(.01,.225)],hm,sy=1.08),box("hv",(0,.150,.150),(.17,.10,.014),hm,.006,rot=(-.25,0,0))]
    if hat=="cloche": H+=[lathe("hc",[(.135,.085),(.124,.105),(.127,.16),(.112,.215),(.07,.250),(.01,.262)],hm,sy=1.10,loc=(0,-.012,.012)),lathe("hf",[(.131,.118),(.134,.125),(.133,.150),(.126,.155)],"band",sy=1.10,loc=(0,-.012,.012))]
    if hat=="toque": H+=[lathe("hc",[(.118,.140),(.122,.150),(.120,.215),(.150,.250),(.165,.300),(.140,.345),(.07,.365),(.01,.368)],"wht",sy=1.04)]
    if hat=="visor": H+=[lathe("hv",[(.119,.128),(.122,.133),(.122,.158),(.117,.162)],"blck",sy=1.06),plate("hw",[[(.115*math.cos(a),.095+.105*math.sin(a)) for a in[PI*k/14 for k in range(15)]]],.006,"visg",(0,0,.166),.002,rot=(.06,0,0))]
    if hat=="mirror": H+=[lathe("hv",[(.119,.140),(.122,.145),(.122,.160),(.117,.164)],"blck",sy=1.06),cyl("mi",(.02,.150,.178),.048,.010,"silv",rot=(PI/2-.25,0,0),n=32),cyl("mj",(.02,.157,.178),.011,.012,"iro",rot=(PI/2-.25,0,0),n=16)]
    if hat=="beanie": H+=[lathe("hc",[(.122,.120),(.128,.135),(.126,.180),(.100,.235),(.05,.262),(.01,.268)],hm,sy=1.06)]
    if tie: B+=[chest([(1.10,-.004,.004),(1.25,-.030,.030),(1.40,-.058,.058),(1.47,-.060,.060)],"shirt",.006),chest([(1.12,-.004,.004),(1.17,-.020,.020),(1.40,-.011,.011),(1.425,-.018,.018),(1.455,-.020,.020)],tie,.013)]+[ball("bt",(0,.66*prad(z)+.012,z),.010,"blck",seg=8) for z in(.92,1.02)]
    if skirt: B.append(lathe("sr",[(.24,.34),(.245,.36),(.215,.60),(.185,.85),(.170,1.00)],legs,sy=.90))
    elif length<.8: B.append(lathe("ct",[(.205,length),(.208,length+.012),(.190,.85),(.172,1.00)],coat,sy=.80))
    if apron: B+=[plate("ap",[[(-.15,.50),(.15,.50),(.14,.95),(.105,1.02),(.095,1.30),(-.095,1.30),(-.105,1.02),(-.14,.95)]],.012,apron,(0,.165,0),.003,rot=(PI/2,0,0))]
    if mus: H+=[ball("mu",(s*.024,.110,.064),.022,hair,(1.35,.5,.5),12) for s in(-1,1)]
    if glasses:
        for s in(-1,1): H.append(curve("gl",[(s*.040+.026*math.cos(a),.118,.112+.026*math.sin(a)) for a in[2*PI*i/20 for i in range(20)]],.0035,"iro",True))
        H.append(cyl("gb",(0,.120,.114),.0035,.03,"iro",rot=(0,PI/2,0),n=8,bev=0))
    parent(H,g["head"]); parent(B,g["root"]); mouth(g,smile=[(0,99)]); return g
def mouth(g,**k):
    for n in("smile","frown","open"): visible(g[n],k.get(n,[]) or [(-2,-1)])
def show(g,spans,**k): visible(g["root"],spans); mouth(g,**(k or dict(smile=spans)))
def static(name,**k):
    g=person(name,**k)
    for n in("frown","open"): bpy.data.objects.remove(g[n])
    g["shL"].rotation_euler=(.25,.12,0); g["elL"].rotation_euler=(.6,0,0); a=g["shR"]; a.parent=None; a.rotation_euler=(0,0,0); a.location=(0,0,0); A=bake(name+"A",a); return bake(name,g["root"]),A
CR=[static("CR%d"%i,**k) for i,k in enumerate([dict(coat="tweed",legs="gry",hat="fedora",hm="tweed",tie="wine"),dict(coat="wine",legs="wine",hat="cloche",hm="wine",skirt=True,hair="hair2"),dict(coat="navyc",legs="lgry",hat="flat",hm="gry"),dict(coat="forg",legs="forg",hat="cloche",hm="ochr",skirt=True),dict(coat="lgry",legs="navyc",hat="fedora",hm="blck",tie="sblu",mus=True),dict(coat="ochr",legs="tweed",hat="flat",hm="tweed",hair="hair2")])]
def folk(name,i,x,y,rz,spans,z=0,s=1,arm=(.2,0,0)):
    b=inst(name,CR[i%6][0],(x,y,z),rz,s); a=inst(name+"A",CR[i%6][1],(.215,0,1.37)); a.rotation_euler=arm; a.parent=b; visible(b,spans); return b,a
def go(b,t0,t1,p,q,h=.05,step=None,vol=.4,seen=None):
    """light person hurries from p to q with little hops"""
    n=max(2,int((t1-t0)/.15)); rz=math.atan2(q[1]-p[1],q[0]-p[0])-PI/2; L=[];K=[]
    for j in range(n+1):
        u=j/n; t=t0+(t1-t0)*u; L.append((t,(p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u,h*(j%2)))); K.append((t,(-.08,.06*(1 if (j//2)%2 else -1),rz)))
        if step and j%2==0 and (not seen or seen[0]<=t<seen[1]): snd(step,t,vol)
    lk(b,L); rk(b,K)
def inlight(n,x,s_,e1,c1,e2,c2,y=-1.9,z=2.9): light("AREA",n+"k",(x-1.7,y,z),(x,.5,.9),e1,c1,s_,shape="DISK",size=1.2); light("AREA",n+"f",(x+1.9,y,z-.9),(x,.5,.9),e2,c2,s_,shape="DISK",size=1.6)
def lampc(n,x,y,z,spans,e=26): cyl("lc",(x,y,z+.45),.008,.7,"iro",n=8,bev=0); lathe("ls",[(.05,.10),(.16,0),(.155,-.002),(.04,.085)],"grnI",(x,y,z),n=28); visible(ball("lb",(x,y,z+.01),.045,"glw",seg=14),spans); light("POINT",n,(x,y,z-.10),(0,0,0),e,(1,.72,.38),spans,shadow_soft_size=.06)
def counter(x,y,w=2.6,d=.70,z=1.0): boxes("cb",[(x,y,z-.035,w,d+.10,.07,0),(x,y,(z-.07)/2,w-.16,d-.10,z-.07,0)]+[(x-w/2+.26+.40*i,y-d/2+.03,z*.47,.35,.04,z*.72,0) for i in range(int((w-.2)/.40))],["dkw"],.012)
def bundle(): e=empty("bu"); parent([box("b",(0,0,0),(.19,.085,.040),"bill",.004),box("b2",(0,0,0),(.045,.088,.043),"band",.003),box("b3",(-.060,0,.0205),(.030,.045,.002),"billd",0),box("b4",(.060,0,.0205),(.030,.045,.002),"billd",0)],e); return bake("BUN",e)
def stance(g,t,x,y,z,rz,lean=0,sq=0):
    """feet at x,y,z, bent forward from the hips by lean; sq = knees bent (0 to .8)"""
    f=(-math.sin(rz),math.cos(rz)); dz=.40*(1-math.cos(sq))*2; k=-.86*math.sin(lean); r=g["root"]; r.location=(x+f[0]*k,y+f[1]*k,z+.86*(1-math.cos(lean))-dz); r.rotation_euler=(-lean,0,rz)
    r.keyframe_insert("location",frame=1+t*FPS); r.keyframe_insert("rotation_euler",frame=1+t*FPS)
    for q in("L","R"):
        g["hip"+q].rotation_euler=(lean+sq,0,0); g["kn"+q].rotation_euler=(-2*sq,0,0)
        for j in("hip","kn"): g[j+q].keyframe_insert("rotation_euler",frame=1+t*FPS)
def rootmat(g,t):
    r=g["root"]; v=dict(location=list(r.location),rotation_euler=list(r.rotation_euler))
    for fc in fcurves(r):
        if fc.data_path in v: v[fc.data_path][fc.array_index]=fc.evaluate(1+t*FPS)
    return Matrix.Translation(v["location"])@Euler(v["rotation_euler"]).to_matrix().to_4x4()
def reach(g,k,L): ar(g,k,[(t,tuple(rootmat(g,t).inverted()@Vector(p))) for t,p in L])
def look(g,L): limb(g,"head",L)
