"""Ugna part 5, 139 pictures = 0 to 5.792 s (Sushila gives him work, the pot slips and breaks), then (after the face wife_1, 5.792 to 9.417, 87 pictures) 9.417 to 17.25 s = 188 pictures: the burning wood out of the stove / he does not step back / his bare feet. 327 pictures."""
exec(open("/home/user/real/ubase.py").read())
B0=9.417-139/24
cuts([0,3.667,139/24,12.5-B0,15.5-B0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); sari_mats(); house(); yard(); walls(); front(); back(); dl,dr=door(); dl.rotation_euler.z=math.radians(-92); dr.rotation_euler.z=math.radians(98); tulsi(2.7,-3.4); pot(1.65,-.40,1.1,.15); pot(-3.0,-.42,1.2,.15)
sunny(-62,24,e=3.8,col=(1,.58,.32),sky=.95); softsky(); day(jump(2.6,2.6,2.0,1.9,1.5),sun=jump(1,1,.25,.5,.35)); see()
u,ur=ugna(); w_,wr=sushila(); US=figs(u,ur,"U",(0,1,3,4)); WS=figs(w_,wr,"W",(0,2,3)); cast(US,WS); only(ur,[99]); only(wr,[99]); see()
SX,SY=-2.3,-1.75; stove(SX,SY,-20); pot(SX+.02,SY+.02,.85,.36); see()
# 0 Sushila from behind: she points at the milk pot
WX,WY=-.95,-2.15; A=Actor(WS[0],ground=.0); h0_=empty("HW0"); A.grip("l",h0_); flat(A,g=6,sides="l"); A.curl("r",26); tx,ty=.95,-3.35
def fn(f,t): k=tr(t,(.35,0),(1.0,1),(2.5,1),(3.2,.55)); w=math.sin(t*2); at(h0_,f,(WX+.13+.848*(.18+.30*k),WY+.20-.53*(.18+.30*k),.92+.30*k+.012*math.sin(t*9)*k)); A.pose(f,WX,WY,58,spread=-2,drop=.02,bend=(2,2+w,2),side=.8*w,neck=2,head=(5+3*k,6*math.sin(t*1.3),0),armL=(44,40,-20,6),armR=(47,-4,-22,20))
each(fn); sari(w_,WS[0],mid(0)); pot(tx,ty,1.0,gz(tx,ty)); milkm=pm("milk",(.90,.87,.80),.22); lathe("mtop",[(.001,.0),(.083,.0)],milkm,(tx,ty,gz(tx,ty)+.318),n=30)
U0=Actor(US[0],ground=.0); h1_,h2_=empty("HU1"),empty("HU2"); U0.grip("l",h1_); U0.grip("r",h2_); U0.curl("l",30); U0.curl("r",30)
def fn(f,t): k=tr(t,(1.6,0),(2.7,1)); at(h2_,f,(tx+.24,ty-.22,.95-.72*k)); at(h1_,f,(tx-.10,ty-.24,.95-.72*k)); U0.pose(f,tx+.12,ty-.72,186,spread=3,drop=.02+.34*k,hip=-.10*k,feet=((.10+.10*k,0,0),(-.06,0,8*k)),bend=(4+18*k,4+18*k,4+14*k),neck=6,head=(12,0,0),armL=(42,24,-40,12),armR=(42,24,-40,12))
each(fn); jata_down(u,US[0],f=mid(0),front=.46,length=.46); dhotiback(u,US[0],f=mid(0),front=True); mark([0])
# 1 the pot slips out of his hands and breaks
X1,Y1=.6,-3.6; TH=5.10; breakpot(X1,Y1-.30,.86,TH,s=.95)
U1=Actor(US[1],ground=.0); h3_,h4_=empty("HU3"),empty("HU4"); U1.grip("l",h3_); U1.grip("r",h4_); TL_=TH-.42
def fn(f,t):
    k=tr(t,(TL_-.10,0),(TL_+.22,1)); dn=tr(t,(TL_+.05,0),(TL_+.40,1)); j=.006*math.sin(t*23); U1.curl("l",30-22*k,f); U1.curl("r",30-22*k,f); at(h3_,f,(X1+.20+.05*k+j,Y1-.27,1.02-.16*dn)); at(h4_,f,(X1-.20-.05*k+j,Y1-.27,1.02-.16*dn)); U1.pose(f,X1,Y1,0,spread=-2,drop=.02+.03*dn,feet=((.06,0,0),(-.06,0,0)),bend=(4+5*dn,4+5*dn,4),neck=8,head=(12,0,0),armL=(40,34,-66,20),armR=(40,34,-66,20))
each(fn); jata_down(u,US[1],f=mid(1),front=.46,length=.46); dhotiback(u,US[1],f=mid(1),front=True); mark([1])
# 2 the stove: her hand pulls out the burning wood
ca,sa=math.cos(math.radians(-20)),math.sin(math.radians(-20)); loc=lambda a,b,c:(SX+a*ca-b*sa,SY+a*sa+b*ca,c); TG,TP=10.85-B0,11.86-B0; HX,HY,HZ=loc(.17,-.60,.12)
def aim(t): k=tr(t,(TP,0),(TP+.42,1)); return Vector(loc(.17,-.60,.12)).lerp(Vector(loc(.26,-.66,.44)),k),k
A=Actor(WS[2],ground=.0); h5_=empty("HW2"); A.grip("r",h5_); QX,QY,_=loc(.64,-.62,0)
def fn(f,t): p,k=aim(t); g=tr(t,(TG-.9,0),(TG,1)); A.curl("r",18+50*tr(t,(TG-.12,0),(TG+.06,1)),f); at(h5_,f,p+Vector((.06,-.045,.04))*(1-.3*k)+Vector((.10,-.14,.20))*(1-g)); A.pose(f,QX,QY,-127,spread=6,drop=.44-.30*k,hip=.10,feet=((-.22+.2*k,.02,40-40*k),(-.25+.2*k,.02,40-40*k)),bend=(26-12*k,24-10*k,18-4*k),neck=6,head=(8,0,0),armL=(40,10,-40,20),armR=(34,58,-34,8))
each(fn); HN=[]
for t_ in(TG+.2,TP+.55): S.frame_set(F(t_)); HN.append(bonepos(WS[2],"middle_01_r").lerp(bonepos(WS[2],"thumb_02_r"),.45)+Vector((0,0,-.012)))
print("WOODHAND",[tuple(round(q_,2) for q_ in h_) for h_ in HN],"want",loc(.17,-.60,.12)); FI=Vector(loc(-.03,.04,.15)); WL=(FI-HN[0]).length; E2,em2=burnwood(WL,seed=4); E2.rotation_mode="XYZ"
def wood(t): k=tr(t,(TP,0),(TP+.42,1)); return HN[0].lerp(HN[1],k)+Vector((.003*math.sin(t*31),0,.003*math.sin(t*27)))*(1-k),k
def wdir(k): return (FI-HN[0]).normalized().lerp(Vector((-.55,-.05,.72)),k).normalized()
def wtip(t): p,k=wood(t); return p+wdir(k)*(WL*.88)
def fn(f,t): p,k=wood(t); E2.location=p; E2.rotation_euler=wdir(k).to_track_quat("Z","Y").to_euler(); E2.keyframe_insert("location",frame=f); E2.keyframe_insert("rotation_euler",frame=f)
each(fn); q=random.Random(2)
for i in range(3): fire("fst%d"%i,lambda t,i=i:loc(-.12+.12*i,.02,.08),t0(2)-1,99,size=.8,n=14,e=4,light=1.1,seed=i+2)
fire("fwd",wtip,t0(2)-1,99,size=.8,n=22,e=4,light=2.6,seed=9); embers(110,lambda t:tuple(Vector(wtip(t))),t0(2)-.3,t0(3),burst=TP+.06,vz=(.4,1.8),spread=.5,r=.0028,seed=3); embers(40,lambda t:loc(0,-.05,.12),t0(2)-1,t0(3),vz=(.2,.7),spread=.12,r=.0022,seed=4)
sari(w_,WS[2],F(TG),veil_=False); mark([2])
# 3 he lifts no hand, he takes no step back: from behind him; the fire shines on him
U3X,U3Y=.35,-3.2; A=Actor(US[3],ground=.0); [A.curl(s,20) for s in "lr"]; each(lambda f,t:A.pose(f,U3X,U3Y,180,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(2,2+.9*math.sin(t*1.7),2),side=.5*math.sin(t*1.7),neck=4,head=(7,0,0),armL=(47,-2,-14,8),armR=(47,-2,-14,8))); jata_down(u,US[3],f=mid(3),front=.25,length=.48); dhotiback(u,US[3],f=mid(3))
W3X,W3Y=U3X+2.45,U3Y+1.60; A=Actor(WS[3],ground=.0); h6_=empty("HW3"); A.grip("r",h6_); A.curl("r",66); A.curl("l",40); E3,_=burnwood(.66,seed=6); E3.rotation_mode="XYZ"
def hnd(t): r=tr(t,(t0(3)-.2,0),(t0(3)+1.1,1)); return Vector((W3X-.52,W3Y-.20,1.36+.24*r+.008*math.sin(t*11)))
def dr3(t): return Vector((-.38+.03*math.sin(t*5),-.05,.92)).normalized()
def fn(f,t): p=hnd(t); at(h6_,f,p+Vector((.0,.045,-.02))); E3.location=p; E3.rotation_euler=dr3(t).to_track_quat("Z","Y").to_euler(); E3.keyframe_insert("location",frame=f); E3.keyframe_insert("rotation_euler",frame=f); A.pose(f,W3X,W3Y,-58,spread=-1,drop=.02,feet=((.12,0,0),(-.14,0,8)),bend=(3,3,2),twist=-6,neck=2,head=(4,0,0),armL=(46,8,-40,30),armR=(20,60,-70,6))
each(fn); sari(w_,WS[3],mid(3)); fire("f3",lambda t:tuple(hnd(t)+dr3(t)*.58),t0(3)-1,99,size=1.15,n=26,e=6,light=34,seed=12); embers(70,lambda t:tuple(hnd(t)+dr3(t)*.58),t0(3)-.6,99,vz=(.1,.9),spread=.22,r=.003,seed=6); mark([3])
# 4 bare feet that do not move; a spark falls beside them and goes out
U4X,U4Y=.35,-3.2; A=Actor(US[4],ground=.0); each(lambda f,t:A.pose(f,U4X,U4Y,20,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(2,2,2),armL=(47,-2,-14,8),armR=(47,-2,-14,8))); dhotiback(u,US[4],f=mid(4),front=True); falldrop((U4X-.06,U4Y-.30,1.1),16.15-B0-.4737,r=.0065); spot(U4X-.06,U4Y-.30,16.15-B0,r=.13,e=.5); embers(16,lambda t:(U4X+.30+.1*math.sin(t*9),U4Y-.25,.55),t0(4)-.3,99,vz=(-.3,.0),spread=.10,r=.003,seed=8,life=(.7,1.1)); fr_=lightat((U4X+1.1,U4Y-.5,.9),26,col=(1,.45,.16),size=.15); each(lambda f,t:(setattr(fr_.data,"energy",26*(1+.25*math.sin(t*13)+.18*math.sin(t*29))),fr_.data.keyframe_insert("energy",frame=f))); mark([4])
fill((U3X-1.8,U3Y-1.7,2.0),(U3X,U3Y,1.3),26,1.2,(.62,.72,1),spans=[3]); fill((X1-1.6,Y1-2.0,1.6),(X1,Y1,.4),16,1.2,(1,.80,.60),spans=[1]); fill((-2.2,-.5,2.4),(WX,WY,1.2),18,1.2,(1,.82,.64),spans=[0])
camera([(32,3.6,(-1.62,-.52,1.74),(.50,-2.85,.82),(-1.50,-.66,1.70),(.60,-2.95,.76)),
        (34,3.6,(X1-1.0,Y1-1.95,.62),(X1+.02,Y1-.25,.72),(X1-.80,Y1-1.70,.44),(X1+.02,Y1-.25,.26)),
        (43,3.4,loc(-.50,-1.45,.54),loc(.02,-.32,.20),loc(-.46,-1.42,.56),loc(-.02,-.38,.36)),
        (44,3.2,(U3X-.70,U3Y-1.95,1.52),(U3X-.10,U3Y+.2,1.52),(U3X-.58,U3Y-1.75,1.52),(U3X-.08,U3Y+.2,1.54)),
        (52,3.2,(U4X-.75,U4Y-1.25,.30),(U4X+.0,U4Y-.10,.13),(U4X-.60,U4Y-1.12,.26),(U4X+.0,U4Y-.12,.12))],shake=.003)
save(list(US.values())+list(WS.values())+[E2,E3,h0_,h5_,h6_],exposure=.10)
