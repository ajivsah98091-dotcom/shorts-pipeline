"""US vs EU MOTION template (S20, Ajiv 2026-11-14 "usvseu still uses old formatting, fix it").
One continuous motion world: two objects side by side (US left / EU right) on a glowing floor, camera travels US -> EU -> surprise -> TOMORROW object.
Copy folder to ~/hf/usvseu<NN>m, edit EDIT block + the OBJECTS/TL for the new topic, python3 build.py, bash job.sh."""
import json,re,subprocess
# ---------- EDIT PER VIDEO ----------
EP=19; KIT='/home/user/kit/usvseu_19m'
MAP={'Lucas':('Lukas',''),'Eco4060,':('eco 40-60,','g'),'218':('218','y'),'60':('60','b'),'80':('80','b'),'surprise?':('surprise:','y'),
     'barely':('barely','r'),'29':('29','y'),'soaks':('soaks','g'),'longer':('longer','g'),'Tomorrow,':('Tomorrow:','y'),'kettle.':('kettle…','y'),'Heating':('Heating','r')}
BRK={'machine.','Celsius.','water.','minutes.'}
WHIP=[4.45,8.75,16.2,25.45]
# frame-0 hook board (= the spoken question) + mid-video title card. Keep ids t1/t1s/t1u/t2 (TL fades them).
HUD='<div id="t1">GERMAN LAUNDRY</div><div id="t1s">3 HOURS?</div><div id="t1u">US: ABOUT <b>1</b></div>\n    <div id="t2">THE SURPRISE</div>'
# S18 no double pop: [selector, key] = caption chunks containing this number (digits only) or word are hidden while the selector is visible
BIG=[['#t1','laundry'],['#t1s','hours'],['#t1u','one'],['#tmU','60'],['#tmU','80'],['#ecD','4060'],['#tmD','218'],['#kgD','8'],['#t2','surprise'],['#stB','barely'],['#thN','29'],['#boltL','heating'],['#soak','soaks'],['#tmT','tomorrow'],['#teaT','kettle']]
KW=sorted({k for _,k in BIG if not k.isdigit()})
# per-frame JS (live counters such as the machine LCDs); t = current time in s
RENDER=r'''q('#lcdU').textContent= t<4.9?'1:00':(t<8.3?hm(80*(t-4.9)/3.4):'END');
  const pd= t<9.5?1:(t<24.4?0.3*(t-9.5)/14.9:Math.min(1,0.3+0.7*(t-24.4)/1.0));
  q('#lcdD').textContent= t<9.5?'3:38':hm(218*pd);'''
# ---------- END EDIT ----------
A=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/voice.mp3'],capture_output=True,text=True).stdout),2); D=round(A+0.5,2)
W=json.load(open(KIT+'/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
for w in M:
    if w['w'] in BRK: w['brk']=1
    if w['w'] in MAP: w['w'],w['c']=MAP[w['w']]
def mach(k,x,flag,lab):
    return f'''<div id="m{k}" class="mach m{k}" style="left:{x-150}px;top:640px">
  <div class="mtop"><div class="knob" id="kn{k}"></div><div class="lcd" id="lcd{k}">0:00</div></div>
  <div class="door"><div class="drum"><div class="water" id="wa{k}"></div><div class="clothes" id="cl{k}"><i></i><i></i><i></i><i></i></div><div class="glass"></div></div></div>
  <svg class="ring" viewBox="0 0 250 250"><circle cx="125" cy="125" r="118" class="rbg"/><circle id="rg{k}" cx="125" cy="125" r="118" class="rfg rfg{k}"/></svg>
</div>
<div id="lab{k}" class="ylab" style="left:{x-200}px"><img src="assets/{flag}">{lab}</div>'''
WORLD=mach('U',290,'e_1f1fa_1f1f8.png','USA')+mach('D',790,'e_1f1e9_1f1ea.png','GERMANY')+'''
<div id="tmU" class="mo" style="left:40px;top:430px;color:#8FA6FF"><span class="hf-number-wheel" data-value="60–80"></span></div><div id="tmUl" class="pm" style="left:40px;top:528px">MINUTES</div>
<div id="dnU" class="stamp grn" style="left:185px;top:560px">DONE</div>
<div id="ecD" class="chip gr" style="left:670px;top:470px">ECO 40-60</div>
<div id="tmD" class="mo" style="left:540px;top:425px;color:#FFD166;font-size:110px"><span class="hf-number-wheel" data-value="218"></span></div><div id="tmDl" class="pm" style="left:540px;top:528px">MINUTES ALLOWED</div>
<div id="kgD" class="chip" style="left:670px;top:578px">8 KG LOAD</div>
<div id="stB" class="stamp red" style="left:625px;top:540px">BARELY HEATS</div>
<div id="th"><div class="tube"><div id="mer"></div></div><div class="bulb"></div><div id="hot"><span>HOT WASH 60°C</span></div></div>
<div id="thN" class="mo" style="left:230px;top:700px;width:240px;color:#FFD166"><span class="hf-number-wheel" data-value="29°C"></span></div><div id="thNl" class="pm" style="left:200px;top:800px;width:300px">MAX IN ONE TEST</div>
<div id="bolt"><div id="bz"></div><div id="xx"><i></i><i></i></div></div><div id="boltL" class="chip red2" style="left:210px;top:905px;width:320px">HEATING = POWER</div>
<div id="soak" class="chip gr" style="left:660px;top:540px;width:260px">SOAKS LONGER</div>
<div id="tease"><div id="tmT">TOMORROW</div><div id="teaT">THE SLOW<br>AMERICAN KETTLE…</div>
  <div id="ket"><div class="kbody"></div><div class="kspout"></div><div class="khand"></div><div class="kbase"></div><img class="kflag" src="assets/e_1f1fa_1f1f8.png"></div>
  <div class="steam s1"></div><div class="steam s2"></div><div class="steam s3"></div><div id="kq">?</div></div>'''
TL=r'''
gsap.set('#world',cam(540,820,1.15,960));
gsap.set(['.mo','.pm','.chip','.stamp','#th','#bolt','#xx','#t2','#fl','#tmT','#teaT','#kq'],{opacity:0});
gsap.set('#mer',{scaleY:0}); gsap.set('#waD',{height:70});
tl.to('#mesh',{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'},0);
tl.to('.dust',{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'},0);
tl.to('#world',{...cam(540,815,1.22,960),duration:4.4,ease:'sine.inOut'},0);
tl.to('#clU',{rotation:2600,duration:8.4,ease:'none'},0);            // US drum: fast spin until done
tl.to('#clD',{rotation:900,duration:D,ease:'none'},0);               // DE drum: slow tumble all video
tl.to('#mU',{scale:1.05,duration:.16,yoyo:true,repeat:1,transformOrigin:'50% 100%'},0.66);
tl.to('#mD',{scale:1.05,duration:.16,yoyo:true,repeat:1,transformOrigin:'50% 100%'},1.4);
out('#t1',4.15); out('#t1s',4.15); out('#t1u',4.15);
// USA
tl.to('#world',{...cam(290,760,1.42,770),duration:.6,ease:'power3.inOut'},4.45);
tl.to('#world',{...cam(290,770,1.5,770),duration:3.7,ease:'none'},5.05);
tl.to('#labU',{scale:1.2,duration:.2,yoyo:true,repeat:1},4.8);
fade('#tmU',6.85,.15); wheel('#tmU',7.0,.9); fade('#tmUl',7.6);
tl.fromTo('#rgU',{strokeDashoffset:741},{strokeDashoffset:0,duration:3.4,ease:'power1.in',immediateRender:false},4.9);
pop('#dnU',8.2); tl.fromTo('#dnU',{rotation:-12},{rotation:-5,duration:.4,ease:'back.out(3)',immediateRender:false},8.2);
// GERMANY
out(['#tmU','#tmUl','#dnU'],8.7,.2);
tl.to('#world',{...cam(790,760,1.42,770),duration:.6,ease:'power3.inOut'},8.75);
tl.to('#world',{...cam(790,770,1.5,770),duration:7,ease:'none'},9.35);
tl.to('#labD',{scale:1.2,duration:.2,yoyo:true,repeat:1},8.95);
pop('#ecD',10.2);
tl.fromTo('#rgD',{strokeDashoffset:741},{strokeDashoffset:520,duration:6.5,ease:'none',immediateRender:false},9.5);
out('#ecD',12.6,.2);
fade('#tmD',12.75,.15); wheel('#tmD',12.85,1.2); fade('#tmDl',13.6); flash('#fl',13.95,.3); shake(13.97,1.4);
pop('#kgD',14.76);
// SURPRISE
out(['#tmD','#tmDl','#kgD'],16.1,.2); pop('#t2',16.3); out('#t2',17.25);
tl.to('#world',{...cam(620,790,1.32,860),duration:.8,ease:'power3.inOut'},16.2);
tl.to('#world',{...cam(620,785,1.36,860),duration:6.2,ease:'none'},17.0);
tl.to(['#mU','#labU'],{opacity:0,duration:.4},16.2);
pop('#stB',17.4); tl.fromTo('#stB',{rotation:10},{rotation:4,duration:.4,ease:'back.out(3)',immediateRender:false},17.4);
fade('#th',18.3,.3);
tl.to('#mer',{scaleY:.48,duration:1.4,ease:'power2.out'},19.4);
fade('#thN',20.6,.15); wheel('#thN',20.7,.8); fade('#thNl',21.3); shake(20.85,1); flash('#fl',20.85,.18);
// WHY: heating = power -> soak longer
out(['#th','#thN','#thNl','#stB'],22.55,.25);
pop('#bolt',22.74); fade('#boltL',23.0);
pop('#xx',23.5); tl.to('#bz',{opacity:.35,duration:.3},23.55);
pop('#soak',24.5); tl.to('#waD',{height:150,duration:1.0,ease:'power2.out'},24.5);
tl.to('#rgD',{strokeDashoffset:0,duration:1.0,ease:'power2.inOut'},24.4);
tl.to('#world',{...cam(760,780,1.35,860),duration:.9,ease:'power2.inOut'},24.5);
// TOMORROW
out(['#bolt','#boltL','#soak'],25.4,.2);
tl.to('#world',{...cam(1560,690,1.0,790),duration:.7,ease:'power3.inOut'},25.45);
tl.to('#world',{...cam(1560,700,1.08,800),duration:D-26.15,ease:'sine.out'},26.15);
pop('#tmT',25.75); pop('#teaT',27.2);
tl.fromTo('.steam',{y:0,opacity:0},{y:-140,opacity:.8,duration:1.2,stagger:.35,repeat:1,ease:'sine.out',immediateRender:false},26.1);
pop('#kq',28.1);
'''
vol={'whoosh':.32,'coins':.5,'tick':.45,'impact':.075,'cash':.30,'ding':.12,'flap':.296}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('flap',0.05),('whoosh',4.45),('tick',7.0),('ding',8.2),('whoosh',8.75),('ding',10.2),('tick',12.85),('impact',13.97),('ding',14.76),('whoosh',16.2),('impact',17.4),('tick',19.4),('impact',20.85),('ding',22.74),('impact',23.5),('ding',24.5),('whoosh',25.45),('ding',25.75),('impact',27.2)]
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
