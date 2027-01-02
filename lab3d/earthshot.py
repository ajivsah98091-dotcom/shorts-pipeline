"""earthshot.py: a 3D character or object standing in a Google Earth Studio flight (since 2027-01-02). Rules: lab3d/GUIDE.md, section GOOGLE EARTH SHOT. Only in a chat with Ajiv, never in a scheduled task.
  python3 lab3d/earthshot.py check <tracking.json> [lat,lon,ground]      is the camera file usable? where does it look?
  python3 lab3d/earthshot.py comp <google pictures> <own pictures> <out.mp4> <credit box x0,y0,x1,y1>      puts both together, the Google credit always on top
In an own scene file (model: lab3d/maps/example_earthshot.py):   from earthshot import rig,save
  n=rig("tracking.json")     camera of the flight, n pictures; 1 unit = 1 metre, x east, y north, z up, zero = first track point on the ground; invisible ground that only catches shadows
  save("layer",[1,40,90])    own pictures with a transparent background (no list = all)
In an episode: earth.json  [{"t0":2.0,"t1":6.0,"url":"https://github.com/.../shot.mp4","sha256":"...","credit":"Google Earth, Maxar"}]; satshots.py puts it in."""
import glob,json,math,os,re,subprocess,sys
RE=6371010.0   # Earth Studio counts on a round Earth with this radius (checked with a tracking file: 0.0 m difference; WGS84 would be 21 km off)
W,H,FPS=1080,1920,24
def _ecef(la,lo,h): a,b,r=math.radians(la),math.radians(lo),RE+h; return [r*math.cos(a)*math.cos(b),r*math.cos(a)*math.sin(b),r*math.sin(a)]
def _mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def _len(v): return math.sqrt(sum(x*x for x in v))
def load(path,at=None):
    """-> list of (position, 3x3 turn for a Blender camera, vertical angle) in metres around the track point"""
    d=json.load(open(path)); F=d.get("cameraFrames") or sys.exit("EARTH: no cameraFrames: export with 3D Camera Tracking as JSON")
    if (d.get("width"),d.get("height"))!=(W,H): sys.exit(f"EARTH: the project is {d.get('width')}x{d.get('height')}, it must be {W}x{H}")
    if d.get("frameRate") not in(None,FPS): sys.exit(f"EARTH: {d['frameRate']} pictures a second, it must be {FPS}")
    P=[[f["position"][k] for k in "xyz"] for f in F]; g=F[0]["coordinate"]
    if _len([a-b for a,b in zip(P[0],_ecef(g["latitude"],g["longitude"],g["altitude"]))])>50: sys.exit("EARTH: positions are not global: choose Global coordinates in the export")
    if at: O=_ecef(*at)
    elif d.get("trackPoints"): O=[d["trackPoints"][0]["position"][k] for k in "xyz"]
    else: sys.exit("EARTH: no track point: right-click the place on the ground in Earth Studio, Set Track Point, export again")
    if _len(O)<6e6: sys.exit("EARTH: the track point is not global: choose Global coordinates in the export")
    u=[x/_len(O) for x in O]; h=math.hypot(u[0],u[1]); e=[-u[1]/h,u[0]/h,0]; n=[u[1]*e[2]-u[2]*e[1],u[2]*e[0]-u[0]*e[2],u[0]*e[1]-u[1]*e[0]]; T=[e,n,u]; L=[]
    for f,p in zip(F,P):
        x,y,z=[math.radians(f["rotation"][k]) for k in "xyz"]; c,s=math.cos,math.sin
        M=_mul(T,_mul([[1,0,0],[0,c(x),-s(x)],[0,s(x),c(x)]],_mul([[c(y),0,s(y)],[0,1,0],[-s(y),0,c(y)]],[[c(z),-s(z),0],[s(z),c(z),0],[0,0,1]])))
        M=[[r[0],-r[1],-r[2]] for r in M]   # Earth Studio looks along +z with y down, Blender along -z with y up
        q=[a-b for a,b in zip(p,O)]; L.append(([sum(a*b for a,b in zip(r,q)) for r in T],M,f["fovVertical"]))
    return L
def project(c,pt):
    """where a point (metres) appears: x,y as a share of the picture, distance (below 0 = behind the camera)"""
    p,M,fov=c; v=[a-b for a,b in zip(pt,p)]; x,y,z=[sum(M[i][j]*v[i] for i in range(3)) for j in range(3)]; k=2*math.tan(math.radians(fov)/2)
    return (.5+x/(-z*k*W/H),.5-y/(-z*k),-z) if abs(z)>1e-9 else (9,9,0)
def check(path,at=None):
    L=load(path,at); print(f"EARTH ok: {len(L)} pictures, {len(L)/FPS:.2f} s")
    for i in sorted({0,len(L)//2,len(L)-1}):
        x,y,z=project(L[i],(0,0,0)); k=2*math.tan(math.radians(L[i][2])/2)*abs(z); print(f"  picture {i+1}: camera {L[i][0][2]:.0f} m above the track point, distance {z:.0f} m, track point at x {x:.2f} y {y:.2f} ({'seen' if 0<x<1 and 0<y<1 and z>0 else 'NOT SEEN'}), the picture is {k:.0f} m high there")
def rig(path,at=None,ground=3000,sun=(50,135),power=3.2):
    """sun = (height, compass direction it comes from) in degrees: compare with the shadows in the Google pictures"""
    import bpy; from mathutils import Matrix,Vector
    L=load(path,at); S=bpy.context.scene; S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage,S.render.fps=W,H,100,FPS; S.frame_start,S.frame_end=1,len(L)
    cd=bpy.data.cameras.new("earthcam"); cam=bpy.data.objects.new("earthcam",cd); S.collection.objects.link(cam); S.camera=cam; cam.rotation_mode="QUATERNION"; cd.sensor_fit="VERTICAL"; cd.sensor_height=24; cd.clip_start=1; cd.clip_end=max(_len(c[0]) for c in L)*2+1e4; last=None
    for i,(p,M,fov) in enumerate(L,1):
        q=Matrix(M).to_quaternion()
        if last and q.dot(last)<0: q.negate()
        last=q.copy(); cam.location=p; cam.rotation_quaternion=q; cd.lens=12/math.tan(math.radians(fov)/2)
        cam.keyframe_insert("location",frame=i); cam.keyframe_insert("rotation_quaternion",frame=i); cd.keyframe_insert("lens",frame=i)
    if ground:
        me=bpy.data.meshes.new("earthground"); g=ground; me.from_pydata([(-g,-g,0),(g,-g,0),(g,g,0),(-g,g,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new("earthground",me); S.collection.objects.link(o); o.is_shadow_catcher=True
    h,a=math.radians(sun[0]),math.radians(sun[1]); d=Vector((math.sin(a)*math.cos(h),math.cos(a)*math.cos(h),math.sin(h))); l=bpy.data.lights.new("earthsun","SUN"); l.energy=power; l.angle=.01; o=bpy.data.objects.new("earthsun",l); o.rotation_mode="QUATERNION"; o.rotation_quaternion=d.to_track_quat("Z","Y"); S.collection.objects.link(o)
    w=bpy.data.worlds.new("earthsky"); S.world=w; w.use_nodes=True; b=w.node_tree.nodes["Background"]; b.inputs[0].default_value=(.55,.70,1,1); b.inputs[1].default_value=.55
    return len(L)
def save(out,frames=None,samples=24,pct=100):
    import bpy; S=bpy.context.scene; R=S.render; R.engine="CYCLES"; c=S.cycles; c.device="CPU"; c.samples=samples; c.use_adaptive_sampling=True; c.use_denoising=True; c.max_bounces=3; R.film_transparent=True; R.use_persistent_data=True; R.resolution_percentage=pct
    R.image_settings.file_format="PNG"; R.image_settings.color_mode="RGBA"; S.view_settings.view_transform="AgX"; S.view_settings.look="AgX - Medium High Contrast"; os.makedirs(out,exist_ok=True)
    for f in frames or range(1,S.frame_end+1): S.frame_set(f); R.filepath=os.path.abspath(f"{out}/l_{f:04d}.png"); bpy.ops.render.render(write_still=True); print("FRAME",f,flush=True)
def _pics(d): return sorted((p for p in glob.glob(d+"/*") if p.lower().endswith((".jpg",".jpeg",".png"))),key=lambda p:int(re.findall(r"\d+",os.path.basename(p))[-1]))
def credit_ok(b):
    """the strips where headline, country tag, labels and captions never lie"""
    return 0<=b[0]<b[2]<=W and 0<=b[1]<b[3]<=H and (b[3]<=165 or b[1]>=1550)
def comp(plates,layer,out,box):
    from PIL import Image
    if not credit_ok(box): sys.exit("EARTH: the Google credit must lie in the top strip (y 0-165) or below the captions (y 1550-1920): change Attribution position in the render settings of Earth Studio")
    A,B=_pics(plates),_pics(layer)
    if len(A)!=len(B) or not A: sys.exit(f"EARTH: {len(A)} Google pictures, {len(B)} own pictures")
    ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","12","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",out],stdin=subprocess.PIPE)
    for a,b in zip(A,B):
        p=Image.open(a).convert("RGB")
        if p.size!=(W,H): sys.exit(f"EARTH: {a} is {p.size}, it must be {W}x{H}")
        im=p.convert("RGBA"); im.alpha_composite(Image.open(b).convert("RGBA").resize((W,H),Image.LANCZOS)); im.paste(p.crop(box),box[:2]); ff.stdin.write(im.convert("RGB").tobytes())
    ff.stdin.close()
    if ff.wait(): sys.exit("EARTH: ffmpeg stopped")
    import hashlib; print(f"EARTH ok {out}: {len(A)} pictures\nsha256 {hashlib.sha256(open(out,'rb').read()).hexdigest()}")
def insert(E,F,N=0):
    """called by satshots.py: 0 ok, 1 fault in earth.json, 3 download failed"""
    import hashlib,shutil,tempfile
    for x in json.load(open(E+"/earth.json")):
        a,b=x["t0"],x["t1"]
        if not 1<=b-a<=8: print(f"EARTH: {b-a:.1f} s, 1 to 8 s are allowed"); return 1
        if "google" not in x.get("credit","").lower(): print('EARTH: "credit" is missing, for example "Google Earth, Maxar"'); return 1
        D=tempfile.mkdtemp(); v=D+"/v.mp4"
        if subprocess.run(["curl","-sfL","-m","240","--retry","2",x["url"],"-o",v]).returncode: print("EARTH: download failed"); return 3
        if hashlib.sha256(open(v,"rb").read()).hexdigest()!=x["sha256"]: print("EARTH: wrong file (sha256)"); return 1
        subprocess.run(["ffmpeg","-y","-v","error","-i",v,"-q:v","2",D+"/%04d.jpg"],check=True); G=sorted(glob.glob(D+"/*.jpg")); n0,n1=int(round(a*FPS))+1,int(round(b*FPS))
        if len(G)<n1-n0+1: print(f"EARTH: the shot has {len(G)} pictures, {n1-n0+1} are needed"); return 1
        for f in range(n0,n1+1):
            if N and f>N: break
            shutil.copy(G[f-n0],f"{F}/f_{f:04d}.jpg")
        print(f"EARTH ok {a}-{b} s"); open(os.path.dirname(F)+"/sat_credit.txt","a").write("Map: "+x["credit"]+"\n")
    return 0
if __name__=="__main__":
    a=sys.argv[1:]
    if len(a)>1 and a[0]=="check": check(a[1],[float(x) for x in a[2].split(",")] if len(a)>2 else None)
    elif len(a)==5 and a[0]=="comp": comp(a[1],a[2],a[3],[int(x) for x in a[4].split(",")])
    else: sys.exit(__doc__)
