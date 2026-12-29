"""python render3d.py k n [first-last|f1,f2,..]  -> out/f_XXXX.jpg for every n-th frame starting at k (interleaved)"""
import bpy,sys,os,time,json
import addon_utils; addon_utils.enable("cycles")
bpy.ops.wm.open_mainfile(filepath=os.path.abspath("scene.blend")); S=bpy.context.scene; c=S.cycles; R=S.render
R.resolution_x,R.resolution_y=(1280,720) if S.get("wide") else (720,1280); c.samples=int(os.environ.get("SAMPLES",16)); c.adaptive_threshold=.08; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=3; R.use_motion_blur=False
R.resolution_percentage=int(os.environ.get("PCT",100))
os.makedirs("out",exist_ok=True); k,n=int(sys.argv[1]),int(sys.argv[2])
F=[int(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else range(k+1,S.frame_end+1,n)
for f in F:
    t=time.time(); q=S["tmap"][f-1] if "tmap" in S else f; S.frame_set(int(q),subframe=q-int(q)); R.filepath=os.path.abspath(f"out/f_{f:04d}.jpg"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t,1),flush=True)
