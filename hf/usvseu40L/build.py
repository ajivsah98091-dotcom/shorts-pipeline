"""S31 US vs EU LIST TEMPLATE = S25 list format of #21 (American home vs German home) + S31 retention fixes (Ajiv 2026-12-01 "Apply fixes").
Copy to ~/hf/usvseu<NN>L, put voice.mp3 in assets/, edit ONLY the EDIT block, `python3 build.py` (prints "ok ... BAND_T <t>"), then
`python3 ~/kit/endcard.py . usvseu <BAND_T> "<REASON>" --band`, lint, snapshot, render with job.sh.
S31 evidence (2026-12-01): 20 of 23 Shorts stalled at ~1-1.8K views; only ~48% stay past the swipe (engaged/views) vs 69% on the #21 hit;
#24/#26 lost 51-71% of the remaining viewers in the last 2-3 s at the end card; #26/#27 lost 15-20% at 5-8 s while item 1 built up.
  OPEN 'A' = title card over room 1 (as #21) | 'B' = cold open: frame 0 = the LAST (weirdest) room already showing both sides,
           HOOK = 2 short lines (the surprising thing, as a fact or question) + a small 3rd line; the video ends on that same room = seamless loop.
           A/B TEST: alternate A and B per episode (log open=A/B + stayed % at 24 h in video_log.csv); decide after 3 of each.
  Item 1 starts by ~2.6 s (open line <= 9 words); each item shows the German side within ~1.2 s.
  NO spoken question, NO spoken "Tomorrow" teaser: the script ends on the landing line. Tomorrow goes in the caption; the follow reason is a
  band at the top (endcard.py --band) over the last item, gone 0.4 s before the end so the last frame = frame 0 (loop).
Script shape (45-60 words, qa_script est <= 29.5 s): OPEN line -> 6 items (item 6 = the weirdest, held for last) -> landing line.
Every item needs ONE sourced fact; sources in the caption."""
import json,re,subprocess,os,urllib.request
from PIL import Image
# ---------- EDIT PER VIDEO ----------
EP=40; KIT='/home/user/kit/usvseu_40'
PART=''
OPEN='B'                     # S31 A/B test: even episode = B (cold open on the weirdest room)
HOOK=('ONE GERMAN BED','TWO MATTRESSES?','US vs GERMAN BEDROOM · 6 DIFFERENCES')
SVG=lambda b:f'<div class="cu" style="filter:drop-shadow(0 10px 10px rgba(0,0,0,.4))"><svg width="420" height="300" viewBox="0 0 420 300">{b}</svg></div>'
R=lambda x,y,w,h,f,r=8,st='#0E1420':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="5"/>'
# base: side view of a box spring under a mattress | slatted frame from above
BOXS=SVG(R(60,70,300,65,'#FFFFFF',22)+R(60,145,300,85,'#F4EBDD',8)+''.join(f'<path d="M{x} 222 l26 -16 l-26 -16 l26 -16 l-26 -16" fill="none" stroke="#5a6b8c" stroke-width="6" stroke-linejoin="round"/>' for x in (82,132,182,232,282,322))+R(75,232,22,32,'#6b4a2b',3)+R(323,232,22,32,'#6b4a2b',3))
SLATS=SVG(R(70,35,280,235,'#8a5a2b',10)+R(92,55,236,195,'#3a2a1c',4)+''.join(R(92,60+i*32,236,19,'#F0C98B',4) for i in range(6)))
# clothes: closet built into the wall | free-standing wardrobe on feet
CLOSET=SVG(R(35,30,350,240,'#F4EBDD',4)+R(95,60,230,207,'#4b5573',2)+'<path d="M95 95 H325" stroke="#d9d9d9" stroke-width="8"/>'+''.join(f'<path d="M{x} 97 l-24 26 v82 h48 v-82 z" fill="{c}" stroke="#0E1420" stroke-width="4"/>' for x,c in ((135,'#FF5C6C'),(184,'#5EF0B0'),(236,'#FFFFFF'),(286,'#FFD166'))))
WARD=SVG(R(105,250,22,28,'#5b3a1c',3)+R(293,250,22,28,'#5b3a1c',3)+R(90,22,240,232,'#A86B35',8)+R(104,38,102,202,'#C98A4B',4)+R(214,38,102,202,'#C98A4B',4)+'<circle cx="194" cy="142" r="8" fill="#0E1420"/><circle cx="226" cy="142" r="8" fill="#0E1420"/>')
# top sheet: bed from above, blanket with a folded white sheet | duvet only
BED=lambda x,w:R(x,45,w,220,'#FFFFFF',14)
PIL=lambda x,w:R(x,58,w,48,'#DCE6FF',14)
SHEET=SVG(R(85,28,250,250,'#8a5a2b',12)+BED(98,224)+PIL(112,92)+PIL(216,92)+R(98,122,224,143,'#FF5C6C',10)+R(98,122,224,40,'#FFFFFF',6))
DUVET=SVG(R(85,28,250,250,'#8a5a2b',12)+BED(98,224)+PIL(112,92)+PIL(216,92)+R(98,122,224,143,'#8FA6FF',26))
# mattresses: one | two with a visible gap
ONEM=SVG(R(70,24,280,256,'#8a5a2b',12)+BED(86,248)+PIL(102,102)+PIL(216,102))
TWOM=SVG(R(70,24,280,256,'#8a5a2b',12)+R(84,40,252,228,'#0E1420',6)+BED(86,113)+BED(221,113)+PIL(98,89)+PIL(233,89))
ITEMS=[
 dict(k='base',k2='germans',name='BED BASE',us='BOX<br>SPRING',eu='WOODEN<br>SLATS',ico_us='',ico_eu='',html_us=BOXS,html_eu=SLATS),
 dict(k='size',k2='centimeters',name='BED SIZE',us='QUEEN',eu='180×200',ico_us='1f451',ico_eu='1f4cf',why='GERMANY: CENTIMETERS'),
 dict(k='firmness',k2='numbers',name='FIRMNESS',us='PLUSH',eu='H2, H3',ico_us='1fab6',ico_eu='1f522',why='H1 = VERY SOFT'),
 dict(k='clothes',k2='germany',name='CLOTHES',us='CLOSET',eu='WARDROBE',ico_us='',ico_eu='',html_us=CLOSET,html_eu=WARD,why='FEW BUILT-IN CLOSETS'),
 dict(k='top',k2='missing',name='TOP SHEET',us='COMMON',eu='JUST A<br>DUVET',ico_us='',ico_eu='',html_us=SHEET,html_eu=DUVET),
 dict(k='double',k2='german',name='DOUBLE BED',us='ONE<br>MATTRESS',eu='TWO<br>MATTRESSES',ico_us='',ico_eu='',html_us=ONEM,html_eu=TWOM,why='THE GAP HAS A NAME'),
]
QK=None
QT=''
TEASE=None
MAP={}
# ---------- END EDIT ----------
A=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/voice.mp3'],capture_output=True,text=True).stdout),2); D=round(A+0.4,2)
def emo(c):
    p=f'assets/e_{c}.png'
    if not os.path.exists(p):
        src=f'/home/user/kit/anim/{c}.png'
        if not os.path.exists(src): urllib.request.urlretrieve(f'https://fonts.gstatic.com/s/e/notoemoji/latest/{c}/512.png',src)
        Image.open(src).convert('RGBA').resize((256,256),Image.LANCZOS).save(p)
    return p
W=json.load(open(KIT+'/words.json' if os.path.exists(KIT+'/words.json') else KIT+'/words_example.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
for w in M:
    if w['w'] in MAP: w['w'],w['c']=MAP[w['w']]
    if re.search(r'[.?!:]$',w['w']): w['brk']=1
norm=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def find(word,after):
    for w in M:
        if w['s']>after+0.05 and norm(w['w'])==norm(word): return w['s']
    raise SystemExit(f'word "{word}" not found after {after:.2f}s - fix k/k2/QK')
# S27 (2026-11-21 retention review): each side must LOOK different, values short, no stat items
for it in ITEMS:
    if not (it.get('html_us') or it.get('html_eu')) and it['ico_us']==it['ico_eu']:
        raise SystemExit(f"S27: item {it['name']} shows the SAME icon on both sides - pick two different objects (e.g. door knob vs lever) or draw html_us/html_eu")
    for s_ in ('us','eu'):
        if '%' in it[s_]: raise SystemExit(f"S27: item {it['name']} value '{it[s_]}' is a percentage - items must be things you can see, not statistics")
        if len(re.sub(r'<br>',' ',it[s_]))>16: print(f"WARN S27: value '{it[s_]}' is long - keep it to 1-2 words")
if A>29.6: print(f'WARN S27: voice {A}s > 29.6 s - shorten the script (target 26-29 s)')
ts=[];t=1.0
for it in ITEMS:
    a=find(it['k'],t); b=find(it['k2'],a); ts.append((a,b)); t=b
if ts[0][0]>2.7: print(f'WARN S31: item 1 starts at {ts[0][0]:.2f}s - the open line must be <= 9 words (item 1 by ~2.6 s)')
TT=(find('tomorrow',t)-0.2) if TEASE else D; TQ=find(QK,t) if QK else TT
L=len(ITEMS)-1; XL=1500*L; LOOP=not QK and not TEASE; E=round(D-0.38,2)
COL=['#8FA6FF','#5EF0B0','#FFD166','#FF5C6C','#8FA6FF','#FFD166']
QX=1500*len(ITEMS); TX=QX+1500
WORLD=''
for i,it in enumerate(ITEMS):
    X=1500*i
    WORLD+=f'<div id="rt{i}" class="rt" style="left:{X}px;top:400px"><b style="background:{COL[i]}">{i+1}</b><span class="ps">{it["name"]}</span></div>'
    if it.get('react'): WORLD+=f'<img id="rx{i}" src="{emo(it["react"])}" style="position:absolute;left:{X+870}px;top:470px;width:120px;height:120px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))">'   # S29: the newcomer's reaction face (Noto code)
    for s,cls,px in (('us','u',X+80),('eu','e',X+580)):
        obj=it.get('html_'+s) or f'<img class="ob" src="{emo(it["ico_"+s])}">'
        WORLD+=f'<div id="p{s}{i}" class="pan {cls}" style="left:{px}px">{obj}<div id="v{s}{i}" class="vl">{it[s]}</div></div>'
    WORLD+=f'<div class="fl" style="left:{X+80}px"><img src="assets/e_1f1fa_1f1f8.png">USA</div><div class="fl" style="left:{X+580}px"><img src="assets/e_1f1e9_1f1ea.png">GERMANY</div>'
    if it.get('why'): WORLD+=f'<div id="why{i}" class="why" style="left:{X+220}px;top:1090px">{it["why"]}</div>'
WORLD+=f'<div id="wst" class="wst" style="left:{1500*(len(ITEMS)-1)+330}px;top:318px">THE WEIRDEST</div>'
if QK: WORLD+=f'<div id="qq" style="left:{QX}px;top:430px">{QT}</div>'
for k in (range(7) if QK else []): WORLD+=f'<div id="bb{k}" class="bub" style="left:{QX+60+k*140}px;top:{760 if k%2 else 700}px;background:{COL[k%6]}">{k}</div>'
if TEASE: WORLD+=(f'<div id="tease" style="left:{TX-350}px"><div id="tmT">TOMORROW</div><div id="teaT">{TEASE[0]}</div>'
        f'<img id="tob" src="{emo(TEASE[1])}" style="position:absolute;left:210px;top:640px;width:280px;height:280px;filter:drop-shadow(0 0 30px rgba(140,170,255,.6))"><div id="kq">?</div></div>')
fsz=lambda s_,mx:min(mx,int(920/(0.7*max(1,len(re.sub(r'<[^>]+>','',s_))))))   # S32: paper strips need side padding   # Inter 900 caps ~0.7 em wide
HUD=f'<div id="t1" style="top:262px;font-size:{fsz(HOOK[0],92)}px;white-space:nowrap"><span class="ps">{HOOK[0]}</span></div><div id="t1s" style="top:356px;font-size:{fsz(HOOK[1],96)}px;white-space:nowrap"><span class="ps">{HOOK[1]}</span></div><div id="t1u" style="top:462px;font-size:{fsz(HOOK[2],58)}px;white-space:nowrap"><span class="ps">{HOOK[2]}</span></div><div id="dots">'+''.join(f'<i id="d{i}" style="border:3px solid {COL[i]};background:transparent"></i>' for i in range(len(ITEMS)))+'</div>'
if PART: HUD+=f'<div id="partc">{PART}</div>'
cam=lambda px,py,s,sy=780:f"cam({px},{py},{s},{sy})"
HIDE=['.vl','.why','[id^=rx]','#wst','#fl','.rt']+(['#qq','.bub'] if QK else [])+(['#tmT','#teaT','#tob','#kq'] if TEASE else [])
CAM0=cam(540,800,1.0,820) if OPEN=='A' else cam(XL+540,800,1.0,820)
TL=f"""
gsap.set('#world',{CAM0});
gsap.set({json.dumps(HIDE)},{{opacity:0}});
tl.to('#mesh',{{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'}},0);
tl.to('.dust',{{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'}},0);
tl.fromTo('#cam',{{yPercent:-.4,xPercent:-.3,rotation:-.15}},{{yPercent:.4,xPercent:.3,rotation:.15,duration:1.5,yoyo:true,repeat:{int(D/1.5)},ease:'sine.inOut',immediateRender:true}},0);
tl.fromTo('.pan img.ob',{{y:0}},{{y:-14,duration:.9,yoyo:true,repeat:{int(D/.9)},stagger:.15,ease:'sine.inOut',immediateRender:false}},0);
"""
W0=max(0.05,ts[0][0]-0.4)
if OPEN=='A': TL+=f"tl.to('#world',{{...{cam(540,800,1.06,820)},duration:{ts[0][0]:.2f},ease:'sine.inOut'}},0);\n"
else:   # S31 B: cold open on the weirdest room (both sides already shown), whip to room 1 just before item 1
    TL+=f"gsap.set(['#vus{L}','#veu{L}'],{{opacity:1,scale:1}});\n"
    TL+=f"tl.to('#world',{{...{cam(XL+540,800,1.06,820)},duration:{max(.3,W0):.2f},ease:'sine.inOut'}},0);\n"
    TL+=f"tl.to('#world',{{...{cam(540,790,1.0)},duration:.5,ease:'power3.inOut'}},{W0:.2f});\n"
TL+=f"out(['#t1','#t1s','#t1u'],{ts[0][0]-0.3:.2f},.2);\n"
if PART: TL+=f"out('#partc',{ts[0][0]-0.3:.2f},.2);\n"
WHIP=[round(W0+0.25,2)] if OPEN=='B' else []
for i,(a,b) in enumerate(ts):
    X=1500*i; nxt=ts[i+1][0] if i+1<len(ts) else (E-0.05 if LOOP else TQ)
    w=max(0.0,a-0.35); WHIP.append(round(w+0.25,2))
    if i>0: TL+=f"tl.to('#world',{{...{cam(X+540,790,1.0)},duration:.5,ease:'power3.inOut'}},{w:.2f});\n"
    TL+=f"tl.to('#world',{{...{cam(X+380,790,1.12)},duration:{max(.3,b-a-0.1):.2f},ease:'sine.inOut'}},{a+0.15:.2f});\n"
    TL+=f"tl.to('#world',{{...{cam(X+700,790,1.12)},duration:.45,ease:'power2.inOut'}},{b-0.2:.2f});\n"
    TL+=f"tl.to('#world',{{...{cam(X+540,790,1.0)},duration:{max(.3,nxt-b-0.55):.2f},ease:'sine.inOut'}},{b+0.25:.2f});\n"
    TL+=f"pop('#rt{i}',{a-0.05:.2f}); tl.to('#d{i}',{{background:'{COL[i]}',scaleY:1.5,duration:.25}},{a:.2f});\n"
    ua=a+min(0.35,max(0.12,(b-a)*0.4))   # S29: US value always pops before the German one
    eb=min(b+0.05,max(ua+0.35,a+1.2))     # S31: the German side is on screen within ~1.2 s of the item start (viewers read ahead of the voice)
    TL+=f"pop('#vus{i}',{ua:.2f}); tl.fromTo('#pus{i}',{{scale:.92}},{{scale:1,duration:.4,ease:'back.out(2)',immediateRender:false}},{ua-0.05:.2f});\n"
    TL+=f"pop('#veu{i}',{eb:.2f}); tl.fromTo('#peu{i}',{{scale:.92}},{{scale:1,duration:.4,ease:'back.out(2)',immediateRender:false}},{eb-0.05:.2f});\n"
    if ITEMS[i].get('why'): TL+=f"pop('#why{i}',{min(b+0.9,nxt-0.6):.2f});\n"
    if ITEMS[i].get('react'): TL+=f"pop('#rx{i}',{b+0.35:.2f}); tl.to('#rx{i}',{{rotation:8,duration:.25,yoyo:true,repeat:3}},{b+0.75:.2f});\n"
    if i==len(ts)-1: TL+=f"pop('#wst',{a+0.1:.2f}); flash('#fl',{b+0.05:.2f},.3); shake({b+0.07:.2f},1.4);\n"
WHIP+= ([round(TQ-0.1,2)] if QK else [])+([round(TT+0.25,2)] if TEASE else [])
if LOOP:   # S31: last frame = frame 0 (seamless loop): settle on the frame-0 camera, bring the frame-0 text back, empty the dots
    lw=([f"'#why{L}'"] if ITEMS[L].get('why') else [])+([f"'#rx{L}'"] if ITEMS[L].get('react') else [])
    if OPEN=='B':
        TL+=f"tl.to('#world',{{...{cam(XL+540,800,1.0,820)},duration:.3,ease:'sine.inOut'}},{E:.2f});\n"
        TL+=f"out(['#wst','#rt{L}'{''.join(','+x for x in lw)}],{E:.2f},.2);\n"
    else:
        w0=([f"'#why0'"] if ITEMS[0].get('why') else [])+([f"'#rx0'"] if ITEMS[0].get('react') else [])
        TL+=f"tl.to('#world',{{...{cam(540,800,1.0,820)},duration:.3,ease:'power3.inOut'}},{E:.2f});\n"; WHIP.append(round(E+0.15,2))
        TL+=f"out(['#vus0','#veu0','#rt0'{''.join(','+x for x in w0)}],{E:.2f},.15);\n"
    TL+=f"tl.to(['#t1','#t1s','#t1u'],{{opacity:1,duration:.22}},{E+0.08:.2f}); tl.to('#dots i',{{background:'transparent',scaleY:1,duration:.2}},{E:.2f}); tl.to('#caps',{{opacity:0,duration:.15}},{E:.2f});\n"
QTL=f"""tl.to('#world',{{...{cam(QX+540,760,1.0)},duration:.5,ease:'power3.inOut'}},{TQ-0.35:.2f});
tl.to('#world',{{...{cam(QX+540,770,1.05)},duration:{max(.3,TT-TQ):.2f},ease:'none'}},{TQ+0.15:.2f});
pop('#qq',{TQ-0.1:.2f}); tl.fromTo('.bub',{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,stagger:.08,ease:'back.out(2.4)',immediateRender:false}},{TQ+0.2:.2f});
tl.to('#dots',{{opacity:0,duration:.2}},{TQ:.2f});
"""
if QK: TL+=QTL
if TEASE: TL+=f"""tl.to('#world',{{...{cam(TX,700,1.0,790)},duration:.55,ease:'power3.inOut'}},{TT:.2f});
tl.to('#world',{{...{cam(TX,705,1.06,795)},duration:{max(.3,D-TT-0.55):.2f},ease:'sine.out'}},{TT+0.55:.2f});
pop('#tmT',{TT+0.2:.2f}); pop('#tob',{TT+0.35:.2f}); pop('#teaT',{TT+0.45:.2f}); pop('#kq',{TT+0.9:.2f});
tl.to('#tob',{{rotation:-5,duration:.4,yoyo:true,repeat:3,ease:'sine.inOut'}},{TT+0.7:.2f});
"""
BIG=[['#t1',norm(x)] for x in HOOK[0].split()]+[['#t1s',norm(x)] for x in HOOK[1].split()]+[['#t1u',norm(x)] for x in HOOK[2].split()]
for i,it in enumerate(ITEMS):
    for s in ('us','eu'):
        for x in re.split(r'<br>|\s',it[s]):
            if norm(x): BIG.append([f'#v{s}{i}',norm(x)])
    BIG.append([f'#rt{i}',norm(it['name'])])
BIG+= ([['#qq','match'],['#qq','yours']] if QK else [])+([['#tmT','tomorrow']] if TEASE else [])
KW=sorted({k for _,k in BIG if k and not k.isdigit()})
vol={'whoosh':.30,'ding':.12,'impact':.075,'tick':.4,'flap':.296}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('flap',0.05)]+([('whoosh',W0)] if OPEN=='B' else [])+[('whoosh',max(0,a-0.35)) for a,_ in ts[1:]]+[('impact',ts[-1][1]+0.07)]+([('whoosh',TT)] if TEASE else [])+([('whoosh',E+0.03)] if LOOP and OPEN=='A' else [])
# no sfx on top of spoken numbers/words: whooshes sit in the gaps before each item; dings removed (S17 voice gate)
sfx=[]
for i,(n,t0) in enumerate(ev):
    d=min(dur[n],D-t0-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t0:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':WORLD,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust,'%%TL%%':TL,'%%WHIP%%':json.dumps(WHIP),'%%EP%%':str(EP),'%%HUD%%':HUD,'%%BIG%%':json.dumps(BIG),'%%KW%%':json.dumps(KW),'%%RENDER%%':''}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z0-9]+%%',html)
open('index.html','w').write(html); BT=round(min(D-1.6,max(ts[-1][1]+0.5,D-3.4)),2)
print('ok',len(M),'words A',A,'D',D,'OPEN',OPEN,'items',[round(a,2) for a,_ in ts],'TQ',round(TQ,2),'T_END',round(TT,2),'BAND_T',BT if LOOP else '-')
