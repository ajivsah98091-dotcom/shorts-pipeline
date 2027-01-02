"""python render3d.py k n [first-last|f1,f2,..]  -> out/f_XXXX.jpg for every n-th frame starting at k (interleaved)"""
import bpy,sys,os,time,json
import addon_utils; addon_utils.enable("cycles")
bpy.ops.wm.open_mainfile(filepath=os.path.abspath("scene.blend")); S=bpy.context.scene; c=S.cycles; R=S.render
Q=[bpy.data.scenes[n] for n in S["scenes"]] if "scenes" in S else [S]   # cutdown.py: several scenes in one file, S["smap"] says which one a picture comes from
for S_ in Q: c=S_.cycles; R=S_.render; R.resolution_x,R.resolution_y=(1280,720) if S_.get("wide") else (720,1280); c.samples=int(os.environ.get("SAMPLES",16)); c.adaptive_threshold=.08; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=2; c.transmission_bounces=3; R.use_motion_blur=False; R.resolution_percentage=int(os.environ.get("PCT",100))
os.makedirs("out",exist_ok=True); k,n=int(sys.argv[1]),int(sys.argv[2])
F=[int(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else range(k+1,int(S.get("count",S.frame_end))+1,n)
for f in F:
    t=time.time(); q=S["tmap"][f-1] if "tmap" in S else f; X=Q[S["smap"][f-1]] if len(Q)>1 else S; len(Q)>1 and setattr(bpy.context.window,"scene",X); X.frame_set(int(q),subframe=q-int(q)); X.render.filepath=os.path.abspath(f"out/f_{f:04d}.jpg"); bpy.ops.render.render(write_still=True,scene=X.name); print("FRAME",f,round(time.time()-t,1),flush=True)
