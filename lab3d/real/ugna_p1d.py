"""Ugna part 1, 23.458 to 34.5 s (265 pictures): inside the dark room somebody knocks, the door opens / wild hair / bare feet / old lota / he asks for work."""
exec(open("/home/user/real/ubase.py").read()); T0=23.458
cuts([0,27.42-T0,28.72-T0,29.60-T0,31.12-T0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep()
house(); [only(o,[0,4]) for o in list(S.objects) if o.name.startswith('eave')]; yard(); walls(); front(); dl,dr=door(); pot(-2.0,2.4,1.1,.03); pot(-1.55,2.75,.8,.03); pot(1.9,2.2,1.0,.03); pot(-1.5,-.42,.9,.15); pot(1.65,-.40,1.1,.15)
# the door: three knocks, then both leaves swing in
K=[24.61-T0,24.83-T0,25.06-T0]; OP=25.62-T0
for f in range(1,N+1):
    t=(f-1)/FPS; sh=sum(2.0*math.exp(-22*(t-k))*math.sin((t-k)*95) for k in K if t>=k); o_=tr(t,(OP,0),(OP+.95,1)); o_+=.03*math.sin(max(0,t-OP-.95)*5)*math.exp(-2*max(0,t-OP-.95))
    for e,a in((dl,-1),(dr,1)): e.rotation_euler.z=math.radians(a*(96*o_ if a<0 else 104*o_)+(sh if o_==0 else 0)*a); e.keyframe_insert("rotation_euler",frame=f)
du=puffmat("dust",(.9,.70,.48),.30,em=.10)
for i,k in enumerate(K): puffs("kn%d"%i,du,7,lambda t:(0,.16,1.25),(.0,.10,-.28),1.6,.05,.30,t0=k,t1=k+.25,seed=4+i,spread=.16)
puffs("air",puffmat("air",(1,.78,.50),.05,em=.14),12,(0,1.2,.9),(.03,.06,.05),5,.5,1.0,seed=8,spread=.40)
# Ugna in front of the door, he looks at us from the dark side; hair over the face
u,ur=ugna(); A=Actor(ur,ground=.165); A.curl("l",24); A.curl("r",58)
for f in range(1,N+1):
    t=(f-1)/FPS; w=math.sin(t*1.7); bow=tr(t,(31.7-T0,0),(32.5-T0,1),(33.2-T0,.35))
    kn=max([math.exp(-14*abs(t-k)) for k in K]); A.pose(f,0,-.52,180,drop=.02,spread=-2.5,feet=((.05,0,5),(-.05,0,5)),bend=(2+3*bow,2+.8*w+3*bow,2+3*bow),side=.7*w,neck=6+5*bow,head=(8+12*bow,4*math.sin(t*.8),0),armL=(48,-2+(38 if t<OP-.2 else 0),-12-(60 if t<OP-.2 else 0),8),armR=(47,0,-14,8))
dhotiback(u,ur,f=F(CUT[3]+.3)); jt=jata_down(u,ur,f=F(CUT[1]+.1),front=.30,length=.46)
S.frame_set(F(CUT[3]+.3)); p=bonepos(ur,"middle_02_r"); hd=bonepos(ur,"head"); print("FINGER",tuple(p),"HEAD",tuple(hd),"FOOT",tuple(bonepos(ur,"foot_l")),tuple(bonepos(ur,"foot_r")))
lo=lota("LOTA",br,(p.x+.072,p.y+.01,p.z-.200)); lo.rotation_euler=(0,math.radians(-7),math.radians(-20)); fixto(lo,ur,"hand_r")
# the poet stands inside: his head stays in the shade of the lintel
v,vr=poet(); B=Actor(vr,ground=.03); [B.curl(s,28) for s in "lr"]
for f in range(1,N+1): t=(f-1)/FPS; w=math.sin(t*1.3+1); B.pose(f,-.10,1.70,14,spread=-2,drop=.02,bend=(2,2+.8*w,3),side=.5*w,neck=3,head=(4+2*math.sin(t*.7),6,3),armL=(46,-14,-62,30),armR=(47,-2,-16,10))
pf=dhotiback(v,vr,f=F(CUT[4]+.2),m=shawlm,front=True,long=.14); [only(x,[4]) for x in pf]; bn=bunhair(v,vr,f=F(CUT[4]+.2)); [only(x,[4]) for x in(vr,bn)]
sunny(-80,27,e=7.0,col=(1,.84,.64),sky=.75)
fill((-1.8,3.2,2.0),(0,.3,1.1),55,1.6,(1,.74,.48),spans=[0]); fill((1.8,-2.6,1.6),(0,-.5,1.4),16,1.2,(1,.88,.74),spans=[1,2,3,4]); fill((-1.4,2.6,1.9),(-.10,1.70,1.2),12,1.2,(1,.74,.48),spans=[4])
camera([(27,4.0,(.30,3.15,1.22),(0,0,1.18),(.16,2.55,1.26),(0,-.3,1.28)),
        (58,2.4,(.70,-1.55,1.98),(hd.x,hd.y,hd.z-.02),(.42,-1.68,1.94),(hd.x,hd.y,hd.z-.05)),
        (46,3.2,(.95,-1.62,.42),(0,-.56,.24),(.70,-1.55,.36),(0,-.56,.23)),
        (60,2.8,(1.15,-1.62,1.02),(p.x+.03,p.y,p.z-.05),(.90,-1.50,.98),(p.x+.04,p.y,p.z-.07)),
        (38,3.2,(.98,-2.55,1.72),(.12,.2,1.40),(.80,-2.15,1.72),(.18,.4,1.44))],shake=.004)
save([ur,vr],exposure=.0)
