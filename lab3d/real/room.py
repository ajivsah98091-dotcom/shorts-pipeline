"""rooms and small things (exec after base.py): lathe shapes, walls, tables, chairs, cups, lamps, sitting people"""
import bmesh
def lathe(name,prof,m,n=40,loc=(0,0,0),parent=None):
    """prof: list of (radius,height)"""
    v=[];f=[]
    for r,z in prof: v+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for j in range(len(prof)-1): f+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new(name,me); C.objects.link(o); o.location=loc; o.parent=parent; e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=math.radians(38); return o
def rod(m,a,b,r,parent=None,v=16):
    a,b=Vector(a),Vector(b); d=b-a; o=lathe("rod",[(0,0),(r,0),(r,d.length),(0,d.length)],m,v,a,parent); o.rotation_euler=d.to_track_quat("Z","Y").to_euler(); return o
def empty(name,loc=(0,0,0),parent=None): e=bpy.data.objects.new(name,None); C.objects.link(e); e.location=loc; e.parent=parent; return e
china=pm("china",(.82,.79,.72),.18); coffee=pm("coffee",(.035,.014,.006),.12); darkw=ph.tex(["dark_wood","wood_table_001","rosewood_veneer1"],1.0,tint=(.55,.38,.28),rough=-.15); marble=pm("marble",(.70,.67,.60),.16)
parq=ph.tex(["herringbone_parquet","wood_floor","old_wood_floor"],1.8,tint=(.62,.48,.36),rough=-.12); paperw=ph.tex(["beige_wall_001","plastered_wall"],2.6,tint=(.50,.44,.27),bump=.25); brass=pm("brass",(.72,.48,.18),.28,Metallic=1.0); opal=pm("opal",(1,.8,.5),.4,Emission_Color=(1,.62,.28,1),Emission_Strength=5.5); paper=pm("paper",(.70,.63,.47),.9); ink=pm("ink",(.03,.025,.02),.7); mirror=pm("mirror",(.75,.72,.66),.04,Metallic=1.0); day=pm("day",(1,.95,.85),.9,Emission_Color=(1,.90,.74,1),Emission_Strength=1.15)
n_=marble.node_tree; t_=n_.nodes.new("ShaderNodeTexCoord"); w_=n_.nodes.new("ShaderNodeTexNoise"); w_.inputs["Scale"].default_value=5; w_.inputs["Detail"].default_value=12; w_.inputs["Distortion"].default_value=1.6; r_=n_.nodes.new("ShaderNodeValToRGB"); e_=r_.color_ramp.elements; e_[0].position=.47; e_[0].color=(.66,.63,.56,1); e_[1].position=.53; e_[1].color=(.68,.65,.58,1); q_=e_.new(.50); q_.color=(.40,.38,.34,1); n_.links.new(t_.outputs["Object"],w_.inputs[0]); n_.links.new(w_.outputs[0],r_.inputs[0]); n_.links.new(r_.outputs[0],n_.nodes["Principled BSDF"].inputs["Base Color"])
MAT.update(darkw=darkw,marble=marble,parq=parq,paperw=paperw,brass=brass,paper=paper,mirror=mirror,day=day,china=china)
for q in list(bpy.data.materials)+list(bpy.data.images): q.use_fake_user=True
def cup(name="cup",parent=None,full=True):
    e=empty(name,parent=parent); lathe("saucer",[(0,.004),(.035,.004),(.040,.000),(.072,.013),(.075,.016),(.071,.016),(.036,.006),(0,.006)],china,48,parent=e)
    c=empty(name+"c",(0,0,.006),e); lathe("cupb",[(0,.0),(.020,.0),(.022,.004),(.030,.014),(.037,.034),(.041,.058),(.039,.058),(.035,.035),(.028,.016),(0,.010)],china,48,parent=c)
    if full: lathe("cof",[(0,.047),(.0375,.047)],coffee,32,parent=c)
    bpy.ops.mesh.primitive_torus_add(major_radius=.016,minor_radius=.0035,location=(-.050,0,.033),rotation=(math.pi/2,0,0)); h=bpy.context.object; h.data.materials.append(china); h.parent=c; [setattr(p,"use_smooth",True) for p in h.data.polygons]
    return e,c
def rtable(x,y,r=.38,h=.74):
    e=empty("rt",(x,y,0)); lathe("top",[(0,h-.028),(r-.01,h-.028),(r,h-.02),(r,h-.006),(r-.006,h),(0,h)],marble,64,parent=e); lathe("leg",[(.0,.0),(.24,.0),(.24,.03),(.08,.07),(.035,.14),(.028,.40),(.040,.46),(.028,.52),(.032,.66),(.10,h-.028)],MAT["iron"],32,parent=e); return e
def chair(x,y,rot=0,seat=.46):
    """sitting person looks towards -Y when rot = 0"""
    e=empty("chair",(x,y,0)); e.rotation_euler=(0,0,math.radians(rot)); lathe("seat",[(0,seat-.04),(.20,seat-.04),(.215,seat-.02),(.20,seat),(0,seat-.004)],darkw,40,parent=e)
    for a in(-1,1):
        rod(darkw,(a*.15,-.14,seat-.03),(a*.18,-.18,0),.015,e); rod(darkw,(a*.16,.15,seat-.03),(a*.18,.21,0),.015,e); rod(darkw,(a*.17,.17,seat-.03),(a*.17,.27,seat+.36),.013,e)
    pts=[(.17*math.cos(math.pi*i/8),.27+.012*math.sin(math.pi*i/8),seat+.36+.13*math.sin(math.pi*i/8)) for i in range(9)]
    for a,b in zip(pts,pts[1:]): rod(darkw,a,b,.013,e)
    pts=[(.10*math.cos(math.pi*i/6),.255,seat+.24+.13*math.sin(math.pi*i/6)) for i in range(7)]
    for a,b in zip(pts,pts[1:]): rod(darkw,a,b,.009,e)
    return e
def pendant(x,y,z,top,power=55,r=.13):
    rod(brass,(x,y,z+r),(x,y,top),.008); lathe("globe",[(r*math.sin(math.pi*i/14),-r*math.cos(math.pi*i/14)) for i in range(15)],opal,32,(x,y,z)).visible_shadow=False; lathe("capb",[(0,.02),(.05,.0),(.055,-.02)],brass,24,(x,y,z+r))
    l=bpy.data.lights.new("pl","POINT"); l.energy=power; l.color=(1,.66,.36); l.shadow_soft_size=r; o=bpy.data.objects.new("pl",l); o.location=(x,y,z); C.objects.link(o)
def bottle(x,y,z,r=.036,h=.28,col=(.03,.09,.04)):
    m=bpy.data.materials.get("bt%s"%(col,)) or pm("bt%s"%(col,),col,.12,Specular_IOR_Level=.8); lathe("bot",[(0,0),(r,0),(r,h*.58),(r*.8,h*.68),(r*.34,h*.76),(r*.34,h*.97),(r*.40,h),(0,h)],m,20,(x,y,z)); lathe("lab",[(r+.0012,h*.18),(r+.0012,h*.45)],paper,20,(x,y,z))
def daylight(loc,tgt,e=380,size=2.2,col=(1,.90,.76)): return fill(loc,tgt,e,size,col)
def sit(a,f,x,y,face=0,seat=.46,lean=4,head=(0,0,0),armL=(40,22,-70,30),armR=(40,22,-70,30),twist=0,feet=.40,hip=0,neck=0,side=0):
    """hips land on a chair of this height"""
    a.pose(f,x,y,face,z=0,drop=a.hip.z-(seat+.085),hip=hip,feet=((feet,0,0),(feet-.06,0,0)),bend=(lean,lean*.8,lean*.6),twist=twist,side=side,neck=neck,head=head,armL=armL,armR=armR,spread=7)
def at(o,f,loc=None,rot=None):
    if loc is not None: o.location=loc; o.keyframe_insert("location",frame=f)
    if rot is not None: o.rotation_euler=[math.radians(q) for q in rot]; o.keyframe_insert("rotation_euler",frame=f)
def tv(t,*k): return Vector([tr(t,*[(a,v[i]) for a,v in k]) for i in range(3)])
def point(a,side,f,g=70):
    """fist with the index finger out"""
    a.curl(side,g,f); ax=a.__dict__["curlax_"+side]; [a.rot(f"index_0{j}_{side}",f,(ax,6)) for j in(1,2,3)]
# ---------- bread, bundles on a heap, counters ----------
def bread_mat():
    m=bpy.data.materials.new("bread"); m.use_nodes=True; n=m.node_tree; b=n.nodes["Principled BSDF"]; L=n.links.new; tc=n.nodes.new("ShaderNodeTexCoord"); no=n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=14; no.inputs["Detail"].default_value=8; cr=n.nodes.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].position=.32; e[0].color=(.13,.045,.012,1); e[1].position=.72; e[1].color=(.46,.21,.07,1)
    L(tc.outputs["Object"],no.inputs[0]); L(no.outputs[0],cr.inputs[0]); at_=n.nodes.new("ShaderNodeAttribute"); at_.attribute_name="cut"; mx=n.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.inputs[7].default_value=(.74,.55,.33,1); L(at_.outputs["Fac"],mx.inputs[0]); L(cr.outputs[0],mx.inputs[6]); L(mx.outputs[2],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.62
    n2=n.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=60; bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; bp.inputs["Distance"].default_value=.004; L(tc.outputs["Object"],n2.inputs[0]); L(n2.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); m.use_fake_user=True; return m
def grey(b,sat=.10,val=3.6):
    """white-grey hair"""
    for o in b.parent.children_recursive:
        if o.type=="MESH" and any(k in o.name.lower() for k in("short0","bob0","eyebrow")):
            for m in o.data.materials:
                n=m.node_tree; b_=[x for x in n.nodes if x.type=="BSDF_PRINCIPLED"]
                if not b_: continue
                i=b_[0].inputs["Base Color"]; h=n.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=sat; h.inputs["Value"].default_value=val
                if i.links: n.links.new(i.links[0].from_socket,h.inputs["Color"])
                else: h.inputs["Color"].default_value=i.default_value
                n.links.new(h.outputs[0],i)
BR=bread_mat()
def loafmesh(a=.165,b=.082,c=.075):
    me=bpy.data.meshes.new("loaf"); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=72,v_segments=40,radius=1); cu=[]
    for v in bm.verts:
        x,y,z=v.co; k=max(0,1-min(abs(((x*3.1+y*.9)+.5)%1-.5)/.16,1)); top=max(0,z-.25)/.75; cut=k*min(1,top*2.2)*(1 if abs(x)<.72 else 0)
        s=1-.10*cut+.03*math.sin(5*x+2*y)*math.sin(4*y); sx=math.copysign(abs(x)**.86,x); v.co=(a*sx*s,b*y*s*(1-.12*x*x),(c*z*s if z>0 else c*.42*z)+c*.42); cu.append(min(1,cut*1.5))
    bm.to_mesh(me); bm.free(); at_=me.attributes.new("cut","FLOAT","POINT"); [setattr(at_.data[i],"value",q) for i,q in enumerate(cu)]; me.materials.append(BR); me.use_fake_user=True
    for p in me.polygons: p.use_smooth=True
    return me
LO=loafmesh()
def loaf(loc=(0,0,0),rot=0,sc=1,parent=None): o=bpy.data.objects.new("loaf",LO); C.objects.link(o); o.location=loc; o.rotation_euler=(0,0,rot); o.scale=(sc,)*3; o.parent=parent; return o
def heap(n,name="heap",sx=.30,sy=.16,lay=.034,r=random.Random(8),parent=None,top_=6):
    """a messy pile of bundles on a table, highest in the middle"""
    e=empty(name,parent=parent); cnt={}
    for i in range(n):
        x,y=max(-sx,min(sx,r.gauss(0,sx*.5))),max(-sy,min(sy,r.gauss(0,sy*.5))); c=(round(x/.15),round(y/.10)); k=cnt.get(c,0)
        for _ in range(12):      # not higher than a hill
            if k<max(1,round(top_*(1-.55*abs(c[0]*.15)/sx-.35*abs(c[1]*.10)/sy))): break
            c=(max(-round(sx/.15)-1,min(round(sx/.15)+1,c[0]+r.choice((-1,1)))),max(-1,min(1,c[1]+r.choice((-1,0,1))))); k=cnt.get(c,0)
        cnt[c]=k+1; o=bpy.data.objects.new("hb",bme); C.objects.link(o); o.parent=e; o.location=(c[0]*.15+r.gauss(0,.02),c[1]*.10+r.gauss(0,.012),.018+lay*k); o.rotation_euler=(r.gauss(0,.05),r.gauss(0,.05),r.gauss(0,.35)+(math.pi/2 if r.random()<.2 else 0))
    return e
def counter(ox,oy,w=2.6,h=.98,top="darkw",m="darkw"):
    K=Mesh(); K.box(m,ox-w/2,ox+w/2,oy-.26,oy+.26,0,h-.04); K.box(top,ox-w/2-.05,ox+w/2+.05,oy-.32,oy+.32,h-.04,h)
    for i in range(int(w/.65)): x=ox-w/2+.06+i*.65; [K.box(m,x,x+.53,oy+s*.262-.012,oy+s*.262+.012,.14,h-.14) for s in(-1,1)]
    K.done(.008); return h
def pic(fn,name,rough=.9):
    i=bpy.data.images.load(fn); m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; t=n.nodes.new("ShaderNodeTexImage"); t.image=i; n.links.new(t.outputs[0],n.nodes["Principled BSDF"].inputs["Base Color"]); n.nodes["Principled BSDF"].inputs["Roughness"].default_value=rough; m.use_fake_user=i.use_fake_user=True; return m
def sheet(name,w,h,m,wave=.004,g=10):
    me=bpy.data.meshes.new(name); me.from_pydata([(-w/2+w*i/g,-h/2+h*j/g,wave*math.sin(3.1*i/g+.4*j)) for j in range(g+1) for i in range(g+1)],[],[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(g) for i in range(g)]); uv=me.uv_layers.new(); me.materials.append(m); me.use_fake_user=True
    for p in me.polygons:
        p.use_smooth=True
        for l_ in p.loop_indices: q=me.vertices[me.loops[l_].vertex_index].co; uv.data[l_].uv=((q.x+w/2)/w,(q.y+h/2)/h)
    o=bpy.data.objects.new(name,me); C.objects.link(o); return o
FO=lambda s,b="-Bold":ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf"%b,s)
def back(ox,y,wall="paperw",win=((-1.6,1.5),(.9,1.5)),door=None,h=3.4,x0=-3.6,x1=3.6,floor="parq"):
    """back wall at y with bright windows (x from, width), floor, ceiling, side walls"""
    K=Mesh(); K.box(floor,ox+x0,ox+x1,y-7,y+.1,-.05,0); K.box("curtain",ox+x0,ox+x1,y-4.2,y+.1,h,h+.1); cur=x0
    for a,w in sorted(win):
        K.box(wall,ox+cur,ox+a,y,y+.12,0,h); K.box("darkw",ox+a,ox+a+w,y,y+.12,0,.85); K.box(wall,ox+a,ox+a+w,y,y+.12,2.75,h); K.box("day",ox+a,ox+a+w,y+.16,y+.18,.85,2.75)
        for q in(0,w/2-.03,w-.06): K.box("darkw",ox+a+q,ox+a+q+.06,y-.03,y+.08,.85,2.75)
        for z in(.85,2.1,2.69): K.box("darkw",ox+a,ox+a+w,y-.03,y+.08,z,z+.06)
        K.box("darkw",ox+a-.08,ox+a+w+.08,y-.14,y,.81,.86); cur=a+w
    K.box(wall,ox+cur,ox+x1,y,y+.12,0,h); K.box("darkw",ox+x0,ox+x1,y-.03,y,0,.16)
    for s in(x0,x1): K.box(wall,min(ox+s,ox+s*1.03),max(ox+s,ox+s*1.03),y-4.2,y+.1,0,h)
    K.done(.008)
