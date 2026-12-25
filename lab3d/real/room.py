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
china=pm("china",(.82,.79,.72),.18); coffee=pm("coffee",(.035,.014,.006),.12); darkw=ph.tex(["dark_wood","wood_table_001","rosewood_veneer1"],1.0,tint=(.55,.38,.28),rough=-.15); marble=ph.tex(["marble_01","marble_tiles"],1.2,tint=(.85,.83,.78),rough=-.2)
parq=ph.tex(["herringbone_parquet","wood_floor","old_wood_floor"],1.8,tint=(.62,.48,.36),rough=-.12); paperw=ph.tex(["beige_wall_001","plastered_wall"],2.6,tint=(.50,.44,.27),bump=.25); brass=pm("brass",(.72,.48,.18),.28,Metallic=1.0); opal=pm("opal",(1,.8,.5),.4,Emission_Color=(1,.62,.28,1),Emission_Strength=5.5); paper=pm("paper",(.70,.63,.47),.9); ink=pm("ink",(.03,.025,.02),.7); mirror=pm("mirror",(.75,.72,.66),.04,Metallic=1.0); day=pm("day",(1,.95,.85),.9,Emission_Color=(1,.90,.74,1),Emission_Strength=2.6)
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
