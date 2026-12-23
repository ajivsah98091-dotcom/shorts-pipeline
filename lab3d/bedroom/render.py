import bpy,sys,os,time
import addon_utils; addon_utils.enable("cycles")
bpy.ops.wm.open_mainfile(filepath=os.path.abspath("bed.blend")); S=bpy.context.scene
os.makedirs("out",exist_ok=True)
for f in range(int(sys.argv[1]),int(sys.argv[2])+1):
    t=time.time(); S.frame_set(f); S.render.filepath=os.path.abspath(f"out/f_{f:04d}.jpg"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t,1),flush=True)
