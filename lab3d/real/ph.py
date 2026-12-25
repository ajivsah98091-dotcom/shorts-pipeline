"""CC0 textures, skies and models from Poly Haven (runner only)"""
import json,os,urllib.request,bpy
D="/tmp/real/ph"; os.makedirs(D,exist_ok=True)
def get(u,p=None):
    r=urllib.request.Request(u,headers={"User-Agent":"shorts-pipeline (3D test)"}); b=urllib.request.urlopen(r,timeout=90).read()
    if p: os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"wb").write(b); return p
    return json.loads(b)
_l={}
def names(t):
    if t not in _l: _l[t]=get(f"https://api.polyhaven.com/assets?t={t}")
    return _l[t]
def first(t,opts):
    n=names(t)
    for o in opts:
        if o in n: return o
    for o in opts:
        for x in n:
            if o in x: return x
    raise KeyError(opts)
def img(url,space):
    p=D+"/"+url.split("/")[-1]
    if not os.path.exists(p): get(url,p)
    i=bpy.data.images.load(p,check_existing=True); i.colorspace_settings.name=space; return i
def tex(opts,scale=1.0,res="2k",tint=None,rough=0,bump=1.0,name=None):
    """box-projected material in object/world metres: works on anything without UVs"""
    a=first("textures",opts); f=get("https://api.polyhaven.com/files/"+a); print("TEX",a)
    m=bpy.data.materials.new(name or a); m.use_nodes=True; n=m.node_tree; b=n.nodes["Principled BSDF"]; L=n.links.new
    g=n.nodes.new("ShaderNodeNewGeometry"); mp=n.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1/scale,)*3; tc=n.nodes.new("ShaderNodeTexCoord"); L(tc.outputs["Object"],mp.inputs["Vector"])
    def node(k,space):
        t=n.nodes.new("ShaderNodeTexImage"); t.image=img(f[k][res]["jpg"]["url"],space); t.projection="BOX"; t.projection_blend=.15; L(mp.outputs[0],t.inputs[0]); return t
    d=node("Diffuse","sRGB"); out=d.outputs[0]
    if tint:
        x=n.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; x.blend_type="MULTIPLY"; x.inputs[0].default_value=1; x.inputs[7].default_value=(*tint,1); L(out,x.inputs[6]); out=x.outputs[2]
    L(out,b.inputs["Base Color"])
    if "Rough" in f:
        t=node("Rough","Non-Color"); q=n.nodes.new("ShaderNodeMath"); q.operation="ADD"; q.use_clamp=True; q.inputs[1].default_value=rough; L(t.outputs[0],q.inputs[0]); L(q.outputs[0],b.inputs["Roughness"])
    if "Displacement" in f:
        t=node("Displacement","Non-Color"); bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=min(1,.8*bump); bp.inputs["Distance"].default_value=.03*bump*scale; L(t.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"])
    return m
def sky(opts,strength=1.0,rot=0,res="2k"):
    a=first("hdris",opts); print("SKY",a); f=get("https://api.polyhaven.com/files/"+a); w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; n=w.node_tree
    e=n.nodes.new("ShaderNodeTexEnvironment"); e.image=img(f["hdri"][res]["hdr"]["url"],"Linear Rec.709"); mp=n.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value[2]=rot; tc=n.nodes.new("ShaderNodeTexCoord")
    n.links.new(tc.outputs["Generated"],mp.inputs[0]); n.links.new(mp.outputs[0],e.inputs[0]); n.links.new(e.outputs[0],n.nodes["Background"].inputs[0]); n.nodes["Background"].inputs[1].default_value=strength
def model(a,res="1k"):
    f=get("https://api.polyhaven.com/files/"+a)["gltf"][res]["gltf"]; p=f"{D}/{a}/"; m=get(f["url"],p+f["url"].split("/")[-1])
    for k,v in f["include"].items(): get(v["url"],p+k)
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=m); new=[o for o in bpy.data.objects if o not in old]; e=bpy.data.objects.new(a,None); bpy.context.scene.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent=e
    print("MODEL",a,len(new)); return e
