"""Ugna, second shot (4.04 to 8.2 s of part 1): the camera flies up, one tiny man on an endless dry plain, no river, no well. Same scene as ugna_hook.py. Old text: first shot: two dark hands wring the wet jata, water fills the old lota on cracked ground. The face stays behind the hair."""
exec(open("/home/user/real/ubase.py").read())
cuts([0])
br=brass(); br.use_fake_user=True; keep()
u,ur=man("UGNA",age=.5,weight=.42,muscle=.78,height=.6,tone=(.62,.56,.50))
dh=wrap(u,ur,"dhoti",{"pelvis","thigh_l","thigh_r","spine_01","calf_l","calf_r"},.034,cot,folds=.016,zmin=.27,zmax=1.12)
U=Actor(ur,ground=.0); U.curl("l",74); U.curl("r",74)
# hands hold the rope of hair in front of him; he faces -Y, the camera looks at him from there
HX,HY,HZ=.0,-.56,-.04; tl=bpy.data.objects.new("TL",None); C.objects.link(tl); trr=bpy.data.objects.new("TR",None); C.objects.link(trr); U.grip("l",tl); U.grip("r",trr)
for f in range(1,N+1):
    t=(f-1)/FPS; w=math.sin(t*3.6-1.1); s=.5+.5*w
    U.pose(f,0,0,0,drop=.42,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(16+2*s,16+3*s,14+2*s),twist=4*w,side=2*w,neck=22,head=(28,0,0),armL=(36,46,-74,22),armR=(36,34,-66,22),spread=14)
    tl.location=(HX+.030+.030*s,HY-.012*w,.93+HZ-.022*s); trr.location=(HX-.030-.030*s,HY-.005+.014*w,.785+HZ+.03*s)
    for o in(tl,trr): o.keyframe_insert("location",frame=f)
S.frame_set(1); hd=bonepos(ur,"head"); ht=bonepos(ur,"head",True); print("HEAD",tuple(round(q,3) for q in hd),tuple(round(q,3) for q in ht),"HANDS",[tuple(round(q,3) for q in bonepos(ur,n)) for n in("hand_l","hand_r","middle_01_l","middle_01_r","index_03_l","index_03_r")],"FEET",[tuple(round(q,3) for q in bonepos(ur,n)) for n in("foot_l","foot_r")],"SCALE",ur.scale[0])
# dhoti: a pleated end hangs from the waist between the knees, a rolled edge closes the waist
pv=bonepos(ur,"pelvis"); kl,kr=bonepos(ur,"calf_l"),bonepos(ur,"calf_r"); print("PELVIS",tuple(pv),"KNEES",tuple(kl),tuple(kr))
px,py,pz=pv; pl=pleats("pleat",[((px-.045,py-.128,pz+.062),(px+.060,py-.128,pz+.062)),((px-.060,py-.172,pz+.02),(px+.080,py-.172,pz+.02)),((px-.090,py-.205,pz-.14),(px+.115,py-.205,pz-.14)),((px-.115,py-.215,pz-.30),(px+.145,py-.215,pz-.30)),((px-.13,py-.21,.075),(px+.165,py-.21,.075))],cot)
sw=pl.shape_key_add(name="b"); sw=pl.shape_key_add(name="sway")
for v in sw.data: v.co.y+=-.03*max(0,(pz-v.co.z)/.4); v.co.x+=.025*max(0,(pz-v.co.z)/.4)
for f in range(1,N+1): t=(f-1)/FPS; sw.value=.5+.5*math.sin(t*3.6-1.9); sw.keyframe_insert("value",frame=f)
# waist roll
wr=smooth_line([(px+.150*math.cos(a)*1.12,py-.012+.118*math.sin(a),pz+.062+.014*math.sin(a*2+1)-.012*math.sin(a)) for a in [i*math.pi/8 for i in range(17)]],4); v_,f_=tube(wr,lambda s_:.017+.004*math.sin(s_*31)+.003*math.sin(s_*77),10); me=bpy.data.meshes.new("roll"); me.from_pydata(v_,[],f_); obj("roll",me,cot)
# ---------- jata: rope locks from the skull over the front, through both fists, open end below ----------
def headat(f):
    """skull at picture f: the hair is built for both ends of the movement, so it follows the head"""
    global hd,ht,ax,sc,back,side_
    S.frame_set(f); hd=bonepos(ur,"head"); ht=bonepos(ur,"head",True); ax=(ht-hd).normalized(); sc=hd+(ht-hd)*.62; back=(Vector((0,1,0))-ax*ax.y).normalized(); side_=ax.cross(back); return sc+back*.012
FLO,FHI=F(1.6144),F(.7419)   # s = 0 and s = 1
q=random.Random(7); keys_=[]; mesh=None
def lock(i,tw):
    r=random.Random(100+i); a=r.uniform(0,2*math.pi); el=r.uniform(-.80,1.0); R=.102
    n=(ax*el+(back*math.cos(a)+side_*math.sin(a))*math.sqrt(max(0,1-min(1,el*el)))).normalized(); p0=sc+n*R*Vector((1,1,1)).x; g=Vector((HX,HY,.99+HZ)); P=[p0,p0+n*.03]
    d=(g-sc).normalized(); m=(n+d*.9).normalized(); P.append(sc+m*(R+.035)); P.append(sc.lerp(g,.55)+side_*r.uniform(-.045,.045)+Vector((0,-.02,r.uniform(.0,.05))))
    ph0=r.uniform(0,6.28); rr=.030*math.sqrt(r.random())
    for k in range(13):
        z=1.0-.040*k; u_=k/12; body=.5+.5*abs(math.cos((z-.86)/.075*math.pi/2)) if .77<z<.95 else 1; ang=ph0+k*(.35+tw*.55); rad=rr*(1 if z>.74 else 1+ (.74-z)*4.2)*(1.15-.25*tw*math.exp(-((z-.86)/.05)**2)); P.append(Vector((HX+rad*math.cos(ang)+.006*math.sin(k+ph0),HY+rad*math.sin(ang),z+HZ-(r.uniform(0,.09) if k==12 else 0))))
    return smooth_line(P,5)
NL=128
def build(tw):
    V_=[];F_=[]
    for i in range(NL):
        L=lock(i,tw); r0=random.Random(i).uniform(.0055,.0105); v,f=tube(L,lambda s,r0=r0,i=i:r0*(1+.22*math.sin(s*70+i)+.12*math.sin(s*173+i*3))*(1 if s<.86 else max(.18,1-(s-.86)*5.6)),7); k=len(V_); V_+=v; F_+=[tuple(k+x for x in g) for g in f]
    return V_,F_
c0=headat(FLO); V0,F0=build(0); c1=headat(FHI); V1,_=build(1); print('SKULL',c0,c1); me=bpy.data.meshes.new("jata"); me.from_pydata(V0,[],F0); jo=obj("jata",me,hairm); jo.shape_key_add(name="b"); k1=jo.shape_key_add(name="tw"); k1.data.foreach_set("co",[c for v in V1 for c in v])
for f in range(1,N+1): t=(f-1)/FPS; k1.value=.5+.5*math.sin(t*3.6-1.1); k1.keyframe_insert("value",frame=f)
sk_=obj("scalp",(lambda m:m)(bpy.data.meshes.new("sc")),hairm); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=.101); bm.to_mesh(sk_.data); bm.free(); 
for f in range(1,N+1): sk_.location=c0.lerp(c1,.5+.5*math.sin((f-1)/FPS*3.6-1.1)); sk_.keyframe_insert("location",frame=f)
# ---------- lota and water ----------
LX,LY=HX-.01,HY-.01; lo=lota("LOTA",br,(LX,LY,.005)); lo.rotation_euler=(.03,-.02,.5)
top=.44+HZ
def stream(name,x,y,r,z0,z1,seed,amp):
    n=60; L=[Vector((x+.004*math.sin(i*.21+seed),y+.004*math.cos(i*.17+seed),z0+(z1-z0)*i/n)) for i in range(n+1)]; v,f=tube(L,lambda s:r*(1.5-.75*s**.5),14); me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=obj(name,me,wat); su=o.modifiers.new("s","SUBSURF"); su.levels=1; su.render_levels=1; t=bpy.data.textures.new(name,"CLOUDS"); t.noise_scale=.028; e=bpy.data.objects.new(name+"E",None); C.objects.link(e); e.scale=(1,1,2.6)
    for f_ in(1,N): e.location=(seed,0,-2.3*(f_-1)/FPS); e.keyframe_insert("location",frame=f_)
    d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.texture_coords="OBJECT"; d.texture_coords_object=e; d.strength=amp; d.mid_level=.5; return o
W_=[stream("w%d"%i,LX+dx,LY+dy,r,top+dz,.13,i*3.1,a) for i,(dx,dy,r,dz,a) in enumerate(((0,0,.0190,.10,.026),(.024,.008,.0085,.09,.014),(-.022,-.010,.0075,.10,.012),(.006,-.026,.0050,.09,.009)))]
su=bpy.data.meshes.new("surf"); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=60,y_segments=60,size=.075); [bm.verts.remove(v) for v in [v for v in bm.verts if v.co.length>.074]]; bm.to_mesh(su); bm.free(); so=obj("surf",su,wat); wv=so.modifiers.new("w","WAVE"); wv.height=.007; wv.width=.018; wv.narrowness=90; wv.speed=.012; wv.time_offset=-200
for t,z,s in((0,.13,1.15),(1.2,.170,.74),(1.9,.190,.78),(2.5,.207,1.13)): so.location=(LX,LY,z); so.scale=(s,s,1); so.keyframe_insert("location",frame=F(t)); so.keyframe_insert("scale",frame=F(t))
D1=drop(.0042); D2=drop(.0026)
drops(70,lambda t:(LX,LY,.20),lambda q:(q.gauss(0,.42),q.gauss(0,.42),q.uniform(.5,1.35)),0,N/FPS,.0,seed=3,me=D2)
drops(60,lambda t:(HX,HY,.50+HZ),lambda q:(q.gauss(0,.09),q.gauss(0,.09),-.3),0,N/FPS,.0,seed=5,me=D1,spread=.045)


drops(26,lambda t:(HX,HY,.80+HZ),lambda q:(q.gauss(0,.25),q.gauss(-.1,.25),q.uniform(-.2,.6)),0,N/FPS,.0,seed=6,me=D2,spread=.04)
drops(90,lambda t:(LX+.085*math.cos(t*37),LY+.085*math.sin(t*37),.205),lambda q:(q.gauss(0,.10),q.gauss(0,.10),-.1),2.6,N/FPS,.0,seed=8,me=D1,spread=.004)
wet=bpy.data.objects.new("wet",None); C.objects.link(wet); wet.location=(LX,LY,0)
for t,s in((0,.07),(2.5,.14),(4.0,.34)): wet.scale=(s,s,s); wet.keyframe_insert("scale",frame=F(t))
g1,_=ground("near",5.0,0,0,wet=wet); g2,_=ground("far",240,0,60,n=60,amp=.0,scale=3.2)
g2.location.z=-.035
for i in range(70):   # small stones and clods
    r=random.Random(i); a=r.uniform(-3,3); b=r.uniform(-1.6,6); 
    if abs(a)<.35 and b<.4: continue
    me=bpy.data.meshes.new("st"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r.uniform(.008,.035)); 
    for v in bm.verts: v.co*=1+.5*noise.noise(v.co*40+Vector((i,0,0))); v.co.z*=.6
    bm.to_mesh(me); bm.free(); o=obj("st",me,bpy.data.materials["farM"]); o.location=(a,b,.004)
hills(260,16,(.36,.27,.22),2); hills(170,8,(.42,.29,.20),7); baretree(-4.2,13,1.5)
sunny(58,24,e=6.0,col=(1,.76,.48),sky=.75); haze((16,34,80),(.02,.05,.13),col=(1,.78,.50),e=1.0)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(900,300,1)
fill((1.6,-2.0,1.2),(0,-.5,.6),26,1.3,(1,.90,.78))
for k_,(x_,y_,s_) in enumerate(((9,24,1.1),(-17,38,1.5),(26,60,1.7),(-38,85,1.6))): baretree(x_,y_,s_,seed=11+k_)
camera([(30,8,(1.5,-3.2,1.25),(0,-.4,.55),(7.5,-19,11.5),(-1.0,9,0))],shake=.01)
# water runs over the rim and down the belly of the lota
OUTP=[(r,z) for r,z in LP[3:16]][::-1]
for i,(a,t0) in enumerate(((-1.9,2.55),(-1.2,2.7),(-.5,2.85),(-2.7,2.8),(.4,3.0),(-1.55,3.05))):
    L=[Vector((LX+(r+.0015)*math.cos(a+.06*math.sin(z*40+i)),LY+(r+.0015)*math.sin(a+.06*math.sin(z*40+i)),z+.005)) for r,z in OUTP]; L=smooth_line(L,4); v,fc=tube(L,lambda s_:.0052+.0016*math.sin(s_*19+i),8); me=bpy.data.meshes.new("rill"); me.from_pydata(v,[],fc); o=obj("rill",me,wat); m_=o.modifiers.new("b","BUILD"); m_.frame_start=F(t0); m_.frame_duration=9
save([ur,tl,trr],exposure=-.25)
