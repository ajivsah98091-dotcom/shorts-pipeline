"""Ugna part 3, 81 pictures = 9.25 to 12.625 s (he drinks, the hand stops), then (after the face picture poet_1, 12.625 to 14.75, 51 pictures) 14.75 to 24.417 s = 232 pictures: the water shines / where from? / nothing but dry land. 313 pictures."""
exec(open("/home/user/real/ubase.py").read())
A0=9.25; B0=14.75-81/24   # second of the part = own second + A0 (shot 0) or + B0 (later shots)
cuts([0,81/24,18.25-B0,21.5-B0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); plain(12.0,-.5,3.0,n=640,az=-25,el=52); stones(140,x=6,y0=-3,y1=9); bt=bigtree(); only(bt,[2,3]); haze((-42,-85),(.10,.30),col=(1,.88,.70),e=1.0); hills(-150,9,(.80,.66,.52),5)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(900,300,1)
for k_,(x_,y_,s_) in enumerate(((-14,-46,1.6),(17,-70,1.7))): baretree(x_,y_,s_,seed=11+k_)
[only(o,[0,1,2]) for o in S.objects if o.name=="near"]
mid=lambda s:F((CUT+[N/FPS])[s])+3; t0=lambda s:CUT[s]
u,ur=ugna(); v,vr=poet(); VS=[twin(v,vr,"V%d"%i) for i in range(3)]; US=[twin(u,ur,"U%d"%i) for i in range(4)]
for i in range(3): only(VS[i],[i])
for i in range(4): only(US[i],[i] if i in(2,) else [99])
only(ur,[99]); only(vr,[99]); seen={o.name for o in S.objects}
def mark(s):
    global seen; [only(o,s) for o in S.objects if o.name not in seen and (o.parent is None or o.parent.name in seen)]; seen={o.name for o in S.objects}
PX,PY=TX+.05,TY-.46
def sit(P,f,w=0,lean=0,nod=0,yaw=0): P.pose(f,PX,PY,0,spread=9,drop=.78,feet=((.50,0,0),(.42,0,0)),bend=(4+lean,4+lean+w,3+lean),neck=0,head=(nod,yaw,0),armL=(40,40,-60,20),armR=(40,40,-60,20))
# 0 he drinks; suddenly the hand stops
P=Actor(VS[0],ground=.0); hl,hr0=empty("HL0"),empty("HR0"); P.grip("l",hl); P.grip("r",hr0); P.curl("l",30); P.curl("r",30); l0,m0=fullota("LOTA0"); l0.rotation_mode="XYZ"
for f in range(1,N+1): t=(f-1)/FPS; d=tr(t,(.25,0),(.85,1)); s_=tr(t,(2.7,0),(2.95,1)); sit(P,f,.6*math.sin(t*1.7),0,2-13*d+9*s_)
S.frame_set(F(1.5)); hd=bonepos(VS[0],"head"); lips0=Vector((hd.x,hd.y-.135,hd.z+.035)); print("LIPS",tuple(lips0))
for f in range(1,N+1):
    t=(f-1)/FPS; d=tr(t,(.0,.15),(.85,1)); s_=tr(t,(2.70,0),(3.0,1)); a=math.radians(8+50*d+16*tr(t,(1.0,0),(2.0,1))-26*s_); R_=Matrix.Rotation(-a,3,"X"); lip=lips0+Vector((0,-.05*s_-.10*(1-d),-.045*s_-.32*(1-d))); jit=.0025*math.sin(t*31)*s_
    l0.location=lip-R_@Vector((0,.080,.203)); l0.rotation_euler=R_.to_euler(); l0.location.x+=jit; l0.keyframe_insert("location",frame=f); l0.keyframe_insert("rotation_euler",frame=f); c_=l0.location+R_@Vector((0,0,.095)); at(hl,f,c_+Vector((.15,.055,-.02))); at(hr0,f,c_+Vector((-.15,.055,-.02)))
bunhair(v,VS[0],f=30); drape(v,VS[0],f=30); D=drop(.0055); drops(5,lambda t:(lips0.x+.01,lips0.y-.03,lips0.z-.05),lambda q:(q.gauss(0,.02),-.05,0),1.2,3.1,.0,seed=4,me=D); mark([0])
# 1 the water in the lota begins to shine
P=Actor(VS[1],ground=.0); h1,h2=empty("H1"),empty("H2"); P.grip("l",h1); P.grip("r",h2); P.curl("l",30); P.curl("r",30); l1,m1=fullota("LOTA1"); glow(m1,((0,0),(t0(1)+.4,0),(17.0-B0,1.3),(17.35-B0,4.2),(18.3-B0,3.2)))
gl=bpy.data.lights.new("ganga","POINT"); gl.color=(.50,.80,1); gl.shadow_soft_size=.05; go=bpy.data.objects.new("ganga",gl); C.objects.link(go); go.location=(PX,PY-.62,.88)
for f in range(1,N+1): t=(f-1)/FPS; gl.energy=tr(t,(t0(1)+.4,0),(17.0-B0,1.2),(17.35-B0,9),(18.3-B0,7)); gl.keyframe_insert("energy",frame=f); w=math.sin(t*1.8); z=.62+.004*w; at(l1,f,(PX,PY-.62,z),(1.5*math.sin(t*4),1.5*math.cos(t*3),150)); at(h1,f,(PX+.155,PY-.55,z+.05)); at(h2,f,(PX-.155,PY-.55,z+.05)); sit(P,f,.5*w,0,10)
bunhair(v,VS[1],f=mid(1)); drape(v,VS[1],f=mid(1)); sh=pm("spark",(.7,.9,1),.3,Emission_Color=(.55,.85,1,1),Emission_Strength=14); sh.use_fake_user=True; me=bpy.data.meshes.new("sp"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=.0012); bm.to_mesh(me); bm.free(); me.materials.append(sh); q=random.Random(5)
for i in range(46):
    o=bpy.data.objects.new("spk",me); C.objects.link(o); a=q.uniform(0,6.28); r=.06*math.sqrt(q.random()); b=q.uniform(16.9,18.0)-B0; vz=q.uniform(.10,.26); k0=q.uniform(.6,1.5); p6=q.uniform(0,6)
    for f in range(1,N+1): t=(f-1)/FPS-b; at(o,f,(PX+r*math.cos(a)+.012*math.sin(t*5+p6),PY-.62+r*math.sin(a)+.012*math.cos(t*4+p6),.83+max(0,t)*vz)); s=k0*max(0,min(1,t*5))*max(0,1-max(0,t)/1.3); o.scale=(s,)*3; o.keyframe_insert("scale",frame=f)
mark([1])
# 2 "where did you bring this water from?" the servant stands before him
P=Actor(VS[2],ground=.0); h3=empty("H3"); P.grip("r",h3); P.curl("r",60); P.curl("l",30); l2,m2=fullota("LOTA2",em=.8); GX,GY=PX-.05,PY-.72
for f in range(1,N+1): t=(f-1)/FPS-t0(2); w=math.sin(t*2.2); z=.75+.02*w; at(h3,f,(GX,GY+.18,z)); at(l2,f,(GX,GY+.02,z-.225),(3*math.sin(t*3),3*w,140)); sit(P,f,.8*w,2,-9+3*w,-4)
bunhair(v,VS[2],f=mid(2)); drape(v,VS[2],f=mid(2)); A=Actor(US[2],ground=.0); A.curl("l",24); A.curl("r",24)
for f in range(1,N+1): t=(f-1)/FPS-t0(2); w=math.sin(t*1.7); n_=tr(t,(2.05,0),(2.35,1),(2.7,.2)); A.pose(f,PX+.42,PY-1.62,186,spread=-2,drop=.03,feet=((.06,0,4),(-.06,0,4)),bend=(3+3*n_,3+3*n_+.8*w,3),side=.7*w,neck=8+4*n_,head=(12+8*n_,0,0),armL=(47,-2,-14,8),armR=(47,-2,-14,8))
jata_down(u,US[2],f=mid(2)+10,front=.46,length=.44); dhotiback(u,US[2],f=mid(2)+10,front=True); dhotiback(u,US[2],f=mid(2)+10); HB=bonepos(US[2],"head"); drops(4,lambda t:(HB.x-.06,HB.y+.15,HB.z-.38),lambda q:(0,.02,0),t0(2)+.3,t0(3)-.3,.0,seed=8,me=drop(.0065)); mark([2])
fill((PX+2.2,PY+1.0,1.7),(PX,PY,.8),30,1.4,(1,.92,.80),spans=[0,2])
camera([(52,2.8,(PX+.52,PY+1.00,1.20),(PX+.03,PY-.32,.95),(PX+.42,PY+.84,1.16),(PX+.03,PY-.32,.93)),
        (58,2.6,(PX-.50,PY-1.24,1.46),(PX+.02,PY-.655,.755),(PX-.30,PY-1.04,1.40),(PX+.02,PY-.655,.775)),
        (40,3.0,(PX+1.25,PY+1.30,1.10),(PX+.24,PY-1.0,1.06),(PX+1.08,PY+1.08,1.04),(PX+.24,PY-1.0,1.02)),
        (26,8,(7.5,-2.5,3.2),(-6,16,1.0),(10.0,-7.0,6.5),(14,22,0))],shake=.004)
save(VS+US+[l0,l1,l2,hl,hr0,h1,h2,h3],exposure=-.12)
