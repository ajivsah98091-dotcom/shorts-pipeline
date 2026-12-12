import json
D=27.17; A=26.72; LOOP=25.0
WH=[4.1,14.0,15.45,18.9,22.0,25.0]
dur={'whoosh':1.0,'coins':0.54,'tick':2.2,'impact':1.0,'cash':1.99,'ding':0.28,'flap':1.2}
vol={'whoosh':.32,'coins':.85,'tick':.5,'impact':.075,'cash':.30,'ding':.12,'flap':.296}
ev=[('flap',0.12),('flap',2.1),('flap',3.25),('coins',6.1),('ding',7.4),('coins',11.4),('impact',13.25),('impact',14.22),('impact',14.6),('tick',15.75),('ding',17.3),('ding',21.0),('cash',23.96),('flap',LOOP)]
ev+= [('whoosh',w-0.3) for w in WH]
out=[]
for i,(n,t) in enumerate(sorted(ev,key=lambda x:x[1])):
    d=min(dur[n],D-t-0.01)
    out.append(f'  <audio id="fx{i}" class="clip" data-start="{t:.2f}" data-duration="{d:.2f}" data-track-index="{12+i}" data-volume="{vol[n]}" src="assets/sfx_{n}.wav"></audio>')
s=open('tpl.txt').read()
words=json.load(open('/home/user/kit/mortgage_1111/words.json'))
s=s.replace('%%SFX%%','\n'.join(out)).replace('%%WORDS%%',json.dumps(words)).replace('%%WHIPS%%',','.join(map(str,WH))).replace('%%LOOP%%',str(LOOP)).replace('%%D%%',str(D)).replace('%%A%%',str(A))
open('index.html','w').write(s); print('ok',len(out))
