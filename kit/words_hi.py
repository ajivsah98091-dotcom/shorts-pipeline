"""python3 words_hi.py voice.mp3 script.txt words.json : Hindi word times. Whisper hears the times, the spelling comes from the script (Whisper writes Hindi with mistakes)."""
import sys,json,re,difflib
from faster_whisper import WhisperModel
v,s,o=sys.argv[1:4]; S=open(s,encoding="utf-8").read().split()
# in pieces of 6 to 12 s cut in the pauses: on the whole file Whisper sometimes skips a passage
import subprocess,numpy as np
SR=16000; A=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",v,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32); DUR=len(A)/SR
R=np.array([np.sqrt((A[i:i+800]**2).mean()) for i in range(0,len(A)-800,800)]); quiet=R<R.max()*.02; cuts=[0]; i=0
while i<len(quiet):
    if quiet[i]:
        k=i
        while k<len(quiet) and quiet[k]: k+=1
        m=(i+k)/2*.05
        if (k-i)*.05>=.3 and m-cuts[-1]>=6: cuts.append(m)
        i=k
    else: i+=1
if DUR-cuts[-1]<3 and len(cuts)>1: cuts.pop()
M=WhisperModel("medium",compute_type="int8"); T=[]
for x,y in zip(cuts,cuts[1:]+[DUR]):
    segs,_=M.transcribe(A[int(x*SR):int(y*SR)],language="hi",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    T+=[(w.word.strip(),w.start+x,min(w.end+x,y)) for g in segs for w in g.words]
n=lambda x:re.sub(r"[।,.?!…\s\"']","",x).replace("\u093c","").replace("ँ","ं").replace("ी","ि").replace("ू","ु")
a=[n(x) for x in S]; b=[n(x[0]) for x in T]
# best path through both word lists (similar words cost little)
I,J=len(a),len(b); D=[[0]*(J+1) for _ in range(I+1)]; B={}
for i in range(I+1): D[i][0]=i*.7
for j in range(J+1): D[0][j]=j*.7
for i in range(1,I+1):
    for j in range(1,J+1):
        c=1-difflib.SequenceMatcher(None,a[i-1],b[j-1]).ratio(); q=[(D[i-1][j-1]+c,0),(D[i-1][j]+.7,1),(D[i][j-1]+.7,2)]; D[i][j],B[i,j]=min(q)
P=[None]*I; i,j=I,J; good=0
while i and j:
    k=B[i,j]
    if k==0:
        r=difflib.SequenceMatcher(None,a[i-1],b[j-1]).ratio(); good+=r>=.5; P[i-1]=(T[j-1][1],T[j-1][2]); i-=1; j-=1
    elif k==1: i-=1
    else: j-=1
i=0
while i<I:   # words without a time share the gap
    if P[i] is None:
        k=i
        while k<I and P[k] is None: k+=1
        x=P[i-1][1] if i else 0; y=P[k][0] if k<I else x+.3*(k-i); y=max(y,x+.05*(k-i))
        for q in range(i,k): P[q]=(x+(y-x)*(q-i)/(k-i),x+(y-x)*(q-i+1)/(k-i))
        i=k
    else: i+=1
last=0; W=[]
for w,(x,y) in zip(S,P): x=max(x,last); y=max(y,x+.04); W.append({"w":w,"s":round(x,3),"e":round(y,3)}); last=x+.02
json.dump({"dur":round(DUR,2),"words":W},open(o,"w"),ensure_ascii=False)
print("HEARD"," ".join(x[0] for x in T)); print(f"WORDS_HI {o} {I} words, recognised {good/I:.2f}, {DUR:.1f} s, {I/DUR*60:.0f} wpm")
big=max((b["s"]-a["e"] for a,b in zip(W,W[1:])),default=0)
if good/I<.85 or big>2.5: sys.exit(f"FAIL: the words do not fit the recording (recognised {good/I:.2f}, longest gap {big:.1f} s): listen to it")
