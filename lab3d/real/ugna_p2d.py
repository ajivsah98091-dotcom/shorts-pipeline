"""Ugna part 2, 37.667 to 46.458 s (211 pictures): under the bare tree: bring me water! / he looks round / the hand takes the lota / he goes behind the thorn bushes."""
exec(open("/home/user/real/ubase.py").read()); T0=37.667
cuts([0,41.542-T0,43.375-T0,44.583-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); plain(12.0,-1.5,3.0,n=640,az=-25,el=52); stones(150,x=6,y0=-3,y1=9); bigtree(); haze((-42,-85),(.10,.30),col=(1,.88,.70),e=1.0); hills(-150,9,(.80,.66,.52),5)
[setattr(o,'scale',(900,300,1)) for o in S.objects if o.name.startswith('Plane')]
for k_,(x_,y_,s_) in enumerate(((-14,-46,1.6),(17,-70,1.7))): baretree(x_,y_,s_,seed=11+k_)
mid=lambda s:F((CUT+[N/FPS])[s])+3; t0=lambda s:CUT[s]
u,ur=ugna(); v,vr=poet(); US=[twin(u,ur,"U%d"%i) for i in range(4)]
for i in range(4): only(US[i],[i])
only(ur,[99]); only(vr,[0]); seen={o.name for o in S.objects}
def mark(s):
    global seen; [only(o,s) for o in S.objects if o.name not in seen and (o.parent is None or o.parent.name in seen)]; seen={o.name for o in S.objects}
# 0 the poet sits against the trunk and holds out the lota; the servant bends down to him
P=Actor(vr,ground=.0); PX,PY=TX+.05,TY-.46; hv=empty("HV"); P.grip("r",hv); P.curl("r",60); P.curl("l",30); lo=lota("LOTA",br); GX,GY=PX-.05,PY-.72
for f in range(1,N+1):
    t=(f-1)/FPS; k=tr(t,(.2,0),(1.0,1)); w=math.sin(t*2.6); z=.42+.33*k+.012*math.sin(t*9)*k; at(hv,f,(GX,GY+.18-.0*k,z)); at(lo,f,(GX+.0,GY+.02,z-.225),(4*math.sin(t*3),3*w,140))
    P.pose(f,PX,PY,0,spread=9,drop=.78,feet=((.50,0,0),(.42,0,0)),bend=(4+2*k,4+1.6*w,3+3*k),neck=2-4*k,head=(6-16*k+1.5*w,-4,5*(1-k)),armL=(40,30,-70,30),armR=(36,56,-26,8))
bunhair(v,vr,f=30); drape(v,vr,f=30)
A=Actor(US[0],ground=.0); A.curl("l",24); A.curl("r",24); UX,UY=PX+.42,PY-1.62
for f in range(1,N+1): t=(f-1)/FPS; k=tr(t,(.6,.45),(1.6,1)); w=math.sin(t*1.7); A.pose(f,UX,UY,186,spread=-2,drop=.03+.02*k,hip=-.03*k,feet=((.10,0,4),(-.12,0,4)),bend=(4+12*k,4+12*k+.8*w,3+9*k),neck=6+4*k,head=(10+4*k,0,0),armL=(46,2+30*k,-14-16*k,8),armR=(46,2+26*k,-14-14*k,8))
jata_down(u,US[0],f=60,front=.42,length=.46); dhotiback(u,US[0],f=60,front=True); dhotiback(u,US[0],f=60); mark([0])
# 1 he looks round: nothing in any direction
A=Actor(US[1],ground=.0); A.curl("l",24); A.curl("r",24); BX,BY=TX+.8,TY-2.6
for f in range(1,N+1): t=(f-1)/FPS-t0(1); y_=tr(t,(.05,0),(.55,44),(.80,44),(1.45,-46),(1.8,-46)); w=math.sin(t*1.7); A.pose(f,BX,BY,.25*y_,spread=-2,feet=((.06,0,4),(-.06,0,4)),bend=(2,2+.8*w,2),twist=.45*y_,neck=2,head=(1,.75*y_,0),armL=(47,0,-14,8),armR=(47,0,-14,8))
jata_down(u,US[1],f=mid(1),front=.1); dhotiback(u,US[1],f=mid(1)); mark([1])
# 2 the hand takes the lota from the ground
A=Actor(US[2],ground=.0); QX,QY=TX+1.5,TY-1.6; h=empty("H2"); A.grip("r",h); l2=lota("LOTA2",br); A.curl("l",30)
for f in range(1,N+1):
    t=(f-1)/FPS-t0(2); k=tr(t,(-.15,0),(.36,1)); up=tr(t,(.46,0),(1.15,1)); g=tr(t,(.30,14),(.46,58))
    if f==1 or t>-.3: A.curl("r",g,f)
    at(h,f,(QX-.055+.10*(1-k),QY+.20*(1-k)+.02,.280+.22*(1-k)+.46*up)); at(l2,f,(QX,QY,gz(0,0)*0+.004+.46*up),(5*math.sin(t*9)*up*(1-up)*4,4*up,200))
    A.pose(f,QX-.14,QY+.60,0,drop=.42-.10*up,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(24-6*up,22-6*up,18),neck=8,head=(10,0,0),armL=(40,30,-60,20),armR=(34,58,-24,8),spread=10)
jata_down(u,US[2],f=mid(2)+8,front=.3); dhotiback(u,US[2],f=mid(2)+8); mark([2])
# 3 behind the thorn bushes
KX,KY=-5.2,3.0; Bu=[(thorn(KX+a,KY+b,h_,seed=20+i),i) for i,(a,b,h_) in enumerate(((-.75,.0,1.75),(.62,.1,1.65),(-.15,1.15,1.9),(-1.6,.7,1.8),(1.55,.75,1.8),(.8,1.6,1.9),(-1.0,1.9,1.9)))]
walk.walk(US[3],N,speed=.95,x0=KX-.05,y0=KY-1.55-.95*t0(3),face=180,step=.55,lean=5); Actor(US[3]).curl("r",58); jata_down(u,US[3],f=mid(3),front=.1); dhotiback(u,US[3],f=mid(3)); S.frame_set(mid(3)); p=bonepos(US[3],"middle_02_r"); l3=lota("LOTA3",br,(p.x+.072,p.y+.01,p.z-.203)); l3.rotation_euler=(0,-.1,-.35); fixto(l3,US[3],"hand_r")
for o,i in Bu:
    for f in range(1,N+1): t=(f-1)/FPS-t0(3); sg=-1 if i in(0,3,6) else 1; o.rotation_euler=(.0,sg*(.16*tr(t,(.35+.35*(i>1),0),(.8+.35*(i>1),1),(1.7+.2*(i>1),.0))+.012*math.sin(t*6+i)),.02*math.sin(t*5+i)); o.keyframe_insert("rotation_euler",frame=f)
du=puffmat("dust",(.92,.76,.55),.4); puffs("d3",du,8,lambda t:(KX,KY-1.4+.95*(t-t0(3)),.04),(.03,.1,.10),1.0,.04,.30,t0=t0(3),t1=t0(3)+1.6,seed=5,spread=.08); mark([3])
fill((PX+2.2,PY+1.0,1.7),(PX,PY,.8),30,1.4,(1,.92,.80),spans=[0])
camera([(40,3.0,(PX+1.25,PY+1.30,1.10),(PX+.24,PY-1.0,1.04),(PX+1.05,PY+1.05,1.02),(PX+.24,PY-1.0,.99)),
        (40,4.0,(BX+.42,BY+1.55,1.78),(BX,BY-.4,1.64),(BX+.20,BY+1.80,1.80),(BX,BY-.4,1.62)),
        (52,2.6,(QX-.95,QY-1.15,.46),(QX-.03,QY+.02,.20),(QX-.86,QY-1.05,.56),(QX-.03,QY+.02,.42)),
        (36,3.6,(KX+.55,KY-4.2,1.25),(KX,KY-.3,1.0),(KX+.35,KY-3.5,1.20),(KX,KY+.2,1.02))],shake=.004)
save([vr]+US+[lo,l2,h,hv],exposure=-.12)
