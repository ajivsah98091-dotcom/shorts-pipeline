"""Ugna part 4, 3.708 to 16.917 s (317 pictures): Mahadev speaks / his hand over the poet / one condition / then I go away / the promise."""
exec(open("/home/user/real/ubase.py").read()); T0=3.708
cuts([0,6.583-T0,9.625-T0,12.708-T0,15.042-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); plain(12.0,-.5,3.0,n=640,az=-25,el=40); stones(140,x=6,y0=-3,y1=9); haze((-42,-85),(.10,.30),col=(1,.88,.70),e=1.0); hills(-150,9,(.80,.66,.52),5)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(4000,300,1)
day(jump(.005,.03,.010,.03,.9),sun=jump(0,0,0,0,.9),hz=jump(.012,.012,.012,.012,1)); see()
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(0,1,2,4)); VS=figs(v,vr,"V",(1,4)); cast(US,VS); only(ur,[99]); only(vr,[99]); see()
X,MY=.0,3.2; gold=pm("gold2",(1,.8,.5),.4,Emission_Color=(1,.80,.50,1),Emission_Strength=10); gold.use_fake_user=True
def glory(s,e=1.0,y=MY,keys=None):
    halo((X,y+1.4,1.55),5.2,10*e,rays=1.0,keys=keys); halo((X,y+.9,1.75),1.9,7*e,rays=.5,keys=keys); backlight((X+2.4,y+1.0,1.8),(X,y,1.3),60,.8,(.45,.70,1)); backlight((X-2.4,y+1.0,1.8),(X,y,1.3),60,.8,(.45,.70,1))
    sparks(70,lambda q:(X+q.uniform(-1.6,1.6),y+q.uniform(-1.0,.8),q.uniform(.0,2.4)),t0(s)-1.4,(CUT+[N/FPS])[s+1]-.2,life=2.0,r=.0030,m=gold,seed=s+5)
stars(y=60,z0=2); mark([0,1,2,3])
# 0 Mahadev speaks: near, from below
mahadev(u,US[0],X,MY,face=0,f=mid(0),side=1); glory(0); mark([0])
# 1 from behind him: his hand over the bowed head of the poet
A1,_,_,_=mahadev(u,US[1],X,MY,face=0,f=mid(1),side=1,arms=(30,64,-30,4)); hb=empty("HB"); A1.grip("l",hb); each(lambda f,t:at(hb,f,(X+.14,MY-.60,1.40-.05*tr(t,(t0(1)+.1,0),(t0(1)+1.5,1))))); A1.curl("l",8)
PX,PY=X+.16,MY-.98; P1=Actor(VS[1],ground=.0); a1,b1=empty("A1"),empty("B1"); P1.grip("l",a1); P1.grip("r",b1); P1.curl("l",4); P1.curl("r",4); each(lambda f,t:kneel(P1,f,PX,PY,180,w=.8*math.sin(t*1.8),nod=26,bend=7,join=(a1,b1,.028,1.02,.27))); bunhair(v,VS[1],f=mid(1)); drape(v,VS[1],f=mid(1)); dhotiback(v,VS[1],f=mid(1),m=shawlm,front=True)
backlight((X+.5,MY-.25,2.3),(PX,PY,.9),55,.5,(1,.86,.62)); backlight((X-1.9,MY-1.6,2.0),(X,MY,1.4),45,.9,(.45,.70,1)); backlight((X+2.2,MY-1.8,1.6),(X+.1,MY-.3,1.3),40,.9,(1,.80,.52)); backlight((X-1.0,MY+1.7,2.7),(X,MY,1.5),40,.8,(.45,.70,1)); sparks(60,lambda q:(X+q.uniform(-1.0,1.0),MY-.8+q.uniform(-.8,.6),q.uniform(.2,1.8)),t0(1)-1.2,t0(2)-.2,life=2,r=.0024,m=gold); mark([1])
# 2 one condition: the raised hand against the light; the light grows small
K2=((t0(2),1.0),(t0(2)+1.2,1.0),(t0(3),.55)); mahadev(u,US[2],X,MY,face=0,f=mid(2),side=1,arms=(34,30,-118,-4)); glory(2,e=.42,keys=K2); A2_=Actor(US[2]); A2_.curl('l',5); S.frame_set(mid(2)); HND=bonepos(US[2],"middle_01_l"); print("HAND",tuple(HND)); mark([2])
# 3 then I go away: shining footprints that go out one after the other
FP=[(X+.10*(-1)**i+.03*i,1.0+.48*i,-.05,(-1)**i) for i in range(9)]; prints(FP,[t0(3)+.35+.20*i for i in range(9)]); halo((X+.3,6.6,1.0),1.7,9,keys=((t0(3),1),(t0(3)+1.0,.8),(t0(3)+2.1,0)),rays=.7); l3=lota("LOTA3",br,(X-.42,.92,.005)); l3.rotation_euler=(0,0,2.5); backlight((X-1.6,2.2,1.5),(X,1.0,.1),22,.8,(.45,.70,1)); mark([3])
# 4 the promise: his hand on the lota
MX,Q=-3.0,-1.0; LZ=.70; l4,m4=fullota("LOTA4",em=.5); A4=Actor(US[4],ground=.0); hl,hr0=empty("H4L"),empty("H4R"); A4.grip("l",hl); A4.grip("r",hr0); A4.curl("l",30); A4.curl("r",30)
def fn(f,t): t-=t0(4); z=LZ+.003*math.sin(t*5); at(l4,f,(MX,Q,z),(0,0,200)); at(hl,f,(MX+.155,Q+.075,z+.045)); at(hr0,f,(MX-.155,Q+.075,z+.045)); A4.pose(f,MX,Q+.60,0,drop=.42,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(7,7+math.sin(t*1.8),4),neck=3,head=(5,0,0),armL=(40,34,-60,20),armR=(40,34,-60,20),spread=10)
each(fn); jata_down(u,US[4],f=mid(4),front=.30,length=.34); dhotiback(u,US[4],f=mid(4),front=True)
P4=Actor(VS[4],ground=.0); hp=empty("HP"); P4.grip("r",hp); P4.curl("r",12); P4.curl("l",24)
def fn(f,t): t-=t0(4); k=tr(t,(.10,0),(.85,1)); at(hp,f,(MX-.02,Q-.10-.22*(1-k),LZ+.245+.16*(1-k))); P4.pose(f,MX+.10,Q-.74,180,spread=7,drop=.44,hip=.06,feet=((-.24,.02,62),(-.27,.02,62)),bend=(6+3*k,6+3*k,5),neck=4,head=(10,0,0),armL=(46,8,-30,12),armR=(36,44,-50,14))
each(fn); drape(v,VS[4],f=mid(4)); bunhair(v,VS[4],f=mid(4)); fill((MX-1.6,Q-1.2,1.9),(MX,Q,.8),18,1.2,(1,.90,.76)); mark([4])
camera([(46,4.0,(X-.55,MY-2.5,.80),(X-.02,MY,1.58),(X-.35,MY-2.0,.95),(X-.02,MY,1.66)),
        (38,4.0,(X+1.15,MY+.80,1.72),(X+.24,MY-.72,1.20),(X+1.00,MY+.66,1.70),(X+.24,MY-.76,1.18)),
        (58,3.2,(HND.x+.34,HND.y-1.05,HND.z-.16),(HND.x-.06,HND.y,HND.z+.03),(HND.x+.26,HND.y-.90,HND.z-.10),(HND.x-.04,HND.y,HND.z+.05)),
        (34,4.0,(X-.10,-.55,.72),(X+.12,2.6,.12),(X-.06,-.35,.66),(X+.16,3.2,.20)),
        (64,3.0,(MX-1.15,Q-.34,1.20),(MX+.01,Q+.07,.87),(MX-1.02,Q-.30,1.15),(MX+.01,Q+.06,.87))],shake=.003)
save(list(US.values())+list(VS.values())+[l4,hl,hr0,hp,hb],exposure=-.10)
