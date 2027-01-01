"""python render_gh.py <folder with scene.py> <frames a,b,c> [samples]: full quality on a free GitHub machine (processor only). Same settings as the GPU render."""
import sys,os,time; D,fr=os.path.abspath(sys.argv[1]),sys.argv[2]; sys.path.insert(0,D); sys.dont_write_bytecode=True
import bpy,addon_utils; addon_utils.enable("cycles"); import scene
t=time.time(); scene.build(D); S=bpy.context.scene; R=S.render; S.cycles.device="CPU"; S.cycles.samples=int(sys.argv[3]) if len(sys.argv)>3 else 32; R.resolution_percentage=100; R.image_settings.file_format="JPEG"; R.image_settings.quality=95
print("BUILD",round(time.time()-t,1),"cores",os.cpu_count(),"models",os.path.exists(D+"/assets.blend"),flush=True); os.makedirs("out",exist_ok=True)
for f in map(int,fr.split(",")):
    t=time.time(); S.frame_set(f); R.filepath=os.path.abspath(f"out/{f:04d}.jpg"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t,1),flush=True)
