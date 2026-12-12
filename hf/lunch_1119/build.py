import json,re,subprocess
A=28.16; D=28.6
W=json.load(open('/home/user/kit/lunch_1119/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
FIX={'Invested':'Invest it','$20,000,':'Twenty,','pays?':'pays...','tomorrow,':'Tomorrow:'}
for w in M:
    if w['w'] in FIX: w['w']=FIX[w['w']]
COL={'$15':'r','$5':'g','10.':'g','$3,750':'r','$208':'g','$4,000':'b','7%,':'g','$36,000,':'y','$108,000,':'y','$254,000.':'y','lunch,':'g','Tomorrow:':'b'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; GY=1000
def bricks(n0,n1,cls=''):
    o=[]
    for i in range(n0,n1):
        r,c=divmod(i,8)
        o.append(f'<div class="bk {cls}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return ''.join(o)
world=f'''
<div id="boxl"></div><div id="box"></div><div id="bag"></div>
<div class="col colR" style="left:110px;top:-210px">{bricks(0,14,'rd r1')}</div>
<div class="col colB" style="left:690px">{bricks(0,14,'g1')}{bricks(14,43,'g2')}{bricks(43,100,'g3')}</div>
<div class="cn">$10</div><div class="cn">$10</div><div class="cn">$10</div>
<div id="tagA" class="chip" style="left:170px;top:880px;width:160px;height:62px;line-height:58px;font-size:42px;color:#fff;background:#070B16;border:3px solid #fff">$15</div>
<div id="tagB" class="chip" style="left:515px;top:900px;width:120px;height:58px;line-height:54px;font-size:38px;color:#070B16;background:#5EF0B0">$5</div>
<div class="ylab" style="left:85px;top:1018px;color:#FF5C6C">BUY</div>
<div class="ylab" style="left:408px;top:1018px;color:#5EF0B0">PACK</div>
<div id="spA" class="big" style="left:0px;top:560px;width:500px;font-size:96px;color:#FF5C6C"><span class="hf-number-wheel" data-value="$3,750"></span><div style="font-size:34px;letter-spacing:.16em;color:#fff;margin-top:8px">A YEAR ON LUNCH</div></div>
<div id="spB" class="big" style="left:560px;top:560px;width:420px;font-size:100px;color:#5EF0B0"><span class="hf-number-wheel" data-value="$208"></span><div style="font-size:34px;letter-spacing:.16em;color:#fff;margin-top:8px">FREED A MONTH</div></div>
<div id="blsC" class="chip" style="left:150px;top:500px;width:780px;padding:18px 10px;font-size:40px;line-height:1.15;color:#fff;background:rgba(143,166,255,.18);border:3px solid #8FA6FF">US HOUSEHOLDS SPEND<br><span style="color:#FFD166;font-size:70px">$4,142 A YEAR</span><br>EATING OUT <span style="font-size:24px;color:#8FA6FF">(BLS, 2025)</span></div>
<div id="chip7" class="chip" style="left:640px;top:560px;width:420px;height:64px;line-height:58px;font-size:38px;color:#5EF0B0;border:3px solid #5EF0B0;background:rgba(7,11,22,.6)">INVESTED AT 7%</div>
<div id="m1" class="big" style="left:300px;top:620px;width:440px;font-size:100px;color:#FFD166"><span class="hf-number-wheel" data-value="$36K"></span><div style="font-size:34px;letter-spacing:.16em;color:#8FA6FF;margin-top:8px">AFTER 10 YEARS</div></div>
<div id="m2" class="big" style="left:300px;top:620px;width:440px;font-size:100px;color:#FFD166"><span class="hf-number-wheel" data-value="$108K"></span><div style="font-size:34px;letter-spacing:.16em;color:#8FA6FF;margin-top:8px">AFTER 20 YEARS</div></div>
<div id="spent" class="chip" style="left:150px;top:690px;width:360px;height:64px;line-height:58px;font-size:32px;color:#fff;background:#FF5C6C">$112,500 ON LUNCH</div>
<div id="vg"></div><div id="vault"></div><div id="vh"></div><div id="vv"></div><div id="vc"></div>
<div id="tmT" class="big" style="left:1260px;top:440px;width:600px;font-size:92px;color:#fff">YOUR BANK</div>
<div id="tmS" class="big" style="left:1210px;top:540px;width:700px;font-size:60px;color:#FFD166">WHAT IT REALLY PAYS</div>
<div id="tag1" class="chip" style="left:1300px;top:960px;width:190px;height:62px;line-height:58px;font-size:40px;color:#070B16;background:#FFD166;transform:rotate(-8deg)">$10K</div>
<div id="tag2" class="chip" style="left:1640px;top:960px;width:170px;height:62px;line-height:58px;font-size:40px;color:#fff;background:#FF5C6C;transform:rotate(8deg)">?%</div>
'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('whoosh',4.9),('coins',5.35),('cash',6.45),('whoosh',8.65),('coins',9.65),('ding',11.65),('whoosh',14.45),('coins',15.65),('coins',18.55),('cash',19.7),('coins',21.0),('impact',22.72),('whoosh',25.2),('ding',26.75)]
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
