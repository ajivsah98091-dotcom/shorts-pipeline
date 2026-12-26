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
