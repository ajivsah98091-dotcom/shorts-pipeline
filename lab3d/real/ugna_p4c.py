"""Ugna part 4, 24.792 to 27.417 s (63 pictures; replaces the first 63 of the second half of ugna_p4b.py, where the door stood in the way): he stretches out his hand to stop the servant, and draws it back."""
exec(open("/home/user/real/ubase.py").read()); B0=24.792
cuts([0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); house(); yard(); walls(); front(); back(); tulsi(2.7,-3.4)
sunny(-66,17,e=4.8,col=(1,.66,.38),sky=.95); softsky(); day(((0,2.6),(99,2.6)),sun=((0,1),(99,1))); see()
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(0,)); VS=figs(v,vr,"V",(0,)); only(ur,[99]); only(vr,[99])
PX,PY=.35,-1.75; P=Actor(VS[0],ground=.0); hr2=empty("HR2"); P.grip("r",hr2); flat(P,g=8,sides="r"); P.curl("l",28); R1,R2,R3=25.05-B0,25.95-B0,26.34-B0
def fn(f,t):
    k=tr(t,(R1,0),(R2,1),(R3,1),(R3+.75,.20)); j=tr(t,(R2,0),(R3,1),(R3+.3,0))*.006*math.sin(t*40); at(hr2,f,(PX-.30-.16*k+j,PY-.14-.44*k,.98+.40*k+j)); P.pose(f,PX,PY,-22,spread=-1,drop=.02,feet=((-.08,0,4),(.06+.10*k,0,2)),bend=(2+3*k,2+4*k,3),neck=3,head=(4+6*(1-k),-6,0),armL=(47,-3,-15,8),armR=(36,46,-34,6))
each(fn); bunhair(v,VS[0],f=F(R2)); drape(v,VS[0],f=F(R2)); dhotiback(v,VS[0],f=F(R2),m=shawlm); _,B2,fw,rt=sweep(US[0],0,-1.35,-3.75,20,T=1.1); dhotiback(u,US[0],f=mid(0)); jata_down(u,US[0],f=mid(0),front=.2); du=puffmat("dust",(.85,.62,.40),.35); puffs("sw",du,20,lambda t:(-1.0,-4.45,.03),(.02,-.10,.10),1.1,.04,.26,t0=-.3,t1=2.6,seed=5,spread=.10); lo=lota("LOTA",br,(-.35,-3.3,gz(-.35,-3.3)+.001)); lo.rotation_euler=(0,0,2.5)
fill((1.6,-.3,2.6),(PX,PY,1.2),20,1.2,(1,.80,.60))
camera([(34,3.6,(.72,-.15,1.84),(-.42,-3.0,1.04),(.62,-.32,1.82),(-.46,-3.0,1.06))],shake=.003)
save([US[0],VS[0],B2,hr2],exposure=.10)
