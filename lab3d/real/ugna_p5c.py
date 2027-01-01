"""Ugna part 5, 37.708 to 46.667 s (215 pictures): she turns round / the yard is empty / no footprints / only the old lota rolls and lies still."""
exec(open("/home/user/real/ubase.py").read()); T0=37.708
cuts([0,39.5-T0,40.958-T0,43.125-T0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); sari_mats(); house(); yard(); walls(); front(); back(); dl,dr=door(); dl.rotation_euler.z=math.radians(-92); dr.rotation_euler.z=math.radians(98); tulsi(2.7,-3.4); pot(1.65,-.40,1.1,.15); pot(-3.0,-.42,1.2,.15); stove(-2.3,-1.75,-20); pot(-2.28,-1.73,.85,.36)
sunny(-62,16,e=2.4,col=(1,.62,.42),sky=.95); softsky(); day(jump(2.2,(2.2,2.0),2.1,(2.5,2.4)),sun=jump(.9,(.9,.8),.7,(.7,.35))); see()
w_,wr=sushila(); WS=figs(w_,wr,"W",(0,)); cast(WS); only(wr,[99]); see()
GX,GY=.2,-3.6
# 0 from behind: she turns round to the place where he stood
WX,WY=1.35,-1.75; A=Actor(WS[0],ground=.0); [A.curl(s,26) for s in "lr"]
def fn(f,t): k=tr(t,(.45,0),(1.35,1)); w=math.sin(t*2.2); A.pose(f,WX,WY,-34+18*k-40*(1-k),spread=-2,drop=.02,feet=((.05,0,0),(-.05,0,0)),bend=(2,2+w,2),twist=6*k,neck=2,head=(3,10*k,0),armL=(46,-3,-22,16),armR=(46,-3,-22,16))
each(fn); sari(w_,WS[0],F(.9)); mark([0])
# 1, 2 the empty yard: the broom lies there, smooth dust, wind
B=broom(.60); B.location=(GX+.55,GY+.42,.035); B.rotation_euler=(math.radians(-90),math.radians(4),math.radians(35)); du=puffmat("dust",(.80,.66,.50),.22)
puffs("wind",du,22,lambda t:(GX-1.6+.5*math.sin(t*5),GY-.3+.6*math.sin(t*3.3),.03),(1.1,.1,.05),1.6,.06,.42,t0=.8,t1=5.0,seed=5,spread=.22,asp=(2.2,.8)); mark([0,1,2,3]); q=random.Random(8)
for i in range(26):   # dry leaves and straw blown over the ground
    a=q.uniform(0,6.28); y=GY+q.uniform(-.9,1.1); x0=GX+q.uniform(-3.4,-1.2); b=q.uniform(1.2,4.6); v_=q.uniform(.6,1.3); me=bpy.data.meshes.new("lf9"); s=q.uniform(.018,.034); me.from_pydata([(-s,0,0),(0,-s*.45,.004),(s,0,0),(0,s*.45,.004)],[],[(0,1,2,3)]); o=obj("lf9",me,strawm if i%2 else leafm,smooth=False)
    each(lambda f,t,o=o,a=a,y=y,x0=x0,b=b,v_=v_:at(o,f,(x0+v_*max(0,t-b),y+.12*math.sin(t*2+a),.018+.05*abs(math.sin((t-b)*5+a))*(1 if t>b else 0)),(200*max(0,t-b),160*max(0,t-b)+20,math.degrees(a)+120*max(0,t-b))))
mark([1,2])
# 3 the old lota rolls and lies still; one drop shines on its rim
L=lota("LOTA3",br); E=empty("ROLL"); L.parent=E; L.location=(0,0,-.100); E.rotation_mode="QUATERNION"; XE,YE=GX+.02,GY+.05; R_=.104
def fn(f,t):
    t-=t0(3); u=max(0,1.55-t)/1.55; x=XE-.95*u**2.0-.020*math.sin(max(0,t-1.55)*6.5)*math.exp(-2.6*max(0,t-1.55)); ro=(x-XE)/R_; E.location=(x,YE+.10*(x-XE),R_+.002+.006*abs(math.sin(ro*1.0))*min(1,u*3)); E.rotation_quaternion=(Quaternion((0,1,0),ro+2.35)@Quaternion((1,0,0),math.radians(90-6))); E.keyframe_insert("location",frame=f); E.keyframe_insert("rotation_quaternion",frame=f)
each(fn); mark([3]); ls_=XE,YE-.118,.105
S.frame_set(F(t0(3)+3.0)); bpy.context.view_layer.update(); rim=min([L.matrix_world@Vector((.083*math.cos(a),.083*math.sin(a),.206)) for a in [i*math.pi/18 for i in range(36)]],key=lambda c:c.z); falldrop((rim.x,rim.y,rim.z-.004),t0(3)+2.55,ground=.012,r=.0052,grow=.9); print("RIM",tuple(rim)); fill((GX-1.3,GY-1.0,1.3),(XE,YE,.1),9,.8,(1,.72,.48),spans=[3]); mark([3])
camera([(36,3.4,(WX+.75,WY+1.15,1.72),(WX-.75,WY-1.6,.95),(WX+.95,WY+1.0,1.72),(WX-.95,WY-1.7,.85)),
        (26,5.0,(1.9,-1.1,1.75),(-.5,-4.4,.55),(1.55,-1.45,1.60),(-.5,-4.4,.50)),
        (42,3.2,(GX+1.15,GY-1.05,.34),(GX+.20,GY+.15,.05),(GX+.55,GY-1.20,.30),(GX-.10,GY+.10,.05)),
        (50,3.0,(GX-.35,GY-1.35,.34),(GX-.10,GY+.02,.13),(GX+.10,GY-1.00,.27),(GX+.02,GY+.02,.11))],shake=.002)
save([WS[0],E],exposure=.42)
