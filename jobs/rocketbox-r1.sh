ln -sfn "$REPO/lab3d/real" /home/user/real; W=$(mktemp -d); cd $W; git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/microsoft/Microsoft-Rocketbox rb; cd rb; head -c 1200 <(git show HEAD:LICENSE.md); echo; git ls-tree -r HEAD --name-only > ../all.txt; wc -l ../all.txt
echo AVATARS; grep -iE "Avatars/.*\.fbx$" ../all.txt | sed -E 's#/Export/.*##' | sort -u | awk -F/ '{print $(NF-1)"/"$NF}' | tr '\n' ' ' | cut -c1-3800; echo; grep -iE "facial.*fbx$|_facial" ../all.txt | head -4; grep -iE "anim" ../all.txt | grep -i fbx | sed 's#.*/##' | head -60 | tr '\n' ' '; grep -ciE "anim.*fbx$" ../all.txt
A=$(grep -iE "Adults/Male_Adult_0[1-9]/Export/.*facial.*fbx$" ../all.txt | head -1); [ -z "$A" ] && A=$(grep -iE "Male_Adult_01/Export/.*fbx$" ../all.txt | head -1); B=$(grep -iE "Female_Adult_0[1-9]/Export/.*facial.*fbx$" ../all.txt | head -1); [ -z "$B" ] && B=$(grep -iE "Female_Adult_01/Export/.*fbx$" ../all.txt | head -1); echo "A=$A B=$B"
git sparse-checkout init --no-cone >/dev/null; for f in "$A" "$B"; do d=$(echo "$f" | sed -E 's#/Export/.*##'); echo "/$d/Textures/"; echo "/$f"; done | git sparse-checkout set --no-cone --stdin; git checkout -q; du -sh .; find . -name '*.fbx' -o -name '*.tga' | grep -v .git/ | head -40
cd ..; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p "$REPO/kit/real_test/rocketbox"
cat > t.py <<'P'
import bpy,sys,math,glob,os,addon_utils; from mathutils import Vector
addon_utils.enable("cycles"); bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable("cycles"); addon_utils.enable("io_scene_fbx")
S=bpy.context.scene
for i,f in enumerate(sys.argv[1:]):
    if not f: continue
    old=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath="rb/"+f); new=[o for o in bpy.data.objects if o not in old]; print("IMPORT",f,[(o.name,o.type,len(o.data.vertices) if o.type=="MESH" else "") for o in new][:12])
    td=glob.glob("rb/"+f.split("/Export/")[0]+"/Textures/*")
    for o in new:
        if o.type!="MESH": continue
        if any(k in o.name.lower() for k in("mid","low")): o.hide_render=True; continue
        if o.data.shape_keys: print("SHAPES",o.name,len(o.data.shape_keys.key_blocks),[k.name for k in o.data.shape_keys.key_blocks][:110])
        print("MATS",[m.name for m in o.data.materials if m])
        for m in o.data.materials:
            if not m: continue
            m.use_nodes=True; n=m.node_tree; b=next((x for x in n.nodes if x.type=="BSDF_PRINCIPLED"),None); key="head" if "head" in m.name.lower() else "opacity" if "opac" in m.name.lower() else "body"
            for kind,sock,sp in(("color","Base Color","sRGB"),("normal","Normal","Non-Color")):
                g=[t for t in td if key in os.path.basename(t).lower() and kind in os.path.basename(t).lower()] 
                if not g: continue
                t=n.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(os.path.abspath(g[0])); t.image.colorspace_settings.name=sp
                for l in list(b.inputs[sock].links): n.links.remove(l)
                if kind=="normal": q=n.nodes.new("ShaderNodeNormalMap"); n.links.new(t.outputs[0],q.inputs["Color"]); n.links.new(q.outputs[0],b.inputs["Normal"])
                else:
                    n.links.new(t.outputs[0],b.inputs[sock])
                    if key=="opacity": n.links.new(t.outputs[1],b.inputs["Alpha"])
            b.inputs["Roughness"].default_value=.55; b.inputs["Metallic"].default_value=0
            if key=="head": b.inputs["Subsurface Weight"].default_value=.06
    roots=[o for o in new if o.parent is None]
    for o in roots: o.location.x+=(-.45,.45)[i]
    for o in new:
        if o.type=="MESH" and o.data.shape_keys:
            for k in o.data.shape_keys.key_blocks:
                if (i==0 and k.name.lower().endswith(("vis_aa","viseme_aa","_aa","aa"))) or (i==1 and "smile" in k.name.lower()): k.value=.8; print("SET",k.name)
bpy.context.view_layer.update(); z=max((o.matrix_world@Vector(c)).z for o in bpy.data.objects if o.type=="MESH" and not o.hide_render for c in o.bound_box); print("HEIGHT",z)
def area(l,t,e,s,c): d=bpy.data.lights.new("a","AREA"); d.energy=e; d.size=s; d.color=c; o=bpy.data.objects.new("a",d); S.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat("-Z","Y").to_euler()
area((-2,-2.4,z+.8),(0,0,z-.2),130,1.2,(1,.92,.82)); area((2.2,-1.2,z+.3),(0,0,z-.2),45,1,(.75,.86,1)); area((0,2,z+1),(0,0,z-.1),120,1,(1,.85,.65))
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.20,.23,.27,1)
c=bpy.data.cameras.new("c"); co=bpy.data.objects.new("c",c); S.collection.objects.link(co); S.camera=co; R=S.render; R.engine="CYCLES"; S.cycles.samples=48; S.cycles.use_denoising=True; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; R.resolution_x,R.resolution_y=1200,900; R.image_settings.file_format="JPEG"
for n,le,l,t in(("faces",62,(0,-2.6,z-.12),(0,0,z-.20)),("full",42,(0,-4.6,z*.6),(0,0,z*.5))): c.lens=le; co.location=l; co.rotation_euler=(Vector(t)-Vector(l)).to_track_quat("-Z","Y").to_euler(); R.filepath=os.environ["REPO"]+f"/kit/real_test/rocketbox/{n}.jpg"; bpy.ops.render.render(write_still=True)
P
/tmp/real/v/bin/python t.py "$A" "$B" 2>&1 | grep -vE "^Info|^Fra|^$|Saved" | cut -c1-2500 | tail -40; ls -la "$REPO/kit/real_test/rocketbox"
