"""Ugna part 7, 30.0 to 40.75 s (258 pictures): today: a tired man with a can of water comes to a door / his hand / one moment / he turns away and one drop shines. Same framing as the first picture."""
exec(open("/home/user/real/ubase.py").read()); T0=30.0
cuts([0,32.583-T0,35.417-T0,38.417-T0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); exec(open("/home/user/real/uwild.py").read()); see()
wal=ph.tex(["painted_plaster_wall","plastered_wall","beige_wall_001"],2.4,tint=(.42,.62,.66),bump=.5,name="bluewall"); wal2=ph.tex(["plastered_wall","beige_wall_001"],2.4,tint=(.86,.72,.52),bump=.5,name="ywall"); con=ph.tex(["concrete_floor_worn_001","concrete_pavement","concrete"],2.0,tint=(.70,.66,.60),name="conc"); dm_=pm("doorpaint",(.055,.15,.20),.42); met=pm("steel",(.62,.62,.64),.28,Metallic=1); drk=pm("dark9",(.010,.009,.008),.9); wd=pm("doorin",(.20,.11,.05),.5)
# house of today: wall with a door, step, bulb, window; lane with neighbours' walls
slab("w1",wal,-5,-.56,0,.24,-.1,3.1,cell=.4,amp=.006,bev=.01); slab("w2",wal,.56,5,0,.24,-.1,3.1,cell=.4,amp=.006,bev=.01); slab("w3",wal,-.6,.6,0,.24,2.12,3.1,cell=.4,amp=.006,bev=.01); slab("lin",con,-.95,.95,-.55,.10,2.22,2.32,cell=.4,amp=.004,bev=.015); slab("roofe",con,-5.1,5.1,-.45,4,3.1,3.24,cell=.6,amp=.006,bev=.02); slab("stp",con,-.85,.85,-.62,.05,-.1,.14,cell=.3,amp=.006,bev=.02); slab("road",con,-60,60,-60,0,-.3,0,cell=3,amp=.0,bev=0); slab("roomf",con,-5,5,.1,5,-.1,.15,cell=.8,amp=.0,bev=.01); slab("roomb",wal2,-5,5,4.4,4.6,0,3.1,cell=.8,amp=.004,bev=.01); [slab("rooms",wal2,a-.1,a+.1,.2,4.5,0,3.1,cell=.8,amp=.004,bev=.01) for a in(-2.4,2.4)]
for a in((-.62,-.55,-.02,.26,.13,2.14),(.55,.62,-.02,.26,.13,2.14),(-.62,.62,-.02,.26,2.10,2.17)): slab("dfr",dm_,*a,cell=.5,amp=.001,bev=.008)
DR=empty("DOOR",(.55,.10,.15)); slab("leaf",dm_,-1.09,-.0,-.02,.02,0,1.94,cell=.5,amp=.001,bev=.006,parent=DR); [slab("rib",dm_,-1.0,-.09,-.034,.034,z,z+.05,cell=.5,amp=.0,bev=.01,parent=DR) for z in(.10,.62,1.14,1.80)]; [slab("ribv",dm_,x,x+.05,-.034,.034,.10,1.85,cell=.5,amp=.0,bev=.01,parent=DR) for x in(-1.0,-.57,-.14)]; slab("hnd",met,-1.02,-.99,-.085,-.04,.90,1.08,cell=.5,amp=0,bev=.01,parent=DR)
slab("win",drk,-2.9,-1.9,-.01,.02,1.05,2.0,cell=1,amp=0,bev=.01); [slab("wbar",met,x,x+.016,-.03,-.012,1.05,2.0,cell=1,amp=0,bev=.004) for x in(-2.75,-2.58,-2.41,-2.24,-2.07)]; slab("wfr",wd,-2.96,-1.84,-.04,0,2.0,2.07,cell=1,amp=0,bev=.01); slab("wfr",wd,-2.96,-1.84,-.05,0,.98,1.05,cell=1,amp=0,bev=.01)
bu=ball("bulb",.035,pm("bulbm",(1,.9,.7),.3,Emission_Color=(1,.70,.36,1),Emission_Strength=22)); bu.location=(.0,-.34,2.12); lb=lightat((0,-.36,2.02),34,col=(1,.66,.34),size=.05); pot(1.35,-.34,.9,0); q=random.Random(3); pl_=crown("plant",leafm,n=2600,r=1.0,seed=5,leaf=.26,flat_=.8); pl_.location=(1.35,-.34,.58); pl_.scale=(.30,.30,.36)
[slab("nb",wal2 if i%2 else wal,a,b,c,d,-.1,h_,cell=.8,amp=.008,bev=.02,seed=i) for i,(a,b,c,d,h_) in enumerate(((-12,-5.4,-.6,5,3.6),(5.4,13,-.3,5,4.2),(-14,-4.2,-9,-5.4,3.2),(4.6,15,-10,-5.8,3.8),(-3.6,3.8,-26,-20,4.5)))]; [leafy(a,b,h,seed=50+i,n=9000,leaf=.16) for i,(a,b,h) in enumerate(((-4.5,-13,7),(3.6,-15,8),(-9,-18,9),(9,-18,9)))]; cb=[tube(smooth_line([(a,-5.6,3.3),(a*.5,-3,2.95),(0,-.2,3.15)],8),lambda s:.008,5) for a in(-4.5,5)]
for v__,f__ in cb: me=bpy.data.meshes.new("wire"); me.from_pydata([tuple(a) for a in v__],[],f__); obj("wire",me,drk)
mark([0,1,2,3]); sunny(-118,15,e=4.5,col=(1,.56,.30),sky=.95); softsky(); day(jump(2.9,2.9,2.3,2.6),sun=jump(1.5,1.5,1.4,1.4)); fill((-.8,2.6,2.5),(0,.5,1.0),55,1.0,(1,.72,.42)); fill((.8,3.6,2.2),(0,2,1.0),40,1.0,(1,.72,.42)); see()
# ---------- the man: work shirt, trousers, hair tied up under an old cloth; only from behind, hands, feet ----------
shm=ph.tex(["cotton_jersey","rough_linen"],.35,tint=(.34,.42,.46),name="wshirt"); trm=ph.tex(["denim_fabric","rough_linen"],.35,tint=(.34,.29,.24),name="wtrou"); gam=ph.tex(["rough_linen","cotton_jersey"],.25,tint=(.72,.20,.12),name="gamcha")
keep(); m_,mr=man("WORK",age=.5,weight=.42,muscle=.78,height=.6,tone=(.100,.093,.079),rough=.62,once=True); wrap(m_,mr,"trou",{"pelvis","thigh_l","thigh_r","spine_01","calf_l","calf_r"},.022,trm,folds=.008,zmin=.10,zmax=1.18,low=.10); wrap(m_,mr,"shirt",{"spine_01","spine_02","spine_03","pelvis","thigh_l","thigh_r","clavicle_l","clavicle_r","upperarm_l","upperarm_r","neck_01"},.034,shm,folds=.010,zmin=.86,zmax=1.64,low=.10,extra=lambda c:abs(c.x)<.40,hidx=lambda c:c.z<1.38 and abs(c.x)<.34)
def loosen(o,top=1.44,full=1.22,ease=.022,skirt=.016):
    """a tight shirt becomes a loose one: below the armpits it hangs as one smooth tube, not along the body, and it moves with the hips"""
    me=o.data; zmin=min(v.co.z for v in me.vertices); T=[v for v in me.vertices if v.co.z<top+.02 and abs(v.co.x)<.27]; nb=14; h=(top-zmin)/nb; R=[]
    for i in range(nb+1):
        z=zmin+h*i; q=[v.co for v in T if abs(v.co.z-z)<max(h,.03)]; xs=sorted(abs(c.x) for c in q); ys=sorted(c.y for c in q); R.append((xs[int(len(xs)*.97)],ys[int(len(ys)*.02)],ys[int(len(ys)*.98)]))
    lo=[max(r[k]*(1 if k!=1 else -1) for r in R[:7]) for k in range(3)]                                                             # hips: the widest place counts, the cloth falls straight down from there
    def at_(z):
        u=min(nb-1e-4,max(0,(z-zmin)/h)); i=int(u); f=u-i; r=[R[i][k]*(1-f)+R[i+1][k]*f for k in range(3)]; w=max(0,min(1,(1.20-z)/.18)); return max(r[0],lo[0]*w+r[0]*(1-w)),min(r[1],-lo[1]*w+r[1]*(1-w)),max(r[2],lo[2]*w+r[2]*(1-w))
    G={g.name:g.index for g in o.vertex_groups}; dead=[]
    for v in T:
        z=v.co.z; rx,y0,y1=at_(z); cy=(y0+y1)/2; ry=(y1-y0)/2; k=max(0,min(1,(top-z)/(top-full))); k=k*k*(3-2*k); e=ease+skirt*max(0,min(1,(1.20-z)/.28)); a=math.hypot(v.co.x/rx,(v.co.y-cy)/ry)
        if z<1.02 and a<.62: dead.append(v.index); continue
        if a>.05: d=(1/a-1)*k; n=Vector((v.co.x/rx,(v.co.y-cy)/ry,0)).normalized(); v.co.x+=v.co.x*d+n.x*e*k; v.co.y+=(v.co.y-cy)*d+n.y*e*k
        if z<1.12:
            q=max(0,min(1,(1.12-z)/.10))
            for s_ in "lr":
                g=G.get("thigh_"+s_)
                if g is None: continue
                w=next((x.weight for x in v.groups if x.group==g),0)
                if w: o.vertex_groups["thigh_"+s_].add([v.index],w*(1-.82*q),"REPLACE"); o.vertex_groups["pelvis"].add([v.index],w*.82*q,"ADD")
    bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in dead],context="VERTS"); low=[v for v in bm.verts if v.co.z<top and abs(v.co.x)<.27]; [bmesh.ops.smooth_vert(bm,verts=low,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=False) for _ in range(5)]; bm.to_mesh(me); bm.free(); print("LOOSE",len(T),"away",len(dead),[tuple(round(x,2) for x in r) for r in R[::4]])
loosen(next(o for o in S.objects if o.name.startswith("shirt")))
MS=figs(m_,mr,"M",(0,1,2,3)); cast(MS); only(mr,[99]); keep(); v,vr=poet(); only(vr,[99]); see()
def dressM(r,f,front=.0):
    jata_down(m_,r,f=f,front=front,length=.34,n=230,seed=71); h0,h1,ax_,bk,sd,c=head_axes(r,f); V_=[];F_=[]
    for k in range(5): R_=.116+.002*k; z=.035-.014*k; v_,fc=tube([c+(bk*math.cos(w)+sd*math.sin(w))*R_+ax_*(z+.012*math.cos(w)) for w in [i*2*math.pi/40 for i in range(41)]],lambda s:.011+.002*math.sin(s*40+k),8); n=len(V_); V_+=v_; F_+=[tuple(n+i for i in g) for g in fc]
    me=bpy.data.meshes.new("gam"); me.from_pydata([tuple(a) for a in V_],[],F_); o=obj("gam",me,gam); fixto(o,r,"head"); s_=ball("gamtop",.113,gam); s_.location=c+ax_*.022; fixto(s_,r,"head")
cm=pm("canm",(.10,.34,.62),.25,Transmission_Weight=.55,IOR=1.2); cm.use_fake_user=True
def can(name):
    """big water can (20 litres)"""
    o=lathe(name,[(.001,0),(.120,0),(.134,.015),(.136,.10),(.131,.112),(.136,.125),(.136,.215),(.131,.228),(.136,.24),(.136,.315),(.115,.365),(.050,.395),(.030,.405),(.028,.455),(.001,.455)],cm,n=56); cp=lathe("cap",[(.001,.440),(.036,.440),(.037,.472),(.001,.474)],pm("capm",(.9,.9,.92),.4),n=28,parent=o); w=lathe("wat9",[(.001,.01),(.128,.012),(.130,.20),(.129,.31),(.001,.312)],wat,n=40,parent=o); return o
# 0 he walks up to the door, the can on his shoulder
walk.walk(MS[0],N,speed=.62,x0=-.10,y0=-3.55,face=180,step=.44,lean=10,stoop=8,amp=.7); A=Actor(MS[0]); [(A.rot("upperarm_r",f,(walk.Y,34),(walk.X,-122)),A.rot("lowerarm_r",f,(walk.X,-62)),A.rot("neck_01",f,(walk.X,12),(walk.Y,-12))) for f in range(1,N+1)]; A.curl("r",40); dressM(MS[0],mid(0)); S.frame_set(mid(0)); s5=bonepos(MS[0],"upperarm_r"); c0=can("CAN0"); c0.location=s5+Vector((.01,.22,.185)); c0.rotation_euler=(math.radians(90),0,math.radians(10)); fixto(c0,MS[0],"spine_03"); h9=empty("H9",(s5.x+.02,s5.y+.06,s5.z+.30)); fixto(h9,MS[0],"spine_03"); A.grip("r",h9); mark([0])
# 1 at the door: one hand knocks, the other holds the old lota
A=Actor(MS[1],ground=.0); hk,hl=empty("HK"),empty("HL"); A.grip("r",hk); A.grip("l",hl); A.curl("r",96); A.curl("l",58); b_=A.b; th_=(b_["thumb_03_r"].tail_local-b_["thumb_01_r"].head_local).normalized(); ds_=(b_["index_02_r"].tail_local*.5+b_["middle_02_r"].head_local*.5-b_["thumb_01_r"].head_local).normalized(); A.rot("thumb_01_r",1,(th_.cross(ds_).normalized(),min(50,math.degrees(th_.angle(ds_))+14))); WX,WY=.10,-.98; KN=[33.25-T0,33.50-T0,33.75-T0]
def fn(f,t): r=tr(t,(t0(1)-.2,0),(t0(1)+.45,1),(34.1-T0,1),(34.8-T0,.1)); kk=max([math.exp(-((t-k)/.045)**2) for k in KN]); at(hk,f,(WX+.22+.02*r,WY+.26+.40*r+.055*kk-.03,1.02+.36*r)); at(hl,f,(WX-.44,WY+.14,.98)); A.pose(f,WX,WY,180,spread=-2,drop=.03,feet=((.05,0,2),(-.07,0,2)),bend=(6,6+.8*math.sin(t*1.7),5),neck=6,head=(8,0,0),armL=(40,26,-46,10),armR=(38,44,-66,8))
each(fn); dressM(MS[1],mid(1)); S.frame_set(mid(1)); p=bonepos(MS[1],"middle_02_l"); l1=lota("LOTA1",br,(p.x-.072,p.y+.01,p.z-.203)); l1.rotation_euler=(0,.08,2.4); fixto(l1,MS[1],"hand_l"); mark([1])
# 2 one moment: the door opens from inside; the hand of the house stops on the handle (seen from the room)
DT=35.75-T0; each(lambda f,t:at(DR,f,None,(0,0,math.radians(1)*57.3*0+(-86*tr(t,(DT,0),(DT+1.3,.55),(37.6-T0,.72)) if shot(f)==2 else (-64 if shot(f)==3 else 0))))); M2=MS[2]; A=Actor(M2,ground=.0); [A.curl(s,26) for s in "lr"]; each(lambda f,t:A.pose(f,.02,-.98,180,spread=-2,drop=.03,feet=((.05,0,2),(-.07,0,2)),bend=(6,6+.9*math.sin(t*1.6),5),neck=10,head=(20,0,0),armL=(46,2,-22,8),armR=(46,-2,-16,8))); dressM(M2,mid(2),front=.40); S.frame_set(mid(2)); p=bonepos(M2,"middle_02_l"); l2=lota("LOTA2",br,(p.x-.072,p.y+.01,p.z-.203)); l2.rotation_euler=(0,.08,2.4); fixto(l2,M2,"hand_l"); mark([2])
# 3 he turns to go; one drop falls out of his hair and shines on the step
GX,GY=.10,-1.35; A=Actor(MS[3],ground=.0); TD=39.00-T0
def fn(f,t): k=tr(t,(t0(3)-.1,0),(t0(3)+1.0,1)); A.pose(f,GX,GY-.10*k,180-62*k,spread=-2,drop=.03,feet=((.05+.05*k,0,0),(-.07,0,6*k)),bend=(5,5+.8*math.sin(t*1.7),4),twist=-8*k,neck=8,head=(10,-8*k,0),armL=(46,2,-20,8),armR=(46,-2,-16,8))
each(fn); dressM(MS[3],F(TD-.3)); S.frame_set(F(TD-.3)); hb=bonepos(MS[3],"head"); p=bonepos(MS[3],"middle_02_l"); l3=lota("LOTA3",br,(p.x-.05,p.y+.03,p.z-.203)); l3.rotation_euler=(0,.05,2.0); fixto(l3,MS[3],"hand_l"); DX,DY=hb.x+.22,hb.y-.10; each(lambda f,t:None); th=falldrop((DX,DY,hb.z-.20),TD,ground=.012,r=.0085,g=3.2,grow=.5); spot(DX,DY,th,z=.016,r=.20,hold=1.1,e=2.0); print("DROP",round(th+T0,2)); mark([3])
camera([(36,3.6,(.95,-5.9,1.30),(-.05,-1.8,1.15),(.75,-5.1,1.32),(-.03,-1.0,1.25)),(44,3.0,(.98,-2.35,1.42),(.03,-.55,1.20),(.82,-2.12,1.40),(.05,-.55,1.16)),(34,3.4,(-.55,2.9,1.42),(.02,-.8,1.18),(-.35,2.3,1.40),(.02,-.8,1.20)),(40,3.2,(GX+.75,GY-2.65,.62),(GX+.16,GY-.05,.62),(GX+.60,GY-2.30,.42),(GX+.20,GY-.10,.40))],shake=.003)
save(list(MS.values())+[DR,h9,hk,hl],exposure=.48)
