"""Stylised people with real movements (Quaternius, CC0): load a figure, sample library clips, blend, plant the feet, key."""
import bpy, math
from mathutils import Matrix, Vector as V, Quaternion as Q
MAP={"Hips":"DEF-hips","Abdomen":"DEF-spine.001","Torso":"DEF-spine.002","Chest":"DEF-spine.003","Neck":"DEF-neck","Head":"DEF-head"}
for s in "LR":
    MAP.update({f"Shoulder.{s}":f"DEF-shoulder.{s}",f"UpperArm.{s}":f"DEF-upper_arm.{s}",f"LowerArm.{s}":f"DEF-forearm.{s}",f"Hand.{s}":f"DEF-hand.{s}",
      f"UpperLeg.{s}":f"DEF-thigh.{s}",f"LowerLeg.{s}":f"DEF-shin.{s}",f"Foot.{s}":f"DEF-foot.{s}",f"Thumb2.{s}":f"DEF-thumb.02.{s}",f"Thumb3.{s}":f"DEF-thumb.03.{s}"})
    for a in ("Index","Middle","Ring","Pinky"):
        for i in (2,3,4): MAP[f"{a}{i}.{s}"]=f"DEF-f_{a.lower()}.0{i-1}.{s}"
rot=lambda m:m.to_3x3().normalized().to_quaternion()
class Lib:
    def __init__(s,path):
        o0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=path)
        s.new=[o for o in bpy.data.objects if o not in o0];s.arm=next(o for o in s.new if o.type=="ARMATURE")
        for t in list(s.arm.animation_data.nla_tracks): s.arm.animation_data.nla_tracks.remove(t)
        s.rest={b.name:rot(s.arm.matrix_world@b.matrix_local) for b in s.arm.data.bones}
        s.hip0=s.arm.matrix_world@s.arm.data.bones["DEF-hips"].head_local;s.cache={}
        for o in s.new: o.hide_render=True
    def clip(s,name):
        """list of (rotation change per bone, hip offset), one per frame"""
        if name in s.cache: return s.cache[name]
        act=bpy.data.actions[name];ad=s.arm.animation_data;ad.action=act
        if act.slots: ad.action_slot=act.slots[0]
        out=[];sc=bpy.context.scene;f0,f1=act.frame_range
        for f in range(int(f0),int(round(f1))+1):
            sc.frame_set(f);mw=s.arm.matrix_world;P=s.arm.pose.bones
            out.append(({b:rot(mw@P[b].matrix)@s.rest[b].inverted() for b in set(MAP.values())},(mw@P["DEF-hips"].head)-s.hip0))
        s.cache[name]=out;return out
    def at(s,name,t,loop=False):
        c=s.clip(name);n=len(c)-1
        t=t%n if loop else min(max(t,0),n)
        i=int(t);j=min(i+1,n);return mix(c[i],c[j],t-i)
def mix(a,b,u,only=None):
    """only = target bone names that take b"""
    keep=None if only is None else {MAP[x] for x in only}
    r={}
    for k in a[0]:
        w=u if keep is None or k in keep else 0
        q=b[0][k]
        if a[0][k].dot(q)<0:q=-q
        r[k]=a[0][k].slerp(q,w) if w else a[0][k]
    return r,a[1].lerp(b[1],u if keep is None else 0)
def ease(t,a,b): u=min(max((t-a)/(b-a),0),1);return u*u*(3-2*u)
class Person:
    def __init__(s,path):
        o0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=path)
        s.new=[o for o in bpy.data.objects if o not in o0];s.arm=next(o for o in s.new if o.type=="ARMATURE");s.mesh=[o for o in s.new if o.type=="MESH" and o.find_armature()==s.arm]
        a=s.arm
        if a.animation_data: a.animation_data_clear()
        for p in a.pose.bones: p.rotation_mode="QUATERNION"
        root=a
        while root.parent: root=root.parent
        s.root=bpy.data.objects.new("person",None);bpy.context.scene.collection.objects.link(s.root)
        bpy.context.view_layer.update();root.parent=s.root
        bpy.context.view_layer.update()
        s.rest={b.name:rot(a.matrix_world@b.matrix_local) for b in a.data.bones}
        s.order=sorted(a.data.bones,key=lambda b:len(b.parent_recursive))
        s.rel={b.name:(b.parent.matrix_local.inverted()@b.matrix_local if b.parent else b.matrix_local.copy()) for b in s.order}
        s.hip=a.matrix_world@a.data.bones["Hips"].head_local;s.k=1
        s.mw=a.matrix_world.copy();s.prev={}
    def solve(s,pose,add={}):
        """pose -> {bone: armature matrix}, local quats, hip loc; add = {bone: world quaternion on top}"""
        P,L={},{};tw=rot(s.mw);loc=V()
        for b in s.order:
            base=(P[b.parent.name] if b.parent else Matrix())@s.rel[b.name]
            if b.name not in MAP: P[b.name]=base;continue
            d=pose[0][MAP[b.name]]
            if b.name in add: d=add[b.name]@d
            lq=rot(base).inverted()@tw.inverted()@d@s.rest[b.name]
            l=V()
            if b.name=="Hips": l=base.to_3x3().inverted()@(s.mw.inverted()@(s.hip+pose[1]*s.k)-base.translation);loc=l
            P[b.name]=base@Matrix.Translation(l)@lq.to_matrix().to_4x4();L[b.name]=lq
        return P,L,loc
    def key(s,f,L,loc):
        for n,q in L.items():
            if n in s.prev and s.prev[n].dot(q)<0:q=-q
            s.prev[n]=q;p=s.arm.pose.bones[n];p.rotation_quaternion=q;p.keyframe_insert("rotation_quaternion",frame=f)
        p=s.arm.pose.bones["Hips"];p.location=loc;p.keyframe_insert("location",frame=f)
