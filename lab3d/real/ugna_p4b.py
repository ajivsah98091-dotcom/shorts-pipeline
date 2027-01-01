"""Ugna part 4, 122 pictures = 16.917 to 22.0 s (the lota, the broom, he sweeps the yard), then (after the face, 22.0 to 24.792, 67 pictures) 24.792 to 38.333 s = 325 pictures: he wants to stop him / the palms part / neighbours / the lamp goes out / days pass. 447 pictures."""
exec(open("/home/user/real/ubase.py").read())
A0=16.917; B0=24.792-122/24
cuts([0,18.167-A0,122/24,27.417-B0,30.667-B0,33.417-B0,35.083-B0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); house(); yard(); walls(); front(); back(); dl,dr=door(); dl.rotation_euler.z=math.radians(-92); dr.rotation_euler.z=math.radians(98); tulsi(2.7,-3.4); pot(-1.5,-.42,.9,.15); pot(1.65,-.40,1.1,.15)
sunny(-66,17,e=6.0,col=(1,.66,.38),sky=.55); day(jump(1,1,1,1,1,.02,.55),sun=jump(1,1,1,1,1,0,0)); see()
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(0,1,2)); VS=figs(v,vr,"V",(1,2,3)); NS={i:twin(v,vr,"N%d"%i) for i in range(3)}; cast(US,VS); [only(r,[4]) for r in NS.values()]; only(ur,[99]); only(vr,[99]); see()
du=puffmat("dust",(.85,.62,.40),.35)
def dusty(s,fx,a,b,n=14,seed=3): puffs("sw%d"%s,du,n,fx,(.02,-.10,.10),1.1,.04,.26,t0=a,t1=b,seed=seed,spread=.10)
# 0 the old lota on the ground, the broom comes past it
LX,LY=1.0,-2.7; l0=lota("LOTA0",br,(LX,LY,gz(LX,LY)+.001)); l0.rotation_euler=(0,0,2.5); _,B,fw,rt=sweep(US[0],0,LX-.42,LY+.70,0,T=.95,amp=.22,adv=.0); dhotiback(u,US[0],f=mid(0),front=True); jata_down(u,US[0],f=mid(0),front=.3); dusty(0,lambda t:(LX-.50,LY+.05,.03),0,1.2); mark([0])
# 1 the servant sweeps the yard; the poet stands in the door and sees it
_,B1,fw,rt=sweep(US[1],1,.25,-3.4,168,T=1.1); dhotiback(u,US[1],f=mid(1)); jata_down(u,US[1],f=mid(1),front=.2); dusty(1,lambda t:(.35,-2.85,.03),t0(1),t0(2)-.2,20)
P=Actor(VS[1],ground=.165); [P.curl(s,28) for s in "lr"]; each(lambda f,t:P.pose(f,-.12,.62,8,spread=-2,drop=.02,bend=(2,2+.8*math.sin(t*1.3),3),neck=4,head=(7,-8,0),armL=(46,-14,-62,30),armR=(47,-2,-16,10))); bunhair(v,VS[1],f=mid(1)); drape(v,VS[1],f=mid(1)); dhotiback(v,VS[1],f=mid(1),m=shawlm,front=True,long=.14); l1=lota("LOTA1",br,(1.25,-2.3,gz(1.25,-2.3)+.001)); mark([1])
# 2 he stretches out his hand to stop him, and draws it back
PX,PY=-.55,-1.55; P=Actor(VS[2],ground=.0); hr2=empty("HR2"); P.grip("r",hr2); P.curl("l",28); R1,R2,R3=25.05-B0,25.95-B0,26.34-B0
def fn(f,t):
    k=tr(t,(R1,0),(R2,1),(R3,1),(R3+.75,.28)); j=tr(t,(R2,0),(R3,1),(R3+.3,0))*.006*math.sin(t*40); P.curl("r",12+34*(1-k),f); at(hr2,f,(PX+.03-.20*(1-k)+j,PY-.20-.42*k,1.02+.34*k+j)); P.pose(f,PX,PY,-14,spread=-1,drop=.02,feet=((.06+.10*k,0,2),(-.08,0,4)),bend=(2+3*k,2+4*k,3),neck=3,head=(4+6*(1-k),-4,0),armL=(47,-3,-15,8),armR=(36,46,-34,6))
each(fn); bunhair(v,VS[2],f=F(R2)); drape(v,VS[2],f=F(R2)); dhotiback(v,VS[2],f=F(R2),m=shawlm); _,B2,fw,rt=sweep(US[2],2,.75,-4.05,-25,T=1.1); dhotiback(u,US[2],f=mid(2)); jata_down(u,US[2],f=mid(2),front=.2); dusty(2,lambda t:(.95,-4.6,.03),t0(2)-.3,t0(3)-.2,20,5); mark([2])
# 3 the palms want to meet and may not
QX,QY=.0,-.50; P=Actor(VS[3],ground=.165); hl,hr0=empty("H3L"),empty("H3R"); P.grip("l",hl); P.grip("r",hr0); P.curl("l",6); P.curl("r",6); J1,J2,J3=27.55-B0,28.55-B0,29.30-B0
def fn(f,t): k=tr(t,(J1,0),(J2,1),(J3,.96),(J3+.9,.10)); j=.004*math.sin(t*33)*k; g=.032+.17*(1-k); z=1.30-.20*(1-k); at(hl,f,(QX+g+j,QY-.30,z)); at(hr0,f,(QX-g-j,QY-.30,z)); P.pose(f,QX,QY,0,spread=-2,drop=.02,bend=(2,2+.8*math.sin(t*1.6),3),neck=5,head=(10,0,0),armL=(34,46,-84,20),armR=(34,46,-84,20))
each(fn); drape(v,VS[3],f=mid(3)); dhotiback(v,VS[3],f=mid(3),m=shawlm,front=True,long=.14); mark([3])
# 4 people look over the wall
red=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.62,.14,.08),name="redc"); och=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.80,.60,.30),name="ochc"); see()
for i,(x,fa,h_) in enumerate(((2.35,150,0),(3.0,212,.06),(4.0,172,-.06))):
    r=NS[i]; A=Actor(r,ground=h_); [A.curl(s,26) for s in "lr"]
    def fn(f,t,r=r,A=A,x=x,fa=fa,i=i): t-=t0(4); w=math.sin(t*1.9+i*2); y_=tr(t,(.2,0),(.8,1)); A.pose(f,x+.03*w,-8.05,fa,spread=-2,drop=.03-.03*(y_ if i==2 else 0),bend=(4,4+w,4),neck=2,head=(3+3*w,(18 if i==0 else -20 if i==1 else 0)*math.sin(t*1.1+i),0),armL=(44,10,-60,20),armR=(44,10,-60,20))
    each(fn); (turban(v,r,mid(4),och if i==0 else red) if i<2 else veil(v,r,mid(4),red,length=.55,open_=.80))
l4=lota("LOTA4",br,(1.55,-6.3,gz(1.55,-6.3)+.001)); mark([4])
# 5 the lamp goes out
SX,SY=.35,1.9; slab("stool",WOOD,SX-.30,SX+.30,SY-.20,SY+.20,.17,.22,cell=.2,amp=.003,bev=.01); [slab("leg",WOOD,SX+a*.22-.025,SX+a*.22+.025,SY-.17,SY+.17,.02,.175,cell=.2,amp=.003,bev=.008) for a in(-1,1)]
b5,fl,lt=diya(SX-.05,SY,.22,e=34,s=1.3); TE=34.25-B0
def fn(f,t):
    w=tr(t,(33.75-B0,0),(33.95-B0,1)); k=0 if t>TE else 1-.55*w*(.5+.5*math.sin(t*38)); fl.scale=(1.3*k,1.3*k,1.3*k); fl.rotation_euler=(0,-1.0*w*(.6+.4*math.sin(t*31)),0); lt.data.energy=34*k; fl.keyframe_insert("scale",frame=f); fl.keyframe_insert("rotation_euler",frame=f); lt.data.keyframe_insert("energy",frame=f)
each(fn); sm=puffmat("smoke",(.55,.62,.75),.5,em=.02); puffs("smk",sm,12,(SX-.02,SY,.31),(.10,.0,.26),1.3,.008,.07,t0=TE,t1=TE+.9,seed=4,spread=.006); l5=lota("LOTA5",br,(SX+.17,SY+.03,.222)); l5.rotation_euler=(0,0,2.2); fill((-1.5,.8,1.6),(SX,SY,.3),10,.9,(.42,.62,1)); mark([5])
# 6 days pass: the sun runs, the shadow of the tulsi turns, the lota stays
lota("LOTA6",br,(2.15,-3.75,gz(2.15,-3.75)+.001)).rotation_euler=(0,0,2.3); l=bpy.data.lights.new("day6","SUN"); l.angle=.02; so=bpy.data.objects.new("day6",l); C.objects.link(so); D6=1.42; bg=S.world.node_tree.nodes["Background"].inputs[1]
def fn(f,t):
    t-=t0(6)
    if t<-.2: l.energy=0; l.keyframe_insert("energy",frame=f); return
    p=(t/D6+.10)%1; el=math.sin(math.pi*min(1,p/.72)) if p<.72 else 0; az=math.radians(-165+150*min(1,p/.72)); e_=math.radians(8+50*el); d=Vector((-math.cos(az)*math.cos(e_),-math.sin(az)*math.cos(e_),-math.sin(e_))); so.rotation_euler=d.to_track_quat("-Z","Y").to_euler(); so.keyframe_insert("rotation_euler",frame=f); l.energy=7.5*min(1,el*2.2); l.color=(1,.60+.32*el,.34+.48*el); l.keyframe_insert("energy",frame=f); l.keyframe_insert("color",frame=f); bg.default_value=.03+.52*min(1,el*1.5); bg.keyframe_insert("default_value",frame=f)
each(fn); mark([6])
fill((QX+1.3,QY-1.6,1.9),(QX,QY-.2,1.3),12,1.0,(1,.84,.62),spans=[3])
camera([(50,2.8,(LX+.55,LY-1.15,.42),(LX-.14,LY+.02,.14),(LX+.42,LY-1.05,.38),(LX-.14,LY+.02,.15)),
        (36,4.0,(2.0,-6.0,1.30),(.15,-2.6,.85),(1.55,-5.3,1.35),(.10,-2.4,.92)),
        (40,3.2,(-1.15,.05,1.86),(.05,-3.4,.95),(-1.05,-.20,1.82),(.05,-3.4,.98)),
        (62,2.6,(.42,-1.95,1.36),(QX,QY-.28,1.33),(.30,-1.75,1.38),(QX,QY-.28,1.33)),
        (50,3.6,(1.7,-3.3,1.18),(3.0,-7.8,1.36),(1.85,-3.9,1.22),(3.05,-7.8,1.40)),
        (60,2.4,(SX-.75,SY-1.05,.52),(SX+.03,SY,.31),(SX-.66,SY-.96,.48),(SX+.03,SY,.32)),
        (36,4.5,(.75,-5.6,.95),(2.5,-3.5,.50),(.95,-5.3,.90),(2.5,-3.5,.52))],shake=.003)
save(list(US.values())+list(VS.values())+list(NS.values())+[B,B1,B2,hr2,hl,hr0],exposure=.05)
