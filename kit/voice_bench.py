"""Clarity test for Kokoro voices (S37): python3 voice_bench.py script.txt ... -> share of script words whisper hears, per voice and mode."""
import sys, re, os, difflib, subprocess, numpy as np
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
D=os.path.expanduser("~/.cache/huggingface/kokoro/"); k=Kokoro(D+"kokoro-v1.0.onnx",D+"voices-v1.0.bin")
m=WhisperModel("base.en",device="cpu",compute_type="int8")
src=open(os.path.expanduser("~/kit/qa_voice.py")).read(); ns={"re":re}
exec(src[src.index("NUM = set"):src.index("def recall")],ns); norm=ns["norm"]
def rec(a,b): return sum(x.size for x in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks())/max(1,len(a))
def speak(t,v): return k.create(t,voice=v,speed=1.0,lang="en-gb" if v[0]=="b" else "en-us")
for f in sys.argv[1:]:
    lines=[l.strip() for l in open(f) if l.strip()]; want=norm(" ".join(lines))
    for v in ["am_michael","am_fenrir","am_puck","bm_george","bm_fable","af_heart"]:
        for mode in ["whole","lines"]:
            if mode=="whole": a,sr=speak(" ".join(lines),v)
            else:
                P=[]
                for l in lines: x,sr=speak(l,v); P+=[x,np.zeros(int(sr*.25),dtype=np.float32)]
                a=np.concatenate(P)
            subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sr),"-ac","1","-i","-","-ar","16000","/tmp/b.wav"],input=a.astype("float32").tobytes())
            s,_=m.transcribe("/tmp/b.wav",language="en",word_timestamps=True); h=" ".join(x.text for x in s)
            print(f"{os.path.basename(os.path.dirname(f))} {v:11} {mode:5} {len(a)/sr:5.1f}s {rec(want,norm(h))*100:4.0f}% | {h}")
