"""Ugna part 2, 24.5 to 37.667 s (316 pictures): noon in the month of Jeth: far away in the heat / they walk / burning ground / nothing anywhere / the lota is empty / he sinks down under the bare tree."""
exec(open("/home/user/real/ubase.py").read()); T0=24.5
cuts([0,26.708-T0,30.25-T0,31.875-T0,33.958-T0,35.958-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); plain(9.0,0,-1.0); stones(140,x=5,y0=-6,y1=9); only(bigtree(),[1,3,5]); [only(o,[0,1,2,4,5]) for o in S.objects if o.name=='near']
for k_,(x_,y_,s_) in enumerate(((-24,48,1.6),(36,74,1.7))): baretree(x_,y_,s_,seed=11+k_)
mid=lambda s:F((CUT+[N/FPS])[s])+3
u,ur=ugna(); v,vr=poet(); US=[twin(u,ur,"U%d"%i) for i in range(6)]; VS=[twin(v,vr,"V%d"%i) for i in range(6)]
for i in range(6): only(US[i],[i]); only(VS[i],[i])
only(ur,[99]); only(vr,[99]); seen={o.name for o in S.objects}
def mark(s):
    global seen; [only(o,s) for o in S.objects if o.name not in seen and (o.parent is None or o.parent.name in seen)]; seen={o.name for o in S.objects}
def hand_lota(r,s,side="r",dx=.072):
    S.frame_set(mid(s)); p=bonepos(r,"middle_02_"+side); a=r.rotation_euler.z; ox=(-1 if side=="r" else 1)*dx; l=lota("LOTA",br,(p.x+ox*math.cos(a),p.y+ox*math.sin(a),p.z-.203)); l.rotation_euler=(0,math.radians(-6),a+2.6); fixto(l,r,"hand_"+side); return l
def dressU(r,s): jata_down(u,r,f=mid(s),front=.2); dhotiback(u,r,f=mid(s)); dhotiback(u,r,f=mid(s),front=True)
def dressV(r,s): bunhair(v,r,f=mid(s)); drape(v,r,f=mid(s)); dhotiback(v,r,f=mid(s),m=shawlm,front=True,long=.14); dhotiback(v,r,f=mid(s),m=shawlm)
t0=lambda s:CUT[s]
# 0 far away, walking towards us
walk.walk(VS[0],N,speed=.8,x0=-.35,y0=27,face=0,step=.55,lean=8); walk.walk(US[0],N,speed=.8,x0=.75,y0=29,face=0,step=.55,phase=.3); dressU(US[0],0); dressV(VS[0],0); hand_lota(US[0],0); mark([0])
# 1 from behind: the poet drags himself along, the servant follows upright
sp=.72; walk.walk(VS[1],N,speed=sp,x0=-1.05,y0=-1.0-sp*t0(1),face=180,step=.46,lean=10,stoop=16,amp=.7); walk.walk(US[1],N,speed=sp,x0=.42,y0=-2.6-sp*t0(1),face=180,step=.52,phase=.35,lean=3); Actor(US[1]).curl("r",58); dressU(US[1],1); dressV(VS[1],1); hand_lota(US[1],1); mark([1])
# 2 bare feet on the burning ground
walk.walk(VS[2],N,speed=.60,x0=.0,y0=.55+.60*t0(2),face=0,step=.46,lean=6); walk.walk(US[2],N,speed=.60,x0=.75,y0=1.65+.60*t0(2),face=0,step=.46,phase=.4)
du=puffmat("dust",(.92,.76,.55),.45)
for i in range(4): puffs("ft%d"%i,du,5,(0+.08*(-1)**i,.45-.27*i,.03),(0,.05,.10),.9,.03,.22,t0=t0(2)+.15+.40*i,t1=t0(2)+.42+.40*i,seed=i+3,spread=.05)
mark([2])
# 3 from high up: two tiny men, nothing else
walk.walk(VS[3],N,speed=.8,x0=1.0,y0=1.0-.8*t0(3),face=180,step=.5,lean=9,stoop=12); walk.walk(US[3],N,speed=.8,x0=2.3,y0=-1.2-.8*t0(3),face=180,step=.5,phase=.3); dressU(US[3],3); dressV(VS[3],3); mark([3])
# 4 he turns the lota upside down: empty
A=Actor(US[4],ground=.0); X,Y_=0.2,-1.6; h=empty("H4"); h2=empty("H42"); A.grip("r",h); A.grip("l",h2); A.curl("r",38); A.curl("l",20); l4=lota("LOTA4",br); l4.rotation_mode="XYZ"; lc=Vector((X,Y_-.44,1.08))
for f in range(1,N+1):
    t=(f-1)/FPS-t0(4); a=tr(t,(.10,20),(.85,172),(1.05,166),(1.25,174),(1.45,168),(2.1,172)); R_=Euler((math.radians(a),0,.4)).to_matrix(); l4.location=lc-R_@Vector((0,0,.10)); l4.rotation_euler=R_.to_euler(); l4.keyframe_insert("location",frame=f); l4.keyframe_insert("rotation_euler",frame=f)
    at(h,f,lc+Vector((-.155,.055,.0))); at(h2,f,lc+Vector((.12,.03,-.24))); w=math.sin(t*1.7); A.pose(f,X,Y_,0,spread=-2,drop=.02,bend=(4,5+.7*w,5),neck=9,head=(12,0,0),armL=(40,34,-66,20),armR=(40,34,-66,20))
    
dressU(US[4],4); mark([4])
# 5 the poet falls on his knees beside the trunk
B=Actor(VS[5],ground=.0); PX,PY=TX+.75,TY-1.15; hb=empty("HT",(TX+.28,TY-.30,1.05)); B.curl("l",30); B.curl("r",26)
for f in range(1,N+1):
    t=(f-1)/FPS-t0(5); k=tr(t,(.15,0),(.95,1)); s_=tr(t,(.95,0),(1.15,1),(1.5,0)); fw=lambda a,b:a+(b-a)*k
    B.pose(f,PX,PY,195,spread=fw(-1,9),drop=fw(.05,.44)+.015*s_,hip=fw(.02,.08),feet=((fw(.10,-.24),.02*k,62*k),(fw(-.10,-.27),.02*k,62*k)),bend=(fw(12,24)+4*s_,fw(12,24)+4*s_,fw(8,16)),neck=fw(12,20),head=(fw(12,24),0,0),armL=(fw(46,34),fw(4,50),fw(-20,-40),12),armR=(fw(46,34),fw(4,44),fw(-20,-30),12))
walk.stand(US[5],N,TX-1.35,TY-1.75,115,seed=2); dressU(US[5],5); dressV(VS[5],5); hand_lota(US[5],5)
puffs("kn",du,14,(PX,PY+.05,.04),(.05,-.05,.16),1.4,.05,.45,t0=t0(5)+.85,t1=t0(5)+1.1,seed=9,spread=.14); mark([5])
c5=PX
camera([(135,5.6,(.15,-3.2,.30),(.14,3.0,.47),(.05,-3.4,.34),(.06,3.0,.50)),
        (40,4.5,(1.15,-5.9,1.30),(-.25,-1.0,1.12),(.95,-4.2,1.35),(-.25,2.0,1.08)),
        (50,3.5,(-1.15,-1.35,.22),(.10,.25,.17),(-1.05,-1.70,.20),(.10,-.15,.16)),
        (28,8,(5.5,-10.5,8.0),(.5,4,0),(6.8,-13.5,10.5),(.0,7,0)),
        (48,2.8,(X+.85,Y_-1.75,1.20),(X-.02,Y_-.40,1.02),(X+.66,Y_-1.52,1.12),(X-.02,Y_-.40,.98)),
        (34,5,(3.2,1.2,1.25),(.95,TY-1.4,.95),(2.9,1.8,1.05),(.75,TY-1.3,.75))],shake=.005)
for i in(0,3): US[i].delta_location=VS[i].delta_location=(0,0,-.033)
save(US+VS+[l4],exposure=-.12)
