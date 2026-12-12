"""US vs EU STANDARD template (S17, 2026-11-11). Copy this folder to ~/hf/usvseu<NN>, put voice.mp3 in assets/, then edit ONLY the block below + the
TOPIC BEATS in tpl.txt (scenes scU = side A, scE = side B; hook scA and teaser scT are automatic). python3 build.py -> index.html.
Teaser card: needs the script's LAST line to be "Tomorrow: <max 5 words>..." (S17 V4); its timing comes from words.json automatically."""
import json,re,subprocess,sys
# ---------- EDIT PER VIDEO ----------
EP=17                                   # episode number
KIT='/home/user/kit/usvseu_17c'         # folder with words.json
ROWS=[['ONE SHEET','w'],['TWO MINDSETS',''],['WHY?','g']]   # frame-0 hook board: the question/stake (max 16 chars per row)
WH_TOPIC=[6.95,19.1]                    # scene changes: hook -> side A (right after the hook question), side A -> side B
EV_TOPIC=[('ding',14.1),('impact',16.9),('ding',20.7),('cash',21.8),('impact',22.9),('ding',23.9),('ding',24.7)]   # sfx on topic beats, NOT on top of spoken numbers
MAP={'Lucas':('Lukas',''),'No.':('No.','r'),'letter.':('Letter.','y'),'11':('11','y'),'rule.':('rule.','r'),'A4.':('A4.','g'),'A5,':('A5,','y'),'shape.':('shape.','g')}  # caption fixes/colors
# ---------- END EDIT ----------
A=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/voice.mp3'],capture_output=True,text=True).stdout); D=round(A+0.5,2); A=round(A,2)
W=json.load(open(KIT+'/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
for w in M:
    if w['w'] in MAP: w['w'],w['c']=MAP[w['w']]
ti=[i for i,w in enumerate(M) if w['w'].lower().startswith('tomorrow')]
if not ti: sys.exit('FAIL: no spoken "Tomorrow" teaser found in words.json (S17 V4)')
ti=ti[-1]; T0=M[ti]['s']; LOOP=round(T0-0.3,2); M[ti]['w']='Tomorrow:'; M[ti]['c']='y'
tw=M[ti+1:]
if tw: tw[-1]['w']=re.sub(r'[?.…]+$','',tw[-1]['w'])+'…'; tw[-1]['c']='y'
if len(tw)>6: print('WARN: teaser has',len(tw),'words after "Tomorrow" (rule: max 5) -> card will be cramped/long')
h=(len(tw)+1)//2 if len(tw)>3 else len(tw)
L=[tw[:h],tw[h:]] if tw[h:] else [tw]
TP=[' '.join(re.sub(r'[…]+$','',x['w']) for x in l).upper() for l in L]; TPT=[round(l[0]['s'],2) for l in L]
TP=[t.rstrip(',') for t in TP]
FS=[min(96,int(960/(0.80*max(len(t),1)))) for t in TP]+[96]   # fit one line inside 960 px
hq=[w for w in M if re.search(r'[.?!]$',w['w'])]; HE=hq[0]['e'] if hq else 3.3      # end of the hook sentence
F1=round(max(0.8,HE-1.2),2); F2=round(max(1.0,HE-0.9),2)
WH=WH_TOPIC+[LOOP]
vol={'whoosh':.32,'coins':.85,'tick':.5,'impact':.075,'cash':.30,'ding':.12,'flap':.296}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('flap',F1)]+EV_TOPIC+[('impact',T0)]+[('impact',t) for t in TPT]+[('whoosh',w-0.3) for w in WH]
out=[]
for i,(n,t) in enumerate(sorted(ev,key=lambda x:x[1])):
    d=min(dur[n],D-t-0.01)
    if d>0.05: out.append(f'  <audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
print(' '.join(w['w'] for w in M)); print('teaser card:',TP,TPT,'T0',T0,'LOOP',LOOP,'D',D,'hook ends',HE)
s=open('tpl.txt').read()
R={'%%SFX%%':'\n'.join(out),'%%WORDS%%':json.dumps(M),'%%WHIPS%%':','.join(map(str,WH)),'%%LOOP%%':str(LOOP),'%%META%%':open('assets/emo.json').read(),'%%D%%':str(D),'%%A%%':str(A),
   '%%EP%%':str(EP),'%%ROWS%%':json.dumps(ROWS),'%%F1%%':str(F1),'%%F2%%':str(F2),'%%T0%%':str(T0),'%%TPT%%':json.dumps(TPT),'%%TP1%%':TP[0],'%%TP2%%':TP[1] if len(TP)>1 else '','%%FS1%%':str(FS[0]),'%%FS2%%':str(FS[1])}
for k,v in R.items(): s=s.replace(k,v)
left=re.findall(r'%%[A-Z0-9]+%%',s)
if left: sys.exit('FAIL: unreplaced '+str(set(left)))
open('index.html','w').write(s); print('ok',len(out),'sfx')
