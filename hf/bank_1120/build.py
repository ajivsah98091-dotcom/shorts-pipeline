import json,re,subprocess
A=29.05; D=29.5
W=json.load(open('/home/user/kit/bank_1120/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
FIX={'25,':'25:','invested.':'invested?','65,':'65:','35,':'35:','45,':'45:','55,':'55:','Tomorrow,':'Tomorrow:','offers.':'offers...'}
for w in M:
    if w['w'] in FIX: w['w']=FIX[w['w']]
COL={'$10,000':'y','savings':'b','invested?':'g','0.39%.':'b','11,700.':'b','Invested':'g','7%,':'g','20,000.':'y','39.':'y','76.':'y','insured,':'b','drop.':'r','150,000.':'g','Tomorrow:':'b'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; GY=1000
def bricks(n0,n1,cls=''):
    o=[]
    for i in range(n0,n1):
        r,c=divmod(i,8)
        o.append(f'<div class="bk {cls}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return ''.join(o)
def big(id,left,top,w,fs,col,val,lab,labcol='#fff',sub=''):
    return (f'<div id="{id}" class="big" style="left:{left}px;top:{top}px;width:{w}px;font-size:{fs}px;color:{col}"><span class="hf-number-wheel" data-value="{val}"></span>'
            f'<div style="font-size:32px;letter-spacing:.14em;color:{labcol};margin-top:8px">{lab}</div>{sub}</div>')
def letter(id,left,top,hd,amt,sub,subc):
    return (f'<div id="{id}" class="letter" style="left:{left}px;top:{top}px"><div class="hd" style="background:{hd}"></div>'
            f'<div class="ln" style="top:84px;width:140px"></div><div class="ln" style="top:240px;width:180px"></div><div class="ln" style="top:260px;width:120px"></div>'
            f'<div class="amt">{amt}</div><div class="sub" style="color:{subc}">{sub}</div></div>')
world=f'''
<div id="vg"></div><div id="vault"></div><div id="door"></div><div id="vh"></div><div id="vv"></div><div id="vc"></div>
<div class="col colS" style="left:62px">{bricks(0,7,'s0')}{bricks(7,8,'s1')}</div>
<div class="col colB" style="left:640px">{bricks(0,7,'b0')}{bricks(7,13,'g1 gr')}{bricks(13,26,'g2')}{bricks(26,51,'g3')}{bricks(51,100,'g4')}</div>
<div class="ylab" style="left:62px;top:1018px;color:#8FA6FF">SAVINGS</div>
<div class="ylab" style="left:640px;top:1018px;color:#5EF0B0">INVESTED</div>
<div id="tagS" class="chip" style="left:170px;top:905px;width:120px;height:54px;line-height:50px;font-size:34px;color:#070B16;background:#FFD166">$10K</div>
<div id="tagB" class="chip" style="left:747px;top:905px;width:120px;height:54px;line-height:50px;font-size:34px;color:#070B16;background:#FFD166">$10K</div>
{big('spA',-10,440,480,110,'#8FA6FF','0.39%','A YEAR','#fff','<div style="font-size:24px;color:#C9D4F5;margin-top:6px">AVG SAVINGS RATE (FDIC, NOV 2026)</div>')}
<div id="age65" class="chip" style="left:150px;top:425px;width:160px;height:58px;line-height:54px;font-size:34px;color:#070B16;background:#8FA6FF">AT 65</div>
{big('spV',-10,495,480,110,'#8FA6FF','$11.7K','+$1,685 IN 40 YEARS','#fff')}
<div id="chip7" class="chip" style="left:612px;top:400px;width:390px;height:62px;line-height:58px;font-size:36px;color:#5EF0B0;border:3px solid #5EF0B0;background:rgba(7,11,22,.6)">INVESTED AT 7%</div>
{big('m1',587,480,440,104,'#FFD166','$20K','AT 35','#5EF0B0')}
{big('m2',587,460,440,104,'#FFD166','$39K','AT 45','#5EF0B0')}
{big('m3',587,440,440,104,'#FFD166','$76K','AT 55','#5EF0B0')}
<div id="ins" class="chip" style="left:95px;top:520px;width:270px;height:60px;line-height:56px;font-size:34px;color:#fff;background:#3B4FA8;border:3px solid #8FA6FF">INSURED</div>
<div id="drp" class="chip" style="left:672px;top:560px;width:270px;height:60px;line-height:56px;font-size:34px;color:#fff;background:#FF5C6C">CAN DROP</div>
<div id="tmT" class="big" style="left:1160px;top:410px;width:800px;font-size:74px;color:#fff;white-space:nowrap">TWO JOB OFFERS</div>
<div id="tmS" class="big" style="left:1210px;top:510px;width:700px;font-size:56px;color:#FFD166">WHICH PAYS MORE?</div>
{letter('ltA',1300,650,'#5EF0B0','$60K','+ 401(k) MATCH','#1F9E6B')}
{letter('ltB',1590,650,'#FFD166','$62K','NO MATCH','#C98A00')}
<div id="vsT" class="big" style="left:1530px;top:760px;width:60px;font-size:40px;color:#FF5C6C">VS</div>
'''
BIG="const BIG=[['#t1','10000'],['#t1','25'],['#tagS','10'],['#spA','039'],['#spV','11700'],['#age65','65'],['#chip7','7'],['#m1','20000'],['#m1','35'],['#m2','39'],['#m2','45'],['#m3','76'],['#m3','55'],['#gapn','150000'],['#gapl','65']];"
WHIP=[4.32,10.86,21.12,26.7]
C0="const C0=cam(527,800,1.1,900);"
TL='''
gsap.set('#world',C0);
gsap.set(['#spA','#spV','#age65','#chip7','#m1','#m2','#m3','#ins','#drp','.s1','.g1','.g2','.g3','.g4','#gapn','#gapl','#fl','#flr','#tmT','#tmS','#ltA','#ltB','#vsT','#door'],{opacity:0});
tl.to('#mesh',{'--x1':'34%','--y1':'42%','--x2':'64%','--y2':'30%','--x3':'58%','--y3':'62%',duration:D,ease:'sine.inOut'},0);
tl.to('.dust',{y:-260,x:(i)=>(i%2?40:-40),duration:D,ease:'none'},0);
tl.to('#world',{...cam(527,800,1.16,900),duration:4.2,ease:'none'},0);
tl.to('#t1',{scale:1.05,duration:1.0,yoyo:true,repeat:1,ease:'sine.inOut'},0.2);
tl.to('#t1s .b',{scale:1.15,duration:.15,yoyo:true,repeat:1},2.0);
tl.to('#tagS',{scale:1.25,duration:.15,yoyo:true,repeat:1},2.05);
tl.to('#t1s .g',{scale:1.15,duration:.15,yoyo:true,repeat:1},3.25);
tl.to('#tagB',{scale:1.25,duration:.15,yoyo:true,repeat:1},3.3);
tl.to('#vc',{rotation:180,duration:3.6,ease:'none'},0.3);
tl.to('.b0',{y:-6,duration:.2,yoyo:true,repeat:1,stagger:.03},3.3);
out('#t1',4.2); out('#t1s',4.2); out('#t1x',4.2);
tl.to('#world',{...cam(230,760,1.55,860),duration:.6,ease:'power3.inOut'},4.32);
tl.to('#world',{...cam(230,770,1.62,860),duration:2.6,ease:'none'},4.92);
tl.fromTo('#vh',{rotation:0},{rotation:180,duration:1.2,ease:'power2.inOut',transformOrigin:'50% 50%',immediateRender:false},4.6);
tl.fromTo('#vv',{rotation:0},{rotation:180,duration:1.2,ease:'power2.inOut',transformOrigin:'50% 50%',immediateRender:false},4.6);
fade('#door',5.6,.3); tl.to('#vg',{scale:1.25,duration:.5,yoyo:true,repeat:1},5.6);
pop('#spA',5.6); wheel('#spA',5.65,1.0);
out('#spA',7.25);
tl.to('#world',{...cam(230,780,1.5,860),duration:2.6,ease:'none'},7.52);
pop('#age65',7.45);
tl.fromTo('.s1',{y:-420,opacity:0},{y:0,opacity:1,duration:.5,ease:'power2.in',immediateRender:false},8.5);
pop('#spV',8.75); wheel('#spV',8.8,.9);
tl.to('.s0,.s1',{y:-5,duration:.15,yoyo:true,repeat:1,stagger:.02},9.0);
out('#spV',10.7); out('#age65',10.7);
tl.to('#world',{...cam(807,800,1.35,790),duration:.6,ease:'power3.inOut'},10.86);
tl.to('#world',{...cam(807,790,1.38,790),duration:3.6,ease:'none'},11.46);
pop('#chip7',11.4); tl.to('#chip7',{scale:1.08,duration:.2,yoyo:true,repeat:1},12.6);
out('#chip7',14.6);
tl.fromTo('.g1',{y:-560,opacity:0},{y:0,opacity:1,duration:.3,ease:'power2.in',stagger:.07,immediateRender:false},14.8);
pop('#m1',15.55); wheel('#m1',15.6,.8); out('#m1',17.05);
tl.to('#world',{...cam(807,780,1.3,800),duration:2.2,ease:'power1.inOut'},15.1);
tl.fromTo('.g2',{y:-560,opacity:0},{y:0,opacity:1,duration:.28,ease:'power2.in',stagger:.04,immediateRender:false},17.1);
pop('#m2',17.85); wheel('#m2',17.9,.7); out('#m2',19.2);
tl.to('#world',{...cam(807,760,1.22,800),duration:2.0,ease:'power1.inOut'},17.3);
tl.fromTo('.g3',{y:-560,opacity:0},{y:0,opacity:1,duration:.26,ease:'power2.in',stagger:.022,immediateRender:false},19.25);
pop('#m3',19.85); wheel('#m3',19.9,.7); flash('#fl',20.3,.22); shake(20.32,0.9);
out('#m3',21.0);
tl.to('#world',{...cam(520,780,1.1,880),duration:.7,ease:'power3.inOut'},21.12);
tl.to('#world',{...cam(520,775,1.12,880),duration:2.0,ease:'none'},21.82);
pop('#ins',21.4); tl.to('#vault',{scale:1.05,duration:.2,yoyo:true,repeat:1},21.5);
pop('#drp',22.45); tl.to('.colB',{y:30,duration:.25,yoyo:true,repeat:1,ease:'power2.inOut'},22.7); flash('#flr',22.75,.18);
out('#ins',23.75); out('#drp',23.75);
tl.to('#world',{...cam(540,760,1.0,880),duration:.8,ease:'power3.inOut'},23.85);
tl.to('#world',{...cam(540,755,1.04,880),duration:2.0,ease:'none'},24.65);
tl.fromTo('.g4',{y:-620,opacity:0},{y:0,opacity:1,duration:.24,ease:'power2.in',stagger:.014,immediateRender:false},23.9);
fade('#gapn',24.6,.15); wheel('#gapn',24.65,1.05); flash('#fl',25.72,.4); shake(25.74,2.2);
tl.to('.colB .bk',{y:-8,duration:.18,yoyo:true,repeat:1,stagger:.003},25.72);
tl.to('.colS',{opacity:.55,duration:.4},25.8);
pop('#gapl',25.95);
out('#gapn',26.6); out('#gapl',26.6);
tl.to('#world',{...cam(1560,760,1.2,700),duration:.65,ease:'power3.inOut'},26.7);
tl.to('#world',{...cam(1560,770,1.25,700),duration:2.15,ease:'none'},27.35);
pop('#tmT',26.95); pop('#ltA',27.6); pop('#vsT',27.85); pop('#ltB',27.95); pop('#tmS',28.3);
tl.to('#ltA',{rotation:-6,duration:.5,ease:'sine.inOut'},28.0); tl.to('#ltB',{rotation:6,duration:.5,ease:'sine.inOut'},28.1);
'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('whoosh',4.27),('tick',5.65),('coins',8.5),('whoosh',10.81),('coins',14.8),('coins',17.1),('coins',19.25),('whoosh',21.07),('coins',23.9),('impact',25.72),('whoosh',26.65),('ding',28.45)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':world,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust,'%%BIG%%':BIG,'%%WHIP%%':json.dumps(WHIP),'%%C0%%':C0,'%%TL%%':TL}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z0-9]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words')
