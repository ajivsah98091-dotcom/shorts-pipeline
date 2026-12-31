"""Ugna part 3, 0 to 9.25 s (222 pictures): behind the thorn bushes the hair falls open / water on dry ground, one green blade / he comes back / the lota full to the brim."""
exec(open("/home/user/real/ubase.py").read()); T0=0
cuts([0,1.875,5.5,7.208]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep()
mid=lambda s:F((CUT+[N/FPS])[s])+3; t0=lambda s:CUT[s]
WX,WY=0.0,0.0; wet=empty("wet",(WX,WY,0))
for t,s in((1.8,.03),(2.6,.09),(4.0,.26),(5.5,.42)): wet.scale=(s,s,s); wet.keyframe_insert("scale",frame=F(t))
g1,_=ground("near",11.0,0,1.5,n=680,wet=wet); g2,_=ground("far",460,0,120,n=60,amp=.0,scale=2.4); g2.location.z=-.035
hills(260,14,(.42,.34,.28),2); hills(170,7,(.48,.36,.26),7); hills(-150,9,(.80,.66,.52),5); sunny(140,48,e=8.0,col=(1,.90,.74),sky=.85); haze((22,45,90,-42,-85),(.04,.09,.20,.10,.30),col=(1,.88,.70),e=1.0)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(900,300,1)
stones(110,x=5,y0=-3,y1=7,keep=lambda a,b:math.hypot(a,b)>.35)
BU=[thorn(a,b,h_,seed=40+i) for i,(a,b,h_) in enumerate(((-1.5,2.4,1.9),(-.3,2.9,2.0),(.9,2.6,1.8),(2.1,2.9,2.0),(-2.8,3.0,1.9),(3.3,2.5,1.8)))]
u,ur=ugna(); v,vr=poet(); US=[twin(u,ur,"U%d"%i) for i in range(4)]; VS=twin(v,vr,"V3")
for i in range(4): only(US[i],[i])
only(ur,[99]); only(vr,[99]); only(VS,[3]); seen={o.name for o in S.objects}
def mark(s):
    global seen; [only(o,s) for o in S.objects if o.name not in seen and (o.parent is None or o.parent.name in seen)]; seen={o.name for o in S.objects}
# 0 his back: both hands leave the knot, the hair falls
A=Actor(US[0],ground=.0); UX,UY=.0,1.1; hl,hr0=empty("HL0"),empty("HR0"); A.grip("l",hl); A.grip("r",hr0); A.curl("l",34); A.curl("r",34); FT=.42
for f in range(1,N+1):
    t=(f-1)/FPS; k=tr(t,(.30,0),(1.0,1)); sh=math.sin((t-FT)*9)*math.exp(-2.2*max(0,t-FT))*(t>FT)
    A.pose(f,UX,UY,180,spread=-2,feet=((.06,0,4),(-.06,0,4)),drop=.02,bend=(2,2,2),neck=-2-5*tr(t,(.2,0),(.6,1),(1.2,.3)),head=(-6*tr(t,(.2,0),(.6,1),(1.3,.2)),9*sh,3*sh),armL=(20,-60,-95,30),armR=(20,-60,-95,30))
    for h,sg in((hl,-1),(hr0,1)): at(h,f,(UX+sg*(.10+.30*k),UY-.13-.02*k,2.0-.42*k*k-.05*k))
jo=jata_down(u,US[0],f=F(FT),front=.10,length=.62); hb=jo.data; n_=len(hb.vertices); co_=np.empty(n_*3,np.float32); hb.vertices.foreach_get("co",co_); co_=co_.reshape(-1,3); S.frame_set(F(FT)); h1=bonepos(US[0],"head",True); h0=bonepos(US[0],"head"); kn=np.array(h1+(h1-h0)*.10+Vector((0,-.02,0))); d_=co_-kn; r_=np.linalg.norm(d_,axis=1,keepdims=True)
a_=r_*9; up_=kn+np.concatenate([np.cos(a_+d_[:,:1]*20)*.055,np.sin(a_+d_[:,:1]*20)*.055,(np.sin(a_*1.7)*.045)+.02],1)+d_*.10; low=np.clip((kn[2]-.10-co_[:,2:3])/.10,0,1); up_=np.where(low>0,up_*low+co_*(1-low),co_)
jo.shape_key_add(name="b"); K=jo.shape_key_add(name="up"); K.data.foreach_set("co",up_.astype(np.float32).ravel())
for f in range(1,N+1): t=(f-1)/FPS; q_=max(0,(t-FT)/.42); K.value=1-min(1,q_*q_) if q_<1 else .07*math.sin((q_-1)*7)*math.exp(-2.4*(q_-1)); K.slider_min=-1; K.keyframe_insert("value",frame=f)
dhotiback(u,US[0],f=10); drops(30,lambda t:(UX+.12*math.sin(t*37),UY-.15,1.55+.1*math.sin(t*11)),lambda q:(q.gauss(0,.5),-.3,q.uniform(.0,.7)),FT+.3,1.8,.0,seed=5,me=drop(.006)); mark([0])
# 1 water on the dry ground; one green blade
[stream("w%d"%i,WX+dx,WY+dy,r,.75,.0,i*3.1,a) for i,(dx,dy,r,a) in enumerate(((0,0,.0120,.018),(.016,.008,.0055,.012),(-.014,-.008,.0050,.010)))]
drops(120,lambda t:(WX,WY,.012),lambda q:(q.gauss(0,.40),q.gauss(0,.40),q.uniform(.6,1.7)),1.7,5.5,.0,seed=3,me=drop(.0032)); drops(40,lambda t:(WX,WY,.012),lambda q:(q.gauss(0,.65),q.gauss(0,.65),q.uniform(1.0,2.2)),1.7,5.5,.0,seed=8,me=drop(.0045))
lk=[]; q=random.Random(6)
for i in range(46): a=q.uniform(0,6.28); r=q.uniform(0,.05); x,y=WX+r*math.cos(a),WY+r*math.sin(a)+.01; e=.40+q.uniform(0,.10); lk.append(smooth_line([(x*1.6,y*1.6,1.0),(x*1.3+q.gauss(0,.006),y*1.3,.80),(x+q.gauss(0,.008),y+q.gauss(0,.008),.60),(x+q.gauss(0,.008),y,e)],5))
strands("locks",hairm,lk,.0062)
su=lathe("puddle",[(.001,.004),(.04,.0042),(.07,.0030),(.085,.0)],wat,(WX,WY,.006),n=40,dent=.35)
for t,s in((1.875,.35),(3.0,.9),(5.5,1.75)): su.scale=(s,s,1); su.keyframe_insert("scale",frame=F(t))
gm=pm("sprout",(.10,.34,.04),.4)
for i,(dx,dy,h_,ts,a) in enumerate(((.115,-.075,.105,3.35,.3),(.128,-.070,.075,3.7,-.8),(.106,-.066,.060,3.95,1.6))):
    L=smooth_line([(0,0,-.01),(.004,0,h_*.4),(.014*math.cos(a),.014*math.sin(a),h_*.8),(.040*math.cos(a),.040*math.sin(a),h_)],6); vv=[];ff=[]
    for j,pp in enumerate(L): w_=.0065*math.sin(math.pi*min(1,.18+.82*j/(len(L)-1)))*(1 if i else 1.25); s_=Vector((-math.sin(a),math.cos(a),0)); vv+=[pp-s_*w_,pp+Vector((0,0,-w_*.35)),pp+s_*w_]
    ff=[(3*j+c_,3*j+c_+1,3*j+c_+4,3*j+c_+3) for j in range(len(L)-1) for c_ in(0,1)]; me=bpy.data.meshes.new("blade"); me.from_pydata(vv,[],ff); o=obj("blade",me,gm); o.location=(WX+dx,WY+dy,0); so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.0007; sb=o.modifiers.new("s","SUBSURF"); sb.levels=1; sb.render_levels=2
    for f in range(1,N+1): t=(f-1)/FPS; k=tr(t,(ts,0.02),(ts+1.3,1)); o.scale=(k,k,k); o.rotation_euler=(.05*math.sin(t*4+i),.06*math.sin(t*3+i),(1-k)*1.2); o.keyframe_insert("scale",frame=f); o.keyframe_insert("rotation_euler",frame=f)
mark([1])
# 2 he comes back out of the bushes
walk.walk(US[2],N,speed=1.0,x0=.35,y0=1.55+1.0*5.5,face=0,step=.56,lean=4); A2=Actor(US[2]); A2.curl("r",58); jata_down(u,US[2],f=mid(2),front=.42,length=.52); dhotiback(u,US[2],f=mid(2),front=True); dhotiback(u,US[2],f=mid(2)); S.frame_set(mid(2)); p=bonepos(US[2],"middle_02_r"); l2=lota("LOTA2",br,(p.x-.072,p.y,p.z-.203)); l2.rotation_euler=(0,.08,2.6); fixto(l2,US[2],"hand_r")
drops(16,lambda t:(p.x-.10,p.y+.06-1.0*(t-(mid(2)-1)/FPS),p.z-.02),lambda q:(q.gauss(-.1,.12),-.9+q.gauss(0,.1),q.uniform(.1,.5)),5.5,7.2,.0,seed=9,me=drop(.0055)); mark([2])
# 3 full to the brim, in front of the poet
MX,MY=-3.2,-1.2; LZ=.70; l3=lota("LOTA3",br); me=bpy.data.meshes.new("surf"); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=70,y_segments=70,size=.080); [bm.verts.remove(q_) for q_ in [q_ for q_ in bm.verts if q_.co.length>.0785]]; bm.to_mesh(me); bm.free(); sf=obj("surf",me,wat); wv=sf.modifiers.new("w","WAVE"); wv.height=.0045; wv.width=.016; wv.narrowness=80; wv.speed=.010; wv.time_offset=-200; sf.parent=l3; sf.location=(0,0,.2035)
fl=lathe("body",[(.001,.150),(.05,.152),(.056,.176),(.066,.196),(.0785,.2030),(.001,.2030)],pm("deep",(.10,.16,.17),.08),(0,0,0),n=48); fl.parent=l3; fl.scale=(1,1,.97)
A3=Actor(US[3],ground=.0); h3l,h3r=empty("H3L"),empty("H3R"); A3.grip("l",h3l); A3.grip("r",h3r); A3.curl("l",30); A3.curl("r",30)
for f in range(1,N+1):
    t=(f-1)/FPS-t0(3); k=tr(t,(-.1,0),(.7,1)); z=LZ+.10*(1-k)+.003*math.sin(t*5); c_=(MX,MY+.10*(1-k),z); at(l3,f,c_,(1.5*math.sin(t*4),1.5*math.cos(t*3.3),200)); at(h3l,f,(c_[0]+.155,c_[1]+.075,z+.045)); at(h3r,f,(c_[0]-.155,c_[1]+.075,z+.045)); w=math.sin(t*1.8)
    A3.pose(f,MX,MY+.52,0,drop=.42,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(12,12+w,8),neck=8,head=(14,0,0),armL=(40,34,-60,20),armR=(40,34,-60,20),spread=10)
jata_down(u,US[3],f=mid(3),front=.42,length=.44); dhotiback(u,US[3],f=mid(3),front=True)
B=Actor(VS,ground=.0); hv,hw=empty("HV"),empty("HW"); B.grip("r",hv); B.grip("l",hw); B.curl("r",24); B.curl("l",24)
for f in range(1,N+1): t=(f-1)/FPS-t0(3); k=tr(t,(.75,0),(1.7,1)); q9=.010*math.sin(t*13); at(hv,f,(MX+.24-.07*k,MY-.36+.20*k,LZ-.02+.05*k+q9)); at(hw,f,(MX-.24+.07*k,MY-.36+.20*k,LZ-.02+.05*k-q9)); B.pose(f,MX,MY-.80,180,spread=9,drop=.74,feet=((.46,0,0),(.42,0,0)),bend=(8+4*k,8+4*k,6),neck=2,head=(4,0,0),armL=(38,48,-40,14),armR=(38,48,-40,14))
drops(26,lambda t:(MX+.086*math.cos(t*41),MY+.086*math.sin(t*41),LZ+.205),lambda q:(q.gauss(0,.08),q.gauss(0,.08),0),7.3,9.2,.0,seed=12,me=drop(.0042),spread=.003); drape(v,VS,f=mid(3)); mark([3])
fill((MX-1.6,MY-1.6,1.9),(MX,MY,.8),22,1.2,(1,.93,.82),spans=[3]); fill((-1.4,-1.0,2.0),(0,1.1,1.6),20,1.2,(1,.92,.80),spans=[0])
camera([(46,2.8,(UX+.55,UY-1.95,1.72),(UX,UY,1.74),(UX+.38,UY-1.75,1.70),(UX,UY,1.66)),
        (55,3.5,(.62,-.92,.34),(.03,-.03,.13),(.50,-.70,.20),(.06,-.05,.075)),
        (38,3.6,(-.55,-2.6,.55),(.30,.6,.92),(-.45,-2.75,.60),(.30,-.6,.90)),
        (52,2.8,(MX-.95,MY-.55,1.42),(MX,MY+.02,.90),(MX-.72,MY-.46,1.26),(MX,MY,.885))],shake=.003)
save(US+[VS,l3,hv,hw,h3l,h3r],exposure=-.08)
