"""TEST: Berlin street, autumn 1923. A man pushes a hand cart full of worthless money. Writes /tmp/real/scene.blend"""
import sys; sys.path.insert(0,"/home/user/real")
from people import *
import ph,walk
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont
random.seed(9); S=bpy.context.scene; C=S.collection; FPS=24; N=int(sys.argv[1]) if len(sys.argv)>1 else 144; S.render.fps=FPS; S.frame_start=1; S.frame_end=N; V=1.02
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
 frame=pm("frame",(.42,.40,.35),.55), dgreen=pm("dgreen",(.03,.075,.05),.4), glass=pm("glass",(.02,.025,.03),.06,Specular_IOR_Level=.9), curtain=pm("curtain",(.55,.52,.46),.95), iron=pm("iron",(.035,.035,.04),.45,Metallic=.8), warm=pm("warm",(.9,.6,.3),.8,Emission_Color=(1,.55,.22,1),Emission_Strength=1.6), roof=pm("roof",(.07,.06,.06),.8))
M_=Mesh()
def house(side,y0,w,floors,pl,shop=None,lit=()):
    """facade at x = side*6.2, faces the street"""
    s=side; X0=6.2; bx=lambda m,d0,d1,a,b,c,d: M_.box(m,min(s*(X0-d0),s*(X0-d1)),max(s*(X0-d0),s*(X0-d1)),a,b,c,d)   # d = metres out towards the street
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
M_.box("pl2",-8,8,house_end,house_end+1,0,15); M_.box("stone",-8,8,house_end-.2,house_end,3.7,3.9)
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
    r=random.Random(3); W,H=1024,560; im=Image.new("RGB",(W,H),(196,184,150)); d=ImageDraw.Draw(im); ink=(74,66,52); gr=(96,112,84)
    for k in range(0,W,9): d.line([(k,0),(k+60*math.sin(k/50),H)],fill=(184,172,138),width=1)
    for q in(14,22,40): d.rectangle([q,q,W-q,H-q],outline=ink if q!=22 else gr,width=3)
    for cx in(190,W-190):
        for rr in range(40,150,7): d.ellipse([cx-rr,H/2-rr,cx+rr,H/2+rr],outline=gr,width=2)
    F=lambda s:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",s)
    d.text((W/2,150),"INFLATION",font=F(44),fill=ink,anchor="mm"); d.text((W/2,280),"1000000",font=F(92),fill=ink,anchor="mm"); d.text((W/2,395),"MARK",font=F(66),fill=gr,anchor="mm")
    for cx in(190,W-190): d.text((cx,H/2),"M",font=F(100),fill=ink,anchor="mm")
    im=im.filter(__import__("PIL.ImageFilter",fromlist=["x"]).GaussianBlur(.8)); im.save(path)
note("/tmp/real/note.png"); ni=bpy.data.images.load("/tmp/real/note.png")
def imgmat(name,rough=.85,sss=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes["Principled BSDF"]; t=n.nodes.new("ShaderNodeTexImage"); t.image=ni; oi=n.nodes.new("ShaderNodeObjectInfo"); h=n.nodes.new("ShaderNodeHueSaturation"); r=n.nodes.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value=.68; r.inputs["To Max"].default_value=1.12
    n.links.new(oi.outputs["Random"],r.inputs["Value"]); n.links.new(r.outputs[0],h.inputs["Value"]); n.links.new(t.outputs[0],h.inputs["Color"]); n.links.new(h.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=rough; return m
nm=imgmat("note"); edge=pm("edge",(.55,.51,.41),.95); band=pm("band",(.72,.68,.58),.9)
nw=edge.node_tree; tc=nw.nodes.new("ShaderNodeTexCoord"); mp=nw.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(.5,.5,420); wv=nw.nodes.new("ShaderNodeTexNoise"); wv.inputs["Scale"].default_value=6; cr=nw.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color=(.22,.19,.14,1); cr.color_ramp.elements[1].color=(.50,.44,.32,1); nw.links.new(tc.outputs["Object"],mp.inputs[0]); nw.links.new(mp.outputs[0],wv.inputs[0]); nw.links.new(wv.outputs[0],cr.inputs[0]); nw.links.new(cr.outputs[0],nw.nodes["Principled BSDF"].inputs["Base Color"])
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
# ---------- people ----------
c_=lambda *n:[find("clothes",x+".mhclo") for x in n]; hr=lambda n:find("hair",n+".mhclo"); sk=lambda n:find("skins",n+".mhmat")
SAT,VARY=.55,0
def dull(b,tint,only=None):
    """darker, dusty colours for the 1920s"""
    for o in b.parent.children_recursive if b.parent else []:
        if o.type!="MESH" or o is b or not any(k in o.name.lower() for k in(only or("suit","sweater","pants","dress","shirt","cap","fedora","hat","newsboy","jujube","cloche","unraed"))): continue
        for m in o.data.materials:
            if not m or not m.use_nodes or m.get("dull"): continue
            for p in m.node_tree.nodes:
                if p.type=="BSDF_PRINCIPLED":
                    i=p.inputs["Base Color"]; n=m.node_tree; x=n.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="MULTIPLY"; x.inputs[0].default_value=1; x.inputs[7].default_value=(*tint,1); h=n.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=SAT; oi=n.nodes.new("ShaderNodeObjectInfo"); mr=n.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value=.62 if VARY else 1; mr.inputs["To Max"].default_value=1.45 if VARY else 1; n.links.new(oi.outputs["Random"],mr.inputs["Value"]); n.links.new(mr.outputs[0],h.inputs["Value"])
                    if i.is_linked: s_=i.links[0].from_socket; n.links.new(s_,h.inputs["Color"])
                    else: h.inputs["Color"].default_value=i.default_value
                    n.links.new(h.outputs[0],x.inputs[6]); n.links.new(x.outputs[2],i); p.inputs["Roughness"].default_value=.9 if not p.inputs["Roughness"].is_linked else 0; m["dull"]=1
hero,hr_=human("HERO",age=.62,weight=.45,muscle=.55,height=.52,skin=sk("jartur69_middleage_slavic_male_with_genitals_and_beard"),hair=hr("short02"),clothes=c_("toigo_wool_pants","toigo_fisherman_sweater","toigo_ankle_boots_male","jujube_newsboy_cap")); dull(hero,(.62,.56,.50))
walk.walk(hr_,N,speed=V,arms="push",lean=9,step=.60,stoop=6,phase=.1)
bpy.context.view_layer.update(); S.frame_set(1); bpy.context.view_layer.update(); hp=[hr_.matrix_world@hr_.pose.bones["hand_"+s].tail for s in "lr"]; hz=(hp[0].z+hp[1].z)/2; hy=(hp[0].y+hp[1].y)/2; print("HANDS",[tuple(round(q,2) for q in p) for p in hp],"height",round(max((hero.matrix_world@v.co).z for v in hero.data.vertices),2))
hr_.location.z=ROAD
# handle bar exactly in his hands
hb=Mesh(); d_=L_/2+.62
bpy.ops.mesh.primitive_cylinder_add(radius=.019,depth=.86,vertices=16,rotation=(0,math.pi/2,0)); bar=bpy.context.object; bar.data.materials.append(MAT["cartw"]); bar.parent=cart; bar.location=(0,d_+.02,hz)
for s in(-1,1):
    a=Vector((s*.30,L_/2+.45,zb-.06)); b=Vector((s*.33,d_+.02,hz)); bpy.ops.mesh.primitive_cylinder_add(radius=.020,depth=(b-a).length,vertices=12,location=(a+b)/2,rotation=(b-a).to_track_quat("Z","Y").to_euler()); t=bpy.context.object; t.data.materials.append(MAT["cartw"]); t.parent=cart
for f in range(1,N+1):
    y=-V*(f-1)/FPS; cart.location=(0,hy-(d_+.02)+y,ROAD+.004*math.sin(f*1.9)+.003*math.sin(f*3.1)); cart.rotation_euler=(.006*math.sin(f*1.3),.008*math.sin(f*.9),0); cart.keyframe_insert("location",frame=f); cart.keyframe_insert("rotation_euler",frame=f)
    for w in wh: w.rotation_euler=(-y/.45,0,0); w.keyframe_insert("rotation_euler",frame=f)
W=[("M1",dict(age=.7,weight=.6,skin=sk("middleage_caucasian_male"),hair=hr("short03"),clothes=c_("toigo_male_double-breasted_suit","shoes01","fedora01")),(.40,.38,.36),"walk",(-2.3,5.4,0,1.12,.3)),
 ("M2",dict(age=.55,weight=.4,height=.6,skin=sk("young_caucasian_male"),hair=hr("short04"),clothes=c_("toigo_male_suit_3","shoes02","fedora_cocked")),(.50,.44,.36),"walk",(2.2,2.2,0,1.22,.65)),
 ("F1",dict(gender=0,age=.6,skin=sk("middleage_caucasian_female"),hair=hr("bob02"),clothes=c_("toigo_female_double-breasted_suit","cortu_t-bar","aethelraed_unraed_cloche_hat")),(.50,.42,.42),"walk",(1.35,7.5,0,1.05,.0)),
 ("M3",dict(age=.8,weight=.55,height=.45,skin=sk("old_caucasian_male"),hair=hr("short01") or hr("short02"),clothes=c_("toigo_male_suit_tie_and_jacket","shoes01","jujube_newsboy_cap")),(.42,.40,.38),"stand",(-4.5,2.6,70,20)),
 ("F2",dict(gender=0,age=.75,weight=.6,skin=sk("old_caucasian_female"),hair=hr("bob01"),clothes=c_("toigo_female_suit","cortu_t-bar")),(.46,.42,.48),"stand",(-4.6,3.5,55,35)),
 ("M4",dict(age=.6,weight=.5,height=.58,skin=sk("middleage_caucasian_male"),clothes=c_("toigo_fisherman_sweater","toigo_wool_pants","toigo_ankle_boots_male","fedora01")),(.40,.44,.48),"stand",(-4.5,4.5,80,10)),
 ("F3",dict(gender=0,age=.5,skin=sk("young_caucasian_female"),hair=hr("bob02"),clothes=c_("toigo_female_suit_2","cortu_t-bar","aethelraed_unraed_cloche_hat")),(.55,.44,.36),"stand",(-4.6,5.5,60,30)),
 ("M5",dict(age=.65,weight=.65,skin=sk("middleage_caucasian_male"),clothes=c_("toigo_male_double-breasted_suit","shoes01","jujube_newsboy_cap")),(.36,.34,.30),"walk",(4.4,-1.0,180,1.15,.4)),
 ("M6",dict(age=.6,weight=.5,skin=sk("young_caucasian_male"),hair=hr("short02"),clothes=c_("toigo_male_suit_3","shoes02","fedora01")),(.44,.42,.44),"walk",(-1.2,13,0,1.1,.8)),
 ("F4",dict(gender=0,age=.6,skin=sk("middleage_caucasian_female"),hair=hr("bob01"),clothes=c_("toigo_female_suit","cortu_t-bar","aethelraed_unraed_cloche_hat")),(.40,.44,.46),"walk",(3.9,9,0,1.0,.2))]
for nme,kw,tint,mode,a in W:
    try:
        b,r=human(nme,**{k:v for k,v in kw.items() if k!="clothes"},clothes=[x for x in kw["clothes"] if x]); dull(b,tint)
        if mode=="walk": walk.walk(r,N,speed=a[3],x0=a[0],y0=a[1],face=a[2],phase=a[4],stoop=random.uniform(0,3),step=.62 if kw.get("gender",1) else .54)
        else: walk.stand(r,N,a[0],a[1],a[2],seed=len(nme)+int(a[1]*10),look=a[3]*.4,arms="carry" if nme in("M4",) else "rest")
        z=.14 if abs(a[0])>3.6 else ROAD-.01
        for fc in [fc for l in r.animation_data.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves] if r.animation_data and mode=="walk" else []:
            if fc.data_path=="location" and fc.array_index==2 and fc.group and fc.group.name=="Object Transforms":
                for k in fc.keyframe_points: k.co.y=z
        if mode!="walk": r.location.z=z
    except Exception: import traceback; print("PERSON",nme); traceback.print_exc()
for fc in [fc for l in hr_.animation_data.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]:
    if fc.data_path=="location":
        if fc.array_index==2:
            for k in fc.keyframe_points: k.co.y=ROAD
# ---------- loose notes in the wind ----------
me=bpy.data.meshes.new("loose"); g=6; v=[(-.085+.17*i/g,-.047+.094*j/2,.012*math.sin(i*1.1)) for j in range(3) for i in range(g+1)]; me.from_pydata(v,[],[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(2) for i in range(g)]); me.materials.append(nm); uv=me.uv_layers.new()
for p in me.polygons:
    p.use_smooth=True
    for li in p.loop_indices: q=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=((q.x+.085)/.17,(q.y+.047)/.094)
r=random.Random(5)
for i in range(46):
    o=bpy.data.objects.new("loose",me); C.objects.link(o)
    if i<26: o.location=(r.uniform(-3.2,3.2),r.uniform(-6.5,6),ROAD+.012-.09*(0)); o.location.z=.05-.09*(o.location.x/3.6)**2+.012; o.rotation_euler=(r.gauss(0,.08),r.gauss(0,.08),r.random()*6)
    else:
        t0=r.uniform(-60,N*.8); x,yy=r.uniform(-.35,.35),0; a,b_,c__=r.random()*6,r.random()*6,r.random()*6; vx=r.uniform(-.5,.7); vy=r.uniform(.5,1.3)
        for f in range(1,N+1,2):
            u=max(0,(f-t0)/FPS); y0=hy-(d_+.02)-V*(max(t0,1-60)-1)/FPS; z=1.18+.35*math.sin(min(u,1.2)*1.6)-.42*max(0,u-.5); zz=max(.065,z+.05*math.sin(u*5+a)); o.location=(x+vx*u*min(1,u)+.12*math.sin(u*3+b_),y0+vy*u,zz)
            o.rotation_euler=(a+u*3.1,b_+u*2.3,c__+u*1.1) if zz>.07 else (.05,.05,c__); o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
            o.hide_render=f<t0; o.keyframe_insert("hide_render",frame=f)
# ---------- things along the street ----------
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
for yy in(1.0,17,33): lamp(3.95,yy)
for yy in(9,25): lamp(-3.95,yy)
# haze
for i,yy in enumerate((9,16,25,38)):
    m=bpy.data.materials.new("haze"); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o_=n.nodes.new("ShaderNodeOutputMaterial"); mx=n.nodes.new("ShaderNodeMixShader"); tr=n.nodes.new("ShaderNodeBsdfTransparent"); em=n.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(.62,.62,.62,1); em.inputs[1].default_value=.62; mx.inputs[0].default_value=(.05,.10,.20,.62)[i]; n.links.new(tr.outputs[0],mx.inputs[1]); n.links.new(em.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,yy,12),rotation=(math.pi/2,0,0)); h=bpy.context.object; h.scale=(12.3,24,1); h.data.materials.append(m); h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False
# ---------- light and camera ----------
ph.sky(["kloofendal_overcast_puresky","overcast_soil_puresky","overcast"],1.0,rot=.6)
l=bpy.data.lights.new("sun","SUN"); l.energy=1.5; l.angle=.12; l.color=(1,.86,.70); o=bpy.data.objects.new("sun",l); o.rotation_euler=(math.radians(52),0,math.radians(-28)); C.objects.link(o)
cam=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",cam); C.objects.link(co); S.camera=co; cam.sensor_fit="VERTICAL"; cam.sensor_height=36; cam.lens=38; tg=bpy.data.objects.new("tg",None); C.objects.link(tg); t=co.constraints.new("TRACK_TO"); t.target=tg; t.track_axis="TRACK_NEGATIVE_Z"; t.up_axis="UP_Y"; cam.dof.use_dof=True; cam.dof.focus_object=tg; cam.dof.aperture_fstop=2.8
for f in range(1,N+1):
    y=-V*(f-1)/FPS; k=(f-1)/max(1,N-1); hx=.012*math.sin(f*.21)+.006*math.sin(f*.53); hz_=.010*math.sin(f*.27+1); co.location=(1.55-.75*k+hx,hy-5.0+y+.5*k,1.05+.25*k+hz_); tg.location=(-.02,hy-.35+y,1.08); co.keyframe_insert("location",frame=f); tg.keyframe_insert("location",frame=f)
R_=S.render; R_.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=64; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=16; c.sample_clamp_indirect=4; R_.use_persistent_data=True
S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.30; R_.resolution_x,R_.resolution_y=1080,1920; R_.image_settings.file_format="JPEG"; R_.image_settings.quality=94; R_.use_motion_blur=True; R_.motion_blur_shutter=.35
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath="/tmp/real/scene.blend",compress=True); print("SAVED objects",len(S.objects),"MB",os.path.getsize("/tmp/real/scene.blend")//1000000)
