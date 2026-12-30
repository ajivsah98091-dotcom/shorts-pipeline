"""Long 16:9 videos made of parts. A part is a normal episode folder (lab3d/ep/<name>_p1 ...) of 20 to 60 s with "wide":true in spec.json; the normal render machine makes it.
python3 lab3d/long.py split <folder in kit/v3d> <name>     cuts voice, words and script at the seconds in <folder>/parts.json: [[start,end],...]
python3 lab3d/long.py join <out.mp4> <part1.mp4> ...       puts finished parts together, sound joined without a click"""
import json,os,re,subprocess,sys,difflib
R=os.path.dirname(os.path.abspath(__file__)); F=24
def split(src,name):
    K=f"{R}/../kit/v3d/{src}"; W=json.load(open(K+"/words.json"))["words"]; P=json.load(open(K+"/parts.json")); S=open(K+"/script.txt").read().split(); n=lambda x:re.sub(r"[^a-z0-9\u0900-\u0963\u0966-\u097f]","",x.lower())
    st=[None]*len(S); T=[n(w["w"]) for w in W]
    for t,i,j,k,l in difflib.SequenceMatcher(None,[n(x) for x in S],T,autojunk=False).get_opcodes():
        for q in range(i,j): st[q]=W[k+q-i]["s"] if t=="equal" else (W[min(k,len(W)-1)]["s"]+(W[max(k,l-1)]["e"]-W[min(k,len(W)-1)]["s"])*(q-i)/max(1,j-i) if l>k else W[min(k,len(W)-1)]["s"]-.01)
    used=0
    for i,(a,b) in enumerate(P,1):
        a,b=round(a*F)/F,round(b*F)/F; assert 20<b-a<60,(i,b-a); D=f"{R}/ep/{name}_p{i}"; os.makedirs(D,exist_ok=True)
        subprocess.check_call(["ffmpeg","-y","-v","error","-i",K+"/voice.mp3","-af",f"atrim={a}:{b},asetpts=PTS-STARTPTS,apad=whole_dur={b-a}","-b:a","192k",D+"/voice.mp3"])
        ws=[dict(w=w["w"],s=round(w["s"]-a,2),e=round(min(w["e"],b)-a,2)) for w in W if a-.05<=w["s"]<b-.05]; json.dump(dict(dur=round(b-a,3),words=ws),open(D+"/words.json","w"))
        tx=[x for x,s in zip(S,st) if a-.05<=s<b-.05]; used+=len(tx); open(D+"/script.txt","w").write(" ".join(tx)+"\n"); print(f"p{i} {b-a:.3f} s END={b-a:.3f} frames {round((b-a)*F)}:",*tx[:5],"...",*tx[-5:])
    assert used==len(S),("words lost",used,len(S))
def join(out,V):
    q=[]; [q.extend(["-i",v]) for v in V]; N=len(V); fc=""
    for i,v in enumerate(V): d=int(subprocess.check_output(["ffprobe","-v","error","-count_packets","-select_streams","v","-show_entries","stream=nb_read_packets","-of","csv=p=0",v]).decode().strip().strip(","))/F; fc+=f"[{i}:v]setpts=PTS-STARTPTS,fps={F}[v{i}];[{i}:a]atrim=0:{d},asetpts=PTS-STARTPTS,apad=whole_dur={d},afade=t=in:d=0.01,afade=t=out:st={d-.01}:d=0.01[a{i}];"
    fc+="".join(f"[v{i}][a{i}]" for i in range(N))+f"concat=n={N}:v=1:a=1[v][a]"
    subprocess.check_call(["ffmpeg","-y","-v","error",*q,"-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf",os.environ.get("CRF","17"),"-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","44100","-movflags","+faststart",out]); print(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration,size:stream=codec_type,width,height,nb_frames","-of","json",out]).decode())
if __name__=="__main__": split(*sys.argv[2:4]) if sys.argv[1]=="split" else join(sys.argv[2],sys.argv[3:])
