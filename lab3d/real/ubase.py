"""Shared base for the realistic Ugna video (16:9): exec it first. Indian people, dhoti from the body mesh, jata, lota, water, cracked ground."""
import sys; sys.path.insert(0,"/home/user/real")
from people import *
import ph,walk,act,numpy as np,bmesh
from mathutils import Vector,Matrix,Euler,Quaternion,noise
from PIL import Image,ImageDraw,ImageFont
from act import Actor,tr,ez
random.seed(9); S=bpy.context.scene; C=S.collection; FPS=24; N=int(sys.argv[1]) if len(sys.argv)>1 else 97; S.render.fps=FPS; S.frame_start=1; S.frame_end=N
_b=open("/home/user/real/base.py").read()
exec(_b[_b.index("def pm("):_b.index("class Mesh")])
nm=pm("note_",(.5,.5,.4))
exec(_b[_b.index("def expr("):_b.index("src=open(")])
exec(_b[_b.index("def twin("):_b.index("def text(")])
exec(_b[_b.index("def save("):].replace("1080,1920","1920,1080").replace("max_bounces=5","max_bounces=9").replace("glossy_bounces=3","glossy_bounces=4;c.transmission_bounces=8"))
SKYS=["qwantani_puresky","kloofendal_43d_clear_puresky","kloofendal_28d_misty_puresky"]
_i=_b.index("def sunny("); exec(_b[_i:_b.index("def haze(")].replace('["kloofendal_28d_misty_puresky"]',"SKYS"))
cam.sensor_fit="HORIZONTAL"; cam.sensor_width=36
def keep():
    for q in list(bpy.data.materials)+list(bpy.data.images)+list(bpy.data.meshes): q.use_fake_user=True
def obj(name,me,m=None,parent=None,smooth=True):
    o=bpy.data.objects.new(name,me); C.objects.link(o); o.parent=parent
    if m: me.materials.append(m)
    if smooth: me.polygons.foreach_set("use_smooth",[True]*len(me.polygons))
    return o
def lathe(name,prof,m,loc=(0,0,0),n=64,dent=0,parent=None):
    q=random.Random(4); v=[];f=[]
    for j,(r,z) in enumerate(prof):
        for i in range(n):
            a=2*math.pi*i/n; k=1+dent*noise.noise(Vector((math.cos(a)*1.7,math.sin(a)*1.7,z*9))); v.append((r*k*math.cos(a),r*k*math.sin(a),z))
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=obj(name,me,m,parent); o.location=loc; s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2; return o
def smooth_line(P,k=6):
    """Catmull-Rom through points"""
    P=[Vector(p) for p in P]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(k): t=j/k; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-1]]
def tube(L,rad,n=8,vf=None):
    """mesh data of a tube along points L; rad(i/len)"""
    v=[];f=[]; up=Vector((.3,1,.2)).normalized(); m=len(L)
    for i,p in enumerate(L):
        d=(L[min(i+1,m-1)]-L[max(i-1,0)]).normalized(); a=d.cross(up).normalized(); b=d.cross(a); up=b*-1 if 0 else up; r=rad(i/(m-1))
        for q in range(n): w=2*math.pi*q/n; v.append(p+(a*math.cos(w)+b*math.sin(w))*r)
    f=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(m-1) for q in range(n)]; f+=[tuple(range(n))[::-1],tuple((m-1)*n+q for q in range(n))]; return v,f
# ---------- people ----------
def skin_tone(b,tint,rough=None,once=False):
    """brown skin: multiplies every colour map of the skin (once=True: a node tree shared by several materials is changed only one time)"""
    seen=set()
    for m in b.data.materials:
        if not m or not m.use_nodes: continue
        trees=[m.node_tree]+[n.node_tree for n in m.node_tree.nodes if n.type=="GROUP" and n.node_tree]
        for n in trees:
            if once and n.as_pointer() in seen: print("SKIN shared",n.name); continue
            seen.add(n.as_pointer())
            for p in n.nodes:
                if rough and p.type=="BSDF_PRINCIPLED": [n.links.remove(l) for l in list(p.inputs["Roughness"].links)]; p.inputs["Roughness"].default_value=rough; p.inputs["Specular IOR Level"].default_value=.28
                if p.type=="BSDF_PRINCIPLED":
                    [n.links.remove(l) for l in list(p.inputs["Subsurface Weight"].links)+list(p.inputs["Coat Weight"].links)]; p.inputs["Subsurface Weight"].default_value=.035; p.inputs["Coat Weight"].default_value=0
            for t in [t for t in n.nodes if t.type=="TEX_IMAGE" and t.image and t.outputs[0].is_linked]:
                nm_=(t.image.name+t.name+t.label).lower()
                if "normal" in nm_ or "bump" in nm_ or "rough" in nm_ or "spec" in nm_ or "sss" in nm_: continue
                x=n.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="MULTIPLY"; x.inputs[0].default_value=1; x.inputs[7].default_value=(*tint,1); to=[l.to_socket for l in t.outputs[0].links]; n.links.new(t.outputs[0],x.inputs[6]); [n.links.new(x.outputs[2],q) for q in to]; print("SKIN",t.image.name)
def man(name,tone=(.60,.43,.32),skin="middleage_caucasian_male",hair=None,ex=None,race=(.55,.1,.35),rough=None,once=False,**kw):
    b,r=human(name,skin=sk(skin),hair=hr(hair) if hair else None,expr=(lambda b:expr(b,**ex)) if ex else None,**kw); skin_tone(b,tone,rough,once); keep(); return b,r
def wrap(b,rig,name,bones,off,m,zmin=None,zmax=None,folds=.012,freq=38,extra=None,low=.05,cut=None,hidx=None):
    """cloth cut out of the body: same bones, pushed outwards, with folds"""
    gi={g.index:g.name for g in b.vertex_groups}; bn=set(rig.data.bones.keys()); body=next((g.index for g in b.vertex_groups if g.name=="body"),None); co_=(b.data.shape_keys and [k.co.copy() for k in b.shape_key_add(name="tmp_",from_mix=True).data]) or [v.co.copy() for v in b.data.vertices]
    if b.data.shape_keys: b.shape_key_remove(b.data.shape_keys.key_blocks["tmp_"])
    ok=set()
    for v in b.data.vertices:
        G={g.group:g.weight for g in v.groups}
        if body is not None and body not in G: continue
        w=[(x,gi[k]) for k,x in G.items() if gi[k] in bn]
        if w and max(w)[1] in bones and (zmin is None or co_[v.index].z>zmin) and (zmax is None or co_[v.index].z<zmax) and (extra is None or extra(co_[v.index])): ok.add(v.index)
    F=[tuple(p.vertices) for p in b.data.polygons if all(i in ok for i in p.vertices)]; use=sorted({i for f in F for i in f}); ix={i:k for k,i in enumerate(use)}
    me=bpy.data.meshes.new(name); me.from_pydata([co_[i] for i in use],[],[tuple(ix[i] for i in f) for f in F]); me.update(); o=obj(name,me,m); o.parent=rig; o.matrix_parent_inverse=Matrix(); o.matrix_basis=b.matrix_basis.copy(); o.matrix_parent_inverse=b.matrix_parent_inverse.copy()
    k=1/max(1e-6,rig.scale[0]); NN=[v.normal.copy() for v in me.vertices]
    for g in b.vertex_groups:
        if g.name in bn: o.vertex_groups.new(name=g.name)
    for i in use:
        for g in b.data.vertices[i].groups:
            if gi[g.group] in bn: o.vertex_groups[gi[g.group]].add([ix[i]],g.weight,"REPLACE")
    for v,n in zip(me.vertices,NN): v.co+=n*off
    bm=bmesh.new(); bm.from_mesh(me)
    if cut: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=cut[0],plane_no=cut[1],clear_outer=True)   # clean straight edge
    [bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True) for _ in range(14)]; bm.to_mesh(me); bm.free()
    s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2
    t=bpy.data.textures.new(name,"MARBLE"); t.noise_scale=.055; t.turbulence=6; e=bpy.data.objects.new(name+"T",None); C.objects.link(e); e.scale=(.5,.5,2.6); e.rotation_euler=(.12,.2,0)
    d=o.modifiers.new("f","DISPLACE"); d.texture=t; d.strength=folds; d.mid_level=.35; d.texture_coords="LOCAL"
    a=o.modifiers.new("a","ARMATURE"); a.object=rig; so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.004; 
    hid=[i for i in use if (zmin is None or co_[i].z>zmin+low) and (zmax is None or co_[i].z<zmax-.16) and (hidx is None or hidx(co_[i])) and (extra is None or all(extra(co_[i]+Vector(q_)) for q_ in((.05,0,0),(-.05,0,0),(0,0,.05),(0,0,-.05))))]; g=b.vertex_groups.new(name="hid_"+name); g.add(hid,1,"REPLACE"); mk=b.modifiers.new("hid_"+name,"MASK"); mk.vertex_group=g.name; mk.invert_vertex_group=True; print("WRAP",name,len(use)); return o
def hills(y,h,col,seed=1,w=500):
    """soft far hills"""
    n=160; v=[];f=[]
    for i in range(n+1):
        x=-w+2*w*i/n; z=h*(.35+.65*abs(noise.noise(Vector((x*.012+seed,seed,0)))*1.6+.4*noise.noise(Vector((x*.05,seed,3))))); v+=[(x,y,-2),(x,y+30,max(.5,z))]
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; me=bpy.data.meshes.new("hills"); me.from_pydata(v,[],f); return obj("hills",me,pm("hill",col,1))
def baretree(x,y,s=1,seed=3):
    """dead tree"""
    q=random.Random(seed); V_=[];F_=[]
    def br_(p,d,l,r,dep):
        P=[p]; 
        for k in range(6): d=(d+Vector((q.gauss(0,.13),q.gauss(0,.13),q.gauss(.02,.10)))).normalized(); P.append(P[-1]+d*l/6)
        v,f=tube(smooth_line(P,3),lambda s_:r*(1-.42*s_),8); k=len(V_); V_.extend(v); F_.extend([tuple(k+i for i in g) for g in f])
        if dep:
            for _ in range(3 if dep>1 else 4): a=q.randint(3,6); e=(d+Vector((q.gauss(0,.75),q.gauss(0,.75),q.uniform(-.1,.5)))).normalized(); br_(P[a],e,l*q.uniform(.5,.78),r*(1-.42*a/6)*.62,dep-1)
    br_(Vector((0,0,-.1)),Vector((.1,0,1)),1.9*s,.17*s,4); me=bpy.data.meshes.new("tree"); me.from_pydata(V_,[],F_); m=ph.tex(["bark_brown_02","bark_brown_01","bark_willow"],.8,tint=(.75,.68,.62),name="bark"); o=obj("tree",me,m); o.location=(x,y,0); return o
def bonepos(rig,n,tail=False):
    bpy.context.view_layer.update(); p=rig.pose.bones[n]; return rig.matrix_world@(p.tail if tail else p.head)
# ---------- things ----------
def brass():
    m=ph.tex(["rusty_metal_04","metal_plate_02","rusty_metal_02","metal_plate"],.35,tint=(1,1,1),name="brass"); n=m.node_tree; b=n.nodes["Principled BSDF"]; src=b.inputs["Base Color"].links[0].from_socket; bw=n.nodes.new("ShaderNodeRGBToBW"); n.links.new(src,bw.inputs[0]); r=n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color=(.13,.065,.022,1); r.color_ramp.elements[0].position=.03; r.color_ramp.elements[1].color=(.83,.52,.20,1); r.color_ramp.elements[1].position=.36; n.links.new(bw.outputs[0],r.inputs[0])
    # one green spot, always the same
    g=n.nodes.new("ShaderNodeTexCoord"); vm=n.nodes.new("ShaderNodeVectorMath"); vm.operation="DISTANCE"; vm.inputs[1].default_value=(.055,-.085,.115); n.links.new(g.outputs["Object"],vm.inputs[0]); no=n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=60; ad=n.nodes.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; ad.inputs[1].default_value=.05; n.links.new(no.outputs[0],ad.inputs[0]); n.links.new(vm.outputs["Value"],ad.inputs[2]); q=n.nodes.new("ShaderNodeMapRange"); q.inputs["From Min"].default_value=.055; q.inputs["From Max"].default_value=.040; n.links.new(ad.outputs[0],q.inputs[0]); x=n.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; n.links.new(q.outputs[0],x.inputs[0]); n.links.new(r.outputs[0],x.inputs[6]); x.inputs[7].default_value=(.10,.30,.22,1); n.links.new(x.outputs[2],b.inputs["Base Color"])
    b.inputs["Metallic"].default_value=1; 
    for l in list(b.inputs["Roughness"].links): n.links.remove(l)
    rr=n.nodes.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value=.52; rr.inputs["To Max"].default_value=.22; rr.inputs["From Max"].default_value=.4; n.links.new(bw.outputs[0],rr.inputs[0]); n.links.new(rr.outputs[0],b.inputs["Roughness"]); 
    for z in n.nodes:
        if z.type=="BUMP": z.inputs["Strength"].default_value=.10; z.inputs["Distance"].default_value=.004
    return m
LP=[(.001,.004),(.045,.0),(.052,.004),(.050,.012),(.062,.022),(.088,.045),(.102,.075),(.106,.100),(.100,.128),(.082,.152),(.064,.166),(.058,.176),(.060,.186),(.074,.197),(.084,.203),(.086,.206),(.083,.208),(.072,.200),(.057,.188),(.054,.176),(.060,.166),(.078,.150),(.096,.126),(.101,.100),(.097,.076),(.083,.048),(.058,.026),(.001,.020)]
def lota(name,m,loc=(0,0,0)): return lathe(name,LP,m,loc,dent=.045)
wat=pm("water",(.93,.97,1.0),.02,Transmission_Weight=1.0,IOR=1.333); wat.use_fake_user=True
def drop(r=.006):
    me=bpy.data.meshes.new("drop"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r); bm.to_mesh(me); bm.free(); me.materials.append(wat); me.polygons.foreach_set("use_smooth",[True]*len(me.polygons)); me.use_fake_user=True; return me
def drops(n,src,vel,t0,t1,ground,seed=1,r=(.6,1.4),life=1.2,me=None,spread=.01):
    """drops that fly in an arc: src(t), vel(rng) in metres; each one leaves once in [t0,t1]"""
    q=random.Random(seed); me=me or drop()
    for i in range(n):
        o=bpy.data.objects.new("dr",me); C.objects.link(o); T=t0+(t1-t0)*(i+q.random())/n; p=Vector(src(T))+Vector((q.gauss(0,spread),q.gauss(0,spread),0)); v=Vector(vel(q)); s=q.uniform(*r); f0=F(T); o.scale=(0,)*3; o.keyframe_insert("scale",frame=max(1,f0-1))
        for f in range(f0,min(N,f0+int(life*FPS))+1):
            u=(f-f0)/FPS; x=p+v*u+Vector((0,0,-4.9*u*u)); dead=x.z<ground; o.location=x; sp=abs(v.z-9.8*u); k=1+min(1.6,sp*.35); o.scale=(0,)*3 if dead else(s/k**.5,s/k**.5,s*k); o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
            if dead: break
def ground(name,size,cx,cy,n=520,amp=.045,scale=1.6,wet=None,tint=(.95,.80,.62)):
    """cracked clay with real depth"""
    m=ph.tex(["mud_cracked_dry_03","mud_cracked_dry"],scale,tint=tint,name=name+"M",res="4k"); a=ph.first("textures",["mud_cracked_dry_03","mud_cracked_dry"]); f=ph.get("https://api.polyhaven.com/files/"+a); im=ph.img(f["Displacement"]["1k"]["jpg"]["url"],"Non-Color"); w,h=im.size; px=np.empty(w*h*4,np.float32); im.pixels.foreach_get(px); H=px.reshape(h,w,4)[...,0]
    g=np.linspace(-size/2,size/2,n+1); X_,Y_=np.meshgrid(g+cx,g+cy); u=((X_/scale)%1*w).astype(int)%w; v=((Y_/scale)%1*h).astype(int)%h; Z_=(H[v,u]-H.mean())*amp; V_=np.stack([X_.ravel(),Y_.ravel(),Z_.ravel()],1); I=np.arange((n+1)**2).reshape(n+1,n+1); Q_=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name); me.from_pydata(V_.tolist(),[],Q_.tolist()); o=obj(name,me,m)
    b=m.node_tree.nodes["Principled BSDF"]
    if wet:   # dark wet patch that grows: empty wet, radius = its scale
        nt=m.node_tree; tc=nt.nodes.new("ShaderNodeTexCoord"); tc.object=wet; ln=nt.nodes.new("ShaderNodeVectorMath"); ln.operation="LENGTH"; nt.links.new(tc.outputs["Object"],ln.inputs[0]); no=nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=2.2; nt.links.new(tc.outputs["Object"],no.inputs[0]); ad=nt.nodes.new("ShaderNodeMath"); ad.operation="MULTIPLY_ADD"; ad.inputs[1].default_value=.9; nt.links.new(no.outputs[0],ad.inputs[0]); nt.links.new(ln.outputs["Value"],ad.inputs[2]); mr=nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=1.45; mr.inputs["From Max"].default_value=1.2; nt.links.new(ad.outputs[0],mr.inputs[0])
        src=b.inputs["Base Color"].links[0].from_socket; x=nt.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="MULTIPLY"; x.inputs[7].default_value=(.30,.27,.25,1); nt.links.new(mr.outputs[0],x.inputs[0]); nt.links.new(src,x.inputs[6]); nt.links.new(x.outputs[2],b.inputs["Base Color"])
        rs=b.inputs["Roughness"].links[0].from_socket; y=nt.nodes.new("ShaderNodeMix"); nt.links.new(mr.outputs[0],y.inputs[0]); nt.links.new(rs,y.inputs[2]); y.inputs[3].default_value=.16; nt.links.new(y.outputs[0],b.inputs["Roughness"])
    return o,m
hairm=pm("jata",(.020,.012,.008),.55,Specular_IOR_Level=.35); hairm.use_fake_user=True
_n=hairm.node_tree; _t=_n.nodes.new("ShaderNodeTexCoord"); _w=_n.nodes.new("ShaderNodeTexNoise"); _w.inputs["Scale"].default_value=220; _w.inputs["Detail"].default_value=6; _bp=_n.nodes.new("ShaderNodeBump"); _bp.inputs["Distance"].default_value=.0012; _n.links.new(_t.outputs["Object"],_w.inputs[0]); _n.links.new(_w.outputs[0],_bp.inputs["Height"]); _n.links.new(_bp.outputs[0],_n.nodes["Principled BSDF"].inputs["Normal"])
[setattr(_n.nodes["Principled BSDF"].inputs["Specular IOR Level"],"default_value",.18)]; _r=_n.nodes.new("ShaderNodeValToRGB"); _r.color_ramp.elements[0].color=(.0035,.0022,.0016,1); _r.color_ramp.elements[1].color=(.034,.017,.008,1); _r.color_ramp.elements[1].position=.75; _n.links.new(_w.outputs[0],_r.inputs[0]); _n.links.new(_r.outputs[0],_n.nodes["Principled BSDF"].inputs["Base Color"])
cot=ph.tex(["rough_linen","cotton_jersey","fabric_pattern_05","hessian_230","denim_fabric"],.35,tint=(.80,.52,.28),name="cotton"); cot.use_fake_user=True

def pleats(name,rows,m,n=60,k=7,depth=.013,seed=2):
    """soft hanging cloth with uneven folds: rows = [(left point, right point), ...] from the waist down; flat at the waist, deeper towards the hem"""
    v=[]; R_=smooth_line([(*a,) for a,b in rows],7),smooth_line([(*b,) for a,b in rows],7); M_=len(R_[0]); nz=lambda *p:noise.noise(Vector(p))
    for j,(a,b) in enumerate(zip(*R_)):
        u=j/(M_-1); d=(b-a); nrm=d.cross(Vector((0,0,1))).normalized()
        for i in range(n+1):
            w=i/n; ph_=w*k*2*math.pi+2.6*nz(w*2.3,u*1.1,seed)+.9*math.sin(u*3); fold=math.sin(ph_)*(.55+.9*nz(w*3.1,seed,1)); big=1.3*nz(w*1.7,u*1.6,seed+5)
            v.append(a+d*(w+.010*math.sin(ph_*1.0+1.3))+nrm*depth*((.25+1.15*u)*fold+(.4+u)*big)+Vector((0,0,-.045*u*u*(.5+nz(w*2.7,seed,9))-.012*math.sin(w*math.pi)*(1-u))))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(M_-1) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=obj(name,me,m); so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.0022; s_=o.modifiers.new("s","SUBSURF"); s_.levels=1; s_.render_levels=1; return o
