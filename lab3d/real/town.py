"""10KF 11, 32.95 to 40.95 s: money in the stove, a million for everyone, ten loaves, the press."""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/base.py").read()); exec(open("/home/user/real/crew.py").read()); exec(open("/home/user/real/room.py").read())
VARY=1; cuts([0,2.0,4.10,6.45]); rr=random.Random(17); IR=MAT["iron"]
# ---------- 0: the stove (x 0) ----------
back(0,1.2,"pl4",(),floor="wood",h=3); G=Mesh()
G.box("iron",-.36,.36,.10,.72,.30,.36); G.box("iron",-.36,.36,.10,.72,.98,1.04); G.box("iron",-.34,-.24,.12,.70,.36,.98); G.box("iron",.24,.34,.12,.70,.36,.98); G.box("iron",-.24,.24,.62,.70,.36,.98); G.box("iron",-.24,.24,.12,.16,.36,.44); G.box("iron",-.24,.24,.12,.16,.90,.98); G.box("iron",-.40,.40,.06,.74,1.04,1.08)
for a in(-.30,.26): G.box("iron",a,a+.05,.14,.19,0,.30); G.box("iron",a,a+.05,.62,.67,0,.30)
G.box("iron",-.62,-.27,.06,.10,.40,.94); G.box("brass",-.60,-.55,.03,.06,.62,.72); G.done(.010); rod(IR,(0,.45,1.05),(0,.45,3.0),.075); lathe("ring",[(.075,1.10),(.10,1.10),(.10,1.16),(.075,1.16)],IR,32,(0,.45,0))
coal=pm("coal",(.02,.015,.012),.95,Emission_Color=(1,.22,.03,1),Emission_Strength=0); n_=coal.node_tree; no=n_.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=26; r_=n_.nodes.new("ShaderNodeMapRange"); r_.inputs["From Min"].default_value=.52; r_.inputs["From Max"].default_value=.68; r_.inputs["To Max"].default_value=9; tc=n_.nodes.new("ShaderNodeTexCoord"); n_.links.new(tc.outputs["Object"],no.inputs[0]); n_.links.new(no.outputs[0],r_.inputs[0]); n_.links.new(r_.outputs[0],n_.nodes["Principled BSDF"].inputs["Emission Strength"])
for i in range(60):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=rr.uniform(.022,.042),location=(rr.uniform(-.22,.22),rr.uniform(.20,.58),.38+rr.uniform(0,.05))); o=bpy.context.object; o.data.materials.append(coal); o.scale=(1,rr.uniform(.7,1.2),rr.uniform(.6,1)); [setattr(v,"co",v.co*(1+rr.uniform(-.18,.18))) for v in o.data.vertices]
burnt=pm("burnt",(.05,.035,.025),1)
sb=[]
for i in range(16): o=bpy.data.objects.new("sb",bme); C.objects.link(o); o.location=(rr.uniform(-.15,.15),rr.uniform(.24,.50),.445+.034*(i//5)); o.rotation_euler=(rr.gauss(0,.12),rr.gauss(0,.12),rr.uniform(0,3)); sb.append(o)
fly=empty("throw")
for i in range(3): o=bpy.data.objects.new("tb",bme); C.objects.link(o); o.parent=fly; o.location=(.01*i,0,.036*i); o.rotation_euler=(0,0,.12*i)
flame=puffmat("flame",(1,.13,.006),.55,2.3); flame2=puffmat("flame2",(1,.30,.03),.60,3.8)
for k in range(13):
    x,y=rr.uniform(-.17,.17),rr.uniform(.22,.52); h_=1-.5*abs(x)/.17
    puffs("fl%d"%k,flame,8,(x,y,.50),(rr.uniform(-.07,.07)-x*.5,0,.78*h_),.55,.062,.016,-9,2.1,20+k,.012,(.62,2.3)); puffs("fk%d"%k,flame2,6,(x,y,.47),(0,-.02,.55*h_),.42,.045,.010,-9,2.1,50+k,.010,(.6,2.1))
fire=[]
for loc,e in(((0,.36,.62),16),((0,-.05,.62),7)): l=bpy.data.lights.new("fire","POINT"); l.color=(1,.38,.09); l.shadow_soft_size=.10; o=bpy.data.objects.new("fire",l); o.location=loc; C.objects.link(o); fire.append((l,e))
# ---------- 1: the crowd in front of a brick wall, outdoors (x 60) ----------
OX=60; G=Mesh(); G.box("pl3",OX-9,OX+9,6.0,6.4,0,8); G.box("stone",OX-9,OX+9,5.9,6.0,0,.7); G.box("stone",OX-9,OX+9,5.85,6.0,4.0,4.3)
for x in(-6.6,-3.4,-1.0,1.6,4.2,6.8):
    if x!=1.6: G.box("stone",OX+x-.75,OX+x+.75,5.93,6.0,1.1,3.5); G.box("glass",OX+x-.6,OX+x+.6,5.90,5.94,1.25,3.35); [G.box("frame",OX+x+q-.03,OX+x+q+.03,5.86,5.92,1.25,3.35) for q in(-.6,0,.6)]; G.box("frame",OX+x-.6,OX+x+.6,5.86,5.92,2.55,2.61)
    G.box("stone",OX+x-.75,OX+x+.75,5.93,6.0,4.9,7.2); G.box("glass",OX+x-.6,OX+x+.6,5.90,5.94,5.05,7.05)
G.box("dgreen",OX+.7,OX+2.5,5.90,6.0,0,3.4); G.box("warm",OX+.9,OX+2.3,5.88,5.92,1.0,3.2); G.done(.01)
bpy.ops.mesh.primitive_plane_add(size=22,location=(OX,0,0)); bpy.context.object.data.materials.append(MAT["cob"])
# ---------- 2: bakery (x 30): the baker faces us ----------
BX=30; back(BX,2.6,"curtain",(),floor="slab"); G=Mesh()
for i in range(18):      # tiles
    for j in range(7): G.box("china",BX-3.55+.395*i,BX-3.17+.395*i,2.585,2.60,.20+.21*j,.40+.21*j)
for z in(1.72,2.12,2.52): G.box("darkw",BX-1.6,BX+1.6,2.28,2.6,z,z+.035)
for x in(-1.6,-.02,1.56): G.box("darkw",BX+x,BX+x+.04,2.28,2.6,1.66,2.9)
G.box("darkw",BX-1.66,BX+1.66,2.25,2.6,2.9,2.96); G.done(.006); H1=counter(BX,.0,3.4,.98,"marble"); pendant(BX-.95,.7,2.30,3.4,30); pendant(BX+.95,.7,2.30,3.4,30)
LV=[loaf((BX-.66+.44*i,-.05+rr.gauss(0,.01),H1),rr.gauss(0,.08)) for i in range(4)]+[loaf((BX-.44+.44*i,.02,H1+.098),rr.gauss(0,.08)) for i in range(3)]+[loaf((BX-.22+.44*i,-.02,H1+.196),rr.gauss(0,.08)) for i in range(2)]+[loaf((BX,.0,H1+.294),.05)]
lathe("basket",[(0,0),(.16,0),(.21,.15),(.20,.15),(.15,.015),(0,.015)],MAT["cartw"],28,(BX-1.05,2.44,1.755)); lathe("basket",[(0,0),(.16,0),(.21,.15),(.20,.15),(.15,.015),(0,.015)],MAT["cartw"],28,(BX+.75,2.44,2.155))
# ---------- 3: the printing press (x 90) ----------
PX=90; back(PX,4.5,"pl3",((-3.0,1.6),(1.6,1.6)),floor="slab",h=4); steel=pm("steel",(.32,.32,.33),.30,Metallic=1.0); G=Mesh()
for s in(-1,1): x=PX+s*1.0; G.box("iron",x-.06,x+.06,.1,2.1,0,1.75); G.box("iron",x-.08,x+.08,.0,2.2,0,.14); G.box("brass",x-.07,x+.07,.6,1.0,1.30,1.36)
G.box("iron",PX-1,PX+1,1.95,2.05,.3,.45); G.box("iron",PX-1,PX+1,.12,.2,.25,.4); G.box("cartw",PX-.85,PX+.85,-1.15,-.25,.40,.46); G.box("iron",PX-.8,PX-.72,-1.1,-1.02,0,.40); G.box("iron",PX+.72,PX+.8,-1.1,-1.02,0,.40); G.done(.012)
im=Image.new("RGB",(2048,2240)); nt=Image.open("/tmp/real/note.png").convert("RGB"); [im.paste(nt,(1024*i,560*j)) for i in range(2) for j in range(4)]; im=im.resize((1400,1530)); im2=Image.new("RGB",(4200,1530)); [im2.paste(im,(1400*i,0)) for i in range(3)]; im2.save("/tmp/real/sheet.png"); shm=pic("/tmp/real/sheet.png","shm")
rolls=[]
def roll(y,z,r,m,sp,tx=False):
    e=empty("roll",(PX,y,z)); n=72; v=[(sx*.93,r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for sx in(-1,1) for i in range(n)]; f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]; me=bpy.data.meshes.new("roll"); me.from_pydata(v,[],f); me.materials.append(m); me.materials.append(steel); uv=me.uv_layers.new()
    for p in me.polygons:
        if p.index>=n: p.material_index=1; continue
        p.use_smooth=True
        for l_,(a,b) in zip(p.loop_indices,((0,p.index/n),(0,(p.index+1)/n),(1,(p.index+1)/n),(1,p.index/n))): uv.data[l_].uv=(a,b*max(1,round(2*math.pi*r/.68)))
    o=bpy.data.objects.new("roll",me); C.objects.link(o); o.parent=e; md=o.modifiers.new("e","EDGE_SPLIT"); md.split_angle=.6; g=lathe("gear",[(0,-.03),(r*.96,-.03),(r*.96,.03),(0,.03)],MAT["iron"],64,(1.12,0,0),e); g.rotation_euler=(0,math.pi/2,0)
    for i in range(int(r*90)): a=2*math.pi*i/int(r*90); b=bpy.data.objects.new("t",cube); C.objects.link(b); b.parent=e; b.location=(1.12,r*math.cos(a),r*math.sin(a)); b.rotation_euler=(a,0,0); b.scale=(.055,.035,.03)
    for i in range(6): a=2*math.pi*i/6; b=bpy.data.objects.new("sp",cube); C.objects.link(b); b.parent=e; b.location=(1.155,r*.5*math.cos(a),r*.5*math.sin(a)); b.rotation_euler=(a,0,0); b.scale=(.02,r*.75,.04)
    rolls.append((e,sp/r)); return e
cube=bpy.data.meshes.new("cube"); cube.from_pydata([(a,b,c) for a in(-.5,.5) for b in(-.5,.5) for c in(-.5,.5)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); cube.materials.append(brass)
V_=3.2; roll(.62,1.02,.34,shm,V_); roll(1.34,1.10,.38,shm,-V_); roll(.95,1.66,.20,steel,-V_); roll(.42,1.50,.12,steel,-V_)
# big sheets of notes shoot out and land on the pile
pile=[]; HP=.47
for i in range(26): o=sheet("ps",1.45,.72,shm,.005,8); o.location=(PX+rr.gauss(0,.02),-.70+rr.gauss(0,.015),HP+.008*i); o.rotation_euler=(0,0,rr.gauss(0,.03)); pile.append(o)
ps0=[]
for i in range(16):
    o=sheet("fs",1.45,.72,shm,.02,12); t0=CUT[3]-.75+.17*i; ps0.append(o); z1=HP+.21+.008*i; r3=rr.gauss(0,.03); jx=rr.gauss(0,.02)
    for f in range(max(1,F(CUT[3])-1),N+1):
        k=((f-1)/FPS-t0)/.48; o.hide_render=k<0; o.keyframe_insert("hide_render",frame=f); k=max(0,min(1,k)); e=k*k*(3-2*k)*.35+k*.65; o.location=(PX+jx*k,.22-.92*e,.98+.16*math.sin(math.pi*k)*(1-k)-(.98-z1)*k**2.2); o.rotation_euler=(math.radians(26*(1-k)-14*math.sin(math.pi*k)),0,r3*k); o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
# ---------- people ----------
U=crew(6,["worker","jacket","worker0","suit","old","worker"]); lad=person("LAD","lady",(.46,.34,.30),"young_caucasian_male2","short04",dict(mouth_open=.3,mouth_corner_puller=.8),gender=0,age=.55,weight=.45,muscle=.4,height=.48); lad2=person("LAD2","dress",(.34,.40,.46),"toigo_light_skin_male_ginger","short04",dict(mouth_open=.25,mouth_corner_puller=.9),gender=0,age=.5,weight=.42,muscle=.4,height=.46)
cot=pm("cotton",(.72,.70,.64),.9); cot.use_fake_user=True
bak=person("BAK","baker",(.92,.90,.85),"middleage_caucasian_male","short04",dict(eyebrows_left_inner_up=.8,eyebrows_right_inner_up=.8,mouth_open=.15,mouth_corner_depressor=.4),age=.6,weight=.68,muscle=.55,height=.55)
hnd=person("HND","shirt0",(.42,.40,.36),"middleage_caucasian_male","short02",dict(),age=.6,weight=.5,height=.5)
A=[]; ids=[]; ALL=U+[lad,lad2]
for (b,r) in ALL: A.append(Actor(r,0))
for k in range(12): b,r=ALL[(k*3+1)%8]; q=twin(b,r,"TT%d"%k,rr.uniform(.97,1.04)); A.append(Actor(q,0))
gr=[]; st=[]
for i,a in enumerate(A):
    e=[empty("h%d%s"%(i,s)) for s in "lr"]; a.grip("l",e[0]); a.grip("r",e[1]); a.fist("l",42); a.fist("r",42); gr.append(e); st.append(stack(2 if i%3 else 4,"S%d"%i,r=rr))
pos=[(-.95,.2),(.10,-.15),(1.0,.25),(-.45,1.05),(.62,1.0),(1.62,1.15),(-1.55,1.1),(-.02,1.85),(1.15,1.95),(-1.05,2.0),(.55,2.75),(-.55,2.85),(-1.7,2.7),(1.75,2.7),(-.05,3.6),(1.2,3.6),(-1.2,3.6),(.6,4.4),(-.6,4.4),(1.8,4.2)]; order=[6,1,0,3,7,2,4,5]+list(range(8,20))
Bk=Actor(bak[1],0); Hd=Actor(hnd[1],0); T={k:empty("T"+k) for k in("bl","br","hl","hr")}
Bk.grip("l",T["bl"]); Bk.grip("r",T["br"]); Hd.grip("l",T["hl"]); Hd.grip("r",T["hr"]); [x.fist(s_,g) for x,g in((Bk,8),(Hd,40)) for s_ in "lr"]
for f in range(1,N+1):
    t=(f-1)/FPS; s=shot(f); u=t-CUT[s]
    # stove: a hand throws bundles in
    k=tr(u,(.25,0),(.72,1)) if s==0 else 0; rel=tr(u,(.62,0),(.86,1)) if s==0 else 0; p=Vector((.30,-.62,.62)).lerp(Vector((.05,.02,.60)),k); hnd_=p+Vector((.11,-.10,.03)); 
    if s==0 and u>.72: b_=tr(u,(.80,0),(1.35,1)); hnd_=hnd_.lerp(Vector((.42,-.70,.55)),b_)
    at(T["hr"],f,hnd_); at(T["hl"],f,(.75,-.75,.45)); Hd.pose(f,.42,-.98,180+20,z=0,drop=.42,feet=((.26,0,0),(-.14,.02,42)),bend=(12,10,8),head=(10,0,0),armL=(42,30,-70,30),armR=(42,30,-70,30)); Hd.hold("l",f,1); Hd.hold("r",f,1)
    at(fly,f,p if rel==0 else p.lerp(Vector((.03,.36,.58)),rel)+Vector((0,0,.05*math.sin(math.pi*rel))),(-14*k+30*rel,0,20-50*rel))
    for l,e in fire: l.energy=e*(1+.22*math.sin(t*23)+.16*math.sin(t*37+1)+.3*tr(t,(.85,0),(1.0,1),(1.5,.3))); l.keyframe_insert("energy",frame=f)
    # crowd: outside (shot 1) they jump and wave; in the bakery (shot 2) only the first ones, from behind
    for n,a in enumerate(A):
        i=order[n]; ph_=n*1.9
        if s==2:
            x,y,fc=(BX+(-.80,.84,-1.45,1.5,-1.0,1.05,-1.9,1.9)[n],(-.95,-.90,-.85,-.95,-1.6,-1.6,-1.5,-1.5)[n],180) if n<8 else (OX+30,30+n,0)
            w=math.sin(t*5.0+ph_); a.pose(f,x,y,fc+8*math.sin(t*1.5+ph_),z=0,drop=.05+.02*w,feet=((.06,0,0),(-.06,0,0)),bend=(5,5,4),head=(-2,8*w,0),armL=(42,30,-70,30),armR=(42,60,-60,30)); sd_=1 if x<BX else -1; e=Vector((x+.12*sd_+.03*w,y+.40,1.56+.09*w+.05*math.sin(ph_)))
            gr[n][1].location=e+Vector((0,-.09,-.03)); gr[n][0].location=(x-.22,y+.32,1.12); st[n].location=e; st[n].rotation_euler=(.35,0,.25*w)
        else:
            x,y=pos[i]; x+=OX; w=math.sin(t*6.2+ph_); j=max(0,math.sin(t*6.2+ph_+.6))**1.5*(.09 if n%2 else .04); a.pose(f,x,y,8*math.sin(t*1.7+ph_)-x%1*0,z=j,drop=.06-.5*j,feet=((.05,0,14*min(1,j*14)),(-.05,0,14*min(1,j*14))),bend=(-2,-2,-2),neck=-4,head=(-6,12*math.sin(t*1.9+ph_),4*w),armL=(42,60,-60,30),armR=(42,60,-60,30))
            two=n%3==0; k=a.r.scale[0]; e=Vector((x-(0 if two else .22)+.05*w,y-.22,1.98*k+j+.07*w)); gr[n][1].location=e+(Vector((-.20,.0,-.02)) if two else Vector((-.02,.02,-.06))); gr[n][0].location=e+Vector((.20,0,-.02)) if two else Vector((x+.30,y-.30,1.22+.08*w+j)); st[n].location=e; st[n].rotation_euler=(.5,.12*w,.1*w)
        for q in gr[n]: q.keyframe_insert("location",frame=f)
        st[n].keyframe_insert("location",frame=f); st[n].keyframe_insert("rotation_euler",frame=f); a.hold("l",f,1); a.hold("r",f,1)
    # the baker spreads his hands over the ten loaves and shrugs
    k=tr(u,(.35,0),(.9,1)) if s==2 else 0; w=.010*math.sin(t*7); at(T["bl"],f,Vector((BX+.55,.34,1.10)).lerp(Vector((BX+.52,.30,1.36+w)),k)); at(T["br"],f,Vector((BX-.55,.34,1.10)).lerp(Vector((BX-.52,.30,1.36-w)),k)); Bk.pose(f,BX,.66,0,z=0,bend=(5-3*k,5,4),neck=2,head=(tr(u,(0,16),(.5,14),(.95,-2)) if s==2 else 0,tr(u,(.9,0),(1.3,14),(1.8,-12)) if s==2 else 0,7*k),armL=(42,30,-80,-10),armR=(42,30,-80,-10)); Bk.hold("l",f,1); Bk.hold("r",f,1)
    for e,sp in rolls: e.rotation_euler=(sp*t,0,0); e.keyframe_insert("rotation_euler",frame=f)
only(hnd[1],(0,)); only(fly,(0,)); only(bak[1],(2,))
for o in bak[1].children_recursive:
    if "shirt" in o.name.lower(): o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(cot)

for a in A[8:]: only(a.r,(1,))
for e in st[8:]: only(e,(1,))
lm=loosemesh()
for i in range(46): flutter(lm,CUT[1]+rr.uniform(-.8,1.9),(OX+rr.uniform(-1.6,1.6),rr.uniform(-.6,3),rr.uniform(2.2,3.3)),(rr.gauss(0,.4),rr.gauss(0,.3),rr.uniform(0,.8)),0,rr)
sunny(222,30,3.8,sky=.7); only(bpy.data.objects["sun"],(1,))
fill((-1.2,-1.6,1.9),(0,.2,.7),16,1.2,(.62,.74,1),(0,)); fill((OX-1.2,-3.6,2.9),(OX,1.0,1.5),120,2.0,(1,.90,.76),(1,)); fill((BX-1.7,-1.5,2.8),(BX,.4,1.2),110,1.4,(1,.90,.76),(2,)); fill((BX+1.9,1.4,2.8),(BX,.6,1.4),60,1.0,(1,.72,.45),(2,)); fill((PX-2.2,-1.8,3.0),(PX,.6,.9),260,1.6,(1,.88,.70),(3,)); fill((PX+2.4,2.6,2.8),(PX,.8,1.2),160,1.2,(1,.66,.38),(3,))
camera([(44,2.6,(-.34,-1.45,.98),(.0,.30,.66),(-.16,-1.00,.86),(.0,.34,.64)),
 (34,2.8,(OX-.55,-3.3,1.42),(OX+.05,1.0,1.55),(OX-.15,-2.7,1.34),(OX+.05,1.0,1.60)),
 (41,3.2,(BX-.30,-4.0,1.80),(BX+.02,.1,1.20),(BX-.03,-3.45,1.72),(BX+.02,.1,1.18)),
 (29,3.0,(PX-1.15,-2.65,1.66),(PX-.05,.05,.86),(PX-.70,-2.0,1.45),(PX+.0,.1,.90),.010)],.005)
save([a.r for a in A]+[Bk.r,Hd.r,fly]+st+[q for e in gr for q in e]+list(T.values()))
