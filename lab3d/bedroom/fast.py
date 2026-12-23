import bpy,sys,os,time
import addon_utils; addon_utils.enable("cycles")
bpy.ops.wm.open_mainfile(filepath=os.path.abspath("bed.blend")); S=bpy.context.scene; c=S.cycles; R=S.render
R.resolution_x,R.resolution_y=720,1280; c.samples=14; c.adaptive_threshold=.1; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=2; R.use_motion_blur=False
os.makedirs("out",exist_ok=True); k,n=int(sys.argv[1]),int(sys.argv[2])
for f in range(k+1,271,n):   # interleaved, so easy and hard images are shared evenly
    t=time.time(); S.frame_set(f); R.filepath=os.path.abspath(f"out/f_{f:04d}.jpg"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t,1),flush=True)
