"""10k 25 Money made of wood. Sets: shop (x 0), map (MP), town street (ST), inside the bank (BI), office (OF), counter from the side (SW), office door (DR), forest (FO), workshop (WK), the press today (TD)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
from map3d import flatmap
END=52.25; MP,ST,BI,OF,SW,DR,FO,WK,TD=30,60,100,130,155,180,215,250,280; WY=3.0
C_=[0,3.80,5.95,7.45,9.97,12.25,14.35,15.15,15.85,17.12,19.58,21.42,23.30,25.22,27.40,28.75,31.42,34.38,36.66,39.36,41.36,43.36,45.06,46.16,48.90,50.04,52.4]
def sp(i,j=None): return [(C_[i],C_[(i if j is None else j)+1])]
SHOP=sp(0)+sp(5)+sp(13); STREET=sp(2,3)+sp(16)+sp(23); OFF=sp(6,9)+sp(17)+sp(19)+sp(22); SIDE=sp(14,15); DOOR=sp(20,21); FOR=sp(10)+sp(24); WORK=sp(11,12)+sp(18); TOD=sp(25)
# ---------- materials ----------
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
def rain(name,x0,x1,y0,y1,n,spans,h=5.0,seed=1,w=.0035,l=.20,z=0):
    """falling lines; the pattern repeats every 12 pictures, so it never ends"""
    q=random.Random(seed); v=[];f=[]; per=4.2
    for i in range(n):
        x,y,z0=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(0,per); ll=l*q.uniform(.6,1.2)
        for k in range(int(h/per)+3):
            zz=z0+k*per
            if zz>h+per: continue
            b=len(v); v+=[(x-w,y,zz),(x+w,y,zz),(x+w+.02,y,zz+ll),(x-w+.02,y,zz+ll)]; f.append((b,b+1,b+2,b+3))
    o=mesh_(name,v,f,"rainm"); o.visible_shadow=False
    for a,b in spans:
        for g in range(fr(a),fr(b)+1): o.location=(0,0,z-per*((g-fr(a))%12)/12); o.keyframe_insert("location",frame=g)
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.interpolation="CONSTANT"
    visible(o,spans); return o
def ar(g,k,L):
    X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def arw(g,k,L,x,y,rz,z=0):
    c,s=math.cos(-rz),math.sin(-rz); ar(g,k,[(t,((p[0]-x)*c-(p[1]-y)*s,(p[0]-x)*s+(p[1]-y)*c,p[2]-z)) for t,p in L])
def hop(g,t0,t1,h=.08,d=.36):
    r=g["root"]; x,y,z0=r.location; L=[]; t=t0
    while t+d<t1: L+=[(t,(x,y,z0)),(t+d/2,(x,y,z0+h))]; t+=d
    lk(r,L+[(t,(x,y,z0)),(t1,(x,y,z0))])
# ---------- the wooden note: W 30 x 15 cm in the close-ups; our own design, no real note copied ----------
def star_tree(x,y,s): return [[(x-.030*s,y-.035*s),(x-.007*s,y-.035*s),(x-.007*s,y-.055*s),(x+.007*s,y-.055*s),(x+.007*s,y-.035*s),(x+.030*s,y-.035*s),(x+.013*s,y-.008*s),(x+.022*s,y-.008*s),(x+.009*s,y+.017*s),(x+.015*s,y+.017*s),(x,y+.050*s),(x-.015*s,y+.017*s),(x-.009*s,y+.017*s),(x-.022*s,y-.008*s),(x-.013*s,y-.008*s)]]
def notemesh(name,hi=True,blank=False,W=.30,D=.15,T=.004):
    """lies flat, face +z"""
    e=empty(name); P=[]; n=16 if hi else 1; v=[];f=[]
    for z in(-T/2,T/2):
        for j in range(2): v+=[(-W/2+W*i/n,(j-.5)*D,z) for i in range(n+1)]
    k=n+1
    for i in range(n): f+=[(i,i+k,i+k+1,i+1),(2*k+i,2*k+i+1,3*k+i+1,3*k+i),(i,i+1,2*k+i+1,2*k+i),(k+i,3*k+i,3*k+i+1,k+i+1)]
    f+=[(0,2*k,3*k,k),(n,k+n,3*k+n,2*k+n)]; o=mesh_("nb",v,f,"hon"); [setattr(p,"use_smooth",False) for p in o.data.polygons]; P=[o]
    if not blank:
        for s in((1,-1) if not hi else (1,)):
            Z=s*(T/2+.0006); h=.0012; L=[]
            def bar(x,y,w,d,m=0):
                c=max(1,int(w/.02)) if hi else 1
                for i in range(c): L.append((x-w/2+w*(i+.5)/c,y,Z,w/c,d,h,m))
            for g,th in((.010,.0035),(.017,.0014)) if hi else ((.012,.005),):
                for q in(-1,1): bar(0,q*(D/2-g),W-2*g,th); L.append((q*(W/2-g),0,Z,th,D-2*g,h,0))
            if hi: bar(0,-.034,.135,.0022); bar(.0,-.041,.10,.0016)
            else: bar(.052,.018,.12,.016); bar(.052,-.018,.12,.012)
            P.append(boxes("nk",L,["prt"],0)); C1=[(-.082+.045*math.cos(a),.004+.045*math.sin(a)) for a in[2*PI*i/36 for i in range(36)]]; C2=[(-.082+.040*math.cos(a),.004+.040*math.sin(a)) for a in[-2*PI*i/36 for i in range(36)]]
            P+=[plate("nr",[C1,C2],.0014,"prt",(0,0,Z),.0002),plate("nt",star_tree(-.082,.004,.66 if hi else .75),.0014,"prg",(0,0,Z),.0002)]
        if hi:
            z=T/2+.0002; P+=[text3d("n1","ONE",(.038,.008,z),.044,"prt",.0006,rot=(0,0,0)),text3d("n2","DOLLAR",(.038,-.025,z),.030,"prt",.0006,rot=(0,0,0))]+[text3d("n3","1",(x,.022,z),.034,"prt",.0006,rot=(0,0,0)) for x in(.118,)]+[text3d("n4","1",(.118,-.052,z),.034,"prt",.0006,rot=(0,0,0))]
    parent(P,e); return bake(name,e)
NH,NL,NB_=notemesh("NH"),notemesh("NL",False),notemesh("NB",True,True)
def note(name,loc=(0,0,0),rot=(0,0,0),s=1,hi=False): o=inst(name,NH if hi else NL,loc); o.rotation_euler=rot; o.scale=(s,s,s); return o
# ---------- people of 1931 ----------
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
    parent(H,g["head"]); parent(B,g["root"]); mouth(g,smile=[(0,END+1)]); return g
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
def umbrella(name,m):
    e=empty(name); v=[(0,0,.30)]; f=[]; n=16
    for r,z in((.20,.27),(.38,.18),(.50,.04)): v+=[(r*math.cos(2*PI*i/n)*(1 if i%2 else .94),r*math.sin(2*PI*i/n)*(1 if i%2 else .94),z+(0 if i%2 else -.02*r)) for i in range(n)]
    f=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n) for k in range(2) for i in range(n)]
    parent([mesh_("um",v,f,m),cyl("us",(0,0,-.15),.008,.95,"iro",n=8,bev=0)],e); return bake(name,e)
UMB=[umbrella("UM%d"%i,m) for i,m in enumerate(("wine","navyc","forg"))]
def fist(name,sleeve,L=1.2):
    """closed hand; the arm goes to +x, the knuckles are at the origin and look to -x"""
    e=empty(name); P=[ball("pa",(.070,0,0),.050,"skin",(1.05,1.0,.92),20),cyl("wr",(.155,0,-.004),.034,.12,"skin",rot=(0,PI/2,0)),lathe("sl",[(.050,.20),(.060,.205),(.075,.36),(.095,L)],sleeve,n=28,rot=(0,PI/2,0)),lathe("sc",[(.055,.193),(.066,.198),(.066,.232),(.058,.238)],"wht",n=28,rot=(0,PI/2,0))]
    for i,z in enumerate((.034,.012,-.011,-.033)): v=[];f=[]; tube(v,f,crom([(.060,-.036,z),(.018,-.032,z),(.012,.004,z*.97),(.020,.034,z*.95),(.055,.036,z*.9)],5),.0155,10,.013); P.append(mesh_("fi",v,f,"skin"))
    v=[];f=[]; tube(v,f,crom([(.085,-.030,.036),(.050,-.054,.022),(.026,-.050,-.004)],5),.017,10,.014); P+=[mesh_("th",v,f,"skin"),ball("tt",(.026,-.050,-.004),.0145,"skin",seg=10)]
    parent(P,e); return e
# ---------- rooms ----------
def tree(name,h,mats,seed,layers=9,bare=.12,r0=.23):
    q=random.Random(seed); v=[];f=[];mi=[]; e=empty(name); n=13
    for k in range(layers):
        u=k/(layers-1); z0=h*(bare+(.86-bare)*u); r=h*r0*(1-u)**.85+.05*h*.25; hh=h*(.24-.12*u); b=len(v); v.append((0,0,z0+hh)); a0=q.uniform(0,6)
        for i in range(2*n): rr=r*(q.uniform(.92,1.12) if i%2 else q.uniform(.60,.74)); a=a0+PI*i/n; v.append((rr*math.cos(a),rr*math.sin(a),z0-(.10*r if i%2 else -.05*r)))
        for i in range(2*n): f.append((b,b+1+i,b+1+(i+1)%(2*n)))
        f.append(tuple(b+1+i for i in range(2*n))[::-1])
    o=mesh_("co",v,f,mats[0]); [setattr(p,"use_smooth",False) for p in o.data.polygons]; o.data.materials.append(M[mats[1]])
    for p in o.data.polygons: p.material_index=q.randrange(2)
    parent([o,cyl("tk",(0,0,h*.3),h*.022,h*.6,"trk" if mats[0]=="ndl" else mats[0],h*.012,n=10,bev=0)],e); return bake(name,e)
TN=[tree("TN%d"%i,1,("ndl","ndl2"),i) for i in range(2)]; TM_=[tree("TM%d"%i,1,("ndm","ndm"),i+5,7) for i in range(2)]; TW_=[tree("TW%d"%i,1,("ndw","ndw"),i+11,7) for i in range(2)]; TX=[tree("TX%d"%i,1,("ndx","ndx"),i+14,6) for i in range(2)]; TF=[tree("TF%d"%i,1,("ndf","ndf"),i+8,6) for i in range(2)]
def grove(L,ms,spans,seed=1,z=-.05):
    q=random.Random(seed)
    for x,y,h in L: o=inst("tr",q.choice(ms),(x,y,z),q.random()*6,h); visible(o,spans)
def roomset(x,wall,spans,win=(.55,1.95),floor="flw",panel="dkw",w=6.4,yb=2.3,left=True):
    """floor, back wall with panels and a window to the rainy forest"""
    boxes("rf",[(x-w/2+i*.30,.0,-.03,.292,6.4,.06,0) for i in range(int(w/.30)+1)],[floor],.005)
    wx,wz=win if win else (99,99); L=[(x,yb+.1,2.1,w,.2,4.6,0)] if not win else [(x-w/2+(wx+w/2-.5)/2,yb+.1,2.1,wx+w/2-.5,.2,4.6,0),(x+w/2-(w/2-wx-.5)/2,yb+.1,2.1,w/2-wx-.5,.2,4.6,0),(x+wx,yb+.1,(wz-.65)/2-.1,1.0,.2,wz-.65+.2,0),(x+wx,yb+.1,wz+.65+1.0,1.0,.2,2.0,0)]
    boxes("rw",L,[wall],0); boxes("rp",[(x-w/2+.32+i*.64,yb-.02,.50,.60,.05,.92,0) for i in range(int(w/.64))]+[(x,yb-.04,1.00,w,.11,.07,1),(x,yb-.03,.06,w,.09,.12,1)],[panel,panel],.010)
    if win:
        boxes("rwf",[(x+wx+s*.53,yb-.02,wz,.10,.14,1.44,0) for s in(-1,1)]+[(x+wx,yb-.025,wz+s*.68,1.17,.16,.10,0) for s in(-1,1)]+[(x+wx,yb+.06,wz,.04,.04,1.3,0),(x+wx,yb+.06,wz,1.0,.052,.04,0),(x+wx,yb-.09,wz-.75,1.28,.20,.05,0)],["wht"],.006)
        box("rs",(x+wx,yb+9,3),(14,.1,12),"sky_",0); q=random.Random(int(x)); [inst("tw",(TX+TW_)[k%4],(x+wx+q.uniform(-4,4),yb+(7.5 if k%4<2 else 5.2),-1.0),q.random()*6,q.uniform(5,7) if k%4<2 else q.uniform(3.2,5)) for k in range(16)]; rain("rr%d"%int(x),x+wx-.9,x+wx+.9,yb+.4,yb+1.6,130,spans,h=3.2,seed=int(x),z=.3)
def inlight(n,x,s_,e1,c1,e2,c2,y=-1.9,z=2.9): light("AREA",n+"k",(x-1.7,y,z),(x,.5,.9),e1,c1,s_,shape="DISK",size=1.2); light("AREA",n+"f",(x+1.9,y,z-.9),(x,.5,.9),e2,c2,s_,shape="DISK",size=1.6)
def lampc(n,x,y,z,spans,e=26): cyl("lc",(x,y,z+.45),.008,.7,"iro",n=8,bev=0); lathe("ls",[(.05,.10),(.16,0),(.155,-.002),(.04,.085)],"grnI",(x,y,z),n=28); visible(ball("lb",(x,y,z+.01),.045,"glw",seg=14),spans); light("POINT",n,(x,y,z-.10),(0,0,0),e,(1,.72,.38),spans,shadow_soft_size=.06)
# ========== SHOP ==========
roomset(0,"wbl",SHOP,win=(.72,1.95)); CZ=1.0
def counter(x,y,w=2.6,d=.70,z=1.0): boxes("cb",[(x,y,z-.035,w,d+.10,.07,0),(x,y,(z-.07)/2,w-.16,d-.10,z-.07,0)]+[(x-w/2+.26+.40*i,y-d/2+.03,z*.47,.35,.04,z*.72,0) for i in range(int((w-.2)/.40))],["dkw"],.012)
counter(0,.10,2.8)
def loaf(name,m="bread",s=1): e=empty(name); parent([lathe("bd",[(.02,-.15),(.060,-.115),(.078,0),(.060,.115),(.02,.15)],m,n=22,rot=(0,PI/2,0))]+[box("bs",(-.07+.07*i,0,.074),(.016,.09,.012),"breadl",.004,rot=(0,0,.45)) for i in range(3)],e); e.scale=(s,s,.88*s); return bake(name,e)
LF=[loaf("LF0"),loaf("LF1","breadl")]
SH_=[(-1.15,1.98,z,1.9,.32,.04,0) for z in(1.28,1.72,2.16)]+[(-1.15+s*.93,1.98,1.70,.05,.34,1.02,0) for s in(-1,1)]; boxes("shs",SH_,["plk"],.006); q=random.Random(2)
for z in(1.30,1.74):
    for i in range(6 if z<1.5 else 3): inst("lf",LF[(i+int(z*2))%2],(-1.90+i*.30,1.93,z+.075),q.uniform(1.2,1.9),.9)
for i in range(5): x=-1.0+i*.17-.0; lathe("jar",[(.05,0),(.062,.01),(.062,.13),(.045,.155),(.048,.165),(.048,.185),(.01,.188)],["wrd","visg","ochr","sblu","wcr"][i] if i!=0 else "sred",(x-(.0),1.95,1.74),n=20)
for i in range(7): lathe("cn",[(.052,0),(.052,.15),(.01,.151)],["silv","sred","visg","sblu"][i%4],(-1.85+i*.21,1.95,2.18),n=18)
lampc("sl1",-.15,1.2,2.42,SHOP,30)
# ---------- 0 the hook ----------
S0=sp(0); NW=1.12; HN=empty("HN",(0,-.16,CZ)); hm=NH.copy(); HO=bpy.data.objects.new("HO",hm); C.objects.link(HO); HO.parent=HN; HO.rotation_euler=(PI/2,0,0); HO.location=(0,0,.075*NW+.001); HO.scale=(NW,)*3
HO.shape_key_add(name="b"); k_=HO.shape_key_add(name="bend")
for d in k_.data: u=max(0,d.co.x+.02)/.17; d.co.z+=.060*u*u; d.co.x-=.012*u*u*u
for t,v in((0,0),(2.62,0),(2.92,1.0),(3.02,1.06),(3.07,-.35),(3.12,.28),(3.17,-.18),(3.23,.10),(3.30,0),(3.7,0)): k_.value=v; k_.keyframe_insert("value",frame=1+t*FPS)
A0,A1,A2=.30,.66,.96; K3=(1.98,2.21,2.44)
lk(HN,[(0,(0,-.16,CZ+.055)),(.10,(0,-.16,CZ+.062)),(A0,(0,-.16,CZ)),(A0+.13,(0,-.16,CZ+.055)),(A1-.03,(0,-.16,CZ+.055)),(A1+.05,(0,-.16,CZ)),(1.12,(0,-.16,CZ)),(1.32,(.0,-.16,CZ+.034)),(1.46,(0,-.16,CZ)),(3.72,(0,-.16,CZ))],"SINE")
L=[(0,(-.05,.03,-.10)),(A0,(-.10,0,-.03)),(A0+.13,(-.02,-.03,.05)),(A1+.05,(-.12,0,0)),(1.12,(-.12,0,0)),(1.32,(-.02,.05,.06)),(1.46,(-.14,0,0)),(1.52,(-.10,0,0)),(1.58,(-.12,0,0)),(1.90,(-.12,0,0))]
for t in K3: L+=[(t-.02,(-.12,0,0)),(t+.05,(-.21,0,.03)),(t+.11,(-.08,0,-.02)),(t+.17,(-.12,0,0))]
rk(HN,L+[(3.7,(-.12,0,0))]); visible(HN,S0)
HL=hand("HL","tweed",1.3); HL.scale=(-.85,.85,.85); HL.parent=HN; HL.location=(-.158*NW-.004,.0,.095); HL.rotation_euler=(1.35,.15,-.30); visible(HL,S0)
FS=fist("FS","navyc",1.3); FS.scale=(.92,)*3; KP=Vector((.105,-.176,CZ+.075)); ax=Vector((.50,-.62,-.12)).normalized(); Rf=ax.to_track_quat("X","Z").to_euler(); away=lambda d:tuple(KP+ax*d)
L=[(0,away(.75)),(1.45,away(.75)),(1.80,away(.16))]
for t in K3: L+=[(t-.10,away(.13)),(t,away(.004)),(t+.03,away(.008))]
rk(FS,[(0,Rf),(3,Rf)]); lk(FS,L+[(2.66,away(.30)),(2.85,away(.8))]); visible(FS,[(1.2,2.86)])
FB=hand("FB","navyc",1.3); FB.scale=(.80,)*3; cr=lambda u,dx=0,dz=0:(.158*NW-.010-.012*u+dx,-.166-.066*u,CZ+.140+dz); rk(FB,[(0,(-.25,-.35,-.75)),(4,(-.25,-.35,-.75))]); lk(FB,[(2.40,(.62,-.72,CZ+.24)),(2.60,cr(0)),(2.92,cr(1)),(3.02,cr(1.05)),(3.10,cr(1.1,.06,.03)),(3.35,(.50,-.62,CZ+.22)),(3.7,(.75,-.9,CZ+.2))]); visible(FB,[(2.40,3.70)])
q=random.Random(4)
for t,n,p,sc in((A0,5,(0,-.16,CZ+.01),.7),(A1+.05,4,(.05,-.16,CZ+.01),.6),(K3[0],7,(.08,-.17,CZ+.15),.8),(K3[1],7,(.08,-.17,CZ+.15),.8),(K3[2],9,(.08,-.17,CZ+.15),1),(3.05,16,(.12,-.19,CZ+.15),1.25)):
    for i in range(n): o=box("sp",(0,0,0),(q.uniform(.010,.030)*sc,.0035,.0022),"splt",0); toss(o,t,min(3.72,t+1.3),(p[0]+q.uniform(-.05,.05),p[1],p[2]+q.uniform(-.02,.02)),(q.uniform(-.7,.9)*sc,q.uniform(-.55,.15),q.uniform(.5,1.7)*sc),CZ+.004,.25,(q.uniform(-22,22),q.uniform(-22,22),9),step=1); visible(o,[(t,3.80)])
BS=box("BS",(0,0,0),(.095,.007,.0035),"splt",.001); toss(BS,3.05,3.7,(.14,-.20,CZ+.155),(.10,-.55,1.55),CZ+.004,.2,(9,-20,14),step=1); visible(BS,[(3.05,3.80)])
snd("wood",A0,1.3,pitch=1.15); snd("wood",A1+.05,1.0,pitch=1.2); snd("wood",1.46,.9,pitch=1.2)
for t in K3: snd("wood_heavy",t,1.35,pitch=1.25)
snd("creak",2.72,.6,pitch=1.6); snd("twig",3.04,1.4); snd("wood_light",3.10,.6,pitch=1.4)
for x,y,rz in((-.55,.22,.2),(.62,.26,-.35)): visible(inst("hlf",LF[0],(x,y,CZ+.07),rz,1.1),S0)
for x,y,n in((-.20,-.27,3),(-.13,-.31,1),(.23,-.30,2)):
    for k in range(n): visible(cyl("hc",(x+.002*k,y,CZ+.0045+.009*k),.021,.008,"silv",n=26,bev=.002),S0)
# ========== 1 THE MAP ==========
mp=flatmap("US",(MP,0,0),(-98.5,41,5000),4,7.6,states=True); mp.rise("WA",4.44,.4,.16,"mapB"); mp.pin(-122.85,46.86,5.02,size=1.15,z=.16); mp.done(sp(1)); box("mt",(MP,0,-.16),(24,24,.1),"dkw",0); PW=mp.pt(-120.5,47.3)
# ========== STREET ==========
box("rd",(ST,-3,-.06),(60,12,.1),"wetr",0); boxes("wk",[(ST-14+i*.31,2.35,.02,.30,1.15,.10,0) for i in range(92)],["plv"],.008); q=random.Random(6)
for i,(x,y,r) in enumerate(((-2.6,.2,.8),(1.4,-1.0,.9),(3.6,.5,.7),(5.2,-1.6,.9),(-5,-1.4,1.0),(-.6,-2.6,.7),(7.6,-.4,.8),(.5,1.0,.5))): L=[(r*(1+.16*math.sin(3*a+i)+.1*math.sin(5*a+2*i))*math.cos(a),.42*r*(1+.16*math.sin(3*a+i)+.1*math.sin(5*a+2*i))*math.sin(a)) for a in[2*PI*k/40 for k in range(40)]]; plate("pu",[L],.008,"pud",(ST+x,y,-.007),.002)
def store(x0,x1,h,wall,name,awn="wrd",door=None,lit=True):
    x0+=ST; x1+=ST; w=x1-x0; c=(x0+x1)/2; box("sb",(c,WY+2.6,h*.42),(w-.04,5,h*.84),wall,0); L=[(c,WY+.1,h/2,w-.03,.24,h,0),(c,WY-.06,h+.05,w+.10,.40,.16,1),(c,WY-.05,h-.55,w-.02,.06,.08,1)]+[(c,WY-.03,.15+i*.19,w-.05,.03,.165,0) for i in range(int((h-.6)/.19))]+[(x0+(.08 if s<0 else w-.08),WY-.06,h/2,.16,.10,h,1) for s in(-1,1)]; G=[]
    d=door if door is not None else c; 
    for x in((x0+(d-x0-.6)/2,(d+.6+x1)/2)):
        ww=min(d-x0,x1-d)-1.0; L+=[(x,WY-.07,1.45,ww+.18,.08,1.58,1)]; G.append((x,WY-.115,1.45,ww,.02,1.40,0)); L+=[(x+k*ww/4,WY-.13,1.45,.035,.03,1.4,1) for k in(-1,0,1)]
    L+=[(d,WY-.06,1.18,1.0,.10,2.36,1),(d,WY-.10,1.12,.80,.06,2.16,2)]; G.append((d,WY-.135,1.55,.52,.02,.95,0))
    for x in(x0+w*.27,x0+w*.73): L+=[(x,WY-.05,h-1.35,.80,.08,1.05,1),(x,WY-.09,h-1.35,.62,.03,.88,3),(x,WY-.105,h-1.35,.62,.03,.03,1)]
    boxes("st",L,[wall,"wht","doorU","glass"],.006); boxes("sg",G,["glw" if lit else "glass"],0)
    a=mesh_("aw",[(x0+.1,WY-.12,2.75),(x1-.1,WY-.12,2.75),(x1-.1,WY-1.05,2.38),(x0+.1,WY-1.05,2.38),(x0+.1,WY-1.05,2.24),(x1-.1,WY-1.05,2.24)],[(0,1,2,3),(3,2,5,4)],awn); boxes("as",[(x0+.35+i*.5,WY-1.055,2.31,.25,.012,.14,0) for i in range(int((w-.3)/.5))],["wht"],0); text3d("tx",name,(c,WY-.10,h-.44),.36,"wht",.02)
store(-8.2,-3.05,5.0,"sdA","GENERAL STORE","wrd"); store(3.05,7.9,4.7,"sdB","BAKERY","wgr"); store(7.9,12.5,5.2,"sdC","HOTEL","wbl"); store(-13,-8.2,4.6,"sdD","BARBER","wcr")
# the bank: sandstone blocks, double door
def stonewall(name,x0,x1,z0,z1,y,holes=(),dy=.3,sx=.62,sz=.33):
    L=[];r=0; z=z0; q=random.Random(3)
    while z<z1-.05:
        x=x0-(sx/2 if r%2 else 0)
        while x<x1:
            a,b=max(x,x0),min(x+sx,x1); segs=[(a,b)]
            for hx0,hx1,hz0,hz1 in holes:
                if z+sz>hz0+.02 and z<hz1-.02: segs=[u for s0,s1 in segs for u in((s0,min(s1,hx0)),(max(s0,hx1),s1)) if u[1]-u[0]>.03]
            for s0,s1 in segs: L.append(((s0+s1)/2,y+q.uniform(-.015,.015),z+sz/2,s1-s0-.012,dy,sz-.012,q.randrange(3)))
            x+=sx
        z+=sz; r+=1
    return boxes(name,L,["san0","san1","san2"],.018)
stonewall("bk",ST-3,ST+3,0,5.6,WY,((ST-.80,ST+.80,-1,2.64),(ST-2.45,ST-1.35,1.0,2.64),(ST+1.35,ST+2.45,1.0,2.64)),.36); boxes("bkc",[(ST,WY-.05,5.70,6.3,.62,.22,0),(ST,WY-.02,5.50,6.1,.5,.14,0),(ST,WY-.16,2.80,2.2,.30,.26,0),(ST,WY-.10,3.95,3.3,.12,.10,0),(ST,WY-.10,3.10,3.3,.12,.10,0)]+[(ST+s*.98,WY-.20,1.35,.26,.26,2.66,0) for s in(-1,1)]+[(ST+s*.98,WY-.20,.12,.36,.34,.24,0) for s in(-1,1)]+[(ST+s*1.90,WY-.14,.93,1.36,.30,.12,0) for s in(-1,1)]+[(ST+s*1.90,WY-.12,2.74,1.36,.20,.16,0) for s in(-1,1)],["san2"],.02)
box("bkb",(ST,WY+3.2,2.6),(5.9,4.4,5.2),"san1",0); boxes("bkw",[(ST+s*1.90,WY+.10,1.82,1.08,.03,1.62,0) for s in(-1,1)],["glass"],0); boxes("bki",[(ST+s*1.90+(-.44+.22*i),WY-.02,1.82,.03,.03,1.60,0) for s in(-1,1) for i in range(5)]+[(ST+s*1.90,WY-.03,z,1.06,.03,.04,0) for s in(-1,1) for z in(1.3,2.3)],["iro"],.004)
box("bif",(ST,WY+.6,-.0),(1.7,1.6,.16),"plv",0); box("bin",(ST,WY+.98,1.3),(1.7,.05,2.7),"dkw",0)
LET=[]
for i,(c,x) in enumerate(zip("BANK",(-.93,-.32,.32,.95))): pv=.22 if i==3 else -.20; e=empty("LT%d"%i,(ST+x+pv,WY-.20,3.80)); t=text3d("bl",c,(-pv,0,-.53),.72,"gold" if False else "honL",.05); t.parent=e; LET.append(e)
DL=[]
for s in(-1,1):
    e=empty("DL%d"%s,(ST+s*.78,WY-.02,0)); parent([boxes("dd",[(-s*.385,0,1.31,.765,.07,2.60,0)]+[(-s*.385,-.045,z,.56,.03,h_,1) for z,h_ in((.55,.75),(1.35,.55),(2.12,.70))],["forgd" if False else "door","dkv"],.012),ball("kn",(-s*.68,-.09,1.12),.042,"brass",seg=14)],e); DL.append(e)
CL=9.14
for e,s in zip(DL,(-1,1)): rk(e,[(5.9,(0,0,s*1.75)),(8.62,(0,0,s*1.75)),(CL,(0,0,0)),(CL+.07,(0,0,s*.05)),(CL+.14,(0,0,0)),(31.4,(0,0,0)),(48.9,(0,0,0))],"QUAD")
SG=empty("SG",(ST,WY-.36,2.62)); parent([box("sgb",(0,0,-.62),(1.06,.045,.40),"wht",.012),text3d("sgt","CLOSED",(0,-.028,-.72),.235,"sred",.006)]+[curve("sgr",[(s*.42,0,-.43),(0,0,0)],.007,"iro") for s in(-1,1)],SG); visible(SG,[(CL-.04,C_[4])]+sp(23)); lk(SG,[(CL-.04,(ST,WY-.36,3.05)),(CL+.10,(ST,WY-.36,2.62)),(48.9,(ST,WY-.36,2.62))]); rk(SG,[(CL,(0,0,0)),(CL+.14,(0,.16,0)),(CL+.36,(0,-.12,0)),(CL+.58,(0,.07,0)),(CL+.78,(0,-.03,0)),(46.16,(.03,.20,0)),(46.9,(-.02,.10,0)),(47.6,(.03,.20,0)),(48.3,(-.02,.11,0)),(48.85,(.02,.18,0))])
grove([(x,8.6+(i%3)*1.2,8+(i*7%5)*.9) for i,x in enumerate([ST-15+i*1.7 for i in range(20)])],TN,STREET,2); grove([(x,14+(i%3)*2,14+(i*5%4)) for i,x in enumerate([ST-24+i*2.2 for i in range(24)])],TM_,STREET,3); grove([(x,24+(i%3)*3,20+(i*5%4)*1.5) for i,x in enumerate([ST-36+i*3.0 for i in range(26)])],TF,STREET,4)
def oldcar(name,m="carb"):
    e=empty(name); P=[box("b1",(0,0,.78),(1.55,1.25,.48),m,.08,5),box("b2",(-.18,0,1.34),(1.30,1.22,.72),m,.10,5),box("rf",(-.18,0,1.72),(1.38,1.28,.07),"tyr",.03),box("hd",(1.12,0,.80),(.85,.80,.42),m,.08,5),box("gr",(1.56,0,.80),(.05,.70,.46),"silv",.02),box("rb",(.1,0,.42),(2.6,1.45,.06),"tyr",.02)]+[box("w%d"%i,(x,s*.615,1.38),(.46,.02,.42),"glass",.02) for i,x in enumerate((-.46,.12)) for s in(-1,1)]+[box("ws",(.485,0,1.40),(.02,1.0,.42),"glass",.02)]+[ball("hl",(1.52,s*.50,.95),.11,"lampf",(.6,1,1),16) for s in(-1,1)]
    for x in(-.85,1.18):
        for s in(-1,1): P+=[cyl("ty",(x,s*.68,.36),.36,.13,"tyr",rot=(PI/2,0,0),bev=.03),cyl("ri",(x,s*.75,.36),.22,.02,"ochr",rot=(PI/2,0,0),n=24),cyl("hu",(x,s*.765,.36),.06,.03,"silv",rot=(PI/2,0,0),n=16),lathe("fe",[(.42,-.12),(.44,-.10),(.44,.10),(.42,.12)],m,(x,s*.70,.38),n=28,rot=(PI/2,0,0))]
    parent(P,e); return e
CAR=oldcar("CAR"); lk(CAR,[(5.95,(ST-5.2,.2,0)),(7.38,(ST-3.7,.2,0)),(31.42,(ST+7.7,.9,0)),(34.4,(ST+7.7,.9,0))],"LINEAR"); visible(CAR,sp(2)+sp(16)); snd("car_pass",6.0,.5,dur=1.4)
for i,(k,p,q_,t0) in enumerate(((0,(-.6,-.6),(1.9,.5),5.8),(1,(3.6,1.0),(1.4,.8),5.8),(3,(-3.4,1.3),(-1.6,1.4),5.8))):
    b,a=folk("t2%d"%i,k,ST+p[0],p[1],0,sp(2),arm=(1.6,0,0)); go(b,t0,7.6,(ST+p[0],p[1]),(ST+q_[0],q_[1]),.03,"splash" if i==0 else None,.25,sp(2)[0]); u=inst("u",UMB[i%3],(.18,.28,1.72)); u.parent=b; visible(b,sp(2))
# 3 the only bank closes
S3=sp(3); BA=person("BA","blck","blck",hair="hair2",tie="wine",mus=True,glasses=True); show(BA,S3,smile=[(7,8.0)],frown=[(8.0,10)]); pos(BA,7.45,ST,WY+.38,.0,PI); neutral(BA,7.45); limb(BA,"head",[(7.45,(0,0,.3)),(8.0,(0,0,-.2)),(8.3,(0,0,.25)),(8.55,(0,0,-.2)),(8.9,(-.2,0,0))])
ar(BA,"L",[(7.45,(-.38,.30,1.15)),(8.2,(-.40,.26,1.35)),(8.62,(-.42,.36,1.15)),(9.0,(-.15,.44,1.12))]); ar(BA,"R",[(7.45,(.38,.30,1.15)),(8.2,(.40,.26,1.35)),(8.62,(.42,.36,1.15)),(9.0,(.15,.44,1.12))]); visible(BA["root"],[(7.45,CL)])
W1=person("W1","wine","wine",hat="cloche",hm="wine",skirt=True,hair="hair2"); W2=person("W2","tweed","gry",hat="fedora",hm="tweed"); 
for g,a,b_,t in((W1,(ST-2.0,.1),(ST-.62,1.80),8.85),(W2,(ST+2.3,-.1),(ST+.58,1.70),9.0)): show(g,S3); walk(g,7.3,t,a,b_,step="step_wood",vol=.45,seen=(7.5,9.1)); g["rz"]=g["root"].rotation_euler[2]
for g,x,y in((W1,ST-.62,1.80),(W2,ST+.58,1.70)):
    rz=0.0; rk(g["root"],[(9.02,(0,0,g["rz"])),(9.2,(0,0,rz))]); L=[(9.05,(.2,.3,1.1))]; t=9.36
    while t<9.9: L+=[(t,(.12,.40,1.52)),(t+.09,(.12,.54,1.50)),(t+.18,(.12,.40,1.52))]; t+=.22
    ar(g,"R" if g is W1 else "L",[(a,(p[0] if g is W1 else -p[0],p[1],p[2])) for a,p in L]); lk(g["root"],[(CL,(x,y,0)),(CL+.08,(x,y-.05,.07)),(CL+.18,(x,y-.06,0)),(9.9,(x,y-.06,0))])
for t in(9.46,9.68,9.88): snd("fist",t,.8)
snd("door_close",CL-.02,1.6,pitch=.75); snd("unlock",CL+.24,.7); snd("creak",8.66,.4,pitch=.8)
visible(rain("rnS",ST-5,ST+7.5,-.9,2.2,480,sp(2,3)+sp(16),h=6,seed=2),sp(2,3)+sp(16))
# ========== 4 INSIDE THE BANK ==========
S4=sp(4); boxes("vf",[(BI-3+.6*i,-2+.6*j,-.03,.59,.59,.06,(i+j)%2) for i in range(11) for j in range(8)],["san1","dkw"],.006); stonewall("vw",BI-3,BI+3,0,4.0,2.0,((BI-1.02,BI+1.02,1.02,2.40),),.3); boxes("vwf",[(BI,1.88,.98,2.3,.40,.09,0),(BI,1.90,2.45,2.3,.20,.12,0)]+[(BI+s*1.06,1.90,1.71,.10,.20,1.5,0) for s in(-1,1)],["dkw"],.012); [cyl("vb",(BI-.80+.40*i,2.02,1.71),.017,1.40,"iro",n=12,bev=0) for i in range(5)]
box("vs",(BI,12,3),(24,.1,14),"sky_",0); grove([(BI-5+i*1.1,9+(i%2),5+(i*3%4)*.7) for i in range(10)],TW_,S4,5); grove([(BI-7+i*1.3,11.2,8+(i*3%4)*.7) for i in range(12)],TX,S4,6); rain("rnB",BI-1.5,BI+1.5,2.9,4.6,200,S4,h=3.4,seed=9)
box("vt",(BI,.75,.42),(2.1,1.15,.84),"dkw",.02)
def bundle(): e=empty("bu"); parent([box("b",(0,0,0),(.19,.085,.040),"bill",.004),box("b2",(0,0,0),(.045,.088,.043),"band",.003),box("b3",(-.060,0,.0205),(.030,.045,.002),"billd",0),box("b4",(.060,0,.0205),(.030,.045,.002),"billd",0)],e); return bake("BUN",e)
BUN=bundle(); q=random.Random(7); 
for k in range(9):
    nx,ny=9-k,6-int(k*.62)
    for i in range(nx):
        for j in range(ny): inst("bn",BUN,(BI+(i-(nx-1)/2)*.202+q.uniform(-.01,.01),.80+(j-(ny-1)/2)*.098+q.uniform(-.006,.006),.862+k*.0425),q.uniform(-.09,.09))
for i in range(9): x=BI-.88+.0+.22*i; n=q.randint(4,9); [cyl("cs",(x+q.uniform(-.003,.003),.31+.05*(i%2),.845+.012*k),.040,.011,"silv",n=24,bev=.002) for k in range(n if i!=5 else 0)]
FC=[]
for i,(c,l,h,hm_,x,kk) in enumerate((("tweed","gry","fedora","tweed",-.62,.0),("wine","wine","cloche","wine",-.20,.03),("navyc","gry","flat","gry",.21,.0),("forg","forg","cloche","ochr",.62,.05))):
    g=person("F4%d"%i,c,l,hat=h,hm=hm_,hair="hair2" if i%2 else "hair",skirt=i%2==1,mus=i==2); y=2.42+kk; pos(g,9.97,BI+x,y,.03,PI); neutral(g,9.97); show(g,S4,open=[(9.97,12.25)] if i%2 else [(9.97,9.98)],frown=S4 if not i%2 else [])
    lk(g["root"],[(9.97,(BI+x,y+.10,.03)),(10.4+.1*i,(BI+x,y-.04,.03)),(12.2,(BI+x,y-.07,.03))]); limb(g,"head",[(9.97,(-.2,0,0)),(10.6+.1*i,(-.30,.12*(-1)**i,.15)),(11.3,(-.30,-.10*(-1)**i,-.15)),(12.2,(-.28,.10,0))])
    for k,s in(("L",-1),("R",1)): ar(g,k,[(9.97,(s*.17,.24,1.30)),(10.4+.1*i,(s*.19,.34,1.40)),(11.2,(s*.19,.34,1.46)),(12.2,(s*.19,.34,1.42))])
sb=inst("sb",BUN,(0,0,0),.2); zt=.862+9*.0425; lk(sb,[(9.97,(BI+.05,.76,zt)),(10.95,(BI+.05,.76,zt)),(11.10,(BI+.07,.68,zt+.01)),(11.34,(BI+.10,.52,1.10)),(11.50,(BI+.12,.40,.96)),(11.60,(BI+.15,.33,.95)),(11.70,(BI+.17,.27,.862)),(12.2,(BI+.17,.27,.862))]); rk(sb,[(10.95,(0,0,.2)),(11.10,(.5,0,.3)),(11.34,(2.0,0,.5)),(11.70,(2*PI,0,.12)),(12.2,(2*PI,0,.12))]); snd("paper_money",11.1,.6); snd("book_put",11.70,.6,pitch=1.1); snd("metal_light",10.45,.5,pitch=.8); snd("fist",10.6,.5); snd("fist",11.1,.5)
# ========== 5 HOW DO YOU BUY BREAD ==========
S5=sp(5); BK=person("BK","shirt","lgry",hat="toque",apron="apr",mus=True,hair="hair",length=.9); show(BK,sp(5)+sp(13)+sp(14,15),smile=[(12.2,13.4),(26.95,40)],frown=[(13.4,14.35),(25.2,26.0)],open=[(26.0,26.95)]); pos(BK,12.25,.40,.86,0,PI+.18); neutral(BK,12.25)
WO=person("WO","forg","forg",hat="cloche",hm="ochr",skirt=True,hair="hair2"); show(WO,S5,frown=S5); wx,wy,wr=-.42,-.52,-.55; pos(WO,12.25,wx,wy,0,wr); neutral(WO,12.25)
PUR=empty("PUR"); parent([lathe("pb",[(.02,-.13),(.085,-.10),(.10,-.02),(.075,.05)],"wine",n=24,sy=.55),curve("pc",[(.078*math.cos(a),.043*math.sin(a),.052) for a in[2*PI*i/24 for i in range(24)]],.007,"brass",True)],PUR); PUR.scale=(1.35,)*3; visible(PUR,S5); PP=(-.10,.06,1.36)
lk(PUR,[(12.25,(-.12,-.02,1.24)),(12.55,PP),(12.8,PP),(12.95,(PP[0],PP[1],PP[2]+.05)),(13.1,PP),(13.25,(PP[0],PP[1],PP[2]+.05)),(13.4,PP),(14.3,PP)]); rk(PUR,[(12.25,(0,0,0)),(12.55,(0,2.9,0)),(12.8,(0,3.0,0)),(12.95,(0,2.7,0)),(13.1,(0,3.1,0)),(13.25,(0,2.8,0)),(13.4,(0,3.0,0)),(14.3,(0,3.0,0))])
arw(WO,"R",[(12.25,(-.10,-.08,1.22)),(12.55,(-.10,-.02,1.42)),(12.95,(-.10,-.02,1.47)),(13.1,(-.10,-.02,1.42)),(13.25,(-.10,-.02,1.47)),(13.4,(-.10,-.02,1.42)),(14.3,(-.10,-.02,1.42))],wx,wy,wr); arw(WO,"L",[(12.25,(-.50,-.15,1.05)),(13.5,(-.50,-.15,1.05)),(13.8,(-.58,-.22,1.42)),(14.3,(-.58,-.22,1.42))],wx,wy,wr); limb(WO,"head",[(12.25,(-.2,0,-.2)),(13.3,(-.25,0,-.2)),(13.7,(.15,.1,.1)),(14.3,(.15,.1,.1))])
MO=empty("MO"); mw=[mesh_("mw",[(0,-.018,0),(s*.045,-.034,0),(s*.050,.010,0),(s*.020,.034,0),(0,.014,0)],[(0,1,2,3,4)],"moth") for s in(-1,1)]; parent(mw+[ball("mb",(0,0,0),.009,"tweed",(.7,2,.7),10)],MO); MO.scale=(1.9,)*3; visible(MO,[(12.86,14.35)])
lk(MO,[(12.86,(-.10,.06,1.27)),(13.05,(.02,-.10,1.22)),(13.3,(.20,-.18,1.42)),(13.55,(.05,-.20,1.58)),(13.8,(.22,-.12,1.70)),(14.05,(.08,-.10,1.82)),(14.33,(.22,-.1,2.0))]); rk(MO,[(12.86,(.6,0,0)),(13.4,(.8,.3,.8)),(14.3,(.9,-.2,-.5))])
for o,s in zip(mw,(-1,1)): rk(o,[(12.80+.055*k,(0,s*(-1.0 if k%2 else .5),0)) for k in range(30)],"LINEAR")
BTN=cyl("BTN",(0,0,0),.016,.005,"sblu",n=20,bev=.001); toss(BTN,12.90,14.3,(-.10,.05,1.27),(.10,.02,.0),CZ+.004,.45,(6,3,0),step=1); visible(BTN,[(12.90,14.35)]); snd("coin",13.14,.6,pitch=1.5); snd("cloth",12.5,.5); snd("wings",13.0,.35,pitch=1.6)
LO=inst("LO",LF[0],(0,0,0)); LO.scale=(1.25,1.25,1.1); lk(LO,[(12.25,(.32,.32,1.22)),(13.35,(.32,.32,1.22)),(13.7,(.40,.56,1.26)),(14.3,(.40,.57,1.26))]); rk(LO,[(12.25,(0,0,.1)),(13.35,(0,0,.1)),(13.7,(0,0,-.2)),(14.3,(0,0,-.2))]); visible(LO,S5)
for k,s in(("L",1),("R",-1)): arw(BK,k,[(12.25,(.32+s*.19,.34,1.20)),(13.35,(.32+s*.19,.34,1.20)),(13.7,(.40+s*.19,.55,1.24)),(14.3,(.40+s*.19,.56,1.24))],.40,.86,PI+.18)
limb(BK,"head",[(12.25,(-.2,0,.1)),(13.1,(-.2,0,.15)),(13.6,(-.1,0,.45)),(13.85,(-.1,0,.05)),(14.1,(-.1,0,.5)),(14.3,(-.1,0,.3))])
# ========== 13 THE BAKER BITES THE NOTE ==========
S13=sp(13); pos(BK,25.22,0,.78,0,PI); neutral(BK,25.22); BN=note("BN",s=1.15,hi=True); visible(BN,S13); Tb=26.10; by=.78
H=[(25.22,(0,.40,1.22)),(25.62,(0,.38,1.40)),(25.85,(0,.36,1.44)),(Tb-.04,(.0,.205,1.588)),(Tb+.12,(.0,.205,1.588)),(Tb+.24,(.0,.215,1.565)),(Tb+.36,(.0,.205,1.592)),(Tb+.50,(.0,.215,1.568)),(26.78,(0,.38,1.34)),(27.35,(0,.38,1.34))]
lk(BN,[(t,(-p[0],by-p[1],p[2])) for t,p in H]); rk(BN,[(25.22,(1.15,0,0)),(25.62,(1.35,.12,0)),(25.85,(1.35,-.12,0)),(Tb-.04,(.10,0,0)),(Tb+.12,(.05,0,0)),(Tb+.24,(.16,0,0)),(Tb+.36,(.0,0,0)),(Tb+.50,(.16,0,0)),(26.78,(1.2,0,0)),(27.35,(1.2,.06,0))]); hold2(BK,[(t,(p[0],p[1],p[2]-.01)) for t,p in H],.185)
limb(BK,"head",[(25.22,(-.35,0,0)),(25.62,(-.15,.12,0)),(25.85,(-.15,-.12,0)),(Tb-.04,(0,0,0)),(Tb+.24,(-.12,0,0)),(Tb+.36,(.04,0,0)),(Tb+.5,(-.1,0,0)),(26.78,(-.18,.0,0)),(27.0,(-.10,.14,0)),(27.35,(-.10,.10,0))]); snd("wood_light",Tb,.9,pitch=1.5); snd("creak",Tb+.18,.5,pitch=1.8); snd("wood_light",Tb+.36,.6,pitch=1.7); snd("cloth",25.5,.3)
for i in range(6): o=box("cr",(0,0,0),(.014,.004,.003),"splt",0); toss(o,Tb+.02,27.3,(q.uniform(-.04,.04),by-.26,1.55),(q.uniform(-.5,.5),q.uniform(-.7,-.2),q.uniform(.3,1.0)),CZ+.004,.2,(9,9,9),step=1); visible(o,[(Tb+.02,27.40)])
for x,y,rz in((-.62,.18,.2),(-.55,.34,.1),(.66,.20,-.3)): visible(inst("hlg",LF[0],(x,y,CZ+.07),rz,1.1),S13+S5)
# ========== OFFICE ==========
roomset(OF,"wgr",OFF,win=(-.02,1.95)); counter(OF,.10,2.9)
def shelf(x,y,w,z0,rows,seed,m=("wrd","sblu","visg","ochr","wcr")):
    q=random.Random(seed); L=[(x+s*(w/2+.03),y,z0+rows*.21,.05,.30,rows*.42+.06,5) for s in(-1,1)]
    for r in range(rows+1): L.append((x,y,z0+r*.42,w,.30,.04,5))
    for r in range(rows):
        X=x-w/2+.04
        while X<x+w/2-.09: d=q.uniform(.05,.095); h=q.uniform(.26,.35); L.append((X+d/2,y-.02,z0+.02+r*.42+h/2,d-.006,.22,h,q.randrange(5))); X+=d
    boxes("sh",L,list(m)+["dkw"],.005)
shelf(OF-1.30,2.04,1.1,1.20,3,1); shelf(OF+1.25,2.04,1.1,1.20,3,2); lampc("ol1",OF,.95,2.50,OFF,30)
DC=person("DC","coatw","gry",hat="mirror",hair="hair2",tie="sblu",length=.52,glasses=True); DN=person("DN","wbl" if False else "teal","lgry",hair="hair",mus=True,length=.60); NM=person("NM","shirt","tweed",hat="visor",hair="hair2",tie="wine",length=.9)
parent([chest([(.90,-.13,-.055),(1.10,-.135,-.040),(1.30,-.14,-.050),(1.40,-.12,-.075)],"tweed",.010),chest([(.90,.055,.13),(1.10,.040,.135),(1.30,.050,.14),(1.40,.075,.12)],"tweed",.010)],NM["root"]); pn=cyl("pn",(.108,.03,.150),.007,.15,"ochr",rot=(PI/2-.2,0,0),n=8,bev=.001); pn.parent=NM["head"]
v=[];f=[]; tube(v,f,crom([(-.075,.080,1.47),(-.085,.13,1.36),(-.03,.150,1.22),(.03,.150,1.22),(.085,.13,1.36),(.075,.080,1.47)],8),.0085,8); parent([mesh_("sts",v,f,"blck"),cyl("std",(0,.158,1.19),.026,.014,"silv",rot=(PI/2,0,0),n=20)],DC["root"]); TR3=[(DC,-.60),(DN,.0),(NM,.60)]; TY=.92
parent([lathe("dc",[(.083,1.455),(.092,1.50),(.082,1.535)],"wht",sy=.8)]+[ball("db",(.06,.66*math.sqrt(prad(z)**2-.0036)+.006,z),.012,"wht",seg=8) for z in(.95,1.07,1.19,1.31)],DN["root"])
show(DC,sp(6)+sp(9,10)+sp(14,15)+sp(17,19)+sp(22)+sp(24),smile=[(14,34.6),(36.6,39.3),(48,50)],open=[(34.6,36.6),(45.4,46.16)],frown=[(39.3,45.4)]); show(DN,sp(7)+sp(9,10)+sp(17,19)+sp(22)+sp(24),smile=[(14,34.7),(36.6,39.3),(48,50)],open=[(34.7,36.6),(45.45,46.16)],frown=[(39.3,45.45)]); show(NM,sp(8)+sp(9,12)+sp(17,19)+sp(22)+sp(24),smile=[(14,34.8),(36.6,39.3),(48,50)],open=[(34.8,36.6),(45.5,46.16)],frown=[(39.3,45.5)])
for g,x in TR3: pos(g,14.35,OF+x,TY,0,PI); neutral(g,14.35)
# 6 the doctor listens to his own heart, 7 the dentist holds a tooth, 8 the newspaper man writes
ar(DC,"R",[(14.35,(.10,.30,1.20)),(14.6,(.0,.20,1.26)),(14.8,(.0,.20,1.24)),(15.0,(.0,.20,1.26)),(15.15,(.0,.20,1.24))]); ar(DC,"L",[(14.35,(-.16,.36,1.15)),(15.1,(-.16,.36,1.15))]); limb(DC,"head",[(14.35,(-.25,0,.2)),(14.62,(-.05,0,0)),(14.85,(-.05,.14,0)),(15.1,(-.05,.10,0))]); snd("cloth",14.45,.4)
PLR=empty("PLR"); v=[];f=[]
for s in(-1,1): tube(v,f,crom([(s*.030,0,-.13),(s*.026,0,-.05),(0,0,.0),(-s*.020,0,.035),(-s*.008,0,.075)],6),.008,8)
parent([mesh_("pl",v,f,"silv"),lathe("to",[(.010,-.030),(.016,-.020),(.022,.010),(.026,.030),(.018,.042),(.01,.038)],"tooth",(0,0,.095),n=16)]+[lathe("tr",[(.002,-.040),(.009,-.01),(.010,.0)],"tooth",(s*.011,0,.075),n=10) for s in(-1,1)],PLR); PLR.scale=(1.35,)*3; visible(PLR,sp(7)); PH=[(15.15,(.12,.38,1.34)),(15.38,(.13,.32,1.52)),(15.6,(.13,.32,1.48)),(15.85,(.13,.32,1.52))]; ar(DN,"R",PH); lk(PLR,[(t,(OF-p[0],TY-p[1]-.035,p[2]+.14)) for t,p in PH]); rk(PLR,[(15.15,(0,.5,0)),(15.38,(0,-.1,0)),(15.6,(0,.25,0)),(15.85,(0,-.1,0))]); ar(DN,"L",[(15.15,(-.18,.36,1.15)),(15.85,(-.18,.36,1.15))]); limb(DN,"head",[(15.15,(-.1,0,0)),(15.4,(0,.05,-.3)),(15.85,(0,-.08,-.25))]); snd("metal_light",15.36,.7,pitch=1.4)
def newspaper(name,W=.46,H_=.60,t1="WOODEN",t2="MONEY!",bank=False):
    """stands in the x-z plane, front looks to -y"""
    e=empty(name); q=random.Random(1); L=[(0,0,0,W,.006,H_,0)]; z=-.005; w=W/2-.05
    L+=[(0,-.0045,H_/2-.035,W-.05,.002,.004,1),(0,-.0045,H_*.12,W-.05,.002,.004,1)]
    for c in(-1,0,1):
        for r in range(9): L.append((c*(W-.06)/3,-.0045,-H_*.16-r*.020,(W-.12)/3*(1 if r%4!=3 else .6),.002,.007,1))
    L+=[(c*(W-.06)/3,.0045,H_/2-.05-r*.022,(W-.12)/3*(1 if (r+c)%5!=3 else .6),.002,.008,1) for c in(-1,0,1) for r in range(24) if not(c>=0 and 5<r<14)]+[(.075,.0045,.03,.24,.002,.16,1),(.075,.0055,.03,.22,.002,.14,2)]
    P=[boxes("nw",L,["papr","prt","lgry"],0),text3d("t1",t1,(0,-.004,H_/2-.150),.098,"prt",.001),text3d("t2",t2,(0,-.004,H_/2-.245),.098,"prt",.001)]; n=note("pn",(0,-.006,-.005),(PI/2,0,0),.86); P.append(n) if False else bpy.data.objects.remove(n); P.append(boxes("pc",[(0,-.0045,-.012,.26,.002,.105,1),(0,-.0055,-.030,.15,.002,.055,0),(0,-.0055,.010,.17,.002,.014,0)]+[(-.055+.022*i,-.0065,-.030,.008,.002,.045,1) for i in range(6)],["papr","prt"],0) if bank else boxes("pc",[(0,-.0045,-.012,.26,.002,.105,0),(0,-.0055,-.012,.24,.002,.088,1),(0,-.0065,-.012,.232,.002,.080,0),(.045,-.0078,.004,.10,.002,.018,1),(.045,-.0078,-.028,.10,.002,.012,1)],["hon","prt"],0)); bank or P.append(plate("pt",star_tree(-.070,-.012,.62),.002,"prg",(0,-.0078,0),.0002,rot=(PI/2,0,0)))
    parent(P,e); return bake(name,e)
NP_=newspaper("NEWS"); NQ_=newspaper("NEWS0",t1="BANK",t2="CLOSED",bank=True); n8=inst("n8",NQ_,(0,0,0)); visible(n8,sp(8)); L8=[(15.85,(0,.42,1.10)),(16.10,(0,.38,1.33)),(17.1,(0,.38,1.34))]; lk(n8,[(t,(OF+.60-p[0],TY-p[1]-.02,p[2]-.05)) for t,p in L8]); rk(n8,[(15.85,(-.4,0,0)),(16.1,(-.08,.04,0)),(17.1,(-.08,-.03,0))]); hold2(NM,L8,.21); limb(NM,"head",[(15.85,(-.3,0,0)),(16.15,(-.05,0,0)),(16.6,(-.25,0,0)),(16.88,(.05,.10,0)),(17.1,(.05,.10,0))]); snd("paper",15.95,1.0)
# 9 idea, and an empty cash box
S9=sp(9); TI=17.40
for (g,x),k in zip(TR3,("R","R","R")):
    s=1; d=.06*(x>0)-.05*(x<0); ar(g,"R",[(17.12,(.16,.34,1.10)),(TI-.12+d,(.18,.34,1.14)),(TI+.08+d,(.27,.22,1.76)),(18.05,(.27,.22,1.73)),(18.35,(.18,.36,1.12)),(19.5,(.18,.36,1.10))]); ar(g,"L",[(17.12,(-.16,.34,1.10)),(19.5,(-.16,.34,1.10))]); fg=cyl("fg",(0,.01,-.36),.013,.10,"skin",n=10,bev=.004); fg.parent=g["elR"]; visible(fg,[(17.3,18.2)])
    limb(g,"head",[(17.12,(-.1,0,-.35*(x<0)+.35*(x>0))),(TI-.1,(-.1,0,-.4*(x<0)+.4*(x>0))),(TI+.1,(.06,0,0)),(18.1,(.02,0,0)),(18.5,(-.42,0,-.35*(x<0)+.35*(x>0)) if x else (-.45,0,0)),(18.95,(-.45,0,-.3*(x<0)+.3*(x>0)) if x else (-.45,0,0)),(19.25,(-.05,.10*(1 if x<=0 else -1),0)),(19.5,(-.05,.10*(1 if x<=0 else -1),0))])
    lk(g["root"],[(17.12,(OF+x,TY,0)),(TI+d,(OF+x,TY,0)),(TI+.09+d,(OF+x,TY,.06)),(TI+.2+d,(OF+x,TY,0)),(19.5,(OF+x,TY,0))])
CB=empty("CB"); cl_=empty("cl",(0,.10,.075)); parent([boxes("c1",[(0,0,.006,.34,.21,.012,0),(-.165,0,.04,.012,.21,.08,0),(.165,0,.04,.012,.21,.08,0),(0,-.10,.04,.34,.012,.08,0),(0,.10,.04,.34,.012,.08,0)],["grnI"],.003),cl_],CB); parent([boxes("c2",[(0,-.10,.010,.35,.22,.018,0),(0,-.214,-.012,.05,.012,.05,1)],["grnI","brass"],.004),curve("c3",crom([(-.05,-.10,.018),(-.045,-.10,.05),(.045,-.10,.05),(.05,-.10,.018)],6),.007,"brass")],cl_); visible(CB,S9)
Z9=CZ+.001; lk(CB,[(17.12,(OF,.20,Z9)),(18.42,(OF,.20,Z9)),(18.66,(OF,.14,CZ+.34)),(18.80,(OF,.14,CZ+.38)),(18.94,(OF,.14,CZ+.34)),(19.08,(OF,.14,CZ+.38)),(19.22,(OF,.14,CZ+.34)),(19.5,(OF,.14,CZ+.34))]); rk(CB,[(17.12,(0,0,0)),(18.42,(0,0,0)),(18.68,(2.2,0,0)),(19.5,(2.2,0,0))]); rk(cl_,[(17.12,(0,0,0)),(18.12,(0,0,0)),(18.32,(1.9,0,0)),(19.5,(1.9,0,0))])
for k,s in(("L",-1),("R",1)): arw(DN,k,[(18.12,(OF-s*.20,.32,CZ+.08)),(18.42,(OF-s*.20,.26,CZ+.06)),(18.66,(OF-s*.20,.24,CZ+.36)),(18.80,(OF-s*.20,.24,CZ+.40)),(18.94,(OF-s*.20,.24,CZ+.36)),(19.08,(OF-s*.20,.24,CZ+.40)),(19.22,(OF-s*.20,.24,CZ+.36)),(19.5,(OF-s*.20,.24,CZ+.36))],OF,TY,PI)
bt2=cyl("bt2",(0,0,0),.020,.006,"sred",n=20,bev=.001); toss(bt2,18.78,19.55,(OF+.02,.06,CZ+.28),(.12,-.12,0),CZ+.004,.5,(5,7,0),step=1); visible(bt2,[(18.78,19.58)]); snd("coin",19.03,.9,pitch=1.4); snd("coin",19.25,.5,pitch=1.5); snd("latch",18.14,.8); snd("metal",18.45,.5,pitch=1.3); snd("cloth",TI,.6)
# ========== FOREST ==========
box("ff",(FO,14,-.05),(60,50,.1),"mosg",0); box("fs",(FO,46,10),(110,.1,60),"sky_",0); q=random.Random(12)
for i,(x,y,r) in enumerate(((-1.35,1.75,.26),(1.55,2.3,.30),(-.1,3.6,.28),(-3.0,3.6,.30),(3.2,4.2,.32),(.95,5.4,.27),(-1.9,5.8,.28))):
    lathe("tr",[(r*1.9,-.02),(r*1.35,.12),(r*1.10,.45),(r,1.2),(r*.86,6),(r*.6,13)],"trk",(FO+x,y,0),n=18)
    for k in range(7): z=3.6+k*1.1+q.uniform(-.2,.2); inst("br",TN[k%2],(FO+x,y,z),q.random()*6,3.3-.18*k)
grove([(FO-9+i*1.25+q.uniform(-.4,.4),8.5+(i%3)*1.3,7.5+(i*7%5)*.8) for i in range(15)],TN,FOR,6); grove([(FO-15+i*1.7,14+(i%3)*1.6,12+(i*5%4)) for i in range(19)],TM_,FOR,7); grove([(FO-26+i*2.4,25+(i%3)*2,19+(i*5%4)) for i in range(23)],TF,FOR,8)
v=[];f=[]
for i in range(130):
    x,y=q.uniform(-4,4),q.uniform(-1.6,7)
    if y<1.0 and abs(x)<1.25: continue
    for k in range(6):
        a=2*PI*k/6+q.random(); l=q.uniform(.22,.42); b=len(v); c,s=math.cos(a),math.sin(a); P=[(0,.02,.0),(.5,.045,.62),(1,.004,.35)]
        for u,w,z in P: v+=[(FO+x+c*l*u-s*w,y+s*l*u+c*w,z*l),(FO+x+c*l*u+s*w,y+s*l*u-c*w,z*l)]
        f+=[(b,b+1,b+3,b+2),(b+2,b+3,b+5,b+4)]
mesh_("fe",v,f,"fern"); S10=sp(10); KX,KY=-1.35,1.75
for (g,x),y,rz in zip(TR3,(.35,.10,.45),(-.12,0,.30)): pos(g,19.58,FO+x*1.05,y,0,rz); neutral(g,19.58); limb(g,"head",[(19.58,(-.05,0,0)),(20.0,(.0,0,0)),(20.55,(.55,0,0)),(21.3,(.62,0,0))]); ar(g,"L",[(19.58,(-.24,.10,.92)),(21.4,(-.24,.10,.92))]); ar(g,"R",[(19.58,(.24,.10,.92)),(21.4,(.24,.10,.92))])
ar(DN,"R",[(19.58,(.24,.10,.92)),(20.35,(.24,.10,.92)),(20.65,(.30,.38,1.62)),(21.4,(.30,.38,1.66))]); ar(NM,"R",[(19.58,(.24,.10,.92)),(20.3,(.24,.10,.92)),(20.7,(.33,.22,1.80)),(20.85,(.20,.14,1.80)),(21.4,(.20,.14,1.80))]); snd("birds",19.7,.3,dur=1.5) if False else snd("twig",19.9,.5); snd("step_grass",20.2,.4)
rain("rnF",FO-2.6,FO+2.6,-1.2,4.5,200,S10,h=8,seed=14)
# 24 a few trees: three proud men and one fir cone
S24=sp(24)
for (g,x),y,rz in zip(TR3,(.75,.35,.95),(PI+.15,PI,PI-.15)): pos(g,48.90,FO+x*1.05,y,0,rz); neutral(g,48.90); limb(g,"head",[(48.90,(-.05,0,0)),(49.3,(.02,.08,0)),(50.0,(.02,-.06,0))])
arw(DC,"R",[(48.9,(FO-1.00,1.20,1.45)),(49.2,(FO-1.00,1.32,1.45)),(49.4,(FO-1.00,1.20,1.48)),(49.6,(FO-1.00,1.32,1.45)),(50.0,(FO-1.00,1.30,1.45))],FO-.63,.75,PI+.15); ar(DC,"L",[(48.9,(-.24,.10,.92)),(50,(-.24,.10,.92))]); ar(DN,"L",[(48.9,(-.17,.26,1.12)),(50,(-.17,.26,1.12))]); ar(DN,"R",[(48.9,(.17,.26,1.14)),(49.62,(.17,.26,1.14)),(49.8,(.10,.10,1.80)),(50,(.10,.10,1.80))])
ar(NM,"L",[(48.9,(-.30,.22,1.60)),(49.2,(-.30,.24,1.66)),(49.6,(-.30,.24,1.62)),(50,(-.30,.24,1.66))]); ar(NM,"R",[(48.9,(.24,.10,.92)),(50,(.24,.10,.92))])
FC_=lathe("FC",[(.004,-.055),(.024,-.040),(.034,-.010),(.028,.025),(.010,.050)],"tweed",n=14); FC_.scale=(1.2,)*3; hx,hy=FO,.35; lk(FC_,[(48.9,(hx,hy-.02,4.2)),(49.08,(hx,hy-.02,3.6)),(49.52,(hx,hy-.02,1.86)),(49.66,(hx+.10,hy-.18,2.02)),(49.80,(hx+.20,hy-.32,1.6)),(50.0,(hx+.26,hy-.42,.6))],"LINEAR"); rk(FC_,[(48.9,(0,0,0)),(50,(9,4,0))],"LINEAR"); visible(FC_,S24); snd("wood_light",49.52,.9); snd("fist",49.2,.3)
# ========== WORKSHOP ==========
roomset(WK,"wcr",WORK,win=(-.85,1.95),floor="plv"); lampc("wl1",WK-.1,.9,2.55,WORK,30)
S11=sp(11); boxes("wb",[(WK,.25,.70,2.3,.80,.09,0)]+[(WK+a*1.0,.25+b*.3,.33,.11,.11,.66,0) for a in(-1,1) for b in(-1,1)]+[(WK,.25,.20,2.1,.6,.05,0)],["plk"],.012) and None
wbn=[o for o in bpy.data.objects if o.name.startswith("wb")]; [visible(o,S11) for o in wbn]
LX,LY,LZ=WK,.18,.965; R_=.21; tp=.10; a0=math.asin(tp/R_); O=[(R_*math.cos(a),R_*math.sin(a)) for a in[PI-a0+(PI+2*a0)*i/36 for i in range(37)]]
lg=plate("lg",[O],1.10,"trk",(LX,LY,LZ),.004,rot=(PI/2,0,PI/2)); fw=math.sqrt(R_**2-tp**2)*2; top=box("tp",(LX,LY,LZ+tp),(1.09,fw-.03,.02),"honL",.003); ends=[plate("en",[[(p[0]*.90,min(p[1]*.90,tp-.012)) for p in O]],.012,"honL",(LX+s*.552,LY,LZ),.002,rot=(PI/2,0,PI/2)) for s in(-1,1)]; rg=[curve("rg",[(LX+.562,LY+r*math.cos(a),LZ+min(tp-.02,r*math.sin(a))) for a in[2*PI*i/40 for i in range(40)]],.003,"prt",True) for r in(.05,.10,.145)]
for o in[lg,top]+ends+rg: visible(o,S11)
PL=empty("PL"); parent([box("p1",(0,0,.035),(.30,fw+.05,.06),"dkw",.014),box("p2",(0,0,.075),(.05,fw+.02,.13),"silv",.004,rot=(0,-.55,0)),box("p3",(-.0,0,.045),(.31,.05,.065),"brass",.008)]+[cyl("ph",(s*.17,0,.10),.020,.26,"plk",rot=(PI/2,0,0),n=16) for s in(-1,1)],PL); visible(PL,S11)
STK=[(21.52,22.02),(22.16,22.62),(22.76,23.20)]; Zt=LZ+tp+.012; L=[(21.42,(LX+.30,LY,Zt))]
for a,b in STK: L+=[(a,(LX+.30,LY,Zt)),(b,(LX-.30,LY,Zt)),(b+.03,(LX-.30,LY,Zt+.05)),(min(b+.13,23.24),(LX+.30 if b<23 else LX-.30,LY,Zt+(.05 if b<23 else .05)))]
lk(PL,L); pos(NM,21.42,WK+.02,.80,0,PI); neutral(NM,21.42)
for k,s in(("L",1),("R",-1)): arw(NM,k,[(t,(p[0]+s*.17,LY+.10,p[2]+.14)) for t,p in L],WK+.02,.80,PI)
lk(NM["root"],[(t,(WK+.02+(p[0]-LX)*.55,.80,0)) for t,p in L]); rk(NM["root"],[(t,(-.14,(p[0]-LX)*-.25,PI)) for t,p in L]); limb(NM,"head",[(21.42,(-.45,0,0)),(23.2,(-.42,0,0))]); mouth(NM,smile=[(14,34.8),(36.6,39.3),(48,50)],open=[(34.8,36.6),(45.5,46.16)],frown=[(39.3,45.5)])
def curl(seed,W_=.17,turns=1.1,r0=.12):
    v=[];f=[]; n=26
    for i in range(n+1):
        u=i/n; a=u*turns*2*PI; r=r0*(1-.45*u); x=-r*math.sin(a); z=r0-r*math.cos(a)
        for j in range(3): v.append((x,(j/2-.5)*W_+.05*u,z))
    for i in range(n):
        for j in range(2): k=i*3+j; f.append((k,k+1,k+4,k+3))
    return mesh_("cu",v,f,"hon")
for i,(a,b) in enumerate(STK):
    o=curl(i); lk(o,[(a+.03,(LX+.26,LY,Zt+.09)),(b,(LX-.26,LY,Zt+.10)),(b+.14,(LX-.36,LY-.30,Zt+.30)),(b+.42,(LX-.46+.16*i,LY-.42,.86))]); sk(o,[(a+.03,(.05,.6,.05)),(b,(1,1,1)),(b+.4,(1,1,1))]); rk(o,[(a,(0,0,0)),(b,(0,0,0)),(b+.42,(1.5,.5,.8))]); visible(o,[(a+.03,C_[12])]); snd("saw",a,.55,dur=b-a,pitch=1.25) if False else snd("wood_light",a,.5); snd("paper",a+.12,1.0,pitch=.8)
FLT=inst("FLT",NB_,(0,0,0)); FLT.scale=(1.0,1.15,.2); lk(FLT,[(22.02,(WK+.45,-.35,1.95)),(22.45,(WK+.10,-.75,1.66)),(22.85,(WK+.32,-.95,1.48)),(23.25,(WK+.12,-1.0,1.46))]); rk(FLT,[(22.02,(1.0,.5,0)),(22.45,(1.35,-.35,.2)),(22.85,(.9,.35,-.1)),(23.25,(1.3,-.3,.2))]); visible(FLT,[(22.02,C_[12])])
for i in range(16): t=21.55+i*.1; o=inst("sv",NB_,(0,0,0)); o.scale=(.10,.12,.2); toss(o,t,min(t+1.2,23.24),(LX+.2-.4*((t-21.5)%.6)/.6,LY-.12,Zt+.06),(q.uniform(-.8,.3),q.uniform(-1.5,-.5),q.uniform(.6,1.6)),.752,.15,(8,9,3)); visible(o,[(t,C_[12])])
# ---------- the press: the lid with the letters closes on the wood ----------
def press(x,y,spans,z=.95,colr="grnI"):
    P=[boxes("pb",[(x,y,z-.06,.80,.60,.10,0),(x,y,z-.004,.60,.40,.014,1)]+[(x+s*.40,y+.02,z/2-.06,.10,.52,z-.12,0) for s in(-1,1)]+[(x,y+.10,.30,.76,.12,.12,0),(x,y,.05,1.0,.72,.09,0)]+[(x+s*.40,y+.30,z+.08,.09,.14,.32,0) for s in(-1,1)],[colr,"plk"],.016),cyl("pa",(x,y+.32,z+.20),.030,1.24,"silv",rot=(0,PI/2,0),n=18)]+[box("pg",(x,y-.302,z-.06),(.62,.006,.035),"brass",.002)]
    LD=empty("LD",(x,y+.32,z+.20)); parent([box("l1",(0,-.34,-.115),(.62,.50,.075),colr,.018),box("l2",(0,-.34,-.160),(.46,.26,.022),"prt",.004),box("l3",(0,-.05,-.05),(.16,.14,.14),colr,.02)]+[box("l4",(s*.26,-.30,-.06),(.05,.44,.06),"brass",.01) for s in(-1,1)]+[box("lx",(-.06+.035*i,-.34+.05*(j-1),-.173),(.022,.030,.006),"silv",.001) for i in range(5) for j in range(3)],LD)
    WH=empty("WH",(x+.60,y+.32,z+.20)); parent([lathe("w1",[(.34,-.035),(.40,-.035),(.40,.035),(.34,.035),(.34,-.034)],colr,n=44,rot=(0,PI/2,0)) if False else None] if False else [curve("w1",[(0,.37*math.cos(a),.37*math.sin(a)) for a in[2*PI*i/40 for i in range(40)]],.030,colr,True),cyl("w2",(0,0,0),.055,.10,"brass",rot=(0,PI/2,0),n=20)]+[cyl("w3",(0,.18*math.cos(a),.18*math.sin(a)),.016,.36,colr,rot=(PI/2-a if False else a-PI/2,0,0),n=10,bev=0) for a in[2*PI*i/6 for i in range(6)]]+[cyl("w4",(.08,.37,0),.018,.14,"plk",rot=(0,PI/2,0),n=12)],WH)
    [visible(o,spans) for o in P+[LD,WH]]; return LD,WH
def stamp(LD,WH,L,a0=0):
    """L=[(second, open 0..1)]"""
    rk(LD,[(t,(-1.62*u,0,0)) for t,u in L],"SINE"); a=a0; K=[(L[0][0],(a,0,0))]
    for (t,u),(t2,u2) in zip(L,L[1:]): a-=2.6*abs(u2-u); K.append((t2,(a,0,0)))
    rk(WH,K)
SPR=sp(12)+sp(18); PX,PY,PZ=WK+.05,.42,.95; LD,WH=press(PX,PY,SPR); T1=23.94
RU=[36.70+.30*i for i in range(9)]; L=[(23.30,1),(23.48,1),(T1,0),(T1+.10,0),(T1+.42,1),(25.2,1)]
for t in RU: L+=[(t,1 if t==RU[0] else .75),(t+.12,0),(t+.27,.75)]
stamp(LD,WH,L+[(39.4,.75)]); nb=inst("nb",NB_,(PX,PY-.02,PZ+.008)); nb.scale=(1.35,)*3; visible(nb,[(23.30,T1+.05)]); np1=inst("np1",NH,(0,0,0)); np1.scale=(1.35,)*3; visible(np1,[(T1+.05,C_[13])])
a_=(PX,PY-.02,PZ+.008); lk(np1,[(T1,a_),(24.46,a_),(24.85,(PX-.02,PY-.48,PZ+.34)),(25.2,(PX-.02,PY-.52,PZ+.36))]); rk(np1,[(T1,(0,0,0)),(24.46,(0,0,0)),(24.85,(.95,0,0)),(25.2,(.98,.05,0))])
hp=hand("hp","shirt"); hp.scale=(.95,)*3; pk=lambda t,p:(t,(p[0]+.20,p[1],p[2]+.01)); rk(hp,[(23.3,(0,-.2,-.35)),(24.46,(0,-.2,-.35)),(24.85,(.5,-.15,-.35)),(25.2,(.5,-.15,-.35))]); lk(hp,[(24.12,(PX+1.0,PY-.75,PZ+.5)),pk(24.40,a_),pk(24.46,a_),pk(24.85,(PX-.02,PY-.48,PZ+.34)),pk(25.2,(PX-.02,PY-.52,PZ+.36))]); visible(hp,[(24.12,C_[13])])
pos(NM,23.30,WK-.66,.86,0,PI-.55); neutral(NM,23.30); limb(NM,"head",[(23.30,(-.35,0,0)),(24.3,(-.35,0,0)),(24.6,(-.2,.08,0)),(25.2,(-.2,-.05,0))]); arw(NM,"L",[(23.30,(PX-.36,.62,1.62)),(23.48,(PX-.36,.62,1.62)),(T1,(PX-.36,.42,1.16)),(T1+.1,(PX-.36,.42,1.16)),(T1+.42,(PX-.40,.66,1.55)),(25.2,(PX-.40,.66,1.5))],WK-.66,.86,PI-.55); ar(NM,"R",[(23.30,(.2,.16,.98)),(25.2,(.2,.16,.98))]); snd("metal_heavy",T1,1.5,pitch=.8); snd("wood_heavy",T1+.01,.9); snd("creak",23.5,.5,pitch=1.2); snd("creak",T1+.14,.4,pitch=1.4); snd("wood_light",24.5,.7,pitch=1.3)
# 18 ten thousand more
S18=sp(18); q=random.Random(33)
for i,t in enumerate(RU): snd("metal_heavy",t+.12,1.0,pitch=.9+.02*i); snd("wood_light",t+.24,.7,pitch=1.2)
PIL=empty("PIL"); pp=[note("p",(q.uniform(-1.15,1.15),q.uniform(-.75,.55),q.uniform(-.05,.06)),(q.uniform(-.4,.4),q.uniform(-.4,.4),q.uniform(0,6.3)),1.45) for i in range(170)]+[box("pb",(0,-.1,-.62),(2.3,1.2,1.1),"hon",.1)]; parent(pp,PIL); PILm=bake("PILm",PIL); PIL=bpy.data.objects.new("PILo",PILm); C.objects.link(PIL); lk(PIL,[(36.66,(WK,-.62,.02)),(39.3,(WK,-.62,.62))],"LINEAR"); visible(PIL,S18)
for i in range(80):
    t=36.45+i*.033; o=note("fl",s=1.45,hi=i%4==0); vv=(q.uniform(-1.5,1.5),q.uniform(-2.4,-.7),q.uniform(2.0,3.7)); fl_=.05+.60*max(0,min(1,(t+.5-36.66)/2.64)); toss(o,t,39.34,(PX+q.uniform(-.2,.2),PY-.30,PZ+.12),vv,fl_,.05,(q.uniform(-9,9),q.uniform(-9,9),4)); visible(o,[(max(t,36.66),C_[19])])
for g,x,rz in((DC,-.80,PI-.25),(DN,1.02,PI+.3),(NM,.10,PI)):
    y=1.05 if g is NM else 1.0; pos(g,36.66,WK+x,y,0,rz); neutral(g,36.66); hop(g,36.7,39.3,.09,.40+.03*(x>0)); L=[(36.66,(.30,.22,1.60))]; Q=[(36.66,(-.30,.22,1.60))]; t=36.85+.1*(x>0)
    while t<39.2: L+=[(t,(.30,.20,1.84)),(t+.20,(.34,.24,1.55))]; Q+=[(t+.08,(-.30,.20,1.84)),(t+.28,(-.34,.24,1.55))]; t+=.42
    ar(g,"R",L); ar(g,"L",Q); limb(g,"head",[(36.66,(.05,.08,0)),(37.4,(.05,-.10,0)),(38.2,(.05,.10,0)),(39.3,(.05,-.08,0))])
# ========== 14, 15 THE PROMISE, seen from the side ==========
roomset(SW,"wmo",SIDE,win=(.0,1.95)); shelf(SW-1.45,2.04,1.1,1.20,3,5); shelf(SW+1.40,2.04,1.1,1.20,3,6); lampc("ql1",SW,1.15,2.45,SIDE,24)
boxes("qa",[(SW,.45,.965,.62,1.5,.07,0),(SW,.45,.47,.48,1.36,.92,0)]+[(SW+(-.15+.15*i),-.235,.48,.13,.03,.74,0) for i in range(3)],["dkw"],.012)
XL,XR,YY=SW-.68,SW+.68,.12; pos(BK,27.40,XL,YY,0,-PI/2); neutral(BK,27.40); pos(DC,27.40,XR,YY,0,PI/2); neutral(DC,27.40)
lk(BK["root"],[(27.40,(XL-.10,YY,0)),(27.85,(XL+.18,YY,0)),(28.6,(XL+.18,YY,0)),(28.75,(XL,YY,0)),(31.4,(XL,YY,0))]); lk(DC["root"],[(27.40,(XR+.10,YY,0)),(27.85,(XR-.18,YY,0)),(28.6,(XR-.18,YY,0)),(28.75,(XR,YY,0)),(31.4,(XR,YY,0))])
Y1=.12; HS=[(27.40,1.12),(27.86,1.20),(28.02,1.26),(28.16,1.16),(28.30,1.26),(28.44,1.16),(28.58,1.24),(28.70,1.20)]
for g,s,X in((BK,-1,XL+.18),(DC,1,XR-.18)):
    k="R"; ar(g,k,[(27.40,((.12 if k=="R" else -.12),.34,1.10))]); arw(g,k,[(27.40,(X-s*.36,Y1,1.12))]+[(t,(SW+s*.030,Y1,z)) for t,z in HS[1:]],X,YY,-PI/2 if g is BK else PI/2)
    k2="L"; ar(g,k2,[(27.40,((-.22 if k2=="L" else .22),.12,.95)),(28.7,((-.22 if k2=="L" else .22),.12,.95))])
limb(BK,"head",[(27.4,(-.05,0,0)),(28.1,(.0,.05,0)),(28.7,(-.1,0,0)),(28.76,(-.25,0,0)),(29.6,(-.35,0,0)),(30.2,(-.3,0,0)),(30.8,(.0,0,-.25)),(31.4,(.0,.06,-.3))]); limb(DC,"head",[(27.4,(-.05,0,0)),(28.1,(.0,-.05,0)),(28.7,(-.1,0,0)),(28.76,(-.25,0,0)),(29.8,(-.35,0,0)),(30.6,(-.1,0,.2)),(31.4,(-.05,-.06,.25))]); snd("fist",27.88,.6,pitch=1.2); snd("cloth",28.1,.4)
S15=sp(15); W15=note("W15",s=1.05,hi=True); visible(W15,S15); G15=empty("G15"); parent([boxes("gg",[(0,0,0,.30,.135,.006,0),(0,0,.0035,.27,.112,.002,1),(0,0,.0048,.26,.102,.002,0),(-.09,0,.006,.045,.06,.002,1),(.09,0,.006,.045,.06,.002,1)],["bill","billd"],.001),cyl("gc",(0,0,.0055),.036,.003,"billd",n=30,bev=0),text3d("gt","$",(0,-.022,.0065),.062,"band",.0008,rot=(0,0,0))],G15); visible(G15,S15); ZZ=1.006
A15=(SW-.14,-.12,ZZ); B15=(SW+.15,-.12,ZZ); A2=(SW+.14,.12,ZZ); B2=(SW-.12,.12,ZZ)
wl=[(28.75,(XL+.40,-.12,1.28)),(29.02,(XL+.44,-.12,1.30)),(29.22,A15),(29.38,A15),(29.70,B15),(31.4,B15)]; lk(W15,wl); rk(W15,[(28.75,(1.0,.15,0)),(29.02,(1.0,-.1,0)),(29.22,(0,0,.05)),(29.7,(0,0,-.04)),(31.4,(0,0,-.04))])
gl_=[(28.75,(XR-.42,.30,1.22)),(29.75,(XR-.42,.30,1.22)),(30.02,A2),(30.10,A2),(30.42,B2),(30.60,B2),(30.86,(XL+.44,.05,1.44)),(31.10,(XL+.40,.05,1.50)),(31.4,(XL+.40,.05,1.48))]; lk(G15,gl_); rk(G15,[(28.75,(.9,0,0)),(29.75,(.9,0,0)),(30.02,(0,0,.05)),(30.6,(0,0,.0)),(30.86,(1.35,.10,0)),(31.10,(1.35,-.10,0)),(31.4,(1.35,.08,0))])
arw(BK,"R",[(t,(p[0]-.15,p[1],p[2]+.03)) for t,p in wl[:4]]+[(29.7,(SW-.10,-.12,1.04))]+[(30.0,(SW-.35,-.10,1.06)),(31.4,(SW-.38,-.10,1.06))],XL,YY,-PI/2); arw(BK,"L",[(28.75,(XL+.32,.34,1.06)),(30.2,(XL+.36,.30,1.06)),(30.56,(B2[0]-.14,.16,1.04)),(30.62,(B2[0]-.14,.16,1.04)),(30.86,(XL+.31,.07,1.42)),(31.10,(XL+.27,.07,1.48)),(31.4,(XL+.27,.07,1.46))],XL,YY,-PI/2)
arw(DC,"R",[(t,(p[0]+.15,p[1]+.02,p[2]+.03)) for t,p in gl_[:4]]+[(30.42,(B2[0]+.16,.16,1.04)),(30.7,(SW+.34,.24,1.07)),(31.4,(SW+.36,.24,1.07))],XR,YY,PI/2); arw(DC,"L",[(28.75,(XR-.34,-.10,1.08)),(29.45,(XR-.34,-.10,1.08)),(29.75,(B15[0]+.13,-.10,1.05)),(31.4,(B15[0]+.13,-.10,1.05))],XR,YY,PI/2)
snd("wood",29.22,1.1,pitch=1.2); snd("wood_light",29.40,.6); snd("paper_money",30.02,.9); snd("card_slide",30.12,.8); snd("paper_money",30.75,.7)
# ========== 16 WOODEN MONEY! ==========
S16=sp(16); BOY=person("BOY","navyc","tweed",hat="flat",hm="tweed",hair="hair2",tie="wine",length=.80); BOY["root"].scale=(.86,)*3; bx,by_=ST+4.9,.25; show(BOY,S16,open=S16); pos(BOY,31.42,bx,by_,0,PI); neutral(BOY,31.42); TW=33.18
N16=inst("N16",NP_,(0,0,0)); N16.parent=BOY["root"]; sk(N16,[(31.42,.95),(TW-.10,.95),(TW+.16,1.32),(34.3,1.36)]); visible(N16,S16); HB=[(31.42,(0,.36,1.10)),(31.9,(0,.36,1.16)),(TW-.16,(0,.36,1.12)),(TW+.14,(0,.30,1.60)),(33.7,(0,.30,1.55)),(34.3,(0,.30,1.60))]
HB=[(31.42,(.05,.36,1.18)),(31.62,(-.05,.36,1.26)),(31.86,(.05,.36,1.18)),(32.1,(-.05,.36,1.26)),(32.34,(.05,.36,1.18)),(32.6,(-.03,.36,1.24)),(TW-.14,(0,.38,1.20)),(TW+.12,(0,.38,1.12)),(33.6,(0,.40,1.08)),(34.3,(0,.41,1.10))]
lk(N16,[(t,(p[0],p[1]+.03,p[2]-.08)) for t,p in HB]); rk(N16,[(31.42,(0,.12,0)),(31.62,(0,-.12,0)),(31.86,(0,.12,0)),(32.1,(0,-.12,0)),(32.34,(0,.12,0)),(32.6,(0,0,0)),(TW-.14,(.2,0,0)),(TW+.02,(.1,0,PI/2)),(TW+.14,(0,0,PI)),(34.3,(0,.03,PI))],"SINE"); hold2(BOY,HB,.235)
hop(BOY,31.42,34.3,.10,.42); limb(BOY,"head",[(31.42,(.1,0,.2)),(32.0,(.1,0,-.3)),(32.6,(.1,0,.3)),(33.2,(.12,.05,0)),(34.3,(.12,-.05,0))])
for i in range(16):
    t=31.2+i*.17; o=inst("nf",NP_,(0,0,0)); o.scale=(.8,)*3; s=1 if i%2 else -1; toss(o,t,34.38,(bx+s*.35,by_+.30,1.3),(s*q.uniform(.5,1.7),q.uniform(-.2,1.1),q.uniform(3.0,4.6)),.04,0,(q.uniform(-4,4),q.uniform(-5,5),q.uniform(-5,5))); visible(o,[(max(t,31.42),34.38)])
for i,(k,x0,y0,x,y) in enumerate(((0,-2.6,1.5,-1.0,1.05),(3,2.8,1.4,1.05,1.0),(4,-3.6,.9,-1.55,.45),(1,3.8,.6,1.65,.40),(2,-1.5,2.0,-.45,1.55),(5,1.6,2.1,.50,1.60))):
    b,a=folk("r16%d"%i,k,bx+x0,by_+y0,0,S16); t1=32.3+.12*i; go(b,31.2,t1,(bx+x0,by_+y0),(bx+x,by_+y),.05,"splash" if i in(0,3) else None,.3,S16[0]); rz=math.atan2(-y-.5,-x)-PI/2; rk(b,[(t1+.02,b.rotation_euler[:]),(t1+.2,(0,0,rz))]); L=[(31.3,(.4,0,0)),(t1,(.4,0,0))]; t=t1+.25+.05*i
    while t<34.2: L+=[(t,(2.6,0,0)),(t+.22,(2.1,0,0))]; t+=.44
    rk(a,L)
snd("paper",31.6,.8); snd("paper",32.1,.7); snd("paper",TW,1.2); snd("paper",32.8,.5)
# ========== 17 THE WHOLE WORLD WANTS SOME ==========
S17=sp(17)
def envmesh(i): e=empty("en"); c=[("sred","sblu"),("visg","ochr"),("sblu","sred")][i]; parent([boxes("e",[(0,0,0,.24,.145,.007,0),(.085,.040,.0045,.045,.050,.003,1),(.085,.040,.0065,.026,.030,.003,2)]+[(-.02,.0-.022*k,.0045,.10-.02*k,.006,.002,3) for k in range(3)]+[(s*(.114),-.06+.024*k,.004,.010,.012,.002,1+k%2) for s in(-1,1) for k in range(6)],["envc",c[0],c[1],"prt"],0)],e); return bake("ENV%d"%i,e)
ENV=[envmesh(i) for i in range(3)]; q=random.Random(41)
for (g,x),d in zip(TR3,(.0,.1,.2)): pos(g,34.38,OF+x,TY,0,PI); neutral(g,34.38); L=[];Q=[]; t=34.38
[ar(g,k,[(34.38,(s*.2,.34,1.10)),(34.8+d,(s*.30,.30,1.45)),(35.3+d,(s*.34,.26,1.72)),(35.7+d,(s*.28,.28,1.60)),(36.1+d,(s*.34,.24,1.78)),(36.6,(s*.30,.26,1.68))]) for (g,x),d in zip(TR3,(0,.1,.2)) for k,s in(("L",-1),("R",1))]
for (g,x),d in zip(TR3,(0,.1,.2)): limb(g,"head",[(34.38,(-.1,0,.3)),(34.7+d,(.25,0,0)),(35.2+d,(.05,.12,0)),(35.8,(.12,-.12,.2)),(36.6,(.12,.1,-.1))])
MH_=lambda x,y:.50*max(0,1-abs(x/1.32)**3)*max(0,1-abs((y-.10)/.50)**2.6)
EP=empty("EP"); v=[(-1.3+2.6*a/30,-.38+.96*b/14,MH_(-1.3+2.6*a/30,-.38+.96*b/14)-.03) for b in range(15) for a in range(31)]; mnd=mesh_("mnd",v,[(b*31+a,b*31+a+1,(b+1)*31+a+1,(b+1)*31+a) for b in range(14) for a in range(30)],"envc"); EE=[]
for i in range(430):
    x,y=q.uniform(-1.2,1.2),q.uniform(-.34,.50); o=inst("e",ENV[i%3],(x,y,MH_(x,y)+q.uniform(-.02,.03))); sx=(MH_(x+.05,y)-MH_(x-.05,y))/.1; sy=(MH_(x,y+.05)-MH_(x,y-.05))/.1; o.rotation_euler=(math.atan(sy)*.8+q.uniform(-.25,.25),-math.atan(sx)*.8+q.uniform(-.25,.25),q.uniform(0,6.3)); EE.append(o)
parent([mnd]+EE,EP)
EPm=bake("EPm",EP); EP=bpy.data.objects.new("EPo",EPm); C.objects.link(EP); EP.location=(OF,.0,CZ); keys(EP,"scale",[(34.38,(1,1,.06)),(34.75,(1,1,.12)),(36.6,(1,1,1))]); visible(EP,S17)
for i in range(130):
    t=34.0+i*.0195; T_=.62; x,y=OF+q.uniform(-1.0,1.0),q.uniform(-.25,.42); h1=CZ+.04+MH_(x-OF,y)*(.12+.88*max(0,min(1,(t+T_-34.75)/1.85))); o=inst("ev",ENV[i%3],(0,0,0)); o.scale=(1.05,)*3; flut(o,t,t+T_,(x+q.uniform(-.2,.2),y,3.0),(x,y,h1),i+200,amp=.08,turn=2.5,flat=q.uniform(0,6)); lk(o,[(t+T_+.01,(x,y,h1)),(36.62,(x,y,h1+.0))]) if False else None; visible(o,[(max(t,34.38),min(t+T_+.03,C_[18]))])
for i in range(9): snd("paper",34.5+i*.23,.9,pitch=.85+.07*(i%4))
for i in range(5): snd("book_put",34.7+i*.4,.5,pitch=1.2)
# ========== 19 SCARY ==========
S19=sp(19)
for (g,x),d in zip(TR3,(0,.07,.14)): 
    pos(g,39.36,OF+x*.86,TY-.10,0,PI); neutral(g,39.36); k=1 if x<0 else -1; lk(g["root"],[(39.36+j*.09,(OF+x*.86+(.008 if j%2 else -.008),TY-.10,0)) for j in range(22)]); limb(g,"head",[(39.36,(-.05,0,.25*(x>0)-.25*(x<0))),(39.9+d,(-.05,0,.25*(x>0)-.25*(x<0))),(40.25+d,(.0,0,-.5)),(40.8,(.0,0,-.52)),(41.3,(-.06,0,-.5))])
    for a,s in(("L",-1),("R",1)): ar(g,a,[(39.36,(s*.13,.30,1.20)),(39.9,(s*.08,.25,1.44)),(40.05,(s*.08,.25,1.46)),(40.2,(s*.08,.25,1.43)),(40.35,(s*.08,.25,1.46)),(40.5,(s*.08,.25,1.43)),(41.3,(s*.08,.25,1.45))])
    for j in range(3): dr=ball("dr",(0,0,0),.013,"sweat",(1,1,1.6),12); a=(-.55,.45,.0)[j]; px=.112*math.sin(a); py=.108*math.cos(a); t=39.55+.45*j+d; dr.parent=g["head"]; lk(dr,[(t,(px,py+.004,.165)),(t+.5,(px*1.02,py+.010,.10)),(t+.75,(px*1.02,py+.03,.0)),(t+1.0,(px,py+.05,-.25))],"QUAD"); sk(dr,[(t,.2),(t+.2,1),(t+1,1)]); visible(dr,[(t,min(t+.95,C_[20]))])
snd("drip",40.3,.7); snd("drip",40.8,.6); snd("breath",39.6,.7,pitch=.9); snd("step_wood",40.15,.5,pitch=.7); snd("step_wood",40.55,.6,pitch=.7); snd("step_wood",40.95,.7,pitch=.7)
visible(inst("b19",BUN,(OF,.02,CZ+.022),.1,1.25),S19)
# ========== 20 THE DOOR, 21 nobody ==========
boxes("ef",[(DR-3+i*.30,.0,-.03,.292,6.4,.06,0) for i in range(21)],["flw"],.005); DY=2.2; boxes("ew",[(DR-1.80,DY,2.1,2.44,.2,4.6,0),(DR+1.80,DY,2.1,2.44,.2,4.6,0),(DR,DY,3.55,1.16,.2,1.9,0)],["wgr"],0); boxes("edf",[(DR+s*.65,DY-.09,1.22,.14,.10,2.56,0) for s in(-1,1)]+[(DR,DY-.09,2.52,1.5,.12,.16,0)]+[(DR+s*(.98+.62*i),DY-.12,.50,.58,.05,.92,1) for s in(-1,1) for i in range(3)]+[(DR+s*1.90,DY-.14,1.0,2.35,.11,.07,1) for s in(-1,1)],["wht","dkw"],.01)
ED=empty("ED",(DR-.58,DY-.02,0)); parent([boxes("e1",[(.58,0,.45,1.15,.066,.88,0),(.07,0,1.60,.14,.06,1.62,0),(1.09,0,1.60,.14,.06,1.62,0),(.58,0,2.36,1.15,.066,.12,0),(.58,-.03,.45,.80,.03,.60,1)],["doorU","dkv"],.010),box("eg",(.58,.0,1.60),(.90,.016,1.44),"fros",0)],ED); KN=empty("KN",(1.07,-.05,1.02)); parent([lathe("k1",[(.022,0),(.020,.03),(.045,.05),(.048,.075),(.03,.09),(.005,.093)],"brass",n=24,rot=(PI/2,0,0)),box("k2",(0,-.088,.0),(.052,.012,.012),"brass",.004)],KN); KN.parent=ED; visible(ED,DOOR)
OPN=43.62; rk(ED,[(41.36,(0,0,0)),(42.05,(0,0,0)),(42.09,(0,0,.012)),(42.13,(0,0,0)),(42.40,(0,0,0)),(42.44,(0,0,.015)),(42.48,(0,0,0)),(OPN,(0,0,0)),(44.45,(0,0,1.75)),(45.0,(0,0,1.82))]); rk(KN,[(41.36,(0,0,0)),(42.55,(0,0,0)),(42.8,(0,1.0,0)),(42.95,(0,.3,0)),(43.2,(0,1.2,0)),(43.36,(0,.9,0)),(OPN,(0,1.4,0)),(44,(0,0,0))])
S20=sp(20); q=random.Random(3)
for i,(x,h,s,t) in enumerate(((-.30,1.50,1,41.2),(.30,1.40,1,41.35),(.02,1.62,1.08,41.5),(-.12,1.28,.9,41.65),(.42,1.60,1,41.85),(-.44,1.66,1.05,41.95))):
    e=empty("SI"); hat=[[(-.20,.10),(.20,.10),(.20,.125),(.12,.13),(.10,.24),(-.10,.24),(-.12,.13),(-.20,.125)],[(-.13,.02),(.13,.02),(.12,.16),(.0,.21),(-.12,.16)]][i%2]; head=[(.095*math.cos(a),.115*math.sin(a)) for a in[2*PI*k/20 for k in range(20)]]; sh=[(-.26,-1.0),(.26,-1.0),(.25,-.26),(.10,-.13),(-.10,-.13),(-.25,-.26)]; mm="sil" if i<3 else "sil2"
    parent([plate("s",[p],.002,mm,(0,0,0),.0003,rot=(PI/2,0,0)) for p in(hat,head,sh)],e); e.scale=(s,s,s); y=DY-.028-.0012*(6-i)*1.0; lk(e,[(41.36,(DR+x*.55,y,1.22)),(t+.75,(DR+x,y,h)),(43.3,(DR+x+.03*(-1)**i,y,h+.02))]); sk(e,[(41.36,.42*s),(t+.75,s),(43.3,s*1.03)]); e["y"]=y; visible(e,[(41.36,43.36)])
    # only inside the glass: a frame in front hides the rest
boxes("emk",[(DR,DY-.062,.45,1.13,.012,.88,0),(DR,DY-.075,.45,.80,.012,.60,1)],["doorU","dkv"],.002) and [visible(o,S20) for o in bpy.data.objects if o.name.startswith("emk")]
counter(DR,-.25,2.6)
CK=empty("CK",(DR+.98,DY-.13,1.98)); hnd=[empty("h%d"%i,(0,-.035-.006*i,0)) for i in range(2)]; parent([box("ha",(0,0,l/2),(w_,.005,l),"ink",.001) for l,w_ in((.10,.014),)],hnd[0]); parent([box("hb",(0,0,l/2),(w_,.005,l),"ink",.001) for l,w_ in((.15,.009),)],hnd[1]); parent([cyl("c1",(0,0,0),.205,.06,"walnut",rot=(PI/2,0,0)),cyl("c2",(0,-.028,0),.178,.012,"wht",rot=(PI/2,0,0),bev=0)]+[box("ct",(.155*math.sin(a),-.036,.155*math.cos(a)),(.008,.004,.026),"ink",0,rot=(0,a,0)) for a in[2*PI*k/12 for k in range(12)]]+hnd,CK); hnd[0].rotation_euler=(0,-1.2,0)
rk(hnd[1],[(41.36+j*.5+e_,(0,.35+.105*(j+(e_>0)),0)) for j in range(8) for e_ in(0,.06)],"LINEAR"); [snd("clock",41.36+j*.5+.05,.5) for j in range(7)]
boxes("hk",[(DR-1.02,DY-.13,1.78,.62,.04,.10,0)]+[(DR-1.24+.22*i,DY-.18,1.76,.025,.08,.025,1) for i in range(3)],["dkw","brass"],.004); [o_ for o_ in[lathe("fh",[(.182,0),(.186,.010),(.130,.016),(.124,.030),(.116,.105),(.095,.135),(.04,.122),(.01,.120)],"tweed",(DR-1.02,DY-.215,1.62),rot=(1.35,0,0),sy=1.1)]]

for i in range(3): inst("b20",BUN,(DR-.12+.21*(i%2),-.32,CZ+.022+.042*(i//2)),.08*(i-1),1.15)
OTB=empty("OTB",(DR+.42,-.22,CZ)); parent([boxes("o1",[(0,0,.045,.34,.21,.09,0),(0,0,.10,.35,.22,.018,0),(0,-.112,.075,.05,.012,.05,1)],["grnI","brass"],.004)],OTB)
snd("step_wood",41.45,.6,pitch=.7); snd("step_wood",41.75,.6,pitch=.75); snd("fist",42.06,1.2,pitch=.8); snd("fist",42.41,1.2,pitch=.8); snd("lever",42.7,.7); snd("latch",43.1,.7); snd("door_open",OPN,1.0,pitch=.8); snd("creak",OPN+.1,1.0,dur=.7,pitch=.8)
box("eo",(DR,DY+16,4),(40,.1,22),"sky_",0); box("eog",(DR,DY+8,-.10),(24,16,.1),"wetr",0); grove([(DR-6+i*1.3,DY+8+(i%3)*1.2,6+(i*7%4)*.8) for i in range(10)],TW_,DOOR,15,-1.4); grove([(DR-9+i*1.6,DY+12,10+(i*3%4)) for i in range(12)],TX,DOOR,17,-1.6); grove([(DR+s*x,DY+4.5,3.4) for s,x in((-1,2.0),(1,2.3))],TN,DOOR,16); boxes("ewk",[(DR-1.5+i*.31,DY+.75,-.03,.30,1.2,.08,0) for i in range(11)],["plv"],.006); rain("rnD",DR-2,DR+2,DY+1.5,DY+4,220,sp(21),h=4,seed=22)
def leafm(): 
    v=[];n=9
    for i in range(n+1): u=i/n; w=.050*math.sin(PI*u)**.7*(1.0 if i%2 else .78); v+=[(-w,-.07+.14*u,.012*math.sin(PI*u)),(w,-.07+.14*u,.012*math.sin(PI*u))]
    return mesh_("LFM",v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],"lfr")
LV=leafm(); LV.scale=(1.25,)*3; lk(LV,[(43.9,(DR+.30,DY+1.2,1.2)),(44.15,(DR+.05,DY+.2,1.45)),(44.40,(DR-.25,DY-.9,1.25)),(44.62,(DR-.02,.75,1.42)),(44.82,(DR-.18,.10,1.18)),(44.98,(DR-.24,-.22,CZ+.012)),(45.04,(DR-.24,-.22,CZ+.012))]); rk(LV,[(43.9,(0,0,0)),(44.15,(1.4,1.0,1)),(44.4,(2.6,-1.0,2)),(44.62,(4.4,1.2,3)),(44.82,(5.8,-.4,4)),(44.98,(2*PI,0,4.6)),(45.04,(2*PI,0,4.6))]); visible(LV,[(43.9,45.06)]); snd("leaves",44.2,.8); snd("leaves",44.95,.5)
# ========== 22 FORTY DOLLARS ==========
S22=sp(22); ST4=empty("ST4"); parent([note("s4",(q.uniform(-.004,.004),q.uniform(-.004,.004),.0045*i),(0,0,q.uniform(-.03,.03)),1.25,hi=(i==9)) for i in range(10)],ST4); Tq=45.24; lk(ST4,[(45.06,(OF+.04,-.10,CZ+.17)),(Tq,(OF,-.08,CZ+.004)),(46.1,(OF,-.08,CZ+.004))],"QUAD"); rk(ST4,[(45.06,(.25,0,.05)),(Tq,(0,0,.05)),(46.1,(0,0,.05))]); visible(ST4,S22)
h4=hand("h4","tweed"); h4.scale=(.95,)*3; rk(h4,[(45,(0,-.25,-.75)),(46.2,(0,-.25,-.75))]); lk(h4,[(45.06,(OF+.20,-.16,CZ+.20)),(Tq,(OF+.17,-.13,CZ+.045)),(45.36,(OF+.17,-.13,CZ+.045)),(45.75,(OF+.75,-.95,CZ+.30))]); visible(h4,[(45.06,45.76)])
for (g,x),d in zip(TR3,(0,.05,.10)):
    pos(g,45.06,OF+x*.82,TY-.14,0,PI); neutral(g,45.06); limb(g,"head",[(45.06,(-.5,0,0)),(45.35+d,(-.55,0,0)),(45.6+d,(-.22,0,.35*(x<0)-.35*(x>0))),(46.1,(-.22,0,.35*(x<0)-.35*(x>0)))])
    for a,s in(("L",-1),("R",1)): ar(g,a,[(45.06,(s*.15,.34,1.12)),(45.35+d,(s*.15,.34,1.12)),(45.55+d,(s*.36,.26,1.35)),(46.1,(s*.36,.26,1.35))])
snd("wood_heavy",Tq,1.3,pitch=1.3); snd("breath",45.55,.6)
# ========== 23 THE CLOSED BANK ==========
S23=sp(23)
def web(x,z,s,r=.62):
    A=[PI/2*k/4 for k in range(5)]; P=[]
    for a in A: P.append(curve("we",[(x,WY-.24,z),(x+s*r*math.cos(a),WY-.24,z-r*math.sin(a))],.0035,"web"))
    for k in(.25,.45,.65,.85): P.append(curve("we",[p for a,b in zip(A,A[1:]) for p in((x+s*r*k*math.cos(a),WY-.24,z-r*k*math.sin(a)),(x+s*r*k*.93*math.cos((a+b)/2),WY-.24,z-r*k*.93*math.sin((a+b)/2)))]+[(x,WY-.24,z-r*k)],.003,"web"))
    [visible(o,S23) for o in P]
web(ST-.84,2.62,1,.70); web(ST+.84,2.62,-1,.55); web(ST-2.45,2.62,1,.6); web(ST+2.45,2.62,-1,.6)
SPD=empty("SPD"); v=[];f=[]
for s in(-1,1):
    for k in range(4): a=.5+.55*k; tube(v,f,[(0,0,0),(s*.055*math.sin(a+.4),-.01,.055*math.cos(a)+.03),(s*.095*math.sin(a+.3),-.01,.09*math.cos(a)-.02)],.004,5)
parent([mesh_("sl",v,f,"blck"),ball("sb",(0,0,-.012),.034,"blck",(1,1,1.15),14),ball("sh",(0,-.004,.030),.020,"blck",seg=10),cyl("st",(0,0,.75),.0022,1.45,"web",n=6,bev=0)]+[ball("se",(s*.008,-.022,.036),.006,"signw",seg=8) for s in(-1,1)],SPD); SPD.scale=(1.25,)*3; lk(SPD,[(46.16,(ST+.44,WY-.42,2.45)),(46.9,(ST+.44,WY-.42,1.85)),(47.1,(ST+.44,WY-.42,1.93)),(47.8,(ST+.44,WY-.42,1.45)),(48.85,(ST+.44,WY-.42,1.50))]); visible(SPD,S23)
boxes("nb2",[(0,0,0,1.75,.05,.20,0),(-.78,-.03,.04,.03,.02,.03,1),(.78,-.03,-.03,.03,.02,.03,1)],["plk","iro"],.008); nb2=[o for o in bpy.data.objects if o.name.startswith("nb2")][0]; nb2.location=(ST,WY-.36,.95); nb2.rotation_euler=(0,.13,0); visible(nb2,S23)
KT=47.98; rk(LET[3],[(5.9,(0,0,0)),(KT,(0,0,0)),(KT+.16,(0,-1.45,0)),(KT+.32,(0,-.75,0)),(KT+.48,(0,-1.25,0)),(KT+.64,(0,-.92,0)),(48.85,(0,-1.05,0))]); snd("metal",KT,1.2,pitch=.8); snd("metal_light",KT+.18,.7); snd("creak",46.3,.5,pitch=1.2); snd("creak",47.0,.4,pitch=1.1); snd("wind",46.2,.5,dur=2.6)
for i in range(14):
    o=leafm(); o.scale=(1.3,)*3; x=ST+q.uniform(-2.4,2.4); y=q.uniform(-.6,2.2); 
    if i<8: o.location=(x,y,.09 if y>1.8 else .012); o.rotation_euler[2]=q.random()*6
    else:
        t=46.0+(i-8)*.35; n=10; lk(o,[(t+k*.16,(ST-2.6+k*.42,y*.6+.4,.12+.5*abs(math.sin(k*.9+i))*(1-k/14))) for k in range(n)]); rk(o,[(t+k*.16,(k*1.1,k*.8,k*.5)) for k in range(n)])
    visible(o,S23)
# ========== 25 STILL PRINTING ==========
roomset(TD,"wrd",TOD,win=None,floor="floorG",panel="oakx"); LT_,WT_=press(TD,.35,TOD,.95); T5=50.42; stamp(LT_,WT_,[(50.04,.45),(T5,0),(T5+.08,0),(T5+.34,1),(51.30,1),(51.9,1),(52.4,1)]); snd("metal_heavy",T5,1.4,pitch=.8); snd("wood_heavy",T5+.01,.8)
boxes("tt",[(TD,-.34,.915,1.7,.72,.07,0),(TD-.76,-.60,.44,.08,.08,.88,0),(TD+.76,-.60,.44,.08,.08,.88,0),(TD,-.67,.80,1.5,.03,.14,0)],["oakx"],.012); boxes("tr",[(TD+x,2.24,z,w,.04,h,0) for x,z,w,h in FRS]+[(TD+x,2.215,z,w-.08,.02,h-.08,1) for x,z,w,h in FRS],["walnut","paper"],.006) if False else None
for i,(x,z,s) in enumerate(((-1.05,1.62,1.35),(-.42,2.12,1.35),(-1.05,2.12,1.2),(1.05,1.62,1.35),(.45,2.15,1.35),(1.10,2.15,1.2),(-.38,1.62,1.1),(.42,1.65,1.1))): boxes("fr",[(TD+x,2.24,z,.42*s/1.2,.04,.27*s/1.2,0),(TD+x,2.215,z,.37*s/1.2,.02,.22*s/1.2,1)],["walnut","wht"],.006); note("fn",(TD+x,2.195,z),(PI/2,0,0),s*.82,hi=True)
GI=person("GI","hoodr","jean",hat="beanie",hm="teal",hair="hair2",length=.86); show(GI,TOD); pos(GI,50.04,TD-.62,.98,0,PI-.45); neutral(GI,50.04); arw(GI,"L",[(50.04,(TD-.33,.62,1.30)),(T5,(TD-.33,.42,1.10)),(T5+.10,(TD-.33,.42,1.10)),(T5+.34,(TD-.36,.66,1.45)),(51.0,(TD-.45,.60,1.40)),(51.3,(TD-.40,.55,1.75)),(51.6,(TD-.44,.55,1.70)),(52.2,(TD-.40,.55,1.75))],TD-.62,.98,PI-.45); ar(GI,"R",[(50.04,(.2,.2,.98)),(52.2,(.2,.2,.98))]); limb(GI,"head",[(50.04,(-.35,0,.2)),(T5+.3,(-.35,0,.2)),(51.2,(-.02,.08,.35)),(52.2,(-.02,.12,.35))])
TB=.951; FN=empty("FN"); fo=inst("fo",NH,(0,0,.075*1.12)); fo.rotation_euler=(PI/2,0,0); fo.scale=(1.12,)*3; fo.parent=FN; visible(FN,[(T5+.04,52.4)]); TL=51.22; K5=(51.60,51.80,52.0)
lk(FN,[(T5,(TD,.33-.084,.962)),(T5+.36,(TD,.33-.084,.962)),(T5+.60,(TD+.02,-.20,1.24)),(TL,(TD,-.44,TB)),(TL+.08,(TD,-.44,TB+.035)),(TL+.17,(TD,-.44,TB)),(52.2,(TD,-.44,TB))]); L=[(T5,(-PI/2,0,0)),(T5+.36,(-PI/2,0,0)),(T5+.60,(-.9,.12,.1)),(TL,(.02,-.03,0)),(TL+.08,(-.2,.03,0)),(TL+.17,(-.12,0,0))]
for t in K5: L+=[(t-.02,(-.12,0,0)),(t+.05,(-.21,0,.03)),(t+.11,(-.08,0,-.02)),(t+.16,(-.12,0,0))]
rk(FN,L); blk=box("blk",(TD,-.395,TB+.022),(.16,.05,.045),"walnut",.006); visible(blk,TOD); snd("wood",TL,1.3,pitch=1.15); snd("wood_light",TL+.17,.7,pitch=1.2)
F5=fist("F5","hoodr",1.3); F5.scale=(.92,)*3; KQ=Vector((TD+.105,-.456,TB+.075)); aw=lambda d:tuple(KQ+ax*d); L=[(51.1,aw(.8)),(51.46,aw(.15))]
for t in K5: L+=[(t-.09,aw(.12)),(t,aw(.004)),(t+.03,aw(.008))]
lk(F5,L+[(52.2,aw(.16))]); rk(F5,[(51,Rf),(52,Rf)]); visible(F5,[(51.1,52.4)]); [snd("wood_heavy",t,1.35,pitch=1.25) for t in K5]
lampc("tl1",TD+.05,1.1,2.60,TOD,34)
# ---------- light ----------
light("SUN","sun",(-5,-7,7.5),(0,0,0),2.7,(1,.95,.88),sp(1,3)+sp(10)+sp(16)+sp(24),angle=.35); light("SUN","sun2",(-7,-6,3.6),(0,0,0),3.4,(1,.66,.40),S23,angle=.06)
inlight("sh",0,SHOP,95,(1,.84,.64),34,(.66,.80,1)); light("AREA","hk",(-.9,-1.3,1.9),(0,-.16,1.08),13,(1,.90,.74),S0+S13,shape="DISK",size=.5)
inlight("bi",BI,S4,95,(1,.84,.64),45,(.62,.78,1),y=-1.6); light("AREA","bo",(BI,3.6,3.4),(BI,2.3,1.6),60,(.80,.90,1),S4,shape="DISK",size=1.6)
inlight("of",OF,OFF,125,(1,.84,.62),42,(.62,.78,1)); inlight("sw",SW,SIDE,130,(1,.84,.64),44,(.62,.78,1)); inlight("dr",DR,DOOR,95,(1,.80,.56),36,(.60,.76,1),y=-1.6); light("AREA","do",(DR,DY+2.2,3.2),(DR,DY-.6,.4),230,(.78,.90,1),sp(21),shape="DISK",size=1.5)
inlight("wk",WK,WORK,135,(1,.84,.62),48,(.62,.78,1)); inlight("td",TD,TOD,130,(1,.93,.82),60,(.80,.90,1))
daylight(((0,.22,.8),(3.80,.55,.9),(5.95,.72,1.0),(9.97,.20,.8),(19.58,.62,1.0),(21.42,.22,.8),(31.42,.72,1.0),(34.38,.22,.8),(41.36,.17,.8),(46.16,.40,.85),(48.90,.62,1.0),(50.04,.26,.8)),sky=(.60,.72,.82))
LA2=empty("LA2",(ST+.2,WY-.3,4.75)); LA3=empty("LA3",(WK-.0,1.2,2.25)); LA4=empty("LA4",(OF-.0,-.10,CZ+.20))
# ---------- camera ----------
shots([
 (0,    (.03,-.83,1.45),(-.004,-.13,1.095),        (-.004,-.75,1.39),(-.004,-.14,1.100)),
 (3.80, (MP+.1,-3.4,5.6),(MP,-.15,0),               (PW.x+MP+.35,PW.y-2.4,2.5),(PW.x+MP+.25,PW.y-.35,.1)),
 (5.95, (ST-6.6,-8.6,2.5),(ST+.6,4,2.55),         (ST-5.2,-7.9,2.4),(ST+.6,4,2.50)),
 (7.45, (ST+.45,-2.3,1.65),(ST,3,1.50),           (ST+.10,-1.6,1.60),(ST,3,1.55)),
 (9.97, (BI+.30,-1.55,1.55),(BI,1.4,1.32),        (BI+.05,-.95,1.52),(BI,1.6,1.42)),
 (12.25,(.46,-2.45,1.66),(.02,.2,1.32),            (.34,-2.25,1.64),(-.03,.2,1.36)),
 (14.35,(OF-.52,-.75,1.50),(OF-.60,.9,1.42),      (OF-.58,-.62,1.50),(OF-.60,.9,1.42)),
 (15.15,(OF+.08,-.75,1.50),(OF-.02,.9,1.42),      (OF+.02,-.62,1.50),(OF-.02,.9,1.42)),
 (15.85,(OF+.68,-1.0,1.45),(OF+.60,.9,1.32),      (OF+.62,-.80,1.45),(OF+.60,.9,1.34)),
 (17.12,(OF+.15,-2.25,1.72),(OF,.5,1.36),         (OF+.0,-1.95,1.74),(OF,.5,1.36)),
 (19.58,(FO+.25,-3.3,1.10),(FO,1.5,1.45),         (FO+.10,-3.0,.85),(FO,2.5,2.75)),
 (21.42,(WK+.55,-1.75,1.62),(WK-.02,.25,1.10),    (WK+.25,-1.75,1.58),(WK-.02,.25,1.16)),
 (23.30,(PX+.42,-1.05,1.85),(PX,PY-.05,1.05),     (PX+.12,-1.15,1.75),(PX,PY-.25,1.14)),
 (25.22,(.18,-1.20,1.45),(.0,.6,1.42),            (.05,-.95,1.45),(.0,.6,1.42)),
 (27.40,(SW+.18,-2.35,1.50),(SW,.1,1.30),         (SW+.05,-2.05,1.48),(SW,.1,1.30)),
 (28.75,(SW+.10,-2.35,1.75),(SW,.1,1.18),         (SW-.10,-2.10,1.72),(SW-.02,.1,1.20)),
 (31.42,(bx-.5,-3.6,1.35),(bx,.5,1.55),           (bx+.05,-2.35,1.25),(bx,.4,1.30)),
 (34.38,(OF+.20,-2.45,1.72),(OF,.5,1.38),         (OF-.05,-2.15,1.80),(OF,.5,1.42)),
 (36.66,(WK+.45,-3.65,1.95),(WK+.10,.3,1.12),     (WK+.10,-3.30,2.05),(WK+.10,.3,1.25)),
 (39.36,(OF+.12,-1.75,1.50),(OF,.8,1.42),         (OF-.02,-1.35,1.50),(OF,.8,1.46)),
 (41.36,(DR+.32,-1.95,1.48),(DR+.10,1.6,1.40),    (DR+.12,-1.15,1.46),(DR+.05,1.8,1.42)),
 (43.36,(DR+.12,-1.45,1.48),(DR+.03,1.6,1.38),    (DR+.0,-1.25,1.55),(DR-.03,1.2,1.26)),
 (45.06,(OF+.12,-1.40,1.62),(OF,.10,1.16),        (OF+.02,-1.15,1.56),(OF,.10,1.18)),
 (46.16,(ST-.9,-2.5,1.5),(ST+.1,3,2.20),          (ST-.25,-1.75,1.6),(ST+.12,3,2.28)),
 (48.90,(FO+.25,-2.5,1.15),(FO,1.2,1.55),         (FO+.10,-2.25,1.15),(FO,1.2,1.60)),
 (50.04,(TD+.35,-1.95,1.62),(TD,.1,1.18),         (TD+.02,-1.12,1.36),(TD,-.38,1.045)),
],END)
cut_holds(C_[1:-1])
S.render.resolution_x,S.render.resolution_y=720,1280
finish(END,{"WA":(tg if False else mp.o["WA"],(mp.c["WA"][0]+.45,mp.c["WA"][1]+.55,mp.thick)),"DA":(LA2,(0,0,0)),"MO":(LA3,(0,0,0)),"FO":(LA4,(0,0,0))},exposure=.05)
