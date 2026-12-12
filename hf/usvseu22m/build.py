"""US vs EU #22 window airing (Stosslueften) - built from the S20 MOTION template."""
import json,re,subprocess
# ---------- EDIT PER VIDEO ----------
EP=22; KIT='/home/user/kit/usvseu_22'
MAP={'Warmmed':('Warmed',''),'surprise?':('surprise:','y'),'Tomorrow,':('Tomorrow:','y'),'first?':('first…','y'),'12':('12','y'),'20%':('20%','g'),
     'freezing':('freezing','b'),'Freezing':('Freezing','b'),'furnace,':('furnace,','r'),'Three':('Three','b'),'five':('five','b'),'dry.':('dry.','r'),'soaks':('soaks','g'),'wide':('wide','y')}
BRK={'winter?','steam.','day.','daily.','dry.','up.'}
WHIP=[4.2,8.95,18.3,25.15]
HUD='<div id="t1">GERMANS OPEN</div><div id="t1s" style="font-size:104px;white-space:nowrap">EVERY WINDOW</div><div id="t1u">IN <b>FREEZING</b> WINTER?</div>\n    <div id="t2">THE SURPRISE</div>'
BIG=[['#t1','germans'],['#t1s','window'],['#t1u','winter'],['#t1u','freezing'],['#tmU','three'],['#tmU','five'],['#tmUl','furnace'],['#tmD','five'],['#tmD','minutes'],['#fewD','few'],
     ['#lD','12'],['#lD','liters'],['#t2','surprise'],['#dry','dry'],['#dry','freezing'],['#hN','20'],['#hN','humid'],['#soak','soaks'],['#tmT','tomorrow'],['#teaT','month']]
KW=sorted({k for _,k in BIG if not k.isdigit()})
RENDER=r'''const pc= t<10.9?0:Math.min(1,(t-10.9)/3.1); q('#clk').textContent=hm(300*(1-pc));'''
# ---------- END EDIT ----------
A=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/voice.mp3'],capture_output=True,text=True).stdout),2); D=round(A+0.5,2)
W=json.load(open(KIT+'/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
for w in M:
    if w['w'] in BRK: w['brk']=1
    if w['w'] in MAP: w['w'],w['c']=MAP[w['w']]

WORLD="""<style>
.house{position:absolute;left:150px;top:720px;width:280px;height:280px;border-radius:10px;background:linear-gradient(#E9EEF8,#A9B6CE);box-shadow:0 0 50px rgba(120,150,255,.28)}
.roof{position:absolute;left:125px;top:590px;width:330px;height:140px;background:linear-gradient(#5B7CFA,#3D5BE0);clip-path:polygon(50% 0,100% 100%,0 100%)}
.hwin{position:absolute;left:30px;top:40px;width:110px;height:120px;border-radius:6px;background:linear-gradient(#1C2D5E,#33467E);border:8px solid #F7F9FF;box-shadow:inset 0 0 0 3px #8FA6FF}
.hwin:after{content:'';position:absolute;left:0;top:48px;width:94px;height:8px;background:#F7F9FF}
.fan{position:absolute;left:180px;top:36px;width:76px;height:76px;border-radius:50%;background:#0B1022;border:6px solid #C9D1E0}
#blade{position:absolute;left:0;top:0;width:64px;height:64px}
#blade i{position:absolute;left:27px;top:4px;width:10px;height:28px;border-radius:5px;background:#8FA6FF;transform-origin:5px 28px}
#blade i:nth-child(2){transform:rotate(90deg)}#blade i:nth-child(3){transform:rotate(180deg)}#blade i:nth-child(4){transform:rotate(270deg)}
.furn{position:absolute;left:150px;top:160px;width:110px;height:100px;border-radius:10px;background:#2A3350;border:4px solid #8FA6FF}
.furn img{position:absolute;left:25px;top:16px;width:56px;height:56px}
.puff{position:absolute;width:40px;height:40px;border-radius:50%;background:rgba(230,240,255,.6);filter:blur(4px)}
.wall{position:absolute;left:610px;top:620px;width:360px;height:380px;border-radius:10px;background:linear-gradient(#3A4670,#232C4C);box-shadow:0 0 50px rgba(120,150,255,.25)}
.sky{position:absolute;left:650px;top:660px;width:280px;height:300px;background:linear-gradient(#0A1430,#1E3A8A);overflow:hidden;border-radius:4px}
.sky i{position:absolute;width:9px;height:9px;border-radius:50%;background:#fff;opacity:.85}
.frame{position:absolute;left:642px;top:652px;width:296px;height:316px;border:8px solid #F7F9FF;border-radius:6px;perspective:700px}
.sash{position:absolute;top:0;width:140px;height:300px;border:7px solid #FFD166;background:rgba(160,190,255,.22)}
#sL{left:0;transform-origin:0 50%}#sR{left:140px;transform-origin:100% 50%}
.cold{position:absolute;height:10px;border-radius:5px;background:linear-gradient(90deg,transparent,#8FA6FF);box-shadow:0 0 12px rgba(143,166,255,.9)}
.drop{position:absolute;width:34px;height:34px;border-radius:0 50% 50% 50%;transform:rotate(45deg);background:linear-gradient(135deg,#9FD0FF,#3D7BFF);box-shadow:0 0 14px rgba(90,160,255,.8)}
#clk{position:absolute;left:880px;top:600px;width:150px;height:56px;line-height:52px;border-radius:12px;background:#0B1022;color:#5EF0B0;font:800 34px/52px ui-monospace,monospace;text-align:center;border:2px solid #5EF0B0;box-shadow:0 0 14px rgba(94,240,176,.4)}
#hyg{position:absolute;left:360px;top:660px;width:220px;height:220px;border-radius:50%;background:radial-gradient(#1A2448,#0B1022);border:8px solid #C9D1E0;box-shadow:0 0 40px rgba(94,240,176,.35)}
#hyg .arc{position:absolute;left:14px;top:14px;width:176px;height:176px;border-radius:50%;background:conic-gradient(from -120deg,#5EF0B0 0 80deg,#FFD166 80deg 160deg,#FF5C6C 160deg 240deg,transparent 240deg);-webkit-mask:radial-gradient(transparent 62%,#000 63%)}
#ndl{position:absolute;left:99px;top:30px;width:6px;height:76px;border-radius:3px;background:#F7F9FF;transform-origin:3px 76px}
#hyg b{position:absolute;left:90px;top:96px;width:24px;height:24px;border-radius:50%;background:#F7F9FF}
#air{position:absolute;left:585px;top:760px;width:70px;height:14px;border-radius:7px;background:linear-gradient(90deg,#FFB648,#8FA6FF);transform-origin:100% 50%;box-shadow:0 0 14px rgba(255,180,80,.7)}
#cal{position:absolute;left:220px;top:640px;width:260px;height:250px;border-radius:18px;background:#F7F9FF;overflow:hidden;box-shadow:0 0 40px rgba(140,170,255,.5)}
#cal .ch{height:62px;background:#FF5C6C}#cal .ch:before,#cal .ch:after{content:'';position:absolute;top:-6px;width:16px;height:40px;border-radius:8px;background:#3D5BE0}
#cal .ch:before{left:60px}#cal .ch:after{right:60px}
#cal .cd{color:#070B16;font-weight:900;font-size:96px;line-height:186px;text-align:center;letter-spacing:-.02em}
.cfl{position:absolute;top:900px;width:64px;height:64px}
</style>
<div id="roofU" class="roof"></div><div id="hU" class="house"><div class="hwin"></div><div class="fan"><div id="blade"><i></i><i></i><i></i><i></i></div></div><div class="furn"><img src="assets/e_1f525.png"></div></div>
<div class="puff p1" style="left:400px;top:770px"></div><div class="puff p2" style="left:420px;top:760px"></div><div class="puff p3" style="left:395px;top:750px"></div>
<div id="labU" class="ylab" style="left:90px"><img src="assets/e_1f1fa_1f1f8.png">USA</div>
<div id="wD" class="wall"></div><div id="skyD" class="sky">"""+''.join(f'<i style="left:{(i*53)%270}px;top:{(i*97)%290}px"></i>' for i in range(16))+"""</div>
<div id="frD" class="frame"><div id="sL" class="sash"></div><div id="sR" class="sash"></div></div>
<div class="cold c1" style="left:640px;top:740px;width:120px"></div><div class="cold c2" style="left:640px;top:800px;width:160px"></div><div class="cold c3" style="left:640px;top:860px;width:110px"></div>
<div id="labD" class="ylab" style="left:590px"><img src="assets/e_1f1e9_1f1ea.png">GERMANY</div>
<div id="tmU" class="mo" style="left:40px;top:430px;color:#8FA6FF"><span class="hf-number-wheel" data-value="3&#160;IN&#160;5"></span></div><div id="tmUl" class="pm" style="left:40px;top:528px">HOMES: FURNACE + FANS</div>
<div id="tmD" class="mo" style="left:540px;top:425px;color:#FFD166;font-size:110px"><span class="hf-number-wheel" data-value="5&#160;MIN"></span></div><div id="tmDl" class="pm" style="left:540px;top:536px">WINDOWS WIDE OPEN</div>
<div id="clk">5:00</div>
<div id="fewD" class="chip gr" style="left:640px;top:578px;width:300px">A FEW TIMES A DAY</div>
<div id="lD" class="mo" style="left:540px;top:425px;color:#5EF0B0;font-size:118px"><span class="hf-number-wheel" data-value="12&#160;L"></span></div><div id="lDl" class="pm" style="left:540px;top:545px">WATER INTO THE AIR, DAILY</div>
<div class="drop d1" style="left:700px;top:930px"></div><div class="drop d2" style="left:760px;top:950px"></div><div class="drop d3" style="left:820px;top:925px"></div><div class="drop d4" style="left:880px;top:945px"></div>
<div id="dry" class="chip" style="left:620px;top:560px;width:330px;color:#8FA6FF;border-color:#8FA6FF">FREEZING AIR = DRY</div>
<div id="hyg"><div class="arc"></div><div id="ndl"></div><b></b></div><div id="air"></div>
<div id="hN" class="mo" style="left:220px;top:520px;color:#5EF0B0"><span class="hf-number-wheel" data-value="20%"></span></div><div id="hNl" class="pm" style="left:220px;top:912px">HUMIDITY, WARMED INSIDE</div>
<div id="soak" class="chip gr" style="left:650px;top:560px;width:280px">SOAKS IT UP</div>
<div id="tease"><div id="tmT">TOMORROW</div><div id="teaT">MONTH FIRST,<br>OR DAY FIRST…</div>
  <div id="cal"><div class="ch"></div><div class="cd">11/12</div></div><img class="cfl" style="left:200px" src="assets/e_1f1fa_1f1f8.png"><img class="cfl" style="left:436px" src="assets/e_1f1e9_1f1ea.png"><div id="kq">?</div></div>"""
TL=r"""
gsap.set('#world',cam(540,820,1.15,960));
gsap.set(['.mo','.pm','.chip','#clk','#hyg','#air','.cold','.drop','.puff','#t2','#fl','#tmT','#teaT','#kq','#cal','.cfl'],{opacity:0});
gsap.set('#ndl',{rotation:75}); gsap.set('#air',{scaleX:0});
tl.to('#mesh',{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'},0);
tl.to('.dust',{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'},0);
tl.to('.sky i',{y:120,duration:D,ease:'none'},0);
tl.to('#world',{...cam(540,815,1.22,960),duration:4.1,ease:'sine.inOut'},0);
tl.to('#blade',{rotation:2400,duration:D,ease:'none'},0);
tl.to('#sL',{rotationY:-38,duration:.5,ease:'power2.out'},0.66); tl.to('#sR',{rotationY:38,duration:.5,ease:'power2.out'},0.66);
tl.to('#hU',{scale:1.04,duration:.16,yoyo:true,repeat:1,transformOrigin:'50% 100%'},2.68);
out('#t1',3.9); out('#t1s',3.9); out('#t1u',3.9);
// USA
tl.to('#world',{...cam(290,760,1.42,770),duration:.6,ease:'power3.inOut'},4.2);
tl.to('#world',{...cam(290,770,1.5,770),duration:4.1,ease:'none'},4.8);
tl.to('#labU',{scale:1.2,duration:.2,yoyo:true,repeat:1},4.4);
fade('#tmU',4.4,.15); wheel('#tmU',4.5,.8); fade('#tmUl',5.3);
tl.to('#hU .furn',{scale:1.12,duration:.18,yoyo:true,repeat:1},6.14);
tl.fromTo('.puff',{x:0,y:0,opacity:0},{x:120,y:-140,opacity:.8,duration:1.0,stagger:.25,ease:'sine.out',immediateRender:false},7.28);
// GERMANY
out(['#tmU','#tmUl'],8.85,.2); out('.puff',8.8,.15);
tl.to('#world',{...cam(790,760,1.42,770),duration:.6,ease:'power3.inOut'},8.95);
tl.to('#world',{...cam(790,770,1.5,770),duration:9.1,ease:'none'},9.55);
tl.to('#labD',{scale:1.2,duration:.2,yoyo:true,repeat:1},9.2);
fade('#tmD',10.4,.15); wheel('#tmD',10.5,.8); fade('#tmDl',11.1); fade('#clk',10.9,.2);
tl.to('#sL',{rotationY:-78,duration:.5,ease:'power3.out'},11.6); tl.to('#sR',{rotationY:78,duration:.5,ease:'power3.out'},11.6);
tl.fromTo('.cold',{x:-60,opacity:0},{x:40,opacity:.9,duration:.8,stagger:.15,repeat:2,yoyo:true,ease:'sine.inOut',immediateRender:false},11.9);
pop('#fewD',12.94);
out(['#tmD','#tmDl','#fewD','#clk'],14.15,.2);
fade('#lD',15.45,.15); wheel('#lD',15.55,1.0); fade('#lDl',16.2); flash('#fl',16.0,.3); shake(16.02,1.4);
tl.fromTo('.drop',{y:60,opacity:0},{y:-170,opacity:1,duration:1.4,stagger:.18,ease:'power2.out',immediateRender:false},14.6);
// SURPRISE
out(['#lD','#lDl'],18.2,.2); pop('#t2',18.45); out('#t2',19.4);
tl.to('#world',{...cam(620,790,1.32,860),duration:.8,ease:'power3.inOut'},18.3);
tl.to('#world',{...cam(620,785,1.36,860),duration:6.0,ease:'none'},19.1);
tl.to(['#hU','#roofU','#labU'],{opacity:0,duration:.4},18.3);
pop('#dry',20.25);
tl.fromTo('.cold',{x:-60,opacity:0},{x:40,opacity:.9,duration:.7,stagger:.12,repeat:3,yoyo:true,ease:'sine.inOut',immediateRender:false},19.5);
fade('#hyg',21.2,.3); tl.to('#air',{opacity:1,scaleX:1.6,duration:.6,ease:'power2.out'},21.5);
tl.to('#ndl',{rotation:-80,duration:1.0,ease:'power3.out'},22.3);
out('#dry',22.2,.2);
fade('#hN',22.4,.15); wheel('#hN',22.5,.8); fade('#hNl',22.9); shake(23.3,1); flash('#fl',23.3,.18);
pop('#soak',23.88);
tl.to('.drop',{x:(i)=>-(i*40),y:-250,scale:.2,opacity:0,duration:1.0,stagger:.1,ease:'power2.in'},23.95);
tl.to('#ndl',{rotation:-60,duration:.8,ease:'sine.inOut'},24.2);
// TOMORROW
out(['#hyg','#air','#hN','#hNl','#soak','.cold'],25.0,.2);
tl.to('#world',{...cam(1560,690,1.0,790),duration:.7,ease:'power3.inOut'},25.15);
tl.to('#world',{...cam(1560,700,1.08,800),duration:D-25.85,ease:'sine.out'},25.85);
pop('#tmT',25.4); pop('#cal',25.6); fade('.cfl',25.9); pop('#teaT',26.1);
tl.to('#cal',{rotation:-4,duration:.5,yoyo:true,repeat:3,ease:'sine.inOut'},26.4);
pop('#kq',27.2);
"""
vol={'whoosh':.32,'coins':.5,'tick':.45,'impact':.075,'cash':.30,'ding':.12,'flap':.296}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('flap',0.05),('whoosh',4.2),('ding',6.5),('whoosh',8.95),('ding',11.62),('ding',13.9),('impact',16.02),('whoosh',18.3),('impact',18.48),('ding',20.3),('impact',23.3),('ding',23.9),('whoosh',25.15),('ding',25.6),('impact',26.12)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':WORLD,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust,'%%TL%%':TL,'%%WHIP%%':json.dumps(WHIP),'%%EP%%':str(EP),'%%HUD%%':HUD,'%%BIG%%':json.dumps(BIG),'%%KW%%':json.dumps(KW),'%%RENDER%%':RENDER}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z0-9]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words A',A,'D',D)
