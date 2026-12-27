"""python3 words_hi.py voice.mp3 script.txt words.json : Hindi word times. Whisper hears the times, the spelling comes from the script (Whisper writes Hindi with mistakes)."""
import sys,json,re,difflib
from faster_whisper import WhisperModel
v,s,o=sys.argv[1:4]; S=open(s,encoding="utf-8").read().split()
segs,info=WhisperModel("medium",compute_type="int8").transcribe(v,language="hi",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
T=[(w.word.strip(),w.start,w.end) for g in segs for w in g.words]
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
json.dump({"dur":round(info.duration,2),"words":W},open(o,"w"),ensure_ascii=False)
print("HEARD"," ".join(x[0] for x in T)); print(f"WORDS_HI {o} {I} words, recognised {good/I:.2f}, {info.duration:.1f} s, {I/info.duration*60:.0f} wpm")
