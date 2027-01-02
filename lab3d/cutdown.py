"""cutdown: a vertical Short made of the scenes of a finished long 16:9 video (since 2027-01-02, first: short_01_brick, short_02_nails).
The voice is cut from the long recording (no new voice), the 3D sets are built again by the old part scripts, but with upright cameras and, if wanted, a new opening shot.
scene.py of the Short:  from cutdown import build; build(__file__,VOICE,PIC,CAM,EXTRA,GONE_LABELS)
 VOICE = kit/v3d folder + [(start,end),..] in seconds of the long recording (see cut_voice)
 PIC   = [(second in the Short, part folder, second in that part, first allowed, last allowed),..]  each piece runs 1:1 until the next one
 CAM   = {part: {start of the shot in the part: (cam_from,target_from,cam_to,target_to) or {"back":1.0,"back2":..,"dx":.2,"dx2":..,"dz":-.1}}}; shots not named here go back from their target by BACK
 EXTRA = {part: function(ns,T0)}: builds a new shot at second T0 of that part (ns = all names of the part script)
Every part becomes one Blender scene in scene.blend; render3d.py reads S["scenes"], S["smap"], S["tmap"]."""
import bisect,json,os,subprocess,sys,runpy,tempfile
ROOT=os.path.dirname(os.path.abspath(__file__)); FPS=24; BACK=1.25
def cut_voice(src,segs,out):
    """segs: [(a,b),..] multiples of 1/24 s. Writes voice.mp3, words.json; returns the start of every piece"""
    K=f"{ROOT}/../kit/v3d/{src}"; W=json.load(open(K+"/words.json"))["words"]; f=[]; t=0; st=[]; ws=[]
    for i,(a,b) in enumerate(segs):
        a,b=round(a*FPS)/FPS,round(b*FPS)/FPS; st.append(round(t,4)); f.append(f"[0]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-.03}:d=0.03[x{i}]")
        ws+=[dict(w=w["w"],s=round(max(w["s"],a)-a+t,2),e=round(min(w["e"],b)-a+t,2)) for w in W if a-.25<=w["s"]<b-.05 and w["e"]>a-.03]; t+=b-a
    subprocess.check_call(["ffmpeg","-y","-v","error","-i",K+"/voice.mp3","-filter_complex",";".join(f)+";"+"".join(f"[x{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1","-b:a","192k",out+"/voice.mp3"]); json.dump(dict(dur=round(t,3),words=ws),open(out+"/words.json","w")); print("voice",round(t,3),st); return st
def plan(PIC,N):
    """for every picture of the Short: part and picture of that part"""
    S=[p[0] for p in PIC]; L=[]
    for f in range(N):
        t=f/FPS; p=PIC[bisect.bisect_right(S,t+1e-6)-1]; q=min(p[4],max(p[3],p[2]+t-p[0])); L.append((p[1],int(round(q*FPS))+1))
    return L
def one(ep,part,PIC,CAM,EXTRA,N,out):
    """runs inside its own process: builds one part, upright"""
    json.dump({"wide":False},open("spec.json","w")); sys.path.insert(0,ROOT); import kit3d,bpy; from mathutils import Vector
    T0=50.0; x=EXTRA.get(part); cam=dict(CAM.get(part,{})); new=cam.pop("new",None); P=plan(PIC,N); used=sorted({f for p,f in P if p==part}); k_shots,k_snd=kit3d.shots,kit3d.SOUNDS; hold={}
    def shots(seq,end):
        o=[]
        for s in seq:
            c=next((v for k,v in cam.items() if abs(k-s[0])<.03),None)
            if c is None or isinstance(c,dict): k=c or {}; a,ta,b,tb=map(Vector,s[1:5]); z=k.get("back",BACK); z2=k.get("back2",z); D=Vector((k.get("dx",0),0,k.get("dz",0))); D2=Vector((k.get("dx2",D.x),0,k.get("dz",0))); c=(ta+(a-ta)*z+D,ta+D,tb+(b-tb)*z2+D2,tb+D2)
            o.append((s[0],*[tuple(v) for v in c]))
        o.append((end+.05,o[-1][3],o[-1][4],o[-1][3],o[-1][4]))
        if x: o.append((T0,(0,-10,2),(0,0,2),(0,-10,2),(0,0,2)))
        k_shots(o,T0+12)
    def finish(end,labels,exposure=-.28,look="AgX - High Contrast"):
        import inspect; ns=inspect.stack()[1].frame.f_globals; S=bpy.context.scene
        if x: x(ns,T0)
        # throw away everything that no used picture shows
        vis=lambda o:True; dead=[]
        tied={o.name for o,_ in labels.values()}
        for o in list(S.objects):
            if o.type in("EMPTY","CAMERA") or o.name in tied or any(k.name in tied for k in o.children_recursive): continue
            fc=next((c for c in kit3d.fcurves(o) if c.data_path=="hide_render"),None) if o.animation_data and o.animation_data.action else None
            if (fc and all(fc.evaluate(f)>.5 for f in used)) or (fc is None and o.hide_render): dead.append(o)
        n=len(S.objects); [bpy.data.objects.remove(o) for o in dead]
        from bpy_extras.object_utils import world_to_camera_view as w2c
        A={k:{} for k in labels}
        for f in ([] if os.environ.get("FAST") else used):
            S.frame_set(f)
            for k,(o,p) in labels.items(): q=w2c(S,kit3d.co,o.matrix_world@Vector(p)); A[k][f]=[round(q.x,4),round(1-q.y,4),round(q.z,2)]
        c=S.cycles; R=S.render; R.engine="CYCLES"; c.device="CPU"; c.use_adaptive_sampling=True; c.use_denoising=True; c.denoiser="OPENIMAGEDENOISE"; c.sample_clamp_indirect=4; R.use_persistent_data=True; R.image_settings.file_format="JPEG"; R.image_settings.quality=95; S.view_settings.view_transform="AgX"; S.view_settings.look=look; S.view_settings.exposure=exposure; S["wide"]=0; S.frame_end=int((T0+12)*FPS); S.name=part
        json.dump(dict(anchors=A,sounds=kit3d.SOUNDS),open(out+".json","w")); bpy.ops.wm.save_as_mainfile(filepath=out+".blend",compress=True); print("PART ok",part,"objects",len(S.objects),"of",n,"pictures",len(used)); sys.stdout.flush(); os._exit(0)
    kit3d.shots,kit3d.finish=shots,finish
    import long01; m0=long01.mood; f0=long01.fstop
    long01.mood=lambda L:m0(list(L)+([(T0,new["mood"])] if new else [])); long01.fstop=lambda L:f0(list(L)+([(T0,new["fstop"])] if new else []))
    runpy.run_path(f"{ROOT}/ep/{part}/scene.py",run_name="__main__")
def build(file,N,PIC,CAM,EXTRA,skip=()):
    ep=os.path.dirname(os.path.abspath(file))
    if len(sys.argv)>1 and sys.argv[1]=="part": return one(ep,sys.argv[2],PIC,CAM,EXTRA,N,sys.argv[3])
    os.chdir(ep); W=os.environ.get("CUTW") or tempfile.mkdtemp(); parts=list(dict.fromkeys(p[1] for p in PIC)); only=os.environ.get("PARTS","").split(",") if os.environ.get("PARTS") else parts
    for p in only:
        d=f"{W}/{p}_d"; os.makedirs(d,exist_ok=True); subprocess.check_call([sys.executable,os.path.abspath(file),"part",p,f"{W}/{p}"],cwd=d)
    import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); keep=bpy.context.scene; P=plan(PIC,N); an={}; sn=[]
    for p in parts:
        with bpy.data.libraries.load(f"{W}/{p}.blend",link=False) as (a,b): b.scenes=[p]
        J=json.load(open(f"{W}/{p}.json"))
        for k,v in J["anchors"].items(): an[p[-2:]+k]=[v.get(str(f),[0,0,-1]) if q==p else [0,0,-1] for q,f in P]
        for i,(t0,q,s,lo,hi) in enumerate(PIC):
            if q!=p: continue
            t1=PIC[i+1][0] if i+1<len(PIC) else N/FPS
            for e in J["sounds"]:
                t=t0+e[1]-s; dur=e[3].get("dur",0) if len(e)>3 else 0
                if t0-.02<=t<t1-.04 and lo-.05<=e[1]<=hi: sn.append([e[0],round(t,3),e[2]]+([dict(e[3],dur=round(min(dur,t1-t),2))] if dur else e[3:]))
    S=bpy.data.scenes[parts[0]]; bpy.context.window.scene=S; bpy.data.scenes.remove(keep); S["scenes"]=parts; S["smap"]=[parts.index(p) for p,f in P]; S["tmap"]=[f for p,f in P]; S.frame_end=max(S.frame_end,N)
    S["count"]=N; json.dump(dict(frames=N,fps=FPS,cuts=[p[0] for p in PIC[1:]],anchors=an,sounds=sorted(sn,key=lambda e:e[1])),open("anchors.json","w")); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath("scene.blend"),compress=True); print("SCENE ok, frames:",N,"scenes:",parts,"MB",os.path.getsize("scene.blend")//1000000)
