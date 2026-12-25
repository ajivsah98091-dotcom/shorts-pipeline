"""12 The hidden 240 volts. Sets: A side-by-side outlets (x=0, 10x real size), H US house cutaway with pole (HX), F fair towers (FX), W inside the wall (WX), L US laundry (LX), G German kitchen (GX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
HX,FX,WX,LX,GX=60,110,150,190,230; R=random.Random(12); END=37.75
# ---------- materials ----------
def m_(n,c,r=.6,**k): M[n]=mat(n,c,r,**k); return M[n]
def glow(n,c,s,r=.4): return m_(n,c,r,Emission_Color=(*c,1),Emission_Strength=s)
glow("L1",(1.0,.13,.0),.30); glow("L2",(.0,.16,1.0),.55); glow("gold",(1.0,.42,.0),.18); glow("spark",(1.0,.42,.0),1.0); glow("ringB",(.0,.22,1.0),.9); glow("ringG",(1.0,.36,.0),.75); glow("hotred",(1.0,.09,.01),1.6); glow("scr",(.20,.55,1.0),1.0); glow("bulbs",(1.0,.66,.28),5)
m_("plateU",(.86,.85,.81),.3,Coat_Weight=.3); m_("faceU",(.78,.77,.73),.35); m_("plateG",(.90,.90,.89),.22,Coat_Weight=.5); m_("cup",(.80,.80,.79),.3); m_("slot",(.012,.012,.014),.6); m_("plugU",(.045,.05,.06),.45); m_("plugG",(.05,.05,.055),.4)
m_("appl",(.84,.85,.87),.22,Coat_Weight=.6); m_("glassd",(.03,.04,.06),.06,Coat_Weight=1.0); m_("red",(.62,.04,.03),.35,Coat_Weight=.4); m_("teal",(.03,.30,.33),.4); m_("blueP",(.05,.13,.42),.38,Coat_Weight=.4); m_("yel",(.92,.58,.06),.38,Coat_Weight=.4); m_("cream2",(.88,.83,.70),.5)
bump(m_("grass",(.10,.27,.045),.95),14,.6,.05); bump(m_("road",(.10,.105,.115),.9),30,.4,.01); bump(m_("conc",(.56,.54,.50),.9),25,.3,.01); bump(m_("roof",(.13,.085,.075),.9),18,.6,.03); m_("siding",(.80,.80,.76),.6); bump(m_("tree",(.07,.22,.045),.9),4,.9,.15); bump(m_("tree2",(.13,.29,.05),.9),4,.9,.15)
bump(m_("splitU",(.10,.19,.33),.85),9,.10,.01); bump(m_("splitG",(.63,.42,.20),.85),9,.10,.01); bump(m_("wallL",(.30,.46,.52),.9),50,.08); m_("tile",(.72,.78,.68),.18,Coat_Weight=.6); m_("grout",(.55,.54,.49),.9); bump(m_("insul",(.80,.50,.42),1),9,1,.05); m_("tarp1",(.70,.08,.05),.8); m_("tarp2",(.88,.82,.70),.8)
for n_,c_ in(("rm1",(.42,.56,.60)),("rm2",(.78,.66,.42)),("rm3",(.36,.42,.60)),("rm4",(.70,.44,.34))): m_(n_,c_,.9)
bump(m_("ply",(.60,.42,.24),.85),6,.25,.02); m_("alu",(.62,.64,.67),.35,Metallic=.9); m_("steam",(1,1,1),1,Alpha=.22)
wood("pole",(.30,.20,.13),(.17,.11,.07),2,.85); M["pole"]=bpy.data.materials["pole"]; M["stud"]=wood("stud",(.80,.60,.37),(.62,.43,.24),2,.6)
# ---------- shapes ----------
def P(e,*o): parent(o,e); return e
def mesh(name,v,f,m,sm=True,bev=0):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=link(bpy.data.objects.new(name,me),m)
    if sm: smooth(o)
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=3; b.limit_method="ANGLE"; o.modifiers.new("w","WEIGHTED_NORMAL")
    return o
def lathe(name,prof,m,n=48):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]
    f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)]
    o=mesh(name,v,f,m); e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=math.radians(40); return o
def ycyl(name,x,y,z,r,h,m,r2=None,bev=.0006): return cyl(name,(x,y,z),r,h,m,r2,rot=(math.pi/2,0,0),bev=bev)
def smoothpts(pts,n=8):
    out=[]; q=[Vector(p) for p in pts]; q=[q[0]]+q+[q[-1]]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for k in range(n): t=k/n; out.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return out+[tuple(q[-1])]
def ring(name,x,y,z,r,w,m): return curve(name,[(x+r*math.cos(a*math.pi/24),y,z+r*math.sin(a*math.pi/24)) for a in range(48)],w,m,True)
# outlets: wall plane y=0, they look towards -y, real metres
def outletUS(name):
    e=empty(name); o=[box("p",(0,-.003,0),(.070,.006,.114),"plateU",.0025,4)]
    for s in(-1,1):
        z=s*.0195; o+=[box("fc",(0,-.0062,z),(.034,.004,.028),"faceU",.0018,3),box("s1",(-.0064,-.0082,z+.003),(.0021,.0008,.0088),"slot",0),box("s2",(.0064,-.0082,z+.003),(.0021,.0008,.0070),"slot",0),ycyl("g",0,-.0082,z-.0078,.0025,.0008,"slot",bev=0)]
    o+=[ycyl("sc",0,-.0066,0,.0031,.002,"alu"),box("scs",(0,-.0078,0),(.0046,.0004,.0006),"slot",0)]
    return P(e,*o)
def schuko(name,frame_=True):
    """square plate with a round, deep cup"""
    e=empty(name); n=96; W_=.0405; q=.0065; T=.013; v=[]; f=[]
    def sq(a,w):
        c,s=math.cos(a),math.sin(a); k=9; return w*math.copysign(abs(c)**(2/k),c),w*math.copysign(abs(s)**(2/k),s)
    prof=[("s",W_,0),("s",W_,-.0075),("s",W_-.0015,-.009),("s",.0295,-.0095),("c",.0275,-.0095),("c",.0268,-T),("c",.0208,-T),("c",.0200,-T+.001),("c",.0196,-.0012)]
    for kind,w,y in prof:
        for i in range(n):
            a=2*math.pi*i/n; x,z=sq(a,w) if kind=="s" else (w*math.cos(a),w*math.sin(a)); v.append((x,y,z))
    for k in range(len(prof)-1): f+=[(k*n+i,(k+1)*n+i,(k+1)*n+(i+1)%n,k*n+(i+1)%n) for i in range(n)]
    f.append(tuple((len(prof)-1)*n+i for i in range(n)))
    b=mesh("sk",v,f,"plateG"); b.modifiers.new("e","EDGE_SPLIT").split_angle=math.radians(35); o=[b]
    for s in(-1,1): o+=[ycyl("h",s*.0095,-.0016,0,.0030,.0012,"slot",bev=0),box("cl",(0,-.0070,s*.0188),(.0052,.0105,.0014),"alu",.0004,2)]
    o.append(ycyl("c0",0,-.0016,.0,.0016,.001,"alu",bev=0)); return P(e,*o)
def plugUS(name,cord):
    """origin = face that touches the outlet; prongs towards +y"""
    e=empty(name); o=[box("pb",(0,-.011,-.002),(.026,.022,.026),"plugU",.004,4),box("pb2",(0,-.027,-.003),(.018,.014,.018),"plugU",.004,4),box("b1",(-.0064,.008,.003),(.0016,.017,.0064),"brass",.0003,2),box("b2",(.0064,.008,.003),(.0016,.017,.0064),"brass",.0003,2),ycyl("b3",0,.009,-.0078,.0022,.020,"brass"),curve("cord",smoothpts(cord),.0036,"plugU")]
    return P(e,*o)
def plugDE(name,cord):
    e=empty(name); o=[ycyl("pb",0,-.008,0,.0186,.040,"plugG",bev=.002),ycyl("pb2",0,-.031,0,.0186,.010,"plugG",.012,bev=.002),ycyl("p1",-.0095,.015,0,.0024,.020,"steel"),ycyl("p2",.0095,.015,0,.0024,.020,"steel"),curve("cord",smoothpts(cord),.0036,"plugG")]
    return P(e,*o)
def bolt(name,x,y,z,L,a,m="spark",r=.017):
    pts=[]; dx,dz=math.cos(a),math.sin(a)
    for i,k in enumerate((0,.3,.42,.72,.8,1)): s=(0,.16,-.14,.13,-.10,0)[i]*L; pts.append((L*k*dx-s*dz,0,L*k*dz+s*dx))
    o=curve(name,pts,r,m); o.location=(x,y,z); return o
def pulse(o,t,k=1.12,d=.14):
    grow(o,t,1,k,d); grow(o,t+d+.02,k,1,.25)

# =============== A: side by side, ten times real size ===============
box("sw1",(-2.0,.5,0),(4.0,1,9),"splitU",0); box("sw2",(2.0,.5,0),(4.0,1,9),"splitG",0); box("strip",(0,-.01,0),(.035,.05,9),"trim",.008)
A1=outletUS("A1"); A1.location=(-.52,0,0); A1.scale=(10.4,)*3
A2=schuko("A2"); A2.location=(.52,0,0); A2.scale=(10.4,)*3
hold=empty("PLA",(-.52,-.085,-.203)); pa=plugUS("PA",[(0,-.033,-.004),(0,-.043,-.012),(.001,-.045,-.032),(-.002,-.040,-.07),(.004,-.03,-.16),(0,-.03,-.30)]); pa.scale=(10.4,)*3; P(hold,pa)
place(hold,0,dx=.20,dy=-.95,dz=-.42); move(hold,.02,.38,over=False)
BL=[bolt("bo%d"%i,-.52+x,-.16,z,L,a) for i,(x,z,L,a) in enumerate([(-.42,.42,.34,2.2),(.42,.40,.32,.9),(-.44,-.05,.26,3.1),(.42,.02,.22,-.05),(-.38,-.45,.26,3.9)])]
for i,o in enumerate(BL):
    visible(o,[(1.38,2.02)]); grow(o,1.38+.03*i,.01,1,.14); grow(o,1.86,1,.01,.14)
for t in(.40,1.38,1.60): move(A1,t,.07,dy=-.05,over=False); move(A1,t+.08,.2,dy=0)
for t in(1.38,1.60): move(hold,t,.07,dy=-.05,over=False); move(hold,t+.08,.2,dy=0)
area("Ak",(-1.8,-3.6,3.0),(0,0,0),(1.2,1.2),205,(1,.93,.82)); area("Af",(2.6,-3.6,.6),(0,0,0),(2,2),34,(.75,.85,1)); area("At",(.4,-1.2,3.2),(0,0,0),(2,.6),26,(1,1,1))

# =============== appliances (real metres, front towards -y, origin at the floor in the middle) ===============
def machine(name,x,y,z,kind,s=1):
    e=empty(name,(x,y,z)); w,h,d=.69,.98,.72; o=[box("mb",(0,0,h/2),(w,d,h),"appl",.02,4),box("mp",(0,-d/2-.008,h-.075),(w-.02,.02,.12),"faceU",.006),box("mk",(0,-d/2+.01,.05),(w-.03,.02,.08),"slot",.004)]
    o+=[ycyl("rim",0,-d/2-.018,.50,.245,.045,"alu",.235,bev=.006),ycyl("gl",0,-d/2-.036,.50,.195,.03,"glassd",.185,bev=.006),ycyl("dial",.0 if kind=="d" else -.2,-d/2-.03,h-.075,.032,.03,"alu",bev=.004)]
    for i in range(3): o.append(box("bt",((.12+.06*i),-d/2-.02,h-.075),(.03,.012,.018),"slot" if i else "ringB",.003))
    P(e,*o); e.scale=(s,)*3
    dr=empty("drum",(0,-d/2-.052,.50)); dr.parent=e
    P(dr,*[box("cl",(.095*math.cos(a),0,.095*math.sin(a)),(.12,.012,.07),c,.02,3,rot=(0,a,0)) for a,c in((.3,"blueP"),(1.7,"red"),(3.0,"cream2"),(4.4,"teal"),(5.4,"yel"))])
    return e,dr

# =============== H: US house, cut open like a doll's house ===============
def hb(n,x,y,z,a,b,c,m,bv=.006,rot=None): return box(n,(HX+x,y,z),(a,b,c),m,bv,2,rot)
box("lawn",(HX,14,-.3),(80,44,.6),"grass",0); box("road",(HX,-13.5,-.32),(80,8,.6),"road",0); box("walk",(HX,-8.4,-.27),(80,1.6,.6),"conc",0)
W2,DP=2.9,2.8; Z0,ZF,ZC=.15,2.75,5.35
hb("found",0,DP/2,.04,2*W2+.2,DP+.2,.24,"conc",.02)
for x,w_,m in((-1.45,2.9,"rm1"),(1.45,2.9,"rm2")): hb("bw",x,DP,1.45,w_,.1,2.6,m,0)
for x,w_,m in((-1.45,2.9,"rm3"),(1.45,2.9,"rm4")): hb("bw",x,DP,4.05,w_,.1,2.6,m,0)
for x in(-W2-.06,W2+.06):
    hb("side",x,DP/2,2.75,.10,DP+.1,5.3,"siding",.01)
    if x<0:
        for i in range(26): hb("sd",x-.055,DP/2,.25+i*.2,.02,DP+.12,.17,"siding",.004)
hb("mid",0,DP/2,1.45,.10,DP,2.6,"siding",.01); hb("mid",0,DP/2,4.05,.10,DP,2.6,"siding",.01)
for z,m in((Z0,"floorG"),(ZF,"floorG")): hb("fl",0,DP/2,z,2*W2,DP,.10,m,.004)
hb("band",0,-.05,ZF,2*W2+.34,.10,.22,"trim",.01); hb("ceil",0,DP/2,ZC,2*W2+.2,DP,.12,"trim",.01); hb("band",0,-.05,ZC,2*W2+.34,.10,.22,"trim",.01)
for x in(-W2-.06,0,W2+.06): hb("post",x,-.03,2.75,.16,.08,5.4,"trim",.01)
# gable
g=mesh("gable",[(HX-W2-.1,-.02,ZC),(HX+W2+.1,-.02,ZC),(HX,-.02,ZC+2.0),(HX-W2-.1,DP,ZC),(HX+W2+.1,DP,ZC),(HX,DP,ZC+2.0)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],"siding",False)
for i in range(9):
    z=ZC+.2+i*.2; w_=(W2+.1)*(1-(i*.2+.16)/2.0)*2
    if w_>.3: hb("gs",0,-.035,z,w_,.03,.17,"siding",.004)
sl=math.atan2(2.0,W2+.1); Ls=math.hypot(2.0,W2+.1)+.55
for s in(-1,1): hb("rf",s*((W2+.1)/2+.2*math.cos(sl)),DP/2,ZC+1.0+.09-.2*math.sin(sl),Ls,DP+.7,.13,"roof",.02,(0,s*sl,0))
ycyl("aw",HX,-.06,ZC+.95,.36,.06,"trim",bev=.01); ycyl("aw2",HX,-.08,ZC+.95,.28,.05,"scr",bev=.01)
hb("chim",1.3,1.7,ZC+1.9,.5,.5,1.7,"art1",.02)
# rooms
wm,_=machine("HW",HX-2.42,2.30,Z0+.05,"w"); hd,hdr=machine("HD",HX-.62,2.30,Z0+.05,"d")
hb("shl",-1.5,2.6,2.05,2.3,.28,.05,"pine"); 
for i,(c_,w_) in enumerate((("teal",.3),("cream2",.34),("red",.16),("yel",.18),("blueP",.3))): hb("st",-2.35+i*.42,2.58,2.18+.02*(i%2),w_,.2,.2+.05*(i%2),c_,.03)
PANEL=(-1.52,2.70,1.45); hb("panel",-1.52,2.70,1.45,.42,.09,.62,"alu",.01); hb("paneld",-1.52,2.65,1.45,.34,.02,.52,"faceU",.01)
for x in(.55,2.45): hb("cab",x,2.42,.62,.86,.62,.86,"blueP",.01); hb("ct",x,2.40,1.08,.9,.68,.05,"oakx",.01); hb("kn",x,2.10,.8,.3,.02,.03,"brass",.004)
# range
rg=empty("HR",(HX+1.5,2.40,Z0+.05)); hot=[]
P(rg,box("rb",(0,0,.46),(.86,.66,.92),"appl",.015),box("rw",(0,-.335,.42),(.62,.02,.34),"glassd",.01),box("rh",(0,-.36,.68),(.66,.03,.03),"alu",.008),box("rtop",(0,0,.93),(.88,.68,.03),"slot",.006),box("rbk",(0,.30,1.04),(.86,.06,.22),"appl",.01))
for x,y in((-.2,-.15),(.2,-.15),(-.2,.14),(.2,.14)):
    for r_ in(.05,.09,.13): q=curve("coil",[(x+r_*math.cos(a*math.pi/16),y+r_*math.sin(a*math.pi/16),.955) for a in range(32)],.012,"hotred",True); q.parent=rg; hot.append(q)
P(rg,ycyl("pot0",0,0,0,.001,.001,"slot",bev=0)); q=lathe("pan",[(.0,.97),(.15,.97),(.17,1.0),(.17,1.17),(.155,1.17),(.155,1.0),(0,.99)],"red"); q.location=(-.2,-.0,0); q.parent=rg
hb("hood",1.5,2.5,2.15,.9,.5,.16,"alu",.02); hb("hood2",1.5,2.6,2.45,.34,.3,.5,"alu",.02)
hb("toa",.55,2.35,1.22,.34,.2,.22,"red",.04); hb("mug",2.3,2.3,1.17,.1,.1,.13,"yel",.03)
# upstairs
hb("bedb",-1.75,1.9,ZF+.25,1.5,1.6,.3,"walnut",.02); hb("bedm",-1.75,1.88,ZF+.50,1.44,1.55,.24,"white",.08); hb("bedd",-1.75,1.55,ZF+.63,1.52,1.0,.14,"blueP",.06); hb("hbd",-1.75,2.68,ZF+.75,1.6,.08,.9,"walnut",.03)
for x in(-2.1,-1.4): hb("pi",x,2.4,ZF+.72,.55,.32,.16,"white",.07)
hb("nst",-.65,2.5,ZF+.32,.42,.4,.5,"walnut",.02); hb("tvs",1.95,2.45,ZF+.28,1.5,.42,.42,"walnut",.02); hb("tv",1.95,2.5,ZF+1.0,1.35,.06,.80,"slot",.01); tvs=hb("tvsc",1.95,2.46,ZF+1.0,1.27,.02,.72,"scr",0)
hb("sofa",.95,1.0,ZF+.30,.85,.9,.35,"tan",.08); hb("sofb",.62,1.0,ZF+.6,.2,.9,.6,"tan",.08)
def hlamp(x,y,z,h):
    cyl("lb",(HX+x,y,z+.02),.10,.04,"brass"); cyl("lst",(HX+x,y,z+h/2),.015,h,"brass"); s=cyl("lsd",(HX+x,y,z+h+.08),.20,.28,"shade",.12,bev=0); s.visible_shadow=False
hlamp(-.65,2.5,ZF+.57,.35); hlamp(.42,2.45,ZF+.05,1.25)
for x,z in((-1.45,2.35),(1.45,2.35),(-1.45,4.95),(1.45,4.95)): area("rl",(HX+x,.9,z),(HX+x,1.9,z-2),(1.6,.8),38,(1,.86,.66))
# outlets that light up (drawn large so that they can be seen)
BAD=[]
for i,(x,z) in enumerate(((-.30,ZF+1.45),(1.02,ZF+1.62),(-1.98,Z0+1.55),(.55,Z0+1.62),(2.42,Z0+1.62),(-2.55,ZF+1.5))):
    e=outletUS("BD%d"%i); s=4.6; e.location=(HX+x,2.60,z); e.scale=(s,)*3; e2=empty("BE%d"%i,(HX+x,2.60,z)); e.location=(0,0,0); e.parent=e2; r_=curve("br",[(a,-.02,b) for a,b in rrect(.42,.62,.10)],.024,"ringB",True); r_.parent=e2; BAD.append(e2)
    t=3.50+.28*i; visible(e2,[(t,6.35)]); grow(e2,t,.01,1,.28)
for t in(4.78,5.2): [pulse(o,t+.03*i,1.18) for i,o in enumerate(BAD) if t>3.5+.28*i+.35]
# the 240 volt wires that grow at the end
def grower(o,t,d):
    c=o.data; c.bevel_factor_mapping_end="SPLINE"
    for f,v in((fr(t),.0),(fr(t+d),1)): c.bevel_factor_end=v; c.keyframe_insert("bevel_factor_end",frame=f)
WG=[]
for k,(m,o_) in enumerate((("L1",0),("L2",.13))):
    a=curve("wd%d"%k,smoothpts([(HX-1.45+o_,2.62,1.75),(HX-1.45+o_,2.60,1.86-o_*.4),(HX-1.2,2.58,1.92-o_),(HX-.75+o_,2.56,1.90-o_),(HX-.62+o_,2.54,1.75),(HX-.62+o_,2.50,1.18)],6),.032,m); grower(a,34.95,.55)
    b=curve("wr%d"%k,smoothpts([(HX-1.60-o_,2.62,1.75),(HX-1.60-o_,2.60,2.32+o_*.6),(HX-1.35,2.52,2.42+o_),(HX+.0,2.50,2.42+o_),(HX+.92-o_,2.48,2.40+o_),(HX+1.0-o_,2.46,2.25),(HX+1.0-o_,2.44,1.05)],6),.032,m); grower(b,35.05,.85)
    for q in(a,b): visible(q,[(34.95,40)]); WG.append(q)
for q in hot: visible(q,[(35.75,40)])
spin(hdr,34.9,3.1,1,0,14)
for q in fcurves(hdr):
    for k in q.keyframe_points: k.interpolation="LINEAR"
for i in range(16): f=35.55+i*.13; hd.location.x=HX-.62+(.018 if i%2 else -.018)*(i<15); hd.keyframe_insert("location",index=0,frame=fr(f))
# mast, meter, weather head, wires
mx_,my_=HX-W2-.30,.55
cyl("mast",(mx_,my_,3.9),.05,4.7,"alu"); lathe_=lathe("whead",[(.20*math.sin(q*math.pi/20)+.0001,.08+.22*math.cos(q*math.pi/20)) for q in range(11)]+[(.20,.0),(.05,-.02)],"alu"); lathe_.location=(mx_,my_,6.22); lathe_.rotation_euler=(0,-.5,0)
hb("mbox",-W2-.22,my_,1.6,.18,.34,.5,"alu",.02); cyl("met",(mx_-.10,my_,1.68),.13,.14,"glassd",rot=(0,math.pi/2,0)); 
PX,PY,PZ=HX-8.6,-2.6,7.55; cyl("pole",(PX,PY,4.6),.17,9.4,"pole",.13); box("arm",(PX,PY-.15,8.75),(2.2,.12,.14),"pole",.01)
for x in(-.95,0,.95): cyl("ins",(PX+x,PY-.15,8.92),.05,.2,"cream2",.035); curve("hv",[(PX+x+(k-10)*3,PY-.15+.0,9.02-.9*(1-((k-10)/10)**2)*0-.006*abs(k-10)) for k in range(21)],.012,"slot")
cyl("trf",(PX+.05,PY-.38,7.75),.27,.85,"alu"); cyl("trf2",(PX+.05,PY-.38,8.2),.285,.06,"alu"); cyl("bsh",(PX+.05,PY-.38,8.35),.05,.25,"red",.035)
m_("A1w",(.02,.02,.022),.5); m_("A2w",(.02,.02,.022),.5); m_("bare",(.50,.51,.53),.3,Metallic=.9)
for n_,c_,t,s_ in(("A1w",(1.0,.13,.0),11.84,.30),("A2w",(.0,.16,1.0),13.36,.55)):
    b=M[n_].node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value=(*c_,1)
    for f,v in((fr(t),0),(fr(t)+4,s_)):
        b.inputs["Emission Strength"].default_value=v; b.inputs["Emission Strength"].keyframe_insert("default_value",frame=f)
        b.inputs["Base Color"].default_value=(.02,.02,.022,1) if v==0 else (*c_,1); b.inputs["Base Color"].keyframe_insert("default_value",frame=f)
SPL=Vector((mx_-.85,my_-.30,6.42)); PO=Vector((PX+.2,PY-.1,PZ))
def drop(u): p=PO.lerp(SPL,u); p.z-=.85*4*u*(1-u)*.5; return p
WO=[]
for k,m in enumerate(("bare","A1w","A2w")):
    pts=[]
    for i in range(161):
        u=i/160; p=drop(u); a=2*math.pi*(u*11+k/3); ax=Vector((-.42,.9,0)); rr=.034*(1-.0*u); p=p+ax*rr*math.cos(a)+Vector((0,0,1))*rr*math.sin(a); pts.append(tuple(p))
    if k==0: tail=[(mx_-.55,my_-.22,6.36),(mx_-.18,my_-.10,6.33)]
    else: d_=(0,.62,.34)[k]; y_=(0,-.36,-.10)[k]; tail=[(mx_-.72,my_+y_,6.30-d_*.5),(mx_-.50,my_+y_*1.1,6.18-d_),(mx_-.26,my_+y_*.9,6.12-d_*.72),(mx_-.13,my_+y_*.45,6.23)]
    WO.append(curve("svc%d"%k,pts+smoothpts([pts[-1]]+tail,8)[1:],.027 if k else .018,m))
an1=empty("AN1",(mx_-.50,my_-.40,6.18-.62)); an2=empty("AN2",(mx_-.50,my_-.11,6.18-.34))
box("clamp",tuple(SPL),(.16,.10,.10),"alu",.02,rot=(0,.15,.5)); curve("stay",[tuple(SPL),(mx_,my_,6.12)],.008,"steel")
# neighbourhood
def tree(x,y,s,m):
    cyl("tr",(x,y,.8*s),.12*s,1.7*s,"pole",.08*s)
    for i in range(6):
        a=i*2.4; r_=.75*s*(i>0); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=(1.15-.08*i)*s,location=(x+r_*math.cos(a),y+r_*math.sin(a),(2.2+.32*i)*s)); o=bpy.context.object; o.data.materials.append(M[m]); smooth(o)
        for v in o.data.vertices: v.co*=1+.10*math.sin(9*v.co.x/s+i)*math.cos(8*v.co.y/s)*math.sin(7*v.co.z/s+2*i)
for x,y,s,m in((-13,9,1.5,"tree"),(-6.6,8,1.3,"tree2"),(7.2,6,1.35,"tree"),(12,11,1.7,"tree2"),(-19,15,1.9,"tree2"),(19,18,1.8,"tree"),(1.0,14,1.6,"tree"),(5.2,-2.6,.55,"tree2")): tree(HX+x,y,s,m)
def nhouse(x,y,w,h,m):
    box("nh",(HX+x,y,h/2),(w,5,h),m,.03); mesh("nr",[(HX+x-w/2-.4,y-2.9,h),(HX+x+w/2+.4,y-2.9,h),(HX+x-w/2-.4,y+2.9,h),(HX+x+w/2+.4,y+2.9,h),(HX+x-w/2-.4,y,h+2),(HX+x+w/2+.4,y,h+2)],[(0,1,5,4),(2,4,5,3),(0,4,2),(1,3,5)],"roof",False)
    for i in(-1,0,1): box("nw",(HX+x+i*w*.3,y-2.52,h*.55),(.9,.06,1.1),"trim",.02); box("nw2",(HX+x+i*w*.3,y-2.56,h*.55),(.74,.05,.94),"glassd",.01)
nhouse(-13.5,19,8,3.6,"cream2"); nhouse(-2,24,9,3.4,"rm1"); nhouse(11.5,20,8,3.8,"tarp2")
for i in range(9):
    hb("fp",3.9+i*.42,2.6,.5,.3,.04,1.0,"trim",.02)
for z in(.3,.75): hb("fr",5.6,2.65,z,3.8,.04,.09,"trim",.01)
for i,(x,c_) in enumerate(((-2.4,"red"),(-1.7,"yel"),(-1.0,"red"),(1.0,"yel"),(1.7,"red"),(2.4,"yel"))): 
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=.27,location=(HX+x,-.55,.18)); o=bpy.context.object; o.data.materials.append(M["tree2"]); smooth(o)
    for j in range(5): a=j*1.3; bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.05,location=(HX+x+.2*math.cos(a),-.72+.08*math.sin(a*2),.27+.10*math.sin(a))); o=bpy.context.object; o.data.materials.append(M[c_]); smooth(o)
hb("path",0,-4.2,.0,1.3,6.8,.08,"conc",.02)
for s in(-1,1):
    for i in range(12): x=s*(.95+i*.34); hb("pk",x,-2.3,.42,.20,.04,.74,"trim",.02); mesh("pkt",[(HX+x-.10,-2.32,.78),(HX+x+.10,-2.32,.78),(HX+x,-2.32,.92),(HX+x-.10,-2.28,.78),(HX+x+.10,-2.28,.78),(HX+x,-2.28,.92)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],"trim",False)
    for z in(.25,.60): hb("pkr",s*2.8,-2.26,z,3.9,.04,.08,"trim",.01)

# =============== F: fair, two strength towers ===============
box("fg",(FX,8,-.25),(60,40,.5),"grass",0)
TW=[]; ZB,ZT=.55,3.05
for s,c1,c2 in((-1,"blueP","cream2"),(1,"yel","cream2")):
    x=FX+s*.60; box("tb",(x,0,1.75),(.62,.16,3.1),c1,.03,4); box("tb2",(x,-.09,1.80),(.44,.04,2.7),c2,.015); box("ch",(x,-.115,1.80),(.05,.02,2.62),"slot",.004)
    box("ft",(x,-.12,.12),(.86,.80,.24),"walnut",.03); 
    for i in range(13): box("tk",(x-s*.14,-.113,ZB+(ZT-ZB)*i/12),(.10 if i%3 else .17,.012,.022),"slot",.002)
    pd=cyl("pad",(x,-.34,.29),.15,.09,"red",.13); pk=empty("PUCK%d"%s,(x,-.15,ZB)); P(pk,box("pk",(0,0,0),(.34,.07,.12),"L1" if s<0 else "ringG",.03,4))
    b=lathe("bell",[(0,.17),(.05,.165),(.10,.13),(.14,.05),(.19,0),(.17,0),(.12,.05),(0,.14)],"gold"); be=empty("BELL%d"%s,(x,-.10,3.40)); P(be,b); box("tcap",(x,-.02,3.33),(.74,.24,.07),"red",.02)
    for i in range(7): bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.028,location=(x-.27+.09*i,-.15,3.33)); o=bpy.context.object; o.data.materials.append(M["bulbs"]); smooth(o)
    ml=empty("MAL%d"%s,(x+s*.16,-1.12,.42)); P(ml,cyl("mh",(-s*.16,.78,.02),.09,.24,"walnut"),box("mh2",(-s*.16,.39,.02),(.035,.80,.035),"oak",.012)); TW.append((pk,be,ml,pd,x))
def hit(i,t,frac,top):
    pk,be,ml,pd,x=TW[i]; ml.rotation_euler[0]=.95; ml.keyframe_insert("rotation_euler",index=0,frame=fr(t-.28)); ml.rotation_euler[0]=0; ml.keyframe_insert("rotation_euler",index=0,frame=fr(t)); ml.rotation_euler[0]=.12; ml.keyframe_insert("rotation_euler",index=0,frame=fr(t+.16)); ml.rotation_euler[0]=.05; ml.keyframe_insert("rotation_euler",index=0,frame=fr(t+.4))
    move(pd,t,.05,dz=-.03,over=False); move(pd,t+.08,.25,dz=0); move(pk,t+.03,.62,dz=(ZT-ZB)*frac,over=False)
    if top:
        for k,a in enumerate((.0,.28,-.24,.18,-.12,.06,0)): be.rotation_euler[1]=a; be.keyframe_insert("rotation_euler",index=1,frame=fr(t+.62+.09*k))
hit(0,6.62,.52,False); hit(1,7.05,.985,True); hit(0,33.62,1.0,True); place(TW[0][0],33.15)
for i in(0,1): TW[i][2].rotation_euler[0]=.95; TW[i][2].keyframe_insert("rotation_euler",index=0,frame=fr(33.15)); 
TW[1][2].rotation_euler[0]=.05; TW[1][2].keyframe_insert("rotation_euler",index=0,frame=fr(33.15)); TW[1][2].keyframe_insert("rotation_euler",index=0,frame=fr(33.15)-1)
# tent, lights
for k in range(16):
    a0,a1=[2*math.pi*(k+j)/16 for j in(0,1)]; c_=("tarp1","tarp2")[k%2]
    for tx,ty,s in((-3.6,7.5,1.0),(3.9,9.5,1.25)):
        r_=3.0*s; q=lambda a,rr,z:(FX+tx+rr*math.cos(a),ty+rr*math.sin(a),z)
        mesh("tent",[q(a0,r_,2.3*s),q(a1,r_,2.3*s),q(a1,.02,4.6*s),q(a0,.02,4.6*s),q(a0,r_*.96,0),q(a1,r_*.96,0)],[(0,1,2,3),(4,5,1,0)],c_,False)
for j,(y,z,x0,x1) in enumerate(((2.6,4.1,-4,4),(4.6,4.9,-6,6),(3.4,3.2,-5,5))):
    pts=[(FX+x0+(x1-x0)*i/24,y,z-.55*(1-((i%12)/6-1)**2)) for i in range(25)]; curve("wl",pts,.008,"slot")
    for p in pts: bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.05,location=(p[0],p[1],p[2]-.06)); o=bpy.context.object; o.data.materials.append(M["bulbs"]); smooth(o)
for x,c_ in((-2.1,"teal"),(2.3,"red")): box("stall",(FX+x,3.6,.55),(1.5,.8,1.1),c_,.03); box("stallt",(FX+x,3.6,1.13),(1.6,.9,.06),"oakx",.01)
area("Fk",(FX-2.6,-4.4,4.4),(FX,0,1.6),(1.4,1.4),380,(1,.84,.62)); area("Ff",(FX+3.4,-4,1.6),(FX,0,1.4),(2.4,2.4),90,(.55,.68,1)); area("Fr",(FX,3.2,5),(FX,0,2),(3,1),150,(1,.6,.35)); area("Fg",(FX,5.2,3.4),(FX,8.5,2.2),(4,1),160,(1,.7,.42))

# =============== W: inside the wall (5x real size) ===============
box("wb",(WX,.95,0),(9,.1,12),"ply",0)
for i in range(-4,5): box("wbj",(WX,.89,i*1.22),(9,.02,.02),"slot",0)
for s in(-1,1):
    box("st",(WX+s*1.62,.25,0),(.42,1.25,12),"stud",.02); box("st2",(WX+s*3.9,.25,0),(.42,1.25,12),"stud",.02)
    for k in range(4): 
        for j in(-.9,.0,.9): 
            if k<2 and j: pass
box("ins",(WX,.80,3.3),(2.75,.35,2.9),"insul",.16,6); box("ins",(WX,.80,-3.5),(2.75,.35,2.9),"insul",.16,6)
box("cross",(WX,.42,1.72),(2.84,.75,.30),"stud",.02); box("cross",(WX,.42,-1.98),(2.84,.75,.30),"stud",.02)
LH=1.42; AM=.82; NN=72
def rope(name,m,sgn,r=.062):
    v=[];f=[];n=14
    for i in range(NN+1):
        x=-LH+2*LH*i/NN
        for k in range(n): a=2*math.pi*k/n; v.append((x,r*math.cos(a),r*math.sin(a)))
        if i: f+=[((i-1)*n+k,(i-1)*n+(k+1)%n,i*n+(k+1)%n,i*n+k) for k in range(n)]
    o=mesh(name,v,f,m); o.location=(WX,0,0); o.shape_key_add(name="B")
    env=lambda x:math.cos(math.pi*x/(2*LH))**1.0 if abs(x)<LH else 0
    for nm,fn in(("bow",lambda x:AM*env(x)**.8),("rs",lambda x:.045*env(x)*math.sin(5.2*x)),("rc",lambda x:.045*env(x)*math.cos(5.2*x))):
        k_=o.shape_key_add(name=nm); k_.slider_min=-2; k_.slider_max=2
        for i,q in enumerate(k_.data): q.co.z=v[i][2]+fn(max(-LH,min(LH,v[i][0])))
    return o
r1,r2=rope("R1","L1",1),rope("R2","L2",-1); r0=curve("R0",[(WX-LH,0.02,0),(WX+LH,.02,0)],.030,"steel")
for s in(-1,1):
    cyl("grom",(WX+s*1.40,0,0),.17,.05,"cream2",rot=(0,math.pi/2,0)); cyl("grom2",(WX+s*1.372,0,0),.115,.012,"slot",rot=(0,math.pi/2,0),bev=0)
KEY=[(14.2,0),(14.75,.85),(15.30,-.85),(15.85,.85),(16.30,-.9),(16.80,1),(17.45,1),(18.0,-1),(18.70,-1),(18.75,.9),(19.4,1),(21.2,.96),(21.7,1),(24.6,.96)]
def val(t):
    if t<=KEY[0][0]: return 0
    for (a,p),(b,q) in zip(KEY,KEY[1:]):
        if a<=t<b: k=(t-a)/(b-a); k=k*k*(3-2*k); return p+(q-p)*k
    return KEY[-1][1]
for f in range(fr(14.15),fr(24.6)+1):
    t=(f-1)/FPS; v_=val(t)
    for o,s in((r1,1),(r2,-1)):
        kb=o.data.shape_keys.key_blocks
        for nm,x in(("bow",s*v_),("rs",math.cos(9*t)),("rc",s*math.sin(9*t))): kb[nm].value=x; kb[nm].keyframe_insert("value",frame=f)
def gauge(name,h,x,y=-.18):
    e=empty(name,(WX+x,y,0)); P(e,box("gb",(0,0,h/2),(.07,.07,h),"gold",.02),box("gc",(0,0,.0),(.34,.09,.05),"gold",.015),box("gc",(0,0,h),(.34,.09,.05),"gold",.015)); return e
g1=gauge("G1",.80,-.52); visible(g1,[(19.36,21.25)]); grow(g1,19.4,.01,1,.4,2)
g2=gauge("G2",1.60,-.72); g2.location.z=-.80; visible(g2,[(21.70,24.5)]); grow(g2,21.7,.01,1,.5,2)
n1=text3d("N120","120",(WX+.24,-.30,.13),.55,"gold",.05); visible(n1,[(20.18,21.25)]); grow(n1,20.18,.01,1,.3)
n2=text3d("N240","240",(WX+.30,-.55,-.30),.88,"gold",.08); visible(n2,[(22.90,24.5)]); grow(n2,22.90,.01,1,.3)
pulse(n1,20.75,1.08); pulse(n2,23.6,1.10)
area("Wk",(WX-2.4,-4.2,3.4),(WX,.3,0),(1.2,1.2),260,(1,.86,.68)); area("Wf",(WX+3,-4.4,-.5),(WX,.3,0),(2.4,2.4),60,(.6,.75,1)); area("Wt",(WX,-.6,4.4),(WX,.4,0),(2,.8),50,(1,.95,.9))

# =============== L: US laundry room ===============
_n=set(o.name for o in C.objects); room(LX,"wallL","floorU","rugU"); sidewalls(LX,"wallL")
for o in list(C.objects):
    if o.name not in _n and o.name.startswith("rug"): bpy.data.objects.remove(o)
for i in range(-18,19): box("bead",(LX+i*.135,1.339,.62),(.010,.010,1.1),"faceU",.003)
box("wain",(LX,1.35,.62),(5,.02,1.12),"trim",0); box("wrail",(LX,1.335,1.20),(5,.05,.07),"trim",.01)
lw,lwd=machine("LW",LX-.86,.93,0,"w"); ld,ldd=machine("LD",LX,.93,0,"d")
box("shf",(LX-.3,1.22,1.78),(2.4,.26,.045),"walnut",.008)
for x in(-1.2,.6): box("brk",(LX+x,1.26,1.70),(.03,.18,.13),"brass",.006)
for i,(x,c_,h) in enumerate(((-1.25,"blueP",.10),(-1.25,"cream2",.10),(-1.25,"teal",.10))): box("tow",(LX+x,1.20,1.86+i*.105),(.38,.24,h),c_,.04,5)
for x,c_,h in((-.78,"red",.26),(-.55,"yel",.22)): box("bot",(LX+x,1.2,1.80+h/2),(.16,.12,h),c_,.035,5); cyl("botc",(LX+x,1.2,1.82+h),.035,.05,"trim")
box("bsk",(LX+.35,1.20,1.93),(.46,.24,.25),"tan",.03); box("bsk2",(LX+.35,1.20,2.05),(.40,.19,.12),"cream2",.05,5)
box("fold",(LX-.86,.85,1.03),(.42,.36,.09),"red",.04,5); box("fold",(LX-.86,.85,1.12),(.40,.34,.08),"white",.035,5)
def big(name):  # 4-hole dryer outlet, faces -y
    e=empty(name); o=[box("bp",(0,-.004,0),(.116,.008,.122),"steel",.003,3),ycyl("bf",0,-.012,0,.043,.014,"plugU",bev=.002)]
    for s in(-1,1): o.append(box("bs",(s*.0175,-.0195,.002),(.004,.0012,.020),"slot",0))
    o+=[box("bn",(0,-.0195,.026),(.004,.0012,.014),"slot",0),box("bn2",(.006,-.0195,.031),(.012,.0012,.004),"slot",0),ycyl("bg",0,-.0195,-.024,.0045,.0012,"slot",bev=0)]
    for s in(-1,1): o.append(ycyl("bsr",0,-.009,s*.052,.0035,.003,"alu"))
    return P(e,*o)
bo=big("BIGO"); bo.location=(LX,1.338,.66); bo.scale=(1.7,)*3
bph=empty("BPH",(LX,1.338-.0185*1.7,.66)); bp=empty("BP",(0,-.034*1.7,0)); bp.parent=bph; bp.scale=(1.7,)*3; bc=empty("BC"); bc.parent=bph; bc.scale=(1.7,)*3; Y0=len(C.objects)
P(bp,box("p0",(0,-.020,0),(.072,.040,.078),"plugU",.010,5),box("p1",(0,-.047,-.004),(.050,.020,.056),"plugU",.008,5),box("p2",(0,-.034,-.046),(.032,.030,.030),"plugU",.008,4),
 box("h1",(-.0175,.016,.002),(.0030,.034,.017),"L1",.0006,2),box("h2",(.0175,.016,.002),(.0030,.034,.017),"L2",.0006,2),box("n1",(0,.015,.026),(.0030,.032,.012),"brass",.0005,2),box("n2",(.005,.015,.031),(.011,.032,.0030),"brass",.0005,2),ycyl("g1",0,.017,-.024,.0036,.036,"brass"),
 ycyl("tail",0,-.034,-.05,.001,.001,"plugU",bev=0))
bc2=curve("bc2",smoothpts([(0,-.034,-.055),(0,-.034,-.10),(.004,-.036,-.17),(.002,-.040,-.27),(0,-.06,-.345),(-.01,-.11,-.378),(-.05,-.22,-.380),(-.10,-.50,-.380)]),.0105,"plugU"); bc2.parent=bc; visible(bc2,[(26.0,27.95)])
bc1=curve("bc",smoothpts([(0,-.034,-.055),(0,-.034,-.10),(.004,-.036,-.17),(.0,-.045,-.27),(.06,-.05,-.375),(.18,-.05,-.380),(.42,-.06,-.380)]),.0105,"plugU"); bc1.parent=bc
for o in kids(bp)[1:]: o.location.y+=.034; visible(bc1,[(0,26.0)])
move(ld,24.62,.75,dx=.98,over=False)
spin(ldd,24.5,3.4,1,0,0)
place(bph,26.0,dy=0); move(bph,26.08,.40,dx=-.07,dy=-.22,dz=.02,over=False); spin(bp,26.42,.55,2,0,math.radians(152))
for fc in fcurves(bp):
    for k in fc.keyframe_points: k.interpolation="SINE"; k.easing="EASE_IN_OUT"
L_h=[empty("LHA",(LX-.09,1.33,.80))]
bedroom_light(LX,-1,(1,.92,.80),1.0); area("Lb",(LX-1.1,-.6,1.5),(LX,1.33,.6),(.6,.6),16,(1,.93,.82))

# =============== G: German kitchen ===============
box("gw",(GX,.66,1.6),(4.4,.10,3.4),"grout",0)
v=[];f=[]
for j in range(14):
    for i in range(-14,15):
        x=GX+i*.152+(j%2)*.076; z=.945+j*.077; b=len(v); a,c_=.0745,.0370
        v+=[(x+p*a,y,z+q_*c_) for y in(.612,.596) for p,q_ in((-1,-1),(1,-1),(1,1),(-1,1))]; f+=[(b+4,b+5,b+6,b+7),(b,b+4,b+7,b+3),(b+1,b+2,b+6,b+5),(b+3,b+7,b+6,b+2),(b,b+1,b+5,b+4)]
mesh("tiles",v,f,"tile",True,.0025)
box("ctop",(GX,.28,.88),(4.4,.68,.05),"slat",.008); box("cfr",(GX,.0,.44),(4.4,.05,.84),"teal",.004)
for i in range(-3,4): box("cdr",(GX+i*.6,-.03,.44),(.585,.025,.80),"teal",.008); box("chd",(GX+i*.6,-.055,.78),(.20,.02,.02),"brass",.006)
box("gsh",(GX+.05,.50,1.46),(1.5,.20,.035),"slat",.006)
for x,c_ in((-.30,"yel"),(-.16,"cream2"),(.10,"red"),(.36,"cream2")): q=lathe("cupx",[(0,0),(.036,0),(.042,.09),(.038,.09),(.033,.01),(0,.008)],c_); q.location=(GX+x,.48,1.4785)
SK=[]; GZ=1.135; GY=.596
for i in range(3):
    e=schuko("GS%d"%i); h=empty("GSH%d"%i,(GX-.22+i*.0815,GY,GZ)); P(h,e); q=ring("rg",0,-.0145,0,.0245,.0022,"ringG"); q.parent=h; visible(q,[(28.95+.5*i,33.2)]); grow(q,28.95+.5*i,.3,1,.25); SK.append(h)
    pulse(h,28.95+.5*i,1.10,.12); pulse(h,30.55+.07*i,1.08,.12)
pt=empty("pt",(GX-.52,.36,.905)); q=lathe("gpot",[(0,0),(.05,0),(.066,.12),(.058,.12),(.05,.10),(0,.10)],"pot"); q.parent=pt
for i in range(46):
    a=i*2.4; r_=.012+.045*R.random(); h_=.10+.09*R.random(); o=curve("herb",[(0,0,.09),(r_*math.cos(a)*.6,r_*math.sin(a)*.6,.09+h_*.6),(r_*1.5*math.cos(a),r_*1.5*math.sin(a),.09+h_)],.0016,"leaf"); o.parent=pt
    bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=.015,location=(r_*1.5*math.cos(a),r_*1.5*math.sin(a),.09+h_)); o=bpy.context.object; o.scale=(1,.75,.35); o.rotation_euler=(R.random(),R.random(),a); o.data.materials.append(M["leaf"]); smooth(o); o.parent=pt
box("board",(GX-.40,.55,1.03),(.24,.025,.30),"oak",.02,rot=(-.12,0,0))
# kettle
KX,KY=GX+.21,.36; ke=empty("KE",(KX,KY,.905))
body=lathe("kb",[(0,.02),(.082,.02),(.085,.03),(.082,.09),(.070,.17),(.062,.195),(.058,.20)],"steel"); lid=lathe("kl",[(.058,.20),(.05,.212),(.02,.218),(0,.219)],"plugG"); kn=lathe("kk",[(0,.24),(.012,.238),(.014,.228),(.009,.217)],"plugG"); bs_=lathe("kbs",[(0,0),(.088,0),(.09,.008),(.086,.018),(0,.019)],"plugG")
sp_=mesh("spt",[(-.052,-.020,.17),(-.052,.020,.17),(-.105,-.006,.195),(-.105,.006,.195),(-.050,-.024,.196),(-.050,.024,.196),(-.070,0,.12)],[(6,0,2),(6,3,1),(6,2,3),(0,4,2),(1,3,5)],"steel")
sp_.modifiers.new("s","SOLIDIFY").thickness=.002
hn=curve("khn",smoothpts([(.060,0,.196),(.105,0,.205),(.138,0,.17),(.136,0,.09),(.112,0,.05),(.084,0,.055)]),.0115,"plugG"); sw=box("ksw",(.128,-.0,.045),(.03,.018,.010),"red",.003); lt=ycyl("klt",.0,-.087,.008,.004,.006,"ringG",bev=0)
P(ke,body,lid,kn,bs_,sp_,hn,sw,lt); visible(lt,[(32.05,33.3)])
kp=empty("KPH",(GX-.22+2*.0815,GY-.0145+.013,GZ)); q=plugDE("KP",[(0,-.035,0),(0,-.047,-.006),(.004,-.052,-.03),(.03,-.052,-.12),(.055,-.07,-.20),(.12,-.13,-.224),(.19,-.17,-.224),(.26,-.16,-.224)]); P(kp,q)
place(kp,0,dy=-.16); visible(kp,[(31.70,33.2)]); move(kp,31.74,.30,dy=0,over=False); move(SK[2],32.02,.06,dy=-.004,over=False); move(SK[2],32.1,.15,dy=0)
for i in range(16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.017,location=(KX-.105,KY,.905+.195)); o=bpy.context.object; o.data.materials.append(M["steam"]); smooth(o); t=32.12+i*.065; visible(o,[(t,33.2)]); o.visible_shadow=False
    move(o,t,1.1,dx=-.05-.05*R.random(),dy=.03*R.random(),dz=.20+.10*R.random(),over=False); grow(o,t,.15,2.0+R.random(),1.0)
    for fc in fcurves(o):
        for k in fc.keyframe_points:
            if fc.data_path!="hide_render": k.interpolation="LINEAR"
area("Gk",(GX-1.5,-1.5,2.3),(GX,.6,1.05),(.7,.7),62,(1,.90,.76)); area("Gf",(GX+1.7,-1.4,1.4),(GX,.5,1.0),(1.2,1.2),15,(.72,.84,1)); area("Gt",(GX,.1,2.5),(GX,.4,.9),(1.4,.5),14,(1,.95,.88))

# ========== sky and sun ==========
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]; b2=nt.nodes.new("ShaderNodeBackground"); mx=nt.nodes.new("ShaderNodeMixShader"); lp=nt.nodes.new("ShaderNodeLightPath")
nt.links.new(lp.outputs["Is Camera Ray"],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes["World Output"].inputs[0])
sl_=bpy.data.lights.new("sun","SUN"); sl_.angle=.03; sl_.color=(1,.90,.74); so=bpy.data.objects.new("sun",sl_); so.rotation_euler=(math.radians(52),0,math.radians(-38)); C.objects.link(so)
OUT_=(.60,.74,1,1),.55,(.17,.44,1,1),1.0,3.6; IN=(.55,.65,.85,1),.13,(.3,.4,.6,1),.3,0; FAIR=(.35,.42,.80,1),.16,(.045,.055,.19,1),1.0,0
def const(ad):
    act=ad.animation_data.action
    for l in act.layers:
        for st in l.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for k in fc.keyframe_points: k.interpolation="CONSTANT"
for t,(c1,s1,c2,s2,e) in((0,IN),(3.42,OUT_),(6.30,FAIR),(9.12,OUT_),(14.2,IN),(33.15,FAIR),(34.92,OUT_)):
    for n_,c_,s_ in((bg,c1,s1),(b2,c2,s2)):
        n_.inputs[0].default_value=c_; n_.inputs[0].keyframe_insert("default_value",frame=fr(t)); n_.inputs[1].default_value=s_; n_.inputs[1].keyframe_insert("default_value",frame=fr(t))
    sl_.energy=e; sl_.keyframe_insert("energy",frame=fr(t))
const(nt); const(sl_)
cam.clip_end=300; cam.clip_start=.02
# ---------- camera ----------
shots([
 (0,    (.0,-3.32,.10),(0,0,-.03),          (.0,-3.02,.02),(0,0,-.06)),
 (3.42, (HX-1.6,-10.9,3.6),(HX,1.4,2.95),   (HX-.6,-8.9,3.0),(HX,1.4,2.60)),
 (6.30, (FX-.35,-5.0,1.60),(FX,0,1.90),     (FX+.20,-4.5,1.80),(FX,0,1.95)),
 (9.12, (HX-11.6,-9.6,5.2),(HX-6.6,0,6.1),  (HX-6.9,-4.6,6.2),(HX-3.6,.4,5.75)),
 (11.40,(mx_-1.75,my_-1.55,5.35),(mx_-.42,my_-.1,5.98),(mx_-1.35,my_-1.45,5.45),(mx_-.40,my_-.1,5.92)),
 (14.20,(WX-.9,-4.55,.45),(WX,0,-.10),      (WX+.5,-4.15,.25),(WX,0,-.10)),
 (18.75,(WX+.85,-3.45,.62),(WX,0,.12),      (WX+.45,-3.05,.60),(WX-.02,0,.12)),
 (21.25,(WX-.55,-3.70,.30),(WX,0,-.12),     (WX-.10,-4.25,.20),(WX,0,-.15)),
 (24.50,(LX-.75,-1.75,1.30),(LX-.02,1.0,.60),(LX-.28,-.55,1.05),(LX+.02,1.3,.58)),
 (26.00,(LX+.50,.56,.92),(LX-.055,1.25,.59),  (LX+.14,.38,.84),(LX-.075,1.15,.585)),
 (27.90,(GX-.52,.02,1.24),(GX-.15,.6,1.105),(GX-.22,.12,1.17),(GX-.14,.6,1.10)),
 (31.68,(GX-.02,-.66,1.24),(GX+.095,.5,1.05),(GX+.05,-.58,1.20),(GX+.095,.5,1.055)),
 (33.15,(FX-1.7,-3.6,1.0),(FX-.45,0,1.75),  (FX-1.25,-3.6,1.35),(FX-.50,0,2.05)),
 (34.92,(HX-1.3,-7.8,2.1),(HX-.10,2,1.55),  (HX+.0,-5.3,1.75),(HX+.32,2,1.32)),
],END)
finish(END,{"USV":(A1,(-.0235,-.01,-.052)),"DEV":(A2,(-.0235,-.01,-.052)),"BADGE":(BAD[1],(-.15,0,-.42)),"PU":(TW[0][0],(-.17,0,-.17)),"PG":(TW[1][0],(-.17,0,-.17)),"W1":(an1,(-.10,0,-.10)),"W2":(an2,(.18,0,.02)),
 "BIG":(bo,(-.05,0,.085)),"GV":(SK[0],(-.02,-.01,-.062)),"PU2":(TW[0][0],(-.17,0,-.17)),"DRY":(hd,(-.32,-.4,-.06)),"RNG":(rg,(-.30,-.4,-.06))},exposure=.0)
