import sys,os,json,urllib.request
from PIL import Image, ImageSequence
A='/home/user/kit/anim'; out=sys.argv[1]; codes=sys.argv[2:]; meta={}
PX=256
for c in codes:
    src=None
    for ext in ('webp','png'):
        p=f'{A}/{c}.{ext}'
        if os.path.exists(p): src=p;break
    if not src:
        try:
            u=f'https://fonts.gstatic.com/s/e/notoemoji/latest/{c}/512.webp'; p=f'{A}/{c}.webp'; urllib.request.urlretrieve(u,p); src=p
        except Exception as e:
            u=f'https://fonts.gstatic.com/s/e/notoemoji/latest/{c}/512.png'; p=f'{A}/{c}.png'; urllib.request.urlretrieve(u,p); src=p
    im=Image.open(src); fr=[]
    durs=[]
    for f in ImageSequence.Iterator(im):
        fr.append(f.convert('RGBA').resize((PX,PX),Image.LANCZOS)); durs.append(f.info.get('duration',40))
    # resample to 25 fps
    if len(fr)>1:
        tot=sum(durs); n=max(1,int(round(tot/40))); seq=[];acc=0;idx=0;cum=[0]
        for d in durs: cum.append(cum[-1]+d)
        for k in range(n):
            t=k*40
            while idx<len(fr)-1 and cum[idx+1]<=t: idx+=1
            seq.append(fr[idx])
        fr=seq[:120]
    n=len(fr); cols=min(10,n); rows=(n+cols-1)//cols
    sh=Image.new('RGBA',(cols*PX,rows*PX),(0,0,0,0))
    for i,f in enumerate(fr): sh.paste(f,((i%cols)*PX,(i//cols)*PX))
    sh.save(f'{out}/e_{c}.png',optimize=True); meta[c]={'n':n,'cols':cols,'rows':rows}
    print(c,src.split('/')[-1],n)
json.dump(meta,open(f'{out}/emo.json','w'))
