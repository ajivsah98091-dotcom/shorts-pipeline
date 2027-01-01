"""Ugna part 6, 22.75 to 35.958 s (317 pictures): he falls / the lota rolls into the dark / one drop of light, a hand sets down the full lota: Malik, shall I bring water? / he turns round / light between the trees, Mahadev."""
exec(open("/home/user/real/ubase.py").read()); T0=22.75
cuts([0,25.583-T0,26.958-T0,30.583-T0,31.917-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); exec(open("/home/user/real/uwild.py").read()); see()
MX,MY=.0,-7.2; CLR=lambda x,y:math.hypot(x,y)>2.1 and not(abs(x)<1.5 and -15<y<5.5); forest(x0=-14,x1=14,y0=-22,y1=9,n=100,free=CLR,under=330); slab("fend",pm("dkg",(.008,.013,.010),1),-60,60,-54,-52,-1,16,cell=20,bev=0)
sunny(-50,40,e=7.5,col=(1,.86,.62),sky=1.0); softsky(2.0); day(jump(.13,.11,.010,(.05,.07),.05),sun=jump(0,0,0,0,0)); ml=bpy.data.lights.new("moon9","SUN"); ml.angle=.04; ml.color=(.50,.68,1); mo=bpy.data.objects.new("moon9",ml); C.objects.link(mo); mo.rotation_euler=(math.radians(38),math.radians(-24),0); MK=jump(1,.9,0,.25,.10); each(lambda f,t:(setattr(ml,"energy",2.8*tr(t,*MK)),ml.keyframe_insert("energy",frame=f))); fog((-11,-17,-26,-38),(.05,.08,.14,.25),(.50,.62,.75),.12)
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(2,4)); VS=figs(v,vr,"V",(0,3,4)); cast(US,VS); only(ur,[99]); only(vr,[99]); see()
# 0 he staggers and falls on his knees and hands
A=Actor(VS[0],ground=.0); h1,h2=empty("H1"),empty("H2"); A.grip("r",h1); A.grip("l",h2); A.curl("l",16); FL=24.90-T0; KN=24.35-T0; l0=lota("LOTA0",br); l0.rotation_mode="QUATERNION"
def px(t): return .10*math.sin(t*3.1),2.6-.85*min(t,KN)-.28*tr(t,(KN,0),(FL+.1,1))
def fn(f,t):
    x,y=px(t); k=tr(t,(KN-.25,0),(KN+.10,1)); d=tr(t,(FL-.18,0),(FL+.12,1)); st=math.sin(t*5.6)*(1-k); w=math.sin(t*3); A.curl("r",62-46*d,f)
    at(h1,f,(x-.34+.04*k,y-.14-.14*k-.34*d,.90-.22*k-.60*d)); at(h2,f,(x+.30-.04*k,y-.20-.12*k-.36*d,1.0-.16*k-.77*d))
    A.pose(f,x,y,0+6*st,sway=.03*st,side=5*st,spread=2+7*k,drop=.06+.36*k+.10*d,hip=.02+.06*k-.10*d,feet=((.22*st*(1-k)-.24*k,.05*max(0,st)*(1-k)+.02*k,62*k),(-.22*st*(1-k)-.27*k,.05*max(0,-st)*(1-k)+.02*k,62*k)),bend=(12+6*k+16*d,13+6*k+16*d+w*(1-d),9+10*d),neck=12-4*d,head=(12+4*d,0,0),armL=(36,40,-30,8),armR=(40,24,-36,10))
each(fn); dressV(VS[0],F(FL+.2)); S.frame_set(F(FL-.3)); p=bonepos(VS[0],"middle_02_r"); off=Vector((-.03,-.072,-.20)); GZ=fz(-.3,0)
def fl(f,t):
    S_=t-(FL-.02)
    if S_<0: q_=Vector(h1.matrix_world.translation) if 0 else None; x,y=px(t); k=tr(t,(KN-.25,0),(KN+.10,1)); d=tr(t,(FL-.18,0),(FL+.12,1)); c=Vector((x-.34+.04*k,y-.14-.14*k-.34*d,.90-.22*k-.60*d))+Vector((-.02,-.16,-.24)); l0.location=c; l0.rotation_quaternion=Quaternion((1,0,0),.12*math.sin(t*4))
    else: k=min(1,S_/.9); x,y=px(FL); c=Vector((x-.40-.10*k,y-.68-.75*(1-(1-k)**2),.10+fz(-.4,0))); R_=Quaternion((1,0,0),-1.2+7.2*(1-(1-k)**2))@Quaternion((0,1,0),math.radians(90)); l0.location=c-R_@Vector((0,0,.10)); l0.rotation_quaternion=R_
    l0.keyframe_insert("location",frame=f); l0.keyframe_insert("rotation_quaternion",frame=f)
each(fl); fill((2.8,-2.6,2.6),(0,.4,.8),60,1.3,(.50,.68,1),spans=[0]); fill((-2.6,3.4,2.4),(0,1,1),30,1.3,(.50,.68,1),spans=[0]); mark([0])
# 1 the lota rolls away into the dark
L=lota("LOTA1",br); E=empty("ROLL"); L.parent=E; L.location=(0,0,-.100); E.rotation_mode="QUATERNION"
def fn(f,t): u_=max(0,t-t0(1)); s=1.9*(1-math.exp(-1.25*u_))/.82; y=.9-s*.80; x=.06*math.sin(y*2.2); z=.104+fz(x,y)+.012*abs(math.sin(s*9))*math.exp(-u_*1.2); E.location=(x,y,z); E.rotation_quaternion=Quaternion((1,0,0),s*.80/.104)@Quaternion((0,1,0),math.radians(86)); E.keyframe_insert("location",frame=f); E.keyframe_insert("rotation_quaternion",frame=f)
each(fn); fill((1.8,-1.4,1.6),(0,0,.1),26,1.0,(.50,.68,1),spans=[1]); mark([1])
# 2 black; one drop of light falls; then a hand sets the lota down, full to the brim
GX,GY=.0,-.4; gz_=fz(GX,GY); T1=27.75-T0; falldrop((GX+.02,GY-.02,1.3),T1-.50,ground=gz_+.03,r=.0085); spot(GX+.02,GY-.02,T1,z=gz_+.035,r=.24,hold=.55,e=1.6); TS=30.15-T0
l2,m2=fullota("LOTA2",em=0); glow(m2,((T1,0),(28.9-T0,.5),(TS,2.4),(30.5-T0,3.0))); A=Actor(US[2],ground=gz_-.02); h3=empty("H3"); A.grip("r",h3)
def fn(f,t): k=tr(t,(28.85-T0,0),(TS,1)); up=tr(t,(TS+.10,0),(TS+.42,1)); c=Vector((GX,GY,gz_+.035+.78*(1-k))); at(l2,f,c,(2*math.sin(t*3)*(1-k),2*math.sin(t*2.3)*(1-k),150)); A.curl("r",52-34*up,f); at(h3,f,(c.x-.10-.05*up,c.y+.12+.06*up,c.z+.255+.10*up if 1 else 0)); A.pose(f,GX-.34,GY+.66,-14,drop=.42,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(6+20*k,6+20*k,4+14*k),neck=10,head=(14,0,0),armL=(42,10,-40,20),armR=(32,60,-22,6),spread=9)
each(fn); jata_down(u,US[2],f=F(TS),front=.35,length=.44); dhotiback(u,US[2],f=F(TS),front=True)
lightat((GX+.05,GY-.10,gz_+.42),3.2,keys=((T1,0),(28.9-T0,.25),(TS,1),(30.5-T0,1.25))); backlight((GX+1.3,GY+1.5,1.5),(GX,GY,.3),26,.7,(.45,.68,1),keys=((T1,0),(29.0-T0,.35),(29.8-T0,1))); mark([2])
# 3 he turns round
P=Actor(VS[3],ground=.02); h4,h5=empty("H4"),empty("H5"); P.grip("l",h4); P.grip("r",h5); P.curl("l",16); P.curl("r",16); KX,KY=.1,-.2
def bow6(P,f,t,a,b,k,hl,hr_): P.pose(f,KX,KY,a,spread=9,drop=.46,hip=-.02,feet=((-.24,.02,62),(-.27,.02,62)),bend=(20-14*k,20-14*k,14-10*k),twist=20*k*b,neck=8-8*k,head=(10-16*k,42*k*b,0),armL=(38,44-30*k,-30,8),armR=(38,44-10*k,-30,8)); at(hl,f,(KX+.34*math.cos(math.radians(a))+.10,KY+.10-.1*k,.20+.34*k)); at(hr_,f,(KX-.30,KY-.44+.1*k,.16+.20*k))
each(lambda f,t:bow6(P,f,t,30,-1,tr(t,(30.70-T0,0),(31.35-T0,1)),h4,h5)); dressV(VS[3],F(31.2-T0)); K3=((30.6-T0,.05),(31.4-T0,.8),(31.9-T0,1.1)); backlight((KX-1.5,KY-3.2,1.9),(KX,KY,.9),240,1.2,(1,.86,.62),keys=K3); backlight((KX+1.8,KY+1.6,2.2),(KX,KY,.9),26,1.2,(.45,.66,1)); mark([3])
# 4 light between the trees; in the light: Mahadev
mahadev(u,US[4],MX,MY,face=180,f=mid(4),side=1); K4=((t0(4),.20),(33.0-T0,.55),(33.9-T0,.60),(35.0-T0,1.15),(35.9-T0,1.30)); halo((MX,MY+1.4,1.6),4.6,10,keys=K4,rays=1.0); halo((MX,MY+.9,1.75),1.9,7,keys=K4,rays=.5)
for o in [o for o in S.objects if o.name.startswith("halo") and o.name not in seen]: o.location.y=MY-(o.location.y-MY)     # the light stands behind him, seen from +y
ry=rays((MX,MY-1.0,2.6),[(a,MY+9,b) for a,b in((-4.2,3.4),(-2.4,1.0),(-1.0,4.6),(1.3,4.2),(2.9,1.6),(4.6,3.2),(.2,.3))],alpha=.10,col=(.72,.84,1)); backlight((MX,MY-2.2,2.4),(MX,MY+5.0,.4),700,1.6,(1,.88,.68),keys=K4); backlight((MX+2.2,MY-1.2,1.8),(MX,MY,1.3),60,.8,(.45,.70,1)); backlight((MX-2.2,MY-1.2,1.8),(MX,MY,1.3),60,.8,(.45,.70,1)); sparks(90,lambda q:(MX+q.uniform(-2.2,2.2),MY+q.uniform(-.8,4),q.uniform(.2,2.8)),t0(4)-.8,35.7-T0,life=2.0,r=.0034,m=pm("gold2",(1,.8,.5),.4,Emission_Color=(1,.80,.50,1),Emission_Strength=10)); P4=Actor(VS[4],ground=.0); a4,b4=empty("A4"),empty("B4"); P4.grip("l",a4); P4.grip("r",b4); flat(P4); QX,QY=.75,MY+3.3; JT=33.9-T0
def fn(f,t): k=tr(t,(JT,0),(JT+.9,1)); w=.8*math.sin(t*1.8); kneel(P4,f,QX,QY,0,w=w,nod=-10+4*k,join=(a4,b4,.056+.14*(1-k),.80+.20*k,.34)); palms(P4,f)
each(fn); dressV(VS[4],mid(4)); mark([4])
camera([(32,3.6,(1.75,-2.3,.72),(-.10,1.2,.90),(1.60,-2.1,.60),(-.15,.35,.52)),(38,3.4,(.85,1.55,.52),(.0,.35,.10),(.55,1.25,.40),(.02,-.75,.08)),(50,3.0,(GX+.95,GY-1.35,.62),(GX-.02,GY+.02,gz_+.24),(GX+.80,GY-1.15,.50),(GX-.02,GY+.02,gz_+.20)),(44,3.2,(KX+.75,KY+1.75,1.35),(KX-.02,KY-.1,.98),(KX+.60,KY+1.50,1.30),(KX-.05,KY-.1,1.02)),(32,4.5,(QX-.55,QY+2.5,1.35),(MX+.10,MY,1.45),(QX-.50,QY+1.9,1.20),(MX+.08,MY,1.50))],shake=.003)
save(list(US.values())+list(VS.values())+[l0,l2,E,h1,h2,h3,h4,h5,a4,b4],exposure=.10)
