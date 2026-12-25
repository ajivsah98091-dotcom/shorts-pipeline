import bpy,sys,time,os; import addon_utils; addon_utils.enable("cycles")
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); S=bpy.context.scene; S.render.resolution_percentage=int(sys.argv[4]); S.cycles.samples=int(sys.argv[5]); os.makedirs(sys.argv[2],exist_ok=True)
for f in sys.argv[3].split(","): t=time.time(); S.frame_set(int(f)); S.render.filepath=f"{sys.argv[2]}/f_{int(f):04d}.jpg"; bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t,1),flush=True)
