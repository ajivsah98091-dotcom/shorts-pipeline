import json,re,subprocess
A=26.72; D=27.2
W=json.load(open('/home/user/kit/motion_mortgage/words.json')); M=[]
for w in W:
    if M and re.match(r'^[,.%]',w['w']): M[-1]['w']+=w['w']; M[-1]['e']=w['e']; continue
    M.append(dict(w))
COL={'15':'b','30':'o','$2,710':'o','$3,500,':'b','$575,000':'o','$230,000,':'b','$345,000':'r','gap.':'r','easy.':'g','ouch.':'r','twist.':'y','$400,000':'y'}
for w in M:
    if w['w'] in COL: w['c']=COL[w['w']]
PW,PH=42,26; BW,BH=40,24; GY=1000; ROOFH=70
CX={'L':290,'R':790}; JOIN={'L':83,'R':-83}   # x offset when joined
def bricks(cls,n,base_y,start=0):
    out=[]
    for i in range(n):
        r,c=divmod(i,8); x=c*PW; y=base_y-(r+1)*PH
        out.append(f'<div class="bk {cls}" data-i="{i}" style="left:{x}px;top:{y}px"></div>')
    return '\n'.join(out)
def column(k,yrs,n_int,lit):
    cx=CX[k]; left=cx-167
    hb=[]
    for i in range(48):
        r,c=divmod(i,8); cl='bk hb'+(' win' if (r,c) in lit else '')
        hb.append(f'<div class="{cl}" style="left:{c*PW}px;top:{GY-(r+1)*PH}px"></div>')
    return f'''<div id="col{k}" class="col" style="left:{left}px">
  {''.join(hb)}
  <div id="roof{k}" class="roof" style="top:{GY-6*PH-ROOFH}px"></div>
  <div id="num{k}" class="hnum" style="top:{GY-6*PH+14}px">{yrs}</div>
  <div id="tw{k}" class="tower">{bricks('ib ib'+k,n_int,GY-6*PH-ROOFH-10)}</div>
  <div id="rate{k}" class="chip" style="top:596px">{'6.6%' if k=='L' else '7.2%'} RATE</div>
  <div id="mo{k}" class="mo" style="top:644px"><span class="hf-number-wheel" data-value="{'$3,500' if k=='L' else '$2,710'}"></span></div>
  <div id="pm{k}" class="pm" style="top:728px">A MONTH</div>
  <div id="st{k}" class="stamp {'ouch' if k=='L' else 'easy'}" style="top:532px">{'OUCH' if k=='L' else 'EASY'}</div>
  <div id="int{k}" class="intn" style="top:{560 if k=='L' else 432}px"><span class="hf-number-wheel" data-value="{'$230,000' if k=='L' else '$575,000'}"></span></div>
  <div id="lab{k}" class="ylab" style="top:1012px">{yrs} YEARS</div>
</div>'''
vol={'whoosh':.32,'coins':.5,'tick':.4,'impact':.075,'cash':.30,'ding':.12,'flap':.296}
dur={n:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'assets/sfx_{n}.wav'],capture_output=True,text=True).stdout) for n in vol}
ev=[('impact',2.26),('ding',3.38),('whoosh',4.2),('tick',6.1),('ding',8.5),('whoosh',9.35),('tick',11.44),('impact',13.24),('whoosh',14.2),('coins',15.8),('coins',16.7),('coins',17.6),('coins',19.5),('coins',20.4),('impact',22.0),('tick',22.2),('impact',23.96),('whoosh',25.1)]
sfx=[]
for i,(n,t) in enumerate(ev):
    d=min(dur[n],D-t-0.01,2.0)
    sfx.append(f'<audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
dust=''.join(f'<div class="dust" style="left:{(i*197)%1080}px;top:{(i*331)%1920}px"></div>' for i in range(26))
html=open('tpl.txt').read()
R={'%%D%%':str(D),'%%A%%':str(A),'%%COLL%%':column('L','15',28,{(2,1),(2,2),(4,5)}),'%%COLR%%':column('R','30',69,{(2,5),(2,6),(4,2)}),'%%SFX%%':'\n'.join(sfx),'%%WORDS%%':json.dumps(M),'%%DUST%%':dust}
for k,v in R.items(): html=html.replace(k,v)
assert not re.findall(r'%%[A-Z]+%%',html)
open('index.html','w').write(html); print('ok',len(M),'words')
