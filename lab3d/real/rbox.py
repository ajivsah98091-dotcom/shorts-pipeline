"""rbox: 115 ready people of Microsoft Rocketbox (MIT, credit in the caption: "Characters: Microsoft Rocketbox"). Runner only, downloads what it needs. After bpy is there:  exec(open(".../talk.py").read()) then exec(open(".../rbox.py").read())
p=rbox("Adults/Male_Adult_01",loc=(0,0,0),face=0)   people look towards -y.  list: lab3d/real/rocketbox_files.txt (Adults, Children, Professions: Business, Medical, Police, Fire, Chef, Construction, Pilot ..)
p.play("name part of a file in Assets/Animations",t0)   body movement from the library      p.say(words,t0)   p.blink(end)   p.smile(t,v)   p.look(t,yaw,pitch)
p.bone("head") -> world position"""
import bpy,os,re,random,math,subprocess,urllib.parse
from mathutils import Vector,Quaternion,Matrix
RB="/tmp/real/rb"; RL=[x.strip() for x in open((os.environ.get("RBOX_HOME") or os.path.realpath("/home/user/real"))+"/rocketbox_files.txt")]
def rbget(f):
    p=RB+"/"+f
    if not os.path.exists(p): os.makedirs(os.path.dirname(p),exist_ok=True); subprocess.run(["curl","-sfL","-m","180","--retry","3","https://raw.githubusercontent.com/microsoft/Microsoft-Rocketbox/master/"+urllib.parse.quote(f),"-o",p],check=True)
    return p
def _fbx(p):
    import addon_utils; addon_utils.enable("io_scene_fbx"); old=set(bpy.data.objects); oa=set(bpy.data.actions); bpy.ops.import_scene.fbx(filepath=p); return [o for o in bpy.data.objects if o not in old],[a for a in bpy.data.actions if a not in oa]
class rbox:
    def __init__(s,who,loc=(0,0,0),face=0,fps=24,name=None):
        s.fps=fps; f=next(x for x in RL if who+"/Export/" in x and x.lower().endswith("_facial.fbx")); new,_=_fbx(rbget(f)); s.arm=next(o for o in new if o.type=="ARMATURE"); s.me=next(o for o in new if o.type=="MESH" and "hipoly" in o.name.lower()); 
        for o in new:
            if o.type=="MESH" and o is not s.me: bpy.data.objects.remove(o)
        s.root=bpy.data.objects.new(name or who.split("/")[-1],None); bpy.context.scene.collection.objects.link(s.root)
        for o in new:
            try:
                if o.parent is None: o.parent=s.root
            except ReferenceError: pass
        s.arm.animation_data_clear(); s.root.location=loc; s.root.rotation_euler=(0,0,math.radians(face)); tx=[x for x in RL if who+"/Textures/" in x]
        for m in s.me.data.materials:
            m.use_nodes=True; n=m.node_tree; [n.nodes.remove(x) for x in list(n.nodes) if x.type in("TEX_IMAGE","NORMAL_MAP")]; b=next(x for x in n.nodes if x.type=="BSDF_PRINCIPLED"); k="head" if "head" in m.name.lower() else "opacity" if "opac" in m.name.lower() else "body"
            for kind,sock,sp in(("color","Base Color","sRGB"),("normal","Normal","Non-Color")):
                g=[t for t in tx if k in os.path.basename(t).lower() and kind in os.path.basename(t).lower()]
                if not g: continue
                t=n.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(rbget(g[0]),check_existing=True); t.image.colorspace_settings.name=sp
                if kind=="normal": q=n.nodes.new("ShaderNodeNormalMap"); q.inputs[0].default_value=.8; n.links.new(t.outputs[0],q.inputs["Color"]); n.links.new(q.outputs[0],b.inputs["Normal"])
                else:
                    n.links.new(t.outputs[0],b.inputs[sock])
                    if k=="opacity": n.links.new(t.outputs[1],b.inputs["Alpha"])
            b.inputs["Metallic"].default_value=0; b.inputs["Roughness"].default_value=dict(head=.48,opacity=.42,body=.72)[k]; b.inputs["Specular IOR Level"].default_value=.35
            if k=="head": b.inputs["Subsurface Weight"].default_value=.05; b.inputs["Subsurface Radius"].default_value=(.01,.004,.002)
        s.me.data.polygons.foreach_set("use_smooth",[True]*len(s.me.data.polygons)); sk_=s.me.data.shape_keys.key_blocks; s.K={}
        for k in sk_: s.K.setdefault(re.sub(r"[^a-z]","",re.sub(r"^(AA_VI|AK)_\d+_","",k.name).lower()),k) if k.name[:3] in("AA_","AK_") else None
        for k in sk_: k.value=0
        [bpy.data.images.remove(i) for i in list(bpy.data.images) if i.source=='FILE' and not i.packed_file and not os.path.exists(bpy.path.abspath(i.filepath))]      # dead links of the makers
        s.bn={b.name.lower().replace("bip01 ","").strip():b.name for b in s.arm.data.bones}; print("RBOX",who,len(sk_),"shapes",len(s.bn),"bones")
    def key(s,n): return s.K.get(re.sub(r"[^a-z]","",n.lower()))
    def put(s,n,t,v):
        k=s.key(n)
        if k: k.value=v; k.keyframe_insert("value",frame=1+t*s.fps)
        return bool(k)
    def say(s,words,t0=0,amp=.9): return talker.say(s,words,t0,amp)
    def blink(s,end,seed=1): talker.blink(s,end,seed)
    def smile(s,t,v,d=.3): talker.face(s,t,{"mouthSmileLeft":v,"mouthSmileRight":v,"cheekSquintLeft":v*.5,"cheekSquintRight":v*.5},d)
    def face(s,t,D,d=.25): talker.face(s,t,D,d)
    def bone(s,n): bpy.context.view_layer.update(); return s.arm.matrix_world@s.arm.pose.bones[s.bn[n]].head
    def play(s,part,t0=0,start=0,length=9):
        """copies the movement of a library file (30 pictures per second) to this person, turned bone by bone"""
        f=next(x for x in RL if "/Animations/" in x and part.lower() in x.lower() and x.lower().endswith(".fbx")); new,acts=_fbx(rbget(f)); src=next(o for o in new if o.type=="ARMATURE"); S_=bpy.context.scene; a=src.animation_data.action; f0,f1=a.frame_range; print("ANIM",f,f0,f1); D={}
        # both skeletons have the same bones and bone axes, but another rest pose: take the turn of every bone against its parent, not against its rest pose
        W=s.arm.matrix_basis.inverted()@src.matrix_basis; same=[b for b in s.arm.pose.bones if b.name in src.pose.bones]; print("BONES in common",len(same))
        for i in range(int(length*s.fps)+1):
            q=min(f0+start*s.fps+i,f1); S_.frame_set(int(q),subframe=q-int(q)); k=1+t0*s.fps+i
            for b in same:
                x=src.pose.bones[b.name]; R=b.bone.matrix_local
                if b.parent is not None: M=(b.parent.bone.matrix_local.inverted()@R).inverted()@(x.parent.matrix.inverted()@x.matrix) if x.parent else None
                else: M=R.inverted()@(W@x.matrix)
                if M is None: continue
                l_,r_,_z=M.decompose(); b.rotation_mode="QUATERNION"
                if b.rotation_quaternion.dot(r_)<0: r_=-r_
                b.rotation_quaternion=r_; b.keyframe_insert("rotation_quaternion",frame=k)
                if b.parent is None or "pelvis" in b.name.lower(): b.location=l_; b.keyframe_insert("location",frame=k)
            if q>=f1: break
        for o in new: bpy.data.objects.remove(o)
        [bpy.data.images.remove(i) for i in list(bpy.data.images) if i.source=='FILE' and not i.packed_file and not os.path.exists(bpy.path.abspath(i.filepath))]
        S_.frame_set(1); return s
