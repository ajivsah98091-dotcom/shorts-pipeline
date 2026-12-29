"""lib3d: things that episodes 07 and 35 built, ready to use again (since 2026-12-26). Use after the three first lines:  from lib3d import *   (brings kit3d too)
materials m_(), M[..]; fast cyl, ball; lathe, plate, boxes, paving; figure, eyes, pose, walk, stand, rot; crom, hose curves; jet (water, syrup), puddle; keys, lin, const; light, daylight."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit3d import *
import kit3d
R=random.Random(7)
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
    elif head!="none_": hp+=[ball("hr",(0,-.018,.125),.112,head,(1,1,1.08))]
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
def walk(g,t0,t1,a,b,z=0,arms=True,stop=False,ph0=0,step=None,vol=.5,seen=None):
    """walk in a straight line from a to b (x,y); step="step_wood" (stone, grass, snow, carpet, gravel) gives every footstep its sound, only inside seen=(from,to) if given"""; q0=None
    g["z"]=z; e=g["root"]; L=math.dist(a,b); e.rotation_euler[2]=math.atan2(b[1]-a[1],b[0]-a[0])-math.pi/2; e.keyframe_insert("rotation_euler",frame=fr(t0)); f1=fr(t1)
    for f in range(fr(t0),f1+1):
        u=(f-fr(t0))/(f1-fr(t0)); s=u if not stop else u+(u-u*u)*.35; e.location=(a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s,z); amp=1 if not stop else min(1,(1-u)*4); ph=ph0+s*L/1.35*2*math.pi; pose(g,f,ph,amp,arms); q=math.floor((ph-math.pi/2)/math.pi-.12); t=(f-1)/FPS   # the foot touches the ground just after the leg is furthest forward
        if step and q0 is not None and q!=q0 and (not seen or seen[0]<=t<seen[1]): snd(step,t,vol)
        q0=q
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
def puddle(name,loc,r,t0,d,spans,sy=.8):
    q=random.Random(name); L=[(r*(1+.13*math.sin(3*a+1)+.08*math.sin(5*a))*math.cos(a),sy*r*(1+.13*math.sin(3*a+1)+.08*math.sin(5*a))*math.sin(a)) for a in[i*2*math.pi/60 for i in range(60)]]
    o=plate(name,[L],.012,"pud",loc,.004); keys(o,"scale",[(t0,(.001,.001,1)),(t0+d,(1,1,1))]); visible(o,[(max(a,t0),b) for a,b in spans]); return o
# ---------- light ----------
def light(kind,name,loc,tgt,e,col,spans,**k):
    l=bpy.data.lights.new(name,kind); l.energy=e; l.color=col; [setattr(l,a,b) for a,b in k.items()]; o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o); visible(o,spans); return o
def eyes(g,mask=False):
    """two simple eyes (and a burglar mask) on a figure made with ff=False: the front is +y"""
    P=[]
    for q in(-1,1): P+=[ball("ey",(q*.040,.094,.112),.0165,"signw",(.9,.6,1.15),14),ball("ep",(q*.040,.1045,.112),.0085,"ink",(1,.6,1.1),12)]
    if mask: P.append(lathe("ma",[(.1005,.085),(.1035,.095),(.1035,.130),(.0995,.140)],"boot",sy=1.03,n=40)); [setattr(o,"location",o.location+Vector((0,.012,0))) for o in P[:4]]
    parent(P,g["head"]); return P
def daylight(cuts=((0,.62,1.15),),sky=(.36,.62,1)):
    """cuts = [(second, light on things, brightness of the sky behind)]"""
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]; bg.inputs[0].default_value=(.60,.74,1,1); b2=nt.nodes.new("ShaderNodeBackground"); mx=nt.nodes.new("ShaderNodeMixShader"); lp=nt.nodes.new("ShaderNodeLightPath")
    nt.links.new(lp.outputs["Is Camera Ray"],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes["World Output"].inputs[0]); b2.inputs[0].default_value=(*sky,1)
    for t,a,b in cuts:
        for n_,v_ in((bg,a),(b2,b)): n_.inputs[1].default_value=v_; n_.inputs[1].keyframe_insert("default_value",frame=fr(t))
    const(nt)
def cut_holds(cuts):
    """call right before finish(): nothing glides from one shot into the next. The last key before every cut holds its value until the cut.
    A key at exactly the cut time belongs to the NEW shot: end a movement at least 0.05 s before the cut, or it will not be seen."""
    for o in S.objects:
        if o==co or o==tg or not(o.animation_data and o.animation_data.action): continue
        for fc in fcurves(o):
            if len(fc.modifiers): continue   # endless movements (waves) go on across the cuts
            for k in fc.keyframe_points:   # a key meant for the first picture of a shot sits exactly on it
                for c in cuts:
                    if -.6<k.co.x-fr(c)<.95: k.co.x=fr(c)
            fc.update(); K=sorted(fc.keyframe_points,key=lambda k:k.co.x)
            for a,b in zip(K,K[1:]):
                if any(a.co.x<fr(c)-.4<=b.co.x for c in cuts): a.interpolation="CONSTANT"
# ---------- from 10k_24_rat_tails (2026-12-27): crowds, joined spans ----------
# rat rig, hands with fingers, brick tunnel, pile of strings, official and farmer: copy from lab3d/ep/10k_24_rat_tails/scene.py
def bake(name,root):
    """one mesh out of an empty with all its children (then copies are nearly free)"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); inv=root.matrix_world.inverted(); v=[];f=[];mi=[];ms=[]
    for o in kids(root):
        if o.type not in("MESH","CURVE","FONT"): continue
        ev=o.evaluated_get(dg); me=ev.to_mesh(); T=inv@o.matrix_world; b=len(v); v+=[tuple(T@q.co) for q in me.vertices]
        mm=[s.material for s in o.material_slots] or [None]
        for p in me.polygons:
            m=mm[min(p.material_index,len(mm)-1)]
            if m not in ms: ms.append(m)
            f.append(tuple(b+i for i in p.vertices)); mi.append(ms.index(m))
        ev.to_mesh_clear()
    for o in kids(root): bpy.data.objects.remove(o)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); [me.materials.append(m) for m in ms]
    for p,k in zip(me.polygons,mi): p.material_index=k; p.use_smooth=True
    return me
def inst(name,me,loc,rz=0,s=1,rx=0,ry=0):
    o=bpy.data.objects.new(name,me); C.objects.link(o); o.location=loc; o.rotation_euler=(rx,ry,rz); o.scale=(s,s,s); return o
def visible_j(o,spans):
    """like the kit, but touching spans are joined and a second call replaces the first one"""
    J_=[]
    for a,b in sorted(spans):
        if J_ and a<=J_[-1][1]+.01: J_[-1][1]=max(b,J_[-1][1])
        else: J_.append([a,b])
    for q in kids(o):
        if q.animation_data and q.animation_data.action:
            for l in q.animation_data.action.layers:
                for st in l.strips:
                    for cb in st.channelbags:
                        for fc in list(cb.fcurves):
                            if fc.data_path=="hide_render": cb.fcurves.remove(fc)
    kit3d.visible(o,J_)
# short names for keys, tubes, limbs and a hand with fingers (comes from +x, fingers meet at its origin). Use with: import lib3d; visible=lib3d.visible=visible_j
PI=math.pi
def rk(o,L,kind="SINE"): keys(o,"rotation_euler",L,kind)
def lk(o,L,kind="SINE"): keys(o,"location",L,kind)
def sk(o,L,kind="SINE"): keys(o,"scale",[(t,(v,v,v) if isinstance(v,(int,float)) else v) for t,v in L],kind)
def tube(v,f,P,r,n=6,r1=None):
    b=len(v); N=len(P); P=[Vector(p) for p in P]; u=None
    for i,p in enumerate(P):
        d=(P[min(i+1,N-1)]-P[max(i-1,0)]).normalized()
        if u is None: u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0)))
        u=(u-d*u.dot(d)).normalized(); w=d.cross(u); q=r+((r1 if r1 is not None else r)-r)*i/(N-1)
        v+=[tuple(p+u*q*math.cos(a)+w*q*math.sin(a)) for a in [2*PI*k/n for k in range(n)]]
    for i in range(N-1):
        for k in range(n): j=(k+1)%n; f.append((b+i*n+k,b+i*n+j,b+(i+1)*n+j,b+(i+1)*n+k))
    f+=[tuple(b+k for k in range(n))[::-1],tuple(b+(N-1)*n+k for k in range(n))]
def mesh_(name,v,f,m):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=link(bpy.data.objects.new(name,me),m); smooth(o); return o
def rope(name,P,r,r1,m="au"):
    v=[];f=[]; tube(v,f,crom(P,8),r,10,r1); return mesh_(name,v,f,m)
def limb(g,k,L): rk(g[k],L)
def pos(g,t,x,y,z,rz): 
    r=g["root"]; r.location=(x,y,z); r.rotation_euler=(0,0,rz); r.keyframe_insert("location",frame=fr(t)); r.keyframe_insert("rotation_euler",frame=fr(t))
def neutral(g,t):
    for k in("hipL","hipR","knL","knR","elL","elR","head"): g[k].rotation_euler=(0,0,0); g[k].keyframe_insert("rotation_euler",frame=fr(t))
    for s,k in((-1,"shL"),(1,"shR")): g[k].rotation_euler=(0,-s*.10,0); g[k].keyframe_insert("rotation_euler",frame=fr(t))
def hand(name,sleeve="brown",L=1.1):
    """an arm that comes from +x, the fingers meet at the origin"""
    e=empty(name); P=[ball("pa",(.105,0,.035),.058,"skin",(1.15,.75,.95),20),cyl("wr",(.20,0,.055),.034,.13,"skin",rot=(0,PI/2,0)),lathe("sl",[(.052,.24),(.060,.245),(.075,.40),(.095,L)],sleeve,n=28,rot=(0,PI/2,0)),lathe("sc",[(.056,.235),(.066,.24),(.066,.275),(.058,.28)],"wht" if sleeve=="suit" else sleeve,n=28,rot=(0,PI/2,0))]
    P[2].location=P[3].location=(0,0,.055)
    for i,y in enumerate((-.036,-.012,.012,.036)):
        v=[];f=[]; tube(v,f,crom([(.10,y,.075),(.05,y*.95,.075),(.012,y*.8,.045),(.002,y*.7,.012)],5),.0155,10,.012); P+=[mesh_("fi",v,f,"skin"),ball("ft",(.002,y*.7,.012),.0125,"skin",seg=10)]
    v=[];f=[]; tube(v,f,crom([(.11,-.03,.01),(.06,-.036,-.012),(.012,-.012,-.008)],5),.018,10,.014); P+=[mesh_("th",v,f,"skin"),ball("tt",(.012,-.012,-.008),.0145,"skin",seg=10)]
    parent(P,e); return e
# from 10k_17_paperclip_house: hands that really reach a thing, both hands on a thing
def ik(side,t,sw=.9):
    """shoulder and elbow angles that bring the hand of a figure to t (in the figure's own space, front = +y)"""
    from mathutils import Quaternion
    sx=-1 if side=="L" else 1; T=Vector(t)-Vector((sx*.215,0,1.37)); d=min(.545,max(.12,T.length)); e=PI-2*math.asin(d/2/.28); u=Vector((0,0,-.28)); h=u+Euler((e,0,0)).to_matrix()@Vector((0,.005,-.28)); q=h.rotation_difference(T); best=None
    for i in range(48):
        w=Quaternion(T.normalized(),2*PI*i/48)@q; el=w@u; sc=-el.z*1.0+sx*el.x*sw-abs(el.y)*.2
        if best is None or sc>best[0]: best=(sc,w)
    a=best[1].to_euler("XYZ"); return (tuple(a),e)
from mathutils import Euler
def near(L):
    """no arm turns the long way round between two keys"""
    o=[]
    for t,(a,e) in L:
        if o: a=tuple(x+2*PI*round((p-x)/(2*PI)) for x,p in zip(a,o[-1][1]))
        o.append((t,a,e))
    return o
def hold2(g,L,w):
    """both hands on the sides of a thing: L=[(t,(x,y,z))] in the figure's space, w = half width"""
    for k,sx in(("L",-1),("R",1)):
        X=near([(t,ik(k,(p[0]+sx*w,p[1]-.02,p[2]))) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])

# from 10k_25_wooden_money (2026-12-29)
def fist(name,sleeve,L=1.2,cuff="wht"):
    """closed hand that knocks; the arm goes to +x, the knuckles are at the origin and look to -x"""
    e=empty(name); P=[ball("pa",(.070,0,0),.050,"skin",(1.05,1.0,.92),20),cyl("wr",(.155,0,-.004),.034,.12,"skin",rot=(0,PI/2,0)),lathe("sl",[(.050,.20),(.060,.205),(.075,.36),(.095,L)],sleeve,n=28,rot=(0,PI/2,0)),lathe("sc",[(.055,.193),(.066,.198),(.066,.232),(.058,.238)],cuff if cuff in M else sleeve,n=28,rot=(0,PI/2,0))]
    for z in(.034,.012,-.011,-.033): v=[];f=[]; tube(v,f,crom([(.060,-.036,z),(.018,-.032,z),(.012,.004,z*.97),(.020,.034,z*.95),(.055,.036,z*.9)],5),.0155,10,.013); P.append(mesh_("fi",v,f,"skin"))
    v=[];f=[]; tube(v,f,crom([(.085,-.030,.036),(.050,-.054,.022),(.026,-.050,-.004)],5),.017,10,.014); P+=[mesh_("th",v,f,"skin"),ball("tt",(.026,-.050,-.004),.0145,"skin",seg=10)]
    parent(P,e); return e
def rain(name,x0,x1,y0,y1,n,spans,h=5.0,seed=1,w=.0035,l=.20,z=0,m="spray"):
    """falling lines over an area; the pattern repeats every 12 pictures, so it never ends. Keep y0 at least 1.5 m in front of the camera, near drops look like sticks"""
    q=random.Random(seed); v=[];f=[]; per=4.2
    for i in range(n):
        x,y,z0=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(0,per); ll=l*q.uniform(.6,1.2)
        for k in range(int(h/per)+3):
            zz=z0+k*per
            if zz>h+per: continue
            b=len(v); v+=[(x-w,y,zz),(x+w,y,zz),(x+w+.02,y,zz+ll),(x-w+.02,y,zz+ll)]; f.append((b,b+1,b+2,b+3))
    o=mesh_(name,v,f,m); o.visible_shadow=False
    for a,b in spans:
        for g in range(fr(a),fr(b)+1): o.location=(0,0,z-per*((g-fr(a))%12)/12); o.keyframe_insert("location",frame=g)
    const(o); visible_j(o,spans); return o
