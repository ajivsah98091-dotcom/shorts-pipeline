import json,subprocess,re,numpy as np
K='kit/v3d/de_02_kiosk_becher/'; E='lab3d/ep/de_02_kiosk_becher/'; SR=44100
def load(n): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",K+n+".mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).copy()
A={n:load(n) for n in("erz","becher","kiosk")}
def env(a): k=441; return np.array([np.sqrt(np.mean(a[i:i+k]**2)) for i in range(0,len(a)-k,k)])
EN={n:env(a) for n,a in A.items()}
for n in EN:
    r=EN[n]; q=r<r.max()*.02; g=[];s=None
    for i,v in enumerate(list(q)+[False]):
        if v and s is None:s=i
        if not v and s is not None:
            if i-s>=15:g.append((round(s/100,2),round(i/100,2)))
            s=None
    print(n,len(A[n])/SR,"pauses",g)
T=dict(E1="Dieser Kaffeebecher kündigt gerade seinen Job.",B1="Ich häng hier seit Wochen am Fenster! Mir reicht's!",E2="Koffer gepackt, raus in die Nacht. Nur ein Problem: Er ist heiß. Noch.",E3="Straßenbahn? Weg. Supermarkt? Zu. Sonntag.",E4="Unten an der Nidda:",B2="Ich bin jetzt ... Eiskaffee.",E5="Alles dunkel. Nur ein Fenster leuchtet noch. Chips bis unter die Decke. Eis. Kalte Getränke. Und einer, der lächelt.",K1="Na? Auch noch Hunger?",B3="Boah! Hier würd ich gern arbeiten!",K2="Tust du doch.",E6="Seitdem hängt er wieder am Fenster. Mit Koffer, mitten im Lauf. Alle denken, er haut ab. Dabei rennt er zur Arbeit.",E7="Pixie Kiosk, Alt-Nied neunzehn. Sonntags bis zehn, sonst bis elf.",B4="Komm gucken! Ich häng wirklich da!")
W={n:json.load(open(K+n+".json")) for n in A}; W["kiosk"]=W["kiosk"][1:]   # the first "Na" came twice
n2=dict(E="erz",B="becher",K="kiosk"); pos=dict(erz=0,becher=0,kiosk=0); GAP=dict(E1=.0,B1=.18,E2=.22,E3=.25,E4=.28,B2=.25,E5=.35,K1=.22,B3=.28,K2=.25,E6=.75,E7=.30,B4=.28); MAXP=.27
out=[];t=0;words=[];segs={}
for s,tx in T.items():
    n=n2[s[0]]; toks=[x for x in tx.split() if re.search(r"\w",x)]; ws=W[n][pos[n]:pos[n]+len(toks)]; pos[n]+=len(toks); r=EN[n]; lim=r.max()*.02
    a=int(ws[0]["s"]*100); 
    while a>0 and r[a-1]>lim and (ws[0]["s"]-a/100)<.25: a-=1
    while a<len(r)-1 and r[a]<=lim: a+=1
    a=max(0,a-4); b=min(len(r)-1,int(ws[-1]["e"]*100)+5)
    nx=W[n][pos[n]]["s"] if pos[n]<len(W[n]) else 1e9
    while b<len(r)-1 and r[b]>lim and b/100<nx-.02: b+=1
    while b>a and r[b-1]<=lim: b-=1
    b=min(len(r),b+6); x=A[n][a*441:b*441].copy(); loc=[(w["s"]-a/100,w["e"]-a/100) for w in ws]
    e=EN[n][a:b]; i=len(e)-1    # long pauses inside shorter, from the back
    while i>0:
        if e[i]<=lim:
            j=i
            while j>0 and e[j-1]<=lim: j-=1
            L=(i-j+1)/100
            if L>MAXP:
                cut=L-MAXP; c0=j/100+MAXP/2; x=np.concatenate([x[:int(c0*SR)],x[int((c0+cut)*SR):]]); loc=[(p-cut if p>c0+cut/2 else p,q-cut if q>c0+cut/2 else q) for p,q in loc]
            i=j-1
        else: i-=1
    x*= .09/np.sqrt(np.mean(x[np.abs(x)>.02]**2)); f=int(.008*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    t+=GAP[s]; out+=[np.zeros(int(round(GAP[s]*SR)),np.float32),x]; L=len(x)/SR; segs[s]=[round(t,3),round(t+L,3)]
    for w,(p,q) in zip(toks,loc): words.append(dict(w=w,s=round(t+max(0,p),3),e=round(t+min(L,max(q,p+.06)),3),who=s[0]))
    t+=L
TEMPO=1.06
y=np.concatenate(out); y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).copy(); t=len(y)/SR
for w in words: w['s']=round(w['s']/TEMPO,3); w['e']=round(w['e']/TEMPO,3)
segs={k:[round(v/TEMPO,3) for v in q] for k,q in segs.items()}; y=np.clip(y*1.6,-.98,.98)
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-b:a","192k",E+"voice.mp3"],input=y.astype(np.float32).tobytes(),check=True)
json.dump(dict(dur=round(t,3),words=words),open(E+"words.json","w"),ensure_ascii=False); json.dump(segs,open(E+"segs.json","w"))
open(E+"script.txt","w").write("\n".join(re.sub(r" \.\.\. "," ",v) for v in T.values())+"\n")
m=env(y); json.dump([round(float(v),4) for v in np.interp(np.arange(0,t,1/24),np.arange(len(m))/100,m)/m.max()],open(E+"loud.json","w"))
print("dur",t); [print(k,v) for k,v in segs.items()]; print(" ".join(f"{w['w']}@{w['s']}" for w in words))
