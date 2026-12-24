"""07 The invisible fire hydrant. Sets: German street (x around 0, wall at y=3), day and snowy night; US street (x around UX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
UX=-60; WY=3.0; YC=1.02; LY=1.185; SX=2.5; R=random.Random(7)
NIGHT=[(20.65,36.7)]; DAY=[(0,20.65),(36.7,50)]; END=43.3
# ---------- materials ----------
def m_(n,c,r=.6,**k): M[n]=mat(n,c,r,**k); return M[n]
m_("red",(.62,.03,.02),.28,Coat_Weight=.6); m_("cap",(.80,.80,.78),.35,Metallic=.3); m_("iron",(.10,.105,.115),.45,Metallic=.75); bump(M["iron"],70,.25)
m_("signw",(.90,.90,.88),.35); m_("signr",(.70,.02,.02),.35); m_("ink",(.01,.01,.012),.5)
m_("gold",(1.0,.40,.0),.35,Emission_Color=(1,.36,.0,1),Emission_Strength=.45)
for i,c in enumerate([(.50,.48,.45),(.44,.42,.40),(.56,.53,.49),(.47,.46,.46)]): bump(m_("slab%d"%i,c,.85),45,.25)
for i,c in enumerate([(.62,.60,.56),(.58,.565,.53)]): bump(m_("conc%d"%i,c,.9),60,.2)
bump(m_("asph",(.075,.078,.085),.9),160,.6); bump(m_("curb",(.55,.54,.52),.85),40,.3)
bump(m_("sand",(.42,.24,.11),.95),60,.5); bump(m_("gravel",(.34,.30,.26),.95),26,1,.02); bump(m_("earth",(.20,.105,.055),.95),14,1,.02); bump(m_("deep",(.13,.07,.04),.95),9,1,.03)
for i,c in enumerate([(.55,.50,.44),(.40,.37,.34),(.30,.27,.25)]): m_("peb%d"%i,c,.8)
m_("pipeb",(.16,.18,.21),.4,Metallic=.6); m_("water",(.03,.42,.90),.08,Emission_Color=(.02,.35,.95,1),Emission_Strength=.8); m_("bubble",(.75,.92,1),.1,Emission_Color=(.6,.9,1,1),Emission_Strength=1.2)
for n,c in dict(hA=(.78,.58,.28),hB=(.34,.46,.36),hC=(.62,.26,.16),hD=(.36,.44,.54),hE=(.76,.70,.58),plinth=(.36,.33,.30),us=(.20,.34,.50)).items(): bump(m_(n,c,.9),50,.12)
m_("frame",(.88,.87,.83),.4); m_("glass",(.05,.09,.14),.06,Coat_Weight=1.0); m_("glow",(1,.75,.4),.6,Emission_Color=(1,.55,.20,1),Emission_Strength=2.2); m_("curtain",(.62,.62,.60),.9)
M["door"]=wood("door",(.17,.28,.22),(.10,.19,.15),2); M["doorU"]=mat("doorU",(.60,.10,.06),.4); m_("roof",(.36,.13,.08),.8); m_("roofU",(.13,.13,.15),.8)
bump(m_("grass",(.13,.30,.06),.9),40,.8); m_("blade",(.20,.42,.08),.7); bump(m_("foli",(.10,.27,.06),.8),9,1,.05); bump(m_("foli2",(.16,.35,.07),.8),9,1,.05); bump(m_("bark",(.17,.11,.07),.95),30,1,.01)
m_("flower",(.75,.06,.12),.6)
for n,c in dict(car1=(.05,.17,.36),car2=(.70,.69,.66),car3=(.50,.06,.04),car4=(.16,.27,.22)).items(): m_(n,c,.25,Metallic=.25,Coat_Weight=1.0)
m_("tyre",(.018,.018,.02),.8); m_("rim",(.62,.63,.66),.3,Metallic=.9); m_("lampf",(.9,.9,.85),.1); m_("lampr",(.55,.02,.02),.2)
bump(m_("snow",(.86,.90,.97),.75,Subsurface_Weight=.15),22,.35,.01); m_("flake",(1,1,1),.6,Emission_Color=(.8,.9,1,1),Emission_Strength=1.6)
m_("skin",(.62,.38,.26),.6); fabric_=lambda n,c:M.__setitem__(n,fabric(n,c)); fabric_("ffj",(.035,.05,.10)); fabric_("ffp",(.03,.04,.08)); m_("boot",(.02,.02,.02),.45); m_("refl",(.85,.92,.25),.4,Emission_Color=(.75,.85,.15,1),Emission_Strength=.35); m_("helm",(.72,.86,.10),.25,Coat_Weight=.8)
fabric_("coat1",(.55,.12,.07)); fabric_("coat2",(.12,.30,.34)); fabric_("coat3",(.66,.46,.12)); fabric_("jean",(.07,.11,.22)); fabric_("beige",(.42,.34,.24)); m_("hair",(.07,.04,.02),.7); m_("hair2",(.38,.22,.08),.7); m_("hose",(.68,.10,.05),.7)
# ---------- shape helpers ----------
def lathe(name,prof,m,loc=(0,0,0),n=48,sy=1,rot=None):
    v=[(r*math.cos(2*math.pi*i/n),sy*r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; f=[]
    for k in range(len(prof)-1):
        for i in range(n): j=(i+1)%n; f.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    f+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=link(bpy.data.objects.new(name,me),m); o.location=loc; smooth(o)
    if rot: o.rotation_euler=rot
    es=o.modifiers.new("e","EDGE_SPLIT"); es.split_angle=math.radians(50); return o
def ball(name,loc,r,m,s=(1,1,1),seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=loc); o=bpy.context.object; o.name=name; o.data.materials.append(M[m]); o.data.transform(__import__("mathutils").Matrix.Diagonal((*s,1))); smooth(o); return o
def plate(name,loops,h,m,loc=(0,0,0),bev=.003,rot=None):
    """flat shape with holes: loops = [outer, hole, ..] of (x,y)"""
    cu=bpy.data.curves.new(name,"CURVE"); cu.dimensions="2D"; cu.fill_mode="BOTH"; cu.extrude=h/2-bev; cu.bevel_depth=bev; cu.bevel_resolution=2
    for L in loops:
        s=cu.splines.new("POLY"); s.points.add(len(L)-1); s.use_cyclic_u=True
        for p,q in zip(s.points,L): p.co=(*q,0,1)
    o=bpy.data.objects.new(name,cu); o.location=loc; C.objects.link(o); cu.materials.append(M[m])
    if rot: o.rotation_euler=rot
    return o
def boxes(name,L,mats,bev=.008):
    """many boxes in one mesh: L=[(cx,cy,cz,dx,dy,dz,mat index)]"""
    v=[];f=[];mi=[]
    for cx,cy,cz,dx,dy,dz,k in L:
        b=len(v); v+=[(cx+a*dx/2,cy+c*dy/2,cz+e*dz/2) for a in(-1,1) for c in(-1,1) for e in(-1,1)]
        for q in[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: f.append(tuple(b+i for i in q)); mi.append(k)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me))
    for m in mats: me.materials.append(M[m])
    for p,k in zip(me.polygons,mi): p.material_index=k
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2; b.limit_method="NONE"; smooth(o); o.modifiers.new("w","WEIGHTED_NORMAL")
    return o
def paving(name,x0,x1,y0,rows,dx,dy,mats,h=.06,hole=None,off=.5,gap=.008):
    L=[]
    for j in range(rows):
        x=x0-(off*dx if j%2 else 0)
        while x<x1:
            cx,cy=x+dx/2,y0+dy*(j+.5)
            if not(hole and abs(cx-hole[0])<.05 and abs(cy-hole[1])<.05): L.append((cx,cy,-h/2+R.uniform(-.002,.002),dx-gap,dy-gap,h,R.randrange(len(mats))))
            x+=dx
    return boxes(name,L,mats)
# ---------- hydrant (generic shape) ----------
def hydrant(name,loc,front=True):
    e=empty(name,loc); p=[]
    p.append(lathe("hb",[(.125,0),(.125,.03),(.098,.035),(.092,.05),(.088,.40),(.10,.42),(.10,.43)],"red"))
    p.append(lathe("hf",[(.122,.43),(.122,.475),(.108,.478)],"red")); 
    p.append(lathe("hd",[(.104,.478),(.103,.52),(.092,.57),(.070,.61),(.040,.635),(.036,.64)],"cap")); p.append(lathe("hn",[(.030,.635),(.026,.70),(.02,.705)],"cap",n=5))
    for i in range(8):
        a=i*math.pi/4+.39
        for z in(.036,.482): p.append(cyl("bo",(.110*math.cos(a),.110*math.sin(a),z),.010,.014,"cap",n=6,bev=0))
    for s in(-1,1):
        p.append(cyl("no",(s*.11,0,.34),.046,.10,"red",rot=(0,math.pi/2,0),n=32)); p.append(cyl("nc",(s*.168,0,.34),.056,.035,"cap",rot=(0,math.pi/2,0),n=32)); p.append(cyl("nn",(s*.194,0,.34),.018,.03,"cap",rot=(0,math.pi/2,0),n=5,bev=0))
        p.append(curve("ch",[(s*.17,-.055+.0*t,.34-.0) if t<0 else (s*(.168-.075*t),-.05-.02*math.sin(math.pi*t),.29-.10*math.sin(math.pi*t)) for t in [i/12 for i in range(13)]],.005,"cap"))
    if front:
        p.append(cyl("no",(0,-.11,.30),.062,.10,"red",rot=(math.pi/2,0,0),n=32)); p.append(cyl("nc",(0,-.168,.30),.073,.035,"cap",rot=(math.pi/2,0,0),n=32)); p.append(cyl("nn",(0,-.194,.30),.02,.03,"cap",rot=(math.pi/2,0,0),n=5,bev=0))
    parent(p,e); return e
# ---------- figures (no faces) ----------
def figure(name,jacket,pants,head="hair",ff=False,shoe="boot"):
    e=empty(name); g={}; P=[]
    prof=[(.150,.80),(.172,.86),(.165,1.02),(.185,1.18),(.198,1.30),(.180,1.40),(.120,1.47),(.062,1.50),(.055,1.53)]
    P.append(lathe("to",prof,jacket,sy=.66))
    if ff:
        rad=lambda z:next(a[0]+(b[0]-a[0])*(z-a[1])/(b[1]-a[1]) for a,b in zip(prof,prof[1:]) if a[1]<=z<=b[1])
        for z in(.90,1.17): P.append(lathe("st",[(rad(z)+.004,z),(rad(z+.03)+.006,z+.03),(rad(z+.06)+.004,z+.06)],"refl",sy=.68))
    else: P.append(lathe("co",[(.075,1.46),(.085,1.50),(.075,1.53)],jacket,sy=.8))
    hd=empty(name+"H",(0,0,1.55)); hp=[ball("h",(0,.005,.10),.105,"skin",(.92,1,1.12))]
    if ff: hp+=[lathe("he",[(.158,.085),(.160,.10),(.142,.115),(.138,.16),(.115,.215),(.070,.250),(.02,.262)],"helm",sy=1.15),box("hr",(0,-.0,.235),(.03,.24,.05),"helm",.014),lathe("hs",[(.143,.118),(.143,.140)],"refl",sy=1.15),box("ng",(0,-.13,.03),(.20,.025,.12),"ffj",.01)]
    elif head=="hat": hp+=[lathe("ha",[(.112,.115),(.116,.15),(.105,.215),(.06,.25),(.01,.262)],"coat3",sy=1.05),ball("hb",(0,0,.275),.03,"white")]
    else: hp+=[ball("hr",(0,-.018,.125),.112,head,(1,1,1.08))]
    parent(hp,hd); P.append(hd); g["head"]=hd
    for s,k in((-1,"L"),(1,"R")):
        hip=empty(name+"hip"+k,(s*.088,0,.86)); kn=empty(name+"kn"+k,(0,0,-.40)); parent([cyl("th",(0,0,-.19),.074,.44,pants,.092),kn],hip)
        q=[cyl("sh",(0,0,-.17),.060,.40,pants,.076),box("bo",(0,.045,-.41),(.105,.285,.10),shoe,.04,4)]
        if ff: q+=[cyl("ss",(0,0,-.20),.073,.05,"refl"),cyl("bt",(0,0,-.31),.068,.15,"boot")]
        parent(q,kn)
        sh=empty(name+"sh"+k,(s*.215,0,1.37)); sh.rotation_euler=(0,-s*.10,0); el=empty(name+"el"+k,(0,0,-.28)); parent([ball("sb",(0,0,0),.072,jacket),cyl("ua",(0,0,-.14),.054,.30,jacket,.068),el],sh)
        q=[ball("eb",(0,0,0),.056,jacket),cyl("fa",(0,0,-.12),.044,.25,jacket,.055),ball("ha",(0,.005,-.28),.046,"boot" if ff else "skin",(.8,1,1.25))]
        if ff: q.append(cyl("sr",(0,0,-.17),.053,.045,"refl"))
        parent(q,el); P+=[hip,sh]; g["hip"+k],g["kn"+k],g["sh"+k],g["el"+k]=hip,kn,sh,el
    parent(P,e); g["root"]=e; return g
def pose(g,f,ph,amp=1,arms=True):
    for k,o in(("L",0),("R",math.pi)):
        s=math.sin(ph+o); g["hip"+k].rotation_euler[0]=.44*s*amp; g["kn"+k].rotation_euler[0]=-(.10+.75*max(0,math.cos(ph+o)))*amp
        for q in("hip","kn"): g[q+k].keyframe_insert("rotation_euler",frame=f)
        if arms: g["sh"+k].rotation_euler[0]=-.38*s*amp; g["el"+k].rotation_euler[0]=.35; g["sh"+k].keyframe_insert("rotation_euler",frame=f); g["el"+k].keyframe_insert("rotation_euler",frame=f)
    g["root"].location[2]=g.get("z",0)-.022*amp*(1-abs(math.cos(ph))); g["root"].keyframe_insert("location",frame=f)
def walk(g,t0,t1,a,b,z=0,arms=True,stop=False,ph0=0):
    """walk in a straight line from a to b (x,y)"""
    g["z"]=z; e=g["root"]; L=math.dist(a,b); e.rotation_euler[2]=math.atan2(b[1]-a[1],b[0]-a[0])-math.pi/2; e.keyframe_insert("rotation_euler",frame=fr(t0)); f1=fr(t1)
    for f in range(fr(t0),f1+1):
        u=(f-fr(t0))/(f1-fr(t0)); s=u if not stop else u+(u-u*u)*.35; e.location=(a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s,z); amp=1 if not stop else min(1,(1-u)*4); pose(g,f,ph0+s*L/1.35*2*math.pi,amp,arms)
# ---------- car (generic) ----------
def car(name,x,y,m,flip=False):
    e=empty(name,(x,y,-.10)); rows=[]
    # station x, floor z, half width, belt z, roof z, roof half width (0 = no cabin)
    st=[(-2.05,.38,.62,.62,.64,.50),(-2.00,.30,.76,.74,.78,.62),(-1.85,.24,.84,.84,.90,.70),(-1.55,.22,.87,.88,.96,.74),(-1.42,.22,.87,.89,.99,.74),(-.72,.22,.88,.91,1.40,.60),(-.40,.22,.88,.92,1.47,.60),(.35,.22,.88,.92,1.49,.60),(1.05,.22,.88,.92,1.46,.59),(1.42,.22,.87,.92,1.38,.58),(1.86,.24,.85,.92,1.02,.66),(1.98,.28,.80,.90,.95,.62),(2.05,.38,.68,.72,.76,.52)]
    for X,z0,w,zb,zr,wr in st:
        rows.append([(X,0,z0),(X,-w*.80,z0),(X,-w*.97,z0+.10),(X,-w,z0+(zb-z0)*.55),(X,-w*.955,zb),(X,-w*.93,zb+.015),(X,-wr,zr-.03),(X,-wr*.86,zr),(X,0,zr+.015)])
    n=len(rows[0]); v=[p for r in rows for p in r]; f=[];mi=[]
    for i in range(len(rows)-1):
        for k in range(n-1):
            f.append((i*n+k,(i+1)*n+k,(i+1)*n+k+1,i*n+k+1)); mi.append(0)
            if k==5 and 4<=i<=9: mi[-1]=1
            if k in(6,7) and i in(4,9): mi[-1]=1
    f+=[tuple(range(n)),tuple((len(rows)-1)*n+i for i in range(n))[::-1]]; mi+=[0,0]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me)); me.materials.append(M[m]); me.materials.append(M["glass"])
    for p,q in zip(me.polygons,mi): p.material_index=q
    mm=o.modifiers.new("m","MIRROR"); mm.use_axis=(False,True,False); mm.use_clip=True
    s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2; smooth(o); q=[o]
    for s_ in(-1,1):
        for X in(-1.28,1.25):
            q+=[cyl("ar",(X,s_*.80,.33),.375,.17,"tyre",rot=(math.pi/2,0,0)),cyl("ty",(X,s_*.82,.31),.315,.20,"tyre",rot=(math.pi/2,0,0),bev=.03),cyl("ri",(X,s_*.905,.31),.205,.05,"rim",rot=(math.pi/2,0,0)),cyl("hu",(X,s_*.935,.31),.05,.02,"dark",rot=(math.pi/2,0,0))]
            for i in range(5): a=i*2*math.pi/5; q.append(cyl("rh",(X+.125*math.cos(a),s_*.928,.31+.125*math.sin(a)),.034,.012,"tyre",rot=(math.pi/2,0,0),n=16,bev=0))
        q+=[box("pil",(.36,s_*.742,1.18),(.075,.03,.50),m,.01,rot=(s_*-.50 if s_>0 else .50*1,0,0)) ,box("mir",(-.78,s_*.96,.98),(.10,.16,.11),m,.04,4),box("hl",(-1.93,s_*.60,.66),(.14,.24,.11),"lampf",.04,4),box("tl",(1.97,s_*.62,.76),(.12,.20,.13),"lampr",.03,4)]
        for X in(-.05,.75): q.append(box("dh",(X,s_*.878,.80),(.15,.025,.03),"rim",.01))
    q+=[box("lp",(2.03,0,.55),(.05,.46,.10),"frame",.01),box("bu",(-2.03,0,.42),(.08,1.1,.12),"tyre",.03),box("bu",(2.02,0,.36),(.08,1.1,.10),"tyre",.03)]
    parent(q,e); 
    if flip: e.rotation_euler[2]=math.pi
    return e
# ---------- houses ----------
nwin=[]
def window(x,z,w,h,y=WY,lit=False,box_=False,mull=True):
    box("wf",(x,y-.02,z),(w+.16,.08,h+.16),"frame",.012); box("wg",(x,y-.055,z),(w,.02,h),"glass",0)
    for s in(-1,1): box("wc",(x+s*(w/2-.10),y-.064,z),(.18,.01,h),"curtain",0)
    if mull: box("wm",(x,y-.068,z),(.05,.03,h),"frame",.006); box("wm",(x,y-.066,z+h*.2),(w,.034,.045),"frame",.006)
    box("ws",(x,y-.10,z-h/2-.09),(w+.26,.20,.05),"frame",.01)
    if lit: g=box("wl",(x,y-.067,z),(w,.002,h),"glow",0); visible(g,NIGHT); nwin.append(g)
    if box_:
        box("fb",(x,y-.16,z-h/2+.02),(w,.18,.17),"pot",.02)
        for i in range(15): ball("fl",(x+R.uniform(-w/2,w/2),y-.17+R.uniform(-.08,.08),z-h/2+.14+R.uniform(0,.10)),R.uniform(.035,.055),R.choice(["flower","flower","foli","foli2","foli"]),seg=10)
def house(x0,x1,h,m,wins,floors=3,trimz=2.95):
    w=x1-x0; c=(x0+x1)/2; box("ho",(c,WY+.25,h/2),(w-.01,.5,h),m,.01); box("pl",(c,WY+.21,.24),(w-.01,.5,.54),"plinth",.015); box("co",(c,WY+.17,trimz),(w-.01,.5,.10),"frame",.02); box("co2",(c,WY+.12,h),(w,.7,.16),"frame",.03)
    box("rf",(c,WY+1.0,h+.75),(w,2.2,.12),"roof",.02,rot=(.72,0,0))
    for fl in range(floors):
        for i,x in enumerate(wins):
            if fl==0 and x in doors: continue
            window(x,1.72+fl*2.75,1.05,1.40,lit=(fl+i)%3==0,box_=(fl>0 and (i+fl)%2==0) or (fl==0 and x==-3.0))
doors=[5.0,-6.4]
house(-11,-4.7,8.6,"hD",[-9.6,-8.0,-6.4]); house(-4.7,3.75,8.8,"hA",[-3.0,.45]); house(3.75,9.6,8.4,"hB",[5.0,6.7,8.4]); house(9.6,16,8.9,"hC",[10.9,12.8,14.7]); house(16,24,8.5,"hE",[17.4,19.4,21.4])
window(2.55,1.72+2.75,1.05,1.40,box_=True); window(2.55,1.72+5.5,1.05,1.40)
for x in doors:
    box("dfr",(x,WY-.02,1.22),(1.25,.10,2.44),"frame",.02); box("dd",(x,WY-.07,1.17),(1.02,.04,2.22),"door",.01)
    for z,hh in((.65,.75),(1.55,.75)): box("dp",(x,WY-.095,z),(.74,.02,hh),"door",.012)
    cyl("dk",(x+.40,WY-.13,1.05),.028,.07,"brass",rot=(math.pi/2,0,0)); box("dst",(x,WY-.22,.07),(1.5,.45,.14),"curb",.015)
cyl("rain",(3.75,WY-.07,4.2),.05,8.4,"cap"); 
for z in(1.2,3.6): cyl("rc",(3.75,WY-.07,z),.062,.05,"cap")
# end of the street
box("endh",(25.5,-1,4.4),(.5,14,8.8),"hA",.01)
for y in(-4,-1.4,1.2):
    for z in(1.8,4.5,7.2): box("ew",(25.22,y,z),(.06,1.2,1.5),"frame",.01); box("eg",(25.18,y,z),(.03,1.0,1.3),"glass",0)
# ---------- German ground ----------
gb=paving("PAVB",-11,25,YC,6,.5,.33,["slab0","slab1","slab2","slab3"],hole=None)
bpy.data.objects.remove(gb)
def pav(name,y0,rows,hole=False):
    L=[]
    for j in range(rows):
        i0=-23 if j%2==0 else -22.5
        for i in range(73):
            cx=(i0+i)*.5; cy=y0+.33*(j+.5)
            if hole and j==0 and abs(cx)<.01: continue
            L.append((cx,cy,-.03+R.uniform(-.0025,.0025),.492,.322,.06,R.randrange(4)))
    return boxes(name,L,["slab0","slab1","slab2","slab3"],.006)
pavB=pav("PAVB",YC,6,True); FRONT=empty("FRONT")
pavF=pav("PAVF",YC-.99,3); curbs=boxes("CURB",[(-11.5+i*1.0+.5,-.045,-.09,.992,.15,.20,0) for i in range(37)],["curb"],.015)
road=box("ROAD",(7,-6.62,-.22),(37,13,.2),"asph",0); under=box("UND",(7,.45,-.14),(37,1.13,.14),"sand",0); capf=box("CAPF",(0,YC-.012,-.6),(.52,.02,1.1),"iron",0)
parent([pavF,curbs,road,under,capf],FRONT)
def soil(z1,z0,m):
    h=z1-z0; zc=(z1+z0)/2
    if z0>=-1.03:
        for s in(-1,1): box("so"+m,(s*(8+.27)/1.0-s*0,(YC+3.4)/2,zc),(16,3.4-YC,h),m,0)
        box("so"+m,(0,(1.40+3.4)/2,zc),(.56,2.0,h),m,0)
    else: box("so"+m,(0,(YC+3.4)/2,zc),(33,3.4-YC,h),m,0)
soil(-.06,-.20,"sand"); soil(-.20,-.50,"gravel"); soil(-.50,-1.02,"earth"); box("nob",(0,2.5,-1.22),(33,1.9,.40),"earth",0); soil(-1.42,-4.6,"deep")
SEC=[(18.5,20.65)]
for i in range(110):
    x=R.uniform(-2.0,2.2); z=R.uniform(-2.6,-.24)
    if abs(x)<.33 and z>-1.5: continue
    if -1.48<z<-.98: continue
    r=R.uniform(.018,.05) if z<-.5 else R.uniform(.015,.032); o=ball("pb",(x,YC,z),r,"peb%d"%R.randrange(3),(1.2,.7,R.uniform(.6,.9)),10); visible(o,SEC)
for s in(-1,1): box("cas",(s*.262,LY+.02,-.54),(.02,.36,.96),"iron",.003)
box("cas",(0,LY+.20,-.54),(.54,.02,.96),"iron",.003)
# water main, cut open, and the hydrant below the lid
N=24; v=[];f=[]
for i,x in enumerate((-5,5)):
    for rr in(.150,.125):
        for k in range(N+1): a=math.radians(-125)+math.radians(250)*k/N; v.append((x,LY+.03+rr*math.sin(a+math.pi/2)*1,-1.22+rr*math.cos(a+math.pi/2)*-1))
def ring(a,b): return a*2*(N+1)+b
for k in range(N): f+=[(k,k+1,2*(N+1)+k+1,2*(N+1)+k),(N+1+k,3*(N+1)+k,3*(N+1)+k+1,N+2+k)]
f+=[(0,2*(N+1),3*(N+1),N+1),(N,N+1+N,3*(N+1)+N,2*(N+1)+N)]
me=bpy.data.meshes.new("main"); me.from_pydata(v,[],f); me.validate(); main=link(bpy.data.objects.new("MAIN",me),"pipeb"); smooth(main)
wat=cyl("WAT",(0,LY+.03,-1.22),.122,10,"water",rot=(0,math.pi/2,0),bev=0)
bub=empty("BUB",(0,0,0)); parent([ball("bb",(R.uniform(-3.6,1.6),LY-.095+R.uniform(0,.012),-1.22+R.uniform(-.055,.055)),R.uniform(.007,.017),"bubble",seg=8) for i in range(110)],bub); visible(bub,SEC); move(bub,18.5,2.2,dx=1.7,over=False)
UG=empty("UG",(0,LY,0)); parent([lathe("u1",[(.052,-1.12),(.052,-.95),(.095,-.95),(.095,-.915),(.060,-.91),(.060,-.40),(.098,-.395),(.098,-.355),(.070,-.35),(.066,-.27),(.085,-.265),(.085,-.225),(.045,-.215),(.030,-.21)],"red"),lathe("u2",[(.030,-.21),(.026,-.14),(.02,-.135)],"cap",n=4),lathe("u3",[(.108,-1.10),(.108,-1.04),(.07,-1.03)],"pipeb"),*[cyl("ub",(.078*math.cos(i*math.pi/3),.078*math.sin(i*math.pi/3),z),.010,.02,"cap",n=6,bev=0) for i in range(6) for z in(-.908,-.348)],*[box("cl",(s*.082,0,-.245),(.035,.05,.075),"cap",.008) for s in(-1,1)]],UG); visible(UG,SEC)
# iron frame + lid
plate("FR",[rrect(.496,.326,.05),rrect(.424,.254,.035)[::-1]],.10,"iron",(0,LY,-.048))
LID=empty("LID",(0,LY,-.012)); lp=[plate("lp",[rrect(.412,.242,.032)],.022,"iron")]
lp.append(plate("lr",[rrect(.385,.215,.026),rrect(.362,.192,.02)[::-1]],.008,"iron",(0,0,.012),.002))
for i in range(7):
    for s in(-1,1): lp.append(cyl("ls",(-.147+i*.049,s*.062,.013),.012,.007,"iron",n=16,bev=.001))
tx=text3d("lt","HYDRANT",(0,-.024,.010),.060,"cap",.003,rot=(0,0,0)); lp.append(tx); lp+=[box("lh",(s*.160,0,.0115),(.012,.045,.004),"tyre",0) for s in(-1,1)]
parent(lp,LID)
# ---------- the sign ----------
SZ=1.86; SG=empty("SIGN",(SX,WY-.03,SZ)); sp=[]; W_,H_=.44,.37
sp.append(plate("s1",[rrect(W_,H_,.03)],.012,"signr",(0,0,0),.002,rot=(math.pi/2,0,0))); sp.append(plate("s2",[rrect(W_-.05,H_-.05,.018)],.008,"signw",(0,-.006,0),.001,rot=(math.pi/2,0,0)))
sp.append(box("t1",(0,-.012,.045),(.33,.004,.011),"ink",0)); sp.append(box("t2",(0,-.012,-.015),(.011,.004,.115),"ink",0))
tH=text3d("tH","H 100",(0,-.012,.066),.112,"ink",.002,font="Bold"); tL=text3d("tL","2,5",(-.092,-.012,-.056),.108,"ink",.002,font="Bold"); tD=text3d("tD","1,8",(0,-.012,-.150),.094,"ink",.002,font="Bold")
sp+=[tH,tL,tD]+[cyl("sc",(a*.198,-.012,b*.163),.007,.006,"cap",rot=(math.pi/2,0,0),n=12,bev=0) for a in(-1,1) for b in(-1,1)]; parent(sp,SG)
for o,t in((tH,28.35),(tL,28.75),(tD,29.15)): grow(o,t,1,1.18,.14); grow(o,t+.22,1.18,1,.25)
grow(tL,31.45,1,1.25,.2); grow(tL,32.6,1.25,1,.2); grow(tD,33.05,1,1.25,.2); grow(tD,34.2,1.25,1,.2)
# ---------- cars, trees ----------
CARS=[car("C%d"%i,x,-1.18,m,fl) for i,(x,m,fl) in enumerate([(4.4,"car3",False),(9.5,"car1",False),(14.6,"car2",True),(19.7,"car4",False),(-5.6,"car2",False)])]
for c in CARS: visible(c,DAY)
def tree(x,y,s=1,seed=1):
    q=random.Random(seed); cyl("tr",(x,y,1.3*s),.12*s,2.6*s,"bark",.08*s)
    for i in range(20):
        a=q.uniform(0,6.28); r=q.uniform(0,.95)*s; z=2.7*s+q.uniform(0,1.7)*s; o=ball("fo",(x+r*math.cos(a),y+r*math.sin(a),z),q.uniform(.42,.68)*s,q.choice(["foli","foli2"]),seg=20)
        t=bpy.data.textures.get("cl") or bpy.data.textures.new("cl","CLOUDS"); t.noise_scale=.16; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=.28*s; d.texture_coords="GLOBAL"
for i,x in enumerate((7.0,12.1,17.2,-8.4)): tree(x,.42,.95,i+3)
# ---------- hook hydrant ----------
HK=hydrant("HOOK",(0,LY,.0),False); visible(HK,[(0,2.6),(41.55,50)])
# ---------- night: snow ----------
def snowmesh(name,x0,x1,y0,y1,z,n=.07,hole=None,amp=.022):
    nx,ny=int((x1-x0)/n),int((y1-y0)/n); v=[];f=[]
    from mathutils import noise
    for j in range(ny+1):
        for i in range(nx+1):
            x=x0+(x1-x0)*i/nx; y=y0+(y1-y0)*j/ny; v.append((x,y,z+amp*noise.noise((x*1.7,y*1.7,3))+.008*noise.noise((x*7,y*7,1))+max(0,.10-(WY-y)*.35)))
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i; cx,cy=x0+(x1-x0)*(i+.5)/nx,y0+(y1-y0)*(j+.5)/ny
            if hole and math.hypot((cx-hole[0])/1.25,cy-hole[1])<hole[2]: continue
            f.append((a,a+1,a+nx+2,a+nx+1))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),"snow"); smooth(o); return o
sn=snowmesh("SNOW",-7,8,-3,3.02,.055,hole=(0,LY,.27)); visible(sn,NIGHT)
plug=empty("PLUG",(0,LY,.0)); pl=lathe("plg",[(.52,.015),(.44,.050),(.33,.070),(.18,.080),(.01,.083)],"snow",n=40); pl.data.transform(__import__("mathutils").Matrix.Diagonal((1.22,1,1,1))); parent([pl],plug); visible(plug,NIGHT)
rim=[];
for i in range(46):
    a=i*2*math.pi/46; rim.append(ball("ri",(1.25*.285*math.cos(a)+R.uniform(-.02,.02),LY+.285*math.sin(a)+R.uniform(-.02,.02),.030),R.uniform(.035,.052),"snow",(1.3,1.3,.8),12))
for o in rim: visible(o,[(34.8,36.7)]); grow(o,34.85,.001,1,.5)
for x,z in[(-3.0,1.72),(.45,1.72)]: o=box("sws",(x,WY-.10,z-.755),(1.28,.19,.06),"snow",.028,4); visible(o,NIGHT)
o=box("sgs",(SX,WY-.045,SZ+H_/2+.013),(.42,.05,.03),"snow",.014,4); visible(o,NIGHT)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); _o=bpy.context.object; IV=[tuple(q.co) for q in _o.data.vertices]; IF=[tuple(p.vertices) for p in _o.data.polygons]; bpy.data.objects.remove(_o)
def flakes(name,n,seed,X=(-3.5,4.5),Y=(-2.2,2.85),Z=16):
    q=random.Random(seed); v=[];f=[]
    for i in range(n):
        x,y,z=q.uniform(*X),q.uniform(*Y),q.uniform(0,Z); r=q.uniform(.006,.011); b=len(v)
        v+=[(x+r*p[0],y+r*p[1],z+r*p[2]) for p in IV]; f+=[tuple(b+k for k in t) for t in IF]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),"flake"); smooth(o); return o
FN=[(20.65,24.45),(31.15,36.7)]
for i in range(3): o=flakes("FL%d"%i,1500,i); o.visible_shadow=False; visible(o,FN); move(o,20.65,16,dx=(-.9,.4,1.1)[i],dz=-(10.5+i),over=False); [setattr(k,"interpolation","LINEAR") for fc in fcurves(o) if fc.data_path=="location" for k in fc.keyframe_points]
# sparse flakes close to the wall for the sign shots, so that none passes right in front of the lens
o=flakes("FLS",420,9,(.6,3.6),(2.45,2.86),12); o.visible_shadow=False; visible(o,[(24.45,31.15)]); move(o,24.45,7,dx=.25,dz=-5,over=False); [setattr(k,"interpolation","LINEAR") for fc in fcurves(o) if fc.data_path=="location" for k in fc.keyframe_points]
# ---------- gold path ----------
def dash(x,y,w,d,z): return box("gd",(x,y,z),(w,d,.018),"gold",.006,2)
G1=[];G2=[];G0=[]
for i in range(8): G0.append(box("g0",(SX,WY-.05,SZ-.30-i*.19),(.035,.012,.10),"gold",.004,2))
for i in range(9): G1.append(dash(SX-.14-i*.275,2.80,.17,.075,.10))
for i in range(5): G2.append(dash(0,2.62-i*.24,.075,.15,.10))
def head(x,y,rz):
    L=[(-.13,-.10),(0,.10),(.13,-.10),(0,-.045)]; return plate("ah",[L],.02,"gold",(x,y,.10),.004,rot=(0,0,rz))
A1=head(.12,2.80,math.pi/2); A2=head(0,1.50,math.pi)
LINES=[(31.0,36.7),(40.35,50)]
def seqgrow(objs,t,d,gap):
    for i,o in enumerate(objs): grow(o,t+i*gap,.001,1,d)
for o in[*G0,*G1,*G2,A1,A2]: visible(o,LINES)
seqgrow(G0,31.05,.12,.04); seqgrow([*G1,A1],31.45,.16,.095); seqgrow([*G2,A2],33.05,.16,.15)
for o in[*G1,*G2,A1,A2]: place(o,40.35,dz=-.085)
seqgrow([*G0,*G1,*G2,A1,A2],40.4,.12,.038)
XM=empty("XM",(0,LY,.03)); parent([box("x1",(0,0,0),(.42,.075,.02),"gold",.006,2,rot=(0,0,a)) for a in(.6,-.6)],XM)
for o in XM.children[1:]: o.location.z=.004
visible(XM,[(41.2,41.72)]); grow(XM,41.2,.001,1,.18); grow(XM,41.44,1,.001,.17)
# ---------- people ----------
F1=figure("FF","ffj","ffp",ff=True)
visible(F1["root"],[(13.8,15.5),(20.65,24.45),(34.55,36.7)])
r=F1["root"]
def stand(g,t,x,y,head,z=0):
    f=fr(t); r=g["root"]; r.location=(x,y,z); r.rotation_euler[2]=head; r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f); r.keyframe_insert("location",frame=f+1)
    for k in("L","R"):
        for q in("hip","kn"): g[q+k].rotation_euler[0]=0; g[q+k].keyframe_insert("rotation_euler",frame=f)
def rot(o,t,v,ax=0): o.rotation_euler[ax]=v; o.keyframe_insert("rotation_euler",frame=fr(t))
def const(o):
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.interpolation="CONSTANT"
# 13.8 day: hose in hand, looking around
stand(F1,13.8,.95,1.75,-math.pi/2+.25)
for k,s in(("L",-1),("R",1)): rot(F1["sh"+k],13.8,.5); rot(F1["el"+k],13.8,1.15)
for t,v in((13.8,.75),(14.2,.75),(14.75,-.8),(15.1,-.8),(15.5,.2)): rot(F1["head"],t,v,2)
# 20.65 night: flashlight over the snow
stand(F1,20.65,.62,2.0,math.pi*.62,.055); rot(F1["head"],20.6,0,2); rot(F1["head"],20.65,.15,2)
F1["head"].rotation_euler[0]=0; F1["head"].keyframe_insert("rotation_euler",frame=fr(20.6)); rot(F1["head"],20.65,-.35,0)
rot(F1["shR"],20.65,.62); rot(F1["elR"],20.65,.75); rot(F1["shL"],20.65,.15); rot(F1["elL"],20.65,.35)
for t,v in((21.6,-.35),(22.6,.40),(23.6,-.25),(24.4,.25)): rot(F1["head"],t,v,2)
# 34.55 walks the last metres on the gold line and stops at the lid
walk(F1,34.55,36.0,(0,2.75),(0,1.47),.035,stop=True); rot(F1["head"],34.5,0,2); F1["head"].rotation_euler=(-.35,0,0); F1["head"].keyframe_insert("rotation_euler",frame=fr(34.55))
for f_,v_ in((fr(34.8),(1,1,1)),(fr(35.55),(.01,.01,.8))): plug.scale=v_; plug.keyframe_insert("scale",frame=f_)
for fc in fcurves(plug):
    if fc.data_path=="scale":
        for k in fc.keyframe_points: k.interpolation="SINE"
for i,t in enumerate((35.45,35.85,36.25)):
    rg=curve("ring%d"%i,[(x,y,0) for x,y in rrect(.62,.46,.12,10)],.008,"water",True); rg.location=(0,LY,.10); visible(rg,[(t,36.7)]); grow(rg,t,.75,2.6,1.1)
    for fc in fcurves(rg):
        if fc.data_path=="scale":
            for k in fc.keyframe_points: k.interpolation="SINE"
for o in(F1["root"],): 
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.interpolation="LINEAR" if 34.5<(k.co.x-1)/FPS<36.6 else "CONSTANT"
def crom(P,k=10):
    P=[Vector(p) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for q in range(k): t=q/k; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-2])]
# hose + nozzle for 13.8
hz=empty("HOSE"); hp=[(.95+1.2*t+.10*math.sin(9*t),1.5-.10*math.sin(5*t),.04) for t in[i/20 for i in range(21)]]
parent([curve("hs",crom([(1.23,1.55,.98),(1.12,1.50,.90),(1.07,1.42,.60),(1.08,1.34,.25),(1.18,1.28,.05),(1.5,1.22,.035),(2.0,1.45,.035),(2.7,1.15,.035),(3.6,1.5,.035),(5,1.2,.035)]),.032,"hose"),cyl("nz",(1.31,1.575,1.05),.030,.24,"cap",.020,rot=(0,1.05,.3))],hz); visible(hz,[(13.8,15.5)])
# passers-by 36.7: they look straight ahead, the sign is right there
P1=figure("P1","coat1","jean","hat"); P2=figure("P2","coat2","beige","hair"); P3=figure("P3","coat3","ffp","hair2")
walk(P1,36.7,38.6,(1.35,2.15),(4.1,2.15)); walk(P2,37.75,39.75,(4.1,1.75),(.55,1.75),ph0=1); walk(P3,38.95,40.4,(.60,2.25),(2.05,2.25),ph0=2)
visible(P1["root"],[(36.7,38.6)]); visible(P2["root"],[(37.75,39.75)]); visible(P3["root"],[(38.95,40.35)])
Q=text3d("Q","?",(SX,WY-.10,SZ+.27),.46,"signr",.035); visible(Q,[(39.05,40.35)]); grow(Q,39.05,.001,1,.3)

# ========== US street ==========
def usx(o): return o
G=[]
paving("USP",UX-9,UX+9,0,1,1.5,1.5,["conc0","conc1"],.08,gap=.02)
box("ucurb",(UX,-.10,-.10),(18,.19,.22),"curb",.03); box("uroad",(UX,-6.7,-.22),(18,13,.2),"asph",0); box("ulawn",(UX,4.0,-.05),(18,5.0,.10),"grass",0); 
v=[];f=[]
for i in range(15000):
    x,y=UX+R.uniform(-4.2,4.2),1.52+4.3*R.random()**1.6; h=R.uniform(.05,.12); a=R.uniform(0,3.14); b=len(v); dx,dy=.007*math.cos(a),.007*math.sin(a); lx,ly=R.uniform(-.03,.03),R.uniform(-.03,.03)
    v+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+lx,y+ly,h)]; f.append((b,b+1,b+2))
me=bpy.data.meshes.new("bl"); me.from_pydata(v,[],f); link(bpy.data.objects.new("bl",me),"blade")
HY=6.4
boxes("clap",[(UX,HY+.012*(i%1),.55+.17*i+.085,17,.10,.185,0) for i in range(34)],["us"],.012); box("ufound",(UX,HY,.26),(17,.16,.56),"plinth",.01); box("wallb",(UX,HY+.2,3.3),(17,.3,6.2),"us",0)
for x in(-3.1,1.75): window(UX+x,2.05,1.25,1.55,HY-.06)
for x in(-3.1,-.8,1.75): window(UX+x,5.0,1.1,1.4,HY-.06)
for x in(-3.1,1.75):
    for s in(-1,1): box("shu",(UX+x+s*.98,HY-.10,2.05),(.42,.05,1.7),"doorU",.012)
box("udf",(UX-.75,HY-.06,1.62),(1.2,.10,2.2),"frame",.02); box("udd",(UX-.75,HY-.12,1.58),(.98,.05,2.05),"doorU",.012); cyl("udk",(UX-.40,HY-.18,1.5),.03,.08,"brass",rot=(math.pi/2,0,0))
box("po",(UX-.75,HY-.9,.42),(3.4,1.7,.12),"frame",.02); box("pob",(UX-.75,HY-.88,.18),(3.3,1.6,.36),"plinth",0); box("por",(UX-.75,HY-.9,3.05),(3.7,1.9,.16),"frame",.03); box("por2",(UX-.75,HY-.9,3.20),(3.5,1.7,.16),"roofU",.03)
for i in range(3): box("step",(UX-.75,HY-1.85-.28*i,.33-.12*i),(1.5,.30,.12),"curb",.012)
for s in(-1,1): box("post",(UX-.75+s*1.55,HY-1.65,1.75),(.15,.15,2.55),"frame",.02)
boxes("walkp",[(UX-.75,1.5+.62*i+.31,.005,1.15,.60,.05,i%2) for i in range(5)],["conc0","conc1"],.01)
fe=[]
for i in range(60):
    x=UX-9+i*.30
    if abs(x-(UX-.75))<.8: continue
    fe.append((x,1.85,.43,.085,.028,.80,0))
for z in(.28,.66):
    for a,b in((-9,-1.5),(.05,9)): fe.append((UX+(a+b)/2,1.875,z,b-a,.03,.07,0))
boxes("fence",fe,["frame"],.008)
tree(UX+3.4,4.0,1.0,11); tree(UX-3.9,3.7,.9,12)
UH=hydrant("USH",(UX,.72,0)); UH.scale=(1.18,)*3
SH=empty("SHAKE")  # hydrant slams down
place(UH,0,dz=.80); 
def drop(o,t0,t1,z):
    """fast fall with a small bounce (location only)"""
    b=_b(o)
    for f in range(fr(t0),fr(t1)+1): u=(f-fr(t0))/(fr(t1)-fr(t0)); o.location=(*b[:2],z*(1-u*u)); o.keyframe_insert("location",frame=f)
    for i,h in enumerate([.05,.075,.05,0,.015,0]): o.location=(*b[:2],h); o.keyframe_insert("location",frame=fr(t1)+1+i)
    o["cur"]=b
import kit3d as K_
def _b(o): return K_._base.setdefault(o.name,tuple(o.location))
drop(UH,3.70,4.0,.80)
for f,h in((5.80,0),(6.02,.20),(6.20,.22)): UH.location=(UX,.72,h); UH.keyframe_insert("location",frame=fr(f))
drop(UH,6.21,6.36,.22)

# ========== ACTION: German set ==========
# 0.0 hook: a hydrant sinks into the sidewalk, the lid slides over it
place(LID,0,dx=.50,dz=.035)
for t,z in((0,0),(.30,.10),(.62,-.05),(1.05,-.16),(1.35,-.34),(1.62,-.30),(2.15,-.80)):
    HK.location=(0,LY,z); HK.keyframe_insert("location",frame=fr(t))
for t,v in((0,0),(.16,.07),(.32,-.07),(.48,.05),(.64,-.04),(.8,0)): HK.rotation_euler[1]=v; HK.keyframe_insert("rotation_euler",frame=fr(t))
move(LID,1.98,.42,dx=0,dz=.035,over=False); move(LID,2.44,.14,dz=0,over=False)
# 18.6 the ground opens
move(FRONT,18.62,.85,dz=-4.2,over=False); place(FRONT,20.65)
visible(FRONT,[(0,19.6),(20.65,50)])
# end: lid opens, the hydrant comes back up (same picture as the first one)
place(LID,41.5); move(LID,41.62,.30,dx=.50,dz=.035)
for t,z in((41.55,-.80),(41.80,-.62),(42.15,.06),(42.32,-.02),(42.45,0),(43.3,0)): HK.location=(0,LY,z); HK.keyframe_insert("location",frame=fr(t))

# ---------- light ----------
def light(kind,name,loc,tgt,e,col,spans,**k):
    l=bpy.data.lights.new(name,kind); l.energy=e; l.color=col; [setattr(l,a,b) for a,b in k.items()]; o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o); visible(o,spans); return o
light("SUN","sun",(-5,-7,8),(0,0,0),3.6,(1,.88,.70),DAY,angle=.03)
light("SUN","moon",(3,-6,9),(0,0,0),.55,(.30,.48,1),NIGHT,angle=.08)
light("AREA","streetl",(-1.6,-.6,4.6),(-.2,1.8,0),50,(1,.62,.28),NIGHT,shape="DISK",size=.35)
FT=empty("FT",(0,1.0,.05)); fl=light("SPOT","flash",(.40,1.72,1.10),(0,1,0),75,(1,.93,.78),[(20.65,31.15)],spot_size=.62,spot_blend=.45,shadow_soft_size=.02)
fl.rotation_euler=(0,0,0); c_=fl.constraints.new("TRACK_TO"); c_.target=FT; c_.track_axis="TRACK_NEGATIVE_Z"; c_.up_axis="UP_Y"
for t,p in((20.65,(-1.1,1.6,.05)),(21.7,(.1,.75,.05)),(22.7,(-1.0,.9,.05)),(23.7,(-.2,1.4,.05)),(24.4,(-.7,1.2,.05))): FT.location=p; FT.keyframe_insert("location",frame=fr(t))
fl.location=(.40,1.72,1.10); fl.keyframe_insert("location",frame=fr(24.4)); fl.location=(1.5,.55,1.2); fl.keyframe_insert("location",frame=fr(24.45))
for t,p in((24.45,(1.1,2.2,.1)),(24.75,(1.3,2.9,.6)),(25.55,(SX,2.95,SZ-.05)),(30.2,(SX+.02,2.95,SZ))): FT.location=p; FT.keyframe_insert("location",frame=fr(t))
torch=empty("TORCH",(0,0,-.30)); parent([cyl("tb",(0,.06,0),.022,.20,"dark",rot=(math.pi/2,0,0)),cyl("tc",(0,.17,0),.030,.05,"bubble",rot=(math.pi/2,0,0))],torch); torch.parent=F1["elR"]; torch.rotation_euler=(-.75,0,0)
for q in kids(F1["shR"]):
    if q.type!="EMPTY": q.visible_shadow=False
visible(torch,[(20.65,24.45)])
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]; bg.inputs[0].default_value=(.60,.74,1,1); b2=nt.nodes.new("ShaderNodeBackground"); mx=nt.nodes.new("ShaderNodeMixShader"); lp_=nt.nodes.new("ShaderNodeLightPath")
nt.links.new(lp_.outputs["Is Camera Ray"],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes["World Output"].inputs[0]); b2.inputs[0].default_value=(.36,.62,1,1)
for t,a,b in((0,.62,1.15),(20.65,.075,.03),(36.7,.62,1.15)):
    for n_,v_ in((bg,a),(b2,b)): n_.inputs[1].default_value=v_; n_.inputs[1].keyframe_insert("default_value",frame=fr(t))
const(nt)
# ---------- camera ----------
shots([
 (0,    (-1.00,.54,.70),(.02,LY,.25),    (-.80,.50,.92),(0,LY,.03)),
 (3.70, (UX+.74,-1.00,.72),(UX,.72,.40),  (UX+.50,-.78,.60),(UX,.72,.38)),
 (5.75, (UX-.62,-.62,.24),(UX,.72,.44),   (UX-.52,-.52,.30),(UX,.72,.42)),
 (6.85, (UX+1.35,-3.3,1.25),(UX-.10,1.5,.95), (UX+.95,-2.7,1.15),(UX-.05,1.5,.85)),
 (8.85, (-3.6,-6.2,3.6),(2.6,1.2,2.2),    (-3.1,-5.2,2.6),(2.7,1.2,1.7)),
 (11.05,(-3.6,1.25,1.65),(6,.9,1.35),     (-1.9,1.35,1.45),(6,1.0,1.10)),
 (13.8, (-1.75,.55,1.05),(.9,1.62,.80),   (-1.50,.60,.95),(.9,1.62,.78)),
 (15.5, (-.72,-.85,1.45),(.18,1.75,.28),   (-.18,.38,.72),(0,LY+.02,0)),
 (18.5, (.60,-1.35,.50),(.02,1.1,-.42),   (.34,-1.00,.22),(.02,1.1,-.56)),
 (20.65,(-1.65,-1.05,1.35),(.18,1.75,.72),(-1.30,-.75,1.25),(.18,1.75,.70)),
 (24.45,(1.05,.55,1.05),(1.55,2.6,.55),   (2.05,1.62,1.68),(SX,3,SZ-.03)),
 (27.1, (SX-.42,1.98,1.72),(SX,3,SZ-.03), (SX-.18,2.10,1.80),(SX,3,SZ-.03)),
 (30.25,(SX+.22,2.05,1.82),(SX,3,SZ-.03), (SX-.05,1.55,1.90),(SX-.10,3,SZ-.14)),
 (31.15,(1.25,-2.10,2.70),(1.30,2.5,.72), (1.10,-1.80,3.05),(1.10,2.25,.42)),
 (34.55,(1.20,-1.05,1.25),(.03,1.9,.62),   (.72,-.30,1.15),(.02,1.25,.12)),
 (36.7, (1.45,-1.15,1.45),(2.35,3,1.30),  (1.75,-.85,1.50),(2.40,3,1.42)),
 (40.35,(1.20,-2.75,3.10),(1.16,2.1,.25), (-1.00,.54,.70),(.02,LY,.25)),
],END)
S.render.resolution_x,S.render.resolution_y=720,1280   # label positions are for the portrait picture
finish(END,{"UG":(UG,(.07,-.06,-.62)),"MAIN":(wat,(0,-.13,.42)),"SIGN":(SG,(-.1,0,.25)),"D1":(G1[4],(-.25,0,.30)),"D2":(G2[2],(.17,0,0)),"LID":(LID,(.02,-.17,.0))},exposure=.05)
