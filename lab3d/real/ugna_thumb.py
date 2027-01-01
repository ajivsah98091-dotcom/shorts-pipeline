"""Thumbnail for long_mm_02 (1 picture; still at 100 %): the servant from behind wrings his hair, bright water into the lota, behind him the huge outline of Mahadev."""
exec(open("/home/user/real/ubase.py").read())
cuts([0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); plain(12.0,-.5,3.0,n=640,az=-25,el=40); stones(110,x=6,y0=-3,y1=9,keep=lambda a,b:math.hypot(a,b)>.9)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(4000,300,1)
day(((0,.07),(99,.07)),sun=((0,0),(99,0)),hz=((0,.02),(99,.02))); stars(y=60,z0=2)
u,ur=ugna(); US=figs(u,ur,"U",(0,1)); only(ur,[99])
# Mahadev, 2.7 times as big, only an outline in front of the light
MX,MY=-1.95,6.2; BG=US[1]; A,top,up,T_=mahadev(u,BG,0,0,face=0,f=1,side=1); G_=empty("BIG",(MX,MY,-.25)); names=[o for o in S.objects if (o==BG or o==T_ or any(c.type=="CHILD_OF" and c.target==BG for c in o.constraints))]
BG.animation_data_clear() if 0 else None
G_.scale=(1.78,)*3
for o in(BG,T_,bpy.data.objects["HTRI"]): o.parent=G_
halo((MX,MY+1.4,2.4),10,10,rays=1.0); halo((MX,MY+.9,2.7),3.4,7,rays=.5)
# the servant kneels, seen from behind, the twisted rope of hair at his right side
A=Actor(US[0],ground=.0); h1,h2=empty("H1"),empty("H2"); A.grip("r",h1); A.grip("l",h2); A.curl("l",72); A.curl("r",72); GX,GY=.46,.16
each(lambda f,t:(A.pose(f,0,0,180,drop=.42,hip=.10,feet=((-.24,.02,62),(-.27,.02,62)),bend=(9,9,7),side=9,twist=-16,neck=10,head=(12,-26,24),armL=(30,60,-70,30),armR=(34,34,-70,12),spread=4),at(h1,f,(GX-.01,GY+.02,.66)),at(h2,f,(GX-.05,GY+.03,.84))))
S.frame_set(1); h0_,h1_,ax_,bk,sd,c=head_axes(US[0],1); q=random.Random(7); V_=[];F_=[]; print("HEAD",tuple(c),"HANDS",[tuple(round(a,2) for a in bonepos(US[0],n)) for n in("middle_01_r","middle_01_l")]); g=Vector((GX,GY,.92))
for i in range(190):
    a=q.uniform(-math.pi,math.pi); el=q.uniform(-.55,1.0); d=(ax_*el+(bk*math.cos(a)+sd*math.sin(a))*math.sqrt(max(0,1-el*el))).normalized(); dg=(g-c).normalized(); P=[c+d*.100]+[c+(d.lerp(dg,u)).normalized()*(.106+.006*u) for u in(.3,.6,.9)]; P.append((c+dg*.13).lerp(g,.55)+Vector((q.gauss(0,.018),q.gauss(0,.018),q.gauss(0,.014)))); ph0=q.uniform(0,6.28); rr=.032*math.sqrt(q.random())
    for k in range(11): z=.92-.046*k; rad=rr*(1 if z>.60 else 1+(.60-z)*3.5); ang=ph0+k*.85; P.append(Vector((GX+rad*math.cos(ang),GY+rad*math.sin(ang),z-(q.uniform(0,.06) if k==10 else 0))))
    r0=q.uniform(.0045,.0085); v,f=tube(smooth_line(P,5),lambda s,r0=r0,i=i:r0*(1+.22*math.sin(s*70+i))*(1 if s<.86 else max(.18,1-(s-.86)*5.6)),6); k=len(V_); V_+=v; F_+=[tuple(k+x for x in w) for w in f]
me=bpy.data.meshes.new("rope"); me.from_pydata([tuple(a) for a in V_],[],F_); obj("rope",me,hairm); sc=ball("scalp",.101,hairm); sc.location=c
jata_down(u,US[0],f=1,front=.0,length=.36,n=210); dhotiback(u,US[0],f=1); lo=lota("LOTA",br,(GX,GY,.004)); lo.rotation_euler=(0,0,math.radians(200)); shw=pm("strm",(.85,.95,1),.04,Transmission_Weight=.7,IOR=1.333,Emission_Color=(.45,.75,1,1),Emission_Strength=1.5)
for i,(dx,dy,r,a) in enumerate(((0,0,.021,.026),(.022,.008,.010,.014),(-.020,-.010,.009,.012))): o=stream("w%d"%i,GX+dx,GY+dy,r,.50,.16,i*3.1,a); o.data.materials[0]=shw
D1=ball("gd",.0055,shw,2); q=random.Random(3)
for i in range(190): a=q.uniform(0,6.28); t=q.uniform(.02,.34); v=q.uniform(.15,.75); o=bpy.data.objects.new("gdr",D1.data); C.objects.link(o); z=.20+q.uniform(.5,1.7)*t-4.9*t*t; o.location=(GX+v*t*math.cos(a),GY+v*t*math.sin(a),max(.012,z)); o.scale=(q.uniform(.4,1.3),)*3
lightat((GX,GY,.36),16,size=.06); lightat((GX+.05,GY-.28,.45),5,size=.08); spot(GX,GY,-1,z=.02,r=.62,hold=.8,e=2); backlight((-.8,2.2,2.6),(0,0,.9),150,1.0,(.60,.78,1)); backlight((1.9,1.2,1.6),(0,0,.8),70,.8,(1,.80,.52)); fill((1.9,-1.5,1.3),(0,0,.7),15,1.0,(1,.82,.62)); fill((-1.6,-1.2,1.2),(0,0,.6),9,1.0,(.60,.75,1))
camera([(34,8,(.42,-3.0,.94),(-.42,.3,.90),(.42,-3.0,.94),(-.42,.3,.90))],shake=0)
save([US[0],US[1],h1,h2],exposure=.05)
