"""Ugna part 3, 33.5 to 44.625 s (267 pictures): the river that lives in only one hair / he falls at the bare feet / he lifts his head: light / Mahadev."""
exec(open("/home/user/real/ubase.py").read()); T0=33.5
cuts([0,37.375-T0,39.333-T0,42.25-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); see(); plain(12.0,-.5,3.0,n=640,az=-25,el=52); stones(140,x=6,y0=-3,y1=9); haze((-42,-85),(.10,.30),col=(1,.88,.70),e=1.0); hills(-150,9,(.80,.66,.52),5)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(4000,300,1)
mark([1,2,3]); day(jump(.03,1,(1,.10),.018),sun=jump(0,1,(1,.0),0),hz=jump(0,1,(1,.05),.012))
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(0,1,2,3)); VS=figs(v,vr,"V",(1,2,3)); cast(US,VS); only(ur,[99]); only(vr,[99]); see()
# 0 in the night sky: from behind, the river runs out of the wound hair and through the locks
A0,top,up,_=mahadev(u,US[0],0,0,face=180,f=30,tri=False,snk=False,length=.66,side=-1); stars(); h0,h1,ax_,bk,sd,c=head_axes(US[0],30); print("TOP",tuple(top),"C",tuple(c),"BK",tuple(bk))
q=random.Random(2)
def path(dx,amp,ph,l=.62):
    P=[top+up*.15+bk*.02+sd*dx*.3,top+up*.12+bk*.075+sd*(dx*.6+.02*math.sin(ph)),top+up*.05+bk*.100+sd*(dx+.03*math.sin(ph+1))]
    P+=[c+bk*(.145+.006*math.sin(k+ph))+sd*(dx+amp*math.sin(k*1.15+ph))+Vector((0,0,.05-l*k/7)) for k in range(8)]; return P
for i,(dx,r,a,ph) in enumerate(((.0,.0125,.035,.4),(.035,.0065,.030,1.6),(-.040,.0070,.034,2.7),(.075,.0042,.03,4.0),(-.08,.0045,.03,5.1))): flood("riv%d"%i,path(dx,a,ph,.60+.05*i),n=(22,12,12,7,7)[i],w=r*1.5,seed=i*9+1,t1=.10+.10*i,dur=1.1)
[lightat(tuple(c+bk*.42+Vector((0,0,z))),e_,keys=((.1+d_,0),(.9+d_,1))) for z,e_,d_ in((.25,1.0,0),(-.1,1.3,.3),(-.45,1.3,.6))]; backlight((1.6,1.7,2.6),(0,0,1.6),90,1.0,(.55,.75,1)); backlight((-1.9,1.3,2.0),(0,0,1.5),60,1.0,(.50,.70,1))
drops(70,lambda t:(c.x+.10*math.sin(t*31),c.y+bk.y*.17,c.z-.45),lambda q:(q.gauss(0,.22),bk.y*abs(q.gauss(.1,.2)),q.uniform(-.1,.5)),.9,3.9,.6,seed=3,me=ball("gd",.0042,shinem,2).data); sparks(60,lambda q:(q.uniform(-.7,.7),q.uniform(-.5,.3),q.uniform(1.0,2.0)),.0,3.6,life=2.2,spread=.05,r=.0018); mark([0])
# 1 he falls down at the bare feet
X,Y_=.0,2.2; PX,PY=X+.02,Y_-.86   # the servant faces -Y, the poet +Y
A1=Actor(US[1],ground=.0); [A1.curl(s,24) for s in "lr"]; each(lambda f,t:A1.pose(f,X,Y_,0,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(3,3+.8*math.sin(t*1.7),3),neck=8,head=(10,0,0),armL=(47,-2,-14,8),armR=(47,-2,-14,8))); dhotiback(u,US[1],f=mid(1),front=True); dhotiback(u,US[1],f=mid(1)); jata_down(u,US[1],f=mid(1),front=.4,length=.44)
def bow(P,hl,hr,k,f,w=0,up_=0):
    """k 0 = kneels upright, 1 = forehead down at the feet; up_ 0..1 = lifts head and breast again"""
    q_=k*(1-.62*up_); P.pose(f,PX,PY-.16,180,spread=9,drop=.42+.28*q_,hip=.06-.38*q_,feet=((-.24-.31*q_,.02-.03*q_,62+14*q_),(-.27-.31*q_,.02-.03*q_,62+14*q_)),bend=(8+27*q_+w,8+26*q_,6+20*q_),neck=6-4*q_-26*up_,head=(8-2*q_-26*up_,0,0),armL=(38,44+40*q_,-30,8),armR=(38,44+40*q_,-30,8))
    for h,s in((hl,-1),(hr,1)): at(h,f,(X+s*(.17+.05*(1-k)),Y_-.24-.34*(1-k)-.10*up_,.07+.62*(1-k)))
P1=Actor(VS[1],ground=.0); a1,b1=empty("A1"),empty("B1"); P1.grip("l",a1); P1.grip("r",b1); P1.curl("l",14); P1.curl("r",14); TF=38.50-T0; each(lambda f,t:bow(P1,a1,b1,tr(t,(TF-.75,.42),(TF+.18,1)),f)); bunhair(v,VS[1],f=mid(1)+20); drape(v,VS[1],f=mid(1)+20); dhotiback(v,VS[1],f=mid(1)+20,m=shawlm); du=puffmat("dust",(.92,.76,.55),.4); puffs("kn",du,10,(PX,PY+.3,.03),(.03,.02,.10),1.2,.04,.30,t0=TF,t1=TF+.25,seed=9,spread=.18); mark([1])
# 2 he lifts his head: the servant melts into light
A2=Actor(US[2],ground=.0); [A2.curl(s,24) for s in "lr"]; each(lambda f,t:A2.pose(f,X,Y_,0,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(3,3,3),neck=8,head=(10,0,0),armL=(48,-14,-4,2),armR=(48,-14,-4,2))); dhotiback(u,US[2],f=mid(2),front=True); dhotiback(u,US[2],f=mid(2)); jata_down(u,US[2],f=mid(2),front=.4,length=.44)
P2=Actor(VS[2],ground=.0); a2,b2=empty("A2"),empty("B2"); P2.grip("l",a2); P2.grip("r",b2); P2.curl("l",14); P2.curl("r",14); TU=39.75-T0; each(lambda f,t:bow(P2,a2,b2,1,f,up_=tr(t,(TU,0),(TU+1.0,1)))); bunhair(v,VS[2],f=F(TU+1)); drape(v,VS[2],f=F(TU+1)); dhotiback(v,VS[2],f=mid(2),m=shawlm)
K2=((TU+.1,0),(TU+1.2,.35),(41.9-T0,1),(42.3-T0,1.5)); halo((X,Y_-.44,1.0),2.6,16,keys=K2,rays=.8); halo((X,Y_+.9,1.1),4.5,9,keys=K2); backlight((X,Y_+.8,1.5),(X,PY-.5,.6),260,1.3,keys=K2); sparks(70,lambda q:(X+q.uniform(-.7,.7),Y_-.2+q.uniform(-.3,.3),q.uniform(.0,1.4)),TU+.4,42.2-T0,life=1.5,r=.0028,m=pm("gold",(1,.8,.5),.4,Emission_Color=(1,.78,.45,1),Emission_Strength=12)); mark([2])
# 3 Mahadev
MY=3.2; A3,_,_,_=mahadev(u,US[3],X,MY,face=0,f=mid(3),side=1); K3=((t0(3),.75),(43.7-T0,1.0),(44.6-T0,1.25)); halo((X,MY+1.4,1.55),5.2,10,keys=K3,rays=1.0); halo((X,MY+.9,1.75),1.9,7,keys=K3,rays=.5); backlight((X,MY+1.6,2.6),(X,MY-1.6,.3),80,1.8,keys=K3); backlight((X+2.4,MY+1.0,1.8),(X,MY,1.3),60,.8,(.45,.70,1)); backlight((X-2.4,MY+1.0,1.8),(X,MY,1.3),60,.8,(.45,.70,1))
PX,PY=X+.66,MY-1.25; P3=Actor(VS[3],ground=.0); a3,b3=empty("A3"),empty("B3"); P3.grip("l",a3); P3.grip("r",b3); P3.curl("l",4); P3.curl("r",4)
def fn(f,t): w=math.sin(t*1.8); P3.pose(f,PX,PY,180,spread=7,drop=.44,hip=.06,feet=((-.24,.02,62),(-.27,.02,62)),bend=(3,3+w,3),neck=-6,head=(-14,0,0),armL=(30,50,-86,26),armR=(30,50,-86,26)); at(a3,f,(PX-.028,PY+.30,1.07+.006*w)); at(b3,f,(PX+.028,PY+.30,1.07+.006*w))
each(fn); bunhair(v,VS[3],f=mid(3)); drape(v,VS[3],f=mid(3)); dhotiback(v,VS[3],f=mid(3),m=shawlm); sparks(110,lambda q:(X+q.uniform(-1.6,1.6),MY+q.uniform(-1.0,.8),q.uniform(.0,2.2)),t0(3)-1.4,44.4-T0,life=2.0,r=.0032,m=pm("gold2",(1,.8,.5),.4,Emission_Color=(1,.80,.50,1),Emission_Strength=10)); stars(y=60,z0=2); mark([3])
camera([(48,4.0,(.30*-sd.x,c.y+bk.y*1.75,c.z-.32),(0,c.y,c.z-.20),(.12*-sd.x,c.y+bk.y*1.50,c.z+.10),(0,c.y,c.z+.08)),
        (35,4.0,(X-1.75,Y_-1.95,.82),(X+.02,Y_-.62,.50),(X-1.55,Y_-1.72,.66),(X+.02,Y_-.60,.32)),
        (36,4.0,(X+.62,Y_-2.75,.55),(X+.02,Y_-.3,.62),(X+.40,Y_-2.55,.62),(X,Y_-.2,.86)),
        (32,5.6,(X-.25,MY-3.1,.72),(X+.05,MY-.2,1.38),(X-.10,MY-4.1,.82),(X+.06,MY,1.25))],shake=.003)
save(list(US.values())+list(VS.values()),exposure=-.10)
