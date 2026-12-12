"""S25 US vs EU LIST TEMPLATE ("6 differences", Ajiv 2026-11-18: every video in the format of #21 American home vs German home, 10.9K YT views, 84% avg view).
Copy to ~/hf/usvseu<NN>L, put voice.mp3 in assets/, edit ONLY the EDIT block, `python3 build.py` (prints ok), then
`python3 ~/kit/endcard.py . usvseu <T_END> "<REASON>"` (T_END is printed by build.py), lint, snapshot, render with job.sh.
Script shape (62-74 words, 26-30 s):  HOOK (<=2.5 s, e.g. "American home versus German home: six differences.")
  -> 6 items, each ~3.6 s: "<One>: <thing>. America <A>, Germany <B>." (item 6 = the weirdest/most shareable one, held for last, opened with "And the weirdest:")
  -> QUESTION (<=1.8 s): "How many match yours?"   -> TEASER (<=2 s): "Tomorrow: <max 5 words>..."
Every item needs ONE sourced fact; sources in the caption."""
import json,re,subprocess,os,urllib.request
from PIL import Image
# ---------- EDIT PER VIDEO ----------
EP=26; KIT='/home/user/kit/usvseu_26'
PART=''
HOOK=('GERMAN CASHIERS SCAN','FASTER THAN YOU PACK','6 SUPERMARKET DIFFERENCES')
BC='<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:repeating-linear-gradient(90deg,#070B16 0 4px,#fff 4px 7px,#070B16 7px 9px,#fff 9px 14px);border:4px solid #fff;border-radius:4px"></div>'
BOX='<div style="position:absolute;left:95px;top:40px;width:230px;height:220px;border-radius:16px;background:linear-gradient(135deg,#F2C46D,#C98A2E);box-shadow:0 12px 24px rgba(0,0,0,.45)">{bars}</div>'
ITEMS=[
 dict(k='bags',k2='germany',name='BAGS',us='PLASTIC',eu='BRING<br>YOUR OWN',ico_us='1f6cd',ico_eu='1f392'),
 dict(k='carts',k2='germany',name='CARTS',us='FREE',eu='A COIN',ico_us='1f6d2',ico_eu='1fa99',why='YOU GET IT BACK'),
 dict(k='paying',k2='germany',name='PAYING',us='CARD',eu='STILL CASH',ico_us='1f4b3',ico_eu='1f4b6'),
 dict(k='cashiers',k2='germany',name='CASHIER',us='STANDS',eu='SITS',ico_us='1f9cd',ico_eu='1fa91'),
 dict(k='barcodes',k2='aldi',name='BARCODES',us='ONE',eu='EVERYWHERE',ico_us='',ico_eu='',
      html_us=BOX.format(bars=BC.format(x=70,y=140,w=90,h=56)),
      html_eu=BOX.format(bars=BC.format(x=10,y=12,w=96,h=56)+BC.format(x=124,y=12,w=96,h=56)+BC.format(x=10,y=150,w=96,h=56)+BC.format(x=124,y=150,w=96,h=56)+BC.format(x=67,y=82,w=96,h=56)),why='ALDI: FASTER SCANS'),
 dict(k='and',k2='germany',name='BAGGING',us='WE BAG IT',eu='PACK IT<br>YOURSELF',ico_us='1f481',ico_eu='1f3c3',why='SCAN · CART · PACK LATER'),
]
QT=''
QK=None   # S28 test: no spoken question (shorter end); comment prompt lives in caption + first comment
TEASE=('THE QUIET<br>GERMAN SUNDAY…','1f512')
MAP={'Cards.':('Carts.',''),'Quiet':('quiet',''),'cash.':('cash.','y'),'sits.':('sits.','g'),'yourself.':('yourself.','r'),'everywhere.':('everywhere.','y'),'Tomorrow,':('Tomorrow:','y'),'Tomorrow.':('Tomorrow:','y')}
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
TT=find('tomorrow',t)-0.2; TQ=find(QK,t) if QK else TT
COL=['#8FA6FF','#5EF0B0','#FFD166','#FF5C6C','#8FA6FF','#FFD166']
QX=1500*len(ITEMS); TX=QX+1500
WORLD=''
for i,it in enumerate(ITEMS):
    X=1500*i
    WORLD+=f'<div id="rt{i}" class="rt" style="left:{X}px;top:400px"><b style="background:{COL[i]}">{i+1}</b>{it["name"]}</div>'
    for s,cls,px in (('us','u',X+80),('eu','e',X+580)):
        obj=it.get('html_'+s) or f'<img class="ob" src="{emo(it["ico_"+s])}">'
        WORLD+=f'<div id="p{s}{i}" class="pan {cls}" style="left:{px}px">{obj}<div id="v{s}{i}" class="vl">{it[s]}</div></div>'
    WORLD+=f'<div class="fl" style="left:{X+80}px"><img src="assets/e_1f1fa_1f1f8.png">USA</div><div class="fl" style="left:{X+580}px"><img src="assets/e_1f1e9_1f1ea.png">GERMANY</div>'
    if it.get('why'): WORLD+=f'<div id="why{i}" class="why" style="left:{X+220}px;top:1090px">{it["why"]}</div>'
WORLD+=f'<div id="wst" class="wst" style="left:{1500*(len(ITEMS)-1)+330}px;top:318px">THE WEIRDEST</div>'
WORLD+=f'<div id="qq" style="left:{QX}px;top:430px">{QT}</div>'
for k in range(7): WORLD+=f'<div id="bb{k}" class="bub" style="left:{QX+60+k*140}px;top:{760 if k%2 else 700}px;background:{COL[k%6]}">{k}</div>'
WORLD+=(f'<div id="tease" style="left:{TX-350}px"><div id="tmT">TOMORROW</div><div id="teaT">{TEASE[0]}</div>'
        f'<img id="tob" src="{emo(TEASE[1])}" style="position:absolute;left:210px;top:640px;width:280px;height:280px;filter:drop-shadow(0 0 30px rgba(140,170,255,.6))"><div id="kq">?</div></div>')
HUD=f'<div id="t1" style="top:262px;font-size:78px;white-space:nowrap">{HOOK[0]}</div><div id="t1s" style="top:350px;font-size:78px;white-space:nowrap">{HOOK[1]}</div><div id="t1u" style="top:448px;font-size:50px;white-space:nowrap">{HOOK[2]}</div><div id="dots">'+''.join(f'<i id="d{i}" style="border:3px solid {COL[i]};background:transparent"></i>' for i in range(len(ITEMS)))+'</div>'
if PART: HUD+=f'<div id="partc">{PART}</div>'
cam=lambda px,py,s,sy=780:f"cam({px},{py},{s},{sy})"
TL=f"""
gsap.set('#world',{cam(540,800,1.0,820)});
gsap.set(['.vl','.why','#wst','#qq','.bub','#tmT','#teaT','#tob','#kq','#fl','.rt'],{{opacity:0}});
tl.to('#mesh',{{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'}},0);
tl.to('.dust',{{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'}},0);
tl.fromTo('#cam',{{yPercent:-.4,xPercent:-.3,rotation:-.15}},{{yPercent:.4,xPercent:.3,rotation:.15,duration:1.5,yoyo:true,repeat:{int(D/1.5)},ease:'sine.inOut',immediateRender:true}},0);
tl.to('#world',{{...{cam(540,800,1.06,820)},duration:{ts[0][0]:.2f},ease:'sine.inOut'}},0);
tl.fromTo('.pan img.ob',{{y:0}},{{y:-14,duration:.9,yoyo:true,repeat:{int(D/.9)},stagger:.15,ease:'sine.inOut',immediateRender:false}},0);
"""
TL+=f"out(['#t1','#t1s','#t1u'],{ts[0][0]-0.3:.2f},.2);\n"
if PART: TL+=f"out('#partc',{ts[0][0]-0.3:.2f},.2);\n"
WHIP=[]
for i,(a,b) in enumerate(ts):
    X=1500*i; nxt=ts[i+1][0] if i+1<len(ts) else TQ
    w=max(0.0,a-0.35); WHIP.append(round(w+0.25,2))
    if i>0: TL+=f"tl.to('#world',{{...{cam(X+540,790,1.0)},duration:.5,ease:'power3.inOut'}},{w:.2f});\n"
    TL+=f"tl.to('#world',{{...{cam(X+380,790,1.12)},duration:{max(.3,b-a-0.1):.2f},ease:'sine.inOut'}},{a+0.15:.2f});\n"
    TL+=f"tl.to('#world',{{...{cam(X+700,790,1.12)},duration:.45,ease:'power2.inOut'}},{b-0.2:.2f});\n"
    TL+=f"tl.to('#world',{{...{cam(X+540,790,1.0)},duration:{max(.3,nxt-b-0.55):.2f},ease:'sine.inOut'}},{b+0.25:.2f});\n"
    TL+=f"pop('#rt{i}',{a-0.05:.2f}); tl.to('#d{i}',{{background:'{COL[i]}',scaleY:1.5,duration:.25}},{a:.2f});\n"
    TL+=f"pop('#vus{i}',{a+0.55:.2f}); tl.fromTo('#pus{i}',{{scale:.92}},{{scale:1,duration:.4,ease:'back.out(2)',immediateRender:false}},{a+0.5:.2f});\n"
    TL+=f"pop('#veu{i}',{b+0.05:.2f}); tl.fromTo('#peu{i}',{{scale:.92}},{{scale:1,duration:.4,ease:'back.out(2)',immediateRender:false}},{b:.2f});\n"
    if ITEMS[i].get('why'): TL+=f"pop('#why{i}',{min(b+0.9,nxt-0.6):.2f});\n"
    if i==len(ts)-1: TL+=f"pop('#wst',{a+0.1:.2f}); flash('#fl',{b+0.05:.2f},.3); shake({b+0.07:.2f},1.4);\n"
WHIP+= ([round(TQ-0.1,2)] if QK else [])+[round(TT+0.25,2)]
QTL=f"""tl.to('#world',{{...{cam(QX+540,760,1.0)},duration:.5,ease:'power3.inOut'}},{TQ-0.35:.2f});
tl.to('#world',{{...{cam(QX+540,770,1.05)},duration:{max(.3,TT-TQ):.2f},ease:'none'}},{TQ+0.15:.2f});
pop('#qq',{TQ-0.1:.2f}); tl.fromTo('.bub',{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,stagger:.08,ease:'back.out(2.4)',immediateRender:false}},{TQ+0.2:.2f});
tl.to('#dots',{{opacity:0,duration:.2}},{TQ:.2f});
"""
if QK: TL+=QTL
TL+=f"""tl.to('#world',{{...{cam(TX,700,1.0,790)},duration:.55,ease:'power3.inOut'}},{TT:.2f});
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
BIG+= [['#qq','match'],['#qq','yours'],['#tmT','tomorrow']]
KW=sorted({k for _,k in BIG if k and not k.isdigit()})
vol={'whoosh':.30,'ding':.12,'impact':.075,'tick':.4,'flap':.296}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('flap',0.05)]+[('whoosh',max(0,a-0.35)) for a,_ in ts[1:]]+[('impact',ts[-1][1]+0.07),('whoosh',TT)]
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
open('index.html','w').write(html); print('ok',len(M),'words A',A,'D',D,'items',[round(a,2) for a,_ in ts],'TQ',round(TQ,2),'T_END',round(TT,2))
