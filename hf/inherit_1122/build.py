import json,re,subprocess
A=25.36; D=25.8
W=json.load(open('/home/user/kit/inherit_1122/words.json')); M=[]
for w in W:
    if M and M[-1]['w']=='alone.': break
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
FIX={'100k':'$100K','500k':'$500K','60,':'60?','700,000.':'$700,000.','100k,':'$100K?','Tomorrow,':'Tomorrow:','roommate':'roommate,','alone.':'alone...','the':'The'}
for i,w in enumerate(M):
    if w['w'] in FIX and not (w['w']=='the' and i>0 and M[i-1]['w'] not in ('60?',)): w['w']=FIX[w['w']]
COL={'$100K':'g','30':'g','$500K':'y','60?':'y','35':'g','7%.':'g','five':'r','half':'b','40.':'b','$700,000.':'y','1':'g','million.':'g','$100K?':'g','Tomorrow:':'b'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; GY=1000
def bricks(n0,n1,cls,split=False):
    o=[]
    for i in range(n0,n1):
        r,c=divmod(i,8)
        k=cls+(' gr' if split else '')
        o.append(f'<div class="bk {k}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return ''.join(o)
def big(id,left,top,w,fs,col,val,lab,labcol='#fff',sub=''):
    return (f'<div id="{id}" class="big" style="left:{left}px;top:{top}px;width:{w}px;font-size:{fs}px;color:{col}"><span class="hf-number-wheel" data-value="{val}"></span>'
            f'<div style="font-size:32px;letter-spacing:.14em;color:{labcol};margin-top:8px">{lab}</div>{sub}</div>')
def chip(id,left,top,w,txt,col,bg,bd=''):
    return f'<div id="{id}" class="chip" style="left:{left}px;top:{top}px;width:{w}px;height:58px;line-height:54px;font-size:34px;color:{col};background:{bg};{bd}">{txt}</div>'
def gift(id,left,w,h,amt,age,col):
    top=GY-h
    return (f'<div id="{id}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;left:0;top:{int(h*.22)}px;width:{w}px;height:{h-int(h*.22)}px;border-radius:10px;background:linear-gradient({col},#B07A3E);box-shadow:0 20px 50px rgba(0,0,0,.5)"></div>'
            f'<div class="lid" style="position:absolute;left:-10px;top:0;width:{w+20}px;height:{int(h*.24)}px;border-radius:8px;background:#FF5C6C;box-shadow:inset 0 -5px 0 rgba(0,0,0,.25)"></div>'
            f'<div style="position:absolute;left:{w//2-12}px;top:0;width:24px;height:{h}px;background:#FF5C6C;opacity:.9"></div>'
            f'<div style="position:absolute;left:0;width:{w}px;top:{int(h*.36)}px;text-align:center;font-weight:900;font-size:{int(w*.26)}px;color:#070B16;text-shadow:0 2px 0 rgba(255,255,255,.4)">{amt}</div>'
            f'<div style="position:absolute;left:0;width:{w}px;top:{int(h*.36)+int(w*.3)}px;text-align:center;font-weight:900;font-size:{int(w*.14)}px;color:#070B16">{age}</div></div>')
def door(id,left,w,h,col,lab,amt,amtc,people):
    top=GY-h
    ppl=''.join(f'<div style="position:absolute;left:{w//2-30*len(people)//1+60*i+0}px;top:{h-150}px;width:52px;height:120px"><div style="width:40px;height:40px;margin:0 auto;border-radius:50%;background:{c}"></div><div style="width:52px;height:72px;margin-top:6px;border-radius:26px 26px 6px 6px;background:{c}"></div></div>' for i,c in enumerate(people))
    return (f'<div id="{id}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;border-radius:14px 14px 0 0;background:linear-gradient(#26324F,#121A2E);border:6px solid {col};box-shadow:0 0 34px {col}55"></div>'
            f'<div style="position:absolute;left:{w-38}px;top:{h//2}px;width:18px;height:18px;border-radius:50%;background:#FFD166"></div>{ppl}'
            f'<div style="position:absolute;left:-40px;width:{w+80}px;top:24px;text-align:center;font-weight:900;font-size:25px;letter-spacing:.06em;color:{col}">{lab}</div>'
            f'<div style="position:absolute;left:-40px;width:{w+80}px;top:66px;text-align:center;font-weight:900;font-size:50px;color:{amtc}">{amt}</div></div>')
world=f'''
<div class="col colA" style="left:148px">{bricks(0,8,'a0',True)}{bricks(8,80,'a1',True)}</div>
<div class="col colB" style="left:598px">{bricks(0,37,'b0')}{bricks(37,53,'b1')}</div>
<div class="ylab" style="left:148px;top:1018px;color:#5EF0B0">EARLY · AT 30</div>
<div class="ylab" style="left:598px;top:1018px;color:#FFD166">LATE · AT 60</div>
{gift('gA',240,150,170,'$100K','AT 30','#8BFFD0')}
{gift('gL',640,250,280,'$500K','AT 60','#FFD166')}
{chip('yA',120,440,390,'35 YEARS TO GROW','#070B16','#5EF0B0')}
{chip('rA',200,520,230,'7% A YEAR','#fff','#3B4FA8','border:3px solid #8FA6FF;')}
{big('mA',95,280,440,110,'#5EF0B0','$100K','AT AGE 30','#fff')}
{chip('yB',600,440,330,'ONLY 5 YEARS','#fff','#FF5C6C')}
{big('mB',545,280,440,110,'#FFD166','$500K','AT AGE 60','#fff')}
<div id="chip7" class="chip" style="left:120px;top:210px;width:840px;height:62px;line-height:58px;font-size:34px;white-space:nowrap;color:#8FA6FF;border:3px solid #8FA6FF;background:rgba(7,11,22,.6)">HALF GET THEIR FIRST ONE AFTER 40</div>
<div id="ageb" style="position:absolute;left:140px;top:320px;width:800px;height:46px;border-radius:23px;background:rgba(255,255,255,.12)"><div id="agef" style="position:absolute;left:213px;top:0;width:587px;height:46px;border-radius:23px;background:linear-gradient(90deg,#8FA6FF,#FF5C6C);transform-origin:0 50%"></div>
<div style="position:absolute;left:0;top:56px;width:800px;font-weight:800;font-size:28px;color:#C9D4F5"><span style="position:absolute;left:0">AGE 25</span><span style="position:absolute;left:180px;color:#fff">40</span><span style="position:absolute;left:700px">85</span></div></div>
{big('mB2',545,560,440,104,'#FFD166','$701K','LATE $500K AT 65','#FFD166')}
<div id="tmT" class="big" style="left:1160px;top:400px;width:800px;font-size:80px;color:#fff;white-space:nowrap">ROOMMATE</div>
<div id="tmS" class="big" style="left:1160px;top:496px;width:800px;font-size:56px;color:#5EF0B0">OR LIVE ALONE?</div>
{door('dA',1300,200,330,'#8FA6FF','LIVE ALONE','$1,487','#FF5C6C',['#8FA6FF'])}
{door('dB',1640,200,330,'#5EF0B0','ROOMMATE','~$740','#5EF0B0',['#5EF0B0','#FFD166'])}
'''
BIG="const BIG=[['#t1','100'],['#t1','30'],['#t1s','500'],['#t1s','60'],['#mA','100'],['#yA','35'],['#rA','7'],['#mB','500'],['#yB','five'],['#chip7','half'],['#chip7','40'],['#mB2','700000'],['#mB2','65'],['#gapn','1'],['#gapn','100']];"
WHIP=[4.3,7.6,10.5,15.45,19.45,22.2]
C0="const C0=cam(540,760,1.0,840);"
TL='''
gsap.set('#world',C0);
gsap.set(['#yA','#rA','#mA','#yB','#mB','#chip7','#ageb','#mB2','.a0','.b0','.a1','.b1','#gapn','#gapl','#fl','#flr','#tmT','#tmS','#dA','#dB'],{opacity:0});
gsap.set('#agef',{scaleX:0});
tl.to('#mesh',{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'},0);
tl.to('.dust',{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'},0);
tl.fromTo('#world',C0,{...cam(560,730,1.16,840),duration:4.25,ease:'none',immediateRender:false},0);
tl.to('#gA',{y:'-=14',duration:.6,yoyo:true,repeat:5,ease:'sine.inOut'},0.3);
tl.to('#gL',{y:'-=12',duration:.7,yoyo:true,repeat:9,ease:'sine.inOut'},0.9);
tl.to('.ylab',{y:-8,duration:.6,yoyo:true,repeat:21,ease:'sine.inOut'},0);
tl.to('#t1',{scale:1.05,duration:.8,yoyo:true,repeat:1,ease:'sine.inOut'},0.2);
tl.to('#gA',{rotation:-6,duration:.25,yoyo:true,repeat:1},0.45);
tl.to('#gL',{rotation:5,duration:.25,yoyo:true,repeat:1},2.25);
tl.to('#t1s',{scale:1.06,duration:.4,yoyo:true,repeat:1,ease:'sine.inOut'},2.2);
tl.to('#t1x',{y:-10,duration:.3,yoyo:true,repeat:1},3.4);
out('#t1',4.1); out('#t1s',4.1); out('#t1x',4.1);
tl.to('#world',{...cam(315,760,1.15,830),duration:.6,ease:'power3.inOut'},4.3);
tl.to('#world',{...cam(300,730,1.27,830),duration:2.7,ease:'none'},4.9);
pop('#mA',4.45); wheel('#mA',4.5,.8);
tl.to('#gA .lid',{y:-120,rotation:-25,opacity:0,duration:.4,ease:'power2.out'},4.9);
tl.to('#gA',{opacity:0,scale:.6,duration:.35},5.1);
tl.fromTo('.a0',{y:-300,opacity:0},{y:0,opacity:1,duration:.3,ease:'power2.in',stagger:.05,immediateRender:false},5.1);
pop('#yA',5.2); tl.to('#yA',{scale:1.12,duration:.15,yoyo:true,repeat:1},5.6);
pop('#rA',6.8); tl.to('#rA',{y:-8,duration:.2,yoyo:true,repeat:1},7.1);
out('#mA',7.45); out('#yA',7.45); out('#rA',7.45);
tl.to('#world',{...cam(765,760,1.15,830),duration:.6,ease:'power3.inOut'},7.6);
tl.to('#world',{...cam(790,735,1.25,830),duration:2.3,ease:'none'},8.2);
pop('#mB',8.15); wheel('#mB',8.2,.8);
tl.to('#gL .lid',{y:-140,rotation:25,opacity:0,duration:.4,ease:'power2.out'},8.6);
tl.to('#gL',{opacity:0,scale:.6,duration:.35},8.8);
tl.fromTo('.b0',{y:-360,opacity:0},{y:0,opacity:1,duration:.26,ease:'power2.in',stagger:.025,immediateRender:false},8.8);
pop('#yB',9.4); tl.to('#yB',{scale:1.15,duration:.15,yoyo:true,repeat:1},9.6); tl.to('#yB',{x:'+=8',duration:.05,yoyo:true,repeat:5},9.95);
out('#mB',10.35); out('#yB',10.35);
tl.to('#world',{...cam(540,700,0.95,800),duration:.7,ease:'power3.inOut'},10.5);
tl.to('#world',{...cam(540,690,1.05,800),duration:4.2,ease:'none'},11.2);
pop('#chip7',11.15); fade('#ageb',11.4,.3);
tl.to('#agef',{scaleX:1,duration:1.2,ease:'power2.out'},12.05);
tl.to('#chip7',{scale:1.07,duration:.2,yoyo:true,repeat:1},12.1);
tl.to('#chip7',{scale:1.07,duration:.2,yoyo:true,repeat:1},14.45);
tl.to('.colA .a0',{y:-6,duration:.3,yoyo:true,repeat:3,stagger:.01},12.4);
out('#chip7',15.2); out('#ageb',15.2);
tl.to('#world',{...cam(765,780,1.2,820),duration:.6,ease:'power2.inOut'},15.45);
tl.to('#world',{...cam(765,760,1.32,820),duration:3.4,ease:'none'},16.05);
tl.fromTo('.b1',{y:-460,opacity:0},{y:0,opacity:1,duration:.28,ease:'power2.in',stagger:.06,immediateRender:false},16.5);
pop('#mB2',17.85); wheel('#mB2',17.9,.9);
tl.to('.colB .bk',{y:-5,duration:.15,yoyo:true,repeat:1,stagger:.003},18.6);
tl.to('#world',{...cam(480,750,1.02,830),duration:.7,ease:'power3.inOut'},19.45);
tl.to('#world',{...cam(480,745,1.07,830),duration:2.05,ease:'none'},20.15);
tl.to('#mB2',{scale:.75,y:-30,duration:.5},19.5);
tl.fromTo('.a1',{y:-640,opacity:0},{y:0,opacity:1,duration:.22,ease:'power2.in',stagger:.017,immediateRender:false},19.6);
fade('#gapn',20.75,.15); wheel('#gapn',20.8,.7); flash('#fl',21.0,.4); shake(21.02,1.0);
tl.to('.colA .bk',{y:-8,duration:.18,yoyo:true,repeat:1,stagger:.002},21.0);
tl.to('.colB',{opacity:.55,duration:.4},21.1);
pop('#gapl',21.1);
out('#gapn',22.05); out('#gapl',22.05); out('#mB2',22.05);
tl.to('#world',{...cam(1560,760,1.15,700),duration:.6,ease:'power3.inOut'},22.2);
tl.to('#world',{...cam(1585,745,1.24,700),duration:3.0,ease:'none'},22.8);
pop('#tmT',22.45); pop('#dA',22.6); pop('#dB',22.95); pop('#tmS',23.4);
tl.to('#dA',{y:-10,duration:.35,yoyo:true,repeat:3,ease:'sine.inOut'},23.3);
tl.to('#dB',{rotation:3,duration:.35,yoyo:true,repeat:3,ease:'sine.inOut'},23.9);
tl.to('#tmT',{y:-10,duration:.45,yoyo:true,repeat:5,ease:'sine.inOut'},22.8);
'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('whoosh',4.25),('coins',5.1),('whoosh',7.55),('coins',8.8),('whoosh',10.45),('whoosh',15.4),('coins',16.5),('whoosh',19.4),('coins',19.6),('impact',21.0),('whoosh',22.15),('ding',22.95)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':world,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust,'%%BIG%%':BIG,'%%WHIP%%':json.dumps(WHIP),'%%C0%%':C0,'%%TL%%':TL}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z0-9]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words',M[-1]['w'],[w['w'] for w in M][:12])
