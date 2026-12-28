pip install -q faster-whisper numpy
python3 - <<'P'
import subprocess,os,numpy as np
from faster_whisper import WhisperModel
A=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",os.path.expanduser("~/kit/v3d/mm_10_sindoor/voice.mp3"),"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32); M=WhisperModel("medium",compute_type="int8")
for a,b in((14.9,19.3),(16.9,19.3),(19.1,20.55),(20.4,22.2),(22.05,23.3),(23.2,26.2)):
    s,_=M.transcribe(np.concatenate([np.zeros(8000,np.float32),A[int(a*16000):int(b*16000)],np.zeros(12000,np.float32)]),language="hi",beam_size=5,condition_on_previous_text=False,vad_filter=False); print("PIECE",a,b,"|"," ".join(x.text for x in s))
P
