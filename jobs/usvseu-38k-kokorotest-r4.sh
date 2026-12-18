bash ~/kit/usvseu_job.sh 38k "WHO GETS YOUR PARCELS" "kokoro"; RC=$?
python3 - <<'P'
from faster_whisper import WhisperModel
import os
m=WhisperModel("base.en",device="cpu",compute_type="int8")
for f in ("raw.mp3","final.mp4"):
    s,_=m.transcribe(os.path.expanduser("~/kit/usvseu_38k/"+f),language="en"); print("HEARD",f," ".join(x.text for x in s))
P
# pace 0.93
exit $RC
