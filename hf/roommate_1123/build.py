import json,re,subprocess
A=28.13; D=28.6
W=json.load(open('/home/user/kit/roommate_1123/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
seen=set()
for w in M:
    x=w['w']
    if x=='U': w['w']='you'
    elif x=='price,': w['w']='price:'
    elif x=='Tomorrow,': w['w']='Tomorrow:'
    elif x=='pay?': w['w']='pay...'
    elif x=='years.' and 'y1' not in seen: w['w']='years?'; seen.add('y1')
COL={'alone':'b','roommate':'g','$750':'g','shared':'r','dishes,':'r','privacy.':'r','30,':'b','never':'r','340':'b','35':'b','$600,000':'y','65.':'y','Tomorrow:':'b'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; GY=1000
def bricks(n0,n1,cls):
    o=[]
    for i in range(n0,n1):
        r,c=divmod(i,8)
        o.append(f'<div class="bk {cls}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return ''.join(o)
def big(id,left,top,w,fs,col,val,lab,labcol='#fff'):
    return (f'<div id="{id}" class="big" style="left:{left}px;top:{top}px;width:{w}px;font-size:{fs}px;color:{col}"><span class="hf-number-wheel" data-value="{val}"></span>'
            f'<div style="font-size:32px;letter-spacing:.14em;color:{labcol};margin-top:8px">{lab}</div></div>')
def chip(id,left,top,w,txt,col,bg,bd=''):
    return f'<div id="{id}" class="chip" style="left:{left}px;top:{top}px;width:{w}px;height:58px;line-height:54px;font-size:34px;color:{col};background:{bg};{bd}">{txt}</div>'
def door(id,left,w,h,col,lab,amt,amtc,people):
    top=GY-h
    ppl=''.join(f'<div style="position:absolute;left:{w//2-30*len(people)+60*i+4}px;top:{h-150}px;width:52px;height:120px"><div style="width:40px;height:40px;margin:0 auto;border-radius:50%;background:{c}"></div><div style="width:52px;height:72px;margin-top:6px;border-radius:26px 26px 6px 6px;background:{c}"></div></div>' for i,c in enumerate(people))
    return (f'<div id="{id}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;border-radius:14px 14px 0 0;background:linear-gradient(#26324F,#121A2E);border:6px solid {col};box-shadow:0 0 34px {col}55"></div>'
            f'<div style="position:absolute;left:{w-38}px;top:{h//2}px;width:18px;height:18px;border-radius:50%;background:#FFD166"></div>{ppl}'
            f'<div style="position:absolute;left:-40px;width:{w+80}px;top:22px;text-align:center;font-weight:900;font-size:26px;letter-spacing:.06em;color:{col}">{lab}</div>'
            f'<div style="position:absolute;left:-40px;width:{w+80}px;top:60px;text-align:center;font-weight:900;font-size:46px;color:{amtc}">{amt}</div></div>')
def badge(id,left,col,lab,sub):
    w,h=200,290; top=GY-h
    return (f'<div id="{id}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;left:{w//2-6}px;top:-110px;width:12px;height:120px;background:{col}"></div>'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;border-radius:18px;background:#F2F4F8;box-shadow:0 20px 50px rgba(0,0,0,.5)"></div>'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:64px;border-radius:18px 18px 0 0;background:{col}"></div>'
            f'<div style="position:absolute;left:{w//2-15}px;top:18px;width:30px;height:12px;border-radius:6px;background:#070B16"></div>'
            f'<div style="position:absolute;left:{w//2-34}px;top:84px;width:68px;height:68px;border-radius:50%;background:#C9D4F5"></div>'
            f'<div style="position:absolute;left:0;width:{w}px;top:168px;text-align:center;font-weight:900;font-size:46px;color:#070B16">{lab}</div>'
            f'<div style="position:absolute;left:0;width:{w}px;top:226px;text-align:center;font-weight:900;font-size:22px;letter-spacing:.06em;color:#4A5578">{sub}</div></div>')
plates=''.join(f'<div class="pl" style="position:absolute;left:{330+(i%2)*8}px;top:{948-i*22}px;width:120px;height:26px;border-radius:50%;background:#F2F4F8;border:3px solid #C9D4F5;box-shadow:0 4px 0 rgba(0,0,0,.3)"></div>' for i in range(5))
world=f'''
<style>.bk.bl{{background:linear-gradient(#B8C6FF,#6F86F0);box-shadow:inset 0 -3px 0 rgba(0,0,0,.22),0 0 12px rgba(143,166,255,.55)}}</style>
{door('dRA',178,200,300,'#5EF0B0','ROOMMATE','&frac12; RENT','#5EF0B0',['#5EF0B0','#FFD166'])}
{door('dSO',628,200,300,'#8FA6FF','LIVE ALONE','$1,557','#FF5C6C',['#8FA6FF'])}
<div id="plates">{plates}</div>
<div id="stA" style="position:absolute;left:148px;top:800px;width:260px;height:70px;line-height:62px;text-align:center;font-weight:900;font-size:40px;color:#FF5C6C;border:5px solid #FF5C6C;border-radius:10px;background:rgba(7,11,22,.75);transform:rotate(-12deg)">MOVED OUT</div>
<div class="col colA" style="left:110px">{bricks(0,8,'gr a0')}{bricks(8,96,'gr a1')}</div>
<div class="col colB" style="left:560px">{bricks(0,96,'bl b0')}</div>
<div class="ylab" style="left:88px;width:380px;font-size:27px;top:1018px;color:#5EF0B0">ROOMMATE 25-30</div>
<div class="ylab" style="left:560px;top:1018px;color:#8FA6FF">LIVE ALONE</div>
<div id="lvl" style="position:absolute;left:80px;top:{GY-12*PH-4}px;width:850px;height:0;border-top:6px dashed #FFD166"></div>
<div id="lvlt" class="chip" style="left:420px;top:{GY-12*PH-74}px;width:170px;height:52px;line-height:48px;font-size:30px;color:#070B16;background:#FFD166">EQUAL</div>
{big('mA',58,270,440,120,'#5EF0B0','$750','SAVED EVERY MONTH')}
{chip('yA',148,452,260,'INVESTED','#070B16','#5EF0B0')}
{chip('cD1',78,440,400,'SHARED DISHES','#fff','#FF5C6C')}
{chip('cD2',128,520,300,'NO PRIVACY','#FF5C6C','rgba(7,11,22,.7)','border:3px solid #FF5C6C;')}
{chip('c30',128,330,300,'AGE 30','#070B16','#8FA6FF')}
{chip('c0',60,420,420,'$0 MORE ADDED','#8FA6FF','rgba(7,11,22,.7)','border:3px solid #8FA6FF;')}
{big('mB',508,270,440,120,'#8FA6FF','$340','EVERY MONTH')}
{chip('yB',578,452,300,'FOR 35 YEARS','#fff','#FF5C6C')}
<div id="tmT" class="big" style="left:1160px;top:400px;width:800px;font-size:78px;color:#fff;white-space:nowrap">STAY OR SWITCH?</div>
<div id="tmS" class="big" style="left:1160px;top:496px;width:800px;font-size:50px;color:#5EF0B0">SAME $50K JOB AT 25</div>
{badge('jA',1300,'#8FA6FF','STAY','SAME EMPLOYER')}
{badge('jB',1620,'#FFD166','SWITCH','NEW EMPLOYER')}
'''
BIG="const BIG=[['#t1x','25'],['#mA','750'],['#c30','30'],['#mB','340'],['#yB','35'],['#gapn','600000'],['#gapn','65']];"
WHIP=[4.3,11.55,15.75,21.1,26.08]
C0="const C0=cam(503,820,1.2,900);"
TL='''
gsap.set('#world',C0);
gsap.set(['#mA','#yA','#cD1','#cD2','#plates','#stA','#c30','#c0','#mB','#yB','#lvl','#lvlt','.a0','.a1','.b0','#gapn','#gapl','#fl','#flr','#tmT','#tmS','#jA','#jB'],{opacity:0});
tl.to('#mesh',{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'},0);
tl.to('.dust',{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'},0);
tl.fromTo('#world',C0,{...cam(503,800,1.24,860),duration:4.25,ease:'none',immediateRender:false},0);
tl.to('#dSO',{y:'-=12',duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'},0.1);
tl.to('#dRA',{y:'-=14',duration:.6,yoyo:true,repeat:5,ease:'sine.inOut'},1.6);
tl.to('.ylab',{y:-8,duration:.6,yoyo:true,repeat:23,ease:'sine.inOut'},0);
tl.to('#t1',{scale:1.06,duration:.4,yoyo:true,repeat:1,ease:'sine.inOut'},0.1);
tl.to('#t1s',{scale:1.07,duration:.4,yoyo:true,repeat:1,ease:'sine.inOut'},2.3);
tl.to('#t1x',{y:-10,duration:.3,yoyo:true,repeat:1},3.0);
out('#t1',4.1); out('#t1s',4.1); out('#t1x',4.1);
tl.to('#world',{...cam(278,760,1.15,830),duration:.6,ease:'power3.inOut'},4.3);
tl.to('#world',{...cam(270,740,1.27,830),duration:3.5,ease:'none'},4.9);
pop('#mA',5.25); wheel('#mA',5.3,.8);
tl.to('#dRA',{opacity:.45,duration:.3},5.4);
tl.fromTo('.a0',{y:-420,opacity:0},{y:0,opacity:1,duration:.3,ease:'power2.in',stagger:.09,immediateRender:false},5.5);
pop('#yA',7.25); tl.to('#yA',{scale:1.12,duration:.15,yoyo:true,repeat:1},7.6);
out('#mA',8.3); out('#yA',8.3);
tl.to('#world',{...cam(330,800,1.32,830),duration:3.0,ease:'sine.inOut'},8.4);
tl.fromTo('#plates .pl',{y:-300,opacity:0},{y:0,opacity:1,duration:.22,ease:'power2.in',stagger:.08,immediateRender:false},9.0);
tl.to('#plates',{opacity:1,duration:.01},9.0);
pop('#cD1',9.4); tl.to('#plates',{x:'+=6',duration:.05,yoyo:true,repeat:5},9.8);
pop('#cD2',10.35); tl.to('#cD2',{x:'+=8',duration:.05,yoyo:true,repeat:5},10.75);
out('#cD1',11.3); out('#cD2',11.3); out('#plates',11.3);
tl.to('#world',{...cam(505,720,0.95,820),duration:.6,ease:'power3.inOut'},11.55);
tl.to('#world',{...cam(400,740,1.08,830),duration:4.0,ease:'none'},12.15);
tl.to('#dRA',{opacity:1,duration:.3},11.6);
pop('#c30',11.7);
tl.fromTo('#stA',{scale:2.2,opacity:0},{scale:1,opacity:1,duration:.25,ease:'power3.in',immediateRender:false},12.95); shake(13.2,.5);
tl.to('#dRA',{x:'-=30',duration:.6,ease:'power2.in'},13.4);
pop('#c0',13.85); out('#c30',13.85);
tl.to(['#dRA','#stA'],{opacity:.3,duration:.3},14.1);
tl.fromTo('.a1',{y:-520,opacity:0},{y:0,opacity:1,duration:.25,ease:'power2.in',stagger:.013,immediateRender:false},14.2);
tl.to('#c0',{scale:1.1,duration:.15,yoyo:true,repeat:1},14.9);
out('#c0',15.55);
tl.to('#world',{...cam(728,760,1.15,800),duration:.6,ease:'power3.inOut'},15.75);
tl.to('#world',{...cam(728,750,1.2,800),duration:4.7,ease:'none'},16.35);
tl.to('#dSO',{opacity:.4,duration:.3},16.7);
pop('#mB',16.95); wheel('#mB',17.0,.8);
tl.fromTo('.b0',{y:-200,opacity:0},{y:0,opacity:1,duration:.18,ease:'power1.in',stagger:.036,immediateRender:false},16.9);
pop('#yB',18.55); tl.to('#yB',{scale:1.12,duration:.15,yoyo:true,repeat:1},18.95);
fade('#lvl',20.0,.3); pop('#lvlt',20.15);
tl.to('.colB .bk',{y:-5,duration:.15,yoyo:true,repeat:1,stagger:.002},20.3);
out('#mB',20.85); out('#yB',20.85);
tl.to('#world',{...cam(505,780,1.0,830),duration:.6,ease:'power3.inOut'},21.1);
tl.to('#world',{...cam(400,790,1.12,840),duration:4.4,ease:'none'},21.7);
tl.to('.colB',{opacity:.5,duration:.4},21.8); out('#lvlt',21.8);
fade('#gapn',22.85,.15); wheel('#gapn',22.9,.9); flash('#fl',23.4,.4); shake(23.42,1.0);
tl.to('.colA .bk',{y:-8,duration:.18,yoyo:true,repeat:1,stagger:.002},23.4);
pop('#gapl',23.6);
tl.to('#gapn',{scale:1.06,duration:.35,yoyo:true,repeat:1,ease:'sine.inOut'},24.6);
tl.to('.colA .bk',{y:-6,duration:.2,yoyo:true,repeat:1,stagger:.003},25.0);
out('#gapn',25.95); out('#gapl',25.95);
tl.to('#world',{...cam(1560,760,1.15,700),duration:.6,ease:'power3.inOut'},26.08);
tl.to('#world',{...cam(1575,750,1.22,700),duration:1.9,ease:'none'},26.68);
pop('#tmT',26.3); pop('#jA',26.45); pop('#jB',26.75); pop('#tmS',27.0);
tl.to('#jA',{rotation:-4,duration:.3,yoyo:true,repeat:3,ease:'sine.inOut'},27.0);
tl.to('#jB',{rotation:4,duration:.3,yoyo:true,repeat:3,ease:'sine.inOut'},27.2);
tl.to('#tmT',{y:-10,duration:.4,yoyo:true,repeat:3,ease:'sine.inOut'},26.9);
'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('whoosh',4.25),('coins',5.5),('whoosh',11.5),('impact',12.95),('coins',14.2),('whoosh',15.7),('coins',16.9),('whoosh',21.05),('impact',23.4),('whoosh',26.03),('ding',26.75)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':world,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust,'%%BIG%%':BIG,'%%WHIP%%':json.dumps(WHIP),'%%C0%%':C0,'%%TL%%':TL}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z0-9]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words',[w['w'] for w in M])
