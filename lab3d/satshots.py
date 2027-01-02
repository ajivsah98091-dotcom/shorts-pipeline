"""satshots.py <episode folder> <frames folder> [number of frames]     puts the map shots of an episode into the finished pictures (runs by itself in video3d). Exit 3 = a server did not answer: start the job again later.
Three kinds, all optional, times in seconds of the VIDEO:
  earth.json    a finished Google Earth shot with our character in it (earthshot.py), only for videos made in a chat with Ajiv
  sat.py        our own map (satmap.py): tilted satellite map, hatched countries, dive to a town
  mapcast.json  [{"t0":12.4,"t1":15.6,"scene":{...}}]   the free tool mapcast (github.com/21prnv/mapcast, MIT, read on 2026-12-31, fixed to one version): FLAG over a country, OLD PAPER map, countries COLOURED BY NUMBERS. Scene format: README of that repo; size, length and neutral borders are set here
Test pictures on the runner: SAT_STILLS=12.4,14 python3 lab3d/satshots.py <episode folder> <any folder>"""
import glob,json,os,shutil,subprocess,sys
MC,SHA="https://github.com/21prnv/mapcast","3bef8e84f2f26aedddf3d3d47b2436d85ab24abe"
DISPUTED={"india","pakistan","china","taiwan","kosovo","serbia","western sahara","morocco","israel","palestine","ukraine","russia","crimea"}
def far(C):
    b=C+"/bm21600.jpg"
    if not os.path.exists(b) and os.environ.get("CI"): subprocess.run(["curl","-sfL","-m","240","--retry","2","https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-topography-bathymetry/august/world.topo.bathy.200408.3x21600x10800.jpg","-o",b])   # else the smaller copy in lab3d/maps/earth
def own(E,F,L,N):
    try: import cv2
    except ImportError: subprocess.run([sys.executable,"-m","pip","install","-q","opencv-python-headless","numpy","pillow"],check=True)
    C=os.environ.get("SATMAP_CACHE","/tmp/satmap"); os.makedirs(C,exist_ok=True); far(C); e=dict(os.environ,SAT_FRAMES=F,PYTHONPATH=L)
    if N: e["SAT_N"]=str(N)
    return subprocess.run([sys.executable,"sat.py"],cwd=E,env=e).returncode
def tool():
    D="/tmp/mapcast_tool"
    if not os.path.exists(D+"/ok"):
        shutil.rmtree(D,ignore_errors=True); q=lambda *a:subprocess.run(a,cwd=D,check=True,stdout=subprocess.DEVNULL); os.makedirs(D); q("git","init","-q"); q("git","fetch","-q","--depth","1",MC,SHA); q("git","checkout","-q","FETCH_HEAD")
        if subprocess.run(["git","rev-parse","HEAD"],cwd=D,capture_output=True,text=True).stdout.strip()!=SHA: sys.exit("mapcast: wrong version")
        q("npm","ci","--omit=dev","--ignore-scripts","--no-audit","--no-fund"); open(D+"/ok","w").close()
    return D
def cast(E,F,N):
    J=json.load(open(E+"/mapcast.json"))
    for i,x in enumerate(J):
        a,b,s=x["t0"],x["t1"],dict(x["scene"]); names={str(h.get("country","")).lower() for h in s.get("highlights",[]) if isinstance(h,dict)}|{str(k).lower() for k in s.get("data",{}).get("values",{})}
        if not 1<=b-a<=8: print(f"MAPCAST: {b-a:.1f} s, 1 to 8 s are allowed"); return 1
        if names&DISPUTED: print("MAPCAST: disputed borders, not with this tool:",sorted(names&DISPUTED)); return 1
        s.update(width=1080,height=1920,fps=24,duration=round(b-a,3),pov="default"); s.pop("aspect",None)
        try: D=tool()
        except subprocess.CalledProcessError as e: print("MAPCAST: could not be loaded:",e); return 3
        json.dump(s,open("/tmp/mc.json","w")); r=subprocess.run(["node",D+"/bin/mapcast.js","render","/tmp/mc.json","-o","/tmp/mc.mp4"],capture_output=True,text=True); t=(r.stdout+r.stderr)[-900:]; print(t)
        if r.returncode: return 3 if any(w in t for w in("Download failed","fetch failed","ETIMEDOUT","Chromium download")) else 1
        if "could not be downloaded" in t: return 3
        shutil.rmtree("/tmp/mcf",ignore_errors=True); os.makedirs("/tmp/mcf"); subprocess.run(["ffmpeg","-y","-v","error","-i","/tmp/mc.mp4","-q:v","2","/tmp/mcf/%04d.jpg"],check=True); G=sorted(glob.glob("/tmp/mcf/*.jpg")); n0=int(round(a*24))+1; n=0
        for f in range(n0,int(round(b*24))+1):
            if N and f>N: break
            shutil.copy(G[min(f-n0,len(G)-1)],f"{F}/f_{f:04d}.jpg"); n+=1
        print(f"MAPCAST ok {a}-{b} s, {n} pictures")
        c=[l[8:] for l in r.stdout.split("\n") if l.startswith("credit: ")]; open(os.path.dirname(F)+"/sat_credit.txt","a").write("".join(l+"\n" for l in c))
    return 0
if __name__=="__main__":
    E,F=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); L=os.path.dirname(os.path.abspath(__file__)); os.makedirs(F,exist_ok=True); N=int(sys.argv[3]) if len(sys.argv)>3 else 0; rc=0
    if os.path.exists(E+"/sat.py"): rc=own(E,F,L,N)
    if not rc and os.path.exists(E+"/mapcast.json"): rc=cast(E,F,N)
    if not rc and os.path.exists(E+"/earth.json"):
        import earthshot; rc=earthshot.insert(E,F,N)
    sys.exit(rc)
