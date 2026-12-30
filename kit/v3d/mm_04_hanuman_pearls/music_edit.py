"""music.mp3 from music_raw.mp3: parts of the one track put where the story needs them. (second in the video, second in the track, volume)
strong opening | coronation | quiet under the questions | tender for "my Ram" | nearly silent when the court falls silent | build, and the highest phrase starts exactly when the chest shows Ram and Sita (34.7 s)"""
import subprocess,os,numpy as np
K=os.path.dirname(os.path.abspath(__file__)); SR=44100; END=41.46; N=int(END*SR)
m=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",K+"/music_raw.mp3","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
P=[(0,22.52,1.0),(4.36,7.05,.95),(11.0,.6,1.5),(22.0,28.7,.95),(26.2,.8,1.4),(31.4,9.0,1.0)]; X=.32; t=np.arange(N)/SR; y=np.zeros((N,2))
for i,(a,s,g) in enumerate(P):
    b=P[i+1][0] if i+1<len(P) else END+1; up=np.sin(np.clip((t-a+X/2)/X,0,1)*np.pi/2) if i else np.clip(t/.03,0,1); dn=np.cos(np.clip((t-b+X/2)/X,0,1)*np.pi/2); idx=np.clip(((t-a+s)*SR).astype(int),0,len(m)-1); y+=m[idx]*(up*dn*g)[:,None]
env=np.interp(t,[0,28.7,29.3,31.2,34.6,34.75,40.9,END],[1,1,.35,.35,1,1.15,1.15,.0]); y*=env[:,None]; y=np.tanh(y/max(1,abs(y).max()/.95))
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-b:a","192k",K+"/music.mp3"],input=y.astype(np.float32).tobytes(),check=True)
db=lambda x:round(20*np.log10(max(1e-6,float(np.sqrt(np.mean(x**2)))))); print([db(y[i*SR:(i+1)*SR]) for i in range(41)])
