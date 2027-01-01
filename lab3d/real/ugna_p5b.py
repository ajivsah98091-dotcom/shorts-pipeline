"""Ugna part 5, 244 pictures = 19.417 to 29.583 s (raised burning wood / he would leave for ever / one moment: time stands still), then (after the face poet_dusk, 29.583 to 31.833, 54 pictures) 31.833 to 37.708 s = 141 pictures: stop! / this is Shiva himself / the wood falls and goes out. 385 pictures."""
exec(open("/home/user/real/ubase.py").read())
A0=19.417; B0=31.833-244/24
cuts([0,22.833-A0,26.083-A0,244/24,34.0-B0,35.917-B0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); sari_mats(); house(); yard(); walls(); front(); back(); dl,dr=door(); dl.rotation_euler.z=math.radians(-92); dr.rotation_euler.z=math.radians(98); tulsi(2.7,-3.4); pot(1.65,-.40,1.1,.15); pot(-3.0,-.42,1.2,.15)
sunny(-62,24,e=3.8,col=(1,.52,.28),sky=.95); softsky(); day(jump(.9,.24,1.7,1.9,(.22,.02),1.7),sun=jump(.35,0,.35,.4,0,.4)); stove(-2.3,-1.75,-20); pot(-2.28,-1.73,.85,.36); see()
u,ur=ugna(); w_,wr=sushila(); v,vr=poet(); US=figs(u,ur,"U",(2,3,4)); WS=figs(w_,wr,"W",(0,2,3,5)); VS=figs(v,vr,"V",(3,)); cast(US,WS,VS); [only(r,[99]) for r in(ur,wr,vr)]; see()
WO=[]
def holdwood(s,x,y,face,p0,dv,seed=6,lit=30,size=1.1,still=None,n=26,drop_=None,**kw):
    """Sushila holds the burning wood up: p0(t) = place of her hand, dv(t) = direction of the wood"""
    R=WS[s]; A=Actor(R,ground=.0); h=empty("HW%d"%s); A.grip("r",h); A.curl("r",66); A.curl("l",40); E_,em=burnwood(.66,seed=seed); E_.rotation_mode="XYZ"; WO.append(E_)
    def fn(f,t):
        p=p0(t); at(h,f,p+Vector((.0,.045,-.02)))
        if not drop_ or t<drop_[0]: E_.location=p; E_.rotation_euler=dv(t).to_track_quat("Z","Y").to_euler()
        else: E_.location,E_.rotation_euler=drop_[1](t)
        E_.keyframe_insert("location",frame=f); E_.keyframe_insert("rotation_euler",frame=f); A.pose(f,x,y,face,spread=-1,drop=.02,feet=((.05,0,0),(-.04,0,0)),bend=(3,3,2),twist=-6,neck=2,head=(4,0,0),armL=(46,8,-40,30),armR=(20,60,-70,6))
    each(fn); return A,E_,em,(lambda t:tuple(p0(t)+dv(t)*.58))
U_=Vector((.2,-3.6)); W_=Vector((1.95,-2.72)); D_=(U_-W_).normalized(); FW=math.degrees(math.atan2(D_.x,-D_.y)); RT=Vector((-math.cos(math.radians(FW)),-math.sin(math.radians(FW))))
def hand2(t,z=1.66,a=.0): return Vector((W_.x+RT.x*.24+D_.x*.20,W_.y+RT.y*.24+D_.y*.20,z+.008*math.sin(t*11)*(1-a)))
def dir2(t,a=.0): return Vector((-D_.x*.10+.03*math.sin(t*5)*(1-a),-D_.y*.10,.95)).normalized()
# 0 the burning wood against the evening sky, seen from below
_,_,_,tip=holdwood(0,W_.x,W_.y,FW,lambda t:hand2(t,1.50+.16*tr(t,(.2,0),(2.6,1)))+Vector((RT.x*.24,RT.y*.24,0)),dir2,seed=4,lit=26); sari(w_,WS[0],mid(0)); fire("f0",tip,-1,99,size=1.25,n=30,e=6,light=26,seed=12); embers(120,tip,-.8,t0(1),vz=(.1,1.1),spread=.28,r=.003,seed=6); mark([0])
# 1 he would go away for ever: shining steps lead out of the gate and go out
FP=[(-.05+.10*(-1)**i+.02*i,-3.3-.50*i,math.pi+.03,(-1)**i) for i in range(10)]; prints(FP,[t0(1)+.45+.20*i for i in range(10)]); halo((.0,-9.2,1.25),1.9,9,keys=((t0(1),1),(t0(1)+1.3,.85),(t0(1)+2.6,0)),rays=.7); l1=lota("LOTA1",br,(.52,-3.25,gz(.52,-3.25)+.001)); l1.rotation_euler=(0,0,2.4); backlight((-1.8,-2.2,2.0),(0,-3.6,.1),26,.8,(.45,.70,1)); mark([1])
# 2 one moment: everything stands still, the sparks hang in the air
ST=(t0(2)-.25,t0(3)); _,_,_,tip=holdwood(2,W_.x,W_.y,FW,lambda t:hand2(t,1.66,1),lambda t:dir2(0,1),seed=6); sari(w_,WS[2],mid(2)); fire("f2",tip,t0(2)-1,99,size=1.2,n=30,e=6,light=46,seed=12,still=ST); embers(190,lambda t:tuple(Vector(tip(t))+Vector((D_.x,D_.y,0))*(.55*((t*7.3)%1))),t0(2)-1.1,t0(2)-.1,vz=(-.2,.9),spread=.75,r=.0036,seed=6,still=ST,life=(1.2,2.2))
A=Actor(US[2],ground=.0); [A.curl(s,20) for s in "lr"]; FU=FW+180; each(lambda f,t:A.pose(f,U_.x,U_.y,FU,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(2,2,2),neck=6,head=(11,0,0),armL=(47,-2,-14,8),armR=(47,-2,-14,8))); jata_down(u,US[2],f=mid(2),front=.46,length=.48); dhotiback(u,US[2],f=mid(2),front=True); dhotiback(u,US[2],f=mid(2)); mark([2])
# 3 stop! he throws himself forward with open arms, seen from behind
V3=(-.68,-1.05); A=Actor(VS[3],ground=.0); hl,hr0=empty("HV1"),empty("HV2"); A.grip("l",hl); A.grip("r",hr0); flat(A,g=5)
def fn(f,t):
    t-=t0(3); k=tr(t,(-.1,0),(.55,1)); y=V3[1]-.75*k; w=math.sin(t*9)*.010*k; lean=k; at(hl,f,(V3[0]+.30+.18*k,y-.25-.30*k,1.05+.42*k+w)); at(hr0,f,(V3[0]-.30-.18*k,y-.25-.30*k,1.05+.42*k-w)); A.pose(f,V3[0],y,6,spread=2,drop=.05+.03*k,hip=.06*k,feet=((-.30+.66*tr(t,(.0,0),(.45,1)),.10*math.sin(math.pi*min(1,max(0,t/.45))),4),(.20-.60*k,0,16*k)),bend=(5+4*k,5+4*k,4),neck=-2,head=(-4,0,0),armL=(20,62,-22,-10),armR=(20,62,-22,-10))
each(fn); bunhair(v,VS[3],f=mid(3)); drape(v,VS[3],f=mid(3)); dhotiback(v,VS[3],f=mid(3),m=shawlm)
_,_,_,tip=holdwood(3,W_.x,W_.y,FW,lambda t:hand2(t),dir2,seed=6); sari(w_,WS[3],mid(3)); fire("f3",tip,t0(3)-1,99,size=1.2,n=26,e=6,light=40,seed=13); embers(70,tip,t0(3)-.6,t0(4),vz=(.1,1.0),spread=.25,r=.0034,seed=9)
A3=Actor(US[3],ground=.0); [A3.curl(s,20) for s in "lr"]; each(lambda f,t:A3.pose(f,U_.x,U_.y,FU+20,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(2,2+.8*math.sin(t*1.7),2),neck=6,head=(11,0,0),armL=(47,-2,-14,8),armR=(47,-2,-14,8))); jata_down(u,US[3],f=mid(3),front=.46,length=.48); dhotiback(u,US[3],f=mid(3),front=True); mark([3])
# 4 this is Shiva himself: light breaks out around him
MX,MY=.2,-4.6; mahadev(u,US[4],MX,MY,face=0,f=mid(4),side=1); K4=((t0(4),.30),(t0(4)+.95,.50),(t0(4)+1.30,1.25),(t0(5),1.1)); halo((MX,MY+1.3,1.55),4.6,10,keys=K4,rays=1.0); halo((MX,MY+.8,1.75),1.9,7,keys=K4,rays=.5); backlight((MX+2.4,MY+1.0,1.8),(MX,MY,1.3),60,.8,(.45,.70,1)); backlight((MX-2.4,MY+1.0,1.8),(MX,MY,1.3),60,.8,(.45,.70,1)); backlight((MX,MY+1.5,2.6),(MX,MY-1.6,.3),60,1.8,keys=K4); sparks(70,lambda q:(MX+q.uniform(-1.4,1.4),MY+q.uniform(-.9,.7),q.uniform(.0,2.3)),t0(4),t0(5)-.2,life=1.4,r=.0030,m=pm("gold2",(1,.8,.5),.4,Emission_Color=(1,.80,.50,1),Emission_Strength=10),seed=5); mark([4])
# 5 the wood slips out of her hand, falls into the dust and goes out
TR,TH=36.72-B0,37.22-B0; X5,Y5=W_.x+RT.x*.10+D_.x*.42,W_.y+RT.y*.10+D_.y*.42; p5=lambda t:Vector((X5,Y5,1.02)); d5=lambda t:Vector((-D_.x*.15,-D_.y*.15,.95)).normalized(); G5=2*(1.02-.03)/(TH-TR)**2
def fall(t):
    u_=min(t,TH)-TR; k=u_/(TH-TR); z=1.02-.5*G5*u_**2; b=0 if t<TH else .05*abs(math.sin((t-TH)*15))*math.exp(-7*(t-TH)); d=d5(0).lerp(Vector((-.75,-.62,.03)),k**1.1).normalized(); return (X5+.10*k,Y5+.05*k,max(.032,z)+b),d.to_track_quat("Z","Y").to_euler()
A5,E5,em5,_=holdwood(5,W_.x,W_.y,FW,p5,d5,seed=6,drop_=(TR,fall)); each(lambda f,t:A5.curl("r",tr(t,(TR-.08,66),(TR+.12,12)),f)); sari(w_,WS[5],mid(5),veil_=False)
def tip5(t):
    if t<TR: return tuple(p5(t)+d5(t)*.56)
    p,e=fall(t); return tuple(Vector(p)+e.to_matrix()@Vector((0,0,.56)))
fire("f5",tip5,t0(5)-1,TH+.10,size=1.0,n=24,e=6,light=16,seed=15); each(lambda f,t:(setattr(em5,"default_value",9 if t<TH else 9*math.exp(-(t-TH)*5)),em5.keyframe_insert("default_value",frame=f))); tp=tip5(TH+.1); embers(90,tip5,t0(5)-.5,TH,burst=TH,vz=(.3,1.3),spread=.6,r=.003,seed=16,life=(.25,.6)); du=puffmat("dust",(.80,.60,.40),.35); puffs("d5",du,16,(tp[0]+.15,tp[1]+.12,.03),(0,0,.12),1.0,.05,.34,t0=TH,t1=TH+.10,seed=3,spread=.18); sm=puffmat("smoke",(.42,.42,.44),.30); puffs("s5",sm,14,(tp[0],tp[1],.05),(.03,.0,.34),1.2,.02,.14,t0=TH+.05,t1=99,seed=4,spread=.02); mark([5])
c2=Vector((W_.x,W_.y))-D_*1.55+Vector((D_.y,-D_.x))*-.62; t2=(U_+W_)/2
fill((c2.x-.2,c2.y+1.2,2.4),(t2.x,t2.y,1.2),34,1.4,(.70,.78,1),spans=[2]); fill((-1.6,-.4,2.4),(0,-1.6,1.2),16,1.2,(1,.80,.60),spans=[3])
camera([(40,3.4,(W_.x+D_.x*1.05-.25,W_.y+D_.y*1.05-.35,1.10),(W_.x+RT.x*.95,W_.y+RT.y*.95,2.06),(W_.x+D_.x*1.00-.10,W_.y+D_.y*1.0-.40,1.10),(W_.x+RT.x*.93,W_.y+RT.y*.93,2.22)),
        (30,4.0,(-.30,-2.15,.95),(.02,-5.4,.10),(-.25,-2.35,.90),(.05,-6.4,.25)),
        (27,4.0,(c2.x,c2.y,1.56),(t2.x-.10,t2.y+.05,1.56),(c2.x+.35,c2.y-.35,1.60),(t2.x-.10,t2.y+.10,1.58)),
        (28,3.6,(-.34,.85,1.60),(.42,-3.0,1.30),(-.26,.45,1.58),(.46,-3.0,1.32)),
        (44,4.0,(MX-.30,MY-2.9,.95),(MX,MY,1.55),(MX-.20,MY-2.4,1.00),(MX,MY,1.62)),
        (42,3.2,(X5-1.10,Y5-1.20,.62),(X5-.05,Y5,.66),(X5-1.00,Y5-1.10,.46),(X5-.22,Y5-.14,.14))],shake=.003)
save(list(US.values())+list(WS.values())+list(VS.values())+WO+[hl,hr0],exposure=.22)
