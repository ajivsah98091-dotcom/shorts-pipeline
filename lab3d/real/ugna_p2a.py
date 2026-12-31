"""Ugna part 2, 0 to 15.833 s (380 pictures): empty purse / he smiles / two rotis / he walks in / water / fire wood / cow."""
exec(open("/home/user/real/ubase.py").read())
cuts([0,3.875,6.75,8.917,12.25,13.417,14.458]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep()
house(); yard(); walls(); front(); back(); dl,dr=door(); dl.rotation_euler.z=math.radians(-92); dr.rotation_euler.z=math.radians(98); tulsi(2.7,-3.4); pot(-1.5,-.42,.9,.15); pot(1.65,-.40,1.1,.15)
mid=lambda s:F((CUT+[N/FPS])[s])+2
def T(name,s,keys):
    """empty that hands follow: keys = (second, x,y,z)"""
    e=empty(name)
    for f in range(1,N+1): t=(f-1)/FPS; at(e,f,[tr(t,*[(k[0],k[i]) for k in keys]) for i in(1,2,3)])
    return e
# ---- 0: the poet turns his purse upside down: nothing but dust
v,vr=poet(); V1=twin(v,vr,"V1"); V2=twin(v,vr,"V2"); P0=Actor(vr,ground=.0); X0,Y0=-2.6,-3.0
tr_=T("PR",0,[(0,X0-.05,Y0-.36,1.02),(.9,X0-.05,Y0-.40,1.15),(3.9,X0-.05,Y0-.40,1.16)]); tl_=T("PL",0,[(0,X0+.14,Y0-.36,.96),(1.2,X0+.08,Y0-.41,.90),(3.9,X0+.11,Y0-.41,.89)]); P0.grip("r",tr_); P0.grip("l",tl_); P0.curl("r",66); P0.curl("l",16)
for f in range(1,N+1): t=(f-1)/FPS; w=math.sin(t*1.5); P0.pose(f,X0,Y0,0,spread=-2,drop=.02,bend=(3,3+.8*w,4),side=.6*w,neck=8,head=(10,0,0),armL=(40,30,-70,20),armR=(40,30,-70,20)); q_=vr.pose.bones["hand_l"]; P0.rot("hand_l",f,(P0.tw("l")[0],-95))
bunhair(v,vr,f=3); dhotiback(v,vr,f=3,m=shawlm,front=True,long=.14); only(drape(v,vr,f=3)[0],[])
bagm=ph.tex(["cotton_jersey","fabric_pattern_05"],.3,tint=(.55,.24,.14),name="bag"); S.frame_set(F(1.5)); pr=bonepos(vr,"middle_02_r"); print("PURSE HAND",tuple(pr),"L",tuple(bonepos(vr,"middle_01_l")))
bag=lathe("bag",[(.012,.0),(.022,-.02),(.038,-.05),(.050,-.085),(.052,-.115),(.058,-.135),(.055,-.136),(.047,-.115),(.044,-.085),(.032,-.05),(.012,-.022)],bagm,dent=.22,n=40); bag.location=pr+Vector((0,-.012,-.005)); fixto(bag,vr,"hand_r")
dm=puffmat("dust",(.80,.62,.42),.35); puffs("dst",dm,16,lambda t:(pr.x,pr.y-.01,pr.z-.16),(0,-.01,-.16),1.3,.02,.10,t0=1.0,t1=2.6,seed=4,spread=.02)
gr=bpy.data.meshes.new("gr"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.0022); bm.to_mesh(gr); bm.free(); gr.materials.append(strawm); drops(60,lambda t:(pr.x,pr.y-.01,pr.z-.15),lambda q:(q.gauss(0,.05),q.gauss(0,.05),-.1),1.0,2.4,.0,seed=3,me=gr,spread=.016)
[only(o,[0]) for o in [vr,bag]+[o for o in S.objects if o.name.startswith(("bun","bpleat","roll")) and not o.name.endswith("d")]]
# ---- 1: Ugna from behind at the door, he laughs softly, one open hand
seen={o.name for o in S.objects}; new=lambda:[o for o in S.objects if o.name not in seen]
def mark(s):
    global seen; [only(o,s) for o in new() if o.parent is None or o.parent.name in seen]; seen={o.name for o in S.objects}
u,ur=ugna(); U1,U3,U4,U5,U6=[twin(u,ur,"U%d"%i) for i in(1,3,4,5,6)]; [only(q_,[k_]) for q_,k_ in((U1,1),(U3,3),(U4,4),(U5,5),(U6,6),(ur,99))]; seen={o.name for o in S.objects}; A=Actor(U1,ground=.165); A.curl("l",24); A.curl("r",58)
for f in range(1,N+1):
    t=(f-1)/FPS-3.875; w=math.sin(t*1.7); la=tr(t,(.45,0),(.9,1),(1.9,.6),(2.4,0)); j=la*math.sin(t*22)
    A.pose(f,0,-.52,180,spread=-2.5,feet=((.05,0,5),(-.05,0,5)),drop=.02,bend=(2,1+.8*w,1-.5*j),side=.7*w,neck=4-3*la-.6*j,head=(6-13*la-.5*j,tr(t,(1.2,0),(1.5,13),(1.8,-11),(2.1,9),(2.5,0)),0),armL=(48-4*la,-4-32*tr(t,(1.2,0),(1.9,1)),-14-46*tr(t,(1.2,0),(1.9,1)),0),armR=(47,0,-14,8))
jata_down(u,U1,f=mid(1),front=.25,length=.46); dhotiback(u,U1,f=mid(1)); S.frame_set(mid(1)); p=bonepos(U1,"middle_02_r"); hd=bonepos(U1,"head"); l1=lota("LOTA",br,(p.x+.072,p.y+.01,p.z-.200)); l1.rotation_euler=(0,math.radians(-7),math.radians(-20)); fixto(l1,U1,"hand_r")
only(V1,[1]); B=Actor(V1,ground=.03); [B.curl(s,28) for s in "lr"]
for f in range(1,N+1): t=(f-1)/FPS; w=math.sin(t*1.3+1); B.pose(f,-.02,1.70,10,spread=-2,drop=.02,bend=(2,2+.8*w,3),side=.5*w,neck=3,head=(4+2*math.sin(t*.7),6,3),armL=(46,-14,-40,20),armR=(47,-2,-16,10))
bunhair(v,V1,f=mid(1)); dhotiback(v,V1,f=mid(1),m=shawlm,front=True,long=.14); drape(v,V1,f=mid(1)); mark([1])
# ---- 2: a hand sets the leaf plate with two rotis on a low stool
QX,QY=-1.6,-2.6; slab("stool",WOOD,QX-.30,QX+.30,QY-.20,QY+.20,.13,.17,cell=.2,amp=.003,bev=.01)
for a in(-1,1): slab("leg",WOOD,QX+a*.22-.025,QX+a*.22+.025,QY-.17,QY+.17,-.02,.135,cell=.2,amp=.003,bev=.008)
b4={o.name for o in S.objects}; rotis(0,0,0); PL=empty("PLATE"); [setattr(o,"parent",PL) for o in S.objects if o.name not in b4 and o is not PL]
for f in range(1,N+1): t=(f-1)/FPS-6.75; k=tr(t,(0,0),(.62,1)); at(PL,f,(QX+.03*(1-k),QY+.10*(1-k),.174+.17*(1-k)),(-7*(1-k),4*(1-k),0))
only(V2,[2]); B2=Actor(V2,ground=.0); h2=T("H2",2,[(0,QX+.20,QY+.13,.40),(6.75,QX+.20,QY+.13,.40),(7.37,QX+.165,QY+.03,.235),(7.75,QX+.165,QY+.03,.235),(8.5,QX+.32,QY+.35,.62)]); B2.grip("r",h2); B2.curl("r",30); B2.curl("l",30)
for f in range(1,N+1): t=(f-1)/FPS; B2.pose(f,QX+.36,QY+.62,0,drop=.46,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(26,24,20),neck=10,head=(10,0,0),armL=(40,30,-60,20),armR=(30,62,-24,10),spread=10)
l2=lota("LOTA2",br,(QX-.47,QY-.06,gz(QX-.47,QY-.06)+.001)); l2.rotation_euler=(0,0,2.9); mark([2])
# ---- 3: he walks across the courtyard to the house, lota in his hand
walk.walk(U3,N,speed=.80,x0=.0,y0=-4.35-.80*8.917,face=180,step=.50,lean=3,amp=.8); jata_down(u,U3,f=mid(3)); dhotiback(u,U3,f=mid(3)); S.frame_set(mid(3)); p3=bonepos(U3,"middle_02_r"); l3=lota("LOTA3",br,(p3.x+.070,p3.y+.01,p3.z-.205)); l3.rotation_euler=(0,math.radians(-6),-.35); Actor(U3).curl("r",58); fixto(l3,U3,"hand_r"); mark([3])
# ---- 4: water runs out of the lota into the big jar
JX,JY=2.2,-2.0; jr=pot(JX,JY,1.75,gz(JX,JY)); l4=lota("LOTA4",br); lip=Vector((JX-.02,JY,.93))
for f in range(1,N+1):
    t=(f-1)/FPS-12.25; a=88+5*math.sin(t*2); l4.rotation_mode="XYZ"; R_=Euler((0,math.radians(-a),.0)).to_matrix(); l4.location=lip-R_@Vector((-.074,0,.200)); l4.rotation_euler=R_.to_euler(); l4.keyframe_insert("location",frame=f); l4.keyframe_insert("rotation_euler",frame=f)
[stream("s4%d"%i,JX-.03+dx,JY+dy,r,.935,.50,i*3.1,a) for i,(dx,dy,r,a) in enumerate(((0,0,.015,.016),(-.012,.010,.007,.010),(.008,-.012,.006,.009)))]
drops(40,lambda t:(JX-.03,JY,.60),lambda q:(q.gauss(0,.30),q.gauss(0,.30),q.uniform(.4,1.2)),12.2,N/FPS,.0,seed=3,me=drop(.0032))
A4=Actor(U4,ground=.0); cc=lip+Vector((.105,0,.075)); h4=empty("H4",cc+Vector((.085,-.135,-.03))); h5=empty("H5",cc+Vector((.085,.135,-.03))); A4.grip("l",h4); A4.grip("r",h5); A4.curl("l",30); A4.curl("r",30)
for f in range(1,N+1): t=(f-1)/FPS; w=math.sin(t*2); A4.pose(f,JX+.62,JY+.16,-78,drop=.10,bend=(10,12+w,12),neck=14,head=(16,0,0),armL=(40,36,-66,20),armR=(40,36,-60,20))
jata_down(u,U4,f=mid(4),front=.25); dhotiback(u,U4,f=mid(4)); dhotiback(u,U4,f=mid(4),front=True); mark([4])
# ---- 5: fire wood on his shoulder
walk.walk(U5,N,speed=.95,x0=-.35,y0=-2.9+.95*13.94,face=0,step=.55,lean=6,amp=.6); W5=Actor(U5)
for f in range(1,N+1): W5.rot("upperarm_r",f,(walk.Y,30),(walk.X,-128)); W5.rot("lowerarm_r",f,(walk.X,-50)); W5.rot("neck_01",f,(walk.X,10),(walk.Y,-10))
W5.curl("r",50); jata_down(u,U5,f=mid(5),front=.2); dhotiback(u,U5,f=mid(5)); dhotiback(u,U5,f=mid(5),front=True); S.frame_set(mid(5)); s5=bonepos(U5,"upperarm_r"); bn=bundle(22,1.15,.105); bn.location=s5+Vector((-.05,.02,.155)); bn.rotation_euler=(0,math.radians(-6),math.radians(68)); fixto(bn,U5,"spine_03"); h9=empty("H9",(-.27,-.10,.09),bn); W5.grip("r",h9); mark([5])
# ---- 6: green fodder for the cow
KX,KY=-3.9,-4.1; cow(KX,KY,rot=-62,eat=[(14.3,1),(15.1,.55),(15.8,.95)]); hx,hy=KX-1.12*math.sin(math.radians(62)),KY-1.12*math.cos(math.radians(62)); q=random.Random(4); G=[]
for i in range(650): x,y=hx+q.gauss(-.05,.20),hy+q.gauss(0,.18); a=q.uniform(0,6.28); l=q.uniform(.12,.34); z=q.uniform(.02,.26)*max(.1,1-math.hypot(x-hx,y-hy)*2); G.append(((x,y,z),(x+l*.5*math.cos(a),y+l*.5*math.sin(a),z+q.uniform(.02,.10)),(x+l*math.cos(a),y+l*math.sin(a),z+q.uniform(-.02,.03))))
strands("grass",leafm,[[(a,b,max(.012,c)) for a,b,c in g] for g in G],.0042)
A6=Actor(U6,ground=.0); h6=T("H6",6,[(0,hx+.30,hy-.35,.55),(14.4,hx+.30,hy-.35,.55),(15.0,hx+.14,hy-.16,.30),(15.4,hx+.14,hy-.16,.30),(15.9,hx+.3,hy-.3,.5)]); A6.grip("l",h6); A6.curl("l",40); A6.curl("r",30)
for f in range(1,N+1): A6.pose(f,hx+.62,hy-.62,135,drop=.42,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(20,18,16),neck=8,head=(6,0,0),armL=(34,50,-30,12),armR=(40,30,-60,20),spread=10)
jata_down(u,U6,f=mid(6),front=.2); dhotiback(u,U6,f=mid(6)); S.frame_set(F(15.2)); hp=bonepos(U6,"middle_01_l"); q=random.Random(8); hg=strands("hg",leafm,[((q.gauss(0,.015)-.10*c_x,q.gauss(0,.015)-.10*c_y,q.gauss(0,.02)),(0+q.gauss(0,.012),q.gauss(0,.012),.0),(.17*c_x+q.gauss(0,.04),.17*c_y+q.gauss(0,.04),-.09+q.gauss(0,.05))) for c_x,c_y in [(math.cos(w),math.sin(w)) for w in [q.gauss(3.6,.35) for _ in range(70)]]],.0036); hg.location=hp+Vector((0,0,-.03)); fixto(hg,U6,"hand_l"); mark([6])
sunny(-62,30,e=7.0,col=(1,.85,.66),sky=.75)
fill((X0+1.4,Y0-1.6,1.7),(X0,Y0-.3,1.2),14,1.2,(1,.90,.78),spans=[0]); fill((-1.4,2.6,1.9),(-.02,1.7,1.2),45,1.2,(1,.74,.48),spans=[1])
wx=-.35
camera([(52,2.8,(X0+.30,Y0-1.75,1.26),(X0+.03,Y0-.30,1.03),(X0+.20,Y0-1.55,1.20),(X0+.03,Y0-.32,1.01)),
        (46,2.6,(.95,-1.95,1.72),(.02,-.4,1.66),(.72,-1.75,1.76),(.02,-.3,1.68)),
        (42,3.2,(QX-.85,QY-1.05,.62),(QX-.06,QY+.02,.22),(QX-.62,QY-.86,.54),(QX-.06,QY,.20)),
        (34,4.0,(1.25,-6.1,.62),(.1,-3.6,1.12),(1.0,-4.9,.70),(.0,-1.6,1.00)),
        (50,2.8,(JX-1.15,JY-1.05,1.02),(JX+.06,JY,.80),(JX-.98,JY-.95,.98),(JX+.05,JY,.78)),
        (38,3.6,(-2.55,-4.7,1.25),(wx,-2.7,1.42),(-2.25,-4.7,1.22),(wx,-3.5,1.42)),
        (50,2.0,(hx+.35,hy-2.35,.80),(hx-.06,hy-.12,.50),(hx+.10,hy-2.15,.72),(hx-.06,hy-.12,.48))],shake=.004)
save([ur,vr,U1,V1,V2,U3,U4,U5,U6,PL,l4],exposure=.0)
