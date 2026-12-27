set +e
python3 -c "import numpy" 2>/dev/null || pip install -q numpy
mkdir -p /tmp/pv; cd /tmp/pv
pip install -q faster-whisper 2>/dev/null
curl -fsSL --retry 2 -o Midhun.mp3 "https://api.us.elevenlabs.io/v1/voices/yOkKqKIpnYVC7FQVqNmk/previews/audio?payload=eyJ2b2ljZV9zb3VyY2UiOiJjdXN0b20iLCJ3b3Jrc3BhY2VfaWQiOiI3Zjk0YTJkZWRkY2Q0MjE1YmY3YWMwNjhiYmZhY2FlNSIsImZpbGVuYW1lIjoiZmwyYUUyMjhkTzVkYUpSeWljMGgubXAzIiwidGltZXN0YW1wIjoxNzk4MzcyODAwMDAwMDAwfQ%3D%3D" || echo "no Midhun"
curl -fsSL --retry 2 -o Indrajeet.mp3 "https://storage.googleapis.com/eleven-public-prod/database/workspace/ed9b05e6324c457685490352e9a1ec90/voices/VPF8D2whCW2BL8tFWO6e/MW7Ma1vNgjD3M12nYE2E.mp3" || echo "no Indrajeet"
curl -fsSL --retry 2 -o Lovekesh.mp3 "https://storage.googleapis.com/eleven-public-prod/database/workspace/da1a7a9a5d834da783c7fbffb16d6ade/voices/RdIqmYG6PHfQ62pRoH08/M6TnMFObq9wujrr1BhHz.mp3" || echo "no Lovekesh"
curl -fsSL --retry 2 -o Shardul.mp3 "https://storage.googleapis.com/eleven-public-prod/database/workspace/ed9b05e6324c457685490352e9a1ec90/voices/KlhjbO6ojVZPbMdaYohO/9nCcPabC9BIhXgpntxIt.mp3" || echo "no Shardul"
curl -fsSL --retry 2 -o Don.mp3 "https://api.us.elevenlabs.io/v1/voices/JJCR1UICgHnHljtvu5uF/previews/audio?payload=eyJ2b2ljZV9zb3VyY2UiOiJjdXN0b20iLCJ1c2VyX2lkIjoiWFd3V05lZVJoSk9mbWx0d3hRZ1B4cnhEbWgwMiIsImZpbGVuYW1lIjoiMzhmMDhlN2QtZTZmOC00MzM5LWI1MDgtNGFkNmM5OTM5NGY4Lm1wMyIsInRpbWVzdGFtcCI6MTc5ODM3MjgwMDAwMDAwMH0%3D" || echo "no Don"
curl -fsSL --retry 2 -o Reyaansh.mp3 "https://storage.googleapis.com/eleven-public-prod/database/workspace/514d94e9241c48e8b7905375729c436f/voices/8WmSvG0bwxybNvWVamWH/JFhDrHpQSa7kj5XpYSD2.mp3" || echo "no Reyaansh"
curl -fsSL --retry 2 -o Bjorn.mp3 "https://storage.googleapis.com/eleven-public-prod/database/workspace/23d22a763572400aa7fc76c28c6f2176/voices/ljo9gAlSqKOvF6D8sOsX/TSudPbdzi0aGuN5rsNfU.mp3" || echo "no Bjorn"
cp "$REPO/lab3d/ep/mm_01_en/voice.mp3" Harish.mp3; cp "$REPO/lab3d/ep/07_invisible_hydrant/voice.mp3" Theo.mp3
python3 - <<'E'
import subprocess,glob,numpy as np
from faster_whisper import WhisperModel
SR=16000; m=WhisperModel("small",compute_type="int8")
for f in sorted(glob.glob("*.mp3")):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32)
    k=640; e=np.array([np.sqrt(np.mean(x[i:i+k]**2)) for i in range(0,len(x)-2*k,k)]); a=np.where(e>.15*e.max())[0]; y=np.concatenate([x[i*k:(i+1)*k] for i in a])
    F=np.abs(np.fft.rfft(y))**2; q=np.fft.rfftfreq(len(y),1/SR); T=F.sum(); b=[round(float(10*np.log10(F[(q>=l)&(q<h)].sum()/T)),1) for l,h in((0,150),(150,300),(300,1000),(1000,4000),(4000,8000))]
    P=[]
    for i in a:
        w=x[i*k:i*k+2*k]*np.hanning(2*k); c=np.correlate(w,w,"full")[2*k-1:]; lo,hi=SR//300,SR//55; j=lo+int(np.argmax(c[lo:hi]))
        if c[j]>.45*c[0]: P.append(SR/j)
    s,i=m.transcribe(f); t=" ".join(z.text for z in s); print("VOICE",f[:-4],"pitch %.0f Hz (10%% %.0f)"%(np.median(P),np.percentile(P,10)),"bands",b,"phone 300+ %.1f dB"%(10*np.log10(F[q>=300].sum()/T)),"%.1fs %.0f wpm"%(len(x)/SR,len(t.split())/(len(x)/SR)*60),i.language,"|",t[:160])
E
