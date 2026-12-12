import json,re,subprocess
A=29.47; D=29.9
W=json.load(open('/home/user/kit/match_1121/words.json')); M=[]
for w in W:
    if M and M[-1]['w']=='more.': break
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
FIX={'60k':'$60K','401k':'401(k)','none.':'none?','62k':'$62K','62k,':'$62K.','for':'4.','4800':'$4,800','2,480':'$2,480,','job':'Job','540,000.':'$540,000.','Tomorrow,':'Tomorrow:','more.':'more...'}
for w in M:
    if w['w'] in FIX: w['w']=FIX[w['w']]
COL={'$60K':'g','401(k)':'g','match':'g','$62K':'y','none?':'r','4%,':'y','4.':'g','$4,800':'g','$62K.':'y','$2,480,':'y','2,000':'b','7%.':'g','$540,000.':'y','1':'g','million.':'g','Tomorrow:':'b'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; GY=1000
def bricks(n0,n1,cls,split=False):
    o=[]
    for i in range(n0,n1):
        r,c=divmod(i,8)
        k=cls+(' gr' if split and c>=4 else '')
        o.append(f'<div class="bk {k}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return ''.join(o)
def big(id,left,top,w,fs,col,val,lab,labcol='#fff',sub=''):
    return (f'<div id="{id}" class="big" style="left:{left}px;top:{top}px;width:{w}px;font-size:{fs}px;color:{col}"><span class="hf-number-wheel" data-value="{val}"></span>'
            f'<div style="font-size:32px;letter-spacing:.14em;color:{labcol};margin-top:8px">{lab}</div>{sub}</div>')
def letter(id,left,top,hd,amt,sub,subc):
    return (f'<div id="{id}" class="letter" style="left:{left}px;top:{top}px"><div class="hd" style="background:{hd}"></div>'
            f'<div class="ln" style="top:84px;width:140px"></div><div class="ln" style="top:240px;width:180px"></div><div class="ln" style="top:260px;width:120px"></div>'
            f'<div class="amt">{amt}</div><div class="sub" style="color:{subc}">{sub}</div></div>')
def chip(id,left,top,w,txt,col,bg,bd=''):
    return f'<div id="{id}" class="chip" style="left:{left}px;top:{top}px;width:{w}px;height:58px;line-height:54px;font-size:34px;color:{col};background:{bg};{bd}">{txt}</div>'
def gift(id,left,w,h,amt,age,col):
    top=GY-h
    return (f'<div id="{id}" style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div style="position:absolute;left:0;top:{int(h*.22)}px;width:{w}px;height:{h-int(h*.22)}px;border-radius:10px;background:linear-gradient({col},#B07A3E);box-shadow:0 20px 50px rgba(0,0,0,.5)"></div>'
            f'<div style="position:absolute;left:-10px;top:0;width:{w+20}px;height:{int(h*.24)}px;border-radius:8px;background:#FF5C6C;box-shadow:inset 0 -5px 0 rgba(0,0,0,.25)"></div>'
            f'<div style="position:absolute;left:{w//2-12}px;top:0;width:24px;height:{h}px;background:#FF5C6C;opacity:.9"></div>'
            f'<div style="position:absolute;left:0;width:{w}px;top:{int(h*.36)}px;text-align:center;font-weight:900;font-size:{int(w*.26)}px;color:#070B16;text-shadow:0 2px 0 rgba(255,255,255,.4)">{amt}</div>'
            f'<div style="position:absolute;left:0;width:{w}px;top:{int(h*.36)+int(w*.3)}px;text-align:center;font-weight:900;font-size:{int(w*.14)}px;color:#070B16">{age}</div></div>')
world=f'''
<div class="col colA" style="left:148px">{bricks(0,8,'a0',True)}{bricks(8,80,'a1',True)}</div>
<div class="col colB" style="left:598px">{bricks(0,4,'b0')}{bricks(4,41,'b1')}</div>
<div class="ylab" style="left:148px;top:1018px;color:#5EF0B0">JOB A</div>
<div class="ylab" style="left:598px;top:1018px;color:#8FA6FF">JOB B</div>
{letter('ltA',200,560,'#5EF0B0','$60K','+ 401(k) MATCH','#1F9E6B')}
{letter('ltB',650,560,'#8FA6FF','$62K','NO MATCH','#FF5C6C')}
{chip('yA',95,470,170,'YOU 4%','#070B16','#FFD166')}
{chip('cA',300,470,250,'+ MATCH 4%','#070B16','#5EF0B0')}
{big('mA',95,310,440,104,'#5EF0B0','$4,800','A YEAR IN','#fff')}
{chip('yB',680,470,170,'YOU 4%','#070B16','#FFD166')}
{big('mB',545,310,440,104,'#FFD166','$2,480','A YEAR IN','#fff')}
{chip('pay',880,560,210,'+$2K PAY','#fff','#3B4FA8','border:3px solid #8FA6FF;')}
<div id="chip7" class="chip" style="left:200px;top:190px;width:640px;height:62px;line-height:58px;font-size:36px;white-space:nowrap;color:#5EF0B0;border:3px solid #5EF0B0;background:rgba(7,11,22,.6)">AGE 25 → 65 · 7% A YEAR</div>
{big('mB2',545,610,440,104,'#FFD166','$542K','JOB B AT 65','#8FA6FF')}
<div id="tmT" class="big" style="left:1160px;top:410px;width:800px;font-size:74px;color:#fff;white-space:nowrap">INHERIT EARLY</div>
<div id="tmS" class="big" style="left:1160px;top:500px;width:800px;font-size:56px;color:#FFD166">OR INHERIT MORE?</div>
{gift('gS',1390,170,170,'$100K','AT 30','#FFE08A')}
{gift('gB',1610,250,270,'$500K','AT 60','#FFD166')}
'''
BIG="const BIG=[['#t1','60'],['#t1','401'],['#t1s','62'],['#yA','4'],['#mA','4800'],['#yB','4'],['#mB','2480'],['#mB','62'],['#pay','2000'],['#chip7','25'],['#chip7','7'],['#mB2','540000'],['#mB2','65'],['#gapn','1']];"
WHIP=[4.75,10.35,16.95,25.8]
C0="const C0=cam(540,760,1.0,840);"
TL='''
gsap.set('#world',C0);
gsap.set(['#yA','#cA','#mA','#yB','#mB','#pay','#chip7','#mB2','.a0','.b0','.a1','.b1','#gapn','#gapl','#fl','#flr','#tmT','#tmS','#gS','#gB'],{opacity:0});
tl.to('#mesh',{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'},0);
tl.to('.dust',{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'},0);
tl.fromTo('#world',C0,{...cam(560,730,1.16,840),duration:4.7,ease:'none',immediateRender:false},0);
tl.to('#ltA',{y:'+=16',duration:.7,yoyo:true,repeat:21,ease:'sine.inOut'},0.7);
tl.to('#ltB',{y:'-=16',duration:.7,yoyo:true,repeat:17,ease:'sine.inOut'},3.2);
tl.to('.ylab',{y:-8,duration:.6,yoyo:true,repeat:27,ease:'sine.inOut'},0);
tl.to('#t1',{scale:1.05,duration:1.0,yoyo:true,repeat:1,ease:'sine.inOut'},0.2);
tl.to('#ltA',{rotation:-5,y:-14,duration:.3,yoyo:true,repeat:1,ease:'sine.inOut'},0.1);
tl.to('#ltB',{rotation:5,y:-14,duration:.3,yoyo:true,repeat:1,ease:'sine.inOut'},2.55);
tl.to('#t1s .r',{scale:1.15,duration:.15,yoyo:true,repeat:1},3.9);
out('#t1',4.55); out('#t1s',4.55); out('#t1x',4.55);
tl.to('#world',{...cam(315,760,1.15,830),duration:.6,ease:'power3.inOut'},4.75);
tl.to('#world',{...cam(290,735,1.28,830),duration:5.0,ease:'none'},5.35);
pop('#yA',5.95); tl.to('#yA',{scale:1.15,duration:.15,yoyo:true,repeat:1},6.25);
pop('#cA',7.4); tl.to('#ltA .sub',{scale:1.2,duration:.2,yoyo:true,repeat:1},7.5);
tl.fromTo('.a0',{y:-460,opacity:0},{y:0,opacity:1,duration:.35,ease:'power2.in',stagger:.05,immediateRender:false},7.9);
pop('#mA',8.1); wheel('#mA',8.15,1.0);
out('#mA',10.2); out('#yA',10.2); out('#cA',10.2);
tl.to('#world',{...cam(765,760,1.15,830),duration:.6,ease:'power3.inOut'},10.35);
tl.to('#world',{...cam(790,735,1.29,830),duration:6.0,ease:'none'},10.95);
pop('#yB',11.3);
tl.fromTo('.b0',{y:-460,opacity:0},{y:0,opacity:1,duration:.35,ease:'power2.in',stagger:.06,immediateRender:false},13.3);
pop('#mB',13.5); wheel('#mB',13.55,1.0);
pop('#pay',15.25); tl.to('#pay',{x:260,y:-120,rotation:12,opacity:0,duration:.8,ease:'power2.in'},16.2);
out('#mB',16.75); out('#yB',16.75);
tl.to('#world',{...cam(520,700,0.95,800),duration:.7,ease:'power3.inOut'},16.95);
tl.to('#world',{...cam(540,690,1.06,800),duration:2.6,ease:'none'},17.65);
tl.to(['#ltA','#ltB'],{y:-250,scale:.72,duration:.8,ease:'power2.inOut'},17.0);
pop('#chip7',17.2); tl.to('#chip7',{scale:1.08,duration:.2,yoyo:true,repeat:1},18.5);
tl.to(['#ltA','#ltB'],{opacity:0,duration:.4},19.4);
out('#chip7',19.6);
tl.to('#world',{...cam(765,780,1.2,820),duration:.6,ease:'power2.inOut'},19.9);
tl.to('#world',{...cam(765,760,1.32,820),duration:2.6,ease:'none'},20.5);
tl.fromTo('.b1',{y:-560,opacity:0},{y:0,opacity:1,duration:.28,ease:'power2.in',stagger:.05,immediateRender:false},19.6);
pop('#mB2',21.6); wheel('#mB2',21.65,.9);
tl.to('.colB .bk',{y:-5,duration:.15,yoyo:true,repeat:1,stagger:.004},22.3);
tl.to('#world',{...cam(480,750,1.02,830),duration:.7,ease:'power3.inOut'},23.2);
tl.to('#world',{...cam(480,745,1.06,830),duration:1.9,ease:'none'},23.9);
tl.to('#mB2',{scale:.75,y:-30,duration:.5},23.3);
tl.fromTo('.a1',{y:-640,opacity:0},{y:0,opacity:1,duration:.24,ease:'power2.in',stagger:.017,immediateRender:false},23.3);
fade('#gapn',24.6,.15); wheel('#gapn',24.65,.9); flash('#fl',25.15,.4); shake(25.17,2.0);
tl.to('.colA .bk',{y:-8,duration:.18,yoyo:true,repeat:1,stagger:.003},25.15);
tl.to('.colB',{opacity:.55,duration:.4},25.2);
pop('#gapl',25.2);
out('#gapn',25.75); out('#gapl',25.75); out('#mB2',25.75);
tl.to('#world',{...cam(1560,760,1.15,700),duration:.65,ease:'power3.inOut'},25.8);
tl.to('#world',{...cam(1590,740,1.28,700),duration:3.45,ease:'none'},26.45);
pop('#tmT',26.05); pop('#gS',26.9); pop('#gB',28.3); pop('#tmS',28.4);
tl.to('#gS',{rotation:-5,duration:.4,yoyo:true,repeat:3,ease:'sine.inOut'},27.3);
tl.to('#gB',{rotation:5,duration:.4,yoyo:true,repeat:1,ease:'sine.inOut'},28.7);
tl.to('#tmT',{y:-10,duration:.5,yoyo:true,repeat:5,ease:'sine.inOut'},26.5);
tl.to('#gB',{y:-14,duration:.35,yoyo:true,repeat:3,ease:'sine.inOut'},26.9);
'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('whoosh',4.7),('coins',7.9),('tick',8.15),('whoosh',10.3),('coins',13.3),('whoosh',16.9),('coins',19.6),('tick',21.65),('whoosh',23.15),('coins',23.3),('impact',25.15),('whoosh',25.75),('ding',28.35)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':world,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust,'%%BIG%%':BIG,'%%WHIP%%':json.dumps(WHIP),'%%C0%%':C0,'%%TL%%':TL}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z0-9]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words',M[-1]['w'])
