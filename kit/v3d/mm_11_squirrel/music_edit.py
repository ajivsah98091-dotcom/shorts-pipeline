"""music.mp3 from music_raw.mp3: the track was silent in the first 4 s and at the end; parts of the same track fill them (16.95 s and 19.52 s away)"""
import subprocess,sys,os,numpy as np
K=os.path.dirname(os.path.abspath(__file__)); SR=44100; N=int(36.4*SR)
m=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",K+"/music_raw.mp3","-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
t=np.arange(N)/SR; r=lambda a,b:np.clip((t-a)/(b-a),0,1); part=lambda s:m[np.clip(np.arange(N)+int(s*SR),0,len(m)-1)]
a=np.cos(r(3.85,4.40)*np.pi/2); b=np.sin(r(3.95,4.30)*np.pi/2)*np.cos(r(30.6,31.6)*np.pi/2); c=np.sin(r(30.6,31.6)*np.pi/2)
y=part(16.95)*a[:,None]*.85*r(0,.04)[:,None]+part(0)*b[:,None]+part(-19.52)*c[:,None]*1.15
y*=(1-r(35.6,36.3)*.8)[:,None]; y=np.tanh(y/max(1,abs(y).max()/.95))
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-b:a","192k",K+"/music.mp3"],input=y.astype(np.float32).tobytes(),check=True)
db=lambda x:round(20*np.log10(max(1e-6,float(np.sqrt(np.mean(x**2)))))); print([db(y[i*SR:(i+1)*SR]) for i in range(36)])
