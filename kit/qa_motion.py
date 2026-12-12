"""qa_motion.py (2026-11-07, Ajiv "feels still, not like animated video"): python3 qa_motion.py final.mp4
Samples 8 fps at 270 px wide, measures mean absolute pixel change between samples.
FAIL if the longest still stretch (change < 0.6) is > 1.5 s, or still time > 25 % of the video."""
import sys, subprocess, numpy as np
f=sys.argv[1]; W=270
d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=8,scale={W}:-2,format=gray','-f','rawvideo','-'],capture_output=True).stdout
H=int(len(raw)/W/ int(d*8+1)) if False else None
# derive height from aspect
p=subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().split(',')
w0,h0=int(p[0]),int(p[1]); H=int(round(W*h0/w0/2)*2)
fr=np.frombuffer(raw,np.uint8)[:(len(raw)//(W*H))*W*H].reshape(-1,H,W).astype(np.int16)
diff=np.abs(np.diff(fr,axis=0)).mean(axis=(1,2))
still=diff<0.6; longest=cur=0
for s in still: cur=cur+1 if s else 0; longest=max(longest,cur)
ls=longest/8; share=still.mean()*100
ok=ls<=1.5 and share<=25
print(f"motion: mean change {diff.mean():.2f}, still share {share:.0f}%, longest still {ls:.2f}s -> {'PASS' if ok else 'FAIL (static stretch)'}")
print("RESULT:","PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
