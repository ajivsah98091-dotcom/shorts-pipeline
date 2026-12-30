"""Background music under a finished long video, a different track for every chapter (Ajiv, 2026-12-30: "Add bg music. Not same but different at different places"). Only when he asks for music.
python3 lab3d/long_music.py <folder in kit/v3d> <joined.mp4> <out.mp4>
<folder>/music/cues.json = [[from, to, "track", volume, start inside the track], ...] in seconds; tracks = <folder>/music/<track>.mp3. The picture is copied, not rendered again.
Volume 1 = quiet: about 19 dB under the voice while somebody speaks, a little louder in the pauses. A track that is too short is continued at a place that sounds the same."""
import json,os,subprocess,sys,numpy as np
SR=44100; K,V,OUT=sys.argv[1:4]; K=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","kit","v3d",K); CUES=json.load(open(K+"/music/cues.json"))
def rd(f,ch=2): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-vn","-ac",str(ch),"-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,ch).astype(np.float64)
def rms(x): return float(np.sqrt(np.mean(x*x)+1e-14))
def env(m,h=441): n=len(m)//h; e=np.abs(m[:n*h]).reshape(n,h).mean(1); return np.maximum(0,np.diff(np.log(e+1e-3),prepend=np.log(e[0]+1e-3)))   # beats, 100 per second
def track(f,t0,need,keep=False):
    x=rd(f); m=x.mean(1); h=int(.25*SR); e=np.array([rms(m[i:i+h]) for i in range(0,len(m)-h,h)]); med=np.median(e); a=next(i for i,v in enumerate(e) if v>.25*med); b=len(e)-next(i for i,v in enumerate(e[::-1]) if v>.45*med); x=x[(a*h if t0==0 else int(t0*SR)):b*h] if need*SR>(len(x) if f.endswith("finale.mp3") else b*h)-int(t0*SR) else x[int(t0*SR) or a*h:]; n=int(need*SR); note=""
    while len(x)<n:
        en=env(x.mean(1)); L=len(en); w=120; best=(-9,0,0)
        for q in range(L-450,L-w//2-20,2):
            for s in range(w//2+5,min(520,L//3)+w//2,2):
                p,r=en[q-w//2:q+w//2],en[s-w//2:s+w//2]; c=float(np.corrcoef(p,r)[0,1])
                if c>best[0]: best=(c,q,s)
        c,q,s=best; q*=441; s*=441; f_=int(.18*SR); u=np.linspace(0,np.pi/2,f_)[:,None]; y=x[s-f_//2:]; z=x[:q+f_//2].copy(); z[-f_:]=z[-f_:]*np.cos(u)+y[:f_]*np.sin(u); x=np.concatenate([z,y[f_:]]); note+=f" goes on at {q/SR:.1f}->{s/SR:.1f} s (match {c:.2f})"
    x=x[:n]; h=int(.1*SR); e=np.array([rms(x[i:i+2*SR]) for i in range(0,n,h)]); g=np.clip((rms(x)/np.maximum(e,1e-4))**(0 if keep else .6),.4,2.6); return x*np.interp(np.arange(n),np.arange(len(g))*h+SR*(1-np.arange(len(g))/len(g)),g)[:,None],note   # very quiet places come up a little
A=rd(V); N=len(A); v=rd(K+"/voice.mp3",1)[:,0]; k=int(.05*SR); en=np.array([rms(v[i:i+k]) for i in range(0,len(v),k)]); act=(en>.1*en.max()).astype(float); d=np.convolve(np.pad(act,(7,7),"edge"),np.ones(15)/15,"valid"); d=np.interp(np.arange(N),np.arange(len(d))*k+k/2,d)
KEEP=("fire","hook","finale"); VO=rms(A[(d>.95)]); mu=np.zeros((N,2))
for a,b,f,vol,*t0 in CUES:
    fi,fo=(.04 if a==0 else .22),.55; b_=min(b+fo*.6,N/SR); x,note=track(f"{K}/music/{f}.mp3",t0[0] if t0 else 0,b_-a,f in KEEP); x=x*(VO*.20*vol/rms(x)); n=len(x); g=np.ones(n); i=int(fi*SR); o=int((fo if b<N/SR-.5 else .9)*SR); g[:i]=np.sin(np.linspace(0,np.pi/2,i)); g[-o:]*=np.cos(np.linspace(0,np.pi/2,o)); s=int(a*SR); mu[s:s+n]+=(x*g[:,None])[:N-s]; print(f"{a:7.2f}-{b:7.2f} {f:9s} volume {vol}{note}")
mu*=(1-.42*d)[:,None]; y=A*.94+mu; np.save(os.environ["MU"],mu.mean(1)[::4].astype(np.float32)) if "MU" in os.environ else None
db=lambda x:20*np.log10(rms(x)); p=d<.05; print(f"voice and sounds {db(A[d>.95]):.1f} dB, music while speaking {db(mu[d>.95]):.1f} dB, music in the pauses {db(mu[p]):.1f} dB")
subprocess.run(["ffmpeg","-y","-v","error","-i",V,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-c:v","copy","-af","alimiter=limit=.87:level=false,aresample=44100","-c:a","aac","-b:a","256k","-movflags","+faststart",OUT],input=y.astype(np.float32).tobytes(),check=True)
