"""Shared set: a German street in 1923 (houses, road, money, lamps). exec by the scene scripts."""
import sys; sys.path.insert(0,"/home/user/real")
from people import *
import ph,walk
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
random.seed(9); S=bpy.context.scene; C=S.collection; FPS=24; N=int(sys.argv[1]) if len(sys.argv)>1 else 197; S.render.fps=FPS; S.frame_start=1; S.frame_end=N
def pm(name,col,rough=.6,**k):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1); b.inputs["Roughness"].default_value=rough
    for a,v in k.items(): b.inputs[a.replace("_"," ")].default_value=v
    return m
class Mesh:
    """collects boxes into one object per material"""
    def __init__(s): s.d={}
    def box(s,m,x0,x1,y0,y1,z0,z1):
        V_,F=s.d.setdefault(m,([],[])); k=len(V_); V_+=[(a,b,c) for a in(x0,x1) for b in(y0,y1) for c in(z0,z1)]; F+=[tuple(k+q for q in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    def done(s,bev=.012):
        for m,(v,f) in s.d.items():
            me=bpy.data.meshes.new(m); me.from_pydata([(max(-1e3,a),b,c) for a,b,c in v],[],f); me.materials.append(MAT[m]); o=bpy.data.objects.new(m,me); C.objects.link(o); me.validate()
            import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
            if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=2; b.limit_method="ANGLE"
MAT=dict(
 cob=ph.tex(["cobblestone_floor_04","cobblestone_floor_08","cobblestone_floor"],2.6,rough=-.22,bump=1.0,tint=(.62,.62,.66)),
 slab=ph.tex(["concrete_pavement","pavement_02","concrete_floor_worn_001","concrete"],2.4,rough=-.12,tint=(.62,.61,.60)),
 pl1=ph.tex(["plastered_wall_02","plastered_wall","beige_wall_001","worn_plaster_wall"],3.0,tint=(.66,.58,.46),bump=.5), pl2=ph.tex(["grey_plaster","grey_plaster_02","plastered_wall"],3.0,tint=(.62,.62,.60),bump=.5), pl3=ph.tex(["red_brick_03","red_brick","brick_wall"],2.2,tint=(.72,.62,.58)),
 pl4=ph.tex(["worn_plaster_wall","painted_plaster_wall","plaster"],3.0,tint=(.55,.56,.48),bump=.5),
 stone=ph.tex(["sandstone_blocks","concrete_wall","concrete"],2.5,tint=(.62,.58,.52)), wood=ph.tex(["brown_planks_03","worn_planks","brown_planks","wood_planks"],1.3,tint=(.72,.62,.54)),
 cartw=ph.tex(["wood_table_worn","rough_wood","wood_table_001","weathered_planks"],.9,tint=(.62,.50,.40)),
 frame=pm("frame",(.42,.40,.35),.55), dgreen=pm("dgreen",(.03,.075,.05),.4), glass=pm("glass",(.02,.025,.03),.06,Specular_IOR_Level=.9), curtain=pm("curtain",(.55,.52,.46),.95), iron=pm("iron",(.035,.035,.04),.45,Metallic=.8), warm=pm("warm",(.9,.6,.3),.8,Emission_Color=(1,.55,.22,1),Emission_Strength=.75), roof=pm("roof",(.07,.06,.06),.8))
M_=Mesh()
def house(side,y0,w,floors,pl,shop=None,lit=()):
    """facade at x = side*6.2, faces the street"""
    s=side; X0=6.2; bx=lambda m,d0,d1,a,b,c,d: M_.box(m,min(s*(X0-d0),s*(X0-d1)),max(s*(X0-d0),s*(X0-d1)),a,b,c,d)   # d = metres out towards the street
    if side==0: bx=lambda m,d0,d1,a,b,c,d: M_.box(m,a,b,min(58-d0,58-d1),max(58-d0,58-d1),c,d)   # closes the end of the street
    nb=max(2,round(w/2.05)); bw=w/nb; gh=3.9; fh=3.35; H=gh+floors*fh
    bx("stone",-.3,.10,y0,y0+w,0,.75); 
    for fl in range(floors+1):
        z=0 if fl==0 else gh+(fl-1)*fh; h=gh if fl==0 else fh; wz0,wz1=(z+.75,z+3.1) if fl==0 and shop else (z+(1.0 if fl==0 else .82),z+(2.95 if fl==0 else 2.72))
        for i in range(nb):
            a=y0+i*bw; door=fl==0 and i==nb//2; hw=.80 if fl==0 and shop else .55; c=a+bw/2; z0=z if not door else z; w0=z+.12 if door else wz0
            m="dgreen" if fl==0 and shop else ("stone" if fl==0 else pl)
            bx(m,-.3,0,a,c-hw,z,z+h); bx(m,-.3,0,c+hw,a+bw,z,z+h); bx(m,-.3,0,c-hw,c+hw,wz1,z+h); 
            if w0>z: bx(m,-.3,0,c-hw,c+hw,z,w0)
            L=(fl,i) in lit or (fl==0 and shop)
            bx("glass" if not L else "warm",-.30,-.26,c-hw,c+hw,w0,wz1)
            if not L and random.random()<.75: k=random.uniform(.25,.42)*hw*2; bx("curtain",-.255,-.25,c-hw,c-hw+k,w0,wz1); bx("curtain",-.255,-.25,c+hw-k,c+hw,w0,wz1)
            bx("glass",-.215,-.21,c-hw,c+hw,w0,wz1) if 0 else None
            for q in(-hw,hw-.07): bx("frame",-.24,-.15,c+q,c+q+.07,w0,wz1)
            bx("frame",-.24,-.15,c-hw,c+hw,w0,w0+.07); bx("frame",-.24,-.15,c-hw,c+hw,wz1-.07,wz1); bx("frame",-.23,-.16,c-.025,c+.025,w0,wz1); bx("frame",-.23,-.16,c-hw,c+hw,wz1-.62,wz1-.56)
            if door: bx("wood",-.24,-.17,c-hw+.07,c+hw-.07,w0,w0+1.0)
            if fl:
                bx("stone",0,.14,c-hw-.12,c+hw+.12,wz0-.12,wz0); bx("stone",0,.09,c-hw-.14,c-hw,wz0,wz1+.05); bx("stone",0,.09,c+hw,c+hw+.14,wz0,wz1+.05); bx("stone",0,.17,c-hw-.2,c+hw+.2,wz1+.05,wz1+.22)
                if fl==1: bx("stone",0,.22,c-hw-.26,c+hw+.26,wz1+.22,wz1+.30)
        bx("stone",0,.16,y0,y0+w,z+h-.16,z+h) if fl in(0,floors) else bx("stone",0,.07,y0,y0+w,z+h-.10,z+h)
    bx("stone",0,.42,y0,y0+w,H,H+.22); bx("roof",-.3,.5,y0,y0+w,H+.22,H+.34); bx("roof",-4,-.1,y0,y0+w,H+.3,H+1.5)
    for q in(y0+.02,): bx("iron",.02,.12,q,q+.10,0,H)   # rain pipe
    if shop:
        bx("dgreen",0,.16,y0+.25,y0+w-.25,3.18,3.78); cu=bpy.data.curves.new("sign","FONT"); cu.body=shop; cu.size=.46; cu.extrude=.012; cu.align_x="CENTER"; cu.align_y="CENTER"; o=bpy.data.objects.new("sign",cu); C.objects.link(o); o.location=(s*(X0-.175),y0+w/2,3.48); o.rotation_euler=(math.pi/2,0,-s*math.pi/2); cu.materials.append(pm("goldp",(.75,.52,.18),.35,Metallic=.6))
y=-9
for i,(w,fl,pl,sh,lit) in enumerate([(8.2,3,"pl1",None,((1,1),)),(9.0,4,"pl2","BÄCKEREI",((2,1),(3,3))),(7.4,3,"pl3",None,((1,2),)),(8.8,4,"pl4","KOLONIALWAREN",((2,0),)),(8,4,"pl1",None,((3,1),)),(9,3,"pl2",None,((1,1),)),(9,4,"pl3",None,((2,2),)),(9,4,"pl4",None,())]): house(-1,y,w,fl,pl,sh,lit); y+=w
y=-12
for w,fl,pl,sh,lit in[(9,4,"pl4",None,()),(8.4,3,"pl2",None,((1,2),)),(9.0,4,"pl1","SCHUHE",((3,0),)),(7.8,4,"pl4",None,((1,1),)),(8.6,3,"pl3",None,((2,2),)),(9,4,"pl1",None,((1,0),)),(9,4,"pl2",None,()),(9,3,"pl3",None,())]: house(1,y,w,fl,pl,sh,lit); y+=w
house_end=58
house(0,-10,9.5,3,"pl1",None,((1,1),(2,3))); house(0,-.5,10.5,4,"pl3",None,((1,2),))
for s in(-1,1): M_.box("slab",min(s*3.6,s*6.6),max(s*3.6,s*6.6),-20,60,-.2,.14); M_.box("stone",min(s*3.42,s*3.6),max(s*3.42,s*3.6),-20,60,-.2,.15)
M_.done()
# street with a slight crown
n=60; v=[]; f=[]
for j in range(n+1):
    for i in range(25): x=-3.6+.3*i; yy=-20+80*j/n; v.append((x,yy,.05-.09*(x/3.6)**2))
for j in range(n):
    for i in range(24): a=j*25+i; f.append((a,a+1,a+26,a+25))
me=bpy.data.meshes.new("road"); me.from_pydata(v,[],f); me.materials.append(MAT["cob"]); o=bpy.data.objects.new("road",me); C.objects.link(o)
for p in me.polygons: p.use_smooth=True
ROAD=.05
# ---------- money: an invented note, no copy of a real one ----------
def note(path):
    r=random.Random(3); W,H=1024,560; im=Image.new("RGB",(W,H),(188,170,118)); d=ImageDraw.Draw(im); ink=(74,66,52); gr=(96,112,84)
    for k in range(0,W,9): d.line([(k,0),(k+60*math.sin(k/50),H)],fill=(172,154,104),width=1)
    for q in(14,22,40): d.rectangle([q,q,W-q,H-q],outline=ink if q!=22 else gr,width=3)
    for cx in(190,W-190):
        for rr in range(40,150,7): d.ellipse([cx-rr,H/2-rr,cx+rr,H/2+rr],outline=gr,width=2)
    F=lambda s:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",s)
    d.text((W/2,150),"EINE MILLION",font=F(44),fill=ink,anchor="mm"); d.text((W/2,280),"1000000",font=F(92),fill=ink,anchor="mm"); d.text((W/2,395),"MARK",font=F(66),fill=gr,anchor="mm")
    for cx in(190,W-190): d.text((cx,H/2),"M",font=F(100),fill=ink,anchor="mm")
    im=im.filter(__import__("PIL.ImageFilter",fromlist=["x"]).GaussianBlur(.8)); im.save(path)
note("/tmp/real/note.png"); ni=bpy.data.images.load("/tmp/real/note.png")
def imgmat(name,rough=.85,sss=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes["Principled BSDF"]; t=n.nodes.new("ShaderNodeTexImage"); t.image=ni; oi=n.nodes.new("ShaderNodeObjectInfo"); h=n.nodes.new("ShaderNodeHueSaturation"); r=n.nodes.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value=.68; r.inputs["To Max"].default_value=1.12
    n.links.new(oi.outputs["Random"],r.inputs["Value"]); n.links.new(r.outputs[0],h.inputs["Value"]); n.links.new(t.outputs[0],h.inputs["Color"]); n.links.new(h.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=rough; return m
nm=imgmat("note"); edge=pm("edge",(.55,.51,.41),.95); band=pm("band",(.40,.22,.10),.9)
nw=edge.node_tree; tc=nw.nodes.new("ShaderNodeTexCoord"); mp=nw.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(.5,.5,420); wv=nw.nodes.new("ShaderNodeTexNoise"); wv.inputs["Scale"].default_value=6; cr=nw.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(.22,.19,.14,1); cr.color_ramp.elements[1].color=(.44,.36,.20,1); nw.links.new(tc.outputs["Object"],mp.inputs[0]); nw.links.new(mp.outputs[0],wv.inputs[0]); nw.links.new(wv.outputs[0],cr.inputs[0]); nw.links.new(cr.outputs[0],nw.nodes["Principled BSDF"].inputs["Base Color"])
def bundle():
    a,b,c=.088,.050,.017; me=bpy.data.meshes.new("bundle"); v=[(x,y,z) for z in(-c,c) for x,y in((-a,-b),(a,-b),(a,b),(-a,b))]; f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; k=8; e=.0012
    v+=[(x,y,z) for z in(-c-e,c+e) for x,y in((-.014,-b-e),(.014,-b-e),(.014,b+e),(-.014,b+e))]; f+=[tuple(k+q for q in g) for g in f[:6]]
    me.from_pydata(v,[],f); me.materials.append(edge); me.materials.append(nm); me.materials.append(band); uv=me.uv_layers.new()
    for p in me.polygons:
        p.material_index=2 if p.index>5 else(1 if p.index<2 else 0)
        for li,uvc in zip(p.loop_indices,((0,0),(1,0),(1,1),(0,1))): uv.data[li].uv=uvc
    return me
bme=bundle()
# ---------- the hand cart (its own space: axle at y=0, handles towards +y) ----------
cart=bpy.data.objects.new("CART",None); C.objects.link(cart); old=set(bpy.data.objects)
K=Mesh(); L_,W_,zb=1.25,.78,.62
K.box("cartw",-W_/2,W_/2,-L_/2,L_/2,zb-.03,zb)
for i in range(3):
    z=zb+.02+i*.125
    for s in(-1,1): K.box("cartw",min(s*W_/2,s*(W_/2+.024)),max(s*W_/2,s*(W_/2+.024)),-L_/2,L_/2,z,z+.118)
    for s in(-1,1): K.box("cartw",-W_/2-.024,W_/2+.024,min(s*L_/2,s*(L_/2+.024)),max(s*L_/2,s*(L_/2+.024)),z,z+.118)
for s in(-1,1):
    for yy in(-.55,0,.55): K.box("cartw",min(s*(W_/2+.024),s*(W_/2+.06)),max(s*(W_/2+.024),s*(W_/2+.06)),yy-.03,yy+.03,zb-.08,zb+.42)
    K.box("cartw",s*.30-.025,s*.30+.025,-L_/2,L_/2+.62,zb-.085,zb-.03)
K.box("iron",-W_/2-.13,W_/2+.13,-.018,.018,.43,.47); K.done(.005)
def wheel(x):
    e=bpy.data.objects.new("wheel",None); C.objects.link(e); e.location=(x,0,.45); q=[]
    for r,mi,wd in((.44,"iron",.020),(.415,"cartw",.034)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r-.012,minor_radius=wd,major_segments=64,minor_segments=10,rotation=(0,math.pi/2,0)); t=bpy.context.object; t.data.materials.append(MAT[mi]); t.scale=(1,1,1); q.append(t)
        for p in t.data.polygons: p.use_smooth=True
    for i in range(12):
        a=2*math.pi*i/12; bpy.ops.mesh.primitive_cylinder_add(radius=.014,depth=.36,vertices=10,location=(0,.22*math.cos(a),.22*math.sin(a)),rotation=(math.pi/2-a,0,0) if 0 else (-(a-math.pi/2),0,0)); t=bpy.context.object; t.data.materials.append(MAT["cartw"]); q.append(t)
    bpy.ops.mesh.primitive_cylinder_add(radius=.062,depth=.13,vertices=24,rotation=(0,math.pi/2,0)); t=bpy.context.object; t.data.materials.append(MAT["cartw"]); q.append(t)
    for t in q: t.parent=e
    return e
wh=[wheel(-.50),wheel(.50)]
for zl in range(9):
    zz=zb+.02+zl*.037; sx=W_/2-.06-(max(0,zl-6)*.09); sy=L_/2-.08-(max(0,zl-6)*.14); ny=int(2*sy/.108); nx=int(2*sx/.185)
    for i in range(nx+1):
        for j in range(ny+1):
            if zl<6 and 0<i<nx and 0<j<ny: continue      # nobody sees the inside
            if zl>=6 and random.random()<.12: continue
            o=bpy.data.objects.new("b",bme); C.objects.link(o); o.location=(-sx+2*sx*i/max(1,nx)+random.uniform(-.012,.012),-sy+2*sy*j/max(1,ny)+random.uniform(-.01,.01),zz+random.uniform(0,.008)+(.012 if zl>6 else 0)); o.rotation_euler=(random.gauss(0,.05 if zl<6 else .16),random.gauss(0,.05 if zl<6 else .16),random.gauss(0,.12 if zl<6 else .6))
for i in range(34):
    a=random.random()*6.28; q=random.random()**.7; o=bpy.data.objects.new("b",bme); C.objects.link(o); o.location=(.24*q*math.cos(a),.44*q*math.sin(a),zb+.375+.085*(1-q)+random.uniform(0,.02)); o.rotation_euler=(random.gauss(0,.35),random.gauss(0,.35),random.random()*6)
for o in set(bpy.data.objects)-old:
    if o.parent is None and o is not cart: o.parent=cart
def put(a,x,y,z=.14,rot=0,sc=1):
    try: e=ph.model(a); e.location=(x,y,z); e.rotation_euler=(0,0,rot); e.scale=(sc,)*3
    except Exception as ex: print("MODEL failed",a,ex)
put("wooden_crate_01",-5.4,1.2,rot=.3); put("wooden_crate_02",-5.5,.2,rot=1.2); put("wooden_barrels_01",5.3,4.5); put("wicker_basket_01",-5.0,1.9)
def lamp(x,y):
    L=Mesh()
    L.box("iron",x-.05,x+.05,y-.05,y+.05,.14,3.7); L.box("iron",x-.11,x+.11,y-.11,y+.11,.14,.75); L.box("iron",x-.02,x+.02,y-.4,y+.4,3.2,3.24); L.box("warm",x-.11,x+.11,y-.11,y+.11,3.75,4.15); L.box("iron",x-.16,x+.16,y-.16,y+.16,4.15,4.22); L.box("iron",x-.14,x+.14,y-.14,y+.14,3.70,3.75); L.box("iron",x-.07,x+.07,y-.07,y+.07,4.22,4.36)
    for a in(-1,1):
        for b in(-1,1): L.box("iron",x+a*.115-.01,x+a*.115+.01,y+b*.115-.01,y+b*.115+.01,3.75,4.15)
    L.done(.006)
for yy in(-3.5,13,29): lamp(3.95,yy)
for yy in(7.5,22): lamp(-3.95,yy)
put("wooden_barrels_01",5.3,4.5); put("wooden_crate_02",5.4,2.2,rot=.5)
