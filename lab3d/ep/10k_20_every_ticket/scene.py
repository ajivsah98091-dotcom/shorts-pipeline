"""10k 20 He buys every lottery ticket. Sets: shop (x 0), street with store front (ST), city plaza (CI), print hall (PR), warehouse (WH), draw studio (TV), study (OF)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
from people3d import *
import people3d
END=53.6
C_=[0,3.50,5.50,7.24,9.06,11.74,13.84,16.50,18.02,20.94,22.24,25.20,26.74,27.76,28.90,30.32,32.96,33.70,36.30,38.24,39.48,42.90,45.62,48.56,51.56,END]
def sp(i,j=None): j=i if j is None else j; return [(C_[i],C_[j+1]+(.2 if j==24 else 0))]
HOOK,FLOOD,TOWER,DOLLAR,JACK,CROWD,PRINT,WEEKS,STACKS,PROB,MACH,CLOCK,D1,D2,D3,ENOUGH,TUP,RAINS,LOSE,DRUM,PILES,DIG,FOUND,STUDY,LAST=[sp(i) for i in range(25)]
ST,CI,PR,WH,TV,OF=100,200,300,400,500,600
DAYS=sp(12,14); SHOP=HOOK+DOLLAR+sp(10,14)+TUP+LAST; STREET=FLOOD+CROWD+ENOUGH+RAINS+LOSE; CITY=TOWER+JACK; PRH=sp(6,7); WHH=sp(8,9)+sp(21,22); TVS=sp(19,20)
Q=random.Random(20)
# ---------- materials ----------
m_("tk",(1.0,.40,.005),.42,Emission_Color=(1,.34,.0,1),Emission_Strength=.14); m_("tkp",(1.0,.74,.32),.6); m_("tki",(.30,.10,.01),.7); m_("tkd",(.90,.34,.005),.6); m_("tkg",(.50,.50,.50),.7); m_("tkgp",(.72,.72,.70),.7); m_("tkgd",(.34,.34,.35),.8)
m_("glowt",(1,.62,.10),.4,Emission_Color=(1,.52,.05,1),Emission_Strength=.8); m_("clov",(.02,.42,.08),.5,Emission_Color=(.0,.5,.05,1),Emission_Strength=.3)
fabric_("blus",(.03,.17,.62)); m_("sred",(.78,.03,.03),.35,Coat_Weight=.5); m_("mred",(.74,.035,.03),.28,Coat_Weight=.8); m_("mcr",(.90,.86,.76),.4); m_("mbk",(.03,.03,.04),.35); m_("scr",(.05,.55,.25),.4,Emission_Color=(.05,.8,.35,1),Emission_Strength=1.3); m_("gled",(.1,1,.3),.4,Emission_Color=(.1,1,.3,1),Emission_Strength=4)
m_("rled",(1,.06,.03),.4,Emission_Color=(1,.05,.02,1),Emission_Strength=1.8); m_("tube",(1,1,1),.5,Emission_Color=(1,.96,.88,1),Emission_Strength=3.0)
for i,c in enumerate([(.72,.70,.64),(.20,.42,.44)]): bump(m_("chk%d"%i,c,.30,Coat_Weight=.3),22,.06,.002)
bump(m_("wtl",(.30,.55,.55),.85),30,.10,.003); bump(m_("wlw",(.16,.34,.36),.7),30,.10,.003); M["ctr"]=wood("ctr",(.55,.33,.16),(.38,.21,.10),0); m_("shlf",(.80,.78,.72),.5)
GOODS=["gA","gB","gC","gD","gE","gF"]
for n,c in zip(GOODS,((.72,.10,.07),(.08,.30,.60),(.10,.45,.20),(.85,.80,.70),(.55,.18,.45),(.90,.35,.08))): m_(n,c,.4,Coat_Weight=.3)
for i,c in enumerate([(.52,.17,.10),(.45,.14,.085),(.60,.22,.13)]): bump(m_("brk%d"%i,c,.9),34,.3,.005)
bump(m_("crd",(.52,.35,.19),.85),40,.15,.003); m_("tape",(.72,.52,.30),.4); m_("pal",(.50,.34,.18),.8)
bump(m_("pbei",(.74,.70,.60),.5),60,.05); m_("pdk",(.10,.11,.13),.5); m_("shtr",(.52,.56,.60),.35,Metallic=.5); bump(m_("whf",(.42,.43,.45),.6,Coat_Weight=.15),14,.15,.003); m_("whw",(.32,.42,.50),.8); m_("stl",(.16,.22,.30),.5,Metallic=.4)
for n,c in dict(twA=(.20,.33,.48),twB=(.42,.46,.50),twC=(.55,.42,.32),twD=(.16,.22,.30)).items(): m_(n,c,.5)
m_("twg",(.30,.50,.66),.12,Coat_Weight=.8); m_("twl",(1,.80,.45),.5,Emission_Color=(1,.70,.32,1),Emission_Strength=1.2)
m_("cur",(.30,.02,.05),.85); m_("cur2",(.42,.03,.07),.85); m_("stg",(.08,.07,.13),.25,Coat_Weight=.6); m_("cage",(.85,.86,.90),.2,Metallic=.9); m_("cbd",(.025,.11,.075),.85); m_("chk",(.90,.92,.88),.9,Emission_Color=(.9,.95,.9,1),Emission_Strength=.3)
for i,c in enumerate([(.90,.10,.08),(.06,.30,.85),(.95,.55,.03),(.06,.55,.20),(.60,.15,.70),(.92,.92,.90)]): m_("bl%d"%i,c,.22,Coat_Weight=1.0)
m_("hman",(.10,.05,.02),.7); m_("wetw",(.10,.12,.15),.25,Coat_Weight=.8); m_("cloudg",(.42,.46,.52),1)
def colkey(m,L,key="Base Color"):
    i=M[m].node_tree.nodes["Principled BSDF"].inputs[key]
    for t,c in L: i.default_value=(*c,1) if isinstance(c,tuple) else c; i.keyframe_insert("default_value",frame=fr(t))
# ---------- ticket, heap, boxes ----------
def boxmesh(name,L,mats):
    v=[];f=[];mi=[]
    for cx,cy,cz,dx,dy,dz,k in L:
        b=len(v); v+=[(cx+a*dx/2,cy+c*dy/2,cz+e*dz/2) for a in(-1,1) for c in(-1,1) for e in(-1,1)]
        for q in[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: f.append(tuple(b+i for i in q)); mi.append(k)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); [me.materials.append(M[m]) for m in mats]
    for p,k in zip(me.polygons,mi): p.material_index=k
    me.update(); return me
TW,TH_=.21,.115
TFULL=[(0,0,0,TW,TH_,.003,0),(.018,0,0,TW*.66,TH_*.70,.0045,1),(-.088,0,0,.010,TH_*.80,.0046,2)]+[(-.036+.022*i,-.020+.026*j,0,.012,.012,.0056,2) for i in range(6) for j in range(2)]+[(.018,.036,0,.11,.009,.0056,2)]
TK=boxmesh("TK",TFULL,["tk","tkp","tki"]); TGL=boxmesh("TGL",TFULL,["glowt","tkp","tki"])
def slip(name,loc=(0,0,0),rz=0,s=1,rx=0,ry=0,m=None): return inst(name,m or TK,loc,rz,s,rx,ry)
def scatter(name,P,mats=("tk","tkp"),s=1,seed=1,tilt=.5):
    """many simple slips in one mesh: P=[(x,y,z,nx,ny)]"""
    q=random.Random(seed); v=[];f=[];mi=[]
    for x,y,z,tx,ty in P:
        T=Matrix.Translation((x,y,z))@Euler((tx+q.uniform(-tilt,tilt),ty+q.uniform(-tilt,tilt),q.uniform(0,6.3))).to_matrix().to_4x4(); 
        for dx,dy,dz,k in((TW*s,TH_*s,.003,0),(TW*.64*s,TH_*.66*s,.006,1)):
            b=len(v); v+=[tuple(T@Vector((a*dx/2,c*dy/2,e*dz/2))) for a in(-1,1) for c in(-1,1) for e in(-1,1)]
            for w in[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: f.append(tuple(b+i for i in w)); mi.append(k)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); [me.materials.append(M[m]) for m in mats]
    for p,k in zip(me.polygons,mi): p.material_index=k
    me.update(); return link(bpy.data.objects.new(name,me))
def heap(name,hf,xr,yr,n,loc=(0,0,0),mats=("tk","tkp","tkd"),s=1,seed=1,N=44,tilt=.45):
    """a heap of slips: hf(x,y)=height. Returns an empty; scale its z to let it grow"""
    q=random.Random(seed); e=empty(name,loc); v=[];f=[]
    for j in range(N+1):
        for i in range(N+1): x=xr[0]+(xr[1]-xr[0])*i/N; y=yr[0]+(yr[1]-yr[0])*j/N; v.append((x,y,hf(x,y)-.035+q.uniform(-.015,.015)))
    for j in range(N):
        for i in range(N):
            a=j*(N+1)+i; c=(a,a+1,a+N+2,a+N+1)
            if max(v[k][2] for k in c)>-.02: f.append(c)
    P=[];k=0
    while len(P)<n and k<n*30:
        k+=1; x,y=q.uniform(*xr),q.uniform(*yr); h=hf(x,y)
        if h<.012 and q.random()>.12: continue
        if h<.0: continue
        d=.05; gx=(hf(x+d,y)-hf(x-d,y))/(2*d); gy=(hf(x,y+d)-hf(x,y-d))/(2*d); w=1+.55*math.hypot(gx,gy)
        if q.random()>w/2.6: continue
        P.append((x,y,h+q.uniform(-.005,.03),math.atan(gy),-math.atan(gx)))
    parent([mesh_(name+"b",v,f,mats[2]),scatter(name+"s",P,mats[:2],s,seed,tilt)],e); return e
def ground(h): return lambda x,y:h(x,y)
def boxm():
    """a cardboard box full of slips, open at the top, origin at the floor"""
    e=empty("bx"); q=random.Random(3); w,d,h=.56,.42,.36
    parent([boxes("bb",[(0,-d/2,h/2,w,.016,h,0),(0,d/2,h/2,w,.016,h,0),(-w/2,0,h/2,.016,d,h,0),(w/2,0,h/2,.016,d,h,0),(0,0,.01,w,d,.02,0),(0,0,h-.07,w-.03,d-.03,.06,2),(0,-d/2-.009,h*.5,.07,.004,h,1),(0,-d/2-.010,h*.62,.20,.004,.11,3)],["crd","tape","tkd","tkp"],0)]+[scatter("bs",[(q.uniform(-.2,.2),q.uniform(-.13,.13),h-.03+q.uniform(0,.05),0,0) for i in range(34)],seed=5,tilt=.35)],e); return bake("BXM",e)
BX=boxm()
def stackm(name,nl,seed,w=.46,d=.50):
    """neat stacks of slips, two by two, nl layers; origin on the floor"""
    q=random.Random(seed); L=[]
    for a in(-1,1):
        for b in(-1,1):
            for l in range(nl): j=q.uniform(-.010,.010); L.append((a*w/4+j,b*d/4+q.uniform(-.008,.008),.016+l*.032,w/2-.022,d/2-.022,.028,l%2))
    for a in(-1,1):
        for b in(-1,1): L.append((a*w/4,b*d/4,nl*.032+.003,w/2-.05,d/2-.05,.004,2)); 
    return boxmesh(name,L,["tk","tkp","tkp"])
STK=[stackm("SK%d"%i,n,i) for i,n in enumerate((22,28,34,40))]
def thumb(name,sleeve="blus"):
    """a fist with the thumb up, arm goes down; origin at the wrist"""
    e=empty(name); P=[lathe("sl",[(.080,-.70),(.072,-.10),(.066,-.03)],sleeve,n=28),lathe("cf",[(.058,-.05),(.062,-.045),(.062,.005),(.054,.010)],"wht",n=28),cyl("wr",(0,0,.03),.040,.09,"skin",n=24),ball("pa",(0,0,.105),.066,"skin",(1.0,.80,1.0),22)]
    for i in range(4):
        z=.065+.028*i; v=[];f=[]; tube(v,f,crom([(.058,-.010,z),(.040,-.064,z),(-.030,-.068,z),(-.044,-.040,z)],5),.0168,10,.0155); P+=[mesh_("fi",v,f,"skin"),ball("ft",(-.044,-.040,z),.0155,"skin",seg=10)]
    v=[];f=[]; tube(v,f,crom([(.036,-.005,.115),(.020,-.020,.170),(.006,-.022,.222),(.012,-.018,.262)],6),.023,12,.019); P+=[mesh_("th",v,f,"skin"),ball("tt",(.012,-.018,.262),.0192,"skin",seg=12)]
    parent(P,e); return e
def fly(o,t0,T,p,v,end,seed,spans,land=True):
    """a slip flies from p with speed v, arrives after T seconds (at height end)"""
    q=random.Random(seed); w=[q.uniform(-9,9) for _ in range(3)]; r0=[q.uniform(0,6) for _ in range(3)]; g=(2*(p[2]+v[2]*T-end))/(T*T); n=max(3,int(T*12)); L=[];K=[]
    w[:2]=[(round((a+b*T)/PI)*PI+(q.uniform(-.06,.06) if end<.06 else q.uniform(-.3,.3))-a)/T for a,b in zip(r0[:2],w[:2])]
    for i in range(n+1): u=T*i/n; L.append((t0+u,(p[0]+v[0]*u,p[1]+v[1]*u,p[2]+v[2]*u-g*u*u/2))); K.append((t0+u,tuple(a+b*u for a,b in zip(r0,w))))
    lk(o,L,"LINEAR"); rk(o,K,"LINEAR"); visible(o,spans)
# ---------- the man and a few people of 1992 ----------
MAN=person("MAN","blus","gry",hair="hman",tie="sred",length=.70,glasses=True,mus=False)
def man(spans,**k): pass
CK=person("CK","shirt","jean",hair="hair",apron="prg",length=.9,mus=True)   # the seller
for i,k in enumerate([dict(coat="wine",legs="jean",hair="hair2"),dict(coat="ochr",legs="navyc",hair="hair"),dict(coat="teal",legs="jean",hat="beanie",hm="sred"),dict(coat="lgry",legs="gry",hair="hair",glasses=True,tie="sblu"),dict(coat="forg",legs="jean",hair="hair2"),dict(coat="coat1",legs="beige",hat="flat",hm="gry")]): people3d.CR[i]=static("CX%d"%i,**k)

# ========== SHOP ==========
boxes("sf",[(-3.2+.5*i,-4.6+.5*j,-.02,.496,.496,.04,(i+j)%2) for i in range(14) for j in range(15)],["chk0","chk1"],.003)
boxes("sw",[(0,2.50,2.6,7.4,.10,5.2,0),(-3.3,-.8,2.6,.10,6.6,5.2,0),(3.3,-.8,2.6,.10,6.6,5.2,0),(0,2.44,.5,7.4,.04,1.0,1),(0,2.42,1.02,7.4,.06,.06,2),(0,2.42,.07,7.4,.05,.14,2)],["wtl","wlw","shlf"],0)
def goods(x,y,w,z0,rows,seed,dz=.40):
    q=random.Random(seed); L=[(x+s*(w/2+.02),y,z0+rows*dz/2,.04,.34,rows*dz+.05,6) for s in(-1,1)]
    for r in range(rows+1): L.append((x,y,z0+r*dz,w,.34,.035,6))
    for r in range(rows):
        X=x-w/2+.03
        while X<x+w/2-.16:
            k=q.randrange(6); d,h=q.uniform(.09,.15),q.uniform(.18,.31); n=q.choice((1,2,2,3))
            if q.random()<.35:
                for j in range(n):
                    if X+.10<x+w/2-.02: cyl("cn",(X+.05,y-.06,z0+.02+r*dz+.075),.043,.15,GOODS[k],n=18,bev=.004); cyl("cl",(X+.05,y-.06,z0+.02+r*dz+.075),.0445,.07,"gD" if k!=3 else "gA",n=18,bev=0); X+=.10
            else:
                for j in range(n):
                    if X+d<x+w/2-.01: L.append((X+d/2,y-.03,z0+.02+r*dz+h/2,d-.008,.20,h,k)); L.append((X+d/2,y-.132,z0+.02+r*dz+h*.55,d*.62,.006,h*.35,3 if k!=3 else 0)); X+=d
            X+=.015
    boxes("gs",L,GOODS+["shlf"],.005)
goods(-1.85,2.22,1.9,1.15,4,1); goods(1.85,2.22,1.9,1.15,4,2)
CY,CZ=.98,1.00
boxes("ct",[(0,CY,CZ-.03,3.6,.72,.06,0),(0,CY+.02,.47,3.5,.60,.94,1)]+[(-1.5+.6*i,CY-.30,.50,.52,.03,.72,0) for i in range(6)],["ctr","dkw"],.010)
boxes("ceil",[(0,-.5,5.15,7,6.4,.08,0)],["shlf"],0); boxes("cel",[(x,-.2,5.05,.22,3.6,.05,0) for x in(-1.6,0,1.6)],["tube"],0)
# gumballs
GX,GY=-1.38,CY-.08; lathe("gbb",[(.10,0),(.11,.02),(.075,.10),(.085,.16)],"sred",(GX,GY,CZ),n=28); q=random.Random(4)
for i in range(46):
    a=i*2.399; z=-1+2*(i+.5)/46; r=math.sqrt(1-z*z)*.092; ball("gb",(GX+r*math.cos(a),GY+r*math.sin(a),CZ+.255+z*.092),.021,"bl%d"%q.randrange(6),seg=10)
ball("gbc",(GX,GY,CZ+.255),.085,"bl5",seg=16); lathe("gbt",[(.07,.335),(.075,.345),(.05,.375),(.015,.385)],"sred",(GX,GY,CZ),n=28)
# the lottery machine on the counter: a slot on top (tickets shoot out), a slit in front (tickets are swallowed)
MX,MY=.66,CY-.02
LM=empty("LM",(MX,MY,CZ)); parent([box("m0",(0,0,.24),(.62,.50,.48),"mred",.05,5),box("m1",(0,-.02,.60),(.54,.34,.30),"mred",.045,5,rot=(-.12,0,0)),box("m2",(0,-.195,.62),(.42,.02,.19),"mbk",.008,rot=(-.12,0,0)),box("m3",(0,-.206,.625),(.37,.01,.145),"scr",.004,rot=(-.12,0,0)),box("m4",(0,-.255,.17),(.40,.03,.10),"mcr",.010),box("m5",(0,-.272,.17),(.27,.012,.030),"mbk",.003),box("m6",(0,-.255,.33),(.50,.02,.13),"mcr",.008),box("m7",(0,0,.77),(.34,.14,.05),"mbk",.01),cyl("m8",(.225,-.27,.17),.022,.02,"mbk",rot=(PI/2,0,0),n=18),
 text3d("mt","LOTTERY",(0,-.268,.293),.095,"sred",.004)]+[box("mk",(-.17+.085*i,-.245-.0,.055),(.06,.02,.035),"mcr",.006) for i in range(5)],LM)
LED=ball("led",(MX+.225,MY-.285,CZ+.17),.016,"gled",seg=12)
# clock and day counter on the wall
KZ=3.02
KC=empty("KC",(0,2.40,KZ)); HM=empty("HM"); HH=empty("HH"); parent([box("h1",(0,0,.085),(.030,.012,.21),"mbk",.004)],HH); parent([box("h2",(0,-.014,.125),(.020,.012,.30),"sred",.004),cyl("h3",(0,-.02,0),.028,.02,"mbk",rot=(PI/2,0,0),n=18)],HM)
HH.location=(0,-.075,0); HM.location=(0,-.085,0)
parent([cyl("k0",(0,0,0),.40,.10,"sred",rot=(PI/2,0,0),n=64,bev=.02),cyl("k1",(0,-.052,0),.34,.02,"signw",rot=(PI/2,0,0),n=64,bev=0),HM,HH]+[box("kt",(.29*math.sin(a),-.066,.29*math.cos(a)),(.020 if i%3 else .034,.008,.06),"mbk",0,rot=(0,a,0)) for i,a in enumerate([2*PI*i/12 for i in range(12)])]+[ball("kb",(s*.20,0,.43),.10,"brass",(1,.8,.75),20) for s in(-1,1)]+[cyl("kh",(0,0,.45),.012,.16,"iro",n=10),ball("ki",(0,0,.53),.032,"iro",seg=12)],KC)
DZ=2.36; boxes("dcb",[(0,2.40,DZ,1.16,.07,.34,0),(0,2.36,DZ,1.10,.02,.28,1)],["sred","mbk"],.012); DCT=text3d("dct","DAYS LEFT",(-.16,2.345,DZ-.055),.135,"signw",.004)
for d,s_ in((3,CLOCK+D1),(2,D2),(1,D3),(0,TUP)):
    visible(text3d("dn%d"%d,str(d),(.42,2.345,DZ-.10),.28,"rled",.004),s_)
visible(text3d("dn9","3",(.42,2.345,DZ-.10),.28,"rled",.004),MACH)
inlight("s",0,HOOK+LAST+MACH+DOLLAR+CLOCK+TUP,105,(1,.95,.86),75,(.80,.90,1),y=-2.4,z=3.3); light("AREA","stp",(0,.9,4.6),(0,1.2,1),60,(1,.95,.86),HOOK+LAST+MACH+CLOCK+TUP+DOLLAR,shape="RECTANGLE",size=3.4,size_y=1.2)
light("AREA","wl1",(0,.9,3.2),(0,2.5,2.4),34,(1,.95,.88),SHOP,shape="DISK",size=1.0)

[visible(o,SHOP[1:-1]) for o in S.objects if o.name.startswith(("dcb","dct"))]
# ---- 0 HOOK ----
def hh(x,y): return 1.50*math.exp(-((x/.95)**2+((y-.05)/.86)**2)**.95)+.42*math.exp(-((x/2.0)**2+((y+.1)/1.45)**2)**1.3)-.03
HP=heap("HP",hh,(-2.9,2.9),(-2.45,1.9),3300,seed=2,N=56); visible(HP,HOOK+LAST)
gz=lambda t:min(1,max(.05,.05+.95*(.5-.5*math.cos(PI*min(1,max(0,(t+.25)/2.95))))))
keys(HP,"scale",[(k*.1,(1,1,gz(k*.1))) for k in range(36)]+[(C_[24],(1,1,1)),(END,(1,1,1))],"LINEAR")
q=random.Random(8)
for i in range(190):
    t0=-.75+3.55*i/190; T=q.uniform(.62,.95); o=slip("fs",s=q.uniform(.95,1.25)); p=(MX+q.uniform(-.14,.14),MY+q.uniform(-.05,.05),CZ+.80); tx,ty=q.gauss(-.05,.62),q.uniform(-1.35,.35); end=max(.02,hh(tx,ty)*gz(t0+T)-.03); 
    fly(o,t0,T,p,((tx-p[0])/T,(ty-p[1])/T,q.uniform(3.0,4.6)),end,i,[(0,C_[1])])
for k in range(13): snd("paper",.02+k*.24,.9 if k<10 else .6,pitch=1+.1*(k%3))
snd("paper_money",.05,1.1); snd("paper_money",1.1,1.1); snd("paper_money",2.1,1.0); snd("machine",.0,.5,dur=2.9); snd("lever",.02,.6)
show(MAN,HOOK+FLOOD+JACK+PRINT+WEEKS+STACKS+PROB+DAYS+ENOUGH+RAINS+LOSE+PILES+DIG+STUDY+LAST,
 open=[(0,C_[2]),(C_[4],C_[5]),(C_[6],C_[7]),(C_[8],20.0),(C_[14],C_[15]),(31.9,C_[16]),(36.95,C_[19]),(41.7,C_[22])],smile=[(20.0,21.15),(C_[12],C_[14]),(C_[18],36.95),(C_[24],99)],frown=[(C_[7],C_[8]),(21.15,C_[10]),(C_[15],31.9),(C_[17],C_[18]),(C_[20],41.7),(C_[23],C_[24])])
MP=(-.02,.12); stance(MAN,0,*MP,0,PI,0); stance(MAN,1.0,*MP,0,PI,.04); stance(MAN,1.9,*MP,.03,PI,-.06); stance(MAN,2.6,*MP,-.05,PI,-.04); stance(MAN,3.44,*MP,-.16,PI,0)
for k,s in(("L",1),("R",-1)): reach(MAN,k,[(0,(MP[0]+s*.50,-.18,1.50)),(.25,(MP[0]+s*.52,-.16,1.62)),(.5,(MP[0]+s*.50,-.18,1.48)),(.75,(MP[0]+s*.52,-.16,1.64)),(1.0,(MP[0]+s*.50,-.16,1.50)),(1.3,(MP[0]+s*.46,-.20,1.66)),(1.9,(MP[0]+s*.36,-.16,1.60)),(2.5,(MP[0]+s*.30,-.10,1.2)),(3.44,(MP[0]+s*.30,-.10,1.0))])
look(MAN,[(0,(.05,0,.12)),(.5,(.12,0,-.15)),(1.1,(-.05,0,.15)),(1.7,(.30,0,0)),(2.2,(.40,0,.1)),(3.4,(.3,0,0))])
TH=thumb("TH"); TH.scale=(1.45,1.45,1.45); visible(TH,[(2.0,C_[1])]); lk(TH,[(2.0,(.13,-.02,.9)),(2.30,(.10,-.08,1.35)),(2.66,(.10,-.08,1.95)),(2.80,(.10,-.08,1.90)),(3.44,(.10,-.08,1.92))]); rk(TH,[(2.0,(0,0,.3)),(2.66,(0,0,.1)),(2.95,(0,.16,.1)),(3.12,(0,-.14,.1)),(3.28,(0,.12,.1)),(3.44,(0,-.05,.1))]); snd("paper",2.45,1.0,pitch=.8); snd("cloth",2.8,.6)

# ========== 1 STREET: the flood comes out of the door ==========
WY=2.5
boxes("pv",[(ST-8+.62*i,.2+.62*j,-.03,.61,.61,.06,(i*7+j*3)%4) for i in range(27) for j in range(4)],["slab0","slab1","slab2","slab3"],.006); box("crb",(ST,-.20,-.05),(18,.16,.14),"curb",.02); box("rdn",(ST,-5.3,-.10),(18,10,.06),"asph",0)
for x in range(-7,8,2): box("lnn",(ST+x,-3.4,-.066),(1.0,.12,.01),"signw",0)
def bricks(x0,x1,z0,z1,y,holes=(),sx=.44,sz=.15):
    L=[];r=0;z=z0;q=random.Random(3)
    while z<z1-.02:
        x=x0-(sx/2 if r%2 else 0)
        while x<x1:
            segs=[(max(x,x0),min(x+sx,x1))]
            for a,b,c,d in holes:
                if z+sz>c+.01 and z<d-.01: segs=[u for s0,s1 in segs for u in((s0,min(s1,a)),(max(s0,b),s1)) if u[1]-u[0]>.03]
            for s0,s1 in segs: L.append(((s0+s1)/2,y,z+sz/2,s1-s0-.014,.16,sz-.014,q.randrange(3)))
            x+=sx
        z+=sz;r+=1
    boxes("br",L,["brk0","brk1","brk2"],.005)
    for a,b in((x0,x1),): box("brb",((a+b)/2,y+.06,z1-.55),(b-a,.10,1.1),"curb",0)
DW=.85
bricks(ST-3.3,ST+3.3,0,5.4,WY,((ST-DW,ST+DW,-1,2.55),(ST-2.95,ST-1.25,.80,2.55),(ST+1.25,ST+2.95,.80,2.55),(ST-2.2,ST-1.2,3.65,4.95),(ST+1.2,ST+2.2,3.65,4.95),(ST-.5,ST+.5,3.65,4.95)))
boxes("mor",[(ST+s*2.1,WY+.09,.40,2.5,.06,.80,0) for s in(-1,1)]+[(ST,WY+.10,3.1,6.6,.06,1.06,0),(ST-2.85,WY+.10,4.3,1.2,.06,1.4,0),(ST+2.85,WY+.10,4.3,1.2,.06,1.4,0)],["curb"],0)
boxes("sfr",[(ST+s*(DW+.05),WY-.06,1.28,.10,.20,2.56,0) for s in(-1,1)]+[(ST,WY-.06,2.60,1.9,.22,.10,0)]+[(ST+s*2.1,WY-.06,z,1.80,.14,.08,0) for s in(-1,1) for z in(.80,2.55)]+[(ST+s*2.1+k*.86,WY-.05,1.68,.07,.12,1.75,0) for s in(-1,1) for k in(-1,0,1)]+[(ST+x,WY-.05,z,1.12,.14,.08,0) for x in(-1.7,0,1.7) for z in(3.63,4.97)]+[(ST+x+k*.5,WY-.04,4.3,.07,.10,1.3,0) for x in(-1.7,0,1.7) for k in(-1,0,1)]+[(ST,WY-.10,5.46,6.9,.44,.18,0)],["frame"],.01)
boxes("sgl",[(ST+x,WY+.05,4.3,.95,.02,1.25,0) for x in(-1.7,0,1.7)],["glass"],0); boxes("sin",[(ST+s*2.15,WY+.95,1.9,2.2,.04,2.6,0) for s in(-1,1)],["glw"],0)
for s,se in((-1,3),(1,5)): goods(ST+s*2.1,WY+.70,1.55,.86,4,se)
boxes("ins",[(ST,WY+3.2,1.5,2.2,.06,3.2,0),(ST-1.05,WY+1.7,1.5,.06,3,3.2,0),(ST+1.05,WY+1.7,1.5,.06,3,3.2,0),(ST,WY+1.7,2.72,2.2,3,.06,0),(ST,WY+1.7,-.03,2.2,3.4,.06,0)],["wtl"],0); light("POINT","insl",(ST,WY+1.3,2.3),(0,0,0),70,(1,.86,.62),STREET,shadow_soft_size=.2)
AWR=["gD","sred"]
for i in range(22):
    x=ST-3.3+.3*i; mesh_("aw",[(x,WY-.1,3.12),(x+.3,WY-.1,3.12),(x+.3,WY-1.0,2.78),(x,WY-1.0,2.78),(x,WY-1.0,2.62),(x+.3,WY-1.0,2.62)],[(0,1,2,3),(3,2,5,4)],AWR[i%2])
boxes("sgb",[(ST,WY-.12,3.38,2.5,.08,.42,0)],["prg"],.015); text3d("sgt","CORNER STORE",(ST,WY-.17,3.28),.255,"tkp",.012)
for x0,x1,h,w_ in((-8.3,-3.34,4.9,"sdA"),(3.34,8.3,5.9,"sdC")):
    c=ST+(x0+x1)/2; w=x1-x0; L=[(c,WY+.1,h/2,w,.3,h,0),(c,WY-.12,h+.04,w+.1,.42,.16,1)]+[(ST+x,WY-.07,z,1.0,.06,1.3,1) for x in(x0+1.1,x1-1.1) for z in(3.7,)]+[(ST+x,WY-.11,z,.84,.02,1.14,2) for x in(x0+1.1,x1-1.1) for z in(3.7,)]+[(c-.6,WY-.07,1.5,2.4,.06,1.7,1),(c-.6,WY-.11,1.5,2.24,.02,1.54,2),(c+1.6,WY-.07,1.15,1.0,.06,2.3,1),(c+1.6,WY-.11,1.1,.8,.03,2.0,3)]; boxes("nb",L,[w_,"frame","glass","doorU"],.008)
for x in(-3.25,3.55): cyl("lpst",(ST+x,.30,1.6),.045,3.2,"iro",.06); lathe("lph",[(.05,0),(.14,.05),(.16,.25),(.10,.33),(.02,.38)],"lampf",(ST+x,.30,3.15),n=20)
light("SUN","ssun",(ST-4,-7,7),(ST,0,0),3.6,(1,.93,.80),FLOOD+CROWD+ENOUGH,angle=.05)
def hf2(x,y): return 1.15*math.exp(-((x/.80)**2+(y/.80)**2)**1.1)+.20*math.exp(-((x/1.5)**2+((y+.2)/1.3)**2)**1.6)-.02
HF=heap("HF",hf2,(-1.9,1.9),(-1.9,1.5),900,seed=6,N=40); visible(HF,FLOOD+CROWD); T=C_[1]
hp=[(T,(ST,WY+.75,0)),(T+.25,(ST,WY+.35,0)),(T+.9,(ST,WY-.85,0)),(T+1.35,(ST,WY-1.45,0)),(T+1.94,(ST,WY-1.72,0))]; lk(HF,hp+[(C_[5],(ST,WY-.3,0))]); keys(HF,"scale",[(T,(.72,.9,1.1)),(T+.25,(.75,1,1.1)),(T+1.0,(1.05,1.05,1.0)),(T+1.94,(1.25,1.15,.92)),(C_[5],(1.3,1,.8))])
q=random.Random(9)
for i in range(70):
    t0=T-.3+q.uniform(0,1.5); T_=q.uniform(.7,1.05); o=slip("ff",s=1.2); p=(ST+q.uniform(-.55,.55),WY+.1-max(0,t0-T)*1.1,q.uniform(.9,2.1)); tx,ty=q.uniform(-2.0,2.0),q.uniform(-1.6,.9); fly(o,t0,T_,p,(tx/T_,(ty-p[1])/T_,q.uniform(1.2,3.4)),.02+.01*q.random(),100+i,[(max(T,t0),C_[2])])
q=random.Random(10); vs=scatter("fl",[(ST+q.uniform(-3,3),q.uniform(-.1,2.2),.02+q.uniform(0,.012),0,0) for i in range(90)],seed=3,tilt=.05); visible(vs,CROWD)
sit=.80
for t,l in((T,.12),(T+.5,-.12),(T+1.0,.10),(T+1.94,-.08)):
    i=next(k for k in range(len(hp)) if hp[k][0]>=t-.001); a,b=hp[max(0,i-1)],hp[i]; u=0 if b[0]==a[0] else (t-a[0])/(b[0]-a[0]); y=a[1][1]+(b[1][1]-a[1][1])*min(1,u); r=MAN["root"]; r.location=(ST+.03,y-.02,1.16-sit+.10*(l>0)); r.rotation_euler=(l,0,PI); r.keyframe_insert("location",frame=1+t*24); r.keyframe_insert("rotation_euler",frame=1+t*24)
    for k_,dv in(("L",.25),("R",-.2)): MAN["hip"+k_].rotation_euler=(1.35+l*dv*3,0,.18 if k_=="L" else -.18); MAN["kn"+k_].rotation_euler=(-.45-dv*l*4,0,0); MAN["hip"+k_].keyframe_insert("rotation_euler",frame=1+t*24); MAN["kn"+k_].keyframe_insert("rotation_euler",frame=1+t*24)
for k,s in(("L",-1),("R",1)): ar(MAN,k,[(T+.22*j,(s*(.42 if j%2 else .56),.12,1.78 if j%2 else 1.66)) for j in range(9)])
look(MAN,[(T,(.1,0,0)),(T+.6,(.15,0,.25)),(T+1.3,(.1,0,-.25)),(T+1.94,(.1,0,0))])
snd("paper_money",T+.02,1.3); snd("leaves",T+.3,1.2,pitch=1.2); snd("paper_money",T+.9,1.1); snd("cloth",T+1.3,.6); snd("door_open",T,.7)
LVA=empty("LVA",(ST+.55,WY-.5,2.50))

# ========== 2 CITY: tower of tickets ==========
def tower(x,y,w,d,h,m,nx,nz,seed,ny=3):
    q=random.Random(seed); L=[(x,y,h/2,w,d,h,0),(x,y,h+.12,w+.2,d+.2,.24,1)]
    for k in range(nz):
        z=1.0+(h-1.6)*(k+.5)/nz
        for i in range(nx): L.append((x-w/2+w*(i+.5)/nx,y-d/2-.01,z,w/nx*.66,.04,(h-1.6)/nz*.62,2 if q.random()<.8 else 3))
        for i in range(ny):
            for s in(-1,1): L.append((x+s*(w/2+.01),y-d/2+d*(i+.5)/ny,z,.04,d/ny*.66,(h-1.6)/nz*.62,2 if q.random()<.8 else 3))
    boxes("tw",L,[m,"frame","twg","twl"],0)
tower(CI+4.0,9,5.2,5,23,"twA",6,20,1); tower(CI-6.6,15,6,5,17,"twC",6,14,2); tower(CI+11,15,6,5,20,"twB",6,16,3); tower(CI-1.0,24,7,5,19,"twD",7,15,4); tower(CI-13,20,6,5,23,"twB",6,18,5); tower(CI+7,26,7,5,28,"twC",7,22,6); tower(CI+19,22,7,5,24,"twD",7,18,7)
paving("cpv",CI-14,CI+16,-8,26,1.0,1.0,["slab0","slab1","slab2","slab3"],off=.5); box("cpg",(CI,10,-.14),(70,60,.1),"curb",0)
TX_,TY_=CI-1.35,5.2
SL=[boxmesh("SLB%d"%i,[(0,0,.14,3.1,1.75,.27,0),(.22,0,.14,2.3,1.35,.285,1)]+[(0,-.876,.045+.045*k,3.1,.012,.012,2) for k in range(5)]+[(1.556,0,.045+.045*k,.012,1.75,.012,2) for k in range(5)],["tk","tkp","tkd"]) for i in range(1)]
T=C_[2]; n=92
for k in range(n):
    t1=T+1.58*(k/(n-1))**.92+.0; z=k*.285; o=inst("sb",SL[0],(0,0,0),Q.uniform(-.05,.05)); px,py=TX_+Q.uniform(-.07,.07),TY_+Q.uniform(-.06,.06)
    if k<14: o.location=(px,py,z); visible(o,TOWER)
    else: lk(o,[(t1-.30,(px,py,z+14)),(t1,(px,py,z)),(t1+.05,(px,py,z+.05)),(t1+.10,(px,py,z))],"QUAD"); visible(o,[(t1-.30,C_[3])])
    if k%9==0: snd("book_put",t1,.9,pitch=.7+.006*k)
for i,(x,y,s) in enumerate(((-4.4,1.6,1),(3.6,1.2,1.1),(5.6,3.5,1.2),(-6.5,4,1.2))):
    cyl("trt",(CI+x,y,.8*s),.09*s,1.7*s,"bark",.13*s); [ball("trf",(CI+x+a*s,y+b*s,(2.1+c)*s),.62*s,"foli" if (i+j)%2 else "foli2",(1,1,.9),16) for j,(a,b,c) in enumerate(((0,0,.3),(-.4,0,-.1),(.4,.1,-.05),(0,-.3,0)))]
for i in range(7): folk("cf",i,CI+(-3.6,-2.9,.9,1.5,2.3,-4.6,3.2)[i],(3.6,2.4,3.2,2.2,3.6,3.0,2.8)[i],(-.9,-.6,.6,.5,.9,-1.0,1.1)[i],TOWER,arm=((2.3,0,0) if i%3==0 else (.2,0,0)))
L7=empty("L7",(TX_+.6,TY_-1,4.3)); light("SUN","csun",(CI-5,-7,8),(CI,0,0),3.4,(1,.92,.80),CITY,angle=.05)

# ========== 3 one dollar, one ticket (the shop counter, close) ==========
T=C_[3]; CQ=(-.35,CY-.18,CZ)
mt_=box("mat_",(CQ[0],CQ[1]-.02,CZ+.004),(.72,.38,.010),"prg",.004); visible(mt_,DOLLAR)
GC=empty("GC"); parent([cyl("gc",(0,0,0),.085,.016,"glowg" if "glowg" in M else "tk",n=56,bev=.003),lathe("gcr",[(.072,.008),(.085,.008),(.085,.012),(.072,.012)],"tkd",n=56),text3d("gct","$1",(0,-.033,.0075),.085,"tki",.003,rot=(0,0,0))],GC)
HNDm=hand("HN1","blus"); HNDm.rotation_euler=(0,0,-2.35); visible(HNDm,DOLLAR); hL=[(T,(-.58,CQ[1]-.20,CZ+.19)),(T+.34,(-.50,CQ[1]-.05,CZ+.07)),(T+.46,(-.50,CQ[1]-.05,CZ+.07)),(T+.85,(-.66,CQ[1]-.26,CZ+.16)),(T+1.20,(-.68,CQ[1]-.28,CZ+.14)),(T+1.78,(-.67,CQ[1]-.27,CZ+.12))]
lk(HNDm,hL); visible(GC,DOLLAR); lk(GC,[(T,(-.58,CQ[1]-.19,CZ+.18)),(T+.34,(-.50,CQ[1]-.04,CZ+.06)),(T+.40,(-.50,CQ[1]-.04,CZ+.022)),(T+1.78,(-.50,CQ[1]-.04,CZ+.022))]); rk(GC,[(T,(.35,0,.2)),(T+.40,(0,0,0)),(T+1.78,(0,0,0))])
TC=slip("TC",s=1.55); visible(TC,DOLLAR); lk(TC,[(T,(.55,CQ[1]+.1,CZ+.02)),(T+.50,(.55,CQ[1]+.1,CZ+.02)),(T+1.0,(-.16,CQ[1]-.03,CZ+.018)),(T+1.78,(-.18,CQ[1]-.03,CZ+.018))]); rk(TC,[(T,(0,0,.5)),(T+.50,(0,0,.5)),(T+1.0,(0,0,-.08)),(T+1.78,(0,0,-.05))]); snd("coin",T+.39,1.2); snd("card_slide",T+.62,1.1); snd("cloth",T+.1,.4)

# ========== 4 7 million in, 27 million out: one layer = one million ==========
T=C_[4]; GLY=boxmesh("GLY",[(-.255+.255*i,-.17+.34*j,.045,.240,.325,.086,0) for i in range(3) for j in range(2)]+[(-.255+.255*i,-.17+.34*j,.045,.246,.07,.089,1) for i in range(3) for j in range(2)],["tk","tkp"]); JY=.4
for x in(-.72,.72): box("jb",(CI+x,JY,.05),(1.0,.92,.10),"marb" if "marb" in M else "wht",.02)
for k in range(7): visible(inst("j7",GLY,(CI-.72+Q.uniform(-.012,.012),JY,.10+.092*k)),JACK)
for k in range(27):
    t1=T+.22+1.72*(k/26)**.95; z=.10+.092*k; o=inst("j27",GLY,(0,0,0)); x=CI+.72+Q.uniform(-.015,.015); lk(o,[(t1-.26,(x,JY,z+3.6)),(t1,(x,JY,z)),(t1+.04,(x,JY,z+.02)),(t1+.08,(x,JY,z))],"QUAD"); visible(o,[(t1-.26,C_[5])]); snd("paper_money" if k%3==0 else "book_put",t1,.55 if k<26 else 1.0,pitch=1.0+.01*k)
rb=MAN["root"]; stance(MAN,T,CI-.02,JY-.15,0,PI-.35,0); [stance(MAN,t,CI-.02,JY-.15,0,PI-.35,l) for t,l in((T+.6,-.05),(T+1.5,-.14),(T+2.1,-.16),(C_[5]-.07,-.10))]
ar(MAN,"L",[(T,(-.28,.08,.86)),(T+.5,(-.28,.08,.86)),(T+1.0,(-.50,.22,1.40)),(T+1.7,(-.50,.22,1.78)),(T+2.0,(-.52,.20,1.66)),(T+2.3,(-.50,.22,1.80)),(C_[5]-.07,(-.52,.2,1.70))]); ar(MAN,"R",[(T,(.28,.08,.86)),(T+1.0,(.50,.22,1.40)),(T+1.7,(.50,.22,1.78)),(T+2.0,(.52,.20,1.66)),(T+2.3,(.50,.22,1.80)),(C_[5]-.07,(.52,.2,1.70))]); look(MAN,[(T,(-.1,0,-.35)),(T+.4,(-.1,0,-.35)),(T+.8,(.15,0,.55)),(T+1.9,(.45,0,.5)),(C_[5]-.07,(.30,0,.1))])
M7=empty("M7",(CI-.72,JY-.4,1.02)); M27=empty("M27",(CI+.72,JY-.4,2.86)); light("AREA","jf",(CI-2.0,-3.6,2.0),(CI,.4,1.2),70,(1,.92,.84),JACK,shape="DISK",size=1.6)

# ========== 5 everyone asks ==========
T=C_[5]; PEO=[("E1",dict(coat="ochr",legs="jean",hair="hair2",skirt=False),-.64,-.15,PI-.12),("E2",dict(coat="wine",legs="wine",skirt=True,hair="hair"),.62,-.05,PI+.12),("E3",dict(coat="teal",legs="gry",hair="hair",mus=True,glasses=True),-.02,.45,PI)]
for i,(n_,kw,x,y,rz) in enumerate(PEO):
    g=person(n_,**kw); show(g,CROWD,frown=[(T,T+.65)],open=[(T+.65,C_[6])]); x+=ST
    for t,l in((T,0),(T+.6,.03),(T+1.0,-.05),(C_[6]-.07,0)): stance(g,t,x,y,0,rz,l)
    d=.10*i; ar(g,"L",[(T,(-.28,.08,.86)),(T+.45+d,(-.28,.10,.90)),(T+.80+d,(-.42,.32,1.22)),(T+1.4,(-.40,.32,1.16)),(C_[6]-.07,(-.43,.32,1.23))]); ar(g,"R",[(T+.16*j,(.10+.03*(j%2),.06,1.82)) for j in range(4)]+[(T+.80+d,(.42,.32,1.22)),(T+1.4,(.40,.32,1.16)),(C_[6]-.07,(.43,.32,1.23))]); look(g,[(T,(.1,0,.3-.3*i)),(T+.7,(-.05,.18*(1-i),0)),(T+1.3,(-.05,-.15,0)),(C_[6]-.07,(0,.12,0))])
for i in range(10):
    b,a=folk("ef",i,ST+(-2.2,-1.55,-1.0,-.45,.25,.85,1.4,2.05,-2.6,2.6)[i],(1.0,.75,1.25,1.45,1.35,1.2,.8,1.1,1.6,1.6)[i],PI+Q.uniform(-.3,.3),CROWD); rk(a,[(T+.22*j,((2.45 if j%2 else 2.15),.35 if (i%2) else .1,0)) for j in range(10)])
snd("crowd",T,.8,dur=2.0); snd("cloth",T+.8,.6)

# ========== 6 print hall ==========
boxes("prf",[(PR,4,-.03,9,24,.06,0),(PR-3.0,4,2.5,.1,24,5,1),(PR+3.0,4,2.5,.1,24,5,1),(PR,13.5,2.5,9,.1,5,1),(PR,4,4.6,9,24,.1,2)]+[(PR+s*2.94,y,1.1,.05,2.2,.10,3) for s in(-1,1) for y in range(-5,13,2)],["whf","whw","stl","gD"],0)
visible(boxes("prl",[(PR+x,1.5+3*k,4.5,.30,2.0,.05,0) for x in(-1.1,1.1) for k in range(5)],["tube"],0),PRH)
def printer():
    e=empty("pr"); parent([box("a",(0,0,.42),(.74,.78,.84),"pbei",.03,4),box("b",(-.03,0,1.00),(.68,.72,.34),"pbei",.04,4),box("c",(-.385,0,.93),(.03,.44,.06),"pdk",.004),box("d",(-.50,0,.80),(.30,.46,.03),"pdk",.008),box("e",(-.18,-.20,1.185),(.20,.16,.02),"pdk",.004),box("f",(-.18,-.20,1.197),(.14,.10,.01),"scr",0),box("g",(.02,-.392,.45),(.55,.012,.5),"pdk",.004),box("g2",(.02,-.400,.56),(.44,.012,.16),"pbei",.004),box("g3",(.02,-.400,.34),(.44,.012,.16),"pbei",.004)],e); return bake("PRI",e)
PRI=printer(); SHT=boxmesh("SHT",[(0,0,0,.34,.40,.004,1)]+[(-.085+.17*i,-.12+.12*j,0,.15,.10,.007,0) for i in range(2) for j in range(3)],["tk","tkp"]); PST=boxmesh("PST",[(0,0,.5,.34,.40,1,0),(0,0,.5,.344,.404,.90,0)]+[(0,0,.04+.08*k,.346,.406,.02,1) for k in range(12)],["tkp","tk"])
for s in(-1,1):
    for k in range(7):
        y=-.2+1.35*k; x=PR+s*1.06; inst("pri",PRI,(x,y,0),0 if s>0 else PI); ox=x-s*.50; st_=inst("ps",PST,(ox,y,.815)); keys(st_,"scale",[(C_[6],(1,1,.10+.05*(k%3))),(C_[8]-.07,(1,1,.62+.05*(k%3)))],"LINEAR")
        if k<6:
            for j in range(2):
                o=inst("sh",SHT,(0,0,0),0 if s>0 else PI); L=[];K=[]; t=C_[6]-.1*k%.3+j*.16
                while t<C_[8]:
                    top=.83+(.10+.05*(k%3))+(.52)*(t-C_[6])/(C_[8]-C_[6]); L+=[(t,(x-s*.20,y,.94)),(t+.14,(x-s*.62,y,max(1.02,top+.10))),(t+.24,(ox-s*.02,y,top+.01)),(t+.305,(ox,y,top-.03))]; K+=[(t,(0,0,0)),(t+.14,(0,s*-.25,0)),(t+.24,(0,0,0)),(t+.305,(0,0,0))]; t+=.32
                lk(o,L,"LINEAR"); rk(o,[(a,(b[0],b[1],0 if s>0 else PI)) for a,b in K],"LINEAR"); visible(o,PRH)
for i in range(11): snd("paper",C_[6]+.05+.25*i,.7,pitch=1.3)
light("AREA","pk",(PR-1.2,-2.2,3.6),(PR,1.5,.8),150,(1,.95,.88),PRH,shape="DISK",size=2); light("AREA","pf",(PR,5,4.2),(PR,5,0),170,(.90,.96,1),PRH,shape="RECTANGLE",size=4,size_y=8)
T=C_[6]; MAN["root"].rotation_euler=(0,0,0); walk(MAN,T,C_[7]-.07,(PR+.03,5.6),(PR-.02,1.5),arms=False,step="step_stone",vol=.6); AST=inst("ast",STK[0],(0,.36,.90)); AST.scale=(1,1,.62); AST.parent=MAN["root"]; visible(AST,PRINT)
for k,s in(("L",-1),("R",1)): ar(MAN,k,[(t,(s*.25,.34,1.02)) for t in(T,T+1.2,C_[7]-.07)])
look(MAN,[(T+.3*j,(.05,0,.5 if j%2 else -.5)) for j in range(9)])
for i,(x,y,n_) in enumerate(((-.38,4.6,1),(.40,3.3,2),(-.36,7.0,3),(.4,8.3,2))): visible(inst("aist",STK[n_],(PR+x*1.0,y+1.2,0),.1*i,.8),PRINT)
# ---- 7 weeks: a calendar loses its leaves, he falls asleep on a stack ----
T=C_[7]; KX,KY,K0=PR+.34,-1.02,1.86
CAL=[box("ca0",(KX,KY+.06,1.56),(.66,.04,.80),"crd",.01),box("ca1",(KX,KY-.01,1.90),(.60,.13,.12),"sred",.012)]+[cyl("ca2",(KX+x,KY+.0,1.96),.014,.08,"iro",n=10) for x in(-.2,0,.2)]+[box("cal",(KX+s*.28,KY+.10,.60),(.04,.04,1.3),"iro",.004) for s in(-1,1)]
for o in CAL: visible(o,WEEKS)
for w in range(5):
    e=empty("LF%d"%w,(KX,KY-.060+.014*w,K0)); P=[box("lf",(0,0,-.29),(.56,.005,.56),"signw",0),text3d("lw","WEEK",(0,-.004,-.20),.125,"ink",.001),text3d("ln",str(w+1),(0,-.004,-.50),.30,"sred",.001)]; parent(P,e); visible(e,WEEKS)
    if w<4:
        t0=T+.10+.27*w; lk(e,[(t0,(KX,KY-.060+.014*w,K0)),(t0+.12,(KX-.04,KY-.18,K0+.10)),(t0+.34,(KX+.20,KY-.34,K0-.25)),(t0+.62,(KX+.75,KY-.42,K0-1.35))],"LINEAR"); rk(e,[(t0,(0,0,0)),(t0+.12,(-.7,0,0)),(t0+.34,(-.35,.25,.2)),(t0+.62,(.35,.5,.5))],"LINEAR"); snd("paper_tear",t0+.02,.9)
ms=PR-.34; stb=[visible(inst("wst",STK[1],(ms+.02,-1.36+.0,0),0,1.15),WEEKS)]
stance(MAN,T,ms,-.90,0,PI-.15,.10); [stance(MAN,t,ms,-.90,0,PI-.15,l) for t,l in((T+.35,.28),(T+.5,.16),(T+.9,.36),(T+1.05,.24),(C_[8]-.07,.50))]; look(MAN,[(T,(-.2,0,0)),(T+.35,(-.5,0,.1)),(T+.5,(-.05,0,.1)),(T+.9,(-.55,0,0)),(T+1.05,(-.1,0,-.1)),(C_[8]-.07,(-.6,0,0))])
for k,s in(("L",1),("R",-1)): reach(MAN,k,[(t,(ms+s*.16+.03,-1.34,1.08)) for t in(T,T+.35,T+.5,T+.9,T+1.05,C_[8]-.07)])
snd("breath",T+.75,.8)

# ========== 8 warehouse: stacks and stacks ==========
boxes("whx",[(WH,14,-.03,60,60,.06,0),(WH,34,5,60,.2,11,1),(WH-22,14,5,.2,60,11,1),(WH+22,14,5,.2,60,11,1),(WH,14,9.2,60,60,.1,1)]+[(WH,4+6*k,8.6,44,.22,.35,2) for k in range(6)]+[(WH+x,33.8,5,.35,.2,11,2) for x in range(-20,21,5)],["whf","whw","stl"],0); visible(boxes("whl",[(WH+x,3+6*k,8.2,.5,2.6,.10,0) for x in(-9,-3,3,9) for k in range(5)],["tube"],0),WHH)
PALL=boxmesh("PAL",[(0,-.4+.2*i,.10,1.05,.14,.03,0) for i in range(5)]+[(x,0,.05,.08,1.0,.08,0) for x in(-.45,0,.45)],["pal"]); q=random.Random(12)
WHST=sp(8,9)
for i in range(-9,10):
    for j in range(-4,20):
        x,y=WH+i*1.28,1.2+j*1.35
        if abs(i)<1 and j<1 or j<0 and abs(i)<1-j*.5: continue
        o=inst("wp",PALL,(x,y,0)); visible(o,WHST)
        for a in(-1,1):
            for b in(-1,1): s=inst("ws",STK[q.randrange(4)],(x+a*.245,y+b*.265,.115),0,(1)); s.scale=(1,1,q.uniform(.9,1.5)); visible(s,WHST)
T=C_[8]; visible(inst("wp0",PALL,(WH,1.05,0)),WHST)
for a in(-1,1):
    for b in(-1,1): visible(inst("ws0",STK[0],(WH+a*.245,1.05+b*.265,.115),0,1),WHST)
MZ=.115+22*.032+.006
stance(MAN,T,WH,1.0,MZ,PI,0); hop_=[(T+.1,0),(T+.3,.10),(T+.48,0),(T+.7,.10),(T+.88,0),(T+1.2,0),(T+2.0,-.06),(C_[9]-.07,0)]
for t,h_ in hop_: stance(MAN,t,WH,1.0,MZ+max(0,h_),PI,-.06 if h_>0 else h_)
for k,s in(("L",-1),("R",1)): ar(MAN,k,[(T,(s*.30,.30,1.30)),(T+.3,(s*.48,.20,1.78)),(T+.48,(s*.52,.20,1.62)),(T+.7,(s*.48,.20,1.80)),(T+1.1,(s*.50,.20,1.70)),(T+1.6,(s*.66,.10,1.40)),(T+2.2,(s*.70,.02,1.46)),(C_[9]-.07,(s*.68,.05,1.36))])
look(MAN,[(T,(.1,0,0)),(T+1.1,(.15,0,0)),(T+1.6,(.05,0,.4)),(T+2.3,(.05,0,-.4)),(C_[9]-.07,(.05,0,0))]); snd("book_put",T+.48,.9,pitch=.6); snd("book_put",T+.88,.9,pitch=.6); snd("cloth",T+1.3,.5)
light("AREA","wk",(WH-3,-3.5,5.5),(WH,2,1),420,(1,.94,.84),WHH,shape="DISK",size=2.4); light("AREA","wt",(WH,13,8),(WH,13,0),1500,(1,.96,.90),WHH,shape="RECTANGLE",size=18,size_y=20); light("AREA","wf",(WH+3,-4,2.5),(WH,1,1.5),110,(.78,.88,1),WHH,shape="DISK",size=2.5)
# ---- 9 one problem ----
T=C_[9]; stance(MAN,T,WH,1.0,MZ,PI,0); [stance(MAN,t,WH,1.0,MZ,PI,l) for t,l in((T+.3,.03),(C_[10]-.07,.08))]; ar(MAN,"L",[(T,(-.40,.24,1.30)),(T+.3,(-.28,.1,.90)),(C_[10]-.07,(-.27,.1,.88))]); ar(MAN,"R",[(T,(.40,.24,1.30)),(T+.32,(.17,.20,1.56)),(T+.6,(.14,.20,1.58)),(C_[10]-.07,(.15,.20,1.57))]); look(MAN,[(T,(.1,0,0)),(T+.22,(0,0,0)),(T+.45,(-.15,0,.12)),(C_[10]-.07,(-.2,0,.15))]); snd("cloth",T+.2,.6)

# ========== 10 the machine in the store ==========
T=C_[10]; SX,SY=MX,MY-.285
q=random.Random(5)
for x,y,n_,s in((-.16,CY-.10,1,.8),(-.70,CY-.06,2,1.2),(-1.22,CY+.1,3,1.3),(1.24,CY+.05,3,1.25),(1.24,CY-.28,2,1.0)): o=inst("mst",STK[n_],(x,y,CZ)); o.scale=(1,1,s); visible(o,MACH)
for i,(x,y,z) in enumerate([(x,y,z) for x in(-1.5,-.92,-.34,.24,.82,1.40) for y,zz in((.42,1),(-.02,0)) for z in range(2 if zz else 1)]):
    if y<.1 and -.5<x<1.0: continue
    visible(inst("mbx",BX,(x+q.uniform(-.02,.02),y,z*.365),q.uniform(-.06,.06)),MACH)
def feed(t0,t1,d,S_,src,hi=.22,s=1.0):
    t=t0;i=0
    while t<t1-.05:
        o=slip("fd",s=s); a=min(d*1.9,.52); lk(o,[(t-a,src),(t-a*.45,((src[0]+SX)/2,SY-.22,CZ+.17+hi)),(t-.08,(SX,SY-.13,CZ+.172)),(t+.10,(SX,SY+.16,CZ+.170))],"LINEAR"); rk(o,[(t-a,(0,0,0)),(t-a*.45,(-.3,.5,.9)),(t-.08,(0,0,PI/2)),(t+.10,(0,0,PI/2))],"LINEAR"); visible(o,[(max(S_[0][0],t-a),min(t+.10,S_[0][1]))]); snd("click",t,.8 if s<1.2 else .6,pitch=1.0+.05*(i%2)); snd("card_slide",t-.1,.35); LEDT.append(t); t+=d; i+=1
LEDT=[]; feed(T+.02,C_[11],.30,MACH,(-.16,CY-.10,CZ+.75))
# ---- 11 clock ----
T=C_[11]; rk(HM,[(0,(0,0,0)),(3.5,(0,2.5,0)),(C_[10],(0,.5,0)),(T-.07,(0,1.5,0)),(T,(0,0,0)),(C_[12]-.07,(0,5*PI,0)),(C_[12],(0,0,0)),(C_[13]-.07,(0,5*PI,0)),(C_[13],(0,0,0)),(C_[14]-.07,(0,6*PI,0)),(C_[14],(0,0,0)),(C_[15]-.07,(0,8*PI,0)),(C_[16],(0,0,0)),(C_[17]-.04,(0,0,0)),(C_[24],(0,1,0)),(END,(0,1.6,0))],"LINEAR")
rk(HH,[(0,(0,2.0,0)),(C_[10],(0,2.0,0)),(T,(0,.0,0)),(C_[12]-.07,(0,1.2,0)),(C_[12],(0,.6,0)),(C_[13]-.07,(0,1.6,0)),(C_[13],(0,2.2,0)),(C_[14]-.07,(0,3.4,0)),(C_[14],(0,4.0,0)),(C_[15]-.07,(0,5.6,0)),(C_[16],(0,0,0)),(C_[17]-.04,(0,0,0)),(C_[24],(0,2.4,0)),(END,(0,2.5,0))],"LINEAR")
for i in range(6): snd("clock",T+.05+.25*i,1.0)
# ---- 12 to 14 day one, two, three ----
q=random.Random(15); CKY=1.78
show(CK,MACH+DAYS+ENOUGH,smile=[(C_[10],C_[13])],frown=[(C_[13],C_[16])])
stance(CK,C_[10],.10,CKY,0,PI,0); stance(CK,C_[11]-.07,.10,CKY,0,PI,.05); ar(CK,"L",[(C_[10],(-.28,.16,1.0)),(C_[11]-.07,(-.28,.18,1.02))]); ar(CK,"R",[(C_[10],(.28,.16,1.0)),(C_[11]-.07,(.28,.18,1.02))]); look(CK,[(C_[10],(0,0,-.3)),(C_[10]+1.5,(-.15,0,-.4)),(C_[11]-.07,(-.1,0,-.2))])
for d,(i,ln,hd) in enumerate(((12,.02,-.05),(13,.24,-.45),(14,.52,-.75))):
    a,b=C_[i],C_[i+1]-.07; S_=sp(i); stance(CK,a,.12,CKY,0,PI,ln); stance(CK,(a+b)/2,.12,CKY,0,PI,ln+.04); stance(CK,b,.12,CKY,0,PI,ln+.07); look(CK,[(a,(hd,0,0)),((a+b)/2,(hd-.1,.08*d,.05)),(b,(hd-.18,.12*d,0))])
    for k,s in(("L",1),("R",-1)): reach(CK,k,[(t,(.12+s*(.26+.05*d),CY+.24-.05*d,CZ+.05)) for t in(a,(a+b)/2,b)])
    L=[(x,CY+y,CZ,n_) for x,y,n_ in((-1.35,-.02,3),(-.86,.10,3),(-.40,-.05,2),(1.22,.0,3))]
    for x,y,z,n_ in L: o=inst("dst",STK[n_],(x,y,z)); o.scale=(1,1,(1.25,1.15,1.05)[d]*(1+.1*math.sin(x*9))); visible(o,S_)
    for x in(-1.55,-.98,.52,1.10,1.66):
        for z in range(3 if abs(x)>1.3 else 2): visible(inst("dbx",BX,(x+q.uniform(-.03,.03),.32+q.uniform(-.03,.03),z*.365),q.uniform(-.08,.08)),S_)
    feed(a+.02,C_[i+1],.17-.03*d,S_,(-.40,CY-.05,CZ+.95),.35)
    # he pushes tickets in, seen from the side
    xm=-.50; stance(MAN,a,xm,-.02,0,-.55,.10+.02*d); [stance(MAN,t,xm,-.02,0,-.55,l) for t,l in((a+.3,.20),(a+.6,.10),(b,.20))]; 
    for k,o_ in(("L",0),("R",1)): reach(MAN,k,[(a+.15*j,(.16+.20*((j+o_)%2),CY-.36-.10*((j+o_)%2),CZ+.14+.10*((j+o_)%2))) for j in range(int((b-a)/.15)+1)])
    look(MAN,[(a,(-.1,0,-.3)),(b,(-.1,0,-.5))]); snd("clock",a+.1,.8); snd("clock",a+.6,.8); snd("paper_money",a+.25,.7)
for n_,i,e1,c1,e2,c2 in(("da",12,150,(1,.93,.78),70,(.80,.90,1)),("db",13,190,(1,.42,.12),45,(.9,.75,.7)),("dc",14,42,(.45,.58,1),40,(.40,.50,1))): inlight(n_,0,sp(i),e1,c1,e2,c2,y=-2.4,z=3.0)
light("AREA","dtp",(0,.9,4.6),(0,1.2,1),70,(1,.95,.86),sp(12,13),shape="RECTANGLE",size=3.4,size_y=1.2); light("SPOT","dnl",(.1,.6,4.4),(.1,1.1,1.0),230,(1,.80,.50),D3,spot_size=1.0,shadow_soft_size=.15)
for i,t in enumerate(sorted(LEDT)): pass
LT=sorted(LEDT); sk(LED,[(0,.6)]+[x for t in LT for x in((t-.04,.6),(t,1.5),(t+.06,.6))],"CONSTANT")

# ========== 15 the store says: enough ==========
T=C_[15]; SHH=empty("SHH",(ST,WY-.03,2.60)); parent([boxes("shu",[(0,0,.06+.125*i-2.60,1.68,.05,.115,0) for i in range(21)],["shtr"],.018),boxes("shs",[(0,-.035,1.42-2.60,1.30,.02,.40,0)],["sred"],.008),text3d("sht","CLOSED",(0,-.050,1.31-2.60),.30,"signw",.004)],SHH); visible(SHH,ENOUGH+RAINS+LOSE); TS=32.06
visible(SHH,[(TS-.20,C_[16])]+RAINS+LOSE); keys(SHH,"scale",[(TS-.20,(1,1,.03)),(TS,(1,1,1)),(TS+.06,(1,1,.96)),(TS+.12,(1,1,1)),(C_[19],(1,1,1))],"QUAD"); 
# the shutter waits rolled up behind the sign: hide everything above the door
box("shc",(ST,WY-.02,2.98),(1.9,.24,.66),"prg",.01); snd("metal_plate_heavy",TS,1.6,pitch=.8); snd("chain",TS-.22,.8)
stance(CK,T,ST+.0,WY+.32,0,PI,0); [stance(CK,t,ST,WY+.32,0,PI,l) for t,l in((T+.6,.04),(T+.85,0),(T+1.3,.05),(TS-.25,0),(TS-.05,.0))]
ar(CK,"R",[(T,(.28,.10,.88)),(T+.45,(.28,.10,.88)),(T+.75,(.16,.44,1.45)),(T+1.05,(.24,.44,1.45)),(T+1.25,(.10,.44,1.45)),(T+1.45,(.24,.44,1.45)),(TS-.25,(.30,.25,1.9)),(TS-.05,(.28,.2,1.5))]); ar(CK,"L",[(T,(-.28,.10,.88)),(TS-.05,(-.26,.05,.92))]); look(CK,[(T,(-.1,0,0)),(T+.8,(0,0,.3)),(T+1.05,(0,0,-.3)),(T+1.3,(0,0,.3)),(T+1.55,(0,0,-.1)),(TS-.05,(0,0,0))])
TR=empty("TR",(ST-.0,0,0)); parent([inst("tb",BX,(a*.29,b*.22,.20+.365*c),0) for a in(-1,1) for b in(-1,1) for c in range(2)]+[boxes("tr",[(0,0,.16,1.25,.95,.05,0),(0,-.0,.10,1.0,.1,.06,0)],["stl"],.01)]+[cyl("tw",(a*.5,b*.38,.07),.07,.05,"tyre",rot=(0,PI/2,0),n=20) for a in(-1,1) for b in(-1,1)],TR); visible(TR,ENOUGH)
lk(TR,[(T,(ST+.62,-.05,0)),(T+.55,(ST+.62,.75,0)),(TS-.05,(ST+.62,.82,0)),(TS+.2,(ST+.64,.62,0)),(C_[16]-.07,(ST+.64,.58,0))]); snd("cart",T+.05,.9)
stance(MAN,T,ST-.42,-.45,0,-.20,.16); [stance(MAN,t,ST-.42,y,0,rz,l) for t,y,rz,l in((T+.55,.30,-.20,.10),(T+1.2,.32,-.20,0),(TS-.06,.34,-.15,.02),(TS+.14,.16,-.15,-.20),(C_[16]-.07,.14,-.15,-.12))]
for k,s in(("L",-1),("R",1)): ar(MAN,k,[(T,(s*.16,.44,1.10)),(T+.55,(s*.16,.44,1.10)),(T+1.1,(s*.28,.12,.90)),(TS-.05,(s*.28,.12,.92)),(TS+.16,(s*.50,.30,1.66)),(TS+.5,(s*.16,.10,1.76)),(C_[16]-.07,(s*.15,.10,1.77))])
look(MAN,[(T,(-.1,0,0)),(TS-.05,(0,0,0)),(TS+.15,(.2,0,0)),(C_[16]-.07,(-.1,0,0))]); [snd("step_stone",T+.1+.25*i,.5) for i in range(2)]
# ---- 16 time's up ----
T=C_[16]; rk(KC,[(0,(0,0,0)),(T,(0,-.10,0))]+[(T+.045*i,(0,.11 if i%2 else -.11,0)) for i in range(1,16)]+[(C_[24],(0,0,0))],"LINEAR"); snd("phone",T,1.4); snd("bell",T+.02,.9)

# ========== 17 rain: a wall of boxes never made it ==========
T=C_[17]; q=random.Random(16); k=0
for lay,(y,n0,z0) in enumerate(((1.35,9,6),(.80,9,4),(.25,7,1))):
    for i in range(-n0//2,n0//2+1):
        zz=max(0,z0-abs(i)//(2 if lay else 3)-(1 if (i*3+lay)%4==0 else 0))
        for z in range(zz):
            x=ST+.55+i*.60+(.1*lay)
            if lay==2 and abs(x-(ST-.62))<.75: continue
            visible(inst("rbx",BX,(x+q.uniform(-.03,.03),y+q.uniform(-.03,.03),z*.365),q.uniform(-.07,.07)),RAINS+LOSE)
RN=rain("RN",ST-4,ST+4,-.25,2.2,420,RAINS+LOSE,h=6.0,seed=4,w=.0045,l=.26)
for i,(x,y,r) in enumerate(((-1.3,-.9,.7),(.9,-1.3,.9),(2.2,-.7,.6),(-2.6,-1.5,.8),(0,-2.4,.9),(-.5,.12,.34),(1.9,-2.5,.7))): pu=plate("pu",[[(r*(1+.16*math.sin(3*a+i)+.1*math.sin(5*a+2*i))*math.cos(a),.42*r*(1+.16*math.sin(3*a+i))*math.sin(a)) for a in[2*PI*k/40 for k in range(40)]]],.008,"pud",(ST+x,y,-.060 if y<-.3 else .004),.002); visible(pu,RAINS+LOSE)
q=random.Random(17)
for i in range(34):
    x,y=ST+q.uniform(-1.6,1.6),q.uniform(-2.2,.1); z=-.050 if y<-.28 else .012; t=T+q.uniform(0,4.2); e=lathe("spl",[(.050,0),(.055,.004),(.045,.006)],"spray",(x,y,z),n=16); sk(e,[(t,.05),(t+.16,1.3),(t+.2,1.4)],"LINEAR"); visible(e,[(max(T,t),min(C_[19],t+.2))])
stance(MAN,T,ST-.62,.20,0,PI-.10,.05); [stance(MAN,t,ST-.62,.20,0,PI-.10,l) for t,l in((T+.8,.10),(T+1.6,.06),(C_[18]-.07,.12))]
ar(MAN,"L",[(T,(-.30,.16,1.0)),(T+.6,(-.48,.28,1.16)),(T+1.2,(-.46,.26,1.10)),(C_[18]-.07,(-.30,.1,.90))]); ar(MAN,"R",[(T,(.30,.16,1.0)),(T+.6,(.48,.28,1.16)),(T+1.2,(.46,.26,1.10)),(C_[18]-.07,(.30,.1,.90))]); look(MAN,[(T,(.0,0,.5)),(T+.9,(-.1,0,-.5)),(T+1.7,(-.2,0,.4)),(C_[18]-.07,(-.35,0,0))])
light("AREA","rk",(ST-2.5,-4.5,5),(ST,.5,1),260,(.66,.78,1),RAINS+LOSE,shape="DISK",size=3); light("AREA","rf",(ST+2.5,-3.5,2),(ST,.5,1),70,(1,.80,.55),RAINS+LOSE,shape="DISK",size=2); snd("thunder",T+.1,.9); snd("sigh" if False else "breath",C_[18]+.95,.8)
# ---- 18 now he can lose ----
T=C_[18]; stance(MAN,T,ST-.62,.20,0,PI,0); [stance(MAN,t,ST-.62,.20,0,PI,l) for t,l in((T+.6,.04),(T+1.0,-.05),(C_[19]-.07,.02))]
WTK=slip("WTK",s=1.5); WTK.parent=None; visible(WTK,LOSE); wp=[(T,(ST-.66,-.20,1.36)),(T+.55,(ST-.66,-.22,1.40)),(T+.72,(ST-.50,-.35,1.52)),(T+1.1,(ST+.05,-.55,1.60)),(T+1.5,(ST+.70,-.75,1.25)),(C_[19]-.07,(ST+1.3,-.9,1.35))]; lk(WTK,wp); rk(WTK,[(T,(PI/2-.5,0,0)),(T+.55,(PI/2-.4,0,.05)),(T+.9,(1.9,.8,.9)),(T+1.3,(3.0,-.4,2.0)),(C_[19]-.07,(4.4,.6,3.2))])
reach(MAN,"L",[(T,(ST-.54,-.17,1.34)),(T+.55,(ST-.54,-.19,1.38)),(T+.85,(ST-.34,-.30,1.50)),(T+1.1,(ST-.40,-.10,1.58)),(C_[19]-.07,(ST-.50,.02,1.72))]); reach(MAN,"R",[(T,(ST-.78,-.17,1.34)),(T+.55,(ST-.78,-.19,1.38)),(T+.85,(ST-.62,-.34,1.45)),(T+1.1,(ST-.84,-.05,1.60)),(C_[19]-.07,(ST-.74,.02,1.72))]); look(MAN,[(T,(-.35,0,0)),(T+.55,(-.3,0,0)),(T+.8,(.05,0,.35)),(T+1.3,(.0,0,.6)),(C_[19]-.07,(.0,0,.1))]); snd("wind",T+.5,.7,dur=1.3); snd("paper",T+.62,.8)

# ========== 19 the draw ==========
boxes("tvf",[(TV,1,-.05,16,16,.10,0),(TV,-.2,.02,9,5.4,.04,0)],["stg"],0); v=[];f=[]; n=130
for i in range(n+1): a=i/n; x=TV-6.5+13*a; y=4.2+.16*math.sin(a*120); v+=[(x,y,0),(x,y,7)]
mesh_("crt",v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],"cur2"); boxes("tvt",[(TV,3.7,4.9,13,.3,.5,0)],["cur"],.05)
for i in range(17): visible(ball("bul",(TV-4+.5*i,3.50,4.72),.075,"glw",seg=12),TVS)
DRX,DRY,DRZ=TV+.0,.9,1.95; DR_=empty("DR_",(DRX,DRY,DRZ)); R_=.62
parent([curve("dg",[(R_*math.cos(b)*math.cos(a),R_*math.cos(b)*math.sin(a),R_*math.sin(b)) for b in[2*PI*i/40 for i in range(40)]],.008,"cage",True) for a in[PI*k/7 for k in range(7)]]+[curve("dh",[(R_*math.cos(z)*math.cos(b),R_*math.cos(z)*math.sin(b),R_*math.sin(z)) for b in[2*PI*i/48 for i in range(48)]],.007,"cage",True) for z in(-.9,-.45,0,.45,.9)],DR_)
DR_.rotation_euler=(0,PI/2,0); rk(DR_,[(C_[19],(0,PI/2,0)),(C_[19],(0,PI/2,0)),(C_[20]-.04,(3.6,PI/2,0))],"LINEAR")
for s in(-1,1): cyl("dax",(DRX+s*.75,DRY,DRZ),.03,.30,"brass",rot=(0,PI/2,0),n=18); box("dst",(DRX+s*.86,DRY,DRZ/2+.03),(.08,.24,DRZ+.06),"brass",.02); box("dsf",(DRX+s*.86,DRY,.07),(.24,.7,.10),"brass",.02)
def nball(name,n_,c,r=.095):
    e=empty(name); P=[ball("b",(0,0,0),r,"bl%d"%c,seg=26)]
    for s in(-1,1): P+=[cyl("bd",(0,s*(r-.006),0),r*.58,.012,"signw",rot=(PI/2,0,0),n=28,bev=0),text3d("bt",str(n_),(0,s*(r+.0005),-r*.28),r*.78,"ink",.0006,rot=(PI/2,0,0 if s<0 else PI))]
    parent(P,e); return bake(name,e)
NB=[nball("NB%d"%i,n_,i%6) for i,n_ in enumerate((3,7,12,18,21,26,29,33,35,38,41,44))]; q=random.Random(18); T=C_[19]
for i in range(44):
    o=inst("nb",NB[i%12],(0,0,0),s=.92); a0=q.uniform(0,6.28); r=q.uniform(.12,.47); w=q.uniform(4,8)*(1 if i%3 else -1); ph=q.uniform(0,6); xx=q.uniform(-.38,.38); rr=min(r,math.sqrt(max(.01,.50**2-xx**2))); L=[];K=[]
    for k_ in range(int((C_[20]-T)*12)+2): t=T+k_/12; an=a0+w*(t-T); q2=rr*(.75+.25*math.sin(ph+5*(t-T))); L.append((t,(DRX+xx*math.cos(.9*(t-T)+ph*.1),DRY+q2*math.cos(an),DRZ-.05+q2*math.sin(an)*.9))); K.append((t,(w*(t-T),0,ph+2*(t-T))))
    lk(o,L,"LINEAR"); rk(o,K,"LINEAR"); visible(o,DRUM)
RY=.10   # rail in front, balls roll from left to right
boxes("rl",[(TV,RY+s*.085,1.02,2.6,.03,.06,0) for s in(-1,1)]+[(TV,RY,.965,2.6,.20,.03,1)]+[(TV+x,RY,.48,.10,.14,.94,0) for x in(-1.1,1.1)],["brass","mbk"],.006)
curve("rch",[(DRX-.95,RY+.12+.35,1.52),(DRX-1.05,RY+.18,1.38),(DRX-1.10,RY,1.16)],.02,"brass"); curve("rch2",[(DRX-.80,RY+.12+.35,1.52),(DRX-.88,RY+.12,1.38),(DRX-.95,RY,1.16)],.02,"brass")
for i in range(6):
    o=inst("rb",NB[(i*5+2)%12],(0,0,0),s=1.25); t0=T-.50+.26*i; L=[];K=[]; end=.98-.25*i
    for k_ in range(13):
        u=k_/12; t=t0+1.0*u
        if u<.25: w=u/.25; p=(-1.0,.42-.32*w,1.60-.46*w*w); d=w*.4
        else: w=(u-.25)/.75; d=.4+(end+1.0)*w*(2-w)*.9; p=(-1.0+(end+1.0)*w*(2-w)*.97,RY,1.145)
        L.append((t,(TV+p[0],p[1],p[2]))); K.append((t,(0,d/.119,0)))
    t2=C_[20]; L.append((max(t0+1.05,t2+.1),(TV+end,RY,1.145))); K.append((max(t0+1.05,t2+.1),(0,(.4+(end+1.0)*.9+.1)/.119,0))); lk(o,L,"LINEAR"); rk(o,K,"LINEAR"); visible(o,[(max(T,t0),C_[20])]); 
    if t0>T-.3: snd("wood_light",max(T,t0+.25),.7)
snd("dice",T+.0,1.0); snd("dice",T+.55,.9); snd("machine",T,.4,dur=1.2)
light("AREA","tk1",(TV-2.5,-3.6,4.2),(TV,.6,1.4),230,(1,.92,.80),TVS,shape="DISK",size=1.6); light("AREA","tk2",(TV+2.8,-3.4,2.4),(TV,.6,1.4),80,(.70,.80,1),TVS,shape="DISK",size=2); light("AREA","tcu",(TV,.8,6.2),(TV,4.2,2.5),170,(1,.55,.45),TVS,shape="DISK",size=3)
# ---- 20 his, or never bought? ----
T=C_[20]; X1,X2=TV-1.05,TV+1.22
dr=[o for o in []]
def hp1(x,y): return 1.55*math.exp(-((x/1.0)**2+(y/.95)**2)**1.05)+.18*math.exp(-((x/1.5)**2+(y/1.3)**2)**2)-.02
def hp2(x,y): return .86*math.exp(-((x/.62)**2+(y/.66)**2)**1.05)+.12*math.exp(-((x/1.0)**2+(y/1.0)**2)**2)-.02
H1=heap("H1",hp1,(-1.9,1.9),(-1.7,1.7),1000,(X1-.35,.75,.045),seed=21,N=40); H2=heap("H2",hp2,(-1.3,1.3),(-1.25,1.25),480,(X2+.05,.35,.045),("tkg","tkgp","tkgd"),seed=22,N=32); visible(H1,PILES); visible(H2,PILES)
for o in [x for x in S.objects if x.name.startswith(("dg","dh","dax","dst","dsf","rl","rch","DR_"))]: visible(o,DRUM)
stance(MAN,T,TV+.20,.10,.04,PI,0); [stance(MAN,t,TV+.20,.10,.04,PI,l) for t,l in((T+.6,.06),(40.9,0),(41.5,.06),(C_[21]-.07,.02))]
look(MAN,[(T,(0,0,0)),(T+.35,(-.12,0,-.75)),(40.45,(-.12,0,-.75)),(40.85,(-.15,0,.75)),(41.9,(-.15,0,.75)),(42.3,(.0,0,0)),(C_[21]-.07,(0,0,.1))])
for k,s in(("L",1),("R",-1)): reach(MAN,k,[(T,(TV+.20+s*.30,-.05,.95)),(T+.3,(TV+.20+s*.045,-.065,1.56)),(40.5,(TV+.20+s*.045,-.065,1.56)),(40.9,(TV+.20+s*.05,-.07,1.55)),(41.8,(TV+.20+s*.05,-.07,1.55)),(42.2,(TV+.20+s*.18,.05,1.72)),(C_[21]-.07,(TV+.20+s*.17,.05,1.74))])
sp1=light("SPOT","sp1",(TV,-2.4,5.4),(X1-.2,.75,.8),900,(1,.90,.66),PILES,spot_size=.48,shadow_soft_size=.1) if False else None
sl=bpy.data.lights.new("spt","SPOT"); sl.energy=1100; sl.color=(1,.92,.72); sl.spot_size=.50; sl.spot_blend=.35; sl.shadow_soft_size=.08; so=bpy.data.objects.new("spt",sl); so.location=(TV,-2.6,5.6); C.objects.link(so); st=empty("stg_t"); c_=so.constraints.new("TRACK_TO"); c_.target=st; c_.track_axis="TRACK_NEGATIVE_Z"; c_.up_axis="UP_Y"; visible(so,PILES)
lk(st,[(T,(TV+.2,.2,.6)),(T+.35,(X1-.3,.7,.7)),(40.45,(X1-.25,.7,.7)),(40.9,(X2+.05,.35,.4)),(41.9,(X2+.05,.35,.4)),(42.3,(TV+.2,.2,1.0)),(C_[21]-.07,(TV+.15,.2,1.0))]); snd("switch",T+.02,1.0); snd("switch",40.72,.9); snd("step_wood",42.1,.5); snd("breath",41.2,.6); snd("cloth",40.0,.4)
LHI=empty("LHI",(X1+.25,.0,1.72)); LNB=empty("LNB",(X2-.05,-.1,1.16))

# ========== 21 they dig ==========
def hw(x,y): return .98+.10*math.sin(1.7*x+.6)*math.cos(1.3*y)+.07*math.sin(3.1*x+2*y)+max(0,y-1.6)*.42
HW=heap("HW",hw,(-4.6,4.6),(-1.9,6.4),4200,(WH,0,0),seed=30,N=60,s=1.25); visible(HW,DIG+FOUND); q=random.Random(31)
for x in(-2.4,-1.85,-1.3,1.3,1.9,2.5):
    for z in range(3): visible(inst("dgb",BX,(WH+x,3.0+.2*abs(x),1.35+z*.365),q.uniform(-.1,.1),1.1),DIG+FOUND)
T=C_[21]; DGP=[(MAN,-.02,.30,PI,0)]
for n_,kw,x,y,rz in(("G1",dict(coat="wine",legs="jean",hair="hair2"),-.92,.95,PI+.35),("G2",dict(coat="forg",legs="gry",hair="hair",glasses=True),.95,.85,PI-.35),("G3",dict(coat="ochr",legs="gry",hat="flat",hm="gry"),.30,2.1,PI)): g=person(n_,**kw); show(g,DIG+FOUND,frown=[(T,C_[22])],open=[(C_[22],C_[23])]); DGP.append((g,x,y,rz,1))
for i,(g,x,y,rz,o_) in enumerate(DGP):
    zz=-.10+(.42*max(0,y-1.6)); ss=sp(21)[0]
    for j in range(8): t=T+j*.36+.06*i; stance(g,min(t,C_[22]-.07),WH+x,y,zz,rz,(.50 if j%2 else .12)) if t<C_[22]-.05 or j==0 else None
    stance(g,T,WH+x,y,zz,rz,.3)
    for k,s in(("L",-1),("R",1)): ar(g,k,[(T+j*.18,(s*(.20 if j%4<2 else .42),.42 if j%4<2 else .28,.92 if j%4<2 else 1.66)) for j in range(15)])
    look(g,[(T,(-.4,0,0)),(T+.8,(-.45,0,.4)),(T+1.6,(-.4,0,-.4)),(C_[22]-.07,(-.35,0,.2))])
for i in range(120):
    g,x,y,_,_=DGP[q.randrange(4)]; t0=T-.4+2.9*i/120; T_=q.uniform(.7,1.1); o=slip("dg_",s=1.35); p=(WH+x+q.uniform(-.25,.25),y-.35,1.15); tx,ty=x+q.uniform(-1.1,1.1),y+q.uniform(-1.4,1.0); fly(o,t0,T_,p,((tx-x)/T_,(ty-y+.35)/T_,q.uniform(3.2,4.9)),hw(tx,ty)+.0,300+i,[(max(T,t0),C_[22])])
for i in range(11): snd("paper_money" if i%3==0 else "paper",T+.05+.24*i,.95,pitch=.9+.07*(i%4))
# ---- 22 the one ----
T=C_[22]; HD=thumb("HD"); 
for o in list(HD.children):
    if o.name.startswith(("th","tt")): pass
WT=slip("WT",m=TGL,s=2.1); WT.parent=HD; WT.location=(0,-.088,.36); WT.rotation_euler=(PI/2,0,0)
CL_=[]
def clover(par,s,loc):
    e=empty("clv",loc); P=[]
    for k in range(4):
        a=PI/4+k*PI/2; L=[(.0,.0)]+[((.5+.5*math.cos(b))*.9*math.cos(a+ (b-PI)*.0+ .62*math.sin(b)),(.5+.5*math.cos(b))*.9*math.sin(a+.62*math.sin(b))) for b in[-PI+2*PI*j/18 for j in range(1,18)]]; P.append(plate("cv",[[(x*s,y*s) for x,y in L]],.006,"clov",(0,0,0),.001))
    P.append(curve("cvs",[(0,0,0),(.10*s,-.6*s,0),(.30*s,-1.15*s,0)],.06*s,"clov")); parent(P,e); e.parent=par; return e
TN=45.92; HX=WH+.28; HY=-.30; visible(HD,FOUND); zt=hw(.28,-.3); lk(HD,[(T,(HX,HY,zt-.75)),(TN-.06,(HX,HY,zt-.70)),(TN+.26,(HX,HY,zt+.24)),(TN+.38,(HX,HY,zt+.19)),(46.55,(HX,HY,zt+.20)),(47.6,(HX,HY,zt+.30)),(C_[23]-.07,(HX,HY,zt+.33))]); rk(HD,[(T,(0,0,.2)),(TN,(0,0,.2)),(TN+.3,(0,.10,-.05)),(46.6,(0,-.08,0)),(47.2,(0,.08,.05)),(C_[23]-.07,(0,-.04,0))]); snd("paper_money",TN,1.5); snd("cloth",TN+.1,.6); snd("cheer",46.9,.55,dur=1.5)
visible(MAN["root"],HOOK+FLOOD+JACK+PRINT+WEEKS+STACKS+PROB+DAYS+ENOUGH+RAINS+LOSE+PILES+DIG+STUDY+LAST); mouth(MAN,open=[(0,C_[2]),(C_[4],C_[5]),(C_[6],C_[7]),(C_[8],20.0),(C_[14],C_[15]),(31.9,C_[16]),(36.95,C_[19]),(41.7,C_[22])],smile=[(20.0,21.15),(C_[12],C_[14]),(C_[18],36.95),(C_[24],99)],frown=[(C_[7],C_[8]),(21.15,C_[10]),(C_[15],31.9),(C_[17],C_[18]),(C_[20],41.7),(C_[23],C_[24])])
for i,(g,x,y,rz,o_) in enumerate(DGP[1:]):
    zz=-.10+(.42*max(0,y-1.6)); x_=x*(1.0 if i<2 else -1.1); tt=TN+.25+.08*i; [stance(g,t,WH+x_,y,zz+h_,rz,l) for t,l,h_ in((T,.45,0),(tt,.40,0),(tt+.3,0,0),(tt+.8,-.05,.05),(tt+1.0,0,0),(tt+1.3,-.05,.06),(tt+1.5,0,0),(tt+1.8,-.05,.06),(C_[23]-.07,0,0))]; f_=-.35 if x_>0 else .35
    for k,s in(("L",-1),("R",1)): ar(g,k,[(T,(s*.22,.42,.95)),(tt,(s*.22,.42,.95))]+[(tt+.3+.2*j,(s*(.44 if j%2 else .36),.24,1.72 if j%2 else 1.86)) for j in range(10) if tt+.3+.2*j<C_[23]-.05])
    look(g,[(T,(-.4,0,0)),(tt,(-.4,0,0)),(tt+.25,(0,0,f_)),(C_[23]-.07,(0,0,f_))])
q=random.Random(33)
for i in range(46): t0=TN-.02+q.uniform(0,.30); T_=q.uniform(.7,1.2); o=slip("df",s=1.3); tx,ty=.28+q.uniform(-1.1,1.1),q.uniform(-1.2,1.0); fly(o,t0,T_,(HX+q.uniform(-.1,.1),HY,zt),((tx-.28)/T_,(ty-HY)/T_,q.uniform(2.4,4.4)),hw(tx,ty),500+i,[(t0,C_[23])])
light("POINT","wgl",(HX,HY-.35,zt+.6),(0,0,0),4,(1,.66,.15),[(TN+.1,C_[23])],shadow_soft_size=.15)

# ========== 23 years in a study ==========
T=C_[23]; boxes("off",[(OF-3+.30*i,0,-.03,.292,6.4,.06,0) for i in range(21)],["flw"],.005); boxes("ofw",[(OF,2.3,2.4,7,.12,4.8,0),(OF-3,-.5,2.4,.1,6,4.8,0),(OF+3,-.5,2.4,.1,6,4.8,0),(OF,2.22,.07,7,.05,.14,1)],["wgr","dkw"],0)
boxes("cb",[(OF+.25,2.16,1.72,2.5,.06,1.5,0),(OF+.25,2.14,2.50,2.64,.10,.08,1),(OF+.25,2.14,.94,2.64,.10,.08,1),(OF-1.03,2.14,1.72,.08,.10,1.6,1),(OF+1.53,2.14,1.72,.08,.10,1.6,1),(OF+.25,2.07,.99,2.2,.10,.03,1)],["cbd","oakx"],.008)
LN=[("6 numbers",.55,2.18,.15),("44 x 43 x 42 x 41 x 40 x 39",.25,1.92,.125),("1 x 2 x 3 x 4 x 5 x 6",.25,1.70,.125),("= 7,059,052",.25,1.30,.25)]
for i,(s_,x,z,sz) in enumerate(LN): t0=(T-1,T-1,T+.25,T+.95)[i]; o=text3d("chk",s_,(OF+x,2.122,z),sz,"chk",.001,font="Medium"); visible(o,[(max(T,t0),C_[24])])
visible(box("frac",(OF+.25,2.122,1.875),(2.0,.004,.012),"chk",0),STUDY)
colkey("hman",[(0,(.10,.05,.02)),(T+.3,(.10,.05,.02)),(T+2.6,(.62,.61,.60)),(C_[24]-.05,(.62,.61,.60)),(C_[24],(.10,.05,.02))])
mx_=OF-.62; stance(MAN,T,mx_,1.50,0,-.45,0); [stance(MAN,t,mx_,1.50,0,rz,l) for t,rz,l in((T+.9,-.45,.04),(T+1.7,-.40,.03),(T+2.1,-.40,.03),(T+2.5,-PI+.55,.10),(C_[24]-.07,-PI+.5,.14))]
reach(MAN,"R",[(T+.11*j,(mx_+.34+.10*(j%5)/4,2.06,1.44+.05*(j%2)+.02*(j%3))) for j in range(18)]+[(T+2.5,(mx_+.30,1.05,.95)),(C_[24]-.07,(mx_+.28,1.05,.90))]); ar(MAN,"L",[(T,(-.28,.06,.88)),(T+2.1,(-.28,.06,.88)),(T+2.5,(-.10,.15,1.72)),(C_[24]-.07,(-.10,.15,1.70))]); look(MAN,[(T,(.1,0,-.1)),(T+2.1,(.1,0,0)),(T+2.5,(-.2,0,0)),(C_[24]-.07,(-.3,0,.1))])
for i in range(9): snd("pen",T+.1+.22*i,.8)
q=random.Random(40)
for k,(x,y,n_) in enumerate(((-.95,.55,26),(1.02,1.1,36),(.62,1.55,22),(1.45,1.5,32))):
    for j in range(n_):
        o=inst("pg",SHT0 if "SHT0" in globals() else globals().setdefault("SHT0",boxmesh("SHT0",[(0,0,0,.34,.44,.030,0),(0,-.02,.001,.27,.34,.031,1)],["signw","papr"])),(0,0,0),q.uniform(-.25,.25)); z=.015+.032*j; px,py=OF+x+q.uniform(-.03,.03),y+q.uniform(-.03,.03); t1=T+2.5*(j-4)/(n_-4)
        if j<6: o.location=(px,py,z); visible(o,STUDY)
        else: lk(o,[(t1-.24,(px,py,z+3.6)),(t1,(px,py,z))],"QUAD"); visible(o,[(max(T,t1-.24),C_[24])]); (snd("paper",t1,.4) if (j+k)%7==0 else None)
# day and night run past
dn=[]; 
L1=light("AREA","ow",(OF-2.5,-2.6,3.0),(OF+.2,2,1.4),150,(1,.90,.72),STUDY,shape="DISK",size=1.0); ld=[l for l in bpy.data.lights if l.name=="ow"][0]
for i in range(9): ld.energy=190 if i%2==0 else 40; ld.keyframe_insert("energy",frame=fr(T)+i*8); ld.color=(1,.88,.68) if i%2==0 else (.45,.58,1); ld.keyframe_insert("color",frame=fr(T)+i*8)
light("AREA","of2",(OF+2.3,-2.2,2.3),(OF,1.8,1.3),55,(1,.86,.70),STUDY,shape="DISK",size=1.6)

# ========== 24 in the end he got lucky ==========
T=C_[24]; HL=heap("HL",lambda x,y:max(hh(x,y)*.60,.0)+.30*math.exp(-((x/1.5)**2+((y-.1)/1.2)**2)**2)-.02,(-2.9,2.9),(-2.45,1.9),3000,seed=44,N=56); visible(HL,LAST); visible(HP,HOOK)
ML=[(T,.02,-.10),(T+.5,.02,-.13),(52.55,.0,-.15),(52.9,-.02,-.02),(END+.1,-.16,-.20)]
for t,z,l in ML: stance(MAN,t,0,.10,z-.02,PI,l)
CLV=slip("CLV",m=TGL,s=2.5); visible(CLV,LAST); clover(CLV,.062,(.02,0,.010)); cz_=[(T,1.62,0),(T+.45,1.70,.08),(52.5,1.68,-.06),(52.8,1.78,.06),(END+.1,1.60,0)]; lk(CLV,[(t,(.40,-.36,z)) for t,z,r in cz_]); rk(CLV,[(t,(PI/2-.08,r,0)) for t,z,r in cz_])
visible(CLV,LAST); reach(MAN,"L",[(t,(.34,-.315,z-.14)) for t,z,r in cz_]); reach(MAN,"R",[(T,(-.42,-.10,1.35)),(52.5,(-.42,-.12,1.32)),(52.8,(-.48,-.14,1.60)),(END+.1,(-.50,-.14,1.30))]); look(MAN,[(T,(-.05,0,.3)),(T+.6,(-.05,0,.25)),(52.5,(.05,0,0)),(52.9,(.2,0,-.1)),(END+.1,(.32,0,-.05))]); q=random.Random(45)
for i in range(26): t0=T-.6+q.uniform(0,2.0); o=slip("lf",s=1.15); visible(o,[(max(T,t0),END+.3)]); x,y=q.choice((-1,1))*q.uniform(.62,1.4),q.uniform(-.6,.9); flut(o,t0,t0+1.5,(x,y,3.6),(x+.1,y,.95*math.exp(-(x*x+y*y))+.10),i,amp=.15)
snd("paper_money",52.75,1.0); snd("breath",T+.25,.7); snd("paper",T+.9,.5)

[box("und",(x_,5,-.16),(14,44,.05),"dkw",0) for x_ in(0,PR,OF)]
# ---------- light and sky ----------
daylight(((0,.26,.6),(C_[1],.52,1.0),(C_[2],.55,1.0),(C_[3],.26,.6),(C_[4],.55,1.0),(C_[5],.52,1.0),(C_[6],.24,.5),(C_[8],.26,.5),(C_[10],.24,.6),(C_[13],.16,.6),(C_[14],.07,.3),(C_[15],.50,1.0),(C_[16],.22,.6),(C_[17],.20,.22),(C_[19],.07,.2),(C_[21],.28,.5),(C_[23],.14,.4),(C_[24],.26,.6)),sky=(.15,.42,1))
# ---------- camera ----------
H_,S_,I_,P_,W_,V_,O_=0,ST,CI,PR,WH,TV,OF
CAMS=[
 ((.16,-3.10,1.50),(.08,.2,1.22),       (.05,-2.85,1.64),(.06,.2,1.56)),
 ((S_+.25,-4.6,1.25),(S_+.02,2,1.55),   (S_+.10,-3.9,1.35),(S_+.02,1,1.30)),
 ((I_-2.2,-9.5,1.3),(I_+.4,6,4.2),      (I_-1.6,-10.6,1.5),(I_+.9,6,11.8)),
 ((-.33,CY-1.0,CZ+.86),(-.31,CY-.13,CZ-.02),(-.30,CY-.88,CZ+.78),(-.30,CY-.13,CZ-.02)),
 ((I_-.10,-3.5,1.20),(I_-.0,.4,1.02),   (I_+.05,-4.0,1.35),(I_+.0,.4,1.36)),
 ((S_-.25,-2.9,1.55),(S_-.02,.4,1.40),  (S_+.20,-2.55,1.55),(S_+.0,.4,1.42)),
 ((P_+.10,-2.1,1.85),(P_+.0,2.0,1.02),   (P_-.03,-1.35,1.70),(P_+.0,2.0,1.06)),
 ((P_+.10,-3.35,1.60),(P_+.0,-1,1.42),  (P_-.02,-3.05,1.58),(P_+.0,-1,1.42)),
 ((W_+.15,-1.7,1.95),(W_,1.0,1.85),     (W_-.5,-6.6,4.9),(W_,5.5,1.0)),
 ((W_+.10,-1.05,2.25),(W_+.02,1.0,2.10),(W_+.02,-.72,2.32),(W_+.0,1.0,2.22)),
 ((MX-.10,-.55,1.42),(MX-.02,MY,1.22),  (.15,-2.75,1.75),(.18,CY,1.35)),
 ((.22,.02,2.55),(.02,2.4,2.58),       (.05,.38,2.60),(.0,2.4,2.60)),
 ((.38,-2.75,1.95),(.06,1.2,1.56),       (.32,-2.6,1.93),(.06,1.2,1.56)),
 ((.32,-2.6,1.93),(.06,1.2,1.56),      (.26,-2.45,1.90),(.06,1.2,1.54)),
 ((.26,-2.45,1.90),(.06,1.2,1.54),      (.20,-2.25,1.86),(.06,1.2,1.50)),
 ((S_+.20,-3.5,1.55),(S_+.05,2,1.45),   (S_+.05,-3.0,1.50),(S_+.03,2,1.45)),
 ((.10,.40,2.62),(.0,2.4,2.62),         (.03,.55,2.64),(.0,2.4,2.64)),
 ((S_-.45,-2.9,1.35),(S_-.35,.5,1.20),  (S_+.25,-5.2,1.75),(S_+.15,1,1.35)),
 ((S_-.50,-1.75,1.55),(S_-.58,.2,1.48), (S_-.55,-1.50,1.55),(S_-.58,.2,1.50)),
 ((V_+.30,-2.45,1.50),(V_+.0,.5,1.42),   (V_-.05,-2.1,1.45),(V_+.0,.5,1.36)),
 ((V_-.35,-3.6,1.55),(V_-.38,.4,1.02),  (V_+.55,-3.2,1.50),(V_+.52,.4,1.00)),
 ((W_-.25,-3.2,2.20),(W_+.0,.8,1.42),   (W_+.20,-2.7,2.10),(W_+.0,.8,1.42)),
 ((W_+.25,-2.7,1.85),(W_+.15,.3,1.45),  (W_+.24,-1.9,1.70),(W_+.20,.0,1.48)),
 ((O_+.55,-2.35,1.60),(O_+.20,2,1.36),    (O_+.35,-1.95,1.58),(O_+.18,2,1.38)),
 ((.10,-2.75,1.62),(.08,.2,1.44),        (.06,-2.25,1.60),(.10,.1,1.47)),
]
visible(AST,PRINT)
for o in S.objects:
    if o.type=="FONT": o.data.space_character=1.07
for n_,m in M.items():   # weakly glowing things are not lamps: many times less work for the renderer
    try:
        m.cycles.emission_sampling="NONE"
    except AttributeError: pass
S.cycles.use_light_tree=False   # three to five lamps per shot: the plain way is a quarter faster
shots([(C_[i],*c) for i,c in enumerate(CAMS)],END)
cam.dof.aperture_fstop=8; cam.clip_end=300
cut_holds(C_[1:-1])
finish(END,{"VA":(LVA,(0,0,0)),"T7":(L7,(0,0,0)),"M7":(M7,(0,0,0)),"M27":(M27,(0,0,0)),"HI":(LHI,(0,0,0)),"NB":(LNB,(0,0,0))},exposure=-.12)
