"""myth3d: things for the Hindi mythology channel mythical_Minds (first video lab3d/ep/mm_01_ram_stone, 2026-12-26). After the usual imports:  from myth3d import *
Gods never with simple dot eyes: from behind, as silhouette, as hands, as light.
rock(name,s,seed,name_=True)  stone with a flat, slightly upward face to -y and राम on it; returns (empty, name object)      hand(name,skin,scale)  organic hand (fused metaballs), fingers bend with bend(h,[(t,amount),..]); palm looks to +z, fingers to +y
ram(name), hanuman(name), vanara(name)  dressed figures (front = +y), use pose/walk/limb like figure()      lanka(name,loc)  golden city on an island"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
from nature3d import *
from mathutils import noise,Euler
HF=bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","kit","fonts","NotoSansDevanagari-Black.ttf"))
rng=random.Random(11)
rockmat("mstone",(.50,.45,.38),(.22,.19,.16),None,2.6,.035); rockmat("mplain",(.40,.33,.27),(.16,.13,.11),None,3.0,.035)
m_("sindoor",(.95,.20,.02),.55,Emission_Color=(1,.16,.01,1),Emission_Strength=.25); m_("nameG",(1,.62,.10),.4,Emission_Color=(1,.42,.04,1),Emission_Strength=1.9)
m_("skinR",(.055,.125,.25),.45,Subsurface_Weight=.12); m_("skinH",(.50,.17,.045),.6,Subsurface_Weight=.1); bump(m_("fur",(.17,.075,.028),.9),90,.5,.004); bump(m_("fur2",(.26,.13,.05),.9),90,.5,.004); m_("muz",(.62,.40,.26),.7); m_("muzH",(.60,.25,.10),.6)
fabric_("saffron",(.85,.28,.02)); fabric_("dred",(.55,.03,.02)); fabric_("cream",(.80,.68,.44)); m_("jata",(.030,.016,.010),.65); m_("goldm",(.95,.52,.10),.26,Metallic=1.0); m_("goldc",(1.0,.55,.12),.35,Metallic=.7,Emission_Color=(1,.42,.05,1),Emission_Strength=.12); m_("winl",(1,.7,.3),.5,Emission_Color=(1,.55,.15,1),Emission_Strength=4)
M["bowm"]=wood("bowm",(.30,.12,.04),(.16,.06,.02),2)
def textmesh(txt,size,m,depth=.012,offset=0.0):
    cu=bpy.data.curves.new("tx","FONT"); cu.body=txt; cu.font=HF; cu.size=size; cu.align_x="CENTER"; cu.align_y="CENTER"; cu.extrude=depth/2; cu.offset=offset; cu.bevel_depth=.002; o=bpy.data.objects.new("tx",cu); C.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(M[m]); return me
_R={}
LEAN=math.radians(32)
def rockmesh(seed,m,flat=True):
    if (seed,m) in _R: return _R[seed,m]
    q=random.Random(seed); off=Vector((q.uniform(0,50),q.uniform(0,50),q.uniform(0,50))); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); n0=Vector((0,-math.cos(LEAN),math.sin(LEAN)))
    for v in bm.verts:
        p=v.co.copy(); d=.30*noise.noise(p*1.1+off)+.13*noise.noise(p*2.6+off)+.045*noise.noise(p*6+off); p=p*(1+d); p=Vector((p.x*1.08,p.y*.86,p.z*.62))
        if flat:
            h=p.dot(n0)-.50
            if h>0: p-=n0*h*.94
        v.co=p
    me=bpy.data.meshes.new("rk"); bm.to_mesh(me); bm.free(); me.materials.append(M[m]); [setattr(f,"use_smooth",True) for f in me.polygons]; _R[seed,m]=me; return me
def rock(name,s=1.0,seed=1,name_=True,m=None,txt="राम"):
    e=empty(name); o=bpy.data.objects.new(name+"r",rockmesh(seed,m or("mstone" if name_ else "mplain"),name_)); C.objects.link(o); o.parent=e; nm=None
    if name_:
        if "tx" not in _R: _R["tx"]=textmesh(txt,.95,"sindoor",.05,.012); _R["txg"]=textmesh(txt,.95,"nameG",.055,.016)
        nm=bpy.data.objects.new(name+"n",_R["tx"]); C.objects.link(nm); nm.parent=e; n0=Vector((0,-math.cos(LEAN),math.sin(LEAN))); nm.location=n0*.535+Vector((0,0,-.02)); nm.rotation_euler=(math.pi/2-LEAN,0,0)
    e.scale=(s,)*3; return e,nm
def glowname(e,nm,spans):
    g=bpy.data.objects.new("ng",_R["txg"]); C.objects.link(g); g.parent=e; g.location=nm.location; g.rotation_euler=nm.rotation_euler; visible(g,spans); return g
# ---------- hand ----------
def hand(name,skin="skinR",s=1.0,left=False,bangle=True):
    """palm to +z, fingers to +y, thumb to -x (right hand). h["root"], h["f0".."f4"] = lists of joints"""
    e=empty(name); h={"root":e,"all":[]}; k=-1 if left else 1
    def mb(par,els):
        d=bpy.data.metaballs.new(name+"MB"); d.resolution=.0045; d.render_resolution=.0035; d.threshold=.35; o=bpy.data.objects.new(name+"MB",d); C.objects.link(o); d.materials.append(M[skin]); o.parent=par; h["all"].append(o)
        for (x,y,z),r,sz in els:
            q=d.elements.new(); q.co=(x*k,y,z); q.radius=r*1.55; q.stiffness=2.2
            if sz: q.type="ELLIPSOID"; q.size_x,q.size_y,q.size_z=sz
        return o
    P=[((x,y,0),r,None) for x,y,r in((-.026,.0,.019),(-.009,.0,.018),(.010,.0,.018),(.026,-.004,.017),(-.026,.025,.018),(-.009,.028,.0175),(.010,.027,.017),(.027,.020,.0155),(-.024,.048,.0155),(-.008,.052,.0155),(.010,.050,.015),(.026,.042,.0135),(-.018,-.025,.019),(.004,-.028,.019),(.020,-.026,.017),(-.004,-.050,.0185),(.008,-.052,.018),(-.034,-.008,.017))]
    P+=[((0,-.075,0),.0195,None),((-.008,-.072,0),.0185,None),((.009,-.072,0),.0185,None),((0,-.10,0),.022,None),((0,-.13,0),.0245,None),((0,-.16,0),.027,None),((0,-.19,0),.030,None),((0,-.22,0),.032,None),((0,-.25,0),.034,None)]
    mb(e,P)
    for i,(x,y,L,r,spread) in enumerate(((-.040,.006,(.036,.030,.024),.0135,.75),(-.027,.060,(.040,.026,.020),.0112,.10),(-.008,.065,(.045,.030,.021),.0115,.02),(.0105,.062,(.041,.028,.020),.0110,-.06),(.027,.053,(.032,.021,.018),.0098,-.16))):
        J=[]; par=e; pos=(x*k,y,0)
        for j,l in enumerate(L):
            q=empty(f"{name}j{i}{j}",pos); q.parent=par
            if j==0: q.rotation_euler=(0,(-.55*k if i==0 else 0),spread*k)
            rr=r*(1-.09*j); n=max(3,int(l/.007)); mb(q,[((0,l*a/n,0),rr*(1-.05*a/n),None) for a in range(n+1)]); J.append(q); par=q; pos=(0,l,0)
        tip=ball("nail",(0,L[2]*.80,-r*.62),r*.62,"nailm",(.85,1.15,.35),14); tip.parent=J[2]; h["f%d"%i]=J; h["all"].append(tip)
    if bangle: b=[lathe("bg",[(.0345,-.012),(.040,-.010),(.042,0),(.040,.010),(.0345,.012)],"goldm",(0,-.098,0),rot=(math.pi/2,0,0)),lathe("bg",[(.034,-.004),(.039,0),(.034,.004)],"goldm",(0,-.125,0),rot=(math.pi/2,0,0))]; parent(b,e); h["all"]+=b
    fa=lathe("arm",[(.031,.0),(.0345,-.06),(.0375,-.16),(.043,-.30),(.047,-.42),(.044,-.50),(.052,-.60),(.062,-.75),(.068,-.90),(.072,-1.2),(.07,-1.7)],skin,(0,-.205,0),n=40,rot=(-math.pi/2,0,0)); fa.parent=e; h["all"].append(fa)   # the rest of the arm, so that no stump is seen
    e.scale=(s,)*3; return h
m_("nailm",(.45,.42,.50),.3)
def bend(h,L,thumb=1.0,each=(1,1,1,1)):
    """L=[(second, 0 = flat .. 1 = fist)]"""
    for i in range(5):
        J=h["f%d"%i]
        for j,q in enumerate(J):
            a0=tuple(q.rotation_euler); mx=((.55,.55,.5) if i==0 else (1.25,1.45,.95))[j]*(thumb if i==0 else each[i-1])
            keys(q,"rotation_euler",[(t,(a*mx+.06,a0[1],a0[2])) for t,a in L])
def showhand(h,spans): [visible(o,spans) for o in h["all"]]
# ---------- figures ----------
def limb(g,k,L): keys(g[k],"rotation_euler",L)
def put(g,t,x,y,z,rz,rx=0,ry=0):
    r=g["root"]; r.location=(x,y,z); r.rotation_euler=(rx,ry,rz); [r.keyframe_insert(p,frame=fr(t)) for p in("location","rotation_euler")]
def reskin(e,skin):
    for o in kids(e):
        if o.type=="MESH" and o.data.materials and o.data.materials[0]==M["skin"]: o.data.materials[0]=M[skin]
def _body(name,skin,cloth,wide=1.0,long=True):
    g=figure(name,skin,cloth,"none_",shoe=skin); e=g["root"]; reskin(e,skin)
    P=[lathe("wb",[(.168,.86),(.182,.90),(.186,.97),(.176,1.00)],cloth,sy=.72),lathe("sash",[(.180,.955),(.190,.965),(.190,1.0),(.180,1.01)],"goldm" if wide>1 else "dred",sy=.72)]
    P+=[lathe("skirt",[(.215,.56),(.222,.565),(.212,.70),(.196,.84),(.184,.95)],cloth,sy=.80,n=44)]
    P+=[box("pl",(0,.165,.62),(.10,.035,.62),cloth,.015,3)]
    if wide>1: P+=[lathe("ch",[(.17,1.08),(.225,1.20),(.235,1.31),(.20,1.40),(.10,1.46)],skin,sy=.70)]
    parent(P,e)
    for k in("L","R"):
        q=[lathe("dh",[(.085,-.36),(.128,-.33),(.120,-.18),(.108,.0),(.09,.04)],cloth,n=28)]; parent(q,g["hip"+k]); parent([lathe("dh2",[(.075,-.20 if long else -.06),(.112,-.19 if long else -.05),(.118,-.04),(.095,.03)],cloth,n=28)],g["kn"+k])
        parent([lathe("al",[(.066,-.155),(.073,-.15),(.073,-.125),(.066,-.12)],"goldm",n=28)],g["sh"+k]); parent([lathe("wr",[(.049,-.225),(.056,-.22),(.056,-.195),(.050,-.19)],"goldm",n=28)],g["el"+k])
    return g
def ram(name="RAM"):
    g=_body(name,"skinR","saffron"); e=g["root"]; hp=[ball("hr",(0,-.022,.125),.119,"jata",(1,1.02,1.10)),ball("bun",(0,-.03,.275),.066,"jata",(1,1,1.15)),lathe("br",[(.050,.225),(.057,.232),(.050,.24)],"goldm",(0,-.03,0),n=24),lathe("bead",[(.118,.150),(.1225,.158),(.118,.166)],"goldm",sy=1.03,n=40)]
    hp+=[curve("lk",crom([(x,-.10,.10),(x*1.25,-.135,-.02),(x*1.35,-.125,-.14),(x*1.1,-.13,-.24-.03*abs(x)*10)]),.021,"jata") for x in(-.075,-.045,-.015,.015,.045,.075)]; hp+=[ball("er",(s*.103,.0,.10),.021,"skinR",(.5,1,1.3),12) for s in(-1,1)]+[ball("ert",(s*.112,.0,.068),.012,"goldm",seg=10) for s in(-1,1)]; parent(hp,g["head"])
    # quiver with arrows on the back, strap, bow over the left shoulder, garland, shawl
    qv=empty(name+"q",(.05,-.155,1.18)); qv.rotation_euler=(.10,-.32,0); parent([lathe("qv",[(.040,-.26),(.052,-.24),(.060,.18),(.066,.20),(.062,.215)],"dred"),lathe("qg",[(.061,.10),(.067,.11),(.067,.14),(.062,.15)],"goldm")]+[cyl("ar",(a*.022,b*.022,.25),.0045,.22,"cream",n=8,bev=0) for a,b in((-1,0),(1,.4),(0,-1),(.3,1),(-.6,.8))]+[box("fe",(a*.022,b*.022,.335),(.022,.003,.07),"dred",0,rot=(0,0,a)) for a,b in((-1,0),(1,.4),(0,-1),(.3,1),(-.6,.8))],qv)
    bw=empty(name+"b",(-.19,-.13,1.16)); bw.rotation_euler=(.06,.30,.25); parent([curve("bo",crom([(0,-.03,-.78),(.0,-.10,-.66),(0,-.03,-.42),(0,.055,-.15),(0,.03,0),(0,.055,.15),(0,-.03,.42),(0,-.10,.66),(0,-.03,.78)]),.015,"bowm"),curve("st",[(0,-.05,-.75),(0,-.05,.75)],.0025,"cream"),lathe("bg1",[(.017,-.07),(.021,-.05),(.021,.05),(.017,.07)],"goldm",(0,.035,0),n=16)],bw)
    parent([qv,bw,curve("sp",crom([(-.17,.03,1.40),(-.05,.145,1.24),(.12,.135,1.05),(.175,.0,1.0),(.12,-.13,1.06),(-.05,-.15,1.24),(-.17,-.02,1.40)]),.011,"dred")],e)
    n=16; v=[];f=[]
    for j in range(n+1):
        for i in range(7): u=i/6;w=j/n; v.append((.17+.06*u+.05*w+.05*math.sin(w*5+u)*w,-.09-.10*w-.04*math.sin(u*6+w*4)*(.3+w)-.10*w*u,1.42-.78*w))
    f=[(j*7+i,j*7+i+1,(j+1)*7+i+1,(j+1)*7+i) for j in range(n) for i in range(6)]; me=bpy.data.meshes.new("shw"); me.from_pydata(v,[],f); sh=link(bpy.data.objects.new("shw",me),"saffron"); smooth(sh); so=sh.modifiers.new("s","SOLIDIFY"); so.thickness=.008; sh.parent=e; g["shawl"]=sh; g["bow"]=bw; return g
def tail(pts,r,m,name="TL"): return curve(name,crom(pts,8),r,m)
def hanuman(name="HAN"):
    g=_body(name,"skinH","dred",1.2,False); e=g["root"]
    hp=[ball("hd",(0,-.01,.12),.112,"skinH",(1,1,1.05)),ball("mz",(0,.085,.065),.062,"muzH",(1.05,1,.85)),lathe("cr",[(.116,.165),(.128,.170),(.124,.200),(.112,.215),(.100,.235),(.085,.30),(.050,.345),(.018,.375),(.004,.42)],"goldm",sy=1.02,n=40)]+[ball("er",(s*.118,-.005,.10),.034,"skinH",(.45,.9,1.2),14) for s in(-1,1)]+[lathe("ek",[(.012,-.02),(.020,-.01),(.012,0)],"goldm",(s*.124,0,.055),n=14) for s in(-1,1)]; parent(hp,g["head"])
    for k in("L","R"): parent([ball("dl",(0,0,-.01),.092,"skinH",(1,1,1.05)),lathe("bc",[(.055,-.24),(.082,-.16),(.080,-.08),(.066,0)],"skinH",n=28)],g["sh"+k]); parent([lathe("fo",[(.048,-.22),(.066,-.10),(.064,-.02),(.05,.02)],"skinH",n=28)],g["el"+k])
    tl=tail([(0,-.10,.92),(0,-.30,.80),(0,-.52,.86),(0,-.66,1.10),(0,-.66,1.42),(0,-.54,1.70),(0,-.36,1.86),(0,-.22,1.80),(0,-.22,1.66),(0,-.30,1.62)],.030,"skinH",name+"T"); tl.parent=e; g["tail"]=tl
    gd=empty(name+"G",(0,0,-.29)); parent([cyl("gh",(0,0,.10),.020,1.0,"goldm",n=20),lathe("gd",[(.03,.55),(.075,.575),(.135,.64),(.158,.72),(.150,.80),(.105,.88),(.05,.92),(.03,.955),(.012,.985)],"goldm",n=36),lathe("gr",[(.142,.655),(.166,.72),(.142,.785)],"goldc",n=36),ball("gp",(0,0,-.41),.034,"goldm",seg=16)],gd); gd.parent=g["elR"]; g["gada"]=gd
    parent([lathe("nk",[(.085,1.42),(.115,1.41),(.120,1.395),(.09,1.39)],"goldm",sy=.8,n=40)],e); e.scale=(1.05,)*3; return g
def vanara(name,m="fur",s=.86,eyes_=True):
    g=figure(name,m,m,"none_",shoe=m); e=g["root"]; reskin(e,m); mz="muz"
    hp=[ball("hd",(0,-.01,.12),.116,m,(1,1,1.02)),ball("fc",(0,.052,.112),.082,mz,(1,.75,1.02)),ball("mz",(0,.095,.068),.050,mz,(1.1,1,.82)),ball("nz",(0,.142,.082),.013,"ink",(1.4,.8,.8),10)]+[ball("er",(q*.125,-.005,.125),.038,mz if q>9 else m,(.4,.9,1.1),14) for q in(-1,1)]
    if eyes_: hp+=[ball("ey",(q*.034,.112,.128),.0145,"signw",(.9,.6,1.1),12) for q in(-1,1)]+[ball("ep",(q*.034,.1205,.128),.0085,"ink",(1,.6,1.1),10) for q in(-1,1)]
    parent(hp,g["head"]); parent([lathe("lc",[(.16,.80),(.200,.70),(.196,.72),(.190,.90),(.180,.97)],"saffron" if m=="fur" else "dred",sy=.72,n=36)]+[tail([(0,-.10,.88),(.03,-.26,.70),(.02,-.44,.66),(-.03,-.58,.82),(-.02,-.60,1.05),(0,-.50,1.16)],.022,m)],e); e.scale=(s,)*3; return g
# ---------- Lanka ----------
def lanka(name,x,y,s=1.0):
    e=empty(name,(x,y,0)); q=random.Random(5); P=[]
    P.append(terrain(name+"i",0,0,150,60,150,lambda a,b,N:-3+max(0,1-(a/68)**2-(b/26)**2)**.55*(14+3*N.noise((a*.08,b*.08,1)))+1.6*N.noise((a*.25,b*.25,2)),"isle"))
    def tower(x,y,z,r,h,dome=True):
        P.append(lathe("tw",[(r*1.12,0),(r*1.12,h*.05),(r,h*.07),(r*.95,h*.80),(r*1.15,h*.82),(r*1.15,h*.87),(r*.9,h*.88)],"goldc",(x,y,z),n=16)); 
        P.append(lathe("dm",[(r*.95,0),(r*1.10,h*.05),(r*1.05,h*.12),(r*.75,h*.20),(r*.30,h*.27),(r*.08,h*.33),(r*.02,h*.44)],"goldc",(x,y,z+h*.88),n=16))
        for a in range(6):
            for k in range(2): t=a*1.047+.3; P.append(box("wl",(x+r*.97*math.cos(t),y+r*.97*math.sin(t),z+h*(.35+.25*k)),(r*.22,r*.22,h*.09),"winl",0))
    for a,b,z,r,h in((0,0,10,5.2,24),(-9,-3,9.5,3.6,17),(9.5,-2,9.5,3.8,18),(-19,-2,8.5,3.0,13),(20,-3,8.4,3.1,14),(-29,1,7,2.5,11),(30,0,7,2.6,11),(-4.5,-9,8.2,2.2,10),(5.5,-10,8,2.2,10),(-14,-9,7.4,2.0,8),(15,-9.5,7.2,2.0,8.5),(39,1,5,2.0,8),(-39,0,5,2.0,8)): tower(a,b,z,r,h)
    for i in range(26): a=-44+i*3.5; b=-14-2.2*math.cos(a*.06); P.append(box("wa",(a,b,5.4-abs(a)*.045),(3.6,1.4,6),"goldc",.1)); P.append(box("wb",(a,b,8.8-abs(a)*.045),(1.6,1.5,1.2),"goldc",.05))
    parent(P,e); e.scale=(s,)*3; return e
# ========== from mm_02_tulsi_leaf (2026-12-28): Krishna, ladies in a sari, Narada, peacock feather, tulsi, golden things, balance, Dwarka ==========
# krishna(name,sit=True)  from behind: crown with peacock feather, curls, yellow cloth, flute at the waist; sit=True sits cross-legged, root = the seat      lady(name,sari,border,blouse,plait,jewels)  front +y, glide(g,...) lets her walk
# narada(name)  veena, khartal, topknot      feather(h) tulsi_leaf(L) tulsi(name,h)  gold_piece(kind) -> mesh, kinds in GOLD_KINDS      chainmesh(L)  dwarka(name,x,y,s)  diya(loc,s) -> empty with a flame
fabric_("pita",(.93,.50,.02)); fabric_("sariR",(.62,.02,.10)); fabric_("sariM",(.40,.02,.22)); fabric_("sariC",(.86,.74,.52)); fabric_("bordR",(.70,.05,.03)); fabric_("blouseG",(.02,.22,.13)); m_("skinF",(.56,.31,.18),.5,Subsurface_Weight=.1); m_("skinN",(.60,.36,.22),.5,Subsurface_Weight=.1)
m_("goldp",(1.0,.60,.13),.24,Metallic=1.0,Emission_Color=(1,.45,.06,1),Emission_Strength=.06); m_("petal",(.92,.90,.84),.6); m_("marig",(1.0,.36,.01),.7); m_("pf1",(.10,.36,.07),.45,Metallic=.3); m_("pf2",(.50,.24,.03),.4,Metallic=.5); m_("pf3",(.0,.42,.46),.3,Metallic=.3,Emission_Color=(0,.4,.45,1),Emission_Strength=.25); m_("pf4",(.01,.02,.22),.3)
m_("tul",(.10,.42,.05),.5,Subsurface_Weight=.15); m_("tulv",(.32,.62,.18),.6); bump(m_("dstone",(.80,.66,.46),.85),30,.2); bump(m_("dstone2",(.66,.49,.32),.85),30,.2); m_("flameD",(1,.6,.15),.5,Emission_Color=(1,.42,.07,1),Emission_Strength=6); m_("clay",(.48,.19,.08),.8); m_("bronze",(.62,.33,.11),.32,Metallic=.9)
def drop_(o):
    for k in reversed(kids(o)): bpy.data.objects.remove(k)
def strip_mesh(name,rows,m,th=.006):
    """cloth from rows of points"""
    n=len(rows[0]); v=[tuple(p) for r in rows for p in r]; f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(rows)-1) for i in range(n-1)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),m); smooth(o)
    if th: s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th
    return o
def feather(h=.30):
    """peacock feather, stands on its origin, flat side to y"""
    e=empty("pfe"); P=[curve("st",crom([(0,0,0),(.004,0,h*.35),(0,0,h*.75)]),.0035,"cream")]; q=random.Random(5); v=[];f=[]
    for i in range(120):
        t=.18+.82*i/119; s=1 if i%2 else -1; b=Vector((0,0,h*(.12+.62*t))); a=s*(1.25-1.15*t**2.2); L_=h*(.16+.14*math.sin(min(1,t*1.25)*math.pi*.62)); d=Vector((math.sin(a),0,math.cos(a))); w=Vector((d.z,0,-d.x))*.0052; c=b+d*L_; k=len(v); y=q.uniform(-.004,.004); v+=[tuple(b-w),tuple(b+w),(c.x,y,c.z)]; f.append((k,k+1,k+2) if s>0 else (k+1,k,k+2))
    P.append(mesh_("fr",v,f,"pf1")); z=h*.78
    for r,sz,m,y in((.098,1.18,"pf1",.004),(.080,1.15,"pf2",.008),(.056,1.12,"pf3",.012),(.032,1.0,"pf4",.016)):
        for s in(-1,1): o=ball("e",(0,s*y,z-(.0 if m!="pf4" else .012)*h/.3),r*h/.3*.62,m,(1,.10,sz),24); P.append(o)
    parent(P,e); return e
def krishna(name="KR",sit=True):
    g=_body(name,"skinR","pita"); e=g["root"]
    for o in list(kids(e)):
        if o.name.split(".")[0] in("sash",): o.data.materials[0]=M["dred"]
    hp=[ball("hr",(0,-.022,.125),.121,"jata",(1.02,1.02,1.08))]+[ball("cu",(.115*math.sin(a)*1.0,-.115*math.cos(a)*.95-.012,-.02-.075*j+.01*math.cos(5*a)),.040-.003*j,"jata",(1,1,1.15),12) for j in range(3) for a in[(-1.15+i*.46+.2*(j%2)) for i in range(6)]]
    hp+=[lathe("cr",[(.116,.135),(.128,.142),(.128,.165),(.118,.172),(.122,.20),(.110,.245),(.082,.285),(.045,.315),(.020,.335),(.026,.352),(.004,.375)],"goldm",sy=1.03,n=40)]+[ball("gm",(.129*math.sin(a),-.129*math.cos(a)*1.02,.153),.011,"dred" if i%2 else "tG",seg=10) for i,a in enumerate([k*math.pi/7 for k in range(14)])]
    hp+=[ball("er",(s*.105,.0,.10),.021,"skinR",(.5,1,1.3),12) for s in(-1,1)]+[lathe("ek",[(.010,-.024),(.022,-.012),(.012,0)],"goldm",(s*.114,0,.075),n=14) for s in(-1,1)]
    pf=feather(.36); pf.location=(.045,-.06,.20); pf.rotation_euler=(.10,.34,0); hp.append(pf); g["feather"]=pf; parent(hp,g["head"])
    # garland of flowers, shawl over both arms, flute at the waist
    P=[]
    for i in range(34):
        a=2*math.pi*i/34; x=.155*math.sin(a); y=-.135*math.cos(a)-.005; z=1.43-.17*(1+math.cos(a))/2 if math.cos(a)>0 else 1.345-.40*(-math.cos(a))**1.2; P.append(ball("gl",(x,y*(1.05 if math.cos(a)>0 else 1.18),z),.026,"petal" if i%3 else "marig",seg=10))
    fl=empty("flu",(.02,-.172,1.02)); fl.rotation_euler=(0,1.12,0); parent([cyl("fl",(0,0,0),.0145,.60,"bowm",n=20)]+[lathe("fb",[(.0150,-.02),(.0185,-.015),(.0185,.015),(.0150,.02)],"goldm",(0,0,z),n=18) for z in(-.27,-.10,.12,.27)]+[ball("ts",(0,.0,-.32-.03*k),.014,"dred",seg=8) for k in range(3)],fl); P.append(fl)
    R_=[]
    for j in range(15):
        w=j/14; R_.append([(-.20+.40*(i/12),-.150-.025*math.sin(i*1.7+w*3)*(.4+w)-.05*math.sin(w*math.pi)*.6,1.33-.30*math.sin(math.pi*i/12)*(.35+.65*w)*1.0-.02*w) for i in range(13)])
    P.append(strip_mesh("shw",R_,"sariR",.007)); parent(P,e)
    if sit:
        for k in("L","R"): drop_(g["hip"+k]); del g["hip"+k],g["kn"+k]
        for o in list(kids(e)):
            if o.name.split(".")[0] in("skirt","pl"): bpy.data.objects.remove(o)
        Q=[ball("bt",(0,-.01,.855),.215,"pita",(1.08,.92,.60),32)]
        for s in(-1,1):
            v=[];f=[]; tube(v,f,crom([(s*.08,.0,.86),(s*.26,.10,.875),(s*.44,.23,.865)],8),.105,20,.090); Q.append(mesh_("th",v,f,"pita")); Q.append(ball("kn",(s*.44,.23,.865),.092,"pita")); v=[];f=[]; tube(v,f,crom([(s*.44,.23,.865),(s*.22,.36,.83),(-s*.04,.40+.02*s,.82)],8),.085,18,.055); Q.append(mesh_("sh",v,f,"pita")); Q.append(ball("ft",(-s*.12,.41,.80),.05,"skinR",(1.7,.9,.7)))
        parent(Q,e)
        inner=empty(name+"S"); 
        for o in list(e.children): o.parent=inner
        inner.parent=e; inner.location=(0,0,-.735)
        for k,s in(("L",-1),("R",1)): g["sh"+k].rotation_euler=(.50,-s*.30,0); g["el"+k].rotation_euler=(.62,0,0)
    return g
def lady(name,sari="sariR",border="goldp",blouse="blouseG",veil=False,jewels=True,skin="skinF"):
    g=figure(name,blouse,skin,"none_",shoe=skin); e=g["root"]; reskin(e,skin)
    for k in("L","R"): drop_(g["hip"+k]); del g["hip"+k],g["kn"+k]
    for o in list(e.children):
        if o.name.split(".")[0] in("to","co"): bpy.data.objects.remove(o)
    P=[lathe("to",[(.150,.86),(.142,.95),(.132,1.02),(.136,1.10),(.158,1.21),(.166,1.30),(.150,1.38),(.105,1.44),(.058,1.475),(.050,1.54)],blouse,sy=.70)]; P[0].data.materials.append(M[skin])
    for p in P[0].data.polygons:
        if p.center.z>1.43 or 1.00<p.center.z<1.09: p.material_index=1
    sk=empty(name+"SK",(0,0,.98)); g["skirt"]=sk; n=112; rows=[]
    def rr(z,a): u=1-z/.98; r=.142+.075*math.sin(min(1,u*3.4)*math.pi/2)+.10*u**1.5; return r+.020*u*math.sin(15*a+1.3*math.sin(2*a))+.008*u*math.sin(31*a)
    for z in[.98-.96*k/22 for k in range(23)]: rows.append([(rr(z,a)*math.cos(a),.84*rr(z,a)*math.sin(a),z-.98) for a in[2*math.pi*i/n for i in range(n+1)]])
    hem=[[((rr(z,a)+.011)*math.cos(a),.84*(rr(z,a)+.013)*math.sin(a),z-.98) for a in[2*math.pi*i/n for i in range(n+1)]] for z in(.018,.05,.085)]; he2=[[((rr(z,a)+.009)*math.cos(a),.84*(rr(z,a)+.011)*math.sin(a),z-.98) for a in[2*math.pi*i/n for i in range(n+1)]] for z in(.115,.130)]
    parent([strip_mesh("sk",rows,sari,.006),strip_mesh("hm",hem,border,.004),strip_mesh("hm2",he2,border,.004)],sk); P.append(sk)
    # pallu: over the left shoulder and down the back, with a border
    def pal(u0,u1,dy):
        R_=[]
        for j in range(26):
            w=j/25; c=Vector(crom([(-.115,.10,1.36),(-.125,.0,1.455),(-.105,-.115,1.36),(-.07,-.175,1.10),(-.055,-.235,.80),(-.05,-.275,.46)],5)[j]); hw=.075+.13*w; R_.append([(c.x+hw*(-1+2*u),c.y-dy-.016*math.sin(u*13+w*2)*(.3+w)+.05*(2*u-1)**2*(1 if w>.25 else 0),c.z-.012*math.sin(u*9)) for u in[u0+(u1-u0)*i/16 for i in range(17)]])
        return R_
    pl=strip_mesh("pal",pal(0,1,.004),sari,.006); P+=[pl]+[strip_mesh("pb",pal(a,b,.010),border,.004) for a,b in((0,.09),(.91,1))]
    P.append(strip_mesh("dia",[[(1.06*r*math.cos(a),1.06*.70*r*math.sin(a),z+.20*math.cos(a+math.pi)*(1 if q_ else 1)) for a in[2*math.pi*i/48 for i in range(49)]] for r,z,q_ in((.150,1.06,0),(.166,1.16,1),(.170,1.24,1))],sari,.005))
    hp=[ball("hr",(0,-.020,.125),.119,"jata",(1,1.02,1.08)),ball("bun",(0,-.135,.075),.070,"jata",(1.1,.9,1.0))]
    if jewels:
        hp+=[ball("gj",(.080*math.cos(a),-.137-.012*math.sin(a*2),.075+.074*math.sin(a)),.0185,"petal" if i%4 else "marig",seg=8) for i,a in enumerate([2*math.pi*i/16 for i in range(16)])]+[lathe("tk",[(.108,.185),(.117,.190),(.113,.210),(.090,.245),(.080,.243)],"goldm",sy=1.05,n=40),ball("tk2",(0,-.02,.255),.03,"goldm")]
    hp+=[lathe("ek",[(.006,-.05),(.026,-.035),(.028,-.02),(.008,.0)],"goldm",(s*.108,.0,.075),n=16) for s in(-1,1)]
    if veil:   # a long plait with a few flowers (no hood: a pale hood from behind looks wrong)
        hp+=[ball("br",(.012*math.sin(i*1.9),-.165-.050*math.sin(min(1,i/5)*1.57)-.004*i,.02-.052*i),.043-.0016*i,"jata",(1.05,.85,.95),12) for i in range(13)]+[ball("bt",(0,-.262,-.66),.020,"marig",seg=10)]+[ball("gj",(.062*math.cos(a),-.150,.070+.060*math.sin(a)),.016,"petal",seg=8) for a in[math.pi*(1.05+.9*i/8) for i in range(9)]]
    parent(hp,g["head"])
    for k,s in(("L",-1),("R",1)):
        g["sh"+k].location=(s*.175,0,1.355); g["sh"+k].scale=(.86,.86,.94)
        parent([lathe("sl",[(.074,-.13),(.078,-.10),(.078,-.02),(.060,.045)],blouse,n=28)],g["sh"+k])
        parent([lathe("bg",[(.0465,z-.007),(.053,z-.005),(.053,z+.005),(.0465,z+.007)],"goldm" if (i%2==0 or not jewels) else "dred",n=26) for i,z in enumerate([-.215+.022*i for i in range(6 if jewels else 2)])],g["el"+k])
    if jewels: P+=[lathe("wb",[(.150,.955),(.162,.965),(.162,1.0),(.150,1.01)],"goldm",sy=.78,n=48),lathe("nk",[(.085,1.425),(.118,1.41),(.124,1.395),(.098,1.385)],"goldm",sy=.76,n=40)]
    else: P+=[lathe("nk",[(.075,1.44),(.088,1.435),(.075,1.425)],"goldm",sy=.76,n=40)]
    parent(P,e); return g
def glide(g,t0,t1,a,b,z=0,step=None,vol=.5,seen=None,stop=True,face=None):
    """a lady walks from a to b: skirt and arms swing, no legs are seen"""
    r=g["root"]; L_=math.dist(a,b); rz=face if face is not None else math.atan2(b[1]-a[1],b[0]-a[0])-math.pi/2; last=None
    for f in range(fr(t0),fr(t1)+1):
        u=(f-fr(t0))/(fr(t1)-fr(t0)); s=u+(u-u*u)*.35 if stop else u; amp=min(1,(1-u)*4) if stop else 1; ph=s*L_/1.15*2*math.pi; r.location=(a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s,z+.012*abs(math.sin(ph))*amp); r.rotation_euler=(0,.018*math.sin(ph)*amp,rz); g["skirt"].rotation_euler=(.05*math.sin(2*ph)*amp,.045*math.sin(ph)*amp,.10*math.sin(ph)*amp)
        for k,o in(("L",0),("R",math.pi)): g["sh"+k].rotation_euler[0]=-.24*math.sin(ph+o)*amp+.05; g["el"+k].rotation_euler[0]=.32; [g[q+k].keyframe_insert("rotation_euler",frame=f) for q in("sh","el")]
        [o.keyframe_insert(p,frame=f) for o,p in((r,"location"),(r,"rotation_euler"),(g["skirt"],"rotation_euler"))]; q=math.floor(ph/math.pi+.3); t=(f-1)/FPS
        if step and last is not None and q!=last and(not seen or seen[0]<=t<seen[1]): snd(step,t,vol)
        last=q
def narada(name="NAR"):
    g=_body(name,"skinN","saffron"); e=g["root"]
    hp=[ball("hr",(0,-.020,.125),.119,"jata",(1,1.02,1.08)),ball("tk",(0,-.02,.262),.045,"jata",(1,1,1.2)),ball("tk2",(.0,-.02,.33),.028,"jata",(.8,.8,1.6))]+[ball("bd",(.058*math.cos(a),-.02+.058*math.sin(a),.235),.013,"marig",seg=8) for a in[i*math.pi/7 for i in range(14)]]+[lathe("ek",[(.008,-.02),(.018,-.01),(.008,0)],"goldm",(s*.110,0,.075),n=14) for s in(-1,1)]
    hp+=[curve("lk",crom([(x,-.09,.08),(x*1.25,-.13,-.02),(x*1.3,-.12,-.13)]),.022,"jata") for x in(-.075,-.045,-.015,.015,.045,.075)]; parent(hp,g["head"])
    R_=[[(-.19+.10*u+.38*w*(1-.2*u),-.128-.05*math.sin(w*math.pi)-.012*math.sin(u*9),1.43-.42*w-.16*u*(1-w)-.10*u) for u in[i/8 for i in range(9)]] for w in[j/16 for j in range(17)]]; parent([strip_mesh("shw",R_,"marig",.007)]+[ball("ml",(.125*math.sin(a),.125*math.cos(a)*.9+.03,1.40-.22*(1+math.cos(a))/2),.015,"bowm",seg=8) for a in[i*math.pi/14 for i in range(28)]],e)
    # veena: long neck, two gourds, leans on the left shoulder
    v=empty(name+"V",(-.235,.10,1.22)); parent([cyl("nk",(0,0,0),.024,1.25,"bowm",n=20),lathe("go",[(.02,-.13),(.09,-.12),(.142,-.06),(.150,.0),(.125,.07),(.07,.11),(.03,.12)],"clay",(0,.10,-.46)),lathe("go2",[(.02,-.10),(.07,-.09),(.112,-.045),(.118,.0),(.10,.055),(.05,.09),(.02,.095)],"clay",(0,.09,.40)),lathe("hd",[(.024,.58),(.036,.60),(.036,.66),(.018,.70),(.022,.72),(.004,.75)],"goldm",n=20)]+[cyl("br",(0,-.028,z),.004,.06,"goldm",n=8,rot=(0,math.pi/2,0),bev=0) for z in[-.35+.075*k for k in range(11)]]+[curve("s",[(x,-.036,-.55),(x,-.036,.56)],.0016,"cream") for x in(-.012,0,.012)],v); v.rotation_euler=(.10,-.42,0); v.parent=e; g["veena"]=v
    kh=empty(name+"K",(0,.03,-.33)); parent([box("k1",(0,.035,0),(.045,.018,.19),"bowm",.006),box("k2",(0,-.005,0),(.045,.018,.19),"bowm",.006)]+[lathe("cy",[(.004,-.003),(.022,-.002),(.022,.002),(.004,.003)],"goldm",(s*.028,.015,z),n=16,rot=(0,math.pi/2,0)) for s in(-1,1) for z in(-.05,.05)],kh); kh.parent=g["elR"]; g["khartal"]=kh; return g
GOLD_KINDS=("coin","pot","crown","cup","bangle","bar","neck")
_G={}
def gold_piece(kind):
    if kind in _G: return _G[kind]
    r=empty("gp"); L_=lambda p,n=24,m="goldp":lathe("g",p,m,n=n)
    if kind=="coin": P=[L_([(.001,-.0060),(.046,-.0060),(.052,-.0045),(.052,.0045),(.046,.0070),(.043,.0045),(.018,.0045),(.016,.0065),(.001,.0068)],22)]
    elif kind=="pot": P=[L_([(.05,-.13),(.062,-.12),(.115,-.075),(.138,-.01),(.118,.050),(.060,.082),(.058,.092),(.085,.110),(.080,.118),(.052,.105),(.045,.06)],32),L_([(.134,-.022),(.144,-.014),(.144,.002),(.134,.010)],32,"goldc")]
    elif kind=="crown":
        P=[L_([(.100,-.060),(.110,-.055),(.110,-.030),(.100,-.025),(.106,.01),(.090,.055),(.055,.095),(.022,.118),(.026,.132),(.004,.155)],32)]
        P+=[ball("g",(.110*math.cos(a),.110*math.sin(a),-.043),.012,"dred" if i%2 else "tG",seg=10) for i,a in enumerate([k*math.pi/6 for k in range(12)])]+[plate("cp",[[(-.028,0),(0,.075),(.028,0)]],.008,"goldp",(.108*math.cos(a),.108*math.sin(a),-.025),.002,rot=(math.pi/2,0,a+math.pi/2)) for a in[k*math.pi/4 for k in range(8)]]
    elif kind=="cup": P=[L_([(.048,-.085),(.050,-.078),(.016,-.062),(.014,-.030),(.045,-.012),(.066,.030),(.070,.075),(.064,.075),(.055,.030),(.010,.0)],28)]
    elif kind=="bangle": P=[curve("g",[(.058*math.cos(a),.058*math.sin(a),0) for a in[k*2*math.pi/36 for k in range(36)]],.0085,"goldp",True)]
    elif kind=="bar": P=[box("g",(0,0,0),(.17,.075,.045),"goldp",.010)]
    else: P=[ball("g",(.115*math.sin(a),.150*math.cos(a),.006*math.sin(3*a)),.0150 if i%5 else .024,"goldp" if i%5 else "dred",seg=10) for i,a in enumerate([k*2*math.pi/36 for k in range(36)])]+[lathe("g",[(.004,-.004),(.034,0),(.004,.012)],"goldp",(0,-.182,0),n=20)]
    parent(P,r); _G[kind]=bake("G_"+kind,r); return _G[kind]
def chainmesh(L_,link_=.075,r=.0085,m="bronze"):
    """hangs from its origin down to -L_"""
    n=int(L_/(link_*.80)); p=L_/n; v=[];f=[]
    for i in range(n):
        z=-p*(i+.5); a=(i%2)*math.pi/2+.4; P=[]
        for k in range(14): t=2*math.pi*k/14; x=.021*math.cos(t); zz=link_*.56*math.sin(t); P.append((x*math.cos(a),x*math.sin(a),z+zz))
        P.append(P[0]); tube(v,f,P,r,6)
    o=mesh_("chn",v,f,m); me=o.data; bpy.data.objects.remove(o); return me
def leafshape(L_=.09,m="tul"):
    """tulsi leaf, lies flat, stem at the origin, tip to +y"""
    N_=22; v=[];f=[]; W_=.33*L_
    for j in range(N_+1):
        t=j/N_; w=W_*math.sin(math.pi*min(1,.05+.95*t)**.80)**.85*(1+.10*((j%2)*2-1))*(1 if 0<j<N_ else .2)
        for i in range(7): u=-1+i/3; v.append((w*u,L_*t,.10*L_*abs(u)**1.4-.16*L_*t*t+.02*L_*math.sin(t*20)*abs(u)))
        if j: b=7*j; f+=[(b-7+i,b-6+i,b+1+i,b+i) for i in range(6)]
    o=mesh_("lf",v,f,m); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=L_*.012; zc=lambda t:-.16*L_*t*t
    P=[o,curve("mr",crom([(0,-.22*L_,.03*L_),(0,-.08*L_,.0)]+[(0,L_*t,zc(t)+.004*L_) for t in(.0,.3,.6,.95)],5),L_*.013,"tulv")]
    for k in range(1,7):
        t=.10+.125*k
        for s_ in(-1,1): w=W_*math.sin(math.pi*min(1,t+.12)**.80)**.85*.80; P.append(curve("ve",[(0,L_*t,zc(t)+.004*L_),(s_*w*.55,L_*(t+.075),zc(t+.075)+.045*L_),(s_*w,L_*(t+.13),zc(t+.13)+.085*L_)],L_*.006,"tulv"))
    return P
def tulsi_leaf(L_=.09,name="TLF"): e=empty(name); parent(leafshape(L_),e); return e
def tulsi(name,h=.7,n=9,seed=2):
    """a bushy tulsi plant, foot at the origin"""
    q=random.Random(seed); e=empty(name); P=[]; r=empty("lr"); parent(leafshape(1.0),r); lm=bake("LFM",r)
    for i in range(n):
        a=i*2.4; l=h*q.uniform(.72,1.0); lean=.10+.42*(i/n); T=crom([(0,0,0),(lean*l*.35*math.cos(a),lean*l*.35*math.sin(a),l*.4),(lean*l*.8*math.cos(a),lean*l*.8*math.sin(a),l)],8); P.append(curve("sm",T,.007*h/.7,"bark"))
        for j in range(5,len(T)):
            for k in range(4):
                b=a+j*1.57+k*1.571+q.uniform(-.3,.3); s=q.uniform(.075,.125)*(1.15-.4*j/len(T))*h/.7; o=bpy.data.objects.new("tl",lm); C.objects.link(o); o.location=T[j]; o.rotation_euler=(q.uniform(.0,.6),q.uniform(-.2,.2),b); o.scale=(s*1.15,)*3; P.append(o)
        t=Vector(T[-1]); P+=[ball("fl",tuple(t+Vector((0,0,.018*k))),.009*(1-.1*k),"sariM",seg=8) for k in range(6)]
    parent(P,e); return e
def diya(loc,s=1.0,spans=None):
    e=empty("DI",loc); P=[lathe("db",[(.03,0),(.055,.012),(.072,.035),(.066,.036),(.045,.018),(.004,.014)],"clay",n=28),cyl("oil",(0,0,.027),.056,.004,"goldc",bev=0)]; fl=lathe("fl",[(.004,.028),(.014,.045),(.012,.070),(.005,.095),(.001,.108)],"flameD",n=14); fl.visible_shadow=False; parent(P+[fl],e); e.scale=(s,)*3
    for k in range(0,40*FPS,5): fl.scale=(1,1,q_.uniform(.8,1.2)); fl.rotation_euler=(q_.uniform(-.12,.12),q_.uniform(-.12,.12),0); fl.keyframe_insert("scale",frame=1+k); fl.keyframe_insert("rotation_euler",frame=1+k)
    if spans: visible(e,spans)
    return e
def shikhara(x,y,z,r,h,m="dstone",n=20,flag=True):
    """curved Indian temple tower with ribs, golden kalash and flag; no real building"""
    P=[box("sb",(x,y,z+h*.09),(r*2.1,r*2.1,h*.18),m,.05*r)]; v=[];f=[]; K=16
    for j in range(K+1):
        t=j/K; rr=r*(1-t**2.1*.80)*(1+(.035 if j%2 else 0))
        for i in range(32): a=2*math.pi*i/32; w=rr*(1+.10*abs(math.cos(2*a))**.6*(1-t*.5)); v.append((x+w*math.cos(a),y+w*math.sin(a),z+h*(.18+.66*t)))
        if j: b=32*(j-1); f+=[(b+i,b+(i+1)%32,b+32+(i+1)%32,b+32+i) for i in range(32)]
    f.append(tuple(K*32+i for i in range(32))); o=mesh_("sk",v,f,m); s=o.modifiers.new("e","EDGE_SPLIT"); s.split_angle=.6; P.append(o)
    P+=[lathe("am",[(r*.18,0),(r*.40,h*.015),(r*.42,h*.035),(r*.18,h*.05)],"dstone2",(x,y,z+h*.845),n=24),lathe("ka",[(r*.10,0),(r*.17,h*.03),(r*.10,h*.055),(r*.05,h*.07),(r*.02,h*.10)],"goldc",(x,y,z+h*.89),n=20)]
    if flag: P+=[cyl("fp",(x,y,z+h*1.06),r*.02,h*.20,"goldc",n=8,bev=0),strip_mesh("fg",[[(x+r*.9*u,y+.05*r*math.sin(u*6),z+h*(1.155-.07*w*(1-u))) for u in[i/8 for i in range(9)]] for w in(0,1)],"saffron",0)]
    for i in range(4): a=i*math.pi/2; P.append(box("wi",(x+r*1.05*math.cos(a),y+r*1.05*math.sin(a),z+h*.09),(r*.5 if i%2 else .1,.1 if i%2 else r*.5,h*.11),"winl",0))
    return P
def dwarka(name,x,y,s=1.0,seed=3):
    """city of light stone on stairs that go down to the sea, 80 m wide"""
    e=empty(name,(x,y,0)); q=random.Random(seed); P=[]; L_=[]
    for k in range(5): L_.append((0,-15+k*1.6+10,.4+k*1.0,92-k*2.5,20,1.0,k%2))
    P.append(boxes("gh",L_,["dstone","dstone2"],.05)); L_=[]
    for i in range(46): a=-40+i*1.8+q.uniform(-.5,.5); b=q.uniform(-3,12); w=q.uniform(3,5.5); hh=q.uniform(3,7.5)+3*(b>3); L_.append((a,b,4.8+hh/2,w,w,hh,q.randrange(3))); L_.append((a,b,4.8+hh+.25,w*1.08,w*1.08,.5,1))
    P.append(boxes("ho",L_,["dstone","dstone2","cream"],.08)); W_=[]
    for cx,cy,cz,dx,dy,dz,_ in L_[::2]:
        for u in(-.28,.0,.28): W_.append((cx+u*dx,cy-dy/2,cz+dz*.12,dx*.13,.12,min(1.5,dz*.3),0))
    P.append(boxes("wn",W_,["winl"],0))
    for a,b,r,h in((0,7,4.6,27),(-11,6,3.4,19),(11.5,5,3.5,20),(-22,8,3.0,16),(23,7,3.0,16.5),(-6,-1,2.0,11),(6.2,-1.5,2.0,11.5),(-31,5,2.3,12),(32,5,2.4,12.5),(-16,0,1.6,9),(17,-.5,1.7,9)): P+=shikhara(a,b,5.2,r,h)
    parent(P,e); e.scale=(s,)*3; return e
