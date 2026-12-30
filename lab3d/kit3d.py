"""kit3d: reusable Blender kit for US vs Europe 3D Shorts. Use: from kit3d import *   (see GUIDE.md)
Units: metres, z up, camera looks towards +y. Times are SECONDS of the voice track; the kit converts to frames."""
import bpy, math, random, sys, json, os, glob
from mathutils import Vector
import addon_utils
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("cycles")
S=bpy.context.scene; FPS=24
S.render.fps=FPS; S.frame_start=1; WIDE=os.path.exists("spec.json") and bool(json.load(open("spec.json")).get("wide")); S.render.resolution_x,S.render.resolution_y=(1280,720) if WIDE else (720,1280)   # before anything is measured, else labels drift to the middle. "wide":true in spec.json = 16:9 (long videos, GUIDE_LONG.md)
C=S.collection
def fr(t): return int(round(t*FPS))+1

# ---------- materials ----------
def mat(name,col,rough=.6,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough
    for a,v in k.items(): b.inputs[a.replace("_"," ")].default_value=v
    return m
def bump(m,scale=300,strength=.25,dist=.002,kind="noise"):
    n=m.node_tree; b=n.nodes["Principled BSDF"]
    tc=n.nodes.new("ShaderNodeTexCoord"); t=n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=scale
    t.inputs["Detail"].default_value=4
    bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=strength; bp.inputs["Distance"].default_value=dist
    n.links.new(tc.outputs["Object"],t.inputs["Vector"]); n.links.new(t.outputs[0],bp.inputs["Height"]); n.links.new(bp.outputs[0],b.inputs["Normal"])
    return m
def fabric(name,col,scale=260,st=.3): return bump(mat(name,col,.9,Sheen_Weight=.35,Sheen_Roughness=.5),scale,st)
def wood(name,c1,c2,axis=1,rough=.42,rand=True):
    m=mat(name,c1,rough); n=m.node_tree; b=n.nodes["Principled BSDF"]
    tc=n.nodes.new("ShaderNodeTexCoord"); mp=n.nodes.new("ShaderNodeMapping")
    s=[14,14,14]; s[axis]=.9; mp.inputs["Scale"].default_value=s
    oi=n.nodes.new("ShaderNodeObjectInfo"); mul=n.nodes.new("ShaderNodeMath"); mul.operation="MULTIPLY"; mul.inputs[1].default_value=37
    n.links.new(oi.outputs["Random"],mul.inputs[0]); n.links.new(mul.outputs[0],mp.inputs["Location"])
    t=n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=2.2; t.inputs["Detail"].default_value=9; t.inputs["Distortion"].default_value=.9
    r=n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.33; r.color_ramp.elements[1].position=.68
    r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*c1,1)
    hsv=n.nodes.new("ShaderNodeHueSaturation"); mr=n.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value=.8; mr.inputs["To Max"].default_value=1.15
    n.links.new(oi.outputs["Random"],mr.inputs["Value"]); n.links.new(mr.outputs[0],hsv.inputs["Value"])
    bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.12; bp.inputs["Distance"].default_value=.002
    L=n.links.new
    L(tc.outputs["Object"],mp.inputs["Vector"]); L(mp.outputs[0],t.inputs["Vector"]); L(t.outputs[0],r.inputs[0]); L(r.outputs[0],hsv.inputs["Color"]); L(hsv.outputs[0],b.inputs["Base Color"]); L(t.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"])
    return m
M=dict(
 white=fabric("white",(.86,.85,.82)), sheet=fabric("sheet",(.50,.66,.88),500,.15), matt=fabric("matt",(.88,.86,.81),90,.5),
 navy=fabric("navy",(.03,.08,.26)), pillow=fabric("pillow",(.90,.89,.86),400,.15), linen=fabric("linen",(.74,.40,.10)), cream=fabric("cream",(.88,.84,.74)),
 grey=fabric("grey",(.30,.31,.34),160,.5), boxf=fabric("boxf",(.72,.70,.66),140,.4), tan=fabric("tan",(.46,.36,.26),160,.5),
 steel=mat("steel",(.75,.76,.78),.22,Metallic=1.0), dark=mat("dark",(.03,.03,.035),.4,Metallic=.7),
 brass=mat("brass",(.80,.58,.25),.25,Metallic=1.0),
 oak=wood("oak",(.62,.40,.21),(.42,.25,.12),1), oakx=wood("oakx",(.66,.44,.24),(.46,.28,.14),0), slat=wood("slat",(.86,.67,.42),(.70,.50,.28),0,.35),
 pine=wood("pine",(.72,.52,.31),(.52,.34,.18),0), walnut=wood("walnut",(.24,.13,.07),(.12,.06,.03),0),
 floorU=wood("floorU",(.36,.21,.11),(.22,.12,.06),1,.33), floorG=wood("floorG",(.70,.54,.37),(.55,.40,.25),1,.36),
 wallU=bump(mat("wallU",(.16,.25,.36),.9),60,.08), wallG=bump(mat("wallG",(.60,.45,.28),.9),60,.08), trim=mat("trim",(.85,.84,.80),.4),
 rugU=fabric("rugU",(.72,.68,.60),70,1), rugG=fabric("rugG",(.07,.16,.14),70,1),
 leaf=mat("leaf",(.06,.19,.06),.4,Subsurface_Weight=.1), pot=bump(mat("pot",(.75,.38,.24),.8),80,.2), soil=mat("soil",(.05,.03,.02),1),
 paper=mat("paper",(.85,.82,.75),.8), art1=mat("art1",(.70,.22,.14),.7), art2=mat("art2",(.10,.20,.33),.7), art3=mat("art3",(.86,.60,.20),.7),
)
sh=mat("shade",(.95,.86,.68),.9); sh.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,.62,.28,1); sh.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=2.2; M["shade"]=sh

# ---------- helpers ----------
def link(o,m=None):
    if o.name not in C.objects: C.objects.link(o)
    if m: o.data.materials.append(M[m])
    return o
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
def box(name,loc,dim,m,bev=.006,seg=3,rot=None):
    x,y,z=[d/2 for d in dim]
    v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update()
    o=link(bpy.data.objects.new(name,me),m); o.location=loc
    if rot: o.rotation_euler=rot
    if bev:
        b=o.modifiers.new("b","BEVEL"); b.width=min(bev,min(dim)*.49); b.segments=seg; b.limit_method="NONE"; smooth(o)
        w=o.modifiers.new("w","WEIGHTED_NORMAL")
    return o
def cyl(name,loc,r,h,m,r2=None,rot=None,n=48,bev=.004):
    r2=r if r2 is None else r2
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r2,depth=h,location=loc,rotation=rot or (0,0,0))
    o=bpy.context.object; o.name=name; o.data.materials.append(M[m]); smooth(o)
    if bev:
        b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2; b.limit_method="ANGLE"
    o.modifiers.new("w","WEIGHTED_NORMAL"); return o
def curve(name,pts,r,m,cyc=False):
    cu=bpy.data.curves.new(name,"CURVE"); cu.dimensions="3D"; cu.bevel_depth=r; cu.bevel_resolution=3
    s=cu.splines.new("POLY"); s.points.add(len(pts)-1); s.use_cyclic_u=cyc
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_smooth=True
    o=bpy.data.objects.new(name,cu); C.objects.link(o); cu.materials.append(M[m]); return o
def rrect(w,d,r,n=8):
    p=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,90),(-w/2+r,-d/2+r,180),(w/2-r,-d/2+r,270)):
        for i in range(n+1):
            a=math.radians(a0+90*i/n); p.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return p
def parent(objs,e):
    for o in objs: o.parent=e
def empty(name,loc=(0,0,0)):
    e=bpy.data.objects.new(name,None); e.location=loc; C.objects.link(e); return e
def mattress(name,cx,cy,z0,w,d,h,m="matt",tuft=True):
    e=empty(name,(cx,cy,z0)); nx,ny=int(w/.03),int(d/.03)
    o=box(name+"_b",(0,0,h/2),(w,d,h),m,.055,8)
    out=[o]
    for z in(.028,h-.028):
        c=curve(name+"_pipe",[(x,y,z) for x,y in rrect(w+.004,d+.004,.06)],.0075,"white",True); out.append(c)
    if tuft:  # quilted top: a bulged grid
        v=[];f=[]; W=w-.10; D=d-.10
        for j in range(ny+1):
            for i in range(nx+1):
                x=-W/2+W*i/nx; y=-D/2+D*j/ny
                u=(x+y)/.17; t=(x-y)/.17
                q=(abs(math.sin(math.pi*u/2))*abs(math.sin(math.pi*t/2)))**.45
                edge=min(1,min(i,nx-i,j,ny-j)/3)
                v.append((x,y,h-.004+.020*q*edge))
        for j in range(ny):
            for i in range(nx):
                a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
        me=bpy.data.meshes.new(name+"_q"); me.from_pydata(v,[],f); q=link(bpy.data.objects.new(name+"_q",me),m); smooth(q); out.append(q)
        s=q.modifiers.new("s","SUBSURF"); s.levels=s.render_levels=1
    parent(out,e); return e

# cloth objects, simulated then frozen -------------------------------------------------
sim=[]
def puff(name,cx,cy,z,w,d,t,m,pressure,n=.035,shrink=0,mass=.3,stiff=12,bend=.6):
    nx,ny=max(4,int(w/n)),max(4,int(d/n)); v=[];idx={}
    for k in(0,1):
        for j in range(ny+1):
            for i in range(nx+1):
                edge=i in(0,nx) or j in(0,ny)
                if k and edge: idx[k,j,i]=idx[0,j,i]; continue
                idx[k,j,i]=len(v); jit=random.uniform(-.0025,.0025)
                v.append((-w/2+w*i/nx,-d/2+d*j/ny,(0 if edge else (-t/2 if k==0 else t/2))+jit))
    f=[]
    for j in range(ny):
        for i in range(nx):
            a=[idx[0,j,i],idx[0,j,i+1],idx[0,j+1,i+1],idx[0,j+1,i]]; f.append(a[::-1])
            f.append([idx[1,j,i],idx[1,j,i+1],idx[1,j+1,i+1],idx[1,j+1,i]])
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update()
    o=link(bpy.data.objects.new(name,me),m); o.location=(cx,cy,z); smooth(o)
    c=o.modifiers.new("cloth","CLOTH"); s=c.settings; s.quality=7; s.mass=mass; s.tension_stiffness=s.compression_stiffness=stiff; s.shear_stiffness=stiff*.5; s.bending_stiffness=bend
    s.use_pressure=pressure>0; s.uniform_pressure_force=pressure; s.shrink_min=shrink; s.air_damping=2
    c.collision_settings.distance_min=.008; c.collision_settings.collision_quality=3; c.collision_settings.use_self_collision=False
    sim.append(o); return o
def sheetcloth(name,cx,cy,z,w,d,m,n=.03):
    nx,ny=int(w/n),int(d/n)
    v=[(-w/2+w*i/nx,-d/2+d*j/ny,random.uniform(-.003,.003)) for j in range(ny+1) for i in range(nx+1)]
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),m); o.location=(cx,cy,z); smooth(o)
    c=o.modifiers.new("cloth","CLOTH"); s=c.settings; s.quality=6; s.mass=.2; s.bending_stiffness=.05; s.air_damping=2; c.collision_settings.distance_min=.006
    sim.append(o); return o
def collider(loc,dim):
    o=box("collider",loc,dim,"white",.05,4); o.modifiers.new("c","COLLISION"); o.collision.thickness_outer=.006; o.collision.cloth_friction=25; return o

# ---------- rooms ----------
def room(x0,wall,floor,rug):
    n=26; w=.19
    for i in range(n):
        for j in range(3):
            y=-3.2+j*2.3+(i*0.73%1.6)
            box("plank",(x0-2.45+w*(i+.5),y,-.02),(w-.003,2.297,.04),floor,.002,1)
    box("wall",(x0,1.42,3.4),(5.04,.12,6.9),wall,0); box("skirt",(x0,1.35,.07),(5.0,.025,.14),"trim",.006)
    box("rug",(x0,-1.0,.012),(2.5,1.5,.024),rug,.012,3)
def nightstand(x,m,style):
    y=1.02
    if style:  # US: drawers
        box("ns",(x,y,.33),(.50,.42,.50),m,.012); box("nst",(x,y,.60),(.54,.46,.035),m,.01)
        for z in(.21,.44):
            box("dr",(x,y-.215,z),(.44,.02,.19),m,.008); cyl("kn",(x,y-.235,z),.014,.03,"brass",rot=(math.pi/2,0,0),n=24)
        for a in(-.2,.2):
            for b in(-.16,.16): cyl("lg",(x+a,y+b,.04),.016,.08,m,.022)
    else:
        box("nst",(x,y,.46),(.44,.40,.03),m,.01); box("nsb",(x,y,.24),(.40,.36,.02),m,.006)
        for a in(-.19,.19):
            for b in(-.17,.17): cyl("lg",(x+a,y+b,.23),.012,.46,m,.017)
def lamp(x,z,m):
    y=1.04
    cyl("lb",(x,y,z+.012),.075,.024,m); cyl("ls",(x,y,z+.15),.010,.27,m)
    s=cyl("lsh",(x,y,z+.36),.15,.20,"shade",.10,bev=0); s.modifiers.clear()
    s.visible_shadow=False
    l=bpy.data.lights.new("bulb","POINT"); l.energy=16; l.color=(1,.68,.36); l.shadow_soft_size=.07; o=bpy.data.objects.new("bulb",l); o.location=(x,y,z+.36); C.objects.link(o)
def frame(x,z,w,h,cols,m):
    box("fr",(x,1.345,z),(w,.03,h),m,.006); box("fp",(x,1.327,z),(w-.06,.01,h-.06),"paper",0)
    for q,((dx,dz,r),c) in enumerate(cols):
        cyl("art",(x+dx,1.319-.004*q,z+dz),r,.004,c,rot=(math.pi/2,0,0),n=64,bev=0)
def plant(x,y,s=1):
    cyl("pot",(x,y,.17*s),.13*s,.34*s,"pot",.18*s); cyl("so",(x,y,.335*s),.165*s,.02,"soil",bev=0)
    for i in range(22):
        a=i*2.399; L=(.55+.5*random.random())*s; up=.55+.9*random.random(); w=.055*s+.03*s*random.random()
        v=[];f=[];N=9
        for k in range(N+1):
            t=k/N; rr=L*t*.75; zz=.34*s+L*up*(t-.62*t*t*(1.5-up*.6)); ww=w*math.sin(math.pi*min(1,t*.93+.07))**.8
            cx,cy=x+rr*math.cos(a),y+rr*math.sin(a); px,py=-math.sin(a)*ww,math.cos(a)*ww
            v+=[(cx+px,cy+py,zz+.02*s*math.sin(math.pi*t)),(cx,cy,zz),(cx-px,cy-py,zz+.02*s*math.sin(math.pi*t))]
            if k: b=3*k; f+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
        me=bpy.data.meshes.new("leaf"); me.from_pydata(v,[],f); o=link(bpy.data.objects.new("leaf",me),"leaf"); smooth(o); ss=o.modifiers.new("s","SUBSURF"); ss.render_levels=2

def ease(o,over=True):
    act=o.animation_data.action
    try: fcs=act.fcurves
    except AttributeError: fcs=[fc for l in act.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for fc in fcs:
        for k in fc.keyframe_points: k.interpolation="BACK" if over else "BEZIER"; k.easing="EASE_OUT" if over else "AUTO"; k.back=.9
def area(name,loc,tgt,size,e,col):
    l=bpy.data.lights.new(name,"AREA"); l.shape="RECTANGLE"; l.size,l.size_y=size; l.energy=e; l.color=col
    o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o); return o

# ---------- timing helpers (all in seconds) ----------
def fcurves(o):
    act=o.animation_data.action
    try: return list(act.fcurves)
    except AttributeError: return [fc for l in act.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
_base={}
def move(o,t,d=.8,dx=0,dy=0,dz=0,over=True):
    """from time t, over d seconds, go to rest position + (dx,dy,dz). Call again later with 0,0,0 to come back."""
    b=_base.setdefault(o.name,tuple(o.location)); cur=o.get("cur",None); cur=Vector(cur) if cur is not None else Vector(b)
    new=Vector(b)+Vector((dx,dy,dz))
    for f,p in((fr(t),cur),(fr(t+d),new)):
        o.location=p; o.keyframe_insert("location",frame=f)
    for fc in fcurves(o):
        if fc.data_path=="location":
            for k in fc.keyframe_points:
                if abs(k.co.x-fr(t))<.5: k.interpolation="BACK" if over else "SINE"; k.easing="EASE_OUT" if over else "EASE_IN_OUT"; k.back=.9
    o["cur"]=tuple(new)
def place(o,t,dx=0,dy=0,dz=0):
    """jump instantly (use at a camera cut)"""
    b=_base.setdefault(o.name,tuple(o.location)); cur=Vector(o["cur"]) if "cur" in o else Vector(b); new=Vector(b)+Vector((dx,dy,dz))
    if fr(t)>1: o.location=cur; o.keyframe_insert("location",frame=fr(t)-1)
    o.location=new; o.keyframe_insert("location",frame=fr(t)); o["cur"]=tuple(new)
    for fc in fcurves(o):
        if fc.data_path=="location":
            for k in fc.keyframe_points:
                if abs(k.co.x-(fr(t)-1))<.5: k.interpolation="CONSTANT"
def grow(o,t,a,b,d=.35,axis=None):
    """scale from a to b; axis None = all, 2 = height only"""
    for f,v in((fr(t),a),(fr(t+d),b)):
        o.scale=(v,v,v) if axis is None else tuple(v if i==axis else 1 for i in range(3)); o.keyframe_insert("scale",frame=f)
    for fc in fcurves(o):
        if fc.data_path=="scale":
            for k in fc.keyframe_points:
                if abs(k.co.x-fr(t))<.5: k.interpolation="BACK"; k.easing="EASE_OUT" if b>a else "EASE_IN"; k.back=1.4
def spin(o,t,d,axis,a,b):
    for f,v in((fr(t),a),(fr(t+d),b)): o.rotation_euler[axis]=v; o.keyframe_insert("rotation_euler",index=axis,frame=f)
def kids(o): return [o]+[c for k in o.children for c in kids(k)]
def visible(o,spans):
    """o and its children are only rendered inside these (start,end) second spans"""
    for q in kids(o):
        q.hide_render=True; q.keyframe_insert("hide_render",frame=0)
        for a,b in spans:
            q.hide_render=False; q.keyframe_insert("hide_render",frame=fr(a)); q.hide_render=True; q.keyframe_insert("hide_render",frame=fr(b))
def settle(frames=55):
    """run the cloth simulation once and freeze it (call after all puff()/sheetcloth() and colliders)"""
    for f in range(1,frames+1): S.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get()
    for o in sim:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; smooth(o)
        s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2
    S.frame_set(1)
def text3d(name,txt,loc,size,m,depth=.03,rot=(math.pi/2,0,0),font="Black"):
    cu=bpy.data.curves.new(name,"FONT"); cu.body=txt; cu.size=size; cu.extrude=depth; cu.bevel_depth=size*.02; cu.bevel_resolution=3; cu.align_x="CENTER"; cu.align_y="BOTTOM"
    p=glob.glob(f"/usr/share/fonts/**/InterDisplay-{font}.otf",recursive=True)+glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf",recursive=True)
    if p: cu.font=bpy.data.fonts.load(p[0])
    o=bpy.data.objects.new(name,cu); o.location=loc; o.rotation_euler=rot; C.objects.link(o); cu.materials.append(M[m]); return o

# ---------- sets ----------
def bedroom_light(x0,side=-1,warm=(1,.90,.78),power=1):
    area("key",(x0+side*2.3,-3.0,3.7),(x0,.3,.8),(1.0,1.0),190*power,warm); area("fill",(x0-side*2.5,-3.4,1.8),(x0,.3,.9),(2.5,2.5),26*power,(.70,.82,1)); area("top",(x0,.5,4.4),(x0,.2,0),(2.0,1.2),34*power,(1,.95,.88))
def sidewalls(x0,wall):
    for s in(-1,1): box("side",(x0+s*2.56,-.2,3.4),(.12,3.3,6.9),wall,0)
def world(col=(.55,.65,.85),strength=.13):
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; n=w.node_tree.nodes["Background"]; n.inputs[0].default_value=(*col,1); n.inputs[1].default_value=strength

# ---------- camera ----------
cam=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",cam); C.objects.link(co); S.camera=co; cam.lens=46 if WIDE else 31.5; cam.sensor_fit="VERTICAL"; cam.sensor_height=36; cam.dof.use_dof=True; cam.dof.aperture_fstop=2.8
tg=empty("tg"); _c=co.constraints.new("TRACK_TO"); _c.target=tg; _c.track_axis="TRACK_NEGATIVE_Z"; _c.up_axis="UP_Y"; cam.dof.focus_object=tg
def shots(seq,end):
    """seq = [(start_s, cam_from, target_from, cam_to, target_to), ...]; hard cut at every start; never a static camera"""
    global CUTS; CUTS=[round(x[0],2) for x in seq][1:]
    n=len(seq)
    for i,(t,a,ta,b,tb) in enumerate(seq):
        f0=fr(t); f1=(fr(seq[i+1][0]) if i<n-1 else fr(end)+1)-1
        for o,p,q in((co,a,b),(tg,ta,tb)):
            o.location=p; o.keyframe_insert("location",frame=f0); o.location=q; o.keyframe_insert("location",frame=f1)
            for fc in fcurves(o):
                for k in fc.keyframe_points:
                    if abs(k.co.x-f0)<.5: k.interpolation="SINE"; k.easing="EASE_OUT"
                    if abs(k.co.x-f1)<.5: k.interpolation="CONSTANT"

# ---------- finish ----------
SOUNDS=[]
def snd(name,t,vol=1,**o):
    """the real sound of a movement, written beside the movement so that both share one time: snd("wood_heavy",2.4,1), snd("pour",19.3,.8,dur=2.2), snd("stone",3,1,pitch=.6). Names: python3 lab3d/sound3d.py list"""
    SOUNDS.append([name,round(float(t),3),vol,o] if o else [name,round(float(t),3),vol])
def finish(end,labels,exposure=-.28,look="AgX - High Contrast"):
    """end = length in s. labels = {"key":(object,(local x,y,z))} -> anchors.json for the captions step"""
    from bpy_extras.object_utils import world_to_camera_view as w2c
    N=fr(end); tm=json.load(open("timemap.json")) if os.path.exists("timemap.json") else None; old=lambda f:f; cuts=globals().get("CUTS",[]); snds=SOUNDS
    if tm:   # shortened with retime.py: picture f of the video shows the scene at an earlier or later moment
        def ip(x,a,b): i=max(0,min(len(a)-2,next((j for j in range(len(a)-1) if x<a[j+1]),len(a)-2))); return b[i]+(x-a[i])*(b[i+1]-b[i])/(a[i+1]-a[i])
        N=int(round(tm["end"]*FPS)); old=lambda f:1+ip((f-1)/FPS,tm["new"],tm["old"])*FPS; S["tmap"]=[round(old(f),4) for f in range(1,N+1)]; cuts=[round(ip(c,tm["old"],tm["new"]),2) for c in cuts]; now_=lambda t:round(ip(t,tm["old"],tm["new"]),3)
        snds=[[e[0],now_(e[1]),e[2]]+([dict(e[3],dur=round(now_(e[1]+e[3]["dur"])-now_(e[1]),2))] if len(e)>3 and "dur" in e[3] else e[3:]) for e in SOUNDS]
    S["wide"]=int(WIDE)
    if WIDE: S.render.resolution_x,S.render.resolution_y=1280,720
    S.frame_end=N; R=S.render; R.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.use_adaptive_sampling=True; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.sample_clamp_indirect=4
    R.use_persistent_data=True; R.image_settings.file_format="JPEG"; R.image_settings.quality=95
    S.view_settings.view_transform="AgX"
    try: S.view_settings.look=look
    except Exception as e: print(e)
    S.view_settings.exposure=exposure
    out={k:[] for k in labels}
    for f in ([1] if os.environ.get("FAST") else range(1,N+1)):   # FAST=1: only for quick stills at home
        q=old(f); S.frame_set(int(q),subframe=q-int(q))
        for k,(o,p) in labels.items(): q=w2c(S,co,o.matrix_world@Vector(p)); out[k].append([round(q.x,4),round(1-q.y,4),round(q.z,2)])
    json.dump(dict(frames=N,fps=FPS,cuts=cuts,anchors=out,sounds=sorted(snds,key=lambda e:e[1])),open("anchors.json","w")); S.frame_set(1)
    if any(i.source=="FILE" and i.filepath.startswith("/tmp/") for i in bpy.data.images): bpy.ops.file.pack_all()   # downloaded pictures (speak3d) travel inside the scene file
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("scene.blend"),compress=True); print("SCENE ok, frames:",N,"objects:",len(S.objects))
