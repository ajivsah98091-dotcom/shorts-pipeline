"""Test 2026-12-29: stylised man, library movements (Quaternius, CC0; downloaded at build time, not committed). Not part of any daily video."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
from people2 import *
import subprocess
R="/tmp/char";os.makedirs(R,exist_ok=True)
def get(repo,sha,paths):
    d=R+"/"+repo.split("/")[1]
    if os.path.exists(d): return
    for c in(["git","clone","-q","--filter=blob:none","--no-checkout","https://github.com/"+repo,d],["git","-C",d,"checkout","-q",sha,"--",*paths]): subprocess.run(c,check=True)
get("trebeljahr/quaternius-showcase","e47a86cdc6a7c57ea8c8e515602953da2e24c50e",["public/glb/modular_men","public/glb/modular_women","public/glb/house_interior_pack"])
get("J-Ponzo/gltf-universal-animation-library","e24c23cf2a1323488a3faa226ea7ea21f644b73e",["glTF"])
R=R;G=R+"/quaternius-showcase/public/glb/"
S=bpy.context.scene;S.render.fps=24;N=120;CUT=55;S.frame_start,S.frame_end=1,N
lib=Lib(R+"/gltf-universal-animation-library/glTF/AnimationLibrary_Godot_Standard.gltf")
p=Person(G+"modular_men/Suit.glb");p.k=p.hip.z/lib.hip0.z
ID=({b:Q() for b in set(MAP.values())},V())
LEGS=[f"{a}.{s}" for a in("UpperLeg","LowerLeg","Foot") for s in"LR"]
ARM=["Shoulder.L","UpperArm.L","LowerArm.L","Hand.L"]+[b for b in MAP if b.endswith(".L") and b[0] in "IMRPT" and b!="Torso"]
def stand(q): return mix(q,ID,.62,LEGS)
X=lambda d:Q((1,0,0),math.radians(d)); Z=lambda d:Q((0,0,1),math.radians(d))
def pose(f):
    add={}
    if f<CUT: return lib.at("Walk_Loop",f*1.0,True),add
    w=lib.at("Walk_Loop",f,True);i=stand(lib.at("Idle_Loop",f-CUT,True))
    q=mix(w,i,ease(f,CUT-6,CUT+7))
    t=6*ease(f,62,79);q=mix(q,stand(lib.at("PickUp_Table",t)),ease(f,60,67))
    hold=stand(lib.at("Idle_Torch_Loop",f-80,True));q=mix(q,hold,ease(f,81,95))
    hit=stand(lib.at("Hit_Chest",min(4,4*ease(f,97,101))));u=.95*ease(f,96,101)*(1-.6*ease(f,104,116));q=mix(q,hit,u,[b for b in MAP if b not in ARM and b not in LEGS])
    grip=ease(f,75,81)*(1-ease(f,84,95));q=mix(q,mix(q,hold,1),0)
    FI=[b for b in ARM if b[0] in "IMRPT"]
    q=mix(q,q,0)
    look=ease(f,83,92)*(1-ease(f,105,112));cam=ease(f,105,112)
    add["Head"]=Z(14*look+26*cam)@X(-13*look+2*cam);add["Neck"]=Z(5*look+9*cam)
    # bring the find closer to the face
    b=ease(f,84,95);add["UpperArm.L"]=Z(-10*b)
    for n in ARM[2:]: add[n]=Z(-34*b)@X(-16*b)
    li=ease(f,57,66)*(1-ease(f,72,78))
    for n in ARM[2:]: add[n]=add.get(n,Q())@X(-30*li)
    return q,add
# soles: ankle, heel, toe in the rest frame of each foot
def soles(P):
    r={}
    for s in"LR":
        n="Foot."+s;a=p.mw@p.arm.data.bones[n].matrix_local;w=p.mw@P[n]@p.arm.data.bones[n].matrix_local.inverted()@p.mw.inverted();c=a.translation
        r[s]=[w@V((c.x,c.y+.06,0)),w@V((c.x,c.y-.09,0)),w@V((c.x,c.y-.19,0.005))]
    return r
root=V();old=None;track=[]
hand={}
GRIP=.30;_,FIST,_=p.solve(lib.at("Idle_Loop",0))
for f in range(1,N+1):
    q,add=pose(f);P,L,l=p.solve(q,add)
    # held object: fingers keep the open hand of the grab (78) and close only a little, so nothing cuts through
    if f==78: OPEN={n:L[n].copy() for n in ARM[4:]}
    if f>=78:
        for n in OPEN: L[n]=OPEN[n].slerp(FIST[n] if FIST[n].dot(OPEN[n])>=0 else -FIST[n],GRIP*ease(f,78,84))
    p.key(f,L,l)
    so=soles(P);pts=[(s,i,so[s][i]) for s in"LR" for i in range(3)]
    z=-min(x[2].z for x in pts)
    if old:
        s,i,w=old;root=V((root.x+w.x-so[s][i].x-0,root.y+w.y-so[s][i].y,0)) if False else V((0,0,0))+V((w.x-so[s][i].x,w.y-so[s][i].y,0))
    low=min(pts,key=lambda x:x[2].z-(.012 if old and x[0]==old[0] else 0))
    s,i,c=low;old=(s,i,V((c.x+root.x,c.y+root.y,0)))
    track.append(V((root.x*.0,root.y,z)));hand[f]=(P["Hand.L"].copy())
end=track[-1].y
# light smoothing of the root path
for f in range(1,N+1):
    a=[track[min(max(j,0),N-1)] for j in range(f-2,f+1)];m=sum(a,V())/len(a)
    p.root.location=(0,m.y-end+(.16 if f<CUT else 0),track[f-1].z);p.root.keyframe_insert("location",frame=f)
print("walked",round(end-track[0].y,2),"z",[round(t.z,3) for t in track[::10]])
Hw=lambda f:Matrix.Translation(V((0,track[f-1].y-end,track[f-1].z)))@p.mw@hand[f]@Matrix.Scale(1/p.mw.to_scale().x,4)
# --- look
def mat(n,c,r=.5,m=0,e=0):
    a=bpy.data.materials.new(n);a.use_nodes=True;b=a.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(*c,1);b.inputs["Roughness"].default_value=r;b.inputs["Metallic"].default_value=m
    if e:b.inputs["Emission Color"].default_value=(*c,1);b.inputs["Emission Strength"].default_value=e
    return a
import bmesh
for m in p.mesh:
    bm=bmesh.new();bm.from_mesh(m.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-6)
    for fa in bm.faces: fa.smooth=True
    bm.to_mesh(m.data);bm.free()
    if m.data.has_custom_normals:
        bpy.context.view_layer.objects.active=m;bpy.ops.mesh.customdata_custom_splitnormals_clear()
    if "Head" in m.name:
        me=m.data;mw=m.matrix_world;inv=mw.inverted().to_3x3();idx={}
        for fa in me.polygons: idx.setdefault(me.materials[fa.material_index].name.split(".")[0],set()).update(fa.vertices)
        print("face",{k:(len(v),[round(sum((mw@me.vertices[i].co)[a] for i in v)/len(v),3) for a in range(3)]) for k,v in idx.items()})
        m.shape_key_add(name="Basis");up=m.shape_key_add(name="brows");bl=m.shape_key_add(name="blink")
        for i in idx["Eyebrows"]: up.data[i].co+=inv@V((0,-.001,.016))
        for sd in(-1,1):
            e=[i for i in idx["Eye"] if (mw@me.vertices[i].co).x*sd>0]
            if not e: continue
            cz=min((mw@me.vertices[i].co).z for i in e)
            for i in e: bl.data[i].co+=inv@V((0,.0,(cz-(mw@me.vertices[i].co).z)*.92))
        for f,v in((1,0),(96,0),(100,1),(120,1)): up.value=v;up.keyframe_insert("value",frame=f)
        for c in(20,68,90,109): 
            for f,v in((c-2,0),(c,1),(c+2,0)): bl.value=v;bl.keyframe_insert("value",frame=f)
    s=m.modifiers.new("s","SUBSURF");s.levels=s.render_levels=1
    m.modifiers.move(len(m.modifiers)-1,len(m.modifiers)-1)
COL={"Skin":((.74,.43,.28),.5),"Hair":((.07,.035,.02),.45),"Eyebrows":((.05,.025,.015),.6),"Eye":((.02,.015,.012),.15),"Suit":((.035,.06,.13),.65),"White":((.85,.85,.82),.7),"Tie":((.5,.04,.05),.5),"Black":((.015,.013,.012),.3)}
for m in p.mesh:
    for sl in m.material_slots:
        k=sl.material.name.split(".")[0]
        if k in COL: sl.material=bpy.data.materials.get("C"+k) or mat("C"+k,*COL[k])
H=next(m for m in p.mesh if "Head" in m.name);p.arm.data.pose_position="REST";bpy.context.view_layer.update()
from mathutils.bvhtree import BVHTree
me=H.data;T=BVHTree.FromPolygons([H.matrix_world@v.co for v in me.vertices],[tuple(f.vertices) for f in me.polygons if me.materials[f.material_index].name=="CSkin"])
MZ=1.652;hit=T.ray_cast(V((0,-1,MZ)),V((0,1,0)));print("mouth",hit[0],"nose",[ (z,round(T.ray_cast(V((0,-1,z)),V((0,1,0)))[0].y,3)) for z in(1.62,1.64,1.66,1.68,1.70,1.72)])
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=32,ring_count=16);mo=bpy.context.object;mo.data.materials.append(mat("mouth",(.12,.02,.02),.5));bpy.ops.object.shade_smooth()
mw0=p.root.matrix_world.copy();b=p.arm.data.bones["Head"]
mo.parent=p.arm;mo.parent_type="BONE";mo.parent_bone="Head";bpy.context.view_layer.update()
mo.matrix_world=Matrix.Translation(hit[0]+V((0,-.001,0)))@Matrix.Rotation(math.radians(12),4,"X");bpy.context.view_layer.update()
k0=mo.scale.x
for f,w_,h_ in((1,.017,.0022),(96,.017,.0022),(100,.012,.015),(112,.011,.012),(116,.016,.005),(120,.018,.004)):
    mo.scale=(k0*w_,k0*.004,k0*h_);mo.keyframe_insert("scale",frame=f)
p.arm.data.pose_position="POSE"
def box(l,d,m,bev=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False);o.data.materials.append(m)
    b=o.modifiers.new("b","BEVEL");b.width=bev;b.segments=3;return o
wood=mat("wood",(.28,.13,.06),.4);dark=mat("dk",(.10,.05,.03),.45);wall=mat("wall",(.10,.20,.24),.85);floor=mat("floor",(.30,.17,.09),.35);cream=mat("cr",(.75,.66,.5),.7)
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(floor)
for i in range(-14,15): box((i*.28,0,.0005),(.006,14,.002),dark,.0005)
box((0,-2,3.1),(12,14,.1),cream);box((-2.6,0,2),(.1,14,4),wall);box((0,3.6,2),(12,.1,4),wall)
box((-2.53,0,.08),(.05,14,.16),cream);box((0,3.53,.08),(12,.05,.16),cream)
def asset(n,l,h,rz=0):
    o0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=G+"house_interior_pack/"+n+".glb");new=[o for o in bpy.data.objects if o not in o0]
    e=bpy.data.objects.new(n,None);S.collection.objects.link(e)
    for o in new:
        if o.parent is None:o.parent=e
    bpy.context.view_layer.update();bb=[o.matrix_world@V(c) for o in new if o.type=="MESH" for c in o.bound_box];lo=V([min(b[i] for b in bb) for i in range(3)]);hi=V([max(b[i] for b in bb) for i in range(3)])
    k=h/(hi.z-lo.z);e.scale=(k,)*3;e.rotation_euler=(0,0,math.radians(rz));e.location=V(l)-Matrix.Rotation(math.radians(rz),3,"Z")@V(((lo.x+hi.x)/2*k,(lo.y+hi.y)/2*k,lo.z*k));return e
for a in(("Bookshelf",(-2.25,.9,0),1.9,90),("Houseplant_3",(-2.1,-.55,0),1.1,0),("Light_Floor1",(1.5,2.6,0),1.7,0),("Door_1",(-.2,3.5,0),2.15,0),("Houseplant_5",(1.0,3.0,0),.9,0)):
    try:asset(*a)
    except Exception as e:print("asset",a[0],e)
g=78;HW=Hw(g);tip=HW@V((0,.10,0));print("hand at grab",[round(x,3) for x in tip])
TZ=tip.z-.072
desk=box((tip.x-.1,tip.y-.18,TZ-.025),(1.5,.62,.05),wood)
for sx in(-1,1): box((tip.x-.1+sx*.68,tip.y-.18,TZ/2-.025),(.06,.56,TZ-.05),dark)
box((tip.x-.1,tip.y-.42,TZ-.23),(1.36,.03,.40),dark)
# the find: wallet with notes
wal=bpy.data.objects.new("wallet",None);wal.scale=(1.12,)*3;S.collection.objects.link(wal)
note=mat("note",(.20,.42,.22),.75);edge=mat("edge",(.62,.72,.56),.8);band=mat("band",(.85,.80,.68),.6)
for l,d,m,b in(((0,0,0),(.165,.078,.028),edge,.002),((0,0,.0145),(.163,.076,.002),note,.0008),((0,0,-.0145),(.163,.076,.002),note,.0008),((0,0,0),(.034,.081,.033),band,.001)):
    o=box(l,d,m,b);o.parent=wal
for z in(.0158,-.0158):
    for x in(-.052,.052):
        bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=.0008,location=(x,0,z));o=bpy.context.object;o.data.materials.append(edge);o.parent=wal
W0=Matrix.Translation(V((tip.x-.035,tip.y+.015,TZ+.017)))@Matrix.Rotation(math.radians(12),4,"Z");wal.rotation_mode="QUATERNION"
for f in range(1,N+1):
    M=W0 if f<=g else Hw(f)@HW.inverted()@W0
    wal.location,wal.rotation_quaternion,_=M.decompose();wal.keyframe_insert("location",frame=f);wal.keyframe_insert("rotation_quaternion",frame=f)
# a lamp and paper on the desk
box((tip.x-.5,tip.y-.1,TZ+.004),(.22,.30,.006),cream,.001)
def light(k,l,aim,e,c,s):
    d=bpy.data.lights.new("l",k);d.energy=e;d.color=c
    if k=="AREA":d.size=s
    q=bpy.data.objects.new("l",d);q.location=l;q.rotation_euler=(V(aim)-V(l)).to_track_quat("-Z","Y").to_euler();S.collection.objects.link(q)
light("AREA",(2.6,-2.6,2.9),(0,0,1.1),190,(1,.80,.58),1.6);light("AREA",(-1.9,-2.4,2.2),(0,0,1.2),60,(.55,.75,1),2);light("AREA",(.9,2.9,2.7),(0,.5,1.3),150,(1,.62,.34),1);light("AREA",(-.6,1.6,2.95),(-.8,1.6,0),70,(1,.85,.7),2)
w=bpy.data.worlds.new("w");S.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.05,.06,.08,1)
cd=bpy.data.cameras.new("c");co=bpy.data.objects.new("c",cd);S.collection.objects.link(co);S.camera=co
cd.dof.use_dof=False
for f in range(1,N+1):
    if f<CUT: u=f/CUT;loc=V((2.15,-2.35+.2*u,1.2));y=track[f-1].y-end;aim=V((0,y*.85-.08,.98));cd.lens=36
    else: u=.12*ease(f,CUT,80)+.88*ease(f,80,103);loc=V((1.0-.30*u,-2.15+.50*u,1.50+.05*u));aim=V((.0,-.14-.02*u,1.25+.17*u));cd.lens=42+4*u
    co.location=loc;co.rotation_euler=(aim-loc).to_track_quat("-Z","Y").to_euler()
    for a in("location","rotation_euler"):co.keyframe_insert(a,frame=f)
    cd.keyframe_insert("lens",frame=f)
for o in lib.new: bpy.data.objects.remove(o)
S.render.engine="CYCLES";S.cycles.samples=40;S.cycles.use_denoising=True;S.view_settings.view_transform="AgX"
try:S.view_settings.look="AgX - Medium High Contrast"
except Exception as e:print(e)
S.render.resolution_x,S.render.resolution_y=1080,1920;S.render.image_settings.file_format="JPEG";S.render.image_settings.quality=94
os.makedirs("/tmp/real",exist_ok=True);out="/tmp/real/scene.blend"
bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=out,compress=True);print("SAVED",out)
