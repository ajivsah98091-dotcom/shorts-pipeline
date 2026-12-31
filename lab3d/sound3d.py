"""sound3d: the sound of a 3D video = voice + the real sound of what the picture shows. No music, no clap, no whoosh, no ding (Ajiv, 2026-12-26).
spec.json   "beds": [[0,"street",1],[12.4,"warehouse",1],...]   the place you are in: one from second 0, a new one exactly at every cut to another place
            "sfx":  [["wood_heavy",2.41,1],["pour",19.3,.8,{"dur":2.2}],["stone",3.0,1,{"pitch":.6}]]   name, the second of the contact in the picture, volume, options
scene.py    snd("wood_heavy",2.41,1) right beside the movement (best: the time stands in one variable), walk(...,step="step_wood") puts every footstep by itself
python3 sound3d.py list                      all names
python3 sound3d.py check <episode>           after scene.py, before the render
python3 sound3d.py mix <episode> <frames folder or -> <out.wav> <seconds>   only the sound
Every sound is brought to the same loudness first, so volume 1 = clearly heard under the voice, .5 = small, 1.6 = the big moment."""
import json,os,sys,glob,re,subprocess
import numpy as np
ROOT=os.path.dirname(os.path.abspath(__file__)); D=ROOT+"/sounds/"; SR=44100
BANNED={"impact":"wood_heavy, metal_heavy, stone, thud (what really hits what?)","whoosh":"nothing, or the thing that moves: cloth, leaves, car_pass, swim","ding":"nothing, or bell, metal_ring, glass","tick":"clock, latch, pen, coin (only if you see it)","riser":"nothing","cash":"coins, coin_bag, paper_money","buzzer":"nothing","bills":"paper_money"}
# name: files (* = all variants, they take turns), what
HIT=dict(step_stone="footstep_concrete_*",step_wood="footstep_wood_*",step_grass="footstep_grass_*",step_snow="footstep_snow_*",step_carpet="footstep_carpet_*",step_gravel="footstep0*",
 wood_light="impactWood_light_*",wood="impactWood_medium_*",wood_heavy="impactWood_heavy_*",plank="impactPlank_medium_*",metal_light="impactMetal_light_*",metal="impactMetal_medium_*",metal_heavy="impactMetal_heavy_*",metal_plate="impactPlate_medium_*",metal_plate_heavy="impactPlate_heavy_*",tin="impactTin_medium_*",metal_ring="impactBell_heavy_*",clang="clang-*",pot="metalPot*",
 stone="impactMining_*",thud="impactSoft_heavy_*",thud_soft="impactSoft_medium_*",ground="ground_slam-*",fist="impactPunch_medium_*",glass_light="impactGlass_light_*",glass="impactGlass_medium_*",glass_heavy="impactGlass_heavy_*",china="porcelain-*",dishes="dishes-*",ice="ice-*",
 door_open="doorOpen_*",door_close="doorClose_*",creak="creak*",latch="metalLatch*",click="metalClick*",unlock="unlock-*",lever="lever-*",gate="gate-2",chain="chain-*",wrench="wrench-2",hammer="hammer-*",chop="wood_chop-*",saw="sawing-1",drill="drill-*",dig="dig-1",knife="knifeSlice*",scissors="scissors-*",zipper="zipper-1",
 paper="paper-*",page="bookFlip*,page_turn-*",book_close="bookClose*",book_put="bookPlace*",pen="pencil-*",typewriter="typewriter-*",camera="camera-2,camera-3",plastic="plastic-*",cloth="cloth[1-4]",leather="handleSmallLeather*",bag_drop="dropLeather*",belt="beltHandle*",
 coins="handleCoins*",coin="chip-lay-*",coin_stack="chips-stack-*",coin_bag="chips-handle-*",coins_hit="chips-collide-*",card="card-place-*",card_slide="card-slide-*",card_shuffle="card-shuffle",cards_fan="card-fan-*",paper_money="card-shove-*",dice="dice-throw-*",
 splash="splash-[1245]",splash_big="splash-3",drip="drip-2",swim="swim-1",bubbles="bubbles-[235]",wave="ocean_wave-*",spray="spray-2",leaves="leaves-*",twig="twig_snap-*",thunder="thunder-1",match="matchstick-*",lighter="lighter-[34]",steam="hiss-*",steam_whistle="steam_whistle-*",
 car_start="car_start-1",brake="tire_skid-[123]",horn="car_horn-1",car_crash="car_crash-*",bike_bell="bicycle_bell-1",doorbell="doorbell-1",bell="bell-*",phone="phone_ring-3",clock="clock_tick-[34]",gavel="gavel-1",trumpet="trumpet-*",drum="drum-*",breath="breath-[12]",drink="drink-*",eat="eat-*",
 bird="bird-[45]",seagull="seagull-[2345]",crow="crow-1",dog="dog-*",cat="cat-*",cow="cow-1",sheep="sheep-*",pig="pig-[1-4]",horse="horse-1",chicken="chicken-[123]",rooster="rooster-4",duck="duck-1",frog="frog-*",wings="wing_flap-*",squish="squish-*",sprinkle="sprinkle-1")
# long sounds: loop as long as "dur" says (sfx) or as long as the place lasts (beds)
RUN=dict(street="traffic-1,traffic-3",street_quiet="traffic-4",traffic_near="traffic-5",crowd="crowd-1",forest="forest-3",forest_birds="forest-2",birds="bird-2",night="crickets-2",wind="wind-4",rain="rain-1",rain_heavy="rain-2",river="water_flow-2",stream="water_flow-3",water_pour="water_flow-1",pour="pour-2",fire="campfire-1",fire_near="campfire-2",fridge="fridge-1",machine="generator-2",motor="fridge-2",airplane="airplane-1",helicopter="helicopter-3",sizzle="frying_sizzle-2",boil="cooking-1",cooking="cooking-3",typing="typing-1",siren="siren-1",electric="electric-1",sawing="sawing-2",bees="bee-4",bubbles_run="bubbles-1",drips="drip-1",steam_run="spray-2",
 room="@room",warehouse="@warehouse",cave="@cave",underwater="@underwater",sea="@sea",sea_far="@sea_far",shore="@shore",wind_soft="@wind_soft",snow_wind="@snow_wind",engine="@engine",truck="@truck",car_inside="@car_inside",boat_wood="@boat_wood")
for _n,_e in (json.load(open(D+"extra.json")) if os.path.exists(D+"extra.json") else {}).items(): (HIT if _e["kind"]=="hit" else RUN)[_n]=_e["files"]      # new real sounds from sfx_find.py (Openverse CC0, earshot)
PASS=("car_pass","truck_pass"); rng=np.random.default_rng(5); _f={}
def load(f):
    if f not in _f: _f[f]=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",D+f+".mp3","-af","highpass=f=45","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(np.float64)
    return _f[f]
def files(p): return sorted({os.path.basename(x)[:-4] for q in p.split(",") for x in glob.glob(D+q+".mp3")})
def rms(x): return float(np.sqrt(np.mean(x*x)+1e-14))
def loud(x,w=.05):
    k=max(1,int(w*SR)); n=max(1,len(x)//k); return max(rms(p) for p in np.array_split(x,n))
def noise(n,lo,hi,slope=1.0):
    X=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); g=1/np.maximum(f,20)**slope; g*=1/(1+(lo/np.maximum(f,1))**4)*1/(1+(f/hi)**4); x=np.fft.irfft(X*g,n); return x/rms(x)
def slow(n,every,lo,hi):
    k=int(n/SR/every)+3; p=rng.uniform(lo,hi,k); t=np.arange(n)/SR/every; i=t.astype(int); u=t-i; u=u*u*(3-2*u); return p[i]*(1-u)+p[i+1]*u
def pitch(x,p): return x if abs(p-1)<1e-3 else np.interp(np.arange(0,len(x)-1,p),np.arange(len(x)),x)
def loop(x,n,cf=.35):
    c=min(int(cf*SR),len(x)//3); out=np.zeros(n+len(x)); t=0; w=np.sin(np.linspace(0,np.pi/2,c)); y=x.copy(); y[:c]*=w; y[-c:]*=w[::-1]
    while t<n: out[t:t+len(y)]+=y; t+=len(y)-c
    return out[c:n+c] if n+c<=len(out) else out[:n]
def scatter(n,names,every,vol,p=(1,1),lp=None):
    """single recorded sounds, spread over the time by chance"""
    out=np.zeros(n+6*SR); t=rng.uniform(0,every)
    while t*SR<n: x=pitch(load(names[rng.integers(len(names))]),rng.uniform(*p)); a=int(t*SR); m=len(out)-a; out[a:a+len(x)]+=x[:m]/loud(x)*vol*rng.uniform(.5,1); t+=rng.uniform(.6,1.4)*every
    out=out[:n]
    if lp: X=np.fft.rfft(out); f=np.fft.rfftfreq(n,1/SR); out=np.fft.irfft(X/(1+(f/lp)**4),n)
    return out
def built(k,n):
    N=max(n,SR)
    if k=="room": x=noise(N,60,900,1.1)
    elif k=="warehouse": x=noise(N,45,420,1.0)*slow(N,3,.8,1.1)+scatter(N,files("creak*"),7,.5,(.5,.6),900)
    elif k=="cave": x=noise(N,45,300,1.0)+scatter(N,files("drip-2"),4,1.0,(.7,1.0))
    elif k=="underwater": x=noise(N,40,260,.8)*slow(N,1.6,.7,1.2)+scatter(N,files("bubbles-[1235]"),2.2,1.1,(.55,.85),1400)
    elif k in("sea","sea_far","shore"):
        x=noise(N,120,2600 if k!="sea_far" else 700,.75)*slow(N,1.3 if k!="shore" else 2.8,.35,1.25); x+=scatter(N,files("ocean_wave-*"),1.5 if k=="sea" else 3.2,{"sea":1.5,"sea_far":.5,"shore":2.4}[k],(.75,1.0),None if k!="sea_far" else 900)
    elif k in("wind_soft","snow_wind"): x=noise(N,90,650 if k=="wind_soft" else 1500,.7)*slow(N,1.7,.35,1.3)
    elif k in("engine","truck","car_inside"):
        p={"engine":.8,"truck":.5,"car_inside":.42}[k]; x=loop(pitch(load("generator-2"),p),N); x/=rms(x); X=np.fft.rfft(x); f=np.fft.rfftfreq(N,1/SR); x=np.fft.irfft(X/(1+(f/{"engine":2200,"truck":1300,"car_inside":320}[k])**4),N); x=x/rms(x)+.35*noise(N,60,1200 if k!="car_inside" else 500,.8)
    elif k=="boat_wood": x=scatter(N,files("creak*"),1.6,1,(.6,.85))+scatter(N,files("ocean_wave-*"),1.1,.7,(1,1.3))
    return x[:n] if len(x)>=n else np.pad(x,(0,n-len(x)))
def run(name,n,p=1.0):
    q=RUN[name]
    if q[0]=="@": x=built(q[1:],int(n*p)+2); x=pitch(x,p)[:n]
    else: fs=files(q); x=loop(pitch(load(fs[0]),p),n)
    return x/max(rms(x),1e-9)
def edge(x,a,b):
    a,b=min(len(x),int(a*SR)),min(len(x),int(b*SR))
    if a: x[:a]*=np.linspace(0,1,a)
    if b: x[-b:]*=np.linspace(1,0,b)
    return x
turn={}
def passing(name,o):   # a car or truck drives past: louder, then the pitch falls; the given second is the moment it is nearest
    L=o.get("dur",2.6); n=int(L*SR); t=np.linspace(-1,1,n); base=run("traffic_near" if name=="car_pass" else "truck",int(n*1.4)); sp=1.10-.20/(1+np.exp(-t*7)); x=np.interp(np.cumsum(sp),np.arange(len(base)),base); return x/(1+(t*3.2)**2)*np.minimum(1,(1-np.abs(t))*6)/1.0,n//2
def hit(name,o):
    if name in PASS: return passing(name,o)
    fs=files(HIT[name]); i=o.get("n",turn.get(name,0)); turn[name]=i+1; x=pitch(load(fs[i%len(fs)]).copy(),o.get("pitch",1)*rng.uniform(.97,1.03))
    if "dur" in o: x=edge(x[:int(o["dur"]*SR)],0,.08)
    x=x/loud(x); k=int(.02*SR); e=np.array([rms(x[j:j+k]) for j in range(0,max(1,len(x)-k),k//2)]); on=int(np.argmax(e>.45*e.max()))*(k//2)   # the contact itself, not the file's first sample, falls on the given second
    return x,on
def check(sp,ev,dur):
    bad=[]
    for k in("music","music_vol","sfx_vol"):   # left over from older texts: harmless, there is no music any more
        if k in sp: print(f'note: "{k}" in spec.json is ignored, no background music since 2026-12-26')
    B=sp.get("beds",[])
    if not B or B[0][0]>0: bad.append('no "beds" from second 0: say in which place we are, for example "beds":[[0,"street",1],[12.4,"warehouse",1]]')
    for t,n,*_ in B:
        if n not in RUN: bad.append(f'unknown bed "{n}" at {t} s')
    for e in ev:
        if e[0] in BANNED and e[0] not in HIT: bad.append(f'"{e[0]}" at {e[1]} s is an artificial sound. Use instead: {BANNED[e[0]]}')
        elif e[0] not in HIT and e[0] not in RUN and e[0] not in PASS: bad.append(f'unknown sound "{e[0]}" at {e[1]} s, see: python3 lab3d/sound3d.py list')
        elif not 0<=e[1]<dur: bad.append(f'"{e[0]}" at {e[1]} s is outside of the video ({dur:.1f} s)')
        elif e[0] in RUN and "dur" not in (e[3] if len(e)>3 else {}): bad.append(f'"{e[0]}" at {e[1]} s is a long sound and needs {{"dur": seconds}}')
    return bad
def mix(E,dur,out,extra=()):
    """voice + places + events -> out.wav; returns (events, gaps)"""
    sp=json.load(open(E+"/spec.json")); ev=sorted([list(e) for e in list(sp.get("sfx",[]))+list(extra)],key=lambda e:e[1]); bad=check(sp,ev,dur)
    if bad: sys.exit("QA3D: FAIL sound\n - "+"\n - ".join(bad))
    n=int(dur*SR); v=np.zeros(n)
    front=sp.get("front")   # spec.json "front":1 = narrator always clearly in front, also on a phone speaker (Ajiv, 2026-12-27): less deep bass, more speech range, even loudness, background far down while he speaks
    af="highpass=f=85,equalizer=f=140:t=q:w=1:g=-3,equalizer=f=2600:t=q:w=.8:g=4,equalizer=f=4500:t=q:w=1:g=2,acompressor=threshold=-24dB:ratio=3:attack=8:release=120" if front else "anull"
    if os.path.exists(E+"/voice.mp3"): a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",E+"/voice.mp3","-af",af,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)[:n]; v[:len(a)]=a
    k=int(.05*SR); en=np.array([rms(v[i:i+k]) for i in range(0,n,k)]); act=en>.1*max(en.max(),1e-6)
    if en.max()>1e-4: v*=.14/np.sqrt(np.mean(en[act]**2))
    if front and en.max()>1e-4:   # same loudness in the range a phone can play (300 Hz and up), whatever the voice: .12
        X=np.fft.rfft(v); X[np.fft.rfftfreq(n,1/SR)<300]=0; h=np.fft.irfft(X,n); v*=min(1.8,.12/np.sqrt(np.mean(np.concatenate([h[i*k:(i+1)*k] for i in np.where(act)[0]])**2)))
    d=np.convolve(np.pad(act.astype(float),(3,3),"edge"),np.ones(7)/7,"valid"); d=np.interp(np.arange(n),np.arange(len(d))*k+k/2,d) if en.max()>1e-4 else np.zeros(n)   # 1 while somebody speaks
    bed=np.zeros(n); B=sp["beds"]; c=int(.06*SR)
    for i,(t,name,*vol) in enumerate(B):
        a=int(t*SR); b=int((B[i+1][0] if i+1<len(B) else dur)*SR); b=min(n,b+c); x=run(name,b-a); bed[a:b]+=edge(x,.06 if a else .02,.06 if b<n else .4)*.030*(vol[0] if vol else 1)
    CL=[]; fx=np.zeros(n+20*SR); on=np.zeros(int(dur*10)+1,bool)
    for e in ev:
        o=e[3] if len(e)>3 else {}; vol=e[2] if len(e)>2 else 1
        if e[0] in RUN: x=edge(run(e[0],int(o["dur"]*SR),o.get("pitch",1)),o.get("in",.12),o.get("out",.25))*.062*vol; a=int(e[1]*SR); L=o["dur"]
        else: x,s=hit(e[0],o); x=x*.12*vol; a=int(e[1]*SR)-s; L=max(.3,min(1.0,len(x)/SR))
        if a<0: x=x[-a:]; a=0
        fx[a:a+len(x)]+=x; CL.append((e[0],a,x)); on[int(e[1]*10):int((e[1]+L)*10)+1]=True
    mu=np.zeros(n)
    if sp.get("own_music"):   # TEST since 2026-12-26: a track made for this one story, "own_music":["music.mp3",1]; volume 1 = quiet, under the real sounds; softer while somebody speaks
        a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",E+"/"+sp["own_music"][0],"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)[:n].astype(np.float64); mu[:len(a)]=a/max(rms(a),1e-9)*.050*sp["own_music"][1]; mu=edge(mu,0,.15)*(1-.45*d)
    q=sp.get("bg",1)   # spec.json "bg":0.42 = all real sounds quieter against the voice
    bed*=q; fx=edge(fx[:n],0,.25)*q; y=v+bed*(1-(.70 if front else .35)*d)+fx*(1-(.60 if front else .30)*d)+mu; y=np.tanh(y*1.0/.9)*.9
    subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-14:TP=-1.5,aresample=44100","-ac","2",out],input=y.astype(np.float32).tobytes(),check=True)
    gaps=[]; a=None
    for i,q in enumerate(list(on)+[True]):
        if not q and a is None: a=i
        if q and a is not None:
            if i-a>=18: gaps.append((a/10,i/10))
            a=None
    hear(CL,v+bed*(1-(.70 if front else .35)*d)+mu,d,q*(1-(.60 if front else .30)),q,n)
    lv=lambda x:20*np.log10(max(rms(x),1e-6)); st=np.array([lv((bed+fx)[i*SR:(i+1)*SR]) for i in range(int(dur))])
    print(f"SOUND: {len(ev)} sounds, {len(B)} places, {"own music" if sp.get("own_music") else "no music"}; quietest second without the voice {st.min():.0f} dB; "+("seconds with only the background: "+", ".join(f"{a:.1f}-{b:.1f}" for a,b in gaps) if gaps else "something can be heard happening in every moment")); return ev,gaps
def hear(CL,rest,d,g1,g0,n):
    """which sounds are drowned by the voice and the place? (hearing model of Clipwing real-sfx, MIT) Only a hint, never an error"""
    try:
        sys.path.insert(0,ROOT+"/vendor"); import maskmodel as K; K.SR=SR; two=lambda x:np.repeat(np.asarray(x,np.float32)[:,None],2,1)
        C=[dict(id=i,label=k,start=a/SR,wav=two(x[:SR]*(g1 if d[min(a,n-1)]>.5 else g0))) for i,(k,a,x) in enumerate(CL) if a<n]; R=K.analyse(C,n/SR,original=two(rest)); bad=[r for r in R if r["margin_db"]<0]
        print(f"AUDIBLE: {len(R)-len(bad)} of {len(R)} sounds can be heard"+("; HARD TO HEAR: "+", ".join(f"{r['label']} {r['start']:.1f} s ({r['margin_db']:+.0f} dB)" for r in bad[:14])+" -> louder, 0.1 to 0.3 s into a pause of the voice if the picture allows it, or leave it out" if bad else ""))
    except Exception as x: print("AUDIBLE: not checked,",repr(x)[:120])
def sheet(E,ev,vid,dur,out,cuts=()):
    """one picture per second with the sounds of that second: does every sound match what you see?"""
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype((glob.glob("/usr/share/fonts/**/Inter-Bold.otf",recursive=True)+glob.glob("/usr/share/fonts/**/DejaVuSans-Bold.ttf",recursive=True))[0],15); sp=json.load(open(E+"/spec.json")); N=int(np.ceil(dur)); C=10; w,h=176,313; H=h+128; im=Image.new("RGB",(C*w,((N+C-1)//C)*H),"white"); d=ImageDraw.Draw(im)
    for s in range(N):
        g=[e for e in ev if s<=e[1]<s+1]; t=(g[0][1]+.04 if g else s+.5); r=subprocess.run(["ffmpeg","-v","error","-ss",f"{min(t,dur-.1):.2f}","-i",vid,"-frames:v","1","-vf",f"scale={w-6}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout; x,y=(s%C)*w,(s//C)*H
        if len(r)==(w-6)*h*3: im.paste(Image.frombytes("RGB",(w-6,h),r),(x+3,y))
        b=[q for q in sp["beds"] if q[0]<=t][-1][1]; d.text((x+4,y+h+3),f"{s} s  ~{b}"[:21],font=f,fill=(120,120,120))
        for i,e in enumerate(g[:5]): d.text((x+4,y+h+21+i*18),f"{e[1]:.2f} {e[0]}"[:21],font=f,fill=(180,20,20) if i==0 else (20,20,20))
        if len(g)>5: d.text((x+4,y+h+111),f"+{len(g)-5} more",font=f,fill=(20,20,20))
    im.save(out,quality=85)
if __name__=="__main__":
    if sys.argv[1:2]==["list"]:
        miss=[k for k,p in {**HIT,**RUN}.items() if p[0]!="@" and not files(p)]
        print("ONE MOMENT (sfx):",", ".join(list(HIT)+list(PASS))); print("LONG (beds, or sfx with dur):",", ".join(RUN)); print("NEVER:",", ".join(BANNED)); assert not miss,("no file for",miss)
    elif sys.argv[1:2]==["check"]:   # before the render: names, places, times
        import datetime,zoneinfo; F=os.path.abspath(sys.argv[2]); g=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"kit/hook_gate.py")   # hook gate (Ajiv, 2026-12-30): no card, no render
        if not re.match(r"(test|long)_",os.path.basename(F)) and datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Berlin")).strftime("%Y-%m-%dT%H")>=os.environ.get("HOOK_FROM","2026-12-31T06"):
            r=subprocess.run([sys.executable,g,F],capture_output=True,text=True); print(r.stdout+r.stderr[-300:])
            if r.returncode: print("HOOK GATE FAIL (kit/HOOK_STORY.md): "+" | ".join(l[6:] for l in r.stdout.split("\n") if l.startswith("FAIL: "))); sys.exit(1)
        E=sys.argv[2]; A=json.load(open(E+"/anchors.json")); sp=json.load(open(E+"/spec.json")); b=check(sp,list(sp.get("sfx",[]))+A.get("sounds",[]),A["frames"]/A["fps"]); print("SOUND LIST "+("ok" if not b else "FAIL: "+" | ".join(b))); sys.exit(bool(b))
    elif sys.argv[1:2]==["mix"]:
        E,_,o,s=sys.argv[2:6]; A=json.load(open(E+"/anchors.json")) if os.path.exists(E+"/anchors.json") else {}; mix(E,float(s),o,A.get("sounds",[]))
