W=$(mktemp -d); cd $W; git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/microsoft/Microsoft-Rocketbox rb; (cd rb; git ls-tree -r HEAD --name-only) | grep -E "\.(fbx|tga|png)$" > "$REPO/lab3d/real/rocketbox_files.txt"; wc -l "$REPO/lab3d/real/rocketbox_files.txt"; (cd rb; git branch --show-current)
grep -iE "/Animations/" "$REPO/lab3d/real/rocketbox_files.txt" | sed 's#.*/Animations/##' | tr '\n' ';' | cut -c1-9000; echo; ln -sfn "$REPO/lab3d/real" /home/user/real; bash /home/user/real/setup.sh >/dev/null 2>&1; mkdir -p "$REPO/kit/real_test/rocketbox"
cat > t.py <<'P'
import bpy,sys,math,os,addon_utils; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable("cycles"); S=bpy.context.scene; S.render.fps=24
exec(open("/home/user/real/talk.py").read()); exec(open("/home/user/real/rbox.py").read())
L=["Adults/Male_Adult_08","Adults/Female_Adult_05","Adults/Male_Adult_12","Adults/Female_Adult_11","Adults/Male_Adult_17","Adults/Female_Adult_14","Professions/Business_Male_04","Professions/Business_Female_02","Professions/Medical_Male_02","Professions/Chef_Female_01","Professions/Police_Male_03","Children/Female_Child_01"]
P=[]
for i,w in enumerate(L):
    try: p=rbox(w,loc=((i%6-2.5)*.95,-(i//6)*3+0,0)); P.append(p); p.smile(0,.5,0); [setattr(p.arm.pose.bones[p.bn[b]],"rotation_mode","QUATERNION") for b in p.bn if "upperarm" in b]
    except Exception as e: print("FAILED",w,repr(e)[:200])
def area(l,t,e,s,c): d=bpy.data.lights.new("a","AREA"); d.energy=e; d.size=s; d.color=c; o=bpy.data.objects.new("a",d); S.collection.objects.link(o); o.location=l; o.rotation_euler=(Vector(t)-Vector(l)).to_track_quat("-Z","Y").to_euler()
area((-4,-6,4),(0,-1,1.2),900,3,(1,.93,.84)); area((4,-5,3),(0,-1,1.2),350,2.5,(.78,.87,1)); area((0,4,4),(0,-1,1.4),700,3,(1,.88,.7))
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.22,.25,.29,1)
c=bpy.data.cameras.new("c"); co=bpy.data.objects.new("c",c); S.collection.objects.link(co); S.camera=co; R=S.render; R.engine="CYCLES"; S.cycles.samples=40; S.cycles.use_denoising=True; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; R.resolution_x,R.resolution_y=1700,560; R.image_settings.file_format="JPEG"
S.frame_set(12)
for r in(0,1):
    for i,p in enumerate(P): 
        for o in p.root.children_recursive: o.hide_render=(L.index(next(w for w in L if w.endswith(p.root.name.split(".")[0])))//6)!=r
    y=-3*r; c.lens=50; co.location=(0,y-7.6,1.38); co.rotation_euler=(Vector((0,y,1.30))-co.location).to_track_quat("-Z","Y").to_euler(); R.filepath=os.environ["REPO"]+f"/kit/real_test/rocketbox/row{r}.jpg"; bpy.ops.render.render(write_still=True)
P
/tmp/real/v/bin/python t.py 2>&1 | grep -E "RBOX|FAILED|rror|Trace|line" | cut -c1-300 | tail -30; cd "$REPO"; git add lab3d/real/rocketbox_files.txt
