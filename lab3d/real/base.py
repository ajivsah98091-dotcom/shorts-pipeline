"""Shared base for all realistic scenes (exec it first): materials, house(), money, people, crowd, camera, light, saving."""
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
 frame=pm("frame",(.42,.40,.35),.55), dgreen=pm("dgreen",(.03,.075,.05),.4), glass=pm("glass",(.02,.025,.03),.06,Specular_IOR_Level=.9), curtain=pm("curtain",(.55,.52,.46),.95), warm2=pm("warm2",(.62,.40,.18),.7,Emission_Color=(1,.50,.16,1),Emission_Strength=.42), iron=pm("iron",(.035,.035,.04),.45,Metallic=.8), warm=pm("warm",(.9,.6,.3),.8,Emission_Color=(1,.55,.22,1),Emission_Strength=.75), roof=pm("roof",(.07,.06,.06),.8))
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

import act,numpy as np
from act import Actor,tr,ez
from mathutils import Matrix,Euler,Quaternion
# ---------- wardrobe ----------
wool=ph.tex(["poly_wool_herringbone"],.45,tint=(.40,.34,.27)); 
shoe=pm("shoe",(.045,.028,.018),.35); felt=ph.tex(["wool_boucle","poly_wool_herringbone"],.5,tint=(.42,.30,.26)); felt.use_fake_user=shoe.use_fake_user=True
def cap(b,m=wool):
    for o in b.parent.children_recursive:
        if o.type=="MESH" and any(k in o.name for k in("shoes0","t-bar","cloche")): o.data.materials.clear(); o.data.materials.append(felt if "cloche" in o.name else shoe)
    for o in b.parent.children_recursive:
        if o.type=="MESH" and any(k in o.name for k in("cap","fedora","cloche")) and not len(o.data.materials): o.data.materials.append(m)
for q in list(bpy.data.materials)+list(bpy.data.images)+list(bpy.data.meshes): q.use_fake_user=True   # adding people clears unused materials
def expr(b,**w):
    for k,v in w.items(): 
        p=glob.glob(EXT+f"/data/targets/expression/units/caucasian/{k.replace('_','-')}.target*")
        if p: TargetService.load_target(b,p[0],weight=v,name=k)
        else: print("no target",k)
EXT=os.path.dirname(os.path.dirname(importlib.import_module(SV+"targetservice").__file__))
c_=lambda *n:[find("clothes",x+".mhclo") for x in n]; hr=lambda n:find("hair",n+".mhclo"); sk=lambda n:find("skins",n+".mhmat")
src=open("/home/user/real/street.py").read(); exec(src[src.index("SAT,VARY="):src.index("hero,hr_=")])
def tuck(b):
    """trousers end under the pullover: nothing green shines through its hem"""
    ch=[o for o in b.parent.children_recursive if o.type=="MESH"]; p=[o for o in ch if "pants" in o.name]; t=[o for o in ch if "sweater" in o.name or "t-shirt" in o.name]
    if not p or not t: return
    hem=min(v.co.z for v in t[0].data.vertices); p=p[0]; g=p.vertex_groups.new(name="tuck"); n=[v.index for v in p.data.vertices if v.co.z>hem+.045]; print("TUCK",round(hem,2),len(n),len(p.data.vertices)); g.add(n,1,"REPLACE"); m=p.modifiers.new("tuck","MASK"); m.vertex_group="tuck"; m.invert_vertex_group=True
def under(b,rig,arms=True):
    """hides the skin under pullover, suit and trousers, so that nothing pokes through"""
    bn=rig.data.bones; top=bn["clavicle_l"].head_local.z-.075; hid={"spine_01","spine_02","spine_03","clavicle_l","clavicle_r","pelvis"}|({"upperarm_l","upperarm_r"} if arms else set()); gi={g.index:g.name for g in b.vertex_groups if g.name in bn}; g=b.vertex_groups.new(name="under"); n=[]
    for v in b.data.vertices:
        w=[(q.weight,gi[q.group]) for q in v.groups if q.group in gi]
        if w and max(w)[1] in hid and v.co.z<top: n.append(v.index)
    g.add(n,1,"REPLACE"); m=b.modifiers.new("under","MASK"); m.vertex_group="under"; m.invert_vertex_group=True
OUT={"worker":("toigo_wool_pants","toigo_fisherman_sweater","toigo_ankle_boots_male","jujube_newsboy_cap"),"worker0":("toigo_wool_pants","toigo_fisherman_sweater","toigo_ankle_boots_male"),"suit":("toigo_male_double-breasted_suit","shoes01","fedora01"),"suit2":("toigo_male_suit_3","shoes02","fedora_cocked"),"clerk":("toigo_male_suit_tie_and_jacket","shoes01"),"old":("toigo_male_suit_tie_and_jacket","shoes01","jujube_newsboy_cap"),"waiter":("toigo_suit_with_jacket_and_bowtie","shoes01"),"shirt":("toigo_wool_pants","toigo_basic_tucked_t-shirt","toigo_ankle_boots_male","jujube_newsboy_cap"),"shirt0":("toigo_wool_pants","toigo_basic_tucked_t-shirt","toigo_ankle_boots_male"),"jacket":("toigo_male_suit_3","toigo_ankle_boots_male","jujube_newsboy_cap"),"baker":("toigo_wool_pants","toigo_basic_tucked_t-shirt","toigo_ankle_boots_male"),"lady":("toigo_female_double-breasted_suit","cortu_t-bar","aethelraed_unraed_cloche_hat"),"lady2":("toigo_female_suit","cortu_t-bar"),"dress":("aethelraed_flapper_dress","cortu_t-bar","aethelraed_unraed_cloche_hat")}
def person(name,outfit,tint,skin,hair="short02",ex=None,**kw):
    b,r=human(name,skin=sk(skin),hair=hr(hair) if hair else None,clothes=[x for x in c_(*OUT[outfit]) if x],expr=(lambda b:expr(b,**ex)) if ex else None,**kw); dull(b,tint); cap(b)
    if outfit in("worker","worker0"): under(b,r)
    if outfit in("shirt","shirt0","baker"): under(b,r,False)
    if outfit in("worker","worker0"): tuck(b)
    return b,r
def twin(b,r,name,scale=1):
    """the same person again (shares the mesh), for crowds"""
    q=r.copy(); q.animation_data_clear(); C.objects.link(q); q.name=name; q.scale=[x*scale for x in r.scale]
    for o in [o for o in r.children_recursive]:
        n=o.copy(); C.objects.link(n); n.parent=q if o.parent is r else n.parent; n.matrix_parent_inverse=o.matrix_parent_inverse
        for m in n.modifiers:
            if m.type=="ARMATURE" and m.object is r: m.object=q
    for pb in q.pose.bones: pb.matrix_basis=Matrix()
    return q
# ---------- soft puffs: steam, smoke ----------
def puffmat(name,col,alpha,em=.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); L=n.links.new; o=n.nodes.new("ShaderNodeOutputMaterial"); mx=n.nodes.new("ShaderNodeMixShader"); t=n.nodes.new("ShaderNodeBsdfTransparent"); d=n.nodes.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(*col,1); e=n.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value=(*col,1); e.inputs[1].default_value=em; ad=n.nodes.new("ShaderNodeAddShader"); L(d.outputs[0],ad.inputs[0]); L(e.outputs[0],ad.inputs[1])
    tc=n.nodes.new("ShaderNodeTexCoord"); g=n.nodes.new("ShaderNodeTexGradient"); g.gradient_type="SPHERICAL"; L(tc.outputs["Object"],g.inputs[0]); no=n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=2.4; oi=n.nodes.new("ShaderNodeObjectInfo"); av=n.nodes.new("ShaderNodeVectorMath"); L(tc.outputs["Object"],av.inputs[0]); L(oi.outputs["Random"],av.inputs[1]); sc=n.nodes.new("ShaderNodeVectorMath"); sc.operation="SCALE"; sc.inputs[3].default_value=9; L(oi.outputs["Random"],sc.inputs[0]); L(sc.outputs[0],av.inputs[1]); L(av.outputs[0],no.inputs[0])
    a=n.nodes.new("ShaderNodeMath"); a.operation="MULTIPLY"; L(g.outputs[1],a.inputs[0]); L(no.outputs[0],a.inputs[1]); b=n.nodes.new("ShaderNodeMath"); b.operation="MULTIPLY"; L(a.outputs[0],b.inputs[0]); c=n.nodes.new("ShaderNodeMath"); c.operation="MULTIPLY"; c.inputs[1].default_value=alpha*2; sp=n.nodes.new("ShaderNodeSeparateColor"); L(oi.outputs["Color"],sp.inputs[0]); L(sp.outputs[0],c.inputs[0]); L(c.outputs[0],b.inputs[1]); L(b.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(ad.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; m.use_fake_user=True; return m
def puffs(name,m,n,src_,vel,life,r0,r1,t0=-9,t1=99,seed=1,spread=.04,asp=(1,1)):
    q=random.Random(seed); me=bpy.data.meshes.new(name); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); me.materials.append(m)
    for i in range(n):
        o=bpy.data.objects.new(name,me); C.objects.link(o); c=o.constraints.new("COPY_ROTATION"); c.target=co; o.visible_shadow=False; off=life*i/n; j=[q.gauss(0,1) for _ in range(6)]
        for f in range(1,N+1,2):
            t=(f-1)/FPS; born=math.floor((t+off)/life)*life-off; u=(t+off)/life%1; on=t0<=born<=t1; k=u*life; sx=src_(born) if callable(src_) else src_
            o.location=Vector(sx)+Vector(vel)*k+Vector((spread*j[0]*(1+3*u)+.25*u*j[3]*r1,spread*j[1]*(1+3*u),spread*j[2]+.12*u*j[4]*r1)); s=r0+(r1-r0)*u**.7; a=(min(1,u*6)*(1-u)**1.3) if on else 0; s=s if on else 0; o.scale=(s*asp[0],s*asp[1],s); o.color=(a,a,a,1)
            for p in("location","scale","color"): o.keyframe_insert(p,frame=f)
# ---------- camera, light, saving ----------
cam=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",cam); C.objects.link(co); S.camera=co; cam.sensor_fit="VERTICAL"; cam.sensor_height=36; tg=bpy.data.objects.new("tg",None); C.objects.link(tg); t=co.constraints.new("TRACK_TO"); t.target=tg; t.track_axis="TRACK_NEGATIVE_Z"; t.up_axis="UP_Y"; cam.dof.use_dof=True; cam.dof.focus_object=tg
def cuts(c):
    global CUT,shot,cf,F; CUT=list(c); F=lambda t:int(round(t*FPS))+1; cf=[F(x)-1 for x in CUT[1:]]; shot=lambda f: sum(f>=F(x) for x in CUT)-1
def camera(SH,shake=.006):
    """one line per shot: lens, f-stop, camera from, looks at from, camera to, looks at to"""
    for f in range(1,N+1):
        s=shot(f); a=CUT[s]; b=(CUT+[N/FPS])[s+1]; k=((f-1)/FPS-a)/(b-a); k=1-(1-k)**1.5; le,fs,c0,t0,c1,t1=SH[s][:6]; hh=SH[s][6] if len(SH[s])>6 else shake; j=Vector((hh*math.sin(f*.35)+hh*.5*math.sin(f*.9),0,hh*math.sin(f*.41+1)))
        co.location=Vector(c0).lerp(Vector(c1),k)+j; tg.location=Vector(t0).lerp(Vector(t1),k)+j*.6; cam.lens=le; cam.dof.aperture_fstop=fs
        for o,p in((co,"location"),(tg,"location"),(cam,"lens")): o.keyframe_insert(p,frame=f)
        cam.dof.keyframe_insert("aperture_fstop",frame=f)
def only(o,spans):
    """visible only in these shots (numbers)"""
    for q in [o]+list(o.children_recursive):
        for f in range(1,N+1):
            if f==1 or shot(f)!=shot(f-1): q.hide_render=shot(f) not in spans; q.keyframe_insert("hide_render",frame=f)
def fill(loc,tgt,e,size,col=(1,.86,.70),spans=None):
    l=bpy.data.lights.new("fill","AREA"); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new("fill",l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o)
    if spans is not None: only(o,spans)
    return o
def sunny(az,el,e=3.4,col=(1,.80,.56),sky=.75):
    """az: where the sun stands (degrees, 90 = far end of the scene)"""
    ph.sky(["kloofendal_28d_misty_puresky"],sky); w=S.world.node_tree; im=[n for n in w.nodes if n.type=="TEX_ENVIRONMENT"][0].image; px=np.empty(im.size[0]*im.size[1]*4,np.float32); im.pixels.foreach_get(px); px=px.reshape(im.size[1],im.size[0],4)[...,:3].sum(2); yy,xx=np.unravel_index(px.argmax(),px.shape); th_=2*math.pi*((xx+.5)/im.size[0]-.5); aw=math.radians(az); [n for n in w.nodes if n.type=="MAPPING"][0].inputs["Rotation"].default_value[2]=math.atan2(math.sin(th_),-math.cos(th_))-aw
    l=bpy.data.lights.new("sun","SUN"); l.energy=e; l.angle=.03; l.color=col; o=bpy.data.objects.new("sun",l); el=math.radians(el); d=Vector((-math.cos(aw)*math.cos(el),-math.sin(aw)*math.cos(el),-math.sin(el))); o.rotation_euler=d.to_track_quat("-Z","Y").to_euler(); C.objects.link(o)
def haze(ys,al,col=(.95,.78,.56),e=.75):
    for yy_,a in zip(ys,al):
        m=bpy.data.materials.new("haze"); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o_=n.nodes.new("ShaderNodeOutputMaterial"); mx=n.nodes.new("ShaderNodeMixShader"); t_=n.nodes.new("ShaderNodeBsdfTransparent"); em=n.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e; mx.inputs[0].default_value=a; n.links.new(t_.outputs[0],mx.inputs[1]); n.links.new(em.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
        bpy.ops.mesh.primitive_plane_add(size=1,location=(0,yy_,38),rotation=(math.pi/2,0,0)); h=bpy.context.object; h.scale=(90,78,1); h.data.materials.append(m); h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False
def text(s_,loc,size,m,rot=(math.pi/2,0,0),ext=.01,parent=None):
    cu=bpy.data.curves.new("txt","FONT"); cu.body=s_; cu.size=size; cu.extrude=ext; cu.align_x="CENTER"; cu.align_y="CENTER"; o=bpy.data.objects.new("txt",cu); C.objects.link(o); o.location=loc; o.rotation_euler=rot; cu.materials.append(m); o.parent=parent; return o
def loosemesh():
    me=bpy.data.meshes.new("loose"); g=6; v=[(-.085+.17*i/g,-.047+.094*j/2,.014*math.sin(i*1.1+j*.3)) for j in range(3) for i in range(g+1)]; me.from_pydata(v,[],[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(2) for i in range(g)]); me.materials.append(nm); uv=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for l_ in p.loop_indices: q=me.vertices[me.loops[l_].vertex_index].co; uv.data[l_].uv=((q.x+.085)/.17,(q.y+.047)/.094)
    me.use_fake_user=True; return me
def flutter(me,t0,p,v,ground,rr,seedphase=0,until=None):
    """one note in the air: starts at t0, sinks and lands"""
    o=bpy.data.objects.new("fly",me); C.objects.link(o); a,b,c=[rr.random()*6.28 for _ in range(3)]; x,y,z=p; vx,vy,vz=v; fs=max(1,F(t0)); ra=[a,b,c]
    if fs>1: o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.hide_render=False; o.keyframe_insert("hide_render",frame=fs)
    for f in range(fs,N+1):
        dt=1/FPS; u=(f-fs)*dt; vz+=(-1.15-vz)*dt*2.4; x+=(vx+.45*math.sin(u*5.2+a))*dt; y+=(vy+.35*math.cos(u*4.1+b))*dt; vx*=.975; vy*=.985; z+=(vz+.35*math.sin(u*6+c))*dt; gz=ground+.012; land=z<=gz
        if land: z=gz; ra=[.05*math.sin(a),.05*math.sin(b),ra[2]]
        else: ra=[ra[0]+dt*(4.5*math.sin(u*2.2+a)+1.5),ra[1]+dt*3.8*math.cos(u*2.7+b),ra[2]+dt*1.4]
        o.location=(x,y,z); o.rotation_euler=ra; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
        if land: break
    return o
def save(ids,exposure=.1):
    act.cutkeys(list(ids)+[co,tg,cam],cf); R_=S.render; R_.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=64; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=64; c.sample_clamp_indirect=4; R_.use_persistent_data=True
    S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=exposure; R_.resolution_x,R_.resolution_y=1080,1920; R_.image_settings.file_format="JPEG"; R_.image_settings.quality=94; R_.use_motion_blur=True; R_.motion_blur_shutter=.4; R_.motion_blur_position="START"
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath="/tmp/real/scene.blend",compress=True); print("SAVED objects",len(S.objects),"MB",os.path.getsize("/tmp/real/scene.blend")//1000000)
