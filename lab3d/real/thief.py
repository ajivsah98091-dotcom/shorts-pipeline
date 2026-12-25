"""10KF 11, first scene (0 to 8.2 s): the thief takes the suitcase and leaves the money."""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/berlin.py").read())
import act,numpy as np
from act import Actor,tr,ez
from mathutils import Matrix,Euler,Quaternion
CUT=[0,2.5,4.05,4.75,5.70]; END=N/FPS; F=lambda t:int(round(t*FPS))+1; cf=[F(c)-1 for c in CUT[1:]]; shot=lambda f: sum(f>=F(c) for c in CUT)-1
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
src=open("/home/user/real/street.py").read(); i=src.index("SAT,VARY="); j=src.index("hero,hr_="); exec(src[i:j])
th,tr_=human("THIEF",age=.62,weight=.38,muscle=.6,height=.5,skin=sk("jartur69_middleage_slavic_male_with_genitals_and_beard"),hair=hr("short02"),clothes=c_("toigo_wool_pants","toigo_fisherman_sweater","toigo_ankle_boots_male","jujube_newsboy_cap"),
 expr=lambda b:expr(b,eyebrows_left_down=.35,eyebrows_right_down=.35,eyebrows_left_inner_up=.2,eyebrows_right_inner_up=.2,eye_left_slit=.25,eye_right_slit=.25,mouth_corner_puller=.12,mouth_open=.0))
dull(th,(.40,.46,.36)); cap(th)
def under(b,rig):
    """hides the skin under pullover, suit and trousers, so that nothing pokes through"""
    bn=rig.data.bones; top=bn["clavicle_l"].head_local.z-.075; hid={"spine_01","spine_02","spine_03","clavicle_l","clavicle_r","upperarm_l","upperarm_r","pelvis"}; gi={g.index:g.name for g in b.vertex_groups if g.name in bn}; g=b.vertex_groups.new(name="under"); n=[]
    for v in b.data.vertices:
        w=[(q.weight,gi[q.group]) for q in v.groups if q.group in gi]
        if w and max(w)[1] in hid and v.co.z<top: n.append(v.index)
    g.add(n,1,"REPLACE"); m=b.modifiers.new("under","MASK"); m.vertex_group="under"; m.invert_vertex_group=True
under(th,tr_)
def tuck(b):
    """trousers end under the pullover: nothing green shines through its hem"""
    ch=[o for o in b.parent.children_recursive if o.type=="MESH"]; p=[o for o in ch if "pants" in o.name]; t=[o for o in ch if "sweater" in o.name or "t-shirt" in o.name]
    if not p or not t: return
    hem=min(v.co.z for v in t[0].data.vertices); p=p[0]; g=p.vertex_groups.new(name="tuck"); n=[v.index for v in p.data.vertices if v.co.z>hem+.045]; print("TUCK",round(hem,2),len(n),len(p.data.vertices)); g.add(n,1,"REPLACE"); m=p.modifiers.new("tuck","MASK"); m.vertex_group="tuck"; m.invert_vertex_group=True
tuck(th)
T=Actor(tr_)
# ---------- the suitcase (own space: long side x, opening +z, handle at -y) ----------
lea=ph.tex(["brown_leather","fabric_leather_01"],.6,tint=(.62,.44,.30),rough=.05); lin=pm("lining",(.34,.27,.18),.95); met=pm("met",(.45,.36,.20),.35,Metallic=.9); strap=pm("strap",(.10,.05,.025),.5)
SX,SY,SZ,TH=.64,.44,.10,.012
def shell(name,par):
    o=[]
    def b(m,x0,x1,y0,y1,z0,z1,bev=.006):
        me=bpy.data.meshes.new(name); v=[(a,q,c) for a in(x0,x1) for q in(y0,y1) for c in(z0,z1)]; me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m); q=bpy.data.objects.new(name,me); C.objects.link(q); q.parent=par; bv=q.modifiers.new("b","BEVEL"); bv.width=bev; bv.segments=3; o.append(q)
    b(lea,-SX/2,SX/2,-SY/2,SY/2,-SZ,-SZ+TH); b(lin,-SX/2+TH,SX/2-TH,-SY/2+TH,SY/2-TH,-SZ+TH,-SZ+TH+.003,.001)
    for s in(-1,1):
        b(lea,min(s*SX/2,s*(SX/2-TH)),max(s*SX/2,s*(SX/2-TH)),-SY/2,SY/2,-SZ,0); b(lea,-SX/2,SX/2,min(s*SY/2,s*(SY/2-TH)),max(s*SY/2,s*(SY/2-TH)),-SZ,0)
        b(strap,s*.19-.018,s*.19+.018,-SY/2-.004,SY/2+.004,-SZ-.004,.0,.003)
        for t in(-1,1): b(met,min(s*(SX/2-.05),s*(SX/2+.004)),max(s*(SX/2-.05),s*(SX/2+.004)),min(t*(SY/2-.05),t*(SY/2+.004)),max(t*(SY/2-.05),t*(SY/2+.004)),-SZ-.004,-SZ+.03,.003)
    return o
case=bpy.data.objects.new("CASE",None); C.objects.link(case); case.rotation_mode="QUATERNION"; lid=bpy.data.objects.new("LID",None); C.objects.link(lid); lid.parent=case; lid.location=(0,SY/2,0)
shell("base",case); li=bpy.data.objects.new("LIDIN",None); C.objects.link(li); li.parent=lid; li.location=(0,-SY/2,0); li.rotation_euler=(math.pi,0,0); shell("lid",li)
cu=bpy.data.curves.new("h","CURVE"); cu.dimensions="3D"; cu.bevel_depth=.011; sp=cu.splines.new("BEZIER"); sp.bezier_points.add(2)
for p,co in zip(sp.bezier_points,((-.075,-SY/2,0),(0,-SY/2-.055,0),(.075,-SY/2,0))): p.co=co; p.handle_left_type=p.handle_right_type="AUTO"
h=bpy.data.objects.new("handle",cu); C.objects.link(h); h.parent=case; cu.materials.append(strap)
# ---------- poses, picture by picture ----------
GX,GY=-4.62,1.15      # where the suitcase stands (on the sidewalk)
DX,DY=-2.45,1.25      # where he empties it (on the road)
eL,eR=[bpy.data.objects.new(n,None) for n in("gripL","gripR")]; [C.objects.link(e) for e in(eL,eR)]
T.grip("l",eL); T.grip("r",eR); T.fist("l",66); T.fist("r",72)
stand_q=Quaternion((1,0,0),math.radians(-90))          # standing on its long side, handle up
def key(o,f,loc,q=None): o.location=loc; o.keyframe_insert("location",frame=f); (q is not None) and (setattr(o,"rotation_quaternion",q),o.keyframe_insert("rotation_quaternion",frame=f))
def lidk(f,a): lid.rotation_euler=(-math.radians(a),0,0); lid.keyframe_insert("rotation_euler",frame=f)
runfr=[]
smile=th.data.shape_keys.key_blocks.get("mouth_corner_puller"); 
for f in range(1,N+1):
    t=(f-1)/FPS; s=shot(f); sm=.12
    if s==0:       # bends down to it, looks round, takes the handle
        k=tr(t,(0,.25),(.75,.75),(1.35,.72),(1.95,1),(2.5,.93)); yaw=tr(t,(0,0),(.55,0),(.9,48),(1.2,44),(1.5,-34),(1.72,-30),(2.0,0)); 
        T.pose(f,GX+.12,GY+.62,0,z=.14,drop=.02+.36*k,hip=-.16*k,feet=((.16,0,0),(-.20,.03*k,26*k)),bend=(20*k,20*k,14*k),neck=-16*k,head=(-12*k+tr(t,(0,14),(.6,10),(.9,-8),(1.7,-8),(2.0,12)),yaw,0),armL=(40,18*k,-52*k-10,10),armR=(41,40*k,-24-10*k,8))
        hand=Vector((GX,GY,.14+.22+.27)).lerp(Vector((GX-.16,GY+.42,.78)),1-tr(t,(0,0),(1.25,.15),(1.95,1))); up=tr(t,(2.05,0),(2.5,.10)); eR.location=hand+Vector((0,.05,.055+up)); T.hold("r",f,1); T.hold("l",f,0); eL.location=(0,0,0)
        key(case,f,(GX,GY,.14+SY/2+up),stand_q); lidk(f,2.2)
    elif s==1:     # turns it over and shakes the money out
        u=t-CUT[1]; a=-tr(u,(0,48),(.36,198),(.5,180)); sh=math.sin(u*34)*tr(u,(.38,0),(.5,1),(1.55,.8)); z=1.10+.045*sh+tr(u,(0,-.10),(.3,.08),(.6,0)); 
        T.pose(f,DX,DY+.50,-8,drop=.05+.02*abs(sh),hip=.02,feet=((.20,0,0),(-.14,0,8)),bend=(8+3*sh,7,4),neck=4,head=(22-4*sh,0,4),armL=(38,42,-62,6),armR=(38,42,-62,6))
        q=Quaternion((0,0,1),math.radians(172))@Quaternion((1,0,0),math.radians(a)); key(case,f,(DX,DY,z),q); lidk(f,tr(u,(0,70),(.36,112),(.6,100))+7*sh)
        M4=Matrix.Translation((DX,DY,z))@q.to_matrix().to_4x4()
        for e,sd in((eL,-1),(eR,1)): e.location=M4@Vector((sd*(SX/2+.05),0,-SZ*.5))
        T.hold("l",f,1); T.hold("r",f,1); sm=.2
    elif s==2:     # close: he looks into the empty case, grins, looks up
        u=t-CUT[2]; T.pose(f,DX,DY+.50,-8,drop=.03,hip=.02,feet=((.20,0,0),(-.14,0,8)),bend=(6,6,5),neck=2,head=(tr(u,(0,20),(.22,17),(.50,-6)),tr(u,(0,4),(.25,0),(.55,-26)),tr(u,(0,4),(.5,-3))),armL=(38,48,-70,6),armR=(38,48,-70,6)); sm=tr(u,(0,.2),(.32,1.0))
        zc=tr(u,(0,1.02),(.3,.99),(.6,.90)); q=Quaternion((0,0,1),math.radians(172))@Quaternion((1,0,0),math.radians(-24)); key(case,f,(DX,DY-.02,zc),q); lidk(f,tr(u,(0,118),(.45,118),(.65,60))); M4=Matrix.Translation((DX,DY-.02,zc))@q.to_matrix().to_4x4()
        for e,sd in((eL,-1),(eR,1)): e.location=M4@Vector((sd*(SX/2+.05),0,-SZ*.5))
        T.hold("l",f,1); T.hold("r",f,1)
    else:          # runs off down the street
        u=t-CUT[3]; d=3.7*u-.35*math.exp(-3*u); T.run(f,u,DX+.35+.16*u,DY+1.1+d,180-3,armR=lambda w:(36,-16*w-4,-24,0),phase=.12); T.hold("l",f,0); T.hold("r",f,0); runfr.append(f); lidk(f,2.2); sm=.7
    for e in(eL,eR): e.keyframe_insert("location",frame=f)
    if smile: smile.value=sm; smile.keyframe_insert("value",frame=f)
bpy.context.view_layer.update()
for f in runfr:    # the case hangs in his right hand
    S.frame_set(f); m=tr_.matrix_world@tr_.pose.bones["hand_r"].matrix; p=m@Vector((0,.07,0)); sw=math.sin(f*.42)*9; q=Quaternion((0,0,1),math.radians(90+177))@Quaternion((1,0,0),math.radians(-90+sw)); key(case,f,p-(q@Vector((0,-SY/2-.05,0))),q)
# ---------- the money: 48 bundles in the case, physics takes over when it is turned over ----------
bpy.ops.rigidbody.world_add(); RW=S.rigidbody_world; RW.collection=bpy.data.collections.new("rb"); RW.substeps_per_frame=16; RW.solver_iterations=20; f0,f1=F(CUT[1]),F(CUT[1])+66; RW.point_cache.frame_start=f0; RW.point_cache.frame_end=f1
def rb(o,typ,shape="BOX",fr=.7,bounce=.05):
    RW.collection.objects.link(o); r=o.rigid_body; r.type=typ; r.collision_shape=shape; r.friction=fr; r.restitution=bounce; r.use_margin=True; r.collision_margin=.002; return r
rb(bpy.data.objects["road"],"PASSIVE","MESH",.9,0); bun=[]; r=random.Random(12)
for z_ in range(4):
    for i in range(3):
        for j in range(4):
            o=bpy.data.objects.new("bun",bme); C.objects.link(o); o.rotation_mode="QUATERNION"; b=rb(o,"ACTIVE"); b.mass=.15; b.linear_damping=.12; b.angular_damping=.25; loc=Vector((-.195+.195*i,-.158+.105*j,-SZ+.032+.0365*z_)); rel=F(CUT[1]+.25+.045*(3-z_)*2.2+.10*r.random()+.012*(i+j)); b.kinematic=True; b.keyframe_insert("kinematic",frame=f0); b.keyframe_insert("kinematic",frame=rel-1); b.kinematic=False; b.keyframe_insert("kinematic",frame=rel)
            jit=Quaternion((0,0,1),r.gauss(0,.05)); bun.append((o,loc,jit,rel))
def cw(f): S.frame_set(f); bpy.context.view_layer.update(); return case.matrix_world.copy()
CM={f:cw(f) for f in range(f0,F(CUT[1]+1.2))}
for o,loc,jit,rel in bun:
    for f in range(f0,rel+1): m=CM[f]; o.location=m@loc; o.rotation_quaternion=m.to_quaternion()@jit; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_quaternion",frame=f)
act.cutkeys([o for o,*_ in bun],[])
P={o.name:[] for o,*_ in bun}
for f in range(f0,f1+1):
    S.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
    for o,*_ in bun: m=o.evaluated_get(dg).matrix_world; P[o.name].append((m.translation.copy(),m.to_quaternion()))
bpy.ops.rigidbody.world_remove()
for o,*_ in bun:
    o.animation_data_clear(); last=None; o.scale=(1,1,1)
    for k,(p,q) in enumerate(P[o.name]):
        if last and q.dot(last)<0: q=-q
        last=q; o.location=p; o.rotation_quaternion=q; o.keyframe_insert("location",frame=f0+k); o.keyframe_insert("rotation_quaternion",frame=f0+k)
    o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.hide_render=False; o.keyframe_insert("hide_render",frame=f0)
zs=[P[o.name][-1][0] for o,*_ in bun]; print("PILE z",round(min(p.z for p in zs),2),round(max(p.z for p in zs),2),"x",round(min(p.x for p in zs),2),round(max(p.x for p in zs),2),"y",round(min(p.y for p in zs),2),round(max(p.y for p in zs),2))
# a heap that was already full: more bundles lie there from the next picture on
for i in range(60):
    a=r.random()*6.28; q=abs(r.gauss(0,.42)); o=bpy.data.objects.new("bun2",bme); C.objects.link(o); o.location=(DX+q*math.cos(a)*1.1,DY-.05+q*math.sin(a),.068-.09*((DX+q*math.cos(a)*1.1)/3.6)**2+max(0,.10*(1-q/.35))*r.random()); o.rotation_euler=(r.gauss(0,.16),r.gauss(0,.16),r.random()*6.3); o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.keyframe_insert("hide_render",frame=F(CUT[3])-1); o.hide_render=False; o.keyframe_insert("hide_render",frame=F(CUT[3]))
# loose notes: out of the case, then over the street
me=bpy.data.meshes.new("loose"); g=6; v=[(-.085+.17*i/g,-.047+.094*j/2,.014*math.sin(i*1.1+j*.3)) for j in range(3) for i in range(g+1)]; me.from_pydata(v,[],[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(2) for i in range(g)]); me.materials.append(nm); uv=me.uv_layers.new()
for p in me.polygons:
    p.use_smooth=True
    for l_ in p.loop_indices: q=me.vertices[me.loops[l_].vertex_index].co; uv.data[l_].uv=((q.x+.085)/.17,(q.y+.047)/.094)
RZ=lambda x: .05-.09*(min(3.4,abs(x))/3.6)**2 if abs(x)<3.42 else .15
for i in range(150):
    o=bpy.data.objects.new("loose",me); C.objects.link(o); a,b,c=[r.random()*6.28 for _ in range(3)]
    if i<70: t0=CUT[1]+.30+r.random()*1.15; x0,y0,z0=DX+r.uniform(-.27,.27),DY+r.uniform(-.17,.17),1.0; vx,vy,vz=r.gauss(.25,.55),r.gauss(-.05,.45),r.uniform(-.9,.5); lo=False
    elif i<125: t0=-9; x0,y0,z0=r.gauss(-2.0,1.6),r.uniform(-2.8,12),0; vx=vy=vz=0; lo=True
    else: t0=CUT[3]-.3; x0,y0,z0=DX+r.uniform(-.8,1.8),DY+r.uniform(-.8,3.5),r.uniform(.1,1.2); vx,vy,vz=r.gauss(.4,.4),r.uniform(.3,1.5),r.uniform(-.2,.6); lo=False
    if lo:
        x0=max(-6,min(3.3,x0)); o.location=(x0,y0,RZ(x0)+.012); o.rotation_euler=(r.gauss(0,.1),r.gauss(0,.1),c); show=1 if i<96 else F(CUT[3]); 
        if show>1: o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.hide_render=False; o.keyframe_insert("hide_render",frame=show)
        continue
    land=None; x,y,z=x0,y0,z0; fs=F(t0); o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.hide_render=False; o.keyframe_insert("hide_render",frame=max(2,fs)); ra=[a,b,c]
    for f in range(fs,N+1):
        dt=1/FPS; u=(f-fs)*dt; vz+=(-1.15-vz)*dt*2.4; ax=.9*math.sin(u*5.2+a); ay=.7*math.cos(u*4.1+b); wd=.35; x+=(vx+ax*.5)*dt; y+=(vy+ay*.5+wd*.4)*dt; vx*=.975; vy*=.985; z+=(vz+.35*math.sin(u*6+c))*dt; gz=RZ(x)+.012
        if z<=gz: z=gz; ra=[.05*math.sin(a),.05*math.sin(b),ra[2]]; land=f
        else: ra=[ra[0]+dt*(4.5*math.sin(u*2.2+a)+1.5),ra[1]+dt*3.8*math.cos(u*2.7+b),ra[2]+dt*1.4]
        o.location=(x,y,z); o.rotation_euler=ra; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
        if land: break
# notes sticking out of the closed case in the first picture
for i in range(9):
    o=bpy.data.objects.new("stick",me); C.objects.link(o); o.parent=case; sx=r.uniform(-.24,.24); o.location=(sx,-SY/2-.02,r.uniform(-.006,.006)); o.rotation_euler=(r.gauss(0,.35),r.gauss(0,.25),math.pi/2+r.gauss(0,.4)); o.keyframe_insert("hide_render",frame=1); o.hide_render=True; o.keyframe_insert("hide_render",frame=f0)
# ---------- people in the street: they do not care about the cash ----------
src2=src[src.index("hero,hr_="):src.index("W=[(\"M1\"")]; src2=src2.replace('phase=.1)','phase=.1,y0=17.2)').replace("speed=V","speed=1.02").replace("-V*","-1.02*").replace("dull(hero,(.62,.56,.50))","dull(hero,(.55,.40,.34)); cap(hero)"); ROAD=.05; V=1.02; exec(src2)
for l in hr_.animation_data.action.layers:
    for st in l.strips:
        for cb in st.channelbags:
            for fc in cb.fcurves:
                if fc.data_path=="location" and fc.array_index==2 and len(fc.keyframe_points)==N:
                    for k in fc.keyframe_points: k.co.y=ROAD
W=[("M1",dict(age=.7,weight=.6,skin=sk("middleage_caucasian_male"),hair=hr("short03"),clothes=c_("toigo_male_double-breasted_suit","shoes01","fedora01")),(.42,.38,.34),(-.72,10.6,0,1.18,.3),0),
 ("F1",dict(gender=0,age=.6,skin=sk("middleage_caucasian_female"),hair=hr("bob02"),clothes=c_("toigo_female_double-breasted_suit","cortu_t-bar","aethelraed_unraed_cloche_hat")),(.56,.40,.38),(-3.0,13.5,0,1.12,.0),0),
 ("M2",dict(age=.55,weight=.4,height=.6,skin=sk("young_caucasian_male"),hair=hr("short04"),clothes=c_("toigo_male_suit_3","shoes02","fedora_cocked")),(.46,.42,.40),(-4.9,-6.2,180,1.25,.65),0),
 ("M3",dict(age=.8,weight=.55,height=.45,skin=sk("old_caucasian_male"),hair=hr("short02"),clothes=c_("toigo_male_suit_tie_and_jacket","shoes01","jujube_newsboy_cap")),(.44,.42,.40),(4.5,12,0,1.0,.4),0),
 ("F2",dict(gender=0,age=.75,weight=.6,skin=sk("old_caucasian_female"),hair=hr("bob01"),clothes=c_("toigo_female_suit","cortu_t-bar")),(.44,.40,.50),(-5.1,6.4,60),1),
 ("M4",dict(age=.6,weight=.5,height=.58,skin=sk("middleage_caucasian_male"),clothes=c_("toigo_fisherman_sweater","toigo_wool_pants","toigo_ankle_boots_male","fedora01")),(.40,.44,.50),(-5.0,7.3,75),1),
 ("F4",dict(gender=0,age=.55,skin=sk("young_caucasian_female"),hair=hr("bob01"),clothes=c_("toigo_female_double-breasted_suit","cortu_t-bar","aethelraed_unraed_cloche_hat")),(.40,.46,.44),(-.15,-3.4,180,1.2,.2),0)]
for nme,kw,tint,a,still in W:
    try:
        b,rg=human(nme,**{k:v for k,v in kw.items() if k!="clothes"},clothes=[x for x in kw["clothes"] if x],expr=lambda b:expr(b,mouth_corner_puller=random.uniform(0,.3),eyebrows_left_down=.25,eyebrows_right_down=.25)); dull(b,tint); cap(b)
        gz=.14 if abs(a[0])>3.6 else RZ(a[0])
        if still: walk.stand(rg,N,a[0],a[1],a[2],seed=int(a[1]*10),look=20)
        else:
            walk.walk(rg,N,speed=a[3],x0=a[0],y0=a[1],face=a[2],phase=a[4],stoop=1,step=.62 if kw.get("gender",1) else .54)
            for l in rg.animation_data.action.layers:
                for st in l.strips:
                    for cb in st.channelbags:
                        for fc in cb.fcurves:
                            if fc.data_path=="location" and fc.array_index==2 and len(fc.keyframe_points)==N:
                                for k in fc.keyframe_points: k.co.y=gz
        rg.location.z=gz
    except Exception: import traceback; print("PERSON",nme); traceback.print_exc()
# ---------- light: low autumn sun down the street ----------
ph.sky(["kloofendal_28d_misty_puresky"],.75); w=S.world.node_tree; im=[n for n in w.nodes if n.type=="TEX_ENVIRONMENT"][0].image; px=np.empty(im.size[0]*im.size[1]*4,np.float32); im.pixels.foreach_get(px); px=px.reshape(im.size[1],im.size[0],4)[...,:3].sum(2); yy,xx=np.unravel_index(px.argmax(),px.shape); th_=2*math.pi*((xx+.5)/im.size[0]-.5); ah=math.atan2(math.sin(th_),-math.cos(th_)); aw=math.radians(94); [n for n in w.nodes if n.type=="MAPPING"][0].inputs["Rotation"].default_value[2]=ah-aw; print("SUN in sky elevation",round(180*((yy+.5)/im.size[1]-.5),1))
l=bpy.data.lights.new("sun","SUN"); l.energy=3.4; l.angle=.03; l.color=(1,.80,.56); o=bpy.data.objects.new("sun",l); el=math.radians(27); d=Vector((-math.cos(aw)*math.cos(el),-math.sin(aw)*math.cos(el),-math.sin(el))); o.rotation_euler=d.to_track_quat("-Z","Y").to_euler(); C.objects.link(o)
def fill(name,loc,tgt,e,size,col,spans):
    l=bpy.data.lights.new(name,"AREA"); l.energy=e; l.size=size; l.color=col; o=bpy.data.objects.new(name,l); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); C.objects.link(o)
    for f in range(1,N+1):
        if f==1 or shot(f)!=shot(f-1): o.hide_render=shot(f) not in spans; o.keyframe_insert("hide_render",frame=f)
fill("f0",(-2.6,-1.6,2.0),(GX,GY,.8),45,1.4,(1,.86,.70),(0,)); fill("f1",(-.9,-1.9,2.2),(DX,DY,1.1),60,1.5,(1,.88,.74),(1,2))
for i,yy_ in enumerate((14,24,40)):
    m=bpy.data.materials.new("haze"); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o_=n.nodes.new("ShaderNodeOutputMaterial"); mx=n.nodes.new("ShaderNodeMixShader"); t_=n.nodes.new("ShaderNodeBsdfTransparent"); em=n.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(.95,.78,.56,1); em.inputs[1].default_value=.75; mx.inputs[0].default_value=(.06,.13,.24)[i]; n.links.new(t_.outputs[0],mx.inputs[1]); n.links.new(em.outputs[0],mx.inputs[2]); n.links.new(mx.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,yy_,38),rotation=(math.pi/2,0,0)); h=bpy.context.object; h.scale=(90,78,1); h.data.materials.append(m); h.visible_shadow=False; h.visible_diffuse=False; h.visible_glossy=False
# ---------- camera ----------
cam=bpy.data.cameras.new("cam"); co=bpy.data.objects.new("cam",cam); C.objects.link(co); S.camera=co; cam.sensor_fit="VERTICAL"; cam.sensor_height=36; tg=bpy.data.objects.new("tg",None); C.objects.link(tg); t=co.constraints.new("TRACK_TO"); t.target=tg; t.track_axis="TRACK_NEGATIVE_Z"; t.up_axis="UP_Y"; cam.dof.use_dof=True; cam.dof.focus_object=tg
SH=[(35,2.2,(-3.75,-1.10,.70),(-4.56,1.45,1.12),(-3.92,-.72,.78),(-4.56,1.45,1.02)),
 (34,2.2,(-1.35,-1.35,.62),(DX+.02,DY+.15,.98),(-1.55,-1.05,.50),(DX+.02,DY+.15,.86)),
 (74,2.0,(-1.95,-.95,1.60),(DX,DY+.42,1.50),(-2.05,-.68,1.60),(DX,DY+.42,1.54)),
 (30,2.8,(-2.75,-.35,.24),(-2.15,3.6,.95),(-2.65,-.20,.27),(-2.05,5.6,1.0)),
 (30,4.0,(-1.75,-2.9,1.15),(-1.75,5.0,.95),(-1.5,-3.6,2.45),(-1.7,5.0,.80))]
for f in range(1,N+1):
    s=shot(f); a=CUT[s]; b=(CUT+[END])[s+1]; k=((f-1)/FPS-a)/(b-a); k=1-(1-k)**1.6; le,fs,c0,t0,c1,t1=SH[s]; hh=.006 if s!=3 else .016; j=Vector((hh*math.sin(f*.35)+hh*.5*math.sin(f*.9),0,hh*math.sin(f*.41+1)))
    co.location=Vector(c0).lerp(Vector(c1),k)+j; tg.location=Vector(t0).lerp(Vector(t1),k)+j*.6; cam.lens=le; cam.dof.aperture_fstop=fs
    for o,p in((co,"location"),(tg,"location"),(cam,"lens")): o.keyframe_insert(p,frame=f)
    cam.dof.keyframe_insert("aperture_fstop",frame=f)
act.cutkeys([tr_,case,lid,eL,eR,co,tg,cam,th.data.shape_keys],cf)
R_=S.render; R_.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=64; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=16; c.sample_clamp_indirect=4; R_.use_persistent_data=True
S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; S.view_settings.exposure=.1; R_.resolution_x,R_.resolution_y=1080,1920; R_.image_settings.file_format="JPEG"; R_.image_settings.quality=94; R_.use_motion_blur=True; R_.motion_blur_shutter=.4; R_.motion_blur_position="START"
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath="/tmp/real/scene.blend",compress=True); print("SAVED objects",len(S.objects),"MB",os.path.getsize("/tmp/real/scene.blend")//1000000)
