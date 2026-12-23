import bpy, math, random, sys, json
from mathutils import Vector
import addon_utils; addon_utils.enable("cycles")
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
addon_utils.enable("cycles")
S=bpy.context.scene
S.render.fps=30; S.frame_start=1; S.frame_end=270
C=S.collection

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
GX=5.2
def room(x0,wall,floor,rug):
    n=26; w=.19
    for i in range(n):
        for j in range(3):
            y=-3.2+j*2.3+(i*0.73%1.6)
            box("plank",(x0-2.45+w*(i+.5),y,-.02),(w-.003,2.297,.04),floor,.002,1)
    box("wall",(x0,1.42,3.4),(5.04,.12,6.9),wall,0); box("skirt",(x0,1.35,.07),(5.0,.025,.14),"trim",.006)
    box("rug",(x0,-1.0,.012),(2.5,1.5,.024),rug,.012,3)
room(0,"wallU","floorU","rugU"); room(GX,"wallG","floorG","rugG")
# partition the camera passes
box("part",(GX/2,.42,3.4),(.16,2.1,6.9),"trim",.01)
box("wl",(-2.56,-.2,3.4),(.12,3.3,6.9),"wallU",0); box("wr",(GX+2.56,-.2,3.4),(.12,3.3,6.9),"wallG",0)
# wall panelling US
for i in range(-3,4):
    box("pan",(i*.72,1.35,.62),(.05,.02,.95),"wallU",.006)
box("panrail",(0,1.345,1.12),(5,.035,.07),"wallU",.01)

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

nightstand(-1.12,"walnut",1); nightstand(1.12,"walnut",1); lamp(-1.12,.617,"brass"); lamp(1.12,.617,"brass")
nightstand(GX-1.27,"oakx",0); nightstand(GX+1.27,"oakx",0); lamp(GX+1.27,.475,"dark"); lamp(GX-1.27,.475,"dark")
frame(0,2.35,1.15,.75,[((-.15,.02,.22),"art3"),((.18,-.05,.17),"art1")],"walnut")
frame(GX-.42,2.25,.62,.84,[((0,.1,.19),"art1"),((0,-.18,.12),"art2")],"oakx"); frame(GX+.42,2.25,.62,.84,[((0,-.08,.21),"art2"),((.05,.2,.09),"art3")],"oakx")
plant(-1.95,.75,1.15); plant(GX+2.0,.75,1.2)

# ---------- US bed ----------
W,D=1.53,2.03; cy=.25
box("head",(0,1.27,.80),(1.66,.11,1.15),"tan",.05,6)
for i in range(-2,3):
    if i<2: box("chan",(i*.33+.165,1.205,.90),(.322,.09,.92),"tan",.045,6)
    
box("rail1",(-W/2-.012,cy,.235),(.03,D,.05),"dark",.005); box("rail2",(W/2+.012,cy,.235),(.03,D,.05),"dark",.005)
for y in(-.72,-.1,.6,1.15): box("cross",(0,y,.225),(W,.03,.03),"dark",.004)
for x in(-W/2,0,W/2):
    for y in(-.70,.25,1.12): cyl("leg",(x,y,.10),.018,.20,"dark")
# box spring: timber frame + coils
bs=empty("BOX",(0,cy,.262)); BH=.21; parts=[]
for x in(-W/2+.02,W/2-.02): parts.append(box("bsf",(x,0,.025),(.04,D,.05),"pine",.004))
for i in range(8): parts.append(box("bss",(0,-D/2+.03+i*(D-.06)/7,.025),(W-.06,.07,.022),"pine",.004))
coil=None
for i in range(8):
    for j in range(10):
        x=-W/2+.12+i*(W-.24)/7; y=-D/2+.12+j*(D-.24)/9
        if coil is None:
            pts=[]
            for k in range(0,5*20+1):
                t=k/100; r=.056-.020*math.sin(math.pi*t); a=2*math.pi*5*t; pts.append((r*math.cos(a),r*math.sin(a),.04+(BH-.055)*t))
            coil=curve("coil",pts,.0032,"steel"); o=coil
        else: o=bpy.data.objects.new("coil",coil.data); C.objects.link(o)
        o.location=(x,y,0); parts.append(o)
parts.append(curve("wire",[(x,y,BH-.012) for x,y in rrect(W-.06,D-.06,.05)],.0045,"steel",True))
for i in range(8): x=-W/2+.12+i*(W-.24)/7; parts.append(curve("w",[(x,-D/2+.04,BH-.012),(x,D/2-.04,BH-.012)],.0022,"steel"))
parent(parts,bs)
# its fabric cover (open at the bottom) lifts off separately
cov=empty("COVER",(0,cy,.262)); cp=[box("ct",(0,0,BH+.004),(W+.02,D+.02,.016),"boxf",.007)]
for sx in(-1,1): cp.append(box("cs",(sx*(W/2+.004),0,BH/2+.01),(.012,D+.02,BH-.02),"boxf",.005))
for sy in(-1,1): cp.append(box("cs",(0,sy*(D/2+.004),BH/2+.01),(W+.02,.012,BH-.02),"boxf",.005))
cp.append(curve("cpipe",[(x,y,BH+.006) for x,y in rrect(W+.022,D+.022,.03)],.006,"white",True)); parent(cp,cov)
Z1=.262+BH+.016; MH=.27
mU=mattress("MATU",0,cy,Z1,W,D,MH); topU=Z1+MH+.015
# ---------- German bed ----------
GW,GD=1.80,2.00
box("ghead",(GX,1.27,.62),(1.94,.05,.86),"oakx",.012)
for sx in(-1,1): box("gside",(GX+sx*(GW/2+.035),cy,.33),(.045,GD+.06,.20),"oak",.01)
box("gfoot",(GX,cy-GD/2-.05,.33),(1.94,.045,.20),"oakx",.01); box("gmid",(GX,cy,.30),(.05,GD,.08),"oak",.006)
for sx in(-1,1):
    for y in(cy-GD/2-.03,1.2): box("gleg",(GX+sx*.90,y,.115),(.07,.07,.23),"oak",.01)
slats=[]
for s in(-1,1):
    x=GX+s*GW/4
    for q in(-1,1): box("sr",(x+q*(GW/4-.04),cy,.385),(.035,GD-.02,.055),"oak",.006)
    for i in range(15):
        y=cy-GD/2+.08+i*(GD-.16)/14
        # arched slat
        n=14; L=GW/2-.10; v=[];f=[]
        for k in range(n+1):
            t=k/n; xx=-L/2+L*t; zz=.016*math.sin(math.pi*t)
            v+=[(xx,-.030,zz),(xx,.030,zz),(xx,.030,zz+.010),(xx,-.030,zz+.010)]
            if k:
                b=4*k
                for a in range(4): f.append((b-4+a,b-4+(a+1)%4,b+(a+1)%4,b+a))
        f+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]
        me=bpy.data.meshes.new("slat"); me.from_pydata(v,[],f); me.validate(); o=link(bpy.data.objects.new("slat",me),"slat"); o.location=(x,y,.418)
        bb=o.modifiers.new("b","BEVEL"); bb.width=.003; bb.segments=2; bb.limit_method="ANGLE"; slats.append((s,i,o))
        for q in(-1,1): box("cap",(x+q*(L/2-.004),y,.421),(.035,.068,.022),"dark",.005)
Z2=.447; mG=[mattress("MATG%d"%s,GX+s*GW/4,cy,Z2,GW/2-.008,GD,.20) for s in(-1,1)]; topG=Z2+.215

# ---------- soft goods: simulate on temporary colliders ----------
cu=collider((0,cy,topU-.15),(W,D,.30)); cg=collider((GX,cy,topG-.15),(GW,GD,.30))
pU=[puff("PU%d"%i,sx*.37,.98,topU+.10,.68,.44,.10,"pillow",5.5,.03,-.02,.35) for i,sx in enumerate((-1,1))]
pG=[puff("PG%d"%i,GX+sx*.45,.86,topG+.10,.74,.70,.10,"cream",4.0,.035,-.02,.35) for i,sx in enumerate((-1,1))]
sU=sheetcloth("SHEET",0,cy-.27,topU+.03,W+.42,1.50,"sheet")
dU=puff("DUVU",0,cy-.36,topU+.16,W+.52,1.45,.05,"navy",1.3,.036,-.03,.45,10,1.2)
dG=[puff("DG%d"%i,GX+sx*.445,cy-.33,topG+.10,.90,1.45,.06,"linen",2.2,.034,-.04,.4,10,1.0) for i,sx in enumerate((-1,1))]
for f in range(1,56): S.frame_set(f)
dg=bpy.context.evaluated_depsgraph_get()
for o in sim:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; smooth(o)
    sm=o.modifiers.new("cs","CORRECTIVE_SMOOTH") if 0 else None
    if o is sU: so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.003
    if o.name.startswith("D"):
        nx=max(4,int((W+.52 if o is dU else .90)/(.036 if o is dU else .034))); ny=max(4,int(1.45/(.036 if o is dU else .034)))
        cellx=(W+.52 if o is dU else .90)/(6 if o is dU else 3); celly=1.45/(5 if o is dU else 5); nv=(nx+1)*(ny+1); ww=(W+.52 if o is dU else .90)
        me.update(); nor=[v.normal.copy() for v in me.vertices]; inner=0
        for v in me.vertices:
            if v.index<nv: i,j=v.index%(nx+1),v.index//(nx+1)
            else: q=v.index-nv; i,j=q%(nx-1)+1,q//(nx-1)+1
            x=ww*i/nx; y=1.45*j/ny; k=(abs(math.sin(math.pi*x/cellx))*abs(math.sin(math.pi*y/celly)))**.42
            v.co+=nor[v.index]*(.052*k*(1 if v.index>=nv else .15)) + Vector((0,0,.004*math.sin(9*x+3*y)*math.cos(7*y-4*x)))
    s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2
for c in(cu,cg): bpy.data.objects.remove(c)
S.frame_set(1)
print("SIM ok", [(o.name, round(min(v.co.z for v in o.data.vertices)+o.location.z,2), round(max(v.co.z for v in o.data.vertices)+o.location.z,2)) for o in sim])

# ---------- animation ----------
def key(o,seq,rot=None):
    z0=o.location.z
    for f,dz in seq: o.location.z=z0+dz; o.keyframe_insert("location",index=2,frame=f)
    o.location.z=z0
def ease(o,over=True):
    act=o.animation_data.action
    try: fcs=act.fcurves
    except AttributeError: fcs=[fc for l in act.layers for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
    for fc in fcs:
        for k in fc.keyframe_points: k.interpolation="BACK" if over else "BEZIER"; k.easing="EASE_OUT" if over else "AUTO"; k.back=.9
for o,t,dz in [(dU,16,1.62),(pU[0],18,1.66),(pU[1],20,1.66),(sU,22,1.30),(mU,27,.80),(cov,33,.42)]:
    key(o,[(1,0),(t,0),(t+24,dz),(270,dz+.03)]); ease(o)
g0=146
for o,t,dz in [(dG[0],g0,1.22),(dG[1],g0+4,1.22),(pG[0],g0+3,1.26),(pG[1],g0+7,1.26),(mG[0],g0+10,.66),(mG[1],g0+14,.66)]:
    key(o,[(1,0),(t,0),(t+24,dz),(270,dz+.03)]); ease(o)
for s,i,o in slats:   # a wave runs down the slats
    t=g0+46+i*2+(0 if s<0 else 5); z=o.location.z
    for f,dz in((t,0),(t+4,.055),(t+9,-.012),(t+13,0)): o.location.z=z+dz; o.keyframe_insert("location",index=2,frame=f)
    o.location.z=z

# ---------- light ----------
def area(name,loc,tgt,size,e,col):
    l=bpy.data.lights.new(name,"AREA"); l.shape="RECTANGLE"; l.size,l.size_y=size; l.energy=e; l.color=col
    o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o); return o
for x0,col,kx in((0,(1,.90,.78),-2.3),(GX,(1,.90,.78),2.4)):
    area("key",(x0+kx,-3.0,3.7),(x0,.3,.8),(1.0,1.0),190,col); area("fill",(x0-kx*1.1,-3.4,1.8),(x0,.3,.9),(2.5,2.5),26,(.70,.82,1)); area("top",(x0,.5,4.4),(x0,.2,0),(2.0,1.2),34,(1,.95,.88))
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.55,.65,.85,1); w.node_tree.nodes["Background"].inputs[1].default_value=.13

# ---------- camera ----------
cam=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",cam); C.objects.link(co); S.camera=co; cam.lens=31.5; cam.sensor_fit="VERTICAL"; cam.sensor_height=36; cam.dof.use_dof=True; cam.dof.aperture_fstop=2.2
tg=empty("tg")
con=co.constraints.new("TRACK_TO"); con.target=tg; con.track_axis="TRACK_NEGATIVE_Z"; con.up_axis="UP_Y"; cam.dof.focus_object=tg
cs=[(1,(1.55,-3.25,1.95),(0,.15,.50)),(18,(1.50,-3.25,1.90),(0,.15,.52)),(58,(1.95,-3.95,1.75),(0,.15,1.12)),(116,(1.25,-3.95,1.45),(0,.10,1.05)),
    (142,(GX+1.55,-3.60,1.95),(GX,.10,.56)),(152,(GX+1.55,-3.60,1.95),(GX,.10,.58)),(186,(GX+1.70,-3.85,2.00),(GX,.05,.86)),(270,(GX+.65,-3.55,1.85),(GX,.0,.74))]
for f,a,b in cs:
    co.location=a; co.keyframe_insert("location",frame=f); tg.location=b; tg.keyframe_insert("location",frame=f)
ease(co,False); ease(tg,False)

# ---------- render ----------
R=S.render; R.engine="CYCLES"; cy_=S.cycles; cy_.device="CPU"; cy_.samples=64; cy_.use_adaptive_sampling=True; cy_.adaptive_threshold=.03; cy_.use_denoising=True; cy_.denoiser="OPENIMAGEDENOISE"
cy_.max_bounces=6; cy_.diffuse_bounces=3; cy_.glossy_bounces=3; cy_.sample_clamp_indirect=4
R.resolution_x,R.resolution_y=1080,1920; R.use_persistent_data=True; R.use_motion_blur=True; R.motion_blur_shutter=.45
R.image_settings.file_format="JPEG"; R.image_settings.quality=95
S.view_settings.view_transform="AgX"
try: S.view_settings.look="AgX - High Contrast"
except Exception as e: print(e)
S.view_settings.exposure=-.28
bpy.ops.wm.save_as_mainfile(filepath=__import__("os").path.abspath("bed.blend"),compress=True)

from bpy_extras.object_utils import world_to_camera_view as w2c
an={"COMFORTER":(dU,(-.55,-.72,.02)),"TOP SHEET":(sU,(-.60,-.70,0)),"MATTRESS":(mU,(-.55,-D/2,.14)),"BOX SPRING":(bs,(-.45,-D/2,.12)),"SLATS":(slats[17][2],(0,-.03,0)),"TWO DUVETS":(dG[0],(-.1,-.70,.03)),"MATTRESSG":(mG[0],(-.1,-GD/2,.1))}
out={k:[] for k in an}
for f in range(1,271):
    S.frame_set(f); bpy.context.view_layer.update()
    for k,(o,p) in an.items():
        q=w2c(S,co,o.matrix_world@Vector(p)); out[k].append([round(q.x,4),round(1-q.y,4)])
json.dump(out,open("anchors.json","w"))
