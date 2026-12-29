pip install -q faster-whisper numpy
python3 - <<'P'
import subprocess,os,numpy as np
from faster_whisper import WhisperModel
A=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",os.path.expanduser("~/kit/v3d/long_mm_01_hunter/voice.mp3"),"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
for m in("medium","large-v3"):
    M=WhisperModel(m,compute_type="int8")
    for a,b in((134.2,138.3),(135.6,138.3),(136.6,138.3),(78.3,81.2),(184.8,189.8),(195.3,200.5),(240.3,245.8)):
        s,_=M.transcribe(np.concatenate([np.zeros(8000,np.float32),A[int(a*16000):int(b*16000)],np.zeros(12000,np.float32)]),language="hi",beam_size=5,condition_on_previous_text=False,vad_filter=False); print("PIECE",m,a,b,"|"," ".join(x.text for x in s))
P
