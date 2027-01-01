"""sculta3d: hard objects that open, split or get cut, modelled with Sculta and saved as lab3d/props/<set>/<set>.glb. Rule: GUIDE.md, section SCULTA PROPS.
  from sculta3d import *                     after kit3d / lib3d; needs only bpy, Sculta itself is NOT needed for a render
  parts("coin_set")                          names of all parts in the set
  c=prop("coin_set","ridged","steel")        one part with a material of M; the same call again = a second copy. Several parts: props(set,[names],m,parent)
  act([objects],t0,t1,f)                     f(t) sets location / rotation / scale / matrix_local for second t; written as one key per picture
  python3 lab3d/sculta3d.py <set>            lists the parts with their sizes
New set: lab3d/props/<set>/<set>.sculta, then bash lab3d/props/build.sh <set>. Language: npx -y sculta-3d@0.6.0 spec"""
import os,sys,math
import bpy
PROPS=os.path.join(os.path.dirname(os.path.abspath(__file__)),"props"); _sets={}
def _load(s):
    if s in _sets: return _sets[s]
    p=os.path.join(PROPS,s,s+".glb")
    if not os.path.exists(p): raise FileNotFoundError(f"Error: no prop set {s}: run bash lab3d/props/build.sh {s} and commit the .glb")
    old=set(bpy.data.objects); mats=set(bpy.data.materials); bpy.ops.import_scene.gltf(filepath=p); new=[o for o in bpy.data.objects if o not in old]; d={}
    bpy.context.view_layer.update()
    for o in [o for o in new if o.type=="MESH"]:   # real place and size go into the mesh: every part starts at 0,0,0 exactly as written in the .sculta file
        me=o.data.copy(); me.transform(o.matrix_world); me.materials.clear(); me.use_fake_user=False; d[o.name.split(".")[0]]=me
    for o in new: bpy.data.objects.remove(o)
    for m in [m for m in bpy.data.materials if m not in mats]: bpy.data.materials.remove(m)
    _sets[s]=d; return d
def parts(s): return sorted(_load(s))
def prop(s,part,m="steel",parent=None,loc=(0,0,0),smooth=30,name=None):
    from kit3d import M,C
    d=_load(s)
    if part not in d: raise KeyError(f"Error: set {s} has no part {part}; it has: {', '.join(sorted(d))}")
    o=bpy.data.objects.new(name or part,d[part].copy()); C.objects.link(o); o.data.materials.append(M[m]); o.location=loc; o.parent=parent
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth)); o.select_set(False); return o
def props(s,names,m="steel",parent=None,**k): return [prop(s,n,m,parent,**k) for n in names]
def act(objs,t0,t1,f):
    from kit3d import fr,FPS
    for o in objs: o.rotation_mode="QUATERNION"
    for q in range(fr(t0),fr(t1)+1):
        f((q-1)/FPS)
        for o in objs:
            for p in("location","rotation_quaternion","scale"): o.keyframe_insert(p,frame=q)
if __name__=="__main__":
    for s in sys.argv[1:]:
        for n in parts(s): v=_sets[s][n].vertices; print(f"{n:16}"," x ".join(f"{max(q.co[i] for q in v)-min(q.co[i] for q in v):.2f}" for i in range(3)))
