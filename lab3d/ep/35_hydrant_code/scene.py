"""35 The hydrant that says no. Sets: US street (x around UX), German street (x around 0, wall at y=3) from episode 07, pipe wall (x around PX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
UX=-60; PX=60; WY=3.0; YC=1.02; LY=1.185; SX=2.5; R=random.Random(7); END=42.4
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
# ---------- the same cyl() and ball() as in the kit, without bpy.ops (many times faster in a big scene) ----------
import bmesh
from mathutils import Matrix
def cyl(name,loc,r,h,m,r2=None,rot=None,n=48,bev=.004):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o=link(bpy.data.objects.new(name,me),m); o.location=loc; o.rotation_euler=rot or (0,0,0); smooth(o)
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2; b.limit_method="ANGLE"
    o.modifiers.new("w","WEIGHTED_NORMAL"); return o
def ball(name,loc,r,m,s=(1,1,1),seg=24):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=r,matrix=Matrix.Diagonal((*s,1))); me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o=link(bpy.data.objects.new(name,me),m); o.location=loc; smooth(o); return o
# ---------- shape helpers ----------
def lathe(name,prof,m,loc=(0,0,0),n=48,sy=1,rot=None):
    v=[(r*math.cos(2*math.pi*i/n),sy*r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]; f=[]
    for k in range(len(prof)-1):
        for i in range(n): j=(i+1)%n; f.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    f+=[tuple(range(n))[::-1],tuple((len(prof)-1)*n+i for i in range(n))]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=link(bpy.data.objects.new(name,me),m); o.location=loc; smooth(o)
    if rot: o.rotation_euler=rot
    es=o.modifiers.new("e","EDGE_SPLIT"); es.split_angle=math.radians(50); return o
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
# ---------- new materials ----------
for n,c in dict(yel=(.93,.55,.02),tB=(.03,.27,.85),tG=(.02,.42,.10),tO=(1.0,.20,.0),tR=(.70,.012,.012)).items(): m_(n,c,.26,Coat_Weight=.7)
m_("spray",(.62,.84,1.0),.12,Emission_Color=(.35,.70,1,1),Emission_Strength=.22); m_("pud",(.10,.20,.30),.03,Coat_Weight=1.0); m_("can",(.50,.53,.56),.30,Metallic=.85); m_("bag",(.03,.03,.035),.35)
bump(m_("hedge",(.10,.27,.06),.85),14,1,.05); fabric_("ffU",(.50,.33,.12)); m_("helmU",(.03,.03,.035),.25,Coat_Weight=.8); m_("hoseU",(.80,.74,.60),.75); m_("glove",(.10,.10,.115),.8); m_("truck",(.62,.02,.015),.22,Coat_Weight=1.0); m_("visor",(.02,.03,.05),.05,Coat_Weight=1.0)
bump(m_("tile",(.80,.79,.75),.8),30,.15)
# ---------- figures (no faces) ----------
def figure(name,jacket,pants,head="hair",ff=False,shoe="boot",helm="helm"):
    e=empty(name); g={}; P=[]
    prof=[(.150,.80),(.172,.86),(.165,1.02),(.185,1.18),(.198,1.30),(.180,1.40),(.120,1.47),(.062,1.50),(.055,1.53)]
    P.append(lathe("to",prof,jacket,sy=.66))
    if ff:
        rad=lambda z:next(a[0]+(b[0]-a[0])*(z-a[1])/(b[1]-a[1]) for a,b in zip(prof,prof[1:]) if a[1]<=z<=b[1])
        for z in(.90,1.17): P.append(lathe("st",[(rad(z)+.004,z),(rad(z+.03)+.006,z+.03),(rad(z+.06)+.004,z+.06)],"refl",sy=.68))
    else: P.append(lathe("co",[(.075,1.46),(.085,1.50),(.075,1.53)],jacket,sy=.8))
    hd=empty(name+"H",(0,0,1.55)); hp=[ball("h",(0,.005,.10),.105,"skin",(.92,1,1.12))]
    if ff: hp+=[lathe("he",[(.158,.085),(.160,.10),(.142,.115),(.138,.16),(.115,.215),(.070,.250),(.02,.262)],helm,sy=1.15),box("hr",(0,-.0,.235),(.03,.24,.05),helm,.014),lathe("hs",[(.143,.118),(.143,.140)],"refl",sy=1.15),box("ng",(0,-.13,.03),(.20,.025,.12),jacket,.01),lathe("vi",[(.110,.02),(.118,.05),(.118,.115)],"visor",sy=1.02)]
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
    pass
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
SEC=[(20.4,23.0),(32.05,34.6)]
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
bub=empty("BUB",(0,0,0)); parent([ball("bb",(R.uniform(-3.6,1.6),LY-.095+R.uniform(0,.012),-1.22+R.uniform(-.055,.055)),R.uniform(.007,.017),"bubble",seg=8) for i in range(110)],bub); visible(bub,SEC); move(bub,20.4,2.6,dx=1.7,over=False)
UG=empty("UG",(0,LY,0)); parent([lathe("u1",[(.052,-1.12),(.052,-.95),(.095,-.95),(.095,-.915),(.060,-.91),(.060,-.40),(.098,-.395),(.098,-.355),(.070,-.35),(.066,-.27),(.085,-.265),(.085,-.225),(.045,-.215),(.030,-.21)],"pipeb"),lathe("u2",[(.030,-.21),(.026,-.14),(.02,-.135)],"cap",n=4),lathe("u3",[(.108,-1.10),(.108,-1.04),(.07,-1.03)],"pipeb"),*[cyl("ub",(.078*math.cos(i*math.pi/3),.078*math.sin(i*math.pi/3),z),.010,.02,"cap",n=6,bev=0) for i in range(6) for z in(-.908,-.348)],*[box("cl",(s*.082,0,-.245),(.035,.05,.075),"cap",.008) for s in(-1,1)]],UG); visible(UG,SEC)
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
# ---------- cars, trees ----------
CARS=[car("C%d"%i,x,-1.18,m,fl) for i,(x,m,fl) in enumerate([(4.4,"car3",False),(9.5,"car1",False),(14.6,"car2",True),(19.7,"car4",False),(-5.6,"car2",False)])]
def tree(x,y,s=1,seed=1):
    q=random.Random(seed); cyl("tr",(x,y,1.3*s),.12*s,2.6*s,"bark",.08*s)
    for i in range(20):
        a=q.uniform(0,6.28); r=q.uniform(0,.95)*s; z=2.7*s+q.uniform(0,1.7)*s; o=ball("fo",(x+r*math.cos(a),y+r*math.sin(a),z),q.uniform(.42,.68)*s,q.choice(["foli","foli2"]),seg=20)
        t=bpy.data.textures.get("cl") or bpy.data.textures.new("cl","CLOUDS"); t.noise_scale=.16; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=.28*s; d.texture_coords="GLOBAL"
for i,x in enumerate((7.0,12.1,17.2,-8.4)): tree(x,.42,.95,i+3)
def stand(g,t,x,y,head,z=0):
    f=fr(t); r=g["root"]; r.location=(x,y,z); r.rotation_euler[2]=head; r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f); r.keyframe_insert("location",frame=f+1)
    for k in("L","R"):
        for q in("hip","kn"): g[q+k].rotation_euler[0]=0; g[q+k].keyframe_insert("rotation_euler",frame=f)
def rot(o,t,v,ax=0): o.rotation_euler[ax]=v; o.keyframe_insert("rotation_euler",frame=fr(t))
def const(o):
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.interpolation="CONSTANT"
def crom(P,k=10):
    P=[Vector(p) for p in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for q in range(k): t=q/k; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(P[-2])]
# ========== US street ==========
def usx(o): return o
G=[]
paving("USP",UX-27,UX+9,0,1,1.5,1.5,["conc0","conc1"],.08,gap=.02)
box("ucurb",(UX-9,-.10,-.10),(36,.19,.22),"curb",.03); box("uroad",(UX-9,-6.7,-.22),(36,13,.2),"asph",0); box("ulawn",(UX-9,4.0,-.05),(36,5.0,.10),"grass",0); 
v=[];f=[]
for i in range(15000):
    x,y=UX+R.uniform(-4.2,4.2),1.52+4.3*R.random()**1.6; h=R.uniform(.05,.12); a=R.uniform(0,3.14); b=len(v); dx,dy=.007*math.cos(a),.007*math.sin(a); lx,ly=R.uniform(-.03,.03),R.uniform(-.03,.03)
    v+=[(x-dx,y-dy,0),(x+dx,y+dy,0),(x+lx,y+ly,h)]; f.append((b,b+1,b+2))
me=bpy.data.meshes.new("bl"); me.from_pydata(v,[],f); link(bpy.data.objects.new("bl",me),"blade")
HY=6.4
boxes("clap",[(UX-1.2,HY+.012*(i%1),.55+.17*i+.085,19.4,.10,.185,0) for i in range(34)],["us"],.012); box("ufound",(UX-1.2,HY,.26),(19.4,.16,.56),"plinth",.01); box("wallb",(UX-1.2,HY+.2,3.3),(19.4,.3,6.2),"us",0)
for x in(-3.1,1.75): window(UX+x,2.05,1.25,1.55,HY-.06)
for x in(-3.1,-.8,1.75): window(UX+x,5.0,1.1,1.4,HY-.06)
for x in(-3.1,1.75):
    for s in(-1,1): box("shu",(UX+x+s*.98,HY-.10,2.05),(.42,.05,1.7),"doorU",.012)
box("udf",(UX-.75,HY-.06,1.62),(1.2,.10,2.2),"frame",.02); box("udd",(UX-.75,HY-.12,1.58),(.98,.05,2.05),"doorU",.012); cyl("udk",(UX-.40,HY-.18,1.5),.03,.08,"brass",rot=(math.pi/2,0,0))
box("po",(UX-.75,HY-.9,.42),(3.4,1.7,.12),"frame",.02); box("pob",(UX-.75,HY-.88,.18),(3.3,1.6,.36),"plinth",0); box("por",(UX-.75,HY-.9,3.05),(3.7,1.9,.16),"frame",.03); box("por2",(UX-.75,HY-.9,3.20),(3.5,1.7,.16),"roofU",.03)
for i in range(3): box("step",(UX-.75,HY-1.85-.28*i,.33-.12*i),(1.5,.30,.12),"curb",.012)
for s in(-1,1): box("post",(UX-.75+s*1.55,HY-1.65,1.75),(.15,.15,2.55),"frame",.02)
tree(UX+3.4,4.0,1.0,11); tree(UX-3.9,3.7,.9,12)
# ========== water: droplets on ballistic paths, computed from the time (geometry nodes) ==========
def jet(name,loc,vel,spread,n,r,t0,t1,spans,life=.8,r0=.05,floor=.01,stretch=2.2,seed=0,g=9.81,m="spray"):
    me=bpy.data.meshes.new(name); o=link(bpy.data.objects.new(name,me)); o.location=loc
    ng=bpy.data.node_groups.new(name,"GeometryNodeTree"); ng.interface.new_socket("Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry"); N_=ng.nodes; K=ng.links.new
    def nd(t,**k):
        q=N_.new(t); [setattr(q,a,b) for a,b in k.items()]; return q
    def M_(op,a,b=None):
        q=nd("ShaderNodeMath",operation=op)
        for s,v in zip(q.inputs,(a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): s.default_value=v
            else: K(v,s)
        return q.outputs[0]
    def V_(op,a,b=None,scale=None):
        q=nd("ShaderNodeVectorMath",operation=op)
        for s,v in zip(q.inputs,(a,b)):
            if v is None: continue
            if isinstance(v,tuple): s.default_value=v
            else: K(v,s)
        if scale is not None: K(scale,q.inputs["Scale"])
        return q.outputs[0]
    def rnd(sd,lo,hi):
        q=nd("FunctionNodeRandomValue",data_type="FLOAT_VECTOR" if isinstance(lo,tuple) else "FLOAT"); s=[x for x in q.inputs if x.enabled]
        s[0].default_value=lo; s[1].default_value=hi; next(x for x in s if x.name=="Seed").default_value=sd+seed*17; return next(x for x in q.outputs if x.enabled)
    T=M_("SUBTRACT",nd("GeometryNodeInputSceneTime").outputs["Seconds"],1/FPS)
    age=M_("MULTIPLY",M_("FRACT",M_("ADD",M_("DIVIDE",T,life),rnd(1,0.,1.))),life); born=M_("SUBTRACT",T,age)
    vv=V_("ADD",V_("NORMALIZE",rnd(2,(-1.,-1.,-1.),(1.,1.,1.))),(0,0,0)); amt=M_("MULTIPLY",M_("POWER",rnd(3,0.,1.),.7),spread)
    v=V_("ADD",V_("SCALE",vv,scale=amt),V_("SCALE",tuple(vel),scale=rnd(5,.93,1.07)))
    off=V_("SCALE",V_("NORMALIZE",rnd(4,(-1.,-1.,-1.),(1.,1.,1.))),scale=M_("MULTIPLY",M_("POWER",rnd(6,0.,1.),.5),r0))
    grav=nd("ShaderNodeCombineXYZ"); K(M_("MULTIPLY",M_("MULTIPLY",age,age),-g/2),grav.inputs[2])
    p=V_("ADD",V_("ADD",off,V_("SCALE",v,scale=age)),grav.outputs[0]); sx=nd("ShaderNodeSeparateXYZ"); K(p,sx.inputs[0])
    alive=M_("MULTIPLY",M_("MULTIPLY",M_("GREATER_THAN",born,t0),M_("LESS_THAN",born,t1)),M_("GREATER_THAN",sx.outputs[2],floor-loc[2]))
    vg=nd("ShaderNodeCombineXYZ"); K(M_("MULTIPLY",age,-g),vg.inputs[2]); al=nd("FunctionNodeAlignRotationToVector",axis="Z"); K(V_("ADD",v,vg.outputs[0]),next(x for x in al.inputs if x.name=="Vector"))
    sc=nd("ShaderNodeCombineXYZ"); s=M_("MULTIPLY",alive,rnd(7,.45,1.25)); K(s,sc.inputs[0]); K(s,sc.inputs[1]); K(M_("MULTIPLY",s,stretch),sc.inputs[2])
    pt=nd("GeometryNodePoints"); pt.inputs["Count"].default_value=n; K(p,pt.inputs["Position"]); ic=nd("GeometryNodeMeshIcoSphere"); ic.inputs["Radius"].default_value=r; ic.inputs["Subdivisions"].default_value=2
    sm=nd("GeometryNodeSetMaterial"); sm.inputs["Material"].default_value=M[m]; ss=nd("GeometryNodeSetShadeSmooth"); K(ic.outputs[0],ss.inputs[0]); K(ss.outputs[0],sm.inputs[0])
    io=nd("GeometryNodeInstanceOnPoints"); K(pt.outputs[0],io.inputs["Points"]); K(sm.outputs[0],io.inputs["Instance"]); K(al.outputs[0],io.inputs["Rotation"]); K(sc.outputs[0],io.inputs["Scale"]); K(io.outputs[0],nd("NodeGroupOutput").inputs[0])
    o.modifiers.new("j","NODES").node_group=ng; visible(o,spans); o.hide_viewport=True; return o
def lin(o,path=None,kind="LINEAR"):
    for fc in fcurves(o):
        if path is None or fc.data_path==path:
            for k in fc.keyframe_points: k.interpolation=kind
def keys(o,path,L,kind="SINE",idx=-1):
    """L=[(second,value),..] smooth between the keys"""
    for t,v in L:
        if idx<0: setattr(o,path,v)
        else: getattr(o,path)[idx]=v
        o.keyframe_insert(path,index=idx,frame=1+t*FPS)
    for fc in fcurves(o):
        if fc.data_path==path and (idx<0 or fc.array_index==idx):
            for k in fc.keyframe_points: k.interpolation=kind; k.easing="EASE_IN_OUT"
# ========== hydrant as a figure: foot stays, body turns, top and front cap come off ==========
def hyd(name,loc,top,s=1.18):
    e=empty(name,loc); e.scale=(s,)*3; bd=empty(name+"B",(0,0,.05)); tp=empty(name+"T",(0,0,.43)); cp=empty(name+"C",(0,-.150,.25)); h=dict(root=e,body=bd,top=tp,cap=cp)
    parent([lathe("hf",[(.125,0),(.125,.03),(.098,.035),(.094,.052)],"yel"),bd]+[cyl("bo",(.110*math.cos(i*math.pi/4+.39),.110*math.sin(i*math.pi/4+.39),.036),.010,.014,"cap",n=6,bev=0) for i in range(8)],e)
    p=[lathe("hb",[(.092,0),(.088,.35),(.10,.37),(.122,.375),(.122,.43),(.07,.431)],"yel")]
    for i in range(8): a=i*math.pi/4+.39; p.append(cyl("bo",(.110*math.cos(a),.110*math.sin(a),.434),.010,.014,"cap",n=6,bev=0))
    for q in(-1,1):
        p.append(cyl("no",(q*.11,0,.29),.046,.10,"yel",rot=(0,math.pi/2,0),n=32)); p.append(cyl("nc",(q*.168,0,.29),.056,.035,"cap",rot=(0,math.pi/2,0),n=32)); p.append(cyl("nn",(q*.194,0,.29),.018,.03,"cap",rot=(0,math.pi/2,0),n=5,bev=0))
        p.append(curve("ch",[(q*(.168-.075*t),-.05-.02*math.sin(math.pi*t),.24-.10*math.sin(math.pi*t)) for t in [i/12 for i in range(13)]],.005,"cap"))
    p.append(cyl("no",(0,-.11,.25),.062,.10,"yel",rot=(math.pi/2,0,0),n=32)); p.append(cyl("nh",(0,-.1605,.25),.048,.004,"tyre",rot=(math.pi/2,0,0),n=32,bev=0))
    parent([cyl("nc",(0,-.018,0),.073,.035,"cap",rot=(math.pi/2,0,0),n=32),cyl("nn",(0,-.044,0),.02,.03,"cap",rot=(math.pi/2,0,0),n=5,bev=0)],cp)
    parent(hattop(top),tp); parent(p+[tp,cp],bd); return h
def hattop(m): return [lathe("hd",[(.108,0),(.108,.012),(.103,.045),(.092,.10),(.070,.145),(.040,.170),(.036,.175)],m),lathe("hn",[(.030,.168),(.026,.235),(.02,.240)],m,n=5)]
HX=UX-6.3; HY0=.72; RX=UX; ROW=[-1.65,-.55,.55,1.65]; RY=.62
HK=hyd("HOOK",(HX,HY0,0),"tR"); visible(HK["root"],[(0,5.6),(37.2,39.9)])
HB,HG,HO,HR=[hyd("H%d"%i,(RX+x,RY,0),m) for i,(x,m) in enumerate(zip(ROW,("tB","tG","tO","tR")))]
for h in(HB,HG,HO,HR): visible(h["root"],[(5.6,19.05)])
# plain hedge behind the sidewalk
def hedge(x0,x1,y=2.05,h=.78):
    q=random.Random(3)
    o=box("hedge",((x0+x1)/2,y,h/2),(x1-x0,.55,h),"hedge",.10,4)
    for i in range(int((x1-x0)*16)): ball("hl",(q.uniform(x0+.1,x1-.1),y-.20+q.uniform(-.05,.1),q.uniform(.12,h-.06)),q.uniform(.09,.15),q.choice(["foli","foli2","hedge"]),seg=10)
hedge(UX-9,UX-1.5); hedge(UX+.05,UX+9)
# the street goes on to the left (seen from the truck)
box("h2",(UX-19,HY+.2,3.0),(13,.3,6.2),"hE",0); box("h2r",(UX-19,HY+.1,6.5),(13.4,1.2,.2),"roofU",.03); box("h2e",(UX-12.4,HY+2,3.0),(.3,4,6.2),"hE",0)
for x in(-23,-20.5,-17.5,-15): window(UX+x,2.05,1.25,1.55,HY-.02); window(UX+x,5.0,1.1,1.4,HY-.02)
box("h3",(UX-31,1,1.2),(1.2,30,2.6),"hedge",0); box("lawn3",(UX-29,0,-.12),(6,30,.1),"grass",0)
for x,y,s,q in((-28.6,-5.5,1.5,31),(-28.8,-1.5,1.3,32),(-28.4,2.6,1.6,33),(-28.8,7,1.4,34),(-11.3,3.6,1.1,21),(-15.5,3.4,1.0,22),(-20,3.5,1.1,23),(-6.9,4.6,.0,24)):
    if s: tree(UX+x,y,s,q)
# 0.0 hook: it says no. The glove with the hose comes, the hydrant shakes its head, the glove gives up
def shake(h,L):
    """L=[(second, amplitude, turns per second)]: head turning left and right"""
    ph=.55
    for f in range(fr(L[0][0]),fr(L[-1][0])+1):
        t=(f-1)/FPS; a,b=next(((p,q) for p,q in zip(L,L[1:]) if p[0]-.03<=t<=q[0]+.03)); u=(t-a[0])/(b[0]-a[0]); am=a[1]+(b[1]-a[1])*u; w=a[2]+(b[2]-a[2])*u
        ph+=2*math.pi*w/FPS; h["body"].rotation_euler[2]=am*math.sin(ph); h["body"].keyframe_insert("rotation_euler",index=2,frame=f)
shake(HK,[(0,.62,1.25),(.9,.62,1.4),(1.5,.80,2.3),(2.75,.80,2.3),(3.3,.25,1.3),(3.5,.0,1.0),(4.4,0,1)])
keys(HK["root"],"rotation_euler",[(0,0),(.9,0),(1.5,-.24),(1.8,-.20),(2.15,-.33),(2.6,-.30),(3.1,.06),(3.3,0)],idx=1)
keys(HK["root"],"location",[(4.35,0),(4.5,.05),(4.65,0),(4.72,.012),(4.8,0)],idx=2)
GL=empty("GLOVE",(HX+.36,HY0-.05,.40)); gp=[cyl("cpl",(.04,0,0),.075,.13,"cap",rot=(0,math.pi/2,0)),cyl("cp2",(-.035,0,0),.062,.04,"steel",rot=(0,math.pi/2,0)),cyl("cph",(-.0565,0,0),.050,.004,"tyre",rot=(0,math.pi/2,0),bev=0)]
gp+=[box("lug",(.03,.078*math.cos(a),.078*math.sin(a)),(.05,.03,.03),"cap",.006,rot=(a,0,0)) for a in(.5,2.6,4.7)]
gp.append(curve("ho",crom([(.10,0,0),(.22,0,-.005),(.36,.0,-.06),(.50,.02,-.22),(.62,.05,-.36),(.95,.02,-.37),(1.6,-.10,-.37),(3.0,.1,-.37)]),.056,"hoseU"))
for i in range(4): gp.append(curve("fi",[(.055+i*.040,.094*math.cos(a),.094*math.sin(a)) for a in[2.2-j*.27 for j in range(15)]],.0225,"glove")); 
for i in range(4): gp.append(ball("ft",(.055+i*.040,.094*math.cos(2.2-14*.27),.094*math.sin(2.2-14*.27)),.0225,"glove",seg=16))
gp+=[ball("pa",(.13,.055,.095),.078,"glove",(1.35,.95,.72)),curve("th",[(.06,-.02,.112),(.02,-.055,.100),(-.0,-.086,.06)],.024,"glove"),ball("tt",(-.0,-.086,.06),.024,"glove",seg=16)]
d_=Vector((.80,.18,.52)).normalized(); p_=Vector((.17,.07,.12)); q_=d_.to_track_quat("Z","Y").to_euler()
for a_,l_,r1,r2,m in((.05,.10,.068,.075,"glove"),(.42,.68,.088,.120,"ffU"),(.20,.055,.0955,.098,"refl"),(.10,.03,.090,.092,"ffp")): gp.append(cyl("sl",tuple(p_+d_*a_),r1,l_,m,r2,rot=q_))
parent(gp,GL); visible(GL,[(0,3.5)])
keys(GL,"location",[(0,(HX+.60,HY0-.10,.46)),(.75,(HX+.47,HY0-.10,.43)),(1.35,(HX+.33,HY0-.08,.40)),(1.7,(HX+.40,HY0-.08,.41)),(2.1,(HX+.25,HY0-.08,.40)),(2.45,(HX+.36,HY0-.08,.42)),(3.05,(HX+1.25,HY0-.12,.60)),(3.4,(HX+1.6,HY0-.12,.65))])
keys(GL,"rotation_euler",[(0,(0,0,.05)),(1.35,(0,0,0)),(1.7,(.1,0,.10)),(2.1,(0,0,0)),(2.45,(.15,-.12,.18)),(3.05,(.2,-.2,.3))])
# 5.6 the four colours: each one hops when the camera passes
for h,t in((HR,5.75),(HO,6.35),(HG,6.95),(HB,7.55)): keys(h["root"],"location",[(t,0),(t+.13,.075),(t+.27,0),(t+.35,.018),(t+.42,0)],idx=2)
# 8.3 the monster: cap flies off, the jet crosses the street and knocks the trash can over
NZ=RY-.17*1.18; NH=.30*1.18
def capoff(h,t,far=1):
    c=h["cap"]; b=tuple(c.location)
    for i in range(0,15):
        u=i/14*.55; c.location=(b[0]+.9*u*far,b[1]-3.6*u*far,max(-.24,b[2]+1.9*u*far-4.9*u*u/1.18)); c.keyframe_insert("location",frame=fr(t)+i); c.rotation_euler=(u*14,u*6,0); c.keyframe_insert("rotation_euler",frame=fr(t)+i)
    lin(c); visible(c,[(5.6,t+.55)] if h is not HK else [(0,99)])
capoff(HB,8.72)
BX=RX+ROW[0]; JV=(-.55,-5.6,2.35)
jet("JB",(BX,NZ,NH),JV,.62,7000,.017,8.72,14.2,[(8.6,9.75)],life=.72,r0=.052)
HIT=10.35; jet("JBa",(BX,NZ,NH),JV,.62,3600,.017,8.72,HIT-.02,[(9.75,HIT+.4)],life=.29,r0=.052); jet("JBb",(BX,NZ,NH),JV,.62,7000,.017,HIT-.02,14.2,[(9.75,14.2)],life=.72,r0=.052)
jet("JBm",(BX,NZ,NH),JV,1.5,1800,.010,8.72,14.2,[(8.6,9.75),(12.45,14.2)],life=.8,r0=.05,seed=2)
for f,v in((8.62,1),(8.70,.90),(8.80,1.10),(8.95,1)): HB["body"].scale=(2-v,2-v,v); HB["body"].keyframe_insert("scale",frame=fr(f))
for f in range(fr(8.75),fr(12.5)): HB["body"].rotation_euler=(.035+.02*math.sin(f*2.1),.018*math.sin(f*2.9),0); HB["body"].keyframe_insert("rotation_euler",frame=f)
TC=empty("CAN",(BX-.16,-1.40,0)); CB=empty("CANB",(0,0,0)); rib=[(.235,0),(.25,.02)]+[(.255+.0009*i+(.008 if i%4<2 else 0),.05+i*.0215) for i in range(33)]+[(.305,.76),(.305,.78),(.285,.785),(.27,.70),(.24,.1)]
parent([lathe("cb",rib,"can"),*[curve("ha",[(s*(.285+.055*math.sin(math.pi*k/8)),-.09+.18*k/8,.60) for k in range(9)],.010,"can") for s in(-1,1)],ball("bg",(0,0,.66),.24,"bag",(1,1,.5))],CB); parent([CB],TC)
CL=empty("CANL",(BX-.16,-1.40,.785)); parent([lathe("cl",[(.32,-.03),(.325,0),(.29,.03),(.18,.06),(.03,.07)],"can"),curve("ch",[(-.07+.14*k/8,0,.065+.045*math.sin(math.pi*k/8)) for k in range(9)],.011,"can")],CL)
TS=[(8.3,12.45)]; visible(TC,TS); visible(CL,TS); HIT=10.35
keys(TC,"location",[(9.78,(BX-.16,-1.40,0)),(HIT-.02,(BX-.16,-1.40,0)),(HIT+.55,(BX-.42,-2.02,.02)),(HIT+1.6,(BX-.72,-2.12,.02))],kind="LINEAR")
keys(CB,"rotation_euler",[(HIT-.55,(0,0,0)),(HIT-.35,(.05,0,0)),(HIT-.2,(-.02,0,0)),(HIT,(.10,0,0)),(HIT+.32,(.95,0,.1)),(HIT+.5,(1.57,0,.2)),(HIT+.6,(1.50,0,.22)),(HIT+.7,(1.57,0,.25)),(HIT+1.6,(1.57,0,.55))],kind="LINEAR")
b0=(BX-.16,-1.40,.785)
for i in range(0,20):
    u=i/19*.95; CL.location=(b0[0]+.55*u,b0[1]-1.35*u,max(.05,b0[2]+3.3*u-4.9*u*u)); CL.rotation_euler=(-7*u,1.2*u,0); [CL.keyframe_insert(p,frame=fr(HIT)+i) for p in("location","rotation_euler")]
lin(CL)
jet("SPL",(BX-.16,-1.16,.60),(-.1,1.0,1.9),2.0,1500,.012,HIT-1.2,HIT+.05,[(9.7,12.45)],life=.6,r0=.13,stretch=1.6,seed=4)
def puddle(name,loc,r,t0,d,spans,sy=.8):
    q=random.Random(name); L=[(r*(1+.13*math.sin(3*a+1)+.08*math.sin(5*a))*math.cos(a),sy*r*(1+.13*math.sin(3*a+1)+.08*math.sin(5*a))*math.sin(a)) for a in[i*2*math.pi/60 for i in range(60)]]
    o=plate(name,[L],.012,"pud",loc,.004); keys(o,"scale",[(t0,(.001,.001,1)),(t0+d,(1,1,1))]); visible(o,[(max(a,t0),b) for a,b in spans]); return o
puddle("P0",(BX-.3,-2.3,-.112),1.1,10.6,2.4,[(8.6,14.2)])
# 12.5 green and orange: smaller and smaller
GX,OX,XR=[RX+x for x in ROW[1:]]
capoff(HG,12.55,.8); capoff(HO,12.80,.6)
jet("JG",(GX,NZ,NH),(0,-3.5,2.0),.34,3800,.0145,12.56,14.2,[(12.4,14.2)],life=.72,r0=.042,seed=5)
jet("JO",(OX,NZ,NH),(0,-2.05,1.35),.20,2400,.012,12.81,14.2,[(12.4,14.2)],life=.62,r0=.034,seed=6)
puddle("P1",(GX,-1.55,-.112),.5,13.0,1.0,[(12.5,14.2)]); puddle("P2",(OX,-.62,-.112),.35,13.2,.9,[(12.5,14.2)])
# 14.1 the red one
capoff(HR,14.14,.25)
jet("JR",(XR,NZ-.01,NH-.045),(0,-.34,0),.035,900,.0085,14.30,19.05,[(14.0,19.05)],life=.42,r0=.013,floor=.012,stretch=2.6,seed=7)
jet("JRs",(XR,NZ-.10,.02),(0,-.1,.75),.35,120,.006,14.55,19.05,[(14.3,19.05)],life=.2,r0=.02,stretch=1.2,seed=8)
puddle("P3",(XR,NZ-.13,.002),.24,14.5,1.9,[(14.4,19.05)],.62)
keys(HR["root"],"scale",[(14.6,(1.18,)*3),(15.2,(1.21,1.21,1.10)),(18.5,(1.21,1.21,1.10))]); keys(HR["body"],"rotation_euler",[(14.6,(0,0,0)),(15.1,(.13,0,.0)),(15.45,(.13,0,.28)),(15.85,(.13,0,-.28)),(16.2,(.13,0,0))])
# ========== 16.6 the truck: one look, and they know ==========
TX=XR+1.75; TY=-.95; TRK=empty("TRUCK"); q=[]
def side(x0,x1,z0,z1,m,hole=None):
    L=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]; q.append(plate("ts",[L]+([[(a,b) for a,b in hole]] if hole else []),.05,m,(0,TY,0),.008,rot=(math.pi/2,0,0)))
W0,W1,WZ,WT=TX-.50,TX+.42,1.72,2.50
side(TX-1.15,TX+.85,.45,2.85,"truck",[(W0,WZ),(W0,WT),(W1,WT),(W1,WZ)]); side(TX+.90,TX+6,.45,2.95,"truck")
q+=[box("in",(TX-.1,TY-1.2,1.65),(1.9,.06,2.3),"tyre",0),box("inb",(TX+.83,TY-.6,1.65),(.05,1.15,2.3),"tyre",0),box("ro",(TX-.15,TY-1.1,2.87),(2.05,2.25,.10),"frame",.03),box("fl",(TX,TY-.6,.5),(2,1.1,.1),"tyre",0),box("fw",(TX-1.17,TY-1.1,1.1),(.08,2.2,1.2),"truck",.02)]
q+=[box("wz",((W0+W1)/2,TY+.03,z),(W1-W0+.12,.05,.06),"tyre",.01) for z in(WZ-.03,WT+.03)]+[box("wx",(x,TY+.03,(WZ+WT)/2),(.06,.05,WT-WZ+.1),"tyre",.01) for x in(W0-.03,W1+.03)]
q+=[box("stp",(TX+2.4,TY+.03,1.32),(7.1,.03,.17),"frame",.005),box("stq",(TX+2.4,TY+.035,1.12),(7.1,.03,.07),"refl",.004),box("dh",(TX+.30,TY+.06,1.50),(.18,.05,.045),"rim",.012),box("lb",(TX-.35,TY-.9,3.0),(.35,1.5,.17),"water",.05),box("sk",(TX+2.4,TY-.05,.40),(7.1,.1,.12),"tyre",.02)]
for x in(TX-.75,TX+3.4): q+=[cyl("wh",(x,TY-.05,.40),.50,.30,"tyre",rot=(math.pi/2,0,0),bev=.04),cyl("ri",(x,TY+.10,.40),.28,.05,"rim",rot=(math.pi/2,0,0)),cyl("hu",(x,TY+.13,.40),.10,.05,"dark",rot=(math.pi/2,0,0))]
for x in(TX+1.6,TX+2.7): q+=[box("rs",(x,TY+.03,2.1),(.95,.03,1.15),"cap",.02)]+[box("rl",(x,TY+.05,1.62+.115*k),(.90,.015,.02),"rim",.004) for k in range(9)]
q+=[curve("mr",[(TX-1.1,TY,2.3),(TX-1.2,TY+.25,2.3)],.02,"tyre"),box("mi",(TX-1.2,TY+.30,2.15),(.07,.20,.42),"tyre",.03)]
parent(q,TRK); visible(TRK,[(16.6,19.05)]); keys(TRK,"location",[(16.55,(1.1,0,0)),(17.05,(0,0,0)),(17.2,(.03,0,0)),(17.35,(0,0,0))])
FU=figure("FU","ffU","ffU",ff=True,helm="helmU"); visible(FU["root"],[(16.6,19.05)]); FU["root"].parent=TRK
FU["root"].rotation_euler=(0,.50,math.pi/2); FU["root"].location=(TX-.05,TY-.60,.62)
keys(FU["root"],"location",[(16.6,(TX-.05,TY-.62,.60)),(17.0,(TX-.10,TY-.42,.66))])
FU["head"].rotation_euler=(0,-.42,0); keys(FU["head"],"rotation_euler",[(16.6,(-.25,-.42,-.1)),(17.2,(-.30,-.42,-.25)),(17.45,(-.1,-.42,.05)),(18.6,(-.1,-.42,.05))])
keys(FU["shR"],"rotation_euler",[(16.6,(.5,-.35,0)),(17.2,(.5,-.35,0)),(17.5,(1.80,-.25,-.75)),(17.7,(1.62,-.25,-.62)),(17.95,(1.84,-.25,-.75)),(18.15,(1.64,-.25,-.62)),(18.4,(1.82,-.25,-.72))]); keys(FU["elR"],"rotation_euler",[(16.6,(1.1,0,0)),(17.2,(1.1,0,0)),(17.55,(.06,0,0))])
fg=cyl("fg",(0,.01,-.37),.014,.11,"boot",n=16); fg.parent=FU["elR"]; visible(fg,[(16.6,19.05)])
keys(HB["root"],"location",[(17.6,0),(17.78,.16),(17.95,0),(18.12,.16),(18.3,0),(18.42,.05),(18.52,0)],idx=2)
keys(HB["body"],"rotation_euler",[(16.6,(0,0,0)),(18.9,(0,0,0))])
# ========== German set ==========
for c in CARS: visible(c,[(19.0,20.5),(24.7,32.05),(34.6,42.5)])
UGH=[UG]
move(FRONT,20.5,.75,dz=-4.2,over=False); place(FRONT,23.0); place(FRONT,32.05,dz=-4.2); place(FRONT,34.6)
visible(FRONT,[(0,21.35),(23.0,32.05),(34.6,50)]); visible(UG,[(20.4,23.0)]); visible(main,[(20.4,23.0)]); visible(wat,[(20.4,23.0)])
# 23.0 no top, no color: a red top lands on the lid, finds no hydrant and rolls away
FT_=empty("FTOP",(0,LY,.02)); fti=empty("FTI"); parent(hattop("tR"),fti); fti.scale=(1.05,)*3; parent([fti],FT_); visible(FT_,[(23.0,24.8)])
keys(FT_,"location",[(23.0,(-.02,LY,.62)),(23.24,(-.02,LY,.02))],kind="QUAD")
for fc in fcurves(FT_):
    for k in fc.keyframe_points: k.easing="EASE_IN"
P_=[(23.24,0,.02,0),(23.36,.03,.14,.25),(23.48,.06,.02,.0),(23.56,.075,.055,-.12),(23.64,.09,.02,0)]
for t,x,z,a in P_[1:]: FT_.location=(x-.02,LY,z); FT_.keyframe_insert("location",frame=fr(t))
for t,a in((23.24,0),(23.36,.25),(23.48,-.1),(23.64,0),(23.76,0),(24.0,1.45)): fti.rotation_euler=(0,a,0); fti.keyframe_insert("rotation_euler",frame=fr(t))
for t,x,y,z in((23.76,.07,0,.02),(24.0,.20,-.02,.125),(24.75,1.10,-.38,.125)): FT_.location=(x,LY+y,z); FT_.keyframe_insert("location",frame=fr(t))
for t,a in((24.0,0),(24.75,-8.5)): FT_.rotation_euler=(0,0,0); fti.rotation_euler[2]=a; fti.keyframe_insert("rotation_euler",index=2,frame=fr(t))
# 24.8 a German firefighter looks around and shrugs
F1=figure("FF","ffj","ffp",ff=True); visible(F1["root"],[(24.8,26.66),(39.9,42.5)])
coil=[curve("cl",[(.27*math.cos(a)+.012*i,.045*i-.05,.27*math.sin(a)*1.25) for a in[k*2*math.pi/40 for k in range(40)]],.026,"hose",True) for i in range(3)]; CO=empty("COIL",(-.10,0,1.20)); CO.rotation_euler=(0,-.12,1.45); parent(coil,CO); CO.parent=F1["root"]; visible(CO,[(24.8,26.66)])
stand(F1,24.8,.10,1.95,math.pi*.95)
keys(F1["root"],"rotation_euler",[(24.8,2.9),(25.35,3.95),(25.8,3.2),(26.6,3.14)],idx=2)
keys(F1["head"],"rotation_euler",[(24.8,(-.2,0,.5)),(25.2,(-.2,0,.7)),(25.65,(-.35,0,-.7)),(25.95,(-.45,0,0)),(26.6,(-.45,0,0))])
for k,s in(("L",-1),("R",1)):
    keys(F1["sh"+k],"rotation_euler",[(24.8,(.1,-s*.12,0)),(25.75,(.1,-s*.12,0)),(26.05,(.45,-s*.55,s*.3)),(26.5,(.42,-s*.5,s*.3))]); keys(F1["el"+k],"rotation_euler",[(24.8,(.35,0,0)),(25.75,(.35,0,0)),(26.05,(1.15,0,0)),(26.5,(1.1,0,0))])
Q=text3d("Q","?",(.10,1.95,2.02),.42,"signr",.035); visible(Q,[(25.75,26.66)]); keys(Q,"scale",[(25.75,(.01,)*3),(25.95,(1.15,)*3),(26.05,(1,)*3)])
# 26.7 the sign; 30.0 the number
keys(SG,"scale",[(28.0,(1,)*3),(28.15,(1.13,)*3),(28.35,(1,)*3)])
bpy.data.objects.remove(tH); tH=text3d("tH","H",(-.098,-.012,.066),.112,"ink",.002,font="Bold"); tN=text3d("tN","100",(.045,-.012,.066),.112,"ink",.002,font="Bold"); tM=text3d("tM","100",(.045,-.0165,.066),.112,"gold",.003,font="Bold")
visible(tN,[(0,30.55),(34.6,50)]); sp=[tH,tN,tM]; parent(sp,SG); visible(tM,[(30.55,34.6)]); keys(tM,"scale",[(30.55,(1,)*3),(30.75,(1.22,)*3),(30.95,(1.06,)*3),(31.6,(1.06,)*3),(31.8,(1.2,)*3),(32.05,(1.06,)*3)]); keys(tN,"scale",[(30.5,(1,)*3)])
def rnde(w,h,r): return rrect(w,h,r)
CI=plate("ci",[rnde(.222,.112,.05),rnde(.204,.094,.042)[::-1]],.006,"gold",(.050,-.018,.106),.001,rot=(math.pi/2,0,0)); CI.parent=SG; visible(CI,[(31.0,34.6)]); keys(CI,"scale",[(31.0,(.05,)*3),(31.2,(1.12,)*3),(31.32,(1,)*3)])
# 32.05 the line runs from the number down the wall, over the sidewalk and down to the pipe
PZ=-.86; RI,RO=.088,.108; SP2=[(32.05,34.6)]
fill=box("fill",(SX,1.34,-1.22),(6,.62,.42),"earth",0); visible(fill,SP2)
def tube(name,loc,ri,ro,l,m,mi="tyre"):
    e=empty(name,loc); c_=lambda r:[(r*math.cos(i*2*math.pi/64),r*math.sin(i*2*math.pi/64)) for i in range(64)]
    parent([plate("tu",[c_(ro),c_(ri)[::-1]],l,m,(0,-l/2,0),.004,rot=(math.pi/2,0,0))],e); return e
P2=tube("P2",(SX,YC+.10,PZ),RI,RO,.30,"pipeb"); wd=cyl("wd",(0,-.17,0),RI,.02,"water",rot=(math.pi/2,0,0),bev=0); wd.parent=P2; visible(P2,SP2)
bb=empty("BB2",(0,0,0)); parent([ball("bb",(R.uniform(-.05,.05),-.182,R.uniform(-.06,.05)),R.uniform(.004,.010),"bubble",seg=8) for i in range(16)],bb); bb.parent=P2; visible(bb,SP2); keys(bb,"rotation_euler",[(32,0),(34.7,2.4)],kind="LINEAR",idx=1)
gl=[]
z=SZ-.24
while z>.10: gl.append(box("g0",(SX,WY-.05 if z>.55 else WY-.085,z-.05),(.040,.012,.10),"gold",.004,2)); z-=.17
y=2.84
while y>YC+.08: gl.append(box("g1",(SX,y-.05,.012),(.055,.115,.014),"gold",.005,2)); y-=.18
z=-.03
while z>PZ+RO+.16: gl.append(box("g2",(SX,YC-.02,z-.05),(.042,.014,.10),"gold",.004,2)); z-=.16
for i,o in enumerate(gl): visible(o,SP2); grow(o,32.10+i*.036,.001,1,.12)
RG=curve("RG",[((RO+.012)*math.cos(i*2*math.pi/64),0,(RO+.012)*math.sin(i*2*math.pi/64)) for i in range(64)],.013,"gold",True); RG.location=(SX,YC-.205,PZ); visible(RG,[(33.1,34.6)]); keys(RG,"scale",[(33.1,(2.6,1,2.6)),(33.42,(.97,1,.97)),(33.52,(1.05,1,1.05)),(33.62,(1,1,1))])
AR=empty("AR",(SX,YC-.225,PZ)); parent([box("a1",(0,0,0),(2*RI-.05,.008,.013),"signw",.002)]+[plate("a2",[[(0,.022),(-.018,-.012),(.018,-.012)]],.008,"signw",(s_*(RI-.022),0,0),.001,rot=(math.pi/2,s_*math.pi/2,0)) for s_ in(-1,1)],AR); visible(AR,[(33.55,34.6)]); keys(AR,"scale",[(33.55,(.02,1,1)),(33.8,(1,1,1))])
for i in range(70):
    x=SX+R.uniform(-1.5,1.5); z=R.uniform(-2.6,-.24)
    if (abs(x-SX)<.24 and z>-1.12): continue
    o=ball("pb",(x,YC,z),R.uniform(.018,.05) if z<-.5 else R.uniform(.015,.03),"peb%d"%R.randrange(3),(1.2,.7,.8),10); visible(o,SP2)
# ========== 34.6 two pipes ==========
WP=[(34.6,37.2)]; ps=[box("pw",(PX,.5,.9),(7,1,2.0),"earth",0),box("pg",(PX,.5,1.99),(7,1,.22),"gravel",0),box("pt",(PX,.49,2.13),(7,1.02,.07),"conc0",.01),box("pf",(PX,-3,-.06),(7,8,.1),"conc1",0),box("pback",(PX,1.6,4),(9,.1,4),"us",0)]
q=random.Random(5)
for i in range(60):
    x,z=q.uniform(-1.3,1.3),q.uniform(.05,1.8)
    if min(math.hypot(x+.40,z-1.12),math.hypot(x-.30,z-1.12))>.30: ps.append(ball("pb",(PX+x,0,z),q.uniform(.02,.055),"peb%d"%q.randrange(3),(1.2,.7,.8),10))
NX,WX,PH=PX-.40,PX+.30,1.12
T1=tube("T1",(NX,.02,PH),.045,.066,.20,"pipeb"); T2=tube("T2",(WX,.02,PH),.165,.195,.20,"pipeb"); dk=[cyl("dk",(x,.0,PH),r,.02,"tyre",rot=(math.pi/2,0,0),bev=0) for x,r in((NX,.05),(WX,.17))]
def bucket(x,r,h):
    e=empty("BK",(x,-.46,0)); parent([lathe("bk",[(r*.8,0),(r*.82,.02),(r,h-.02),(r+.016,h-.01),(r+.016,h+.008),(r-.004,h+.008),(r*.80,.03)],"can"),curve("bh",[((r+.01)*math.cos(a),-(r+.02)*math.sin(a)*.55-.0,h-.02-.14*math.sin(a)) for a in[k*math.pi/16 for k in range(17)]],.008,"rim")],e); return e
BH=.46; B1=bucket(NX,.30,BH); B2=bucket(WX,.30,BH)
s1=cyl("s1",(NX,-.46,.05),.25,.012,"pud",bev=0); s2=cyl("s2",(WX,-.46,.05),.245,.012,"pud",bev=0)
keys(s1,"location",[(34.95,(NX,-.46,.06)),(37.2,(NX,-.46,.17))]); keys(s2,"location",[(34.95,(WX,-.46,.06)),(36.0,(WX,-.46,BH-.012)),(37.2,(WX,-.46,BH-.004))]); keys(s1,"scale",[(34.95,(1,1,1)),(37.2,(1.04,1.04,1))]); keys(s2,"scale",[(34.95,(1,1,1)),(36,(1.2,1.2,1)),(37.2,(1.21,1.21,1))])
for o in ps+[T1,T2,B1,B2,s1,s2]+dk: visible(o,WP)
jet("JN",(NX,-.19,PH-.012),(0,-.70,0),.03,1000,.0095,34.55,37.3,WP,life=.44,r0=.026,floor=.15,stretch=2.6,seed=11)
jet("JW",(WX,-.19,PH-.02),(0,-.68,0),.10,9000,.017,34.55,37.3,WP,life=.44,r0=.140,floor=.42,stretch=2.4,seed=12)
jet("JWs",(WX,-.46,BH),(0,-.05,1.0),1.1,1500,.010,35.0,37.3,WP,life=.45,r0=.24,floor=.02,stretch=1.3,seed=13)
jet("JWo",(WX,-.46,BH+.02),(0,-.35,.35),.75,2600,.011,35.95,37.3,WP,life=.42,r0=.31,floor=.01,stretch=2.0,seed=14)
puddle("P5",(WX,-.55,-.006),.75,36.1,1.0,WP)
# ========== 37.2 America wears it, 39.9 Germany leaves a note ==========
tb=.43
keys(HK["top"],"location",[(37.2,(0,0,.84)),(38.05,(0,0,.80))]); 
for t,z in((38.42,tb),(38.50,tb+.075),(38.60,tb+.10),(38.70,tb+.07),(38.80,tb),(38.87,tb+.025),(38.95,tb)): HK["top"].location=(0,0,z); HK["top"].keyframe_insert("location",frame=fr(t))
HK["top"].location=(0,0,tb); HK["top"].keyframe_insert("location",frame=fr(0)); HK["top"].keyframe_insert("location",frame=fr(37.2)-1)
keys(HK["top"],"rotation_euler",[(0,0),(37.15,0),(37.2,-5),(38.42,0)],idx=2)
for fc in fcurves(HK["top"]):
    for k in fc.keyframe_points:
        if abs(k.co.x-(fr(37.2)-1))<.6: k.interpolation="CONSTANT"
        if fc.data_path=="location" and abs(k.co.x-(1+38.05*FPS))<.6: k.interpolation="QUAD"; k.easing="EASE_IN"
for t,v in((38.40,1),(38.50,.90),(38.66,1.06),(38.80,.96),(38.95,1)): HK["body"].scale=(2-v,2-v,v); HK["body"].keyframe_insert("scale",frame=fr(t))
keys(HK["body"],"rotation_euler",[(37.2,-.5),(37.7,.4),(38.2,0),(39.05,0),(39.3,.35),(39.6,-.2),(39.9,0)],idx=2)
wx,wy,wz=SX,WY-.03,SZ
for t,p,r_ in((39.86,(wx,wy,wz),(0,0,0)),(39.9,(wx+.05,wy-1.9,wz-.55),(-.6,.5,.5)),(40.55,(wx-.12,wy-1.0,wz+.30),(.35,-.35,-.3)),(41.02,(wx,wy,wz),(0,.10,0))):
    SG.location=p; SG.rotation_euler=r_; [SG.keyframe_insert(a,frame=fr(t)) for a in("location","rotation_euler")]
keys(SG,"rotation_euler",[(41.02,.10),(41.14,-.06),(41.26,.03),(41.38,0)],idx=1)
for fc in fcurves(SG):
    for k in fc.keyframe_points:
        if k.co.x<fr(39.9)-.5 and k.co.x>fr(39)and fc.data_path!="scale": k.interpolation="CONSTANT"
keys(SG,"scale",[(28.0,(1,)*3),(28.15,(1.13,)*3),(28.35,(1,)*3),(41.02,(1,)*3),(41.10,(1.12,.9,1.12)),(41.25,(1,)*3)])
stand(F1,39.9,SX-.70,2.45,math.pi*1.0)
keys(F1["root"],"rotation_euler",[(39.9,2.55),(41.1,2.55),(41.45,3.05),(42.4,3.05)],idx=2)
keys(F1["head"],"rotation_euler",[(39.9,(-.05,0,-.35)),(40.5,(.15,0,-.45)),(41.1,(.05,0,-.45)),(41.45,(-.15,0,0)),(42.4,(-.15,0,0))])
keys(F1["shL"],"rotation_euler",[(39.9,(.1,.12,0)),(41.2,(.1,.12,0)),(41.5,(1.0,.15,.75)),(42.4,(1.0,.15,.75))]); keys(F1["elL"],"rotation_euler",[(39.9,(.35,0,0)),(41.2,(.35,0,0)),(41.5,(.62,0,0)),(42.4,(.62,0,0))])
keys(F1["shR"],"rotation_euler",[(39.9,(.1,-.12,0))]); keys(F1["elR"],"rotation_euler",[(39.9,(.35,0,0))])
THB=empty("THB",(0,.005,-.28)); THB.parent=F1["elL"]; parent([box("fs",(0,0,0),(.10,.11,.13),"hoseU",.03,4),cyl("tm",(0,.11,.0),.024,.15,"hoseU",rot=(math.pi/2,0,0),n=20,bev=.008)],THB); visible(THB,[(39.9,42.5)])
# ---------- light ----------
def light(kind,name,loc,tgt,e,col,spans,**k):
    l=bpy.data.lights.new(name,kind); l.energy=e; l.color=col; [setattr(l,a,b) for a,b in k.items()]; o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o); visible(o,spans); return o
light("SUN","sun",(-5,-7,8),(0,0,0),3.6,(1,.88,.70),[(0,50)],angle=.03)
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]; bg.inputs[0].default_value=(.60,.74,1,1); bg.inputs[1].default_value=.62; b2=nt.nodes.new("ShaderNodeBackground"); mx=nt.nodes.new("ShaderNodeMixShader"); lp_=nt.nodes.new("ShaderNodeLightPath")
nt.links.new(lp_.outputs["Is Camera Ray"],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes["World Output"].inputs[0]); b2.inputs[0].default_value=(.36,.62,1,1); b2.inputs[1].default_value=1.15
# ---------- camera ----------
shots([
 (0,    (HX+.12,-.90,.72),(HX+.035,HY0,.605),   (HX+.08,-.83,.70),(HX+.03,HY0,.60)),
 (3.5,  (HX+.30,-.42,.95),(HX,HY0,.62),       (HX+.10,.02,.86),(HX,HY0,.64)),
 (5.6,  (XR+.85,-1.30,1.05),(XR-.22,RY,.36),  (BX+.80,-1.05,.98),(BX+.0,RY,.38)),
 (8.3,  (BX-.75,-1.05,.30),(BX,RY,.45),       (BX-.70,-1.0,.26),(BX,RY-.1,.45)),
 (9.75, (BX-2.25,-3.15,.95),(BX-.0,-1.10,.36), (BX-2.10,-3.25,.80),(BX-.10,-1.38,.33)),
 (12.45,(OX+.50,-2.75,1.25),(GX+.72,-.4,.30), (OX+.32,-2.45,1.12),(GX+.74,-.4,.30)),
 (14.05,(XR+.62,-.95,.80),(XR+.00,RY-.1,.29),   (XR+.45,-.62,.70),(XR-.0,RY-.1,.27)),
 (16.6, (TX+2.45,-.12,2.15),(XR-.6,-.24,.98),  (TX+2.10,-.10,2.05),(XR-.8,-.20,.92)),
 (19.05,(-3.4,-5.4,2.9),(2.2,1.2,1.9),        (-.85,-.75,1.25),(.10,1.35,.12)),
 (20.45,(.95,-1.55,.95),(.02,1.1,-.10),       (.36,-1.00,.10),(.02,1.1,-.56)),
 (23.0, (-.50,-.05,.72),(.06,LY,.10),         (-.38,.02,.66),(.16,LY-.04,.08)),
 (24.8, (-.75,-.85,1.30),(.12,1.95,1.22),     (-.45,-.60,1.35),(.10,1.95,1.25)),
 (26.62,(SX-1.0,.55,1.25),(SX-.42,2.8,.98),    (SX-.35,1.62,1.72),(SX,3,SZ-.03)),
 (30.0, (SX-.20,2.08,1.92),(SX+.0,3,SZ-.03),  (SX-.04,2.24,1.90),(SX+.004,3,SZ-.04)),
 (32.05,(SX-.75,-1.9,1.45),(SX-.42,2.4,.10),      (SX-.42,-.35,-.42),(SX+.02,YC,PZ-.13)),
 (34.6, (PX-.25,-2.55,1.35),(PX-.04,-.1,.72), (PX-.05,-2.35,1.30),(PX-.03,-.1,.72)),
 (37.2, (HX-.35,-.95,.70),(HX,HY0,.56),       (HX-.12,-.72,.66),(HX,HY0,.50)),
 (39.9, (SX-.42,.30,1.66),(SX-.27,3,1.50),    (SX-.36,.50,1.64),(SX-.29,3,1.50)),
],END)
S.render.resolution_x,S.render.resolution_y=720,1280
import time; print("built",time.process_time(),flush=True)
finish(END,{"MANY":(tg,(-.2,0,.68)),"BIG":(HB["root"],(-.1,-.9,.60)),"LOW":(HR["root"],(.17,0,.62)),"MM":(P2,(.16,-.2,.10))},exposure=.05)
