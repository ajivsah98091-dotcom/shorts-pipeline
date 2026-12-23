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
EP=43; KIT='/home/user/kit/usvseu_43'
PART=''
OPEN='A'                     # S31 A/B test: odd episode = A (title card over room 1)
HOOK=('AMERICAN SCHOOL','VS GERMAN SCHOOL','6 DIFFERENCES')
SVG=lambda b:f'<div class="cu" style="filter:drop-shadow(0 10px 10px rgba(0,0,0,.4))"><svg width="420" height="300" viewBox="0 0 420 300">{b}</svg></div>'
R=lambda x,y,w,h,f,r=8:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="#0E1420" stroke-width="5"/>'
P=lambda d,f,w=5:f'<path d="{d}" fill="{f}" stroke="#0E1420" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
C=lambda x,y,r,f:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#0E1420" stroke-width="5"/>'
T=lambda x,y,s,t,f='#0E1420':f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Inter,sans-serif" font-weight="900" font-size="{s}" fill="{f}">{t}</text>'
LINE=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
# bag: soft round backpack | boxy satchel with flap, reflectors and clasps
BAG_US=SVG(P('M175 50 q0 -34 35 -34 q35 0 35 34','none',12)+P('M110 270 V130 q0 -92 100 -92 q100 0 100 92 V270 q0 14 -14 14 H124 q-14 0 -14 -14 z','#FF5C6C')+P('M140 275 V205 q0 -20 20 -20 H260 q20 0 20 20 V275 z','#FF8A95')+LINE('M150 212 H270','#0E1420',6)+LINE('M145 125 q65 -36 130 0','#0E1420',6)+R(203,212,14,24,'#FFD166',4))
BAG_DE=SVG(P('M165 42 v-22 h90 v22','none',12)+R(75,42,270,236,'#2FB36B',10)+R(75,42,270,140,'#5EF0B0',10)+R(95,60,230,20,'#FFF06A',4)+R(120,165,34,42,'#E8EEF8',5)+R(266,165,34,42,'#E8EEF8',5)+R(95,225,230,32,'#FFF06A',4)+P(' '.join(['M210 95 l11 24 26 3 -19 18 5 26 -23 -13 -23 13 5 -26 -19 -18 26 -3 z']),'#FFD166'))
# shoes: sneaker | felt slippers
SHO_US=SVG(P('M55 225 V120 q30 22 62 -8 l18 -16 q14 50 70 76 l90 22 q58 12 62 50 z','#FF5C6C')+P('M48 222 H360 v18 q0 18 -18 18 H66 q-18 0 -18 -18 z','#FFFFFF')+LINE('M158 128 l-26 20 M182 152 l-24 22 M212 170 l-20 24','#FFFFFF',9)+P('M290 196 q60 4 66 28 h-78 z','#FFFFFF'))
SLP=lambda dx,dy:f'<g transform="translate({dx} {dy})">'+P('M40 150 q-4 40 24 42 H250 q34 0 34 -30 q0 -26 -30 -36 z','#8a5a2b')+P('M40 150 q30 -22 86 -8 l0 22 q-46 8 -86 -14 z','#FBE3B0')+P('M116 172 q-6 -92 66 -84 q96 12 100 72 q-6 30 -60 26 z','#A9B4C8')+P('M116 172 q-6 -92 60 -84 q-24 30 -22 88 z','#FFFFFF')+C(228,132,13,'#FF5C6C')+'</g>'
SHO_DE=SVG(SLP(80,-28)+SLP(20,78))
# writing: pencil + line | fountain pen + ink line
WRI_US=SVG(LINE('M60 262 q30 -36 60 0 t60 0 t60 0','#4A5570',9)+'<g transform="rotate(-42 210 150)">'+R(110,125,210,50,'#FFD166',4)+R(320,125,24,50,'#C5CFE0',3)+R(344,125,34,50,'#FF8A95',10)+P('M110 125 L48 150 L110 175 z','#FBE3B0')+P('M70 141 L48 150 L70 159 z','#0E1420')+LINE('M116 142 H316 M116 158 H316','#D99A1E',4)+'</g>')
WRI_DE=SVG(LINE('M60 262 q30 -36 60 0 t60 0 t60 0','#2447D8',9)+'<g transform="rotate(-42 210 150)">'+R(140,122,130,56,'#2447D8',12)+R(262,116,116,68,'#FF5C6C',16)+R(290,104,80,14,'#E8EEF8',6)+P('M140 128 L112 134 V166 L140 172 z','#0E1420')+P('M112 132 Q74 134 44 150 Q74 166 112 168 z','#E8EEF8')+LINE('M50 150 H88','#0E1420',4)+C(92,150,6,'#0E1420')+'</g>')
# swimming: timetable without / with a swim class
TAB=lambda last,c,ic:R(75,20,270,264,'#FFFFFF',12)+R(75,20,270,48,'#0E1420',12)+T(210,55,30,'MONDAY','#FFFFFF')+R(95,82,230,50,'#DCE3EE')+T(210,118,30,'MATH')+R(95,144,230,50,'#DCE3EE')+T(210,180,30,'READING')+R(95,206,230,62,c)+ic+T(236,248,34,last)
BALL=C(128,237,21,'#F08A3C')+LINE('M107 237 H149 M128 216 V258','#0E1420',4)
WAVE=C(134,226,10,'#F2C9A0')+LINE('M106 240 q9 -10 18 0 t18 0 t18 0 M106 254 q9 -10 18 0 t18 0 t18 0','#2447D8',6)
SWI_US=SVG(TAB('GYM','#FFD166',BALL)); SWI_DE=SVG(TAB('SWIM','#8FD3FF',WAVE))
# best grade on a test sheet
TEST=lambda g:R(100,16,220,270,'#FFFFFF',8)+LINE('M125 50 H215 M125 78 H200 M125 215 H295 M125 240 H295 M125 262 H250','#A9B4C8',8)+f'<ellipse cx="225" cy="140" rx="74" ry="64" fill="none" stroke="#E0303F" stroke-width="9"/>'+T(225,177,106,g,'#E0303F')
GRA_US=SVG(TEST('A')); GRA_DE=SVG(TEST('1'))
# first day: supplies | giant cone of candy
DAY_US=SVG(R(60,80,130,190,'#8a5a2b',6).replace('#8a5a2b','#5EF0B0')+R(80,105,90,46,'#FFFFFF',4)+LINE('M72 80 V270','#0E1420',5)+''.join(R(x,y,20,150,c,3)+P(f'M{x} {y} L{x+10} {y-28} L{x+20} {y} z','#FBE3B0',4) for x,y,c in ((225,90,'#FFD166'),(262,70,'#FF5C6C'),(299,95,'#8a5a2b')))+R(212,165,122,105,'#FFFFFF',10)+T(273,230,34,'PENS').replace('PENS','ABC'))
CANDY=lambda x,y,c:P(f'M{x-17} {y} l-20 -13 v26 z M{x+17} {y} l20 -13 v26 z',c,4)+C(x,y,18,c)
DAY_DE=SVG(CANDY(150,45,'#FF5C6C')+CANDY(270,42,'#5EF0B0')+C(210,34,26,'#FFFFFF')+P('M210 34 q12 0 12 -10 q-14 -12 -26 2 q-6 24 20 26','none',4)+P('M112 62 q24 -26 49 0 q24 -26 49 0 q24 -26 49 0 q24 -26 49 0 L300 90 H120 z','#FFB3BC')+P('M112 82 H308 L216 290 q-6 8 -12 0 z','#2447D8')+P('M137 138 H283 L262 186 H158 z','#FFD166')+T(210,176,38,'ABC')+C(210,222,11,'#FF5C6C')+C(150,108,9,'#5EF0B0')+C(210,110,9,'#FF5C6C')+C(270,108,9,'#5EF0B0'))
ITEMS=[
 dict(k='bag',k2='germans',name='SCHOOL BAG',us='BACKPACK',eu='BOXY<br>SATCHEL',ico_us='',ico_eu='',html_us=BAG_US,html_eu=BAG_DE),
 dict(k='shoes',k2='germans',name='CLASS SHOES',us='SNEAKERS',eu='SLIPPERS',ico_us='',ico_eu='',html_us=SHO_US,html_eu=SHO_DE,why='AT MANY SCHOOLS'),
 dict(k='writing',k2='germans',name='WRITING',us='PENCIL',eu='FOUNTAIN<br>PEN',ico_us='',ico_eu='',html_us=WRI_US,html_eu=WRI_DE,why='OFTEN FROM 2ND GRADE'),
 dict(k='swimming',k2='germany',name='SWIMMING',us='RARE',eu='A CLASS',ico_us='',ico_eu='',html_us=SWI_US,html_eu=SWI_DE),
 dict(k='best',k2='germany',name='BEST GRADE',us='A',eu='1',ico_us='',ico_eu='',html_us=GRA_US,html_eu=GRA_DE,why='6 IS THE WORST'),
 dict(k='first',k2='germans',name='FIRST DAY',us='SUPPLIES',eu='CANDY<br>CONE',ico_us='',ico_eu='',html_us=DAY_US,html_eu=DAY_DE,why='DON\'T OPEN IT YET'),
]
QK=None
QT=''
TEASE=None
MAP={'and':('An A',''),'cones,':('cones.','')}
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
