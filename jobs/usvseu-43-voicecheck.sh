set -e
K=~/kit/usvseu_43
bash ~/kit/voice_in.sh $K kokoro
D=$(python3 -c "import subprocess;print(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','$K/voice.mp3']))+0.45)")
ffmpeg -v error -y -f lavfi -i color=c=black:s=108x192:r=10:d=$D -i $K/voice.mp3 -filter_complex "[1:a]apad[a]" -map 0:v -map "[a]" -t $D -c:a aac /tmp/v43.mp4
bash ~/kit/mix_std.sh /tmp/v43.mp4 /tmp/f43.mp4
python3 - <<'P'
import subprocess,os
from faster_whisper import WhisperModel
m=WhisperModel("base.en",device="cpu",compute_type="int8")
for n,f in(('RAW',os.path.expanduser('~/kit/usvseu_43/raw.mp3')),('FINAL','/tmp/f43.mp4')):
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000','/tmp/_d.wav'])
    print(n,'|'," ".join(x.text for x in m.transcribe('/tmp/_d.wav',language='en')[0]))
P
python3 ~/kit/qa_voice.py /tmp/f43.mp4 $K/voice.mp3 $K/raw.mp3 $K/script.txt
