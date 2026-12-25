"""10KF 11, 16.80 to 26.20 s: the student, two coffees and the bill."""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/base.py").read()); exec(open("/home/user/real/crew.py").read()); exec(open("/home/user/real/room.py").read())
VARY=0; cuts([0,2.35,4.45,6.0,7.2]); rr=random.Random(4); G=Mesh()
# ---------- the room: back wall y 4.2, bar on the right, big windows on the left ----------
G.box("parq",-4,4,-4,4.3,-.05,0); G.box("paperw",-4,4,4.2,4.3,0,3.6); G.box("paperw",4,4.1,-4,4.3,0,3.6); G.box("curtain",-4,4,-1.0,4.3,3.55,3.65)
for i in range(16): x=-4+.5*i; G.box("darkw",x+.02,x+.48,4.15,4.2,.12,1.15)
G.box("darkw",-4,4,4.13,4.2,1.15,1.24); G.box("darkw",-4,4,4.14,4.2,0,.14); G.box("darkw",-4,4,4.10,4.2,3.35,3.55)
for x0,x1 in((-3.4,-2.1),(-1.75,-.45)):      # mirrors
    G.box("mirror",x0,x1,4.17,4.19,1.45,2.95); G.box("brass",x0-.06,x1+.06,4.15,4.18,2.95,3.02); G.box("brass",x0-.06,x1+.06,4.15,4.18,1.38,1.45); G.box("brass",x0-.06,x0,4.15,4.18,1.45,2.95); G.box("brass",x1,x1+.06,4.15,4.18,1.45,2.95)
for y0 in(-2.6,-.4,1.8):      # windows on the left, day outside
    G.box("day",-4.2,-4.15,y0,y0+1.7,.7,3.2)
    for q in(0,.85,1.65): G.box("darkw",-4.1,-4.0,y0+q,y0+q+.06,.7,3.2)
    for z in(.7,2.4,3.14): G.box("darkw",-4.1,-4.0,y0,y0+1.7,z,z+.06)
for a,b in((-4,-2.6),(-.9,-.4),(1.3,1.8),(3.5,4.3)): G.box("paperw",-4.1,-4,a,b,0,3.6)
G.box("darkw",-4.1,-4,-4,4.3,0,.7); G.box("paperw",-4.1,-4,-4,4.3,3.2,3.6)
G.box("darkw",.9,3.9,2.75,3.25,0,1.02); G.box("marble",.82,3.95,2.68,3.32,1.02,1.07)
for x in(1.1,1.8,2.5,3.2): G.box("darkw",x,x+.55,2.72,2.75,.18,.88)
for z in(1.45,1.85,2.25): G.box("darkw",.95,3.9,3.92,4.18,z,z+.03)
for x in(.93,3.9): G.box("darkw",x-.03,x+.03,3.92,4.18,1.2,2.75)
G.done(.008)
for z in(1.48,1.88,2.28):
    x=1.08
    while x<3.75: bottle(x,4.03+rr.gauss(0,.015),z,rr.uniform(.030,.042),rr.uniform(.22,.31),rr.choice([(.03,.09,.04),(.16,.06,.02),(.30,.24,.14),(.05,.03,.02)])); x+=rr.uniform(.095,.17)
for x,y in((-1.6,2.4),(.4,2.1),(2.4,2.2),(-2.9,.6)): pendant(x,y,2.45,3.55,32)
rtable(0,0); chair(0,.62)
for x,y in((-.25,2.0),(-2.9,.9),(1.75,1.35)): rtable(x,y); [cup("bg")[0].__setattr__("location",(x+d,y-.05,.74)) for d in(-.17,.16)]
P={}
P["stu"]=person("STU","suit2",(.40,.44,.36),"young_caucasian_male","short04",dict(mouth_corner_puller=.75,eyebrows_left_up=.25,eyebrows_right_up=.25),age=.42,weight=.42,muscle=.5,height=.5)
P["stu2"]=person("STUB","suit2",(.40,.44,.36),"young_caucasian_male","short04",dict(mouth_open=.55,eye_left_opened_up=.9,eye_right_opened_up=.9,eyebrows_left_up=.8,eyebrows_right_up=.8),age=.42,weight=.42,muscle=.5,height=.5)
P["wai"]=person("WAI","waiter",(.34,.33,.33),"middleage_caucasian_male","short02",dict(eyebrows_left_up=.55,eyebrows_right_up=.55,mouth_corner_puller=.25),age=.66,weight=.55,muscle=.5,height=.56)
P["g1"]=person("G1","lady",(.42,.30,.30),"young_caucasian_male2","short04",dict(mouth_corner_puller=.5),gender=0,age=.55,weight=.45,muscle=.4,height=.48)
P["g2"]=person("G2","clerk",(.40,.38,.34),"old_caucasian_male","short03",dict(mouth_open=.2),age=.78,weight=.62,muscle=.45,height=.5)
for r_ in("stu","stu2"):      # no hat indoors
    for o in list(P[r_][1].children_recursive):
        if "fedora" in o.name: bpy.data.objects.remove(o,do_unlink=True)
A={k:Actor(r,0) for k,(b,r) in P.items()}; T={}
for k in("stu","stu2","wai"):
    for s_ in "lr": T[k+s_]=empty("T"+k+s_); A[k].grip(s_,T[k+s_])
q1=twin(*P["g1"],"G1b"); q2=twin(*P["g2"],"G2b"); BG=[(A["g1"],.38,2.05,-80),(A["g2"],-.88,1.98,78),(Actor(q2,0),1.75,1.95,-25),(Actor(q1,0),2.33,1.35,-80)]
for a,x,y,fc in BG: chair(x,y,fc); a.fist("l",24); a.fist("r",24)
c1,c1c=cup("c1"); c2,c2c=cup("c2")
bill=empty("bill"); B=Mesh(); im=Image.new("RGB",(700,980),(214,200,160)); d=ImageDraw.Draw(im); fo=lambda s,b="-Bold":ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif%s.ttf"%b,s); K_=(52,42,34)
d.text((350,120),"RECHNUNG",font=fo(74),fill=K_,anchor="mm"); d.line([(70,190),(630,190)],fill=K_,width=5); d.text((70,300),"2 x Kaffee",font=fo(60,""),fill=K_,anchor="lm"); d.line([(70,560),(630,560)],fill=K_,width=4); d.text((350,680),"14 000",font=fo(168),fill=(150,34,24),anchor="mm"); d.text((350,840),"MARK",font=fo(84),fill=K_,anchor="mm"); im.save("/tmp/real/bill.png")
bi=bpy.data.images.load("/tmp/real/bill.png"); bm_=bpy.data.materials.new("billm"); bm_.use_nodes=True; n_=bm_.node_tree; tx=n_.nodes.new("ShaderNodeTexImage"); tx.image=bi; n_.links.new(tx.outputs[0],n_.nodes["Principled BSDF"].inputs["Base Color"]); n_.nodes["Principled BSDF"].inputs["Roughness"].default_value=.9
g=8; me=bpy.data.meshes.new("bill"); me.from_pydata([(-.05+.1*i/g,-.07+.14*j/g,.006*math.sin(3.1*i/g)+.004*(j/g)**2) for j in range(g+1) for i in range(g+1)],[],[(j*(g+1)+i,j*(g+1)+i+1,(j+1)*(g+1)+i+1,(j+1)*(g+1)+i) for j in range(g) for i in range(g)]); uv=me.uv_layers.new(); me.materials.append(bm_)
for p in me.polygons:
    p.use_smooth=True
    for l_ in p.loop_indices: q=me.vertices[me.loops[l_].vertex_index].co; uv.data[l_].uv=((q.x+.05)/.1,(q.y+.07)/.14)
bo=bpy.data.objects.new("billo",me); C.objects.link(bo); bo.parent=bill
steam=puffmat("steam",(.95,.93,.90),.16,.12); TB=.742
for k in A: 
    for s_ in "lr": A[k].fist(s_,34 if k!="wai" else 26)
WX,WY=.80,.30
for f in range(1,N+1):
    t=(f-1)/FPS; s=shot(f); u=t-CUT[s]; br=.6*math.sin(t*1.7)
    for i,(a,x,y,fc) in enumerate(BG): sit(a,f,x,y,fc,lean=6+br,head=(4+4*math.sin(t*1.1+i),10*math.sin(t*.9+i*2),0),armL=(46,24+3*math.sin(t+i),-62,46),armR=(46,22-5*math.sin(t*1.3+i),-66,46))
    # ---- student
    stu=A["stu"]; sh=A["stu2"]; L=Vector((.20,.24,TB+.05)); R=Vector((-.20,.24,TB+.05)); cl=Vector((.05,.06,TB)); cr=Vector((0,0,0))
    if s==0:
        look=tr(u,(0,26),(.7,14),(1.2,0)); sit(stu,f,0,.62,0,lean=6+br+3*tr(u,(1.3,0),(2,1)),head=(tr(u,(0,-8),(1.1,14)),look,3*math.sin(t*1.2)))
        k=tr(u,(1.35,0),(1.95,1)); R=R.lerp(Vector((-.10,.15,TB+.075)),k)
    elif s==1:
        k=tr(u,(0,1),(.55,1),(1.05,0)); up=tr(u,(1.0,0),(1.35,1)); mouth=Vector((.01,.335,1.035)); cc=cl.lerp(mouth,k); cr=Vector((-34*tr(u,(0,.6),(.3,1),(.6,.2),(.9,0)),0,0)); at(c1c,f,cc-cl+Vector((0,0,.006)),cr); R=cc+Vector((-.105,.035,-.055)); L=L.lerp(Vector((.30,.34,1.24+.02*math.sin(t*9)*up)),up)
        sit(stu,f,0,.62,0,lean=5+br,head=(-6*k+tr(u,(1,0),(1.3,-6)),tr(u,(1.0,0),(1.35,24)),0))
    else: sit(stu,f,0,.62,0)
    if s!=1: at(c1c,f,(0,0,.006),(0,0,0))
    if s==3:
        k=tr(u,(.02,0),(.30,1)); L=Vector((.20,.26,TB+.05)).lerp(Vector((.155,.47,1.24)),k); R=Vector((-.20,.26,TB+.05)).lerp(Vector((-.155,.47,1.24)),k); sit(sh,f,0,.62,0,lean=3-5*k,head=(20*(1-k)-4*k,5*math.sin(t*7)*(1-k),0))
    else:
        k=tr(u,(.9,0),(1.6,1)); sit(sh,f,0,.62,0,lean=3+4*k,head=(-12*(1-k)+8*k,30*(1-k)+4*k,5*k),twist=8*(1-k)); 
        if s>1: L=Vector((.20,.24,TB+.05)); R=Vector((-.20,.24,TB+.05)).lerp(Vector((-.10,.40,1.10)),k)
    for a in("stu","stu2"):
        at(T[a+"l"],f,L); at(T[a+"r"],f,R); A[a].hold("l",f,1); A[a].hold("r",f,1)
    # ---- waiter
    w=A["wai"]; cup1=Vector((.06,.06,TB))
    if s==0:
        k=tr(u,(.15,0),(1.0,1)); b=tr(u,(1.15,0),(1.8,1)); lean=3+17*k*(1-b); p=Vector((.24,.20,1.10)).lerp(cl,k); at(c1,f,p); at(T["wair"],f,(p+Vector((.165,.05,.03))).lerp(Vector((.44,.10,1.02)),b)); at(T["wail"],f,(.62,.72,1.02)); w.pose(f,.63,.44,-68,z=0,feet=((.06,0,0),(-.05,0,0)),bend=(lean,lean,lean*.7),neck=2,head=(12*(1-b),-6,0),armL=(40,30,-70,30),armR=(40,30,-70,30))
    elif s==2:
        k=tr(u,(0,0),(.40,1)); b=tr(u,(.55,0),(.95,1)); p=Vector((.20,.0,TB+.16)).lerp(Vector((-.035,-.13,TB+.004)),k); at(bill,f,p,(0,0,-6+20*(1-k))); at(T["wair"],f,(p+Vector((.21,.05,.05))).lerp(Vector((.66,.2,1.02)),b)); at(T["wail"],f,(.92,.0,1.02)); w.pose(f,WX,WY-.1,-70,z=0,bend=(15,15,10),neck=2,head=(14,0,0),armL=(40,30,-70,30),armR=(40,30,-70,30))
    elif s==4:
        k=tr(u,(.20,0),(.55,1),(1.5,1),(1.9,.35)); q=.012*math.sin(u*8); at(T["wair"],f,Vector((.70,.0,1.02)).lerp(Vector((.38,-.02,1.17+q)),k)); at(T["wail"],f,Vector((.92,.0,1.02)).lerp(Vector((1.02,-.24,1.17-q)),k)); w.pose(f,WX,WY,-48,z=0,feet=((.06,0,0),(-.05,0,0)),bend=(5+4*k,5,4),neck=2,head=(10,-8,9*k),armL=(40,30,-80,-10),armR=(40,30,-80,-10))
    else: w.pose(f,WX+.05,WY+.1,-50,z=0,armL=(40,30,-70,30),armR=(40,30,-70,30)); at(T["wair"],f,(.62,.02,1.02)); at(T["wail"],f,(.95,.0,1.02))
    w.hold("l",f,1); w.hold("r",f,1)
    if s!=0: at(c1,f,cl)
    at(c2,f,(-.17,.03,TB))
    if s!=2: at(bill,f,(-.035,-.13,TB+.004),(0,0,-6))
point(A["stu"],"l",F(CUT[1])); A["stu"].fist("l",34,F(CUT[1])-1); A["stu"].fist("l",34,F(CUT[2]))
for s_ in "lr": A["stu2"].fist(s_,8,F(CUT[3])); A["wai"].fist(s_,6,F(CUT[4])); A["wai"].fist(s_,26,F(CUT[4])-1)
only(P["stu"][1],(0,1)); only(P["stu2"][1],(2,3,4)); only(c2,(2,3,4)); only(bill,(2,3,4)); only(P["wai"][1],(0,2,4))
puffs("st1",steam,14,lambda b:(.05,.06,TB+.07),(.01,0,.10),1.1,.02,.075,1.0,1.5,5,.006); puffs("st2",steam,14,lambda b:(-.17,.03,TB+.07),(.01,0,.10),1.7,.02,.085,CUT[2]-.05,CUT[2]+2,6,.006)
ph.sky(["kloofendal_28d_misty_puresky"],.35); daylight((-3.6,-.6,2.3),(0,.4,1.0),240,1.9); daylight((-1.6,-2.4,2.5),(0,.5,1.1),70,1.6,(1,.86,.68)); fill((1.9,2.6,2.6),(.3,.5,1.2),70,1.0,(1,.62,.34))
camera([(38,2.8,(-.75,-2.05,1.38),(.16,.40,1.08),(-.45,-1.75,1.32),(.08,.40,1.06)),
 (50,2.2,(-.45,-1.50,1.28),(.04,.45,1.17),(-.30,-1.35,1.26),(.07,.45,1.18)),
 (50,3.2,(-.05,-.66,1.32),(-.045,-.10,TB),(-.040,-.46,1.12),(-.037,-.125,TB)),
 (55,2.2,(-.15,-1.35,1.22),(0,.45,1.17),(-.08,-1.10,1.21),(0,.45,1.18)),
 (32,3.2,(-.60,-1.95,1.30),(.34,.40,1.17),(-.50,-1.75,1.32),(.36,.40,1.19))],.004)
save([a.r for a in A.values()]+[q1,q2,c1,c1c,c2,bill]+list(T.values()))
