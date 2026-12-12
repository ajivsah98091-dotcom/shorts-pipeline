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
EP=24; KIT='/home/user/kit/usvseu_24'
PART='PART 2'
HOOK=('AMERICAN HOME','VS GERMAN HOME','6 MORE DIFFERENCES')
ITEMS=[
 dict(k='owning',k2='germany',name='OWNING',us='65% OWN',eu='53% RENT',ico_us='1f3e1',ico_eu='1f3e2',why='MOST RENTERS IN THE EU'),
 dict(k='dryers',k2='under',name='DRYERS',us='83% HAVE ONE',eu='47% HAVE ONE',ico_us='1f32c',ico_eu='1f9fa'),
 dict(k='dishwashers',k2='germany',name='DISHWASHERS',us='73%',eu='78%',ico_us='1f37d',ico_eu='1f37d',why='GERMANY WINS THIS ONE'),
 dict(k='night',k2='to',name='NIGHT QUIET',us='LOCAL RULES',eu='22:00–6:00',ico_us='1f319',ico_eu='1f92b',why='STATE LAW, E.G. BERLIN'),
 dict(k='trash',k2='german',name='TRASH',us='VARIES BY CITY',eu='SORTED<br>BY LAW',ico_us='1f5d1',ico_eu='267b',why='PAPER, PLASTIC, BIO, GLASS'),
 dict(k='and',k2='banned',name='DISPOSALS',us='1 IN 2<br>KITCHENS',eu='BANNED',ico_us='1f6b0',ico_eu='1f6ab',why='NO FOOD SCRAPS IN SEWERS'),
]
QK='how'
QT='HOW MANY<br><span style="color:#FFD166">MATCH YOURS?</span>'
TEASE=('NO GATES AT<br>THE STATION…','1f686')
MAP={'10':('ten','y')}
# ---------- END EDIT ----------
A=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/voice.mp3'],capture_output=True,text=True).stdout),2); D=round(A+0.4,2)
def emo(c):
    p=f'assets/e_{c}.png'
    if not os.path.exists(p):
        src=f'/home/user/kit/anim/{c}.png'
        if not os.path.exists(src): urllib.request.urlretrieve(f'https://fonts.gstatic.com/s/e/notoemoji/latest/{c}/512.png',src)
        Image.open(src).convert('RGBA').resize((256,256),Image.LANCZOS).save(p)
    return p
W=json.load(open(KIT+'/words.json')); M=[]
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
ts=[];t=1.0
for it in ITEMS:
    a=find(it['k'],t); b=find(it['k2'],a); ts.append((a,b)); t=b
TQ=find(QK,t); TT=find('tomorrow',TQ)-0.2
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
HUD=f'<div id="t1" style="top:262px;font-size:92px">{HOOK[0]}</div><div id="t1s" style="top:356px;font-size:96px;white-space:nowrap">{HOOK[1]}</div><div id="t1u" style="top:462px;font-size:58px">{HOOK[2]}</div><div id="dots">'+''.join(f'<i id="d{i}" style="border:3px solid {COL[i]};background:transparent"></i>' for i in range(len(ITEMS)))+'</div>'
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
WHIP+= [round(TQ-0.1,2),round(TT+0.25,2)]
TL+=f"""tl.to('#world',{{...{cam(QX+540,760,1.0)},duration:.5,ease:'power3.inOut'}},{TQ-0.35:.2f});
tl.to('#world',{{...{cam(QX+540,770,1.05)},duration:{max(.3,TT-TQ):.2f},ease:'none'}},{TQ+0.15:.2f});
pop('#qq',{TQ-0.1:.2f}); tl.fromTo('.bub',{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.3,stagger:.08,ease:'back.out(2.4)',immediateRender:false}},{TQ+0.2:.2f});
tl.to('#dots',{{opacity:0,duration:.2}},{TQ:.2f});
tl.to('#world',{{...{cam(TX,700,1.0,790)},duration:.55,ease:'power3.inOut'}},{TT:.2f});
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
ev=[('flap',0.05)]+[('whoosh',max(0,a-0.35)) for a,_ in ts[1:]]+[('impact',ts[-1][1]+0.07),('whoosh',TQ-0.35),('tick',TQ+0.25),('whoosh',TT)]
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
