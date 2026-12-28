"""New things for mythical_Minds 10: sculpt() = many simple shapes fused to one organic body; the old stone statue, its sindoor shell in pieces, Hanuman and king Ram with real muscles."""
from kit3d import *
from lib3d import *
from nature3d import *
from myth3d import *
from mathutils import Vector,Matrix,Euler,noise,kdtree
def _mesh_of(objs):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); bm=bmesh.new()
    for o in objs:
        ev=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(ev); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); me=bpy.data.meshes.new("jn"); bm.to_mesh(me); bm.free()
    for o in objs: bpy.data.objects.remove(o)
    return me
def _bake(o):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); old=o.data; o.modifiers.clear(); o.data=me; bpy.data.meshes.remove(old); return o
def sculpt(name,objs,m,vox=.010,it=3,grow_=0,fac=.5):
    """fuse: join, voxel remesh, (blow up), smooth; returns one object"""
    me=_mesh_of(objs); o=bpy.data.objects.new(name,me); C.objects.link(o); r=o.modifiers.new("r","REMESH"); r.mode="VOXEL"; r.voxel_size=vox
    if grow_: d=o.modifiers.new("d","DISPLACE"); d.strength=grow_; d.mid_level=0; r2=o.modifiers.new("r2","REMESH"); r2.mode="VOXEL"; r2.voxel_size=vox
    if it: s=o.modifiers.new("s","SMOOTH"); s.factor=fac; s.iterations=it
    _bake(o); o.data.materials.clear(); 
    if m: o.data.materials.append(M[m])
    smooth(o); return o
def tb(P,r,r1=None,k=6,n=18):
    """soft tube through the points, radius r .. r1 (or a list, one per point)"""
    Q=crom(P,k); R_=r if isinstance(r,(list,tuple)) else [r+((r1 if r1 is not None else r)-r)*i/(len(P)-1) for i in range(len(P))]; v=[];f=[]
    for i,p in enumerate(Q):
        t=i/k; j=min(int(t),len(P)-2); w=t-j; rr=R_[j]+(R_[j+1]-R_[j])*w; p=Vector(p); a=Vector(Q[min(i+1,len(Q)-1)])-Vector(Q[max(i-1,0)]); q=a.to_track_quat("Z","Y")
        v+=[tuple(p+q@Vector((rr*math.cos(2*math.pi*u/n),rr*math.sin(2*math.pi*u/n),0))) for u in range(n)]
        if i: b=n*(i-1); f+=[(b+u,b+(u+1)%n,b+n+(u+1)%n,b+n+u) for u in range(n)]
    f+=[tuple(range(n))[::-1],tuple(n*(len(Q)-1)+u for u in range(n))]; me=bpy.data.meshes.new("tb"); me.from_pydata(v,[],f); o=bpy.data.objects.new("tb",me); C.objects.link(o); return o
def el(p,r,s=(1,1,1),rot=None,seg=20): o=ball("e",p,r,"white",s,seg); o.rotation_euler=rot or (0,0,0); return o
# ---------- materials ----------
def sindoor_mat(n,c1=(.86,.100,.002),c2=(.50,.030,.002),glow=.05,scale=9,bumpy=.5):
    m=M[n]=mat(n,c1,.72,Emission_Color=(1,.13,.0,1),Emission_Strength=glow); N,LL=nodes(m); tc=N.new("ShaderNodeTexCoord"); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=scale; nz.inputs["Detail"].default_value=5; LL(tc.outputs["Object"],nz.inputs["Vector"]); rp=N.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position=.36; rp.color_ramp.elements[0].color=(*c2,1); rp.color_ramp.elements[1].position=.60; rp.color_ramp.elements[1].color=(*c1,1); LL(nz.outputs["Fac"] if "Fac" in nz.outputs else nz.outputs[0],rp.inputs[0]); LL(rp.outputs[0],N["Principled BSDF"].inputs["Base Color"])
    b=N.new("ShaderNodeBump"); b.inputs["Distance"].default_value=.02; b.inputs["Strength"].default_value=bumpy; LL(nz.outputs["Fac"] if "Fac" in nz.outputs else nz.outputs[0],b.inputs["Height"]); LL(b.outputs[0],N["Principled BSDF"].inputs["Normal"]); return m
def stone_mat(n):
    """old dark stone: worn light edges, sindoor left in the deep lines"""
    m=M[n]=mat(n,(.10,.085,.075),.50); N,LL=nodes(m); B=N["Principled BSDF"]; tc=N.new("ShaderNodeTexCoord"); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=26; nz.inputs["Detail"].default_value=6; LL(tc.outputs["Object"],nz.inputs["Vector"]); g=N.new("ShaderNodeNewGeometry"); pr=N.new("ShaderNodeValToRGB"); e=pr.color_ramp; e.elements[0].position=.465; e.elements[0].color=(.86,.10,.008,1); e.elements[1].position=.56; e.elements[1].color=(.40,.31,.22,1); k=e.elements.new(.488); k.color=(.058,.046,.040,1); k=e.elements.new(.515); k.color=(.125,.100,.080,1); LL(g.outputs["Pointiness"],pr.inputs[0])
    mx=N.new("ShaderNodeMixRGB"); mx.blend_type="MULTIPLY"; mx.inputs[0].default_value=.5; LL(pr.outputs[0],mx.inputs[1]); LL(nz.outputs[1] if len(nz.outputs)>1 else nz.outputs[0],mx.inputs[2]); LL(mx.outputs[0],B.inputs["Base Color"]); b=N.new("ShaderNodeBump"); b.inputs["Distance"].default_value=.004; b.inputs["Strength"].default_value=.35; LL(nz.outputs[0],b.inputs["Height"]); LL(b.outputs[0],B.inputs["Normal"]); return m
sindoor_mat("sind"); sindoor_mat("sindD",(.42,.022,.003),(.20,.010,.003),.0,14,.7); stone_mat("oldstone")
sindoor_mat("sindS",(.60,.050,.001),(.33,.016,.001),.02,9,.5)
LAY=["sindS","sindD","lay2","lay3"]; m_("lay2",(.95,.23,.015),.8); m_("lay3",(.33,.012,.006),.85)
bump(m_("silver",(.86,.87,.90),.22,Metallic=1.0),60,.15)
# ---------- the statue ----------
def statue_parts(slab=True):
    P=[]; s_=lambda x:x
    for s in(-1,1):
        P+=[tb([(s*.105,.0,.86),(s*.150,-.035,.62),(s*.155,-.030,.46),(s*.150,.005,.28),(s*.150,.015,.10)],[.115,.105,.082,.078,.052]),el((s*.158,-.060,.050),.058,(1.0,1.9,.75))]
        P+=[lathe("an",[(.052,-.018),(.078,-.012),(.082,.0),(.078,.012),(.052,.018)],"white",(s*.150,.012,.125),n=28)]
        P+=[el((s*.150,-.115+.0*k,.035),.02,(1,1,1)) for k in(0,)]
        P+=[el((s*(.130+.020*k),-.160+.006*abs(k-1),.035),.014,(1,1.2,.9),seg=12) for k in range(3)]
    P+=[lathe("dh",[(.150,.40),(.205,.41),(.200,.52),(.186,.66),(.178,.80),(.168,.90),(.150,.93)],"white",sy=.80)]
    for i in range(9): a=-math.pi/2+(-1+i/4)*1.15; P.append(tb([(.186*math.cos(a),.150*math.sin(a),.88),(.202*math.cos(a),.163*math.sin(a),.64),(.214*math.cos(a),.172*math.sin(a),.405)],.013,.017,4,10))
    P+=[tb([(.0,-.155,.92),(.012,-.180,.66),(.0,-.185,.36),(.006,-.175,.26)],[.035,.045,.050,.030]),lathe("be",[(.160,.885),(.190,.890),(.195,.915),(.190,.940),(.160,.945)],"white",sy=.80),el((0,-.155,.915),.036,(1.2,.5,1))]
    P+=[el((0,-.005,1.00),.158,(1,.80,1)),el((0,-.015,1.19),.215,(1.0,.66,.86)),el((-.088,-.105,1.235),.086,(1.1,.62,.88)),el((.088,-.105,1.235),.086,(1.1,.62,.88)),el((0,.0,1.42),.075,(1,1,1.3))]
    P+=[el((x,-.120,z),.031,(1.1,.5,.9)) for x in(-.040,.040) for z in(1.09,1.03,.975)]
    # neck chain, long garland, thread
    P+=[curve("nk",[(.108*math.cos(a),-.030+.105*math.sin(a),1.375+.012*math.sin(a)) for a in[2*math.pi*i/30 for i in range(30)]],.014,"white",True)]
    P+=[el((.150*math.sin(a)*(1+.10*math.cos(a)),-.128-.038*(1-abs(math.sin(a)))-.0,1.335-.185*(1-abs(math.sin(a))**1.6)),.019,seg=12) for a in[-1.45+2.9*i/18 for i in range(19)]]
    P+=[tb([(-.17,-.085,1.355),(-.05,-.170,1.21),(.10,-.150,1.05),(.165,-.095,.96)],.0085,.0085,6,10)]
    # head
    P+=[el((0,-.015,1.565),.116,(1,1,1.05)),el((0,-.110,1.520),.066,(1.12,.95,.78)),el((-.050,-.092,1.532),.045),el((.050,-.092,1.532),.045),el((0,-.160,1.545),.0165,(1.5,.9,.8),seg=12),el((0,-.075,1.462),.044,(1.25,1,.7))]
    P+=[tb([(-.062,-.135,1.497),(-.030,-.166,1.487),(0,-.174,1.485),(.030,-.166,1.487),(.062,-.135,1.497)],.0060,.0060,5,8)]
    for s in(-1,1): P+=[tb([(s*.014,-.128,1.612),(s*.045,-.128,1.622),(s*.082,-.098,1.606)],[.011,.013,.008],None,5,10),el((s*.044,-.108,1.585),.024,(1.30,.60,.78)),tb([(s*.018,-.124,1.580),(s*.044,-.130,1.571),(s*.072,-.107,1.580)],.0048,.0040,5,8),el((s*.122,.0,1.562),.038,(.5,.9,1.25)),el((s*.135,-.010,1.500),.024,(.8,.8,1.2)),lathe("rg",[(.010,-.006),(.024,-.004),(.024,.004),(.010,.006)],"white",(s*.136,-.028,1.470),n=16,rot=(math.pi/2,0,0))]
    P+=[lathe("cr",[(.106,1.620),(.130,1.626),(.134,1.648),(.124,1.668),(.118,1.690),(.126,1.704),(.118,1.722),(.100,1.760),(.106,1.775),(.094,1.795),(.070,1.840),(.076,1.852),(.058,1.875),(.030,1.905),(.038,1.920),(.012,1.955),(.004,1.965)],"white",(0,.0,0),sy=1.0,n=36)]+[el((.134*math.sin(a),-.134*math.cos(a),1.648),.013,seg=10) for a in[k*math.pi/8 for k in range(-7,8)]]+[tb([(0,-.118,1.66),(0,-.142,1.70),(0,-.120,1.76)],[.024,.030,.006],None,4,12)]
    # right arm (viewer left) holds the mace, left arm on the hip
    P+=[el((-.245,.0,1.325),.092,(1,.9,1)),tb([(-.245,.0,1.32),(-.350,-.015,1.20),(-.405,-.045,1.075)],[.076,.072,.056]),tb([(-.405,-.045,1.075),(-.400,-.120,1.16),(-.370,-.165,1.255)],[.058,.058,.042]),el((-.366,-.180,1.285),.050,(1,.95,1.05))]+[tb([(-.402,-.205,1.268+.022*k),(-.372,-.232,1.266+.022*k),(-.338,-.212,1.262+.022*k)],.0125,.0115,4,10) for k in range(-1,3)]
    P+=[el((.245,.0,1.325),.092,(1,.9,1)),tb([(.245,.0,1.32),(.365,.010,1.20),(.425,.005,1.060)],[.076,.072,.056]),tb([(.425,.005,1.060),(.340,-.080,.985),(.225,-.128,.955)],[.058,.054,.040]),el((.195,-.142,.952),.045,(1.2,.8,.8))]+[tb([(.190,-.170,.935+.021*k),(.145,-.180,.930+.021*k),(.115,-.172,.925+.021*k)],.0115,.0100,4,10) for k in range(0,4)]
    for x,z,a in((-.318,1.240,.72),(.330,1.240,-.62)): P.append(lathe("al",[(.070,-.020),(.086,-.014),(.090,0),(.086,.014),(.070,.020)],"white",(x,-.008,z),n=28,rot=(0,a,0)))
    P+=[lathe("wr",[(.042,-.02),(.056,-.014),(.056,.014),(.042,.02)],"white",(-.384,-.145,1.212),n=24,rot=(.95,.25,0)),lathe("wr",[(.042,-.02),(.056,-.014),(.056,.014),(.042,.02)],"white",(.272,-.112,.966),n=24,rot=(.5,1.35,0))]
    P+=[tb([(-.352,-.190,.70),(-.372,-.190,1.28),(-.392,-.170,1.62)],.021,.021,5,14)]; gd=empty("gd",(-.400,-.160,1.62)); gd.rotation_euler=(-.05,-.055,0); bpy.context.view_layer.update()
    for q in[lathe("g",[(.025,.0),(.060,.012),(.045,.030),(.095,.065),(.122,.125),(.115,.185),(.080,.235),(.045,.258),(.052,.272),(.020,.300),(.004,.325)],"white",n=40)]+[el((.118*math.cos(a),.118*math.sin(a),.130),.020,(.7,.7,2.6),seg=12) for a in[k*math.pi/5 for k in range(10)]]: q.parent=gd; P.append(q)
    P+=[el((-.352,-.190,.69),.036)]
    # tail: a big arch behind the head
    P+=[tb([(.10,.075,.84),(.30,.085,.74),(.50,.080,.86),(.575,.070,1.20),(.520,.065,1.60),(.355,.055,1.90),(.150,.045,2.045),(.015,.030,2.060),(-.050,.010,2.000),(-.020,-.010,1.965)],[.042,.044,.044,.043,.042,.040,.037,.034,.030,.024],None,6,16)]
    if slab:
        out=[(-.66,0)]+[(-.66,1.55)]+[(.66*math.cos(a),1.55+.72*math.sin(a)) for a in[math.pi-math.pi*i/28 for i in range(1,28)]]+[(.66,1.55),(.66,0)]; P.append(plate("sl",[out],.13,"white",(0,.150,0),.012,rot=(math.pi/2,0,0)))
        rim=lambda d,r:curve("ri",[(-.66+d,.085,.02),(-.66+d,.085,1.55)]+[((.66-d)*math.cos(a),.085,1.55+(.72-d)*math.sin(a)) for a in[math.pi-math.pi*i/28 for i in range(1,28)]]+[(.66-d,.085,1.55),(.66-d,.085,.02)],r,"white"); P+=[rim(.030,.016),rim(.110,.012)]
        path=[(-.590,.10+.085*i) for i in range(17)]+[(.590*math.cos(a),1.55+.650*math.sin(a)) for a in[math.pi-math.pi*i/26 for i in range(27)]]+[(.590,1.47-.085*i) for i in range(17)]; P+=[el((x,.085,z),.024,(1,.7,1),seg=12) for x,z in path]
        P+=[box("bs",(0,.02,-.045),(1.42,.50,.13),"white",.02,3),box("bs2",(0,.0,-.135),(1.56,.62,.10),"white",.02,3)]
        P+=[el((-.66+.12*i,-.235,-.045),.030,(1.2,.5,1),seg=12) for i in range(12)]
    e=[o for o in P]; return e,gd
def statue(name="STAT",vox=.0075):
    P,gd=statue_parts(); o=sculpt(name,P,"oldstone",vox,5,fac=.45); bpy.data.objects.remove(gd); return o
def shell(name,seeds,layers=4,th=.016,seed=3):
    """the sindoor crust: returns [(empty at the middle of the piece, middle point)], cut around the seed points"""
    P,gd=statue_parts(False); b=sculpt(name+"b",P,None,.022,14,.050,.5); bpy.data.objects.remove(gd); me=b.data; v=[p.co.copy() for p in me.vertices]; nrm=[Vector(p.normal) for p in me.vertices]; q=random.Random(seed); off=Vector((q.uniform(0,9),q.uniform(0,9),q.uniform(0,9)))
    for i,p in enumerate(v): v[i]=p+nrm[i]*(.018*noise.noise(p*5+off)+.010*noise.noise(p*13+off))
    kd=kdtree.KDTree(len(seeds)); [kd.insert(Vector(s),i) for i,s in enumerate(seeds)]; kd.balance(); wob=lambda p:p+Vector((noise.noise(p*7+off),noise.noise(p*7-off),noise.noise(p*7+off*2)))*.055
    G=[[] for _ in seeds]
    for f in me.polygons:
        if f.center.y>.085: continue
        G[kd.find(wob(f.center))[1]].append(tuple(f.vertices))
    out=[]; m9=bpy.data.meshes.new('shw'); m9.from_pydata([tuple(p) for p in v],[],[tuple(f) for F in G for f in F]); shell.whole=link(bpy.data.objects.new('SHW',m9),'sindS'); smooth(shell.whole)
    for gi,F in enumerate(G):
        if not F: continue
        ids=sorted({i for f in F for i in f}); mp={i:k for k,i in enumerate(ids)}; c=sum((v[i] for i in ids),Vector())/len(ids); e=empty(f"{name}{gi}",tuple(c)); 
        for l in range(layers):
            m2=bpy.data.meshes.new("sh"); m2.from_pydata([tuple(v[i]-nrm[i]*(th*l)-c) for i in ids],[],[tuple(mp[i] for i in f) for f in F]); o=link(bpy.data.objects.new("sh",m2),LAY[l%4]); smooth(o); s=o.modifiers.new("s","SOLIDIFY"); s.thickness=th*.97; s.offset=-1; o.parent=e
        out.append((e,c))
    shell.front=lambda x,z:min(p.y for p in v if abs(p.x-x)<.02 and abs(p.z-z)<.02)
    bpy.data.objects.remove(b); return out
# ---------- sindoor that covers things from the top down ----------
DUST=[]
def dusted(new,base,metal=None):
    """copy of a material that turns to sindoor above the height THR (keyed with thr())"""
    m=M[base].copy(); m.name=new; M[new]=m; N,LL=nodes(m); B=next(n for n in N if n.type=="BSDF_PRINCIPLED"); g=N.new("ShaderNodeNewGeometry"); sx=N.new("ShaderNodeSeparateXYZ"); LL(g.outputs["Position"],sx.inputs[0]); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=7; nz.inputs["Detail"].default_value=4; LL(g.outputs["Position"],nz.inputs["Vector"]); v=N.new("ShaderNodeValue"); v.name="THR"; v.outputs[0].default_value=9
    def M_(op,a,b,cl=False):
        q=N.new("ShaderNodeMath"); q.operation=op; q.use_clamp=cl
        for s,x in zip(q.inputs,(a,b)):
            if isinstance(x,(int,float)): s.default_value=x
            else: LL(x,s)
        return q.outputs[0]
    k=M_("MULTIPLY",M_("SUBTRACT",M_("ADD",sx.outputs[2],M_("MULTIPLY",nz.outputs[0],.55)),v.outputs[0]),9,True); mx=N.new("ShaderNodeMixRGB"); i=B.inputs["Base Color"]
    if i.links: LL(i.links[0].from_socket,mx.inputs[1])
    else: mx.inputs[1].default_value=i.default_value
    rp=N.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position=.35; rp.color_ramp.elements[0].color=(.48,.028,.002,1); rp.color_ramp.elements[1].position=.62; rp.color_ramp.elements[1].color=(.84,.095,.002,1); n2=N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=16; LL(g.outputs["Position"],n2.inputs["Vector"]); LL(n2.outputs[0],rp.inputs[0]); LL(rp.outputs[0],mx.inputs[2]); LL(k,mx.inputs[0]); LL(mx.outputs[0],B.inputs["Base Color"])
    if B.inputs["Metallic"].default_value>.1: LL(M_("MULTIPLY",M_("SUBTRACT",1,k),B.inputs["Metallic"].default_value),B.inputs["Metallic"]); LL(M_("ADD",M_("MULTIPLY",k,.45),B.inputs["Roughness"].default_value),B.inputs["Roughness"])
    DUST.append(v); return m
def thr(L):
    """[(second,height)..] LINEAR"""
    for v in DUST:
        for t,z in L: v.outputs[0].default_value=z; v.outputs[0].keyframe_insert("default_value",frame=1+t*FPS)
        ac=v.id_data.animation_data.action
        for fc in fcurves(v.id_data):
            for k in fc.keyframe_points: k.interpolation="LINEAR"
def furmat(n,c1,c2,scale=60):
    m=M[n]=mat(n,c1,.85,Sheen_Weight=.35,Sheen_Roughness=.4); N,LL=nodes(m); tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1,.16); LL(tc.outputs["Object"],mp.inputs[0]); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=scale; nz.inputs["Detail"].default_value=4; LL(mp.outputs[0],nz.inputs["Vector"]); rp=N.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position=.36; rp.color_ramp.elements[0].color=(*c2,1); rp.color_ramp.elements[1].position=.64; rp.color_ramp.elements[1].color=(*c1,1); LL(nz.outputs[0],rp.inputs[0]); LL(rp.outputs[0],N["Principled BSDF"].inputs["Base Color"]); b=N.new("ShaderNodeBump"); b.inputs["Distance"].default_value=.010; b.inputs["Strength"].default_value=.6; LL(nz.outputs[0],b.inputs["Height"]); LL(b.outputs[0],N["Principled BSDF"].inputs["Normal"]); return m
furmat("furH",(.56,.27,.095),(.27,.105,.030)); furmat("maneH",(.24,.095,.028),(.085,.030,.010),40)
for a,b in(("dFur","furH"),("dMane","maneH"),("dGold","goldm"),("dRed","dred"),("dMar","marig")): dusted(a,b)
def hand_(skin,k,kind="hold",s=1.0):
    """small fused hand for whole figures, wrist at the origin, fingers down (-z), palm towards the body; kind hold, flat, fist"""
    c={"flat":(.05,.05,.05),"hold":(.55,.75,.55),"fist":(1.25,1.45,1.0)}[kind]; P=[el((0,.0,-.045),.043,(.62,1.05,1.15)),el((0,.0,-.0),.036)]
    for i in range(4):
        y=-.034+.0225*i; p=Vector((0,y,-.082)); a=0; Q=[tuple(p+Vector((0,0,.02))),tuple(p)]
        for L_,b in zip((.034,.026,.020),c): a+=b; p=p+Vector((-k*math.sin(a)*L_,0,-math.cos(a)*L_)); Q.append(tuple(p))
        P.append(tb(Q,.0135,.0100,4,10))
    P.append(tb([(0,.030,-.030),(-k*.018,.056,-.055),(-k*.034,.060,-.080)],.0145,.0105,4,10)); o=sculpt("hd",P,skin,.0045,3); o.scale=(s,)*3; return o
def muscles(name,skin,big=1.0,gold="goldm",handk=("hold","hold"),fur=True):
    """back, arms, neck without head and legs; front +y; g[shL,elL,shR,elR,waL..]"""
    e=empty(name); g={"root":e}; b=big
    P=[el((0,0,.96),.165,(1.05,.80,.9)),el((0,0,1.09),.150*(.6+.4*b),(1.06,.78,1.0)),el((0,.005,1.27),.215,(1.10*b,.72,1.0))]
    for s in(-1,1): P+=[el((s*.150*b,-.045,1.245),.110,(.85,.80,1.75),(0,s*.24,0)),el((s*.100*b,-.105,1.345),.088,(1.0,.52,1.25),(0,-s*.30,0)),el((s*.046,-.098,1.105),.046,(.85,.9,3.0)),el((s*.095*b,-.030,1.470),.085,(1.55,.80,.62),(0,s*.42,0)),el((s*.09,.105,1.32),.095,(1.15,.55,.85)),el((s*.205*b,-.01,1.405),.100,(1.1,.95,.95)),el((s*.255*b,-.012,1.375),.082)]
    P+=[tb([(0,-.02,1.40),(0,-.005,1.56),(0,.0,1.64)],[.092*(.5+.5*b),.075,.075])]
    tq=sculpt(name+"T",P,skin,.011,6); tq.parent=e; g["torso"]=tq
    for s,k,hk in((-1,"L",handk[0]),(1,"R",handk[1])):
        sh=empty(name+"sh"+k,(s*.262*b,-.005,1.425)); el_=empty(name+"el"+k,(0,0,-.300)); wa=empty(name+"wa"+k,(0,0,-.262)); w=.55+.45*b
        u=sculpt("ua",[el((0,0,.0),.088*w,(1,1,1.05)),el((s*.010,0,-.065),.082*w,(.95,.95,1.5)),el((-s*.004,.026,-.150),.070*w,(1,1,1.7)),el((0,-.026,-.170),.066*w,(1,1,1.7)),tb([(0,0,-.03),(0,0,-.30)],.066*w,.056*w)],skin,.010,5); u.parent=sh
        f=sculpt("fa",[el((0,0,0),.056*w),el((s*.010,.004,-.075),.062*w,(1,1,1.6)),tb([(0,0,0),(0,0,-.14),(0,0,-.265)],[.054*w,.050*w,.034*w])],skin,.009,5); f.parent=el_
        h=hand_(skin,s,hk,1.12*w); h.parent=wa; wa.parent=el_; el_.parent=sh; sh.parent=e
        parent([lathe("al",[(.064*w,-.026),(.087*w,-.020),(.091*w,-.004),(.087*w,.012),(.066*w,.018)],gold,(0,0,-.185),n=36)],sh)
        parent([lathe("br",[(.036*w,-.034),(.050*w,-.028),(.053*w,0),(.056*w,.030),(.044*w,.036)],gold,(0,0,-.215),n=32)]+[ball("bg",(.052*w*math.cos(a),.052*w*math.sin(a),-.215),.008,"dred",seg=10) for a in[i*math.pi/4 for i in range(8)]],el_)
        g["sh"+k],g["el"+k],g["wa"+k]=sh,el_,wa
    hd=empty(name+"H",(0,.0,1.665)); hd.parent=e; g["head"]=hd; return g
def dhoti(m,r=.205,z0=.44,z1=.98,flare=.055,folds=17,sy=.80,seed=0):
    n=150; rows=[]
    for k in range(18):
        w=k/17; z=z1+(z0-z1)*w; rr=lambda a:(.176+(r-.176)*math.sin(min(1,w*2.2)*math.pi/2)+flare*w**1.6)+(.004+.016*w)*math.sin(folds*a+1.4*math.sin(2*a+seed))+.006*w*math.sin(37*a); rows.append([(rr(a)*math.cos(a),sy*rr(a)*math.sin(a),z+.022*w*math.sin(3*a+1)) for a in[2*math.pi*i/n for i in range(n+1)]])
    return strip_mesh("dh",rows,m,.007),[[(x*1.012,y*1.014,z+dz) for x,y,z in rows[-1]] for dz in(.004,.028,.034,.040)]
def leg(skin,s,gold,w=1.0,feet=True):
    P=[tb([(0,0,.10),(0,-.02,-.12),(0,-.03,-.22),(0,.0,-.38)],[.082*w,.066*w,.070*w,.045*w]),el((0,-.032,-.17),.056*w,(1,1,1.6)),el((0,.038,-.440),.045,(1.05,1.85,.80)),el((0,.092,-.452),.040,(1.12,1.0,.62)),el((0,-.025,-.435),.042)]+[tb([(s*(-.034+.0185*k),.112,-.450),(s*(-.038+.0205*k),.150-.007*k,-.457),(s*(-.039+.0212*k),.178-.009*k,-.466)],.0165 if k==0 else .0122,.0118 if k==0 else .0095,4,10) for k in range(5)]
    o=sculpt("lg",P,skin,.0055,3); return [o,lathe("ak",[(.044*w,-.016),(.060*w,-.010),(.062*w,0),(.060*w,.010),(.044*w,.016)],gold,(0,.0,-.375),n=32)]
def hanuman2(name="HN",hands=("hold","hold"),tail_=None,dust=True,crown=True,garl=False):
    """seen from behind: broad furry back, mane, gold crown, red dhoti, tail; front +y, 2.05 m"""
    F,MA,GO,RD=("dFur","dMane","dGold","dRed") if dust else ("furH","maneH","goldm","dred"); g=muscles(name,F,1.18,GO,hands); e=g["root"]; P=[]
    d,h=dhoti(RD,.225); P+=[d,strip_mesh("hm",h,GO,.004)]; P+=[lathe("bt",[(.170,.945),(.194,.950),(.200,.975),(.196,1.000),(.172,1.008)],GO,sy=.80,n=60)]+[ball("bg",(.199*math.cos(a),.199*.80*math.sin(a),.976),.012,RD,seg=10) for a in[i*math.pi/9 for i in range(18)]]
    P+=[strip_mesh("ss",[[(x0+(u-.5)*.085*(1+w*.5),-.165-.035*w-.010*math.sin(u*9+w*4),.965-.40*w) for u in[i/8 for i in range(9)]] for w in[j/10 for j in range(11)]],GO if x0>0 else RD,.006) for x0 in(-.045,.050)]
    for s,k in((-1,"L"),(1,"R")): q=empty(name+"lg"+k,(s*.115,0,.52)); parent(leg(F,s,GO,1.12),q); q.parent=e; g["leg"+k]=q
    P+=[lathe("nk",[(.088,1.500),(.128,1.490),(.142,1.470),(.140,1.455),(.110,1.450)],GO,sy=.86,n=48)]
    if garl: P+=[ball("gl",(.215*math.sin(a),-.150+.0*a if abs(a)<1.0 else -.150+.17*(abs(a)-1.0),1.485-.235*(math.cos(a)) if abs(a)<1.57 else 1.485),.030,"dMar" if dust else "marig",seg=10) for a in[-1.5+3.0*i/20 for i in range(21)]]
    parent(P,e); H=g["head"]
    sk=sculpt("hd",[el((0,-.005,.075),.118,(1,1.02,1.05)),el((0,.085,.030),.070,(1.1,1,.82)),el((0,.0,-.01),.085)]+[el((s*.055,.075,.045),.05) for s in(-1,1)],F,.009,4); hp=[sk]
    q=random.Random(4)
    for i in range(46):
        a=-math.pi/2+(-1.28+2.56*i/45); r0=.112; l=.235*(1-.32*abs(math.sin(a+math.pi/2)))+q.uniform(-.02,.02); out=.055+.02*q.random(); x,y=math.cos(a),math.sin(a); hp.append(tb([(r0*x,r0*y,.155),((r0+.030)*x,(r0+.030)*y,.09),((r0+out)*x+q.uniform(-.01,.01),(r0+out*.9)*y,.02),((r0+out*1.05)*x+q.uniform(-.02,.02),(r0+out*.80)*y,.13-l)],[.020,.026,.022,.004],None,4,9)); hp[-1].data.materials.append(M[MA]); smooth(hp[-1])
    hp+=[sculpt("er",[el((s*.128,.018,.090),.040,(.42,.95,1.25)),el((s*.132,.014,.128),.020,(.5,.9,1.3))],F,.005,2) for s in(-1,1)]+[lathe("eg",[(.010,-.032),(.026,-.022),(.030,-.008),(.012,.004)],GO,(s*.142,.020,.045),n=20) for s in(-1,1)]
    if crown=="low":
        hp+=[lathe("cr",[(.112,.120),(.131,.124),(.136,.138),(.133,.156),(.120,.162)],GO,sy=1.03,n=56)]+[ball("gm",(.136*math.cos(a),.140*math.sin(a),.140),.0125 if i%2 else .009,RD if i%2 else GO,seg=12) for i,a in enumerate([k*math.pi/12 for k in range(24)])]+[plate("lf",[[(-.024,0),(-.028,.024),(0,.066),(.028,.024),(.024,0)]],.008,GO,(.126*math.cos(a),.130*math.sin(a),.156),.002,rot=(math.pi/2-.10,0,a+math.pi/2)) for a in[k*math.pi/6 for k in range(12)]]
        hp+=[sculpt("tk",[el((0,-.01,.215),.066,(1,1,.9)),el((0,-.012,.275),.050,(1,1,1.1))],MA,.007,3),lathe("tr",[(.040,-.012),(.058,-.008),(.060,.004),(.042,.012)],GO,(0,-.012,.243),n=28)]
    elif crown:
        hp+=[lathe("cr",[(.112,.128),(.133,.132),(.139,.150),(.135,.172),(.124,.182),(.126,.215),(.137,.232),(.130,.250),(.108,.290),(.113,.302),(.100,.318),(.066,.372),(.071,.384),(.052,.404),(.022,.440),(.032,.456),(.010,.500),(.002,.515)],GO,sy=1.03,n=56)]+[ball("gm",(.138*math.cos(a),.142*math.sin(a),.151),.0125 if i%2 else .009,RD if i%2 else GO,seg=12) for i,a in enumerate([k*math.pi/12 for k in range(24)])]+[plate("lf",[[(-.026,0),(-.030,.030),(0,.085),(.030,.030),(.026,0)]],.008,GO,(.127*math.cos(a),.131*math.sin(a),.176),.002,rot=(math.pi/2-.10,0,a+math.pi/2)) for a in[k*math.pi/6 for k in range(12)]]
    parent(hp,H)
    if tail_ is not False:
        T=tail_ or [(0,-.13,.98),(.02,-.30,.86),(.05,-.50,.80),(.10,-.66,.90),(.16,-.70,1.12),(.17,-.62,1.34),(.10,-.52,1.46),(.02,-.50,1.40),(.02,-.52,1.31)]; t=mktail(T,F,MA); t.parent=e; g["tail"]=t
    return g
def tailmesh(T,k=8,r=.040):
    Q=crom(T,k); n=len(Q); v=[];f=[]; tube(v,f,Q,r,14,.030); return v,f
def mktail(T,F="dFur",MA="dMane",r=.040):
    v,f=tailmesh(T,8,r); o=mesh_("TL",v,f,F); return o

def ik2(side,t,l1=.300,l2=.345,b=1.18,sw=.9,k=1.0):
    """shoulder and elbow angles of hanuman2/muscles so that the hand reaches t (own space, front +y); k = arm scale"""
    from mathutils import Quaternion
    sx=-1 if side=="L" else 1; T=(Vector(t)-Vector((sx*.262*b,-.005,1.425)))/k; d=min(l1+l2-.004,max(.14,T.length)); e=math.acos(max(-1,min(1,(d*d-l1*l1-l2*l2)/(2*l1*l2)))); u=Vector((0,0,-l1)); h=u+Euler((e,0,0)).to_matrix()@Vector((0,0,-l2)); q=h.rotation_difference(T); best=None
    for i in range(72):
        w=Quaternion(T.normalized(),2*math.pi*i/72)@q; el_=w@u; sc=-el_.z*1.0+sx*el_.x*sw-abs(el_.y)*.2
        if best is None or sc>best[0]: best=(sc,w)
    return tuple(best[1].to_euler("XYZ")),e
def arms(g,L,sw=.9,k=1.0,b=1.18):
    """L=[(t,left target,right target)]"""
    for i,s in((1,"L"),(2,"R")):
        X=near([(x[0],ik2(s,x[i],sw=sw,k=k,b=b)) for x in L]); keys(g["sh"+s],"rotation_euler",[(t,a) for t,a,e in X]); keys(g["el"+s],"rotation_euler",[(t,(e,0,0)) for t,a,e in X])
def morphtail(g,TA,TB,keys_,F="dFur",r=.040):
    """tail that goes from shape TA to shape TB: keys_=[(t,0..1)]"""
    e=g["root"]; bpy.data.objects.remove(g["tail"]); va,f=tailmesh(TA,8,r); vb,_=tailmesh(TB,8,r); o=mesh_("TL",va,f,F); o.shape_key_add(name="a"); k=o.shape_key_add(name="b"); [setattr(d,"co",c) for d,c in zip(k.data,vb)]
    for t,v in keys_: k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
    o.parent=e; g["tail"]=o; return o
SKINS=[(.40,.22,.13),(.30,.155,.085),(.50,.30,.18),(.36,.20,.12)]
for i,c in enumerate(SKINS): m_("skC%d"%i,c,.5,Subsurface_Weight=.08)
for n,c in dict(cGr=(.04,.28,.16),cBl=(.05,.13,.42),cYe=(.80,.44,.05),cPu=(.27,.05,.25),cWh=(.78,.73,.62),cTe=(.03,.30,.32),cRo=(.60,.09,.14)).items(): fabric_(n,c)
def skygrad(n,lo,hi,st,z0,z1):
    """glowing sky that changes colour with the height"""
    m=M[n]=mat(n,lo,1); N,LL=nodes(m); g=N.new("ShaderNodeNewGeometry"); sx=N.new("ShaderNodeSeparateXYZ"); LL(g.outputs["Position"],sx.inputs[0]); mr=N.new("ShaderNodeMapRange"); mr.inputs[1].default_value=z0; mr.inputs[2].default_value=z1; LL(sx.outputs[2],mr.inputs[0]); rp=N.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color=(*lo,1); rp.color_ramp.elements[1].color=(*hi,1); LL(mr.outputs[0],rp.inputs[0]); B=next(n for n in N if n.type=="BSDF_PRINCIPLED"); B.inputs["Base Color"].default_value=(0,0,0,1); LL(rp.outputs[0],B.inputs["Emission Color"]); B.inputs["Emission Strength"].default_value=st; return m
def flame(s=1.0):
    """soft flame, foot at the origin, about .11 s high"""
    e=empty("flm"); P=[lathe("fo",[(.002,-.004)]+[(.0195*s*math.sin(math.pi*min(1,(k/14)**.62))**1.0*(1-.25*k/14)+.0006,.112*s*k/14) for k in range(1,14)]+[(.0004,.114*s)],"flO",n=20),lathe("fi",[(.002,.0)]+[(.0105*s*math.sin(math.pi*min(1,(k/12)**.66))+.0005,.004+.066*s*k/12) for k in range(1,12)]+[(.0004,.072*s)],"flI",n=16)]
    for o in P: o.visible_shadow=False
    P[1].location=(0,-.0125*s,0); parent(P,e); return e
m_("flO",(1,.3,.03),.6,Emission_Color=(1,.15,.002,1),Emission_Strength=1.0); m_("flI",(1,.7,.25),.6,Emission_Color=(1,.44,.04,1),Emission_Strength=1.6)
def diya2(loc,s=1.0,q=random.Random(3)):
    e=empty("DI",loc); f=flame(1.0); f.location=(.0,-.004,.026); parent([lathe("db",[(.03,0),(.055,.012),(.072,.035),(.066,.036),(.045,.018),(.004,.014)],"clay",n=28),cyl("oil",(0,0,.027),.056,.004,"goldc",bev=0)],e); f.parent=e; e.scale=(s,)*3; e["f"]=0
    for k in range(0,49*FPS,4): f.scale=(1,1,q.uniform(.86,1.16)); f.rotation_euler=(q.uniform(-.10,.10),q.uniform(-.12,.12),0); f.keyframe_insert("scale",frame=1+k); f.keyframe_insert("rotation_euler",frame=1+k)
    return e
m_("moust",(.030,.018,.012),.8); m_("mouth",(.12,.010,.010),.6); m_("greyb",(.62,.60,.56),.9)
def courtier(name,i,laugh=True):
    """man of the court: turban, moustache, laughing eyes; front +y"""
    J=("cGr","cBl","cRo","cPu","cTe","cYe")[i%6]; T_=("cYe","cRo","cWh","cTe","cYe","cPu")[i%6]; D_=("cWh","cYe","cWh","cYe","cWh","cBl")[i%6]; sk="skC%d"%(i%4); g=figure(name,J,D_,"none_",shoe=sk); e=g["root"]; reskin(e,sk); H=g["head"]; hr="greyb" if i%5==3 else "moust"
    P=[lathe("sk",[(.225,.42),(.232,.43),(.222,.62),(.205,.80),(.186,.95)],J,sy=.80,n=44),lathe("hm",[(.228,.415),(.240,.425),(.236,.46),(.226,.465)],"goldm",sy=.80,n=44),lathe("bl",[(.182,.945),(.197,.950),(.197,.995),(.182,1.0)],T_,sy=.76,n=40),lathe("nk",[(.085,1.455),(.118,1.44),(.124,1.42),(.095,1.41)],"goldm",sy=.8,n=36)]
    P+=[strip_mesh("sc",[[(-.185+.37*w+.05*(u-.5),(.150+.02*math.sin(w*3.1))*(1 if 1 else 0),1.40-.36*w+.085*(u-.5)) for u in[k/5 for k in range(6)]] for w in[k/10 for k in range(11)]],T_,.008)]; parent(P,e)
    hp=[lathe("tu",[(.100,.118),(.128,.128),(.142,.155),(.146,.185),(.134,.215),(.105,.240),(.060,.256),(.005,.262)],T_,sy=1.08,n=40)]+[rope("tw",[(.142*math.cos(a+s),.150*math.sin(a+s),.150+.030*math.sin(a+s*2)+.018*s) for a in[k*2*math.pi/16 for k in range(17)]],.017,.017,T_) for s in(0,1.1,2.2)]+[ball("jw",(0,.156,.188),.018,"dred",(1,.6,1.3),12),lathe("jr",[(.018,-.004),(.026,0),(.018,.004)],"goldm",(0,.152,.188),rot=(math.pi/2,0,0),n=18),ball("nz",(0,.108,.088),.019,sk,(.9,1.0,1.15),12)]+[ball("er",(s*.098,.0,.092),.022,sk,(.5,1,1.3),12) for s in(-1,1)]
    for s in(-1,1):
        if laugh: hp.append(curve("ey",[(s*(.018+.042*k/6),.101-.012*(k/6),.116+.013*math.sin(math.pi*k/6)) for k in range(7)],.0042,"ink"))
        else: hp.append(curve("ey",[(s*(.018+.042*k/6),.101-.012*(k/6),.112-.007*math.sin(math.pi*k/6)) for k in range(7)],.0040,"ink"))
        hp.append(curve("br",[(s*(.014+.052*k/5),.106-.020*(k/5),.143+.008*math.sin(math.pi*k/5)-(0 if laugh else .004*(1-k/5))) for k in range(6)],.0060,hr)); hp.append(rope("mo",[(s*.004,.120,.064),(s*.030,.118,.058),(s*.060,.096,.066),(s*.074,.080,.084)],.0125,.003,hr))
    if laugh: hp.append(ball("mu",(0,.092,.030),.036,"mouth",(1.15,.52,.88),16)); hp.append(ball("te",(0,.106,.046),.024,"signw",(1.2,.32,.30),12))
    if i%3==1: hp.append(ball("bd",(0,.062,.005),.066,hr,(1.0,.75,.85),18))
    parent(hp,H); return g

m_("skinB",(.075,.190,.400),.42,Subsurface_Weight=.12); m_("lash",(.010,.012,.030),.6); m_("lipB",(.30,.085,.13),.5)
def ramface(F="skinB"):
    """calm face like a carved statue: closed lids, no eyeballs; front +y, middle at (0,0,.055)"""
    P=[el((0,.0,.062),.108,(.92,1.0,1.12)),el((0,.030,-.012),.066,(1.0,1.05,.9)),el((0,.078,-.046),.022,(1.25,.9,.9)),tb([(0,.102,.090),(0,.114,.058),(0,.122,.034)],[.010,.0125,.0160],None,5,12)]+[el((s*.011,.112,.032),.0095) for s in(-1,1)]+[el((s*.046,.072,.030),.031,(1,.8,1.15)) for s in(-1,1)]+[el((s*.040,.088,.076),.0195,(1.25,.62,.80)) for s in(-1,1)]+[el((0,.098,.000),.0145,(1.7,.8,.75)),tb([(-.055,.080,.102),(0,.104,.104),(.055,.080,.102)],.009,.009,5,10)]
    o=sculpt("fce",P,F,.0045,4); Q=[o]
    for s in(-1,1):
        Q.append(curve("la",[(s*(.018+.046*k/8),.1045-.020*(k/8)**2+.0005,.0725-.0085*math.sin(math.pi*k/8)+.004*(k/8)) for k in range(9)],.0021,"lash")); Q.append(curve("bw",[(s*(.012+.060*k/8),.1130-.030*(k/8)**1.7,.1055+.0095*math.sin(math.pi*(k/8)**.8)) for k in range(9)],.0030,"lash"))
    Q+=[curve("lp",[(-.024+.006*k,.1125-.004*abs(k-4)/4,.0015+.0040*((k-4)/4)**2) for k in range(9)],.0030,"lipB"),curve("tl",[(-.0085,.1075,.150),(-.0085,.1125,.122),(-.004,.1135,.113),(.004,.1135,.113),(.0085,.1125,.122),(.0085,.1075,.150)],.0022,"goldp"),curve("t2",[(0,.1080,.148),(0,.1135,.120)],.0024,"dred")]; return Q
