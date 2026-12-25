"""python3 lab3d/real/join.py <out frames folder> <job>:<frames to use, 194 or 57-226> ...   clips from the releases -> f_0001.jpg ..."""
import sys,os,subprocess,glob
O=sys.argv[1]; os.makedirs(O,exist_ok=True); [os.remove(x) for x in glob.glob(O+"/f_*.jpg")]; k=1
for a in sys.argv[2:]:
    j,n=a.split(":"); s0,s1=(n.split("-") if "-" in n else ("1",n)); n=str(int(s1)-int(s0)+1); p=f"/tmp/w/{j}.mp4"
    if not os.path.exists(p): subprocess.check_call(["curl","-sfL","-o",p,f"https://github.com/ajivsah98091-dotcom/shorts-pipeline/releases/download/{j}/final.mp4"])
    subprocess.check_call(["ffmpeg","-y","-v","error","-i",p,"-vf",f"select=gte(n\\,{int(s0)-1})","-fps_mode","passthrough","-frames:v",n,"-start_number",str(k),"-q:v","2",O+"/f_%04d.jpg"]); g=len(glob.glob(O+"/f_*.jpg")); print(j,"from",k,"to",g); assert g==k+int(n)-1; k=g+1
