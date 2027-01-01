"""Ugna part 7, 2.042 to 14.042 s (288 pictures): forgive me, come back / Mahadev speaks, seen from behind / his light sinks into the earth / a Shivling rises out of the ground."""
exec(open("/home/user/real/ubase.py").read()); T0=49/24
cuts([0,107/24-T0,188/24-T0,246/24-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); exec(open("/home/user/real/uwild.py").read()); stone_mats(); see()
MX,MY=.0,-7.2; CLR=lambda x,y:not(abs(x)<2.0 and -15<y<5.5) and math.hypot(x-MX,y-MY)>3.0; forest(x0=-14,x1=14,y0=-22,y1=9,n=95,free=CLR,under=330)
sunny(-50,40,e=7.5,col=(1,.86,.62),sky=1.0); softsky(2.0); day(jump(.05,.10,(.03,.05),(.12,.18)),sun=jump(0,0,0,0)); ml=bpy.data.lights.new("moon9","SUN"); ml.angle=.04; ml.color=(.40,.60,1); mo=bpy.data.objects.new("moon9",ml); C.objects.link(mo); mo.rotation_euler=(math.radians(38),math.radians(-24),0); MK=jump(.3,.3,(.3,.8),(.7,.9)); each(lambda f,t:(setattr(ml,"energy",5*tr(t,*MK)),ml.keyframe_insert("energy",frame=f))); fog((-11,-17,-26,-38),(.05,.08,.14,.25),(.42,.56,.75),.12)
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(1,2)); VS=figs(v,vr,"V",(0,1,3)); cast(US,VS); only(ur,[99]); only(vr,[99]); gold=pm("gold2",(1,.8,.5),.4,Emission_Color=(1,.80,.50,1),Emission_Strength=10); gold.use_fake_user=True; see()
# 0 his folded hands, trembling, in the light; from the side behind him
QX,QY=.0,MY+2.7; A=Actor(VS[0],ground=.0); a0,b0=empty("A0"),empty("B0"); A.grip("l",a0); A.grip("r",b0); flat(A)
def fn(f,t): k=tr(t,(0,0),(1.5,1)); w=.8*math.sin(t*2.2); j=.004*math.sin(t*36); kneel(A,f,QX,QY,0,w=w,nod=-6-12*k,join=(a0,b0,.056,1.00+.10*k+j,.33)); palms(A,f)
each(fn); dressV(VS[0],mid(0)); halo((QX,QY-4.2,1.7),4.2,7,rays=1.0); backlight((QX-.3,QY-3.6,1.9),(QX,QY,1.0),330,1.4,(1,.88,.68)); sparks(70,lambda q:(QX+q.uniform(-1.4,1.2),QY+q.uniform(-2,.6),q.uniform(.3,2.0)),-1,2.3,life=2.0,r=.0026,m=gold); mark([0])
# 1 Mahadev from behind, the poet small in his light
mahadev(u,US[1],MX,MY,face=180,f=mid(1),side=1); P1=Actor(VS[1],ground=.0); a1,b1=empty("A1"),empty("B1"); P1.grip("l",a1); P1.grip("r",b1); flat(P1); PX,PY=.25,MY+2.5
each(lambda f,t:(kneel(P1,f,PX,PY,0,w=.8*math.sin(t*1.8),nod=34,bend=7,join=(a1,b1,.056,.94,.45)),palms(P1,f))); bunhair(v,VS[1],f=mid(1)); drape(v,VS[1],f=mid(1)); dhotiback(v,VS[1],f=mid(1),m=shawlm,front=True)
backlight((MX+.2,MY+.5,2.5),(PX,PY,.7),240,.7,(1,.88,.66)); backlight((MX-1.8,MY-1.5,2.6),(MX,MY,1.5),60,.9,(.45,.68,1)); backlight((MX+1.9,MY-1.2,2.2),(MX,MY,1.4),45,.9,(.55,.72,1)); sparks(80,lambda q:(MX+q.uniform(-1.3,1.3),MY+q.uniform(.3,3.0),q.uniform(.2,2.2)),t0(1)-1.2,t0(2)-.2,life=2,r=.0026,m=gold,seed=8); mark([1])
# 2 the light gathers and sinks into the earth
K2=((t0(2),1.0),(t0(2)+.7,.9),(t0(2)+1.9,.0)); mahadev(u,US[2],MX,MY,face=180,f=mid(2),side=1); H1=halo((MX,MY-1.2,1.6),4.4,9,keys=K2,rays=1.0); H2=halo((MX,MY+.55,1.2),1.5,16,keys=((t0(2),.0),(t0(2)+.9,.9),(t0(2)+1.5,1.3),(t0(2)+2.1,.55),(t0(2)+2.4,.45)),rays=.7)
each(lambda f,t:at(H2,f,(MX,MY+.55,1.35-1.20*tr(t,(t0(2)+.9,0),(t0(2)+2.1,1))))); [only(r,[2]) for r in(US[2],)]
each(lambda f,t:None); S.frame_set(1); q=random.Random(6)
for i in range(150):   # sparks are drawn down into one place
    o=bpy.data.objects.new("spk2",ball("sp2",.0034,gold,2).data if i==0 else spk2d); C.objects.link(o); spk2d=o.data; a=q.uniform(0,6.28); r=q.uniform(.2,1.2); z0=q.uniform(.3,2.1); b=t0(2)+q.uniform(.1,1.5); L_=q.uniform(.7,1.1)
    def fn(f,t,o=o,a=a,r=r,z0=z0,b=b,L_=L_): k=max(0,min(1,(t-b)/L_)); e_=k*k; o.location=(MX+r*(1-e_)*math.cos(a+3*e_),MY+.3+r*(1-e_)*math.sin(a+3*e_)*.6,.05+(z0-.05)*(1-e_)); s=(1 if 0<k<1 else 0)*q_s(i,t); o.scale=(s,s,s); o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
    q_s=lambda i,t:.7+.5*math.sin(t*9+i); each(fn)
bpy.data.objects["sp2"].hide_render=True; fade=US[2]; lightat((MX,MY+.5,.30),60,col=(1,.84,.60),size=.2,keys=((t0(2)+.8,0),(t0(2)+1.8,1),(t0(2)+2.4,.7))); backlight((MX,MY-2.0,2.4),(MX,MY+5,.4),420,1.6,(1,.88,.68),keys=K2); mark([2])
each(lambda f,t:[(setattr(o,"hide_render",not(shot(f)==2 and t<t0(2)+1.45)),o.keyframe_insert("hide_render",frame=f)) for o in [US[2]]+list(US[2].children_recursive)+[x for x in S.objects if x.name.startswith(("jata","scalp","mukut","crescent","bpleat","roll","snake","TRI","tri","damaru")) and x.animation_data and x.hide_render is not None and any(c.type=="CHILD_OF" and c.target==US[2] for c in x.constraints)]])
# 3 the earth opens, the Shivling rises; the old lota stands beside it
GX,GY=.0,-2.0; gz_=fz(GX,GY); R1,R2=11.65-T0,13.45-T0; SL=shivling(GX,GY,gz_,1.25); each(lambda f,t:at(SL,f,(GX+.004*math.sin(t*40)*tr(t,(R1,1),(R2,0)),GY,gz_-.52+.50*tr(t,(R1,0),(R2,1))))); soil=ph.tex(["brown_mud_dry","mud_cracked_dry_03","brown_mud"],.8,tint=(.50,.38,.27),name="soil"); q=random.Random(4)
for i in range(64):   # clods that are pushed aside
    a=q.uniform(0,6.28); s=q.uniform(.025,.070); me=bpy.data.meshes.new("clod"); b_=bmesh.new(); bmesh.ops.create_icosphere(b_,subdivisions=3,radius=s)
    for w_ in b_.verts: w_.co*=1+.45*noise.noise(w_.co*22+Vector((i,0,0)))
    b_.to_mesh(me); b_.free(); o=obj("clod",me,soil); r1=q.uniform(.15,.30)+(.10 if s<.04 else 0); ti=R1+q.uniform(0,.5); r0=r1*.35
    def fn(f,t,o=o,a=a,r0=r0,r1=r1,ti=ti,s=s): k=tr(t,(ti,0),(ti+.9,1)); r=r0+(r1-r0)*k; at(o,f,(GX+r*math.cos(a),GY+r*math.sin(a),gz_-.05+(.05+s*.35)*k+.07*math.sin(math.pi*k)),(200*k*math.cos(a),200*k*math.sin(a),0))
    each(fn)
du=puffmat("dust",(.72,.58,.44),.30); puffs("sd",du,26,lambda t:(GX+.18*math.cos(t*17),GY+.18*math.sin(t*17),gz_+.03),(0,0,.16),1.5,.05,.34,t0=R1,t1=R2,seed=5,spread=.10); lz=lota("LOTA3",br,(GX+.52,GY-.10,fz(GX+.52,GY-.10)+.02)); lz.rotation_euler=(0,0,2.6)
halo((GX,GY+.55,gz_+.28),1.5,9,keys=((t0(3),.35),(R1,.5),(R2,1.0),(14.0-T0,.9)),rays=.7); lightat((GX,GY+.40,gz_+.35),40,col=(1,.84,.60),size=.15,keys=((t0(3),.4),(R1,.5),(R2,1.0))); lightat((GX,GY,gz_+.02),16,col=(1,.72,.42),size=.1,keys=((t0(3),.6),(R1,1.2),(R2,.3))); fill((GX-1.2,GY-1.6,1.1),(GX,GY,.2),18,.8,(.70,.80,1),spans=[3]); sparks(70,lambda q:(GX+q.gauss(0,.25),GY+q.gauss(0,.25),gz_+.05),R1-.2,13.6-T0,life=1.8,vz=(.2,.5),r=.0022,m=gold,seed=9)
P3=Actor(VS[3],ground=.0); a3,b3=empty("A3"),empty("B3"); P3.grip("l",a3); P3.grip("r",b3); flat(P3); each(lambda f,t:(kneel(P3,f,GX+.95,GY+1.65,-32,w=.8*math.sin(t*1.8),nod=4,join=(a3,b3,.056,1.02,.34)),palms(P3,f))); dressV(VS[3],mid(3)); mark([3])
camera([(46,3.2,(QX+.95,QY+1.35,1.40),(QX-.02,QY-.30,1.06),(QX+.80,QY+1.20,1.34),(QX-.02,QY-.32,1.10)),(36,4.0,(MX+1.05,MY-1.15,1.95),(PX-.15,PY-.2,.95),(MX+.90,MY-.95,1.90),(PX-.12,PY-.2,.92)),(30,4.5,(MX+.55,MY+4.6,1.15),(MX,MY,1.25),(MX+.35,MY+3.9,.85),(MX,MY+.3,.75)),(44,3.2,(GX-.55,GY-1.95,.62),(GX+.10,GY+.05,gz_+.10),(GX-.30,GY-1.55,.48),(GX+.10,GY+.05,gz_+.20))],shake=.003)
save(list(US.values())+list(VS.values())+[a0,b0,a1,b1,a3,b3],exposure=.15)
