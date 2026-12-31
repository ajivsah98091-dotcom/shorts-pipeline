"""Ugna part 2, 18.792 to 24.5 s (137 pictures): night, the servant listens in the dark corner, his hands beat time on the lota / nobody asks where he comes from."""
exec(open("/home/user/real/ubase.py").read()); T0=18.792
cuts([0,21.417-T0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep()
house(); yard(); walls(); front(); dl,dr=door(); dl.rotation_euler.z=math.radians(-96); dr.rotation_euler.z=math.radians(60)
UX,UY=-2.35,2.75; FC=48   # he sits in the back corner and looks towards the lamp
u,ur=ugna(); A=Actor(ur,ground=.03); fx,fy=math.sin(math.radians(FC)),-math.cos(math.radians(FC)); rx,ry=-math.cos(math.radians(FC)),-math.sin(math.radians(FC)); LX,LY=UX+.30*fx+.40*rx,UY+.30*fy+.40*ry; KX,KY=UX+.36*fx-.13*rx,UY+.36*fy-.13*ry
lo=lota("LOTA",br,(LX,LY,.035)); lo.rotation_euler=(0,0,math.radians(FC-60)); sx,sy=fy*-1,fx
hr_=empty("HR"); hl_=empty("HL"); A.grip("r",hr_); A.grip("l",hl_); A.curl("r",22); A.curl("l",18)
for f in range(1,N+1):
    t=(f-1)/FPS; b=(t*1.9)%1; up=.075*math.sin(math.pi*min(1,b*1.25))**1.5 if t<21.3-T0 else .0; bob=.5+.5*math.cos(2*math.pi*b)
    at(hr_,f,(LX-.05*fx-.06*rx,LY-.05*fy-.06*ry,.325+up)); at(hl_,f,(KX,KY,.665+.012*bob))
    A.pose(f,UX,UY,FC,spread=1,drop=.76,hip=.0,feet=((.44,.0,0),(.40,.0,0)),bend=(16,13+1.5*bob,9),neck=5+2*bob,head=(9+3*bob,3*math.sin(t*.9),2*math.sin(t*1.9*math.pi)),armL=(34,48,-52,14),armR=(34,48,-56,14))
jata_down(u,ur,f=30,front=.36,length=.42); dhotiback(u,ur,f=30)
fp=pleats('lap',[(tuple(Vector((UX+.30*fx+.14*rx,UY+.30*fy+.14*ry,.64))),tuple(Vector((UX+.30*fx-.14*rx,UY+.30*fy-.14*ry,.64)))),(tuple(Vector((UX+.42*fx+.17*rx,UY+.42*fy+.17*ry,.52))),tuple(Vector((UX+.42*fx-.17*rx,UY+.42*fy-.17*ry,.52)))),(tuple(Vector((UX+.44*fx+.13*rx,UY+.44*fy+.13*ry,.28))),tuple(Vector((UX+.44*fx-.13*rx,UY+.44*fy-.13*ry,.28)))),(tuple(Vector((UX+.45*fx+.12*rx,UY+.45*fy+.12*ry,.10))),tuple(Vector((UX+.45*fx-.12*rx,UY+.45*fy-.12*ry,.10))))],cot,k=6,depth=.012)
S.frame_set(30); hd=bonepos(ur,"head"); print("HEAD",tuple(hd),"KNEE",tuple(bonepos(ur,"calf_l")),"PELVIS",tuple(bonepos(ur,"pelvis")),"HAND",tuple(bonepos(ur,"hand_r")))
# one drop falls from the hair and shines on the floor
gm=pm("shine",(.6,.85,1),.1,Emission_Color=(.45,.75,1,1),Emission_Strength=7); dp=bpy.data.meshes.new("dp"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=.007); bm.to_mesh(dp); bm.free(); d=obj("drop1",dp,gm); DX,DY=hd.x+.16*fx+.10*sx,hd.y+.16*fy+.10*sy; TD=22.95-T0
for f in range(1,N+1): t=(f-1)/FPS-TD; z=max(.036,hd.z-.36-4.9*max(0,t)**2); s=0 if t<-.4 else min(1,(t+.4)/.4) if t<0 else (1 if z>.04 else max(0,1-(t-.45)*.6)); at(d,f,(DX,DY,z)); d.scale=(s*(1 if z>.04 else 1.8),s*(1 if z>.04 else 1.8),s*(1.4 if z>.04 else .35)); d.keyframe_insert("scale",frame=f)
only(d,[1])
# the lamp of the singer; he himself is only a dark shape from behind in the second shot
diya(-.35,1.55,.22,e=215,s=1.25); slab("stool",WOOD,-.62,-.08,1.36,1.74,.17,.22,cell=.2,amp=.003,bev=.01)
for a in(-1,1): slab("leg",WOOD,-.35+a*.20-.025,-.35+a*.20+.025,1.40,1.70,.02,.175,cell=.2,amp=.003,bev=.008)
v,vr=poet(); B=Actor(vr,ground=.03)
for f in range(1,N+1): t=(f-1)/FPS; w=math.sin(t*1.9); B.pose(f,.42,1.10,-126,spread=10,drop=.74,feet=((.44,0,0),(.42,0,0)),bend=(8,8+1.2*w,6),side=2*w,neck=-3,head=(-4+3*w,5*math.sin(t*.8),3*w),armL=(40,40,-50,16),armR=(40,40,-50,16))
bunhair(v,vr,f=90); drape(v,vr,f=90); [only(o,[1]) for o in [vr]+[o for o in S.objects if o.name.startswith(("bun","bpleatd"))]]
pot(-3.0,1.9,1.2,.03); pot(-2.98,1.45,.8,.03)
sunny(-72,38,e=.55,col=(.45,.62,1),sky=.015); fill((-1.2,.5,2.1),(UX,UY,.6),70,1.4,(.45,.62,1))
camera([(40,2.8,(LX+.80,LY-1.20,.62),(LX+.09,LY+.02,.42),(LX+.62,LY-1.02,.56),(LX+.08,LY+.02,.41)),
        (34,3.4,(-.55,.95,.95),(UX+.12,UY-.1,.62),(.92,.55,1.22),(UX+.45,UY-.35,.62))],shake=.003)
save([ur,vr],exposure=.35)
