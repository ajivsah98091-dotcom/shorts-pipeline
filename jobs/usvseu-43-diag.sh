cd /tmp && curl -sL -o f43.mp4 https://github.com/ajivsah98091-dotcom/shorts-pipeline/releases/download/usvseu-43-r2/final.mp4
python3 - <<'P'
import subprocess,os
from faster_whisper import WhisperModel
m=WhisperModel("base.en",device="cpu",compute_type="int8")
for n,f in(('RAW',os.path.expanduser('~/kit/usvseu_43/raw.mp3')),('FINAL','/tmp/f43.mp4')):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','/tmp/_d.wav'])
    print(n,'|'," ".join(x.text for x in m.transcribe('/tmp/_d.wav',language='en')[0]))
P
