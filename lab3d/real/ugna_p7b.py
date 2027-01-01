"""Ugna part 7, 14.042 to 27.083 s (313 pictures): today: a small temple in the village (invented, not the real one) / lotas pour water over the Shivling / Ugna Mahadev! / temples of gold."""
exec(open("/home/user/real/ubase.py").read()); T0=337/24
cuts([0,449/24-T0,535/24-T0,593/24-T0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); exec(open("/home/user/real/uwild.py").read()); stone_mats(); sari_mats(); see()
sunny(-35,17,e=5.2,col=(1,.72,.44),sky=.95); softsky(); day(jump(1.5,.05,.05,.9),sun=jump(1,0,0,.9)); see()
# 0 morning in the village, a small old temple, bells swing
temple(0,0); slab("tgr",FLO_,-90,90,-90,90,-.6,-.34,cell=6,bev=0); land("tgr2",-9,9,-12,7,FLO_,.05,.6,200,z=-.33); [leafy(a,b,h,seed=30+i,n=12000,leaf=.16,z=-.35) for i,(a,b,h) in enumerate(((-4.6,3.2,6.5),(4.9,2.6,7.2),(-8,8,9),(8.5,9,9),(1.5,10,8),(-13,5,8),(13.5,4,8)))]; [[inst(o_,(a,b,-.35),a,s_) for o_ in leafy(-60,60,7,seed=61+(i%3),n=8000,leaf=.2)] for i,(a,b,s_) in enumerate(((-22,24,1.1),(-14,30,1.3),(-6,27,1.0),(3,31,1.2),(11,26,1.1),(20,30,1.3),(29,25,1.1),(-31,28,1.2)))]; [hut(a,b,4.4,3.2,1.9,seed=i+3,z=-.3) for i,(a,b) in enumerate(((-9.5,1.5),(10.5,0.2),(-12,-6)))]; [palm(a,b,h,seed=i+1,z=-.3) for i,(a,b,h) in enumerate(((-6.5,6,8),(6.8,7,9)))]
garland([(-.56,-1.10,1.62),(-.28,-1.14,1.36),(0,-1.12,1.62),(.28,-1.14,1.36),(.56,-1.10,1.62)]); garland([(-.58,-1.12,1.64),(-.60,-1.13,1.0),(-.58,-1.12,.62)]); garland([(.58,-1.12,1.64),(.60,-1.13,1.0),(.58,-1.12,.62)]); BL=[bellobj(a,-1.34,2.02,l=.12,s=.85) for a in(-.30,.30)]; slab("bbar",WOOD,-.72,.72,-1.38,-1.30,2.02,2.08,cell=.3,amp=.004,bev=.01); [slab("bp",WOOD,a-.04,a+.04,-1.39,-1.29,.28,2.06,cell=.3,amp=.004,bev=.01) for a in(-.70,.70)]
for i,b_ in enumerate(BL): each(lambda f,t,b_=b_,i=i:at(b_,f,None,(16*math.sin(t*4.1+i*1.3)*math.exp(-.12*t)+4*math.sin(t*3.9+i),0,0)))
SL0=shivling(0,.15,.28,.95,base=True); lightat((0,-.35,1.15),24,col=(1,.62,.28),size=.1); [diya(a,-1.72,.305,e=2.5,s=.9) for a in(-.55,.55)]; l0=lota("LOTA0",br,(.95,-1.62,.305)); l0.rotation_euler=(0,0,2.5); du=puffmat("incense",(.8,.8,.82),.20); puffs("inc",du,16,lambda t:(-.95,-1.55,.40),(.05,.02,.30),2.4,.01,.14,seed=6,spread=.012); mark([0])
# 1 and 2 inside: water from many lotas, garland, lamps
IX,IY=300,0; slab("iw",STN,IX-2.6,IX+2.6,IY+1.5,IY+1.8,-.4,3.2,cell=.3,amp=.05,bev=.05); [slab("iw",STN,IX+a-.15,IX+a+.15,IY-2.6,IY+1.7,-.4,3.2,cell=.3,amp=.05,bev=.05,seed=i) for i,a in enumerate((-2.6,2.6))]; flm=ph.tex(["slab_tiles","granite_tile","rock_wall_08"],1.0,tint=(.34,.32,.30),rough=-.25,name="wetstone"); slab("ifl",flm,IX-2.7,IX+2.7,IY-3,IY+1.7,-.5,-.30,cell=.4,amp=.010,bev=0); shivling(IX,IY,0,1.0,base=True)
q=random.Random(5)
for i in range(46):   # bel leaves and flowers at the foot
    a=q.uniform(0,6.28); r=q.uniform(.15,.27); x,y=IX+r*math.cos(a),IY+r*math.sin(a); s=q.uniform(.020,.034)
    if i%3==0: o=ball("flw",.014,pm("flw",(.95,.90,.82) if i%2 else (.92,.30,.015),.6),2); o.location=(x,y,-.012); o.scale=(1,1,.6)
    else:
        for w in(-.7,0,.7): me=bpy.data.meshes.new("bel"); u=Vector((math.cos(a*3+w),math.sin(a*3+w),.25)); n_=Vector((-u.y,u.x,0)); me.from_pydata([(0,0,0),tuple(u*s*.6+n_*s*.34),tuple(u*s*1.5),tuple(u*s*.6-n_*s*.34)],[],[(0,1,2,3)]); o=obj("bel",me,leafm,smooth=False); o.location=(x,y,-.010+.004*(i%3))
garland([(IX+.135*math.cos(a),IY+.135*math.sin(a)-.005,.085-.045*math.cos(a+math.pi/2+math.pi)) for a in [math.radians(x) for x in range(0,361,30)]],r=.016); [diya(IX+a,IY+b,-.295,e=e_,s=1.1) for a,b,e_ in((-.72,-.55,7),(.74,-.50,7),(-.95,.35,9),(.98,.40,9))]; fill((IX-.4,IY-2.6,2.9),(IX,IY,.2),80,1.0,(1,.80,.58),spans=[1,2]); backlight((IX+1.4,IY+1.2,2.6),(IX,IY,.35),150,.6,(.70,.82,1)); backlight((IX-1.3,IY+1.2,2.4),(IX,IY,.45),90,.6,(1,.84,.62)); mark([1,2])
# hands with lotas: only arms come into the picture
u,ur=ugna(); v,vr=poet(); w_,wr=sushila(); HS={0:twin(v,vr,"H0"),1:twin(v,vr,"H1")}; [only(r,[1]) for r in HS.values()]; [only(r,[99]) for r in(ur,vr,wr)]; see(); PW=[]
def pourer(r,ang,dist,t_on,side="r",m=None,h=.80,seed=0):
    """somebody beside the Shivling pours a lota over it from direction ang (0 = -y side)"""
    a=math.radians(ang); d=Vector((math.sin(a),-math.cos(a))); x,y=IX+d.x*dist,IY+d.y*dist; A=Actor(r,ground=-.30); hh=empty("HP%d"%seed); A.grip(side,hh); A.curl(side,52); A.curl("l" if side=="r" else "r",24); L=lota("LOTAP%d"%seed,m or br); L.rotation_mode="XYZ"; lip0=Vector((IX+d.x*.05,IY+d.y*.05,h)); yaw=math.atan2(d.y,d.x); PW.append(L)
    def fn(f,t):
        t-=t0(1); k=tr(t,(t_on-.55,0),(t_on,1)); w=math.sin(t*2+seed); lip=lip0+Vector((d.x,d.y,0))*.16*(1-k)+Vector((0,0,.06*(1-k)+.004*w)); R_=Euler((0,0,yaw)).to_matrix()@Euler((0,math.radians(-(20+66*k)),0)).to_matrix(); L.location=lip-R_@Vector((-.074,0,.200)); L.rotation_euler=R_.to_euler(); L.keyframe_insert("location",frame=f); L.keyframe_insert("rotation_euler",frame=f); c=L.location+R_@Vector((.06,0,.10)); at(hh,f,(c.x+d.x*.10,c.y+d.y*.10,c.z+.02))
        A.pose(f,x,y,ang+180,spread=4,drop=.10,feet=((.04,0,0),(-.04,0,0)),bend=(14,14+w,10),neck=6,head=(8,0,0),armL=(36,40,-40,10) if side=="l" else (47,-3,-15,8),armR=(36,40,-40,10) if side=="r" else (47,-3,-15,8))
    each(fn); return lip0,t0(1)+t_on
L1=pourer(HS[0],-80,1.02,.12,"r",None,.78,0); L2=pourer(HS[1],82,1.02,1.0,"l",None,.86,1); och=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.80,.42,.12),name="ochc"); [recolor(HS[1],k_,och) for k_ in("pdhoti","pshawl")]; mark([1])
WS_=pm("wstream",(.90,.97,1),.03,Transmission_Weight=.97,IOR=1.333,Emission_Color=(.65,.85,1,1),Emission_Strength=.045)
for i,(lip,ton) in enumerate((L1,L2)):
    for j,(dx,dy,r) in enumerate(((0,0,.0105),(.011,.006,.005),(-.010,.005,.0045))): o=stream("st%d%d"%(i,j),lip.x+dx,lip.y+dy,r,lip.z-.01,.36,i*3+j,.012); o.data.materials[0]=WS_; each(lambda f,t,o=o,ton=ton:(setattr(o,"hide_render",not(shot(f)==1 and t>=ton+.05)),o.keyframe_insert("hide_render",frame=f)))
see(); film=pm("film",(.9,.96,1),.02,Transmission_Weight=1.0,IOR=1.12); wf=lathe("film",[(.1245,-.03),(.1262,.06),(.1255,.14),(.1225,.22)]+[(.1222*math.cos(a),.222+.169*math.sin(a)) for a in [i*math.pi/2/8 for i in range(1,8)]]+[(.001,.392)],film,(IX,IY,0),n=90); ds_=wf.modifiers.new("d","DISPLACE"); tx_=bpy.data.textures.new("fl","CLOUDS"); tx_.noise_scale=.05; ds_.texture=tx_; ds_.strength=.008; ds_.mid_level=.35; e_=empty("FLE"); e_.scale=(1,1,3.5); ds_.texture_coords="OBJECT"; ds_.texture_coords_object=e_; [at(e_,f_,(0,0,-1.5*(f_-1)/FPS)) for f_ in(1,N)]; drops(170,lambda t:(IX+.06*math.cos(t*37),IY+.06*math.sin(t*37),.38),lambda q:(q.gauss(0,.42),q.gauss(0,.42),q.uniform(.1,1.1)),t0(1)+.1,t0(2)+.3,-.03,seed=3,me=drop(.0034)); drops(70,lambda t:(IX+.30*math.cos(t*31),IY+.30*math.sin(t*31),-.01),lambda q:(q.gauss(0,.06),q.gauss(0,.06),0),t0(1)+.5,t0(3),-.28,seed=4,me=drop(.0042)); mark([1,2])
# 3 temples of gold in the evening sun
GX=-400; slab("ggr",pm("gfar",(.20,.15,.09),.9),GX-400,GX+400,-300,400,-1.5,-.5,cell=60,bev=0); gm=GOLD; [temple(GX+a,b,s,m=gm,trim=gm,z=z,seed=i,inner=False,lay=l,w=w) for i,(a,b,s,z,l,w) in enumerate(((0,0,3.2,0,19,1.0),(-6.4,3.5,2.2,0,17,.95),(6.6,3.0,2.3,0,17,.95),(-11.8,8,1.7,0,15,.95),(12.2,8,1.8,0,15,.95)))]; [leafy(GX+a,b,h,seed=80+i,n=9000,leaf=.2,z=-.6) for i,(a,b,h) in enumerate(((-17,6,8),(17.5,7,9),(-22,14,10),(23,15,10)))]
q=random.Random(6)
for i in range(9):   # birds
    b_=q.uniform(-7,7); me=bpy.data.meshes.new("brd"); me.from_pydata([(-.30,0,.10),(0,-.07,0),(.30,0,.10),(0,.09,0)],[],[(0,1,3),(1,2,3)]); o=obj("brd",me,pm("brdm",(.03,.025,.025),.8),smooth=False); z=q.uniform(12,17); y=q.uniform(-4,8); ph_=q.uniform(0,6); x0=q.uniform(-14,2)
    each(lambda f,t,o=o,z=z,y=y,ph_=ph_,x0=x0:(at(o,f,(GX+x0+4.2*(t-t0(3)),y,z+.3*math.sin(t+ph_)),(0,0,0)),setattr(o,"scale",(1,1,2.6*math.sin(t*13+ph_))),o.keyframe_insert("scale",frame=f)))
mark([3])
camera([(34,5.0,(-2.3,-7.4,1.15),(.05,0,1.75),(-1.1,-5.3,1.25),(.02,-.2,1.60)),(42,3.4,(IX-.25,IY-2.05,.72),(IX,IY,.52),(IX+.05,IY-1.82,.66),(IX,IY,.47)),(52,3.0,(IX+.28,IY-1.55,.34),(IX,IY,.16),(IX+.05,IY-1.25,.30),(IX,IY,.17)),(32,8,(GX-5.0,-21,2.2),(GX-.4,0,8.2),(GX-3.0,-19,2.6),(GX,0,9.6))],shake=.003)
save(list(HS.values())+PW+BL,exposure=.12)
