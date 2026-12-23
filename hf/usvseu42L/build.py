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
EP=42; KIT='/home/user/kit/usvseu_42'
PART=''
OPEN='B'                     # S31 A/B test: even episode = B (cold open on the weirdest item)
HOOK=('HAPPY BIRTHDAY','IS BAD LUCK?','US vs GERMAN BIRTHDAY · 6 DIFFERENCES')
SVG=lambda b:f'<div class="cu" style="filter:drop-shadow(0 10px 10px rgba(0,0,0,.4))"><svg width="420" height="300" viewBox="0 0 420 300">{b}</svg></div>'
R=lambda x,y,w,h,f,r=8,st='#0E1420':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="5"/>'
P=lambda d,f,w=5:f'<path d="{d}" fill="{f}" stroke="#0E1420" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
C=lambda x,y,r,f:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#0E1420" stroke-width="5"/>'
FLAME=lambda x,y:P(f'M{x} {y-26} q15 17 0 28 q-15 -11 0 -28 z','#FFB02E',4)
CANDLE=lambda x,y,c:R(x-7,y,14,42,c,3)+FLAME(x,y-4)
CAKE=lambda x,y,w,h:R(x,y,w,h,'#F7A8C4',14)+P(f'M{x} {y+16} q{w/8} 34 {w/4} 0 q{w/8} 34 {w/4} 0 q{w/8} 34 {w/4} 0 q{w/8} 34 {w/4} 0 V{y+12} q0 -12 -14 -12 H{x+14} q-14 0 -14 12 z','#FFFFFF')
MAN=lambda x,y,c,h:P(f'M{x-40} {y+112} v-26 q0 -40 40 -40 q40 0 40 40 v26 z',c)+C(x,y+12,31,'#F2C9A0')+P(f'M{x-31} {y+8} q2 -36 31 -34 q29 -2 31 34 q-30 -18 -62 0 z',h)+f'<circle cx="{x-10}" cy="{y+15}" r="4" fill="#0E1420"/><circle cx="{x+10}" cy="{y+15}" r="4" fill="#0E1420"/><path d="M{x-10} {y+26} q10 9 20 0" fill="none" stroke="#0E1420" stroke-width="4" stroke-linecap="round"/>'
NOTE=lambda x,y:P(f'M{x} {y} V{y-88} L{x+62} {y-104} V{y-16}','none',12)+C(x-15,y,17,'#0E1420')+C(x+47,y-16,17,'#0E1420')
# office cake: three coworkers behind the cake | one person carrying it
OFF_US=SVG(MAN(95,70,'#FF5C6C','#5b3a1c')+MAN(325,70,'#5EF0B0','#2b2b2b')+MAN(210,45,'#FFFFFF','#C98A4B')+CAKE(135,175,150,80)+R(60,255,300,16,'#8a5a2b',4))
OFF_DE=SVG(MAN(210,42,'#5EF0B0','#5b3a1c')+CAKE(140,165,140,75)+R(115,240,190,14,'#FFFFFF',6)+C(112,226,15,'#F2C9A0')+C(308,226,15,'#F2C9A0'))
# candles: on the cake | in a wooden ring
CAN_US=SVG(''.join(CANDLE(x,82,c) for x,c in ((135,'#5EF0B0'),(185,'#FFD166'),(235,'#FF5C6C'),(285,'#FFFFFF')))+CAKE(90,125,240,120)+R(60,245,300,18,'#FFFFFF',8))
RING=lambda rx,ry,f:f'<ellipse cx="210" cy="190" rx="{rx}" ry="{ry}" fill="{f}" stroke="#0E1420" stroke-width="5"/>'
CAN_DE=SVG(''.join(CANDLE(x,y,c) for x,y,c in ((150,98,'#FF5C6C'),(210,90,'#FFFFFF'),(270,98,'#5EF0B0')))+RING(150,72,'#A86B35').replace('cy="190"','cy="204"')+RING(150,72,'#D9A05B')+RING(92,38,'#FFD166')+''.join(CANDLE(x,y,c) for x,y,c in ((88,146,'#8FA6FF'),(332,146,'#FF5C6C'),(150,192,'#FFFFFF'),(270,192,'#8FA6FF'))))
# party game: pinata on a rope with a stick | pot upside down with a wooden spoon
star=lambda cx,cy,a,b:'M'+' L'.join(f'{cx+(a if i%2==0 else b)*__import__("math").sin(i*0.62832):.0f} {cy-(a if i%2==0 else b)*__import__("math").cos(i*0.62832):.0f}' for i in range(10))+' z'
GAM_US=SVG(P('M190 0 V50','none',7)+''.join(P(f'M{x} {y} l-9 26 m9 -26 l0 30 m0 -30 l9 26','none',5) for x,y in ((88,128),(292,128),(127,250),(253,250)))+P(star(190,150,112,56),'#FF5C6C')+P(star(190,150,78,40),'#FFD166')+C(190,150,24,'#5EF0B0')+'<g transform="rotate(35 340 190)">'+R(330,95,20,175,'#C98A4B',8)+'</g>')
GAM_DE=SVG(R(70,232,250,20,'#7d8899',8)+P('M92 232 V130 q0 -22 22 -22 H276 q22 0 22 22 V232 z','#AEB9C9')+P('M92 170 h-26 v30 h26 M298 170 h26 v30 h-26','none',10)+P('M118 135 V205','none',6).replace('#0E1420','#FFFFFF')+'<g transform="rotate(48 285 75)">'+R(277,60,16,150,'#C98A4B',7).replace('y="60"','y="-65"')+f'<ellipse cx="285" cy="92" rx="25" ry="34" fill="#C98A4B" stroke="#0E1420" stroke-width="5"/></g>')
# song: note + smile | note + four-leaf clover
SON_US=SVG(NOTE(90,215)+C(275,150,82,'#FFD166')+C(248,132,8,'#0E1420')+C(302,132,8,'#0E1420')+P('M230 165 q45 58 90 0 z','#FFFFFF'))
LEAF=lambda a:f'<g transform="rotate({a} 280 140)">'+P('M280 140 q-62 -40 -32 -76 q20 -18 32 6 q12 -24 32 -6 q30 36 -32 76 z','#2FB36B')+'</g>'
SON_DE=SVG(NOTE(90,215)+P('M280 140 q10 70 42 112','none',11)+''.join(LEAF(a) for a in (45,135,225,315)))
# single at thirty: balloons 3 0 | broom on a staircase
BAL=lambda x,c,n:P(f'M{x} 185 q-14 40 6 88','none',4)+P(f'M{x-10} 196 L{x} 180 L{x+10} 196 z',c)+f'<ellipse cx="{x}" cy="108" rx="62" ry="76" fill="{c}" stroke="#0E1420" stroke-width="5"/><text x="{x}" y="137" text-anchor="middle" font-family="Inter,sans-serif" font-weight="900" font-size="84" fill="#0E1420">{n}</text>'
THI_US=SVG(BAL(140,'#FF5C6C','3')+BAL(280,'#FFD166','0'))
THI_DE=SVG(P('M50 270 V222 H130 V174 H210 V126 H290 V78 H370 V270 z','#DCE3EE')+P('M130 222 V270 M210 174 V270 M290 126 V270','none',3)+'<g transform="translate(-40 -52) rotate(28 210 140)">'+R(202,10,16,150,'#C98A4B',6)+R(172,155,76,22,'#FF5C6C',5)+P('M174 177 L158 240 H262 L246 177 z','#F0C98B')+P('M190 182 L182 236 M210 182 V236 M230 182 L238 236','none',3)+'</g>')
# early wishes: card with a tick | black cat
EAR_US=SVG(R(85,45,250,190,'#FFFFFF',12)+'<text x="210" y="100" text-anchor="middle" font-family="Inter,sans-serif" font-weight="900" font-size="38" fill="#0E1420">1 DAY EARLY</text>'.replace('38"','33"')+P('M150 168 l42 42 l82 -88','none',22).replace('#0E1420','#1FA463'))
EAR_DE=SVG(P('M300 235 q70 -10 52 -88 q-6 -26 14 -34','none',20)+P('M140 262 q-6 -120 74 -120 q92 0 96 120 z','#1b2233')+P('M128 118 L120 38 L168 66 q42 -14 84 0 L300 38 L292 118 q-4 66 -82 66 q-78 0 -82 -66 z','#1b2233')+''.join(f'<ellipse cx="{x}" cy="112" rx="19" ry="21" fill="#FFD166"/><ellipse cx="{x}" cy="112" rx="6" ry="18" fill="#0E1420"/>' for x in (174,246))+P('M202 142 h16 l-8 10 z','#FF5C6C',3)+'<path d="M150 146 l-52 -8 M150 156 l-52 8 M270 146 l52 -8 M270 156 l52 8" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>')
ITEMS=[
 dict(k='office',k2='germans',name='OFFICE CAKE',us='COWORKERS<br>BRING IT',eu='YOU<br>BRING IT',ico_us='',ico_eu='',html_us=OFF_US,html_eu=OFF_DE),
 dict(k='candles',k2='germany',name='KIDS\' CANDLES',us='ON THE<br>CAKE',eu='WOODEN<br>RING',ico_us='',ico_eu='',html_us=CAN_US,html_eu=CAN_DE,why='ONE CANDLE PER YEAR'),
 dict(k='party',k2='germans',name='PARTY GAME',us='PIÑATA',eu='HIT THE<br>POT',ico_us='',ico_eu='',html_us=GAM_US,html_eu=GAM_DE,why='A PRIZE HIDES UNDER IT'),
 dict(k='song',k2='germany',name='THE SONG',us='HAPPY<br>BIRTHDAY',eu='GOOD<br>LUCK',ico_us='',ico_eu='',html_us=SON_US,html_eu=SON_DE,why='SAME MELODY'),
 dict(k='single',k2='germans',name='SINGLE AT 30',us='PARTY',eu='SWEEP<br>STAIRS',ico_us='',ico_eu='',html_us=THI_US,html_eu=THI_DE,why='A KISS ENDS IT'),
 dict(k='early',k2='bad',name='EARLY WISHES',us='FINE',eu='BAD<br>LUCK',ico_us='',ico_eu='',html_us=EAR_US,html_eu=EAR_DE,why='ONLY FROM MIDNIGHT'),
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
