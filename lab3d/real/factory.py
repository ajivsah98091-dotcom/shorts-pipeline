"""10KF 11, 8.10 to 16.85 s: eleven o'clock, the siren, payday, everybody runs."""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/base.py").read()); exec(open("/home/user/real/crew.py").read())
VARY=1; cuts([0,1.35,3.2,5.65]); END=N/FPS; rr=random.Random(21)
G=Mesh(); YF=14
# ---------- the factory: brick front with a gate, clock, siren, chimneys ----------
bays=[-11.4,-8.4,-5.4,-2.9,2.9,5.4,8.4,11.4]; HT=10.2
def wall(x0,x1,z0,z1,m="pl3",d=.35): G.box(m,x0,x1,YF,YF+d,z0,z1)
edges=[-13]+[(a+b)/2 for a,b in zip(bays,bays[1:])]+[13]
for i,c in enumerate(bays):
    a,b=edges[i],edges[i+1]
    if i==3: b=-2.0
    if i==4: a=2.0
    hw=.62 if i in(3,4) else .95
    for z0,w0,w1,z1 in((0,1.2,3.7,4.6),(4.6,5.3,8.5,HT)):
        wall(a,c-hw,z0,z1); wall(c+hw,b,z0,z1); wall(c-hw,c+hw,z0,w0); wall(c-hw,c+hw,w1,z1); lit=(i*7+int(z0))%3!=1
        G.box("warm2" if lit else "glass",c-hw,c+hw,YF+.24,YF+.27,w0,w1)
        for q in range(4): x=c-hw+2*hw*q/3; G.box("iron",x-.02,x+.02,YF+.16,YF+.22,w0,w1)
        for q in range(6): z=w0+(w1-w0)*q/5; G.box("iron",c-hw,c+hw,YF+.16,YF+.22,z-.018,z+.018)
        G.box("stone",c-hw-.12,c+hw+.12,YF-.12,YF,w0-.14,w0); G.box("stone",c-hw-.12,c+hw+.12,YF-.08,YF,w1,w1+.24)
    G.box("pl3",a-.18,a+.18,YF-.16,YF,0,HT) if i else None
wall(-2,2,4.3,HT); G.box("stone",-2.3,2.3,YF-.14,YF,4.0,4.35)
for s in(-1,1): G.box("stone",min(s*2,s*2.35),max(s*2,s*2.35),YF-.14,YF,0,4.0); G.box("dgreen",min(s*1.95,s*2.0),max(s*1.95,s*2.0),YF-1.9,YF,0,3.7)
G.box("roof",-2,2,YF+3,YF+3.1,0,4.3); G.box("stone",-13.2,13.2,YF-.28,YF+.1,HT,HT+.35); G.box("stone",-13,13,YF-.10,YF,4.55,4.78); G.box("roof",-13,13,YF,YF+12,HT+.3,HT+.6)
for s in(-1,1): G.box("pl3",min(s*13,s*13.4),max(s*13,s*13.4),-14,YF,0,4.2); G.box("stone",min(s*12.9,s*13.5),max(s*12.9,s*13.5),-14,YF,4.2,4.4)
G.done(.012)
for x,y,h in((-7.5,22,24),(4.5,25,28)):
    bpy.ops.mesh.primitive_cone_add(vertices=28,radius1=1.25,radius2=.8,depth=h,location=(x,y,h/2)); o=bpy.context.object; o.data.materials.append(MAT["pl3"]); [setattr(p,"use_smooth",True) for p in o.data.polygons]
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,5,0)); g=bpy.context.object; g.data.materials.append(MAT["cob"])
def cy(m,r,d,loc,rot=(math.pi/2,0,0),r2=None,v=48):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
face=pm("face",(.80,.74,.60),.5,Emission_Color=(1,.85,.6,1),Emission_Strength=.12); brass=pm("brass",(.72,.48,.18),.28,Metallic=1.0); CX,CZ=0,6.55
cy(MAT["iron"],1.02,.22,(CX,YF-.12,CZ)); cy(face,.92,.05,(CX,YF-.25,CZ))
for i in range(60):
    a=2*math.pi*i/60; big=i%5==0; r=.83; L=.13 if big else .05; bpy.ops.mesh.primitive_cube_add(size=1,location=(CX+r*math.sin(a),YF-.285,CZ+r*math.cos(a)),rotation=(0,a,0)); o=bpy.context.object; o.scale=(.034 if big else .012,.012,L); o.data.materials.append(MAT["iron"])
for i in range(1,13): a=2*math.pi*i/12; text(str(i),(CX+.63*math.sin(a),YF-.285,CZ+.63*math.cos(a)),.20,MAT["iron"])
hands=[]
for w,L in((.055,.46),(.038,.74)):
    e=bpy.data.objects.new("hand",None); C.objects.link(e); e.location=(CX,YF-.31-.02*len(hands),CZ); me=bpy.data.meshes.new("h"); me.from_pydata([(-w,0,-.12),(w,0,-.12),(w*.35,0,L),(-w*.35,0,L)],[],[(0,1,2,3)]); me.materials.append(MAT["iron"]); o=bpy.data.objects.new("h",me); C.objects.link(o); o.parent=e; so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.015; hands.append(e)
cy(brass,.06,.10,(CX,YF-.35,CZ))
for f in range(1,N+1):
    t=(f-1)/FPS; mi=tr(t,(0,58.4),(.18,58.4),(.27,59.15),(.34,59),(.62,59),(.71,60.18),(.80,60)); hands[1].rotation_euler=(0,math.radians(mi*6),0); hands[0].rotation_euler=(0,math.radians((10+mi/60)*30),0)
    for h in hands: h.keyframe_insert("rotation_euler",frame=f)
SI=Vector((1.62,YF-.55,7.75)); horn=cy(brass,.30,.62,SI,(math.radians(100),0,0),.07); cy(MAT["iron"],.05,1.0,(1.62,YF-.2,7.55),(0,0,0)); cy(brass,.09,.5,(1.62,YF-.2,7.8),(0,0,0))
steam=puffmat("steam",(.95,.93,.90),.60,.25); smoke=puffmat("smoke",(.30,.27,.25),.75,.05)
puffs("steam",steam,36,SI+Vector((0,-.35,0)),(-.5,-2.0,1.1),1.35,.14,2.1,1.30,99,2,.05); puffs("smokeA",smoke,16,(-7.5,22,24.5),(2.2,-.3,1.5),7,1.0,4.6,seed=3,spread=.25); puffs("smokeB",smoke,16,(4.5,25,28.5),(2.2,-.3,1.5),7,1.0,4.8,seed=4,spread=.25)
# ---------- payday table ----------
table=bpy.data.objects.new("table",None); C.objects.link(table); old=set(bpy.data.objects); K=Mesh()
for q in range(4): K.box("cartw",-1.9,1.9,2.62+.20*q,2.62+.20*q+.192,.80,.845)
for x in(-1.7,0,1.7):
    for y in(2.72,3.3): K.box("cartw",x-.04,x+.04,y-.04,y+.04,0,.80)
    K.box("cartw",x-.03,x+.03,2.7,3.32,.62,.70)
K.done(.004); ty=2.9
for i in range(130):
    x=rr.uniform(-1.75,1.75); y=rr.uniform(2.70,3.02); lay=rr.randint(0,3) if abs(y-2.82)<.09 else rr.randint(0,1); o=bpy.data.objects.new("tb",bme); C.objects.link(o); o.location=(round(x/.185)*.185+rr.gauss(0,.008),2.72+.108*rr.randint(0,2),.863+.036*lay); o.rotation_euler=(0,0,rr.gauss(0,.09)+(math.pi/2 if rr.random()<.0 else 0))
for o in set(bpy.data.objects)-old: 
    if o.parent is None: o.parent=table
only(table,(2,))
# ---------- people ----------
U=crew(6); A=[]; ids=[]
for i,(b,r) in enumerate(U): A.append((Actor(r,0),b,i))
for k in range(16): b,r=U[k%6]; q=twin(b,r,"TW%d"%k,rr.uniform(.96,1.05)); A.append((Actor(q,0),b,k%6))
st=[stack(8 if i<4 else rr.choice((4,6,8)),"ST%d"%i,r=rr) for i in range(len(A))]
gr=[]
for i in range(len(A)):
    a=A[i][0]; e=[bpy.data.objects.new("g%d%s"%(i,s),None) for s in "lr"]; [C.objects.link(x) for x in e]; a.grip("l",e[0]); a.grip("r",e[1]); gr.append(e)
for a,b,i in A: a.fist("l",30); a.fist("r",30)
yard=[(rr.uniform(-.28,.28)+(-2.6+1.05*(i%6)),2.0+1.25*(i//6)+rr.uniform(-.25,.25)) for i in range(len(A))]
lane=[(-1.15,1.0),(1.25,1.9),(-2.3,2.6),(2.5,3.3),(.75,4.2),(-.75,4.9),(1.9,5.4),(-1.7,6.1),(3.1,6.6),(-3.0,7.1),(.2,7.6),(1.3,8.4),(-1.1,8.9),(2.3,9.5),(-2.2,10.0),(.6,10.6),(-.5,11.4),(1.5,12.0),(-1.5,12.7),(.9,13.4),(-.9,14.2),(.2,15.2)]
for f in range(1,N+1):
    t=(f-1)/FPS; s=shot(f)
    if s<=1:
        for a,_,_ in A: a.hold('l',f,0); a.hold('r',f,0)
    for n,(a,b,i) in enumerate(A):
        ph_=n*1.7; e=st[n]; q=0
        if s<=1:      # the yard, backs to the camera, heads go up when the siren sounds
            u=t-CUT[1]; x,y=yard[n]; k=tr(u,(-.1,0),(.15+.02*n,1)); w=math.sin(t*1.3+ph_)
            a.pose(f,x,y+3,180+8*math.sin(ph_),sway=.02*w,feet=((.04,0,0),(-.04,0,0)),bend=(0,2-3*k,0),neck=-10*k,head=(8-26*k,(18*math.sin(ph_*2))*(1-k),0),armL=(46,4*w,-14-10*k,14),armR=(46,-4*w,-14,14) if n%4!=1 else (30,20+100*k,-30,20)); vis=False
        elif s==2:    # grab the pay
            u=t-CUT[2]; t0=.10+.40*((0,2,1,3)[n] if n<4 else 0)
            if n<4:
                x=(-1.25,-.42,.45,1.28)[n]; k=tr(u,(t0-.1,.25),(t0+.28,1),(t0+.62,.15)); tu=tr(u,(t0+.60,0),(t0+1.05,1)); away=max(0,u-t0-.85); side=-1 if n<2 else 1
                a.pose(f,x+side*1.6*away**1.5*.9,3.86+.55*tu+1.6*away**1.4,side*-0+tu*side*-128 if 0 else tu*side*128,drop=.03+.07*k,hip=-.05*k,feet=((.14-.1*tu,0,0),(-.12+.1*tu,.03*k,14*k)),bend=(15*k+4,15*k+4,9*k),neck=-8*k,head=(16*k-4,(-24 if n%2 else 22)*(1-k)*(1-tu),0),armL=(46,30,-60,60),armR=(46,30,-60,60))
                rz=math.radians(tu*side*128); fw=Vector((math.sin(rz),-math.cos(rz),0)); root=Vector((x+side*1.6*away**1.5*.9,3.86+.55*tu+1.6*away**1.4,0)); on=Vector((x,2.98,.852)); hold_=root+fw*.36+Vector((0,0,1.10)); lift=tr(u,(t0+.26,0),(t0+.66,1)); p=on.lerp(hold_,lift); e.location=p; e.rotation_euler=(0,0,rz*lift); rt=Vector((math.cos(rz*lift),math.sin(rz*lift),0)); reach=tr(u,(t0-.1,0),(t0+.24,1)); rest=[root+fw*.30+Vector((d*.24,0,1.02)) for d in(1,-1)]
                for h,d,re_ in zip(gr[n],(1,-1),rest): h.location=re_.lerp(p+rt*d*.235+Vector((0,0,.06)),reach); h.keyframe_insert("location",frame=f)
                a.hold("l",f,1); a.hold("r",f,1); vis=True
            else:
                x=-2.6+.62*(n-4)%5.4; x=-2.7+((n-4)%7)*.9+.15*math.sin(ph_); y=5.0+((n-4)//7)*.95; w=math.sin(t*2.1+ph_); y-=.45*tr(u,(0,0),(1.6,1))+.05*math.sin(t*5+ph_*2); x+=.05*math.sin(t*3.3+ph_)
                for h,d,q_ in zip(gr[n],(1,-1),(0,2.2)): z_=math.sin(t*4.2+ph_+q_); h.location=(x+d*.17,y-.40-.12*z_,1.22+.14*math.sin(ph_*3)+.10*z_); h.keyframe_insert('location',frame=f)
                a.hold('l',f,1); a.hold('r',f,1 if n%3 else 0)
                a.pose(f,x,y,6*math.sin(ph_),sway=.03*w,feet=((.08,0,0),(-.06,0,0)),bend=(5,5,3),neck=0,head=(2,16*math.sin(t*1.4+ph_),0),armL=(46,16+12*w,-46-12*w,46),armR=(46,12-10*w,-40,46)); vis=False
        else:         # and run
            u=t-CUT[3]; lx,y0=lane[n]; v=3.75+.35*math.sin(ph_*3); y=y0-v*u; k=min(1,max(.25,(15-y)/7)); x=lx*k; x+=math.copysign(1,lx)*max(0,1.15-abs(lx))*max(0,min(1,(6-y)/5))
            a.run(f,u,x,y,0+2*lx*(1-k),speed=v,phase=ph_%1,armL=lambda w:(48,30+3*w,-82,74),armR=(lambda w:(48,30-3*w,-82,74)) if n%3 else (lambda w:(46,-36*w-2,-76,40)),look=14*math.sin(t*1.6+ph_),lean=1.15)
            c=(u/.62+ph_%1); bob=.045*math.cos(4*math.pi*(c-.17)); e.location=(x+(0 if n%3 else -.07),y-.31,1.04+bob); e.rotation_euler=(.12*math.sin(u*20+n),0,.05); vis=True
            for h,d in zip(gr[n],(1,-1)): h.location=e.location+Vector((d*.215,-.02,.0)); h.keyframe_insert('location',frame=f)
            a.hold('l',f,1); a.hold('r',f,1 if n%3 else 0)
        e.keyframe_insert("location",frame=f); e.keyframe_insert("rotation_euler",frame=f)
        if f==1 or s!=shot(f-1):
            for z in [e]+list(e.children): z.hide_render=not vis; z.keyframe_insert("hide_render",frame=f)
lm=loosemesh()
for i in range(120):
    n=rr.randrange(len(lane)); lx,y0=lane[n]; t0=CUT[3]+rr.uniform(-.5,2.9); y=y0-3.75*(t0-CUT[3]); flutter(lm,t0,(lx+rr.gauss(0,.2),y-.3,1.2),(rr.gauss(0,.5),rr.uniform(-1.6,.4),rr.uniform(.2,1.3)),0,rr) if y>-4 else None
for i in range(26): flutter(lm,CUT[2]+rr.uniform(.2,2),(rr.uniform(-1.6,1.6),3.0,1.0),(rr.gauss(0,.6),rr.gauss(-.3,.5),rr.uniform(.6,1.7)),0,rr)
sunny(212,27,3.8); haze((9.5,18),(.05,.20))
fill((-2.2,-.6,2.6),(0,3.6,1.1),85,1.5,spans=(2,)); fill((-1.5,-5.5,3.2),(0,4,1.2),190,2.4,spans=(3,)); fill((1.5,8.0,6.2),(0,14,6.6),70,1.5,(1,.9,.78),(0,))
camera([(44,4,(1.55,6.0,5.0),(.52,14,7.0),(1.15,7.0,5.3),(.52,14,7.05)),
 (27,4,(-.7,1.1,1.72),(.75,13,5.6),(-.35,2.0,1.80),(1.05,13,6.3)),
 (34,2.4,(-1.75,.55,1.52),(.05,3.55,1.06),(-1.15,.75,1.42),(.15,3.6,1.12)),
 (41,2.8,(.10,-2.4,1.0),(0,6.5,1.42),(0,-4.9,1.1),(0,3.8,1.45),.012)])
save([a.r for a,_,_ in A]+st+[x for e in gr for x in e])
