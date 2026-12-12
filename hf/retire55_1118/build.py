import json,re,subprocess
A=27.59; D=28.05
W=json.load(open('/home/user/kit/retire55_1118/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
COL={'600,000':'y','55':'r','65.':'g','5,100':'r','gone':'r','68.':'r','1.2':'g','million.':'g','inflation,':'r','10':'b','fewer':'b','90,':'y','$1.5':'y','Tomorrow,':'b'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; GY=1000
def bricks(n0,n1,cls=''):
    o=[]
    for i in range(n0,n1):
        r,c=divmod(i,8)
        o.append(f'<div class="bk {cls}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return ''.join(o)
X=lambda age:100+880*(age-55)/35
road=''.join(f'<div class="tick" style="left:{X(a):.0f}px"></div><div class="tl" style="left:{X(a):.0f}px;top:1076px">{a}</div>' for a in range(55,91,5))
world=f'''
<div class="col colA" style="left:123px">{bricks(0,48)}</div>
<div class="col colB" style="left:623px">{bricks(0,48)}{bricks(48,96,'gr g1')}{bricks(96,120,'gr g2')}</div>
<div class="big v6" style="left:123px;top:770px;width:334px;font-size:56px;color:#FFD166">$600K</div><div class="big v6" style="left:623px;top:770px;width:334px;font-size:56px;color:#FFD166">$600K</div>
<div class="ylab" style="left:123px;top:1018px;color:#FF5C6C">RETIRE AT 55</div>
<div class="ylab" style="left:623px;top:1018px;color:#5EF0B0">RETIRE AT 65</div>
<div id="spA" class="big" style="left:40px;top:600px;width:500px;font-size:96px;color:#FF5C6C"><span class="hf-number-wheel" data-value="$5,100"></span><div style="font-size:34px;letter-spacing:.16em;color:#fff;margin-top:8px">A MONTH</div></div>
<div id="blsA" class="chip" style="left:105px;top:770px;width:370px;height:48px;line-height:48px;font-size:24px;color:#8FA6FF;background:rgba(143,166,255,.14);border:2px solid #8FA6FF">AVG HOUSEHOLD 65+</div>
<div id="emptyA" class="stamp" style="left:110px;top:880px;width:360px;height:84px;line-height:74px;font-size:46px;color:#FF5C6C;border-color:#FF5C6C;background:rgba(7,11,22,.7)">EMPTY AT 68</div>
<div id="at65" class="chip" style="left:665px;top:604px;width:250px;height:52px;line-height:48px;font-size:30px;color:#5EF0B0;border:3px solid #5EF0B0;background:rgba(7,11,22,.6)">WORK TO 65</div>
<div id="bigB" class="big" style="left:540px;top:474px;width:500px;font-size:110px;color:#5EF0B0"><span class="hf-number-wheel" data-value="$1.2M"></span></div>
<div id="road" style="position:absolute;left:0;top:0">{road}<div style="position:absolute;left:100px;top:1060px;width:880px;height:4px;background:#8FA6FF"></div></div>
<div id="barA" class="bar" style="left:{X(55):.0f}px;top:1124px;width:880px;background:#FF5C6C">55 → 90: 35 YEARS</div>
<div id="barB" class="bar" style="left:{X(65):.0f}px;top:1174px;width:{X(90)-X(65):.0f}px;background:#8FA6FF">25 YEARS</div>
<div id="bagg"></div><div id="bag"></div><div id="bagf"></div>
<div id="tmT" class="big" style="left:1260px;top:500px;width:600px;font-size:92px;color:#fff">BUY LUNCH</div>
<div id="tmS" class="big" style="left:1260px;top:600px;width:600px;font-size:74px;color:#FFD166">OR PACK IT?</div>
<div id="tag1" class="chip" style="left:1250px;top:860px;width:170px;height:62px;line-height:58px;font-size:40px;color:#fff;background:#FF5C6C;transform:rotate(-8deg)">$15</div>
<div id="tag2" class="chip" style="left:1700px;top:860px;width:150px;height:62px;line-height:58px;font-size:40px;color:#070B16;background:#5EF0B0;transform:rotate(8deg)">$5</div>
'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('whoosh',4.35),('coins',7.0),('coins',8.9),('coins',10.4),('impact',11.76),('whoosh',12.4),('coins',13.4),('cash',15.5),('whoosh',16.9),('tick',19.45),('coins',21.3),('impact',23.0),('whoosh',24.35),('ding',25.8)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%WORLD%%':world,'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words')
