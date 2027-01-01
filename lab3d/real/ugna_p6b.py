"""Ugna part 6, 127 pictures = 10.208 to 15.5 s (feet in the leaves / day, night, day, night / the lota in his hand), then (after the face, 15.5 to 17.417, 46 pictures) 17.417 to 22.75 s = 128 pictures: he runs past a temple bell / he calls into the dark forest. 255 pictures."""
exec(open("/home/user/real/ubase.py").read())
A0=10.208; B0=17.417-127/24
cuts([0,11.583-A0,14.167-A0,127/24,20.5-B0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); exec(open("/home/user/real/uwild.py").read())
DK=[(11.583,1),(12.10,0),(12.72,1),(13.33,0)]; LK=[]      # day or night from this second of the part on
for (a,x),b in zip(DK,[12.10,12.72,13.33,14.167]): LK+=[(a-A0,x),(b-A0-.02,x)]
see(); CLR=lambda x,y:abs(x)>1.15 and not(abs(x+4)<2.2 and -3<y<2.5)
forest(x0=-14,x1=14,y0=-26,y1=12,n=105,free=CLR,under=330)
sunny(-50,40,e=7.5,col=(1,.86,.62),sky=1.0); softsky(2.0); w_=lambda d_,n_:[(0,d_),(t0(1)-.02,d_)]+[(t,d_*1.0 if x else n_) for t,x in LK]+[(t0(2),n_),(t0(3)-.02,n_),(t0(3),d_*.55),(t0(4)-.02,d_*.55),(t0(4),n_*.9),(99,n_*.9)]
day(w_(1.7,.34),sun=w_(1.3,0)); ml=bpy.data.lights.new("moon9","SUN"); ml.angle=.04; ml.color=(.40,.60,1); mo=bpy.data.objects.new("moon9",ml); C.objects.link(mo); mo.rotation_euler=(math.radians(38),math.radians(-24),0); mk_=[(0,0),(t0(1)-.02,0)]+[(t,0 if x else 1) for t,x in LK]+[(t0(2),1),(t0(3)-.02,1),(t0(3),0),(t0(4)-.02,0),(t0(4),1)]
each(lambda f,t:(setattr(ml,"energy",6.5*tr(t,*mk_)),ml.keyframe_insert("energy",frame=f))); fog((-10,-17,-26,-38),(.05,.08,.14,.25),(.42,.56,.72),.14)
u,ur=ugna(); v,vr=poet(); VS=figs(v,vr,"V",(0,1,2,3,4)); cast(VS); only(ur,[99]); only(vr,[99]); see()
# 0 feet in the dry leaves
p0=runner(VS[0],0,.0,3.0,0,speed=2.9,g=.02); dressV(VS[0],mid(0)); hold_lota(VS[0],mid(0)); q=random.Random(5)
for i in range(70):   # leaves that fly up behind the feet
    k=q.randint(0,4); b=.05+.32*k; x0_,y0_=p0(b)[0]+.06*(-1)**k+q.gauss(0,.06),p0(b)[1]-.15+q.gauss(0,.10); s=q.uniform(.025,.045); me=bpy.data.meshes.new("kl"); me.from_pydata([(-s,0,0),(0,-s*.5,.005),(s,0,0),(0,s*.5,.005)],[],[(0,1,2,3)]); o=obj("kl",me,bpy.data.materials["dleaf"],smooth=False); v0=(q.gauss(0,.5),q.uniform(.0,1.1),q.uniform(.5,1.9)); a=[q.uniform(0,360) for _ in range(3)]
    each(lambda f,t,o=o,b=b,x0_=x0_,y0_=y0_,v0=v0,a=a:at(o,f,(x0_+v0[0]*max(0,t-b),y0_+v0[1]*max(0,t-b),max(.03,.03+v0[2]*max(0,t-b)-3.2*max(0,t-b)**2)),(a[0]+400*max(0,t-b),a[1]+300*max(0,t-b),a[2])))
mark([0])
# 1 small between the big trees, day and night go by
p1=runner(VS[1],1,.0,-6.5,0,speed=2.3,g=.0); dressV(VS[1],mid(1)); hold_lota(VS[1],mid(1)); mark([1])
# 2 the same lota in his hand
p2=runner(VS[2],2,.0,2.0,0,speed=2.7,g=.0); dressV(VS[2],mid(2)); hold_lota(VS[2],mid(2)); mark([2])
# 3 a temple bell rings, he runs past and does not look
TX_,TY_=-3.6,-.2; stm=ph.tex(["rock_wall_08","stone_wall","rock_face_03","sandstone_blocks"],1.2,tint=(.62,.60,.56),name="stonem"); slab("plat",stm,TX_-1.5,TX_+1.3,TY_-1.2,TY_+1.0,-.2,.28,cell=.2,amp=.03,bev=.05)
for sx in(-.62,.62): slab("post",stm,TX_+sx-.11,TX_+sx+.11,TY_-.11,TY_+.11,.2,2.25,cell=.2,amp=.02,bev=.03)
slab("beam",stm,TX_-.95,TX_+.95,TY_-.14,TY_+.14,2.22,2.46,cell=.2,amp=.02,bev=.04); BE=empty("BELL",(TX_,TY_,2.22)); bz=brass(); b_=lathe("bell",[(.001,-.16),(.03,-.16),(.062,-.19),(.080,-.25),(.090,-.33),(.112,-.40),(.140,-.43),(.136,-.435),(.104,-.405),(.082,-.33),(.070,-.25),(.001,-.19)],bz,parent=BE); v__,f__=tube([Vector((0,0,-.17*i/5)) for i in range(6)],lambda s:.009,7); me=bpy.data.meshes.new("rop"); me.from_pydata([tuple(a) for a in v__],[],f__); obj("rop",me,strawm,BE); cl_=lathe("clap",[(.001,-.47),(.022,-.46),(.026,-.44),(.010,-.42),(.008,-.20),(.001,-.20)],bz,parent=BE); each(lambda f,t:at(BE,f,None,(0,18*math.sin((t-t0(3))*3.9+.6)*math.exp(-.10*max(0,t-t0(3))),0)))
q=random.Random(3); mg=pm("mari",(.90,.32,.02),.6); gp=[(TX_-.80+1.6*i/30,TY_-.17,2.20-.26*math.sin(math.pi*((i/30*3)%1))) for i in range(31)]
for a in gp: o=ball("mgf",.032,mg,2); o.location=a
trident((TX_+1.05,TY_+.1,.28),h=1.9); [diya(TX_+x,TY_-.95,.285,e=13,s=.9) for x in(-.9,-.35,.25,.8)]; p3=runner(VS[3],3,.0,2.5,0,speed=2.2,g=.0); dressV(VS[3],mid(3)); hold_lota(VS[3],mid(3)); mark([3])
# 4 he stands and calls his Ugna
A=Actor(VS[4],ground=.0); hu,hw=empty("HU"),empty("HW"); A.grip("r",hu); A.grip("l",hw); A.curl("r",64); A.curl("l",20); X4,Y4=.0,1.6; CC=21.30-B0
def fn(f,t): c=max(tr(t,(CC-.18,0),(CC+.08,1),(CC+.7,.35)),tr(t,(CC+.95,.3),(CC+1.1,.8),(CC+1.5,.3))); w=math.sin(t*3.2); y=Y4-.35*tr(t,(t0(4)-.3,0),(t0(4)+.5,1)); at(hu,f,(X4-.34,y-.16,.86+.03*w)); at(hw,f,(X4+.22+.10*c,y-.30-.18*c,1.10+.42*c)); A.pose(f,X4,y,4*math.sin(t),spread=1,drop=.04,feet=((.12,0,0),(-.14,0,8)),bend=(5+4*c,6+4*c+1.2*w,4),neck=-2-5*c,head=(-3-7*c,16*math.sin(t*1.7),0),armL=(32,54,-46,0),armR=(44,10,-34,10))
each(fn); dressV(VS[4],F(CC)); hold_lota(VS[4],F(CC)); mark([4]); fill((2.6,3.2,2.6),(X4,Y4,1.2),55,1.4,(.50,.68,1),spans=[4]); fill((-3.0,-3.6,3.2),(X4,Y4,1.0),90,1.6,(.50,.68,1),spans=[4,2])
fill((TX_-2.0,TY_+2.6,2.6),(TX_,TY_,1.7),70,1.2,(1,.74,.46),spans=[3]); fill((1.8,2.0,2.4),(.0,-.5,1.2),60,1.2,(1,.80,.56),spans=[3]); fill((2.4,-1.0,1.6),(0,1.2,.4),40,1.2,(1,.85,.62),spans=[0])
camera([(40,4,(0,0,1),(0,-1,1),(0,0,1),(0,-1,1)),(26,7,(-1.4,2.6,2.7),(.25,-9.0,2.1),(-1.0,1.6,2.6),(.25,-10.0,2.0)),(40,4,(0,0,1),(0,-1,1),(0,0,1),(0,-1,1)),(34,4.5,(TX_-.95,TY_+2.35,1.75),(TX_+1.35,TY_-1.9,1.62),(TX_-.70,TY_+2.15,1.72),(TX_+1.55,TY_-2.3,1.60)),(36,3.6,(X4+.95,Y4+2.15,1.58),(X4-.10,Y4-1.6,1.32),(X4+.75,Y4+1.75,1.56),(X4-.10,Y4-1.6,1.36))],shake=.005)
track(0,36,3.6,lambda t:(1.05,p0(t)[1]-1.25,.34),lambda t:(-.02,p0(t)[1]+.05,.34)); track(2,46,3.0,lambda t:(-1.45,p2(t)[1]-1.10,1.00),lambda t:(-.22,p2(t)[1]-.34,.88),.010)
save(list(VS.values())+[BE,hu,hw],exposure=.42)
