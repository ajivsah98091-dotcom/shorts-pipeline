import bpy,sys,time,os; import addon_utils; addon_utils.enable("cycles")
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); S=bpy.context.scene; k,n=int(sys.argv[2]),int(sys.argv[3]); S.render.resolution_percentage=75; S.cycles.samples=40; os.makedirs("out",exist_ok=True)
for f in range(k+1,S.frame_end+1,n): t=time.time(); S.frame_set(f); S.render.filepath=os.path.abspath(f"out/f_{f:04d}.jpg"); bpy.ops.render.render(write_still=True); print("FRAME",f,round(time.time()-t,1),flush=True)
