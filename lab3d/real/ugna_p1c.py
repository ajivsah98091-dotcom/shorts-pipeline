"""Ugna part 1, 8.25 to 17.70 s: two rotis on a leaf and his feet / the lota falls in the empty courtyard / his back, the hair drips."""
exec(open("/home/user/real/ubase.py").read()); T0=8.25
cuts([0,12.90-T0,15.50-T0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep()
house(); yard(); walls(); back(); dl,dr=door(); dl.rotation_euler.z=math.radians(-78); dr.rotation_euler.z=math.radians(70); tulsi(2.6,-3.0); pot(-2.7,-.45,1.1,.15); pot(-2.15,-.42,.8,.15); pot(3.0,-.5,1.2,.15)
# shot 0: he walks past the plate, puts nothing down: water drops follow him
u,ur=ugna(); W=twin(u,ur,"W"); walk.walk(W,N,speed=.62,x0=-2.72,y0=-1.75,face=0,step=.52,lean=4,amp=.7); only(W,[0])
rotis(-1.75,-2.62,gz(-1.75,-2.62)+.004); lA=lota("LOTA0",br,(-2.08,-2.30,gz(-2.08,-2.30)+.001)); lA.rotation_euler=(0,0,2.2); only(lA,[0])
D1=drop(.0045); drops(16,lambda t:(-2.70,-1.75-.62*t-.05,1.0),lambda q:(q.gauss(0,.05),-.6,-.5),.2,CUT[1]-.3,.0,seed=3,me=D1,spread=.05)
# shot 1: the lota falls, 13.86 s = first contact
h=13.86-T0; PX,PY=.35,-2.55; lB=lota("LOTA1",br); lB.rotation_mode="XYZ"; only(lB,[1])
for f in range(1,N+1):
    t=(f-1)/FPS; z=.0; 
    if t<h: at(lB,f,(PX,PY,.055+max(0,2.2*(h-t)+4.9*(1-(1-(h-t))**2)-4.9*(h-t)**2*0) if h-t<1 else 9),(62-120*(h-t),0,30))
    else:
        k=t-h; b=[(0,.24,.23),(.24,.40,.10),(.40,.50,.03)]; hgt=0
        for a,e,H_ in b:
            if a<=k<e: w=(k-a)/(e-a); hgt=4*H_*w*(1-w)
        r_=1-math.exp(-2.1*k); at(lB,f,(PX+.62*r_,PY-.30*r_,.098+hgt),(78+14*math.sin(min(k,.5)*6),150*r_,30+50*r_))
drops(120,lambda t:(PX,PY,.12),lambda q:(q.gauss(.35,.55),q.gauss(-.1,.5),q.uniform(.6,2.0)),h,h+.14,.0,seed=9,me=drop(.0055),r=(.5,1.5),spread=.03)
wet=empty("wet",(PX+.25,PY-.1,0)); du=puffmat("dust",(.62,.45,.30),.55)
puffs("dst",du,26,(PX+.05,PY,.05),(.12,-.05,.16),1.5,.05,.42,t0=h-.02,t1=h+.10,seed=4,spread=.10,asp=(1.3,.7))
puffs("air",puffmat("air",(.80,.62,.42),.10),10,(0.5,-1.6,.9),(.05,0,.02),5,.8,1.6,seed=8,spread=.9)
# shot 2: his back against the yard, he stands still, hair drips
A=Actor(ur,ground=.0); [A.curl(s,26) for s in "lr"]
for f in range(1,N+1): t=(f-1)/FPS; w=math.sin(t*1.7); A.pose(f,-.1,-4.4,180,drop=.02,bend=(2,2+.8*w,2),side=.6*w,neck=3,head=(5,3*math.sin(t*.9),0),armL=(48,-2,-12,8),armR=(48,-2,-12,8))
jt=jata_down(u,ur,f=F(CUT[2]+.1)); only(ur,[2]); [only(o,[2]) for o in S.objects if o.name.startswith(("jata","scalp"))]
S.frame_set(F(CUT[2]+.1)); hb=bonepos(ur,"head"); print("HEADB",tuple(hb))
drops(42,lambda t:(hb.x+.10*math.sin(t*31),hb.y-.135,hb.z-.40+.06*math.sin(t*17)),lambda q:(0,-.02,0),CUT[2]-.2,N/FPS,.0,seed=12,me=drop(.0085),spread=.012); fill((1.2,-3.2,2.3),(-.1,-4.4,1.5),30,.8,(1,.92,.80),spans=[2])
sunny(-52,24,e=6.5,col=(1,.74,.46),sky=.55); fill((-1.5,-5.5,2.4),(-2,-2.4,.2),12,2.0,spans=[0])
camera([(42,3.2,(-.72,-3.10,.24),(-2.05,-2.52,.14),(-.86,-2.98,.21),(-2.10,-2.50,.13)),
        (38,5.6,(.05,-5.0,.62),(.42,-2.3,.46),(.45,-4.2,.36),(.80,-2.7,.17)),
        (52,3.0,(.95,-6.45,1.80),(-.08,-4.4,1.56),(.62,-6.10,1.72),(-.08,-4.4,1.55))],shake=.004)
save([ur,W,lA,lB],exposure=-.05)
