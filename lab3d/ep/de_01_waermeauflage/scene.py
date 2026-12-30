"""de_01 Waermeauflage (heat pad, German). One set per idea, 14 m apart on the x axis. The pad is a neutral design of our own."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import people3d
from people3d import *
import lib3d; visible=lib3d.visible
END=56.1; Q=random.Random(11)
CT=[3.45,5.42,6.65,9.08,11.08,13.40,16.30,19.45,20.93,22.30,23.55,25.90,27.55,29.22,33.15,36.33,39.15,40.60,41.90,44.02,47.94,50.75,53.72]
def X(i): return 14.0*i
# ---------- materials ----------
bump(m_("fleece",(.86,.87,.88),.9,Sheen_Weight=.3),420,.25); m_("cellc",(.62,.63,.66),.8); bump(M["cellc"],300,.3); m_("skinp",(.72,.45,.32),.55,Subsurface_Weight=.1)
for n,c in dict(bgA=(.20,.42,.50),bgB=(.78,.52,.24),bgC=(.30,.36,.50),bgD=(.56,.66,.60),bgE=(.72,.60,.48),bgF=(.60,.34,.26)).items(): bump(m_(n,c,.9),30,.08)
fabric_("tee",(.10,.46,.50)); fabric_("teed",(.07,.35,.39)); fabric_("sofa",(.62,.30,.16)); fabric_("duv",(.36,.46,.66)); m_("foil",(.60,.64,.70),.28,Metallic=.75); m_("foild",(.10,.32,.52),.35,Metallic=.3)
m_("oxy",(.25,.66,1),.2,Emission_Color=(.15,.55,1,1),Emission_Strength=1.6); m_("scr",(.5,.7,.9),.3,Emission_Color=(.55,.75,1,1),Emission_Strength=1.3); m_("redl",(.9,.05,.02),.25,Emission_Color=(1,.06,.01,1),Emission_Strength=.7); m_("glas",(.90,.94,.97),.08,Coat_Weight=1.0)
m_("fat",(.90,.70,.42),.6); m_("flesh",(.70,.26,.22),.6); m_("lampy",(1,.8,.45),.5,Emission_Color=(1,.7,.3,1),Emission_Strength=3); m_("whitep",(.90,.90,.88),.35); m_("green",(.10,.50,.22),.4)
def glowmat(n,L,cold=(.62,.63,.66),hot=(.95,.13,.004),e=.75):
    """a chamber that warms up: L=[(second, 0..1)]"""
    m=mat(n,cold,.75); bump(m,300,.3); nt=m.node_tree; b=nt.nodes["Principled BSDF"]; v=nt.nodes.new("ShaderNodeValue"); mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"
    ins=[s for s in mx.inputs if s.type=="RGBA"]; ins[0].default_value=(*cold,1); ins[1].default_value=(*hot,1); K=nt.links.new; K(v.outputs[0],mx.inputs[0]); K([s for s in mx.outputs if s.type=="RGBA"][0],b.inputs["Base Color"])
    mu=nt.nodes.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=e; K(v.outputs[0],mu.inputs[0]); K(mu.outputs[0],b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value=(1,.13,.0,1)
    for t,x in L: v.outputs[0].default_value=x; v.outputs[0].keyframe_insert("default_value",frame=fr(t))
    M[n]=m; return m
def rustmat(n,L,a=(.34,.35,.38),metal=.75,scale=9,b_=(.50,.15,.03)):
    """iron that rusts in patches: L=[(second, 0..1)]"""
    m=mat(n,a,.42,Metallic=metal); bump(m,60,.35,.004); nt=m.node_tree; b=nt.nodes["Principled BSDF"]; K=nt.links.new; v=nt.nodes.new("ShaderNodeValue"); tc=nt.nodes.new("ShaderNodeTexCoord"); no=nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=scale; no.inputs["Detail"].default_value=5; K(tc.outputs["Object"],no.inputs["Vector"])
    def mth(op,p,q):
        o=nt.nodes.new("ShaderNodeMath"); o.operation=op
        for s,x in zip(o.inputs,(p,q)):
            if isinstance(x,(int,float)): s.default_value=x
            else: K(x,s)
        return o
    f=mth("MULTIPLY",mth("SUBTRACT",mth("MULTIPLY",v.outputs[0],1.1).outputs[0],mth("ADD",no.outputs[0],-.15).outputs[0]).outputs[0],5); f.use_clamp=True
    def mixc(c1,c2,fac):
        q=nt.nodes.new("ShaderNodeMix"); q.data_type="RGBA"; i=[s for s in q.inputs if s.type=="RGBA"]
        for s,c in zip(i,(c1,c2)):
            if isinstance(c,tuple): s.default_value=(*c,1)
            else: K(c,s)
        K(fac,q.inputs[0]); return [s for s in q.outputs if s.type=="RGBA"][0]
    n2=nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=scale*4; K(tc.outputs["Object"],n2.inputs["Vector"])
    r=mixc(b_,(.24,.055,.015),n2.outputs[0]); K(mixc(a,r,f.outputs[0]),b.inputs["Base Color"]); K(mth("MULTIPLY",mth("SUBTRACT",1,f.outputs[0]).outputs[0],metal).outputs[0],b.inputs["Metallic"]); K(mth("ADD",.40,mth("MULTIPLY",f.outputs[0],.5).outputs[0]).outputs[0],b.inputs["Roughness"])
    for t,x in L: v.outputs[0].default_value=x; v.outputs[0].keyframe_insert("default_value",frame=fr(t))
    M[n]=m; return m
def sore(n,base,cs,r,L,red=(.85,.03,.01),e=.5,fab=True):
    """a material with soft red spots around the points cs (object space); L=[(second, 0..1)]"""
    m=fabric(n,base) if fab else mat(n,base,.55); nt=m.node_tree; b=nt.nodes["Principled BSDF"]; K=nt.links.new; v=nt.nodes.new("ShaderNodeValue"); tc=nt.nodes.new("ShaderNodeTexCoord"); last=None
    for c in cs:
        d=nt.nodes.new("ShaderNodeVectorMath"); d.operation="DISTANCE"; K(tc.outputs["Object"],d.inputs[0]); d.inputs[1].default_value=c
        g=nt.nodes.new("ShaderNodeMapRange"); g.interpolation_type="SMOOTHSTEP"; g.inputs["From Min"].default_value=r; g.inputs["From Max"].default_value=r*.15; K(d.outputs["Value"],g.inputs["Value"])
        if last is None: last=g.outputs[0]
        else: a=nt.nodes.new("ShaderNodeMath"); a.operation="MAXIMUM"; K(last,a.inputs[0]); K(g.outputs[0],a.inputs[1]); last=a.outputs[0]
    mu=nt.nodes.new("ShaderNodeMath"); mu.operation="MULTIPLY"; K(last,mu.inputs[0]); K(v.outputs[0],mu.inputs[1]); mx=nt.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; i=[s for s in mx.inputs if s.type=="RGBA"]; i[0].default_value=(*base,1); i[1].default_value=(*red,1)
    K(mu.outputs[0],mx.inputs[0]); K([s for s in mx.outputs if s.type=="RGBA"][0],b.inputs["Base Color"]); q=nt.nodes.new("ShaderNodeMath"); q.operation="MULTIPLY"; q.inputs[1].default_value=e; K(mu.outputs[0],q.inputs[0]); K(q.outputs[0],b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value=(1,.05,.01,1)
    for t,x in L: v.outputs[0].default_value=x; v.outputs[0].keyframe_insert("default_value",frame=fr(t))
    M[n]=m; return m
# ---------- the pad: 13 chambers, U shape; the same mesh lies flat or hangs on the shoulders ----------
CELLS=[(-.94+i*.209,-.94+i*.209+.17,.50,.93) for i in range(9)]+[(-.50+i*.255,-.50+i*.255+.215,.10,.43) for i in range(4)]
def flat(u,v,o=0):
    a=u*math.radians(152); r=.085+v*.20; return Vector((1.12*r*math.sin(a),-r*math.cos(a)-.02,0))
def drape(u,v,o=0):
    """on the figure: u from the back around both sides to the chest, v from the neck outwards; o = how far open in front"""
    a=u*math.radians(170-46*o); s=abs(math.sin(a))**1.8; fr_=max(0,-math.cos(a)); k=v*math.pi/2
    r0=.082+.018*fr_; r1=.176+(.312-.176)*s; z0=1.535-.045*fr_; z1=1.20+.15*s-.03*fr_
    r=r0+(r1-r0)*math.sin(k); z=z1+(z0-z1)*math.cos(k); return Vector((r*math.sin(a),-r*math.cos(a),z))
def padmesh(name,F,cm="cellc",o=0,h=.017,openkey=None):
    """returns (sheet, [13 chambers]) parented to an empty; cm = one material or a list of 13; openkey=[(second, 0..1 open)]"""
    e=empty(name); ns,nv=72,14
    def nrm(u,v,o): d=.004; n=(F(u+d,v,o)-F(u-d,v,o)).cross(F(u,v+d,o)-F(u,v-d,o)); n.normalize(); return n if F is drape else Vector((0,0,1))
    sg=1 if F is flat else (1 if nrm(0,.8,0).y<0 else -1)
    def sheet(o):
        v=[]
        for j in range(nv+1):
            for i in range(ns+1):
                u=-1+2*i/ns; w=j/nv; c=max(0,abs(u)-.93)/.07; w_=.5+(w-.5)*(1-.22*c*c); v.append(tuple(F(u,w_,o)))
        return v
    f=[(j*(ns+1)+i,j*(ns+1)+i+1,(j+1)*(ns+1)+i+1,(j+1)*(ns+1)+i) for j in range(nv) for i in range(ns)]
    def cell(q,o,n=9):
        u0,u1,v0,v1=q; v=[]
        for j in range(n+1):
            for i in range(n+1):
                a,b=2*i/n-1,2*j/n-1; rr=(1-abs(a)**6)*(1-abs(b)**6); u=(u0+u1)/2+(u1-u0)/2*a; w=(v0+v1)/2+(v1-v0)/2*b
                v.append(tuple(F(u,w,o)+nrm(u,w,o)*sg*(.0035+h*max(0,rr)**.55)))
        return v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    sh_=mesh_(name+"s",sheet(o),f,"fleece"); so=sh_.modifiers.new("so","SOLIDIFY"); so.thickness=.010; so.offset=0; O=[sh_]; L=[]
    for n,q in enumerate(CELLS):
        v,g=cell(q,o); c=mesh_(name+"c%d"%n,v,g,cm if isinstance(cm,str) else cm[n]); O.append(c); L.append(c)
    if openkey:
        for ob,vs in[(sh_,sheet(1))]+[(c,cell(q,1)[0]) for c,q in zip(L,CELLS)]:
            ob.shape_key_add(name="b"); k=ob.shape_key_add(name="open")
            for p,w in zip(k.data,vs): p.co=w
            for t,x in openkey: k.value=x; k.keyframe_insert("value",frame=fr(t))
    parent(O,e); return e,L
# ---------- people ----------
def anna(name,x,y,rz,spans,coat="tee",z=0,mood="smile",legs="jean"):
    """the woman of the story: T-shirt, bare forearms, a neck you can see, hair in a bun"""
    g=person(name,coat,legs,hair="hair2",shoe="wht",length=.77); H=g["head"]; H.location.z+=.075; r=g["root"]
    parent([cyl("nk",(0,.0,1.56),.050,.17,"skin",.054,n=28,bev=0)],r); parent([ball("bun",(0,-.105,.215),.052,"hair2",seg=20)],H)
    for k in("L","R"):
        for c in g["el"+k].children: c.data.materials[0]=M["skin"]
        for c in g["sh"+k].children:
            if c.name.startswith("ua"): parent([cyl("cf",(0,0,-.262),.061,.03,"teed" if coat=="tee" else coat,n=28)],g["sh"+k])
    r.location=(x,y,z); r.rotation_euler=(0,0,rz); show(g,spans,**{mood:spans}); return g
def sit(g,t,x,y,seat,rz,lean=0):
    r=g["root"]; fx,fy=-math.sin(rz),math.cos(rz); k=-.86*math.sin(lean); rk(r,[(t,(-lean,0,rz))]); lk(r,[(t,(x+fx*k,y+fy*k,seat+.07-.86*math.cos(lean)))])
    for q in("L","R"): g["hip"+q].rotation_euler=(1.5+lean,0,0); g["kn"+q].rotation_euler=(-1.5,0,0)
def rest(g,a=.12):
    for s,k in((-1,"L"),(1,"R")): g["sh"+k].rotation_euler=(.10,-s*a,0); g["el"+k].rotation_euler=(.25,0,0)
def shut(g,spans,opened=()):
    """eyes closed"""
    for o in kids(g["head"]):
        if o.name.startswith(("ey","ep")): visible(o,list(opened) or [(-2,-1)])
    for s in(-1,1): c=curve("lid",[(s*.040+.017*u,.1035-.004*u*u,.112-.007*(1-u*u)) for u in[-1+i/5 for i in range(11)]],.0032,"hair"); c.parent=g["head"]; visible(c,spans)
def nodh(g,L): limb(g,"head",L)
# ---------- rooms ----------
def setroom(i,spans,wall,floor="floorG",key=60,warm=(1,.93,.84),y=1.4,fill=22,w=7,kx=-1.7,kz=2.9,tz=1.1,fz=0):
    x=X(i); e=empty("R%d"%i); parent([box("wa",(x,y+.05,2.5),(w,.1,6.4),wall,0),box("fl",(x,y-2.6,fz-.05),(w,5.4,.1),floor,0)],e)
    visible(e,spans); light("AREA","k%d"%i,(x+kx,y-3.2,kz),(x,0,tz),key,warm,spans,shape="DISK",size=1.1); light("AREA","f%d"%i,(x-kx*1.2,y-3.4,1.7),(x,0,tz),fill,(.72,.84,1),spans,shape="DISK",size=1.8); light("AREA","r%d"%i,(x-kx*.7,y-.35,2.7),(x,-.1,tz+.2),fill*.9,(1,.9,.8),spans,shape="DISK",size=.6)
def only(o,*sp): visible(o,list(sp)); return o
daylight(((0,.38,.9),),(.60,.72,.86))
def clock(name,loc,r,spans,L):
    """wall clock; L=[(second, minutes)]"""
    e=empty(name,loc); P=[cyl("cr",(0,0,0),r,.05,"iro",rot=(PI/2,0,0)),cyl("cw",(0,-.012,0),r*.90,.05,"whitep",rot=(PI/2,0,0),bev=0)]
    for i in range(12): a=i*PI/6; P.append(box("ct",(r*.76*math.sin(a),-.040,r*.76*math.cos(a)),(.012 if i%3 else .022,.004,r*.13),"ink",0,rot=(0,a,0)))
    m=empty("cm"); parent([box("mh",(0,-.046,r*.33),(.020,.006,r*.72),"ink",.002)],m); h=empty("ch"); parent([box("hh",(0,-.042,r*.22),(.026,.006,r*.48),"redl",.002)],h); parent(P+[m,h,cyl("cp",(0,-.05,0),.018,.012,"ink",rot=(PI/2,0,0),n=20,bev=0)],e)
    rk(m,[(t,(0,q*PI/30,0)) for t,q in L],"LINEAR"); rk(h,[(t,(0,q*PI/360+.6,0)) for t,q in L],"LINEAR"); visible(e,spans); return e

# ===== 0  hook: the pad on the shoulders, chamber after chamber gets warm (0 - 3.45) =====
s0=[(0,3.45)]; setroom(0,s0,"bgA",key=62)
order=[4,3,5,10,11,2,6,9,12,1,7,0,8]; cm=[]
for n in range(13): t=.0+.17*order.index(n); glowmat("h%d"%n,[(max(0,t-.02),.0 if n!=4 else .55),(t+.30,1),(3.4,1)]); cm.append("h%d"%n)
g0=anna("A0",0,0,0,s0); rest(g0); P0,_=padmesh("P0",drape,cm); only(P0,*s0); rk(P0,[(0,(0,0,.10)),(1.7,(0,0,-.05)),(3.4,(0,0,.04))]); rk(g0["root"],[(0,(0,0,.10)),(1.7,(0,0,-.05)),(3.4,(0,0,.04))]); nodh(g0,[(0,(.10,0,.25)),(1.6,(0,0,-.30)),(3.3,(-.10,0,.2))])
snd("cloth",.05,.7); snd("breath",1.5,.4)
# ===== 1  no plug, no battery (3.45 - 5.42) =====
s1=[(3.45,5.42)]; x=X(1); setroom(1,s1,"bgB",key=46,kz=2.2,tz=.3,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.4,.08),"honL",.01),*s1)
E1=empty("sock",(x-.02,1.30,.42)); parent([box("so",(0,0,0),(.30,.05,.30),"whitep",.02),cyl("sr",(0,-.028,0),.115,.012,"wht",rot=(PI/2,0,0)),cyl("si",(0,-.030,0),.095,.014,"lgry",rot=(PI/2,0,0)),*[cyl("sh",(q*.042,-.038,0),.013,.01,"ink",rot=(PI/2,0,0),n=20,bev=0) for q in(-1,1)]],E1); only(E1,*s1); E1.location=(x-.16,.75,.62); only(box("sw",(x,.82,.6),(3,.08,1.6),"bgB",0),*s1)
PL=empty("plug",(x-.16,.62,.62)); parent([cyl("pb",(0,0,0),.082,.10,"whitep",rot=(PI/2,0,0)),*[cyl("pp",(q*.042,.08,0),.011,.09,"silv",rot=(PI/2,0,0),n=16,bev=0) for q in(-1,1)],rope("pc",[(0,-.04,0),(0,-.12,-.03),(.02,-.16,-.16),(.10,-.18,-.34),(.24,-.20,-.52)],.017,.017,"whitep")],PL); only(PL,*s1)
lk(PL,[(3.45,(x-.16,.64,.62)),(3.62,(x-.16,.64,.62)),(3.82,(x-.16,.40,.60)),(4.06,(x-.14,.12,.10)),(4.16,(x-.14,.10,.14)),(4.28,(x-.14,.08,.09))]); rk(PL,[(3.45,(0,0,0)),(3.8,(0,0,0)),(4.06,(.9,.3,.4)),(4.28,(1.2,.3,.6))]); snd("unlock",3.68,.8); snd("wood",4.06,1);
BT=empty("bat",(x+.22,.18,0)); parent([cyl("b1",(0,0,.17),.075,.34,"blck"),cyl("b2",(0,0,.27),.0765,.145,"gold"),cyl("b3",(0,0,.352),.026,.03,"silv")],BT); BT.scale=(.78,.78,.78); only(BT,*s1); rk(BT,[(3.45,(0,0,0)),(4.72,(0,0,0)),(5.05,(0,1.42,0)),(5.16,(0,1.36,0)),(5.25,(0,1.42,0))]); lk(BT,[(3.45,(x+.10,.12,0)),(4.72,(x+.10,.12,0)),(5.05,(x+.04,.12,.056)),(5.36,(x+.08,.12,.056))]); snd("wood_light",5.05,1)
# ===== 2  it rusts: a bolt (5.42 - 6.65) and again at 50.75 - 53.72 =====
s2=[(5.42,6.65)]; s2b=[(50.75,53.72)]; x=X(2); setroom(2,s2+s2b,"bgC",key=34,kz=1.9,tz=.25,fill=14,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.4,.08),"dkw",.01),*(s2+s2b)); rustmat("bolt",[(5.42,.10),(5.62,.18),(6.45,1.0)],scale=6)
def bolt(name,m):
    e=empty(name); v=[];f=[]; n=20
    P=[cyl("bh",(0,0,.52),.15,.13,m,n=6,bev=.012),cyl("bs",(0,0,.25),.066,.46,m,n=36,bev=0)]
    tube(v,f,[(.069*math.cos(a),.069*math.sin(a),.03+.022*a/(2*PI)) for a in[2*PI*k/n for k in range(n*15)]],.011,6); P.append(mesh_("bt",v,f,m)); parent(P,e); return e
B2=bolt("BO","bolt"); only(B2,*s2); lk(B2,[(5.42,(x,.0,.045)),(6.6,(x,.0,.045))]); rk(B2,[(5.42,(0,0,-.5)),(6.6,(0,0,.6))],"LINEAR"); only(box("bl",(x,.0,.07),(.44,.34,.14),"honL",.012),*(s2+s2b)); only(cyl("bw",(x,0,.145),.115,.014,"silv",n=40),*(s2+s2b)); snd("metal_light",5.45,.7); snd("sizzle",5.6,.35,dur=.95)
# ===== 3  inside a chamber (6.65 - 9.08) =====
s3=[(6.65,9.08)]; x=X(3); setroom(3,s3,"bgD",key=40,kz=2.3,tz=.1,fill=16,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.6,.08),"honL",.01),*s3)
P3,L3=padmesh("P3",flat,"cellc"); P3.location=(x,.05,.012); only(P3,*s3); lid=L3[4]
u0,u1,v0,v1=CELLS[4]; cc=flat((u0+u1)/2,(v0+v1)/2)+Vector((x,.05,.012)); lid.data.transform(Matrix.Translation(-(cc-P3.location+Vector((0,.045,0))))); lid.location=cc-P3.location+Vector((0,.045,0)); rk(lid,[(6.65,(0,0,0)),(7.25,(0,0,0)),(7.75,(-2.2,0,0)),(9.0,(-2.3,0,0))]); snd("cloth",7.3,1)
rustmat("iron3",[(0,.0)],a=(.20,.205,.22),metal=.6)
def powder(name,c,wx,wy,h,m,n=2600,r=.0021,seed=3):
    """a heap of grains in one mesh"""
    q=random.Random(seed); ico=[(0,0,1),(.89,0,.45),(.28,.85,.45),(-.72,.53,.45),(-.72,-.53,.45),(.28,-.85,.45),(.72,.53,-.45),(-.28,.85,-.45),(-.89,0,-.45),(-.28,-.85,-.45),(.72,-.53,-.45),(0,0,-1)]
    fa=[(0,1,2),(0,2,3),(0,3,4),(0,4,5),(0,5,1),(1,6,2),(2,7,3),(3,8,4),(4,9,5),(5,10,1),(2,6,7),(3,7,8),(4,8,9),(5,9,10),(1,10,6),(11,7,6),(11,8,7),(11,9,8),(11,10,9),(11,6,10)]; v=[];f=[]
    for _ in range(n):
        a,b=q.uniform(-1,1),q.uniform(-1,1); k=(1-abs(a)**4)*(1-abs(b)**4); s=r*q.uniform(.6,1.7); z=h*k*q.uniform(.55,1); B=len(v); v+=[(a*wx+s*p[0]*q.uniform(.7,1.2),b*wy+s*p[1]*q.uniform(.7,1.2),z+s*p[2]) for p in ico]; f+=[tuple(B+i for i in t) for t in fa]
    b=len(v); N=12
    for j in range(N+1):
        for i in range(N+1): a,c_=2*i/N-1,2*j/N-1; v.append((a*wx,c_*wy,h*.72*(1-abs(a)**4)*(1-abs(c_)**4)))
    f+=[(b+j*(N+1)+i,b+j*(N+1)+i+1,b+(j+1)*(N+1)+i+1,b+(j+1)*(N+1)+i) for j in range(N) for i in range(N)]
    o=mesh_(name,v,f,m); o.location=c; return o
pw=only(powder("pw3",cc+Vector((0,0,.004)),.046,.040,.016,"iron3"),*s3)
spn=empty("spoon",(0,0,0)); parent([ball("sb",(0,0,0),.030,"silv",(1,.72,.30),20),rope("sh",[(.024,0,.006),(.08,0,.03),(.20,0,.075)],.0055,.0075,"silv"),powder("ps",(0,0,.006),.021,.014,.010,"iron3",700,.0018,5)],spn); only(spn,*s3); lk(spn,[(6.65,(cc.x+.30,cc.y-.05,.30)),(7.75,(cc.x+.20,cc.y-.05,.22)),(8.15,(cc.x+.018,cc.y-.012,.034)),(8.40,(cc.x+.01,cc.y-.012,.030)),(9.0,(cc.x+.03,cc.y-.05,.105))]); snd("sprinkle",8.2,.9)
# ===== 4  open the pack, air comes in (9.08 - 11.08) =====
s4=[(9.08,11.08)]; x=X(4); setroom(4,s4,"bgE",key=44,kz=2.3,tz=.35,fill=16,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.6,.08),"honL",.01),*s4)
def pouch(name,w,h,t,m,z0=0,op=False):
    v=[];f=[]; nx,nz=16,18
    for s in(-1,1):
        for j in range(nz+1):
            for i in range(nx+1):
                a,b=2*i/nx-1,2*j/nz-1; k=((1-a**4)*(1-(b**6 if not op or b<0 else (.0 if b<.5 else 0))))**.6; v.append((a*w/2,s*(.004+t/2*k),z0+h*j/nz))
    n=(nx+1)*(nz+1); f=[(o+j*(nx+1)+i,o+j*(nx+1)+i+1,o+(j+1)*(nx+1)+i+1,o+(j+1)*(nx+1)+i) for o in(0,n) for j in range(nz) for i in range(nx)]
    o=mesh_(name,v,f,m); q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.003; return o
PO=empty("po",(x,.10,.02)); body=pouch("pob",.40,.44,.13,"foil",0,True); band_=pouch("pol",.404,.13,.137,"foild",.12); parent([body,band_],PO); only(PO,*s4)
ST=pouch("strip",.40,.055,.03,"foil"); ST.location=(x,.10,.462); only(ST,*s4); lk(ST,[(9.08,(x,.10,.462)),(9.30,(x,.10,.462)),(9.62,(x+.20,.02,.60)),(9.95,(x+.55,-.1,.55))]); rk(ST,[(9.08,(0,0,0)),(9.30,(0,0,0)),(9.62,(.3,.9,.2)),(9.95,(.6,1.8,.3))]); snd("paper",9.30,1.3); snd("plastic",9.36,.8)
FP=empty("fold",(x,.10,.10)); parent([box("fb",(0,0,.13),(.31,.055,.30),"fleece",.024,5)]+[ball("fc",((i-1)*.095,-.030,.215+.0),.047,"cellc",(.92,.28,1),20) for i in range(3)]+[ball("fc",((i-1)*.095,-.030,.110),.047,"cellc",(.92,.28,1),20) for i in range(3)],FP); only(FP,*s4); lk(FP,[(9.08,(x,.10,.10)),(9.75,(x,.10,.10)),(10.35,(x,.10,.36)),(11.0,(x,.10,.38))]); snd("cloth",9.85,.8)
for i in range(46):
    a=Q.uniform(-1.5,1.5); r=Q.uniform(.5,.9); o=ball("ox",(0,0,0),Q.uniform(.009,.017),"oxy",seg=12); t=9.72+Q.uniform(0,.75); p=(x+r*math.sin(a),-.25+Q.uniform(-.1,.2),.62+r*math.cos(a)*.7); q=(x+Q.uniform(-.13,.13),.045,.50+Q.uniform(-.06,.20)); lk(o,[(9.08,p),(t,p),(t+.55,q)]); only(o,(9.65,11.08))
snd("wind_soft",9.85,.9,dur=1.2)
# ===== 5  air meets iron: grains turn into rust (11.08 - 13.40) =====
s5=[(11.08,13.40)]; x=X(5); setroom(5,s5,"bgC",key=20,kz=1.7,tz=.1,fill=9,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.6,.08),"dkw",.01),*s5); rustmat("iron5",[(11.08,.05),(11.45,.12),(13.0,1.0)],a=(.36,.37,.40),scale=5)
def rock(n,loc,r,m,seed):
    q=random.Random(seed); o=ball(n,loc,r,m,(q.uniform(.85,1.2),q.uniform(.85,1.2),q.uniform(.75,1)),18)
    for w in o.data.vertices: w.co*=1+.16*math.sin(w.co.x*23/r*.06+seed)*math.cos(w.co.y*31/r*.05+seed*2)+q.uniform(-.018,.018)
    o.rotation_euler=(q.uniform(0,6),q.uniform(0,6),q.uniform(0,6)); return o
GR=[]
for i in range(58):
    a=i*2.399; r=.052*math.sqrt(i); R0=Q.uniform(.055,.085); p=(x+r*math.cos(a),.02+r*math.sin(a)*.9,R0*.8+max(0,.13-.33*r)); GR.append(p); only(rock("gr",p,R0,"iron5",i),*s5)
for i in range(52):
    p=GR[i%len(GR)]; o=ball("ox",(0,0,0),.013,"oxy",seg=12); t=11.08+Q.uniform(0,1.5); s=(p[0]+Q.uniform(-.3,.3),p[1]-Q.uniform(.1,.4),p[2]+Q.uniform(.45,.75)); lk(o,[(11.08,s),(t,s),(t+.42,(p[0],p[1]-.03,p[2]+.05))]); only(o,(11.08,t+.42))
snd("wind_soft",11.1,.6,dur=1.0); snd("sizzle",11.8,.55,dur=1.6)
# ===== 6  about 40 degrees (13.40 - 16.30) =====
s6=[(13.40,16.30)]; x=X(6); setroom(6,s6,"bgA",key=40,kz=2.3,tz=.2,fill=15,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.6,.08),"honL",.01),*s6)
glowmat("g6",[(13.40,.05),(15.2,1)]); P6,_=padmesh("P6",flat,"g6"); P6.location=(x,.02,.31); P6.rotation_euler=(1.05,0,0); only(P6,*s6); only(box("st",(x,.16,.14),(.30,.10,.28),"dkw",.01),*s6)
TH=empty("th",(x,-.20,.0)); parent([ball("tb",(0,0,.075),.055,"redl"),cyl("tg",(0,.012,.33),.036,.48,"glas",n=32,bev=.01),box("tp",(0,.040,.33),(.17,.02,.56),"whitep",.015)]+[box("tk",(.055,.028,.16+.055*i),(.035 if i%2==0 else .02,.004,.006),"ink",0) for i in range(8)],TH); flu=cyl("tf",(0,0,.5),.017,1,"redl",n=24,bev=0); flu.data.transform(Matrix.Translation((0,0,0))); flu.location=(x,-.226,.10); only(TH,*s6); only(flu,*s6)
flu.data.transform(Matrix.Translation((0,0,.5))); flu.parent=TH; flu.location=(0,-.026,.08); TH.scale=(.74,.74,.74); TH.location=(x,-.22,.02); sk(flu,[(13.40,(1,1,.10)),(15.55,(1,1,.36)),(16.2,(1,1,.365))]); snd("sizzle",13.6,.3,dur=2.2); A40=empty("A40",(x+.05,-.24,.34))
# ===== 7  tense neck and shoulders (16.30 - 19.45) =====
s7=[(16.30,19.45)]; x=X(7); setroom(7,s7,"bgF",key=58); sore("teeS",(.10,.46,.50),[(-.12,-.05,1.41),(.12,-.05,1.41),(0,-.11,1.36)],.13,[(16.30,0),(17.2,.25),(17.7,1),(18.1,.45),(18.6,1),(19.4,.6)])
g7=anna("A7",x,0,0,s7,"teeS",mood="frown"); rest(g7); rk(g7["root"],[(16.3,(0,0,.32)),(19.4,(0,0,.20))]); nodh(g7,[(16.3,(0,0,0)),(17.0,(-.20,.18,0)),(17.9,(-.22,-.20,.1)),(18.7,(-.18,.20,-.1)),(19.4,(-.2,0,0))]); ar(g7,"R",[(16.3,(.27,.02,.86)),(16.9,(.085,-.135,1.50)),(17.4,(.10,-.14,1.43)),(17.9,(.085,-.135,1.51)),(18.4,(.10,-.14,1.43)),(18.9,(.085,-.135,1.51)),(19.4,(.10,-.14,1.44))]); snd("cloth",16.8,.7); snd("breath",17.5,.8); snd("cloth",18.3,.5)
# ===== 8  desk (19.45 - 20.93) =====
s8=[(19.45,20.93)]; x=X(8); setroom(8,s8,"bgD",key=60)
D=empty("desk"); parent([box("dt",(x+.36,0,.72),(.75,1.2,.04),"honL",.01)]+[box("dl",(x+.36+a*.33,b*.52,.35),(.05,.05,.70),"iro",.005) for a in(-1,1) for b in(-1,1)]+[box("lb",(x+.28,0,.752),(.25,.36,.018),"silv",.006),box("ls",(x+.455,0,.875),(.012,.36,.24),"silv",.005,rot=(0,.25,0)),box("lx",(x+.447,0,.876),(.006,.33,.21),"scr",0,rot=(0,.25,0)),box("ch",(x-.33,0,.43),(.44,.44,.06),"sofa",.025,4),box("cb",(x-.56,0,.78),(.05,.42,.42),"sofa",.025,4),cyl("cp",(x-.33,0,.21),.03,.42,"iro"),cyl("cf",(x-.33,0,.02),.24,.03,"iro"),lathe("mu",[(.036,0),(.038,.09),(.033,.092)],"redl",(x+.52,-.34,.74))],D); only(D,*s8)
g8=anna("A8",x,0,-PI/2,s8,mood="frown"); sit(g8,19.45,x-.34,0,.46,-PI/2,.34)
for k,sg in(("L",1),("R",-1)): reach(g8,k,[(19.45,(x+.22,sg*.09,.79)),(19.75,(x+.24,sg*.07,.785)),(20.0,(x+.22,sg*.10,.79)),(20.25,(x+.24,sg*.08,.785)),(20.5,(x+.22,sg*.09,.79)),(20.9,(x+.24,sg*.08,.785))])
nodh(g8,[(19.45,(-.42,0,0)),(20.9,(-.62,0,0))]); snd("typing",19.5,1,dur=1.35)
# ===== 9  car (20.93 - 22.30) =====
s9=[(20.93,22.30)]; x=X(9); light("AREA","k9",(x-1.4,-2.4,2.2),(x,0,1.1),46,(1,.94,.86),s9,shape="DISK",size=1.0); light("AREA","f9",(x+1.6,-2.2,1.6),(x,0,1.0),16,(.7,.84,1),s9,shape="DISK",size=1.4)
g9=anna("A9",x,0,PI,s9,mood="frown"); sit(g9,20.93,x,.10,.46,PI,-.06); W9=empty("whl",(x,-.44,.98)); parent([curve("wr",[(.19*math.cos(a),0,.19*math.sin(a)) for a in[2*PI*i/40 for i in range(40)]],.017,"blck",True),box("ws",(0,0,0),(.36,.02,.045),"blck",.008),box("wt",(0,0,-.09),(.045,.02,.18),"blck",.008),cyl("wh",(0,-.005,0),.055,.045,"iro",rot=(PI/2,0,0))],W9); W9.rotation_euler=(-.35,0,0); only(W9,*s9); rk(W9,[(20.93,(-.35,.10,0)),(21.5,(-.35,-.10,0)),(22.2,(-.35,.08,0))])
for k,sg in(("L",1),("R",-1)): reach(g9,k,[(20.93,(x+sg*.185,-.41,1.02)),(21.5,(x+sg*.185,-.41,1.02-sg*.035)),(22.2,(x+sg*.185,-.41,1.02+sg*.03))])
CA=empty("car"); parent([box("st",(x,.42,.92),(.56,.16,.80),"gry",.07,5),box("sh",(x,.40,1.50),(.28,.11,.20),"gry",.045,5),box("dsh",(x,-.66,.76),(1.8,.36,.24),"blck",.05,5),box("ro",(x,.1,2.02),(1.75,1.6,.06),"carb",.03),box("bk",(x,1.0,.90),(1.7,.10,.75),"gry",.05)]+[box("pi",(x+s*.80,.02,1.62),(.07,.09,.92),"carb",.02,rot=(0,s*-.12,0)) for s in(-1,1)]+[box("do",(x+s*.86,.0,.82),(.09,1.7,.72),"carb",.04) for s in(-1,1)],CA); only(CA,*s9)
RD=empty("road9"); parent([box("ra",(x,20,-.1),(6,44,.1),"asph",0),box("rg",(x,20,-.16),(90,60,.1),"grass",0)],RD); only(RD,*s9)
for i in range(14):
    s=-1 if i%2 else 1; T9=empty("tr"); h=Q.uniform(2.0,3.0); parent([cyl("tk",(0,0,h*.3),.12,h*.6,"bark",n=12,bev=0),ball("tf",(0,0,h*.85),h*.36,"foli" if i%3 else "foli2",(1,1,1.2),14)],T9); y0=2.5+i*1.5; xx=x+s*Q.uniform(3.4,5.2); lk(T9,[(20.93,(xx,y0,-.1)),(22.28,(xx,y0+7,-.1))],"LINEAR"); only(T9,*s9)
nodh(g9,[(20.93,(-.05,0,0)),(21.4,(-.12,.22,0)),(22.2,(-.10,-.20,0))]); snd("car_inside",20.95,1.2,dur=1.3)
# ===== 10  moving boxes (22.30 - 23.55) =====
s10=[(22.30,23.55)]; x=X(10); setroom(10,s10,"bgE",key=60); m_("cart",(.56,.36,.18),.85); m_("tape",(.80,.66,.42),.5)
def karton(n,loc,s,rz=0): e=empty(n,loc); parent([box("kb",(0,0,s[2]/2),s,"cart",.006),box("kt",(0,0,s[2]+.001),(s[0]+.002,.06,.004),"tape",0),box("ks",(0,-s[1]/2-.001,s[2]-.06),(.06,.004,.12),"tape",0)],e); e.rotation_euler[2]=rz; return e
for l,s,r in(((x-.55,.85,0),(.6,.5,.45),.1),((x-.52,.86,.452),(.5,.42,.36),-.12),((x+.62,.95,0),(.55,.45,.5),-.1)): only(karton("kr",l,s,r),*s10)
g10=anna("A10",x,0,PI/2+.5,s10,mood="frown"); walk(g10,22.30,23.50,(x+.42,-.02),(x-.36,-.18),arms=False,step="step_wood",vol=.8,seen=(22.3,23.5)); kb=karton("kc",(0,.34,.88),(.50,.36,.36)); kb.parent=g10["root"]; only(kb,*s10); kb2=karton("kd",(0,.34,1.242),(.40,.30,.24),.1); kb2.parent=g10["root"]; only(kb2,*s10)
for k,sg in(("L",-1),("R",1)): ar(g10,k,[(22.30,(sg*.24,.34,.90)),(23.5,(sg*.24,.34,.90))])
snd("breath",22.6,.7)
# ===== 11  T-shirt stays on (23.55 - 25.90) and 12, 13, 14 in the same room =====
s11=[(23.55,25.90)]; s12=[(25.90,27.55)]; s13=[(27.55,29.22)]; s14=[(29.22,33.15)]; x=X(11); setroom(11,s11+s12+s13+s14,"bgD",key=60)
g11=anna("A11",x,0,PI,s11); rest(g11); L_=[(23.55,(-.27,.05,.86)),(24.45,(-.27,.05,.86)),(24.85,(-.10,.215,1.20)),(25.0,(-.10,.165,1.20)),(25.2,(-.10,.215,1.20)),(25.36,(-.10,.165,1.20)),(25.8,(-.10,.172,1.19))]; ar(g11,"R",[(t,(-p[0] if t<24.5 else .06,p[1],p[2])) for t,p in L_]); nodh(g11,[(23.55,(0,0,.2)),(24.4,(-.05,0,-.1)),(24.9,(-.28,0,0)),(25.8,(0,0,0))]); snd("thud_soft",25.0,.6); snd("thud_soft",25.36,.6)
# ===== 12  around the neck (25.90 - 27.55): from behind =====
g12=anna("A12",x,0,0,s12); P12,_=padmesh("P12",drape,"cellc",openkey=[(25.9,1),(27.5,1)]); only(P12,*s12); rk(g12["root"],[(25.9,(0,0,.22)),(27.5,(0,0,.10))]); rk(P12,[(25.9,(-.35,0,.22)),(26.9,(0,0,.17)),(27.5,(0,0,.10))]); lk(P12,[(25.9,(x+.02,-.42,.40)),(26.35,(x,-.24,.30)),(26.95,(x,0,.012)),(27.1,(x,0,-.004)),(27.3,(x,0,0))])
for k,sg in(("L",-1),("R",1)): ar(g12,k,[(25.9,(sg*.30,-.10,1.62)),(26.35,(sg*.31,.0,1.60)),(26.95,(sg*.27,.13,1.36)),(27.45,(sg*.24,.16,1.32))])
nodh(g12,[(25.9,(-.25,0,0)),(26.9,(-.2,0,0)),(27.4,(0,0,0))]); snd("cloth",26.0,.8); snd("cloth",26.95,1.1)
# ===== 13  hook and loop in front (27.55 - 29.22) =====
g13=anna("A13",x,0,PI,s13); P13,_=padmesh("P13",drape,"cellc",openkey=[(27.55,1),(27.8,1),(28.40,0),(29.2,0)]); P13.location=(x,0,0); P13.rotation_euler=(0,0,PI); only(P13,*s13)
tab=empty("tab",(0,0,0)); parent([box("tb",(0,.200,1.262),(.13,.012,.062),"wht",.005,rot=(-.20,0,0)),box("tc",(-.045,.207,1.262),(.030,.010,.066),"gry",.004,rot=(-.20,0,0))],tab); tab.parent=P13; only(tab,(28.02,29.22)); lk(tab,[(28.02,(.16,.05,.0)),(28.45,(.02,.03,0)),(28.60,(0,0,0)),(29.2,(0,0,0))]); snd("zipper",28.42,.9); snd("cloth",27.85,.8); snd("thud_soft",28.6,.8)
for k,sg in(("L",-1),("R",1)): ar(g13,k,[(27.55,(sg*.20,.22,1.24)),(27.8,(sg*.20,.22,1.24)),(28.40,(sg*.085,.24,1.24)),(28.62,(sg*.055,.222,1.255)),(28.85,(sg*.06,.225,1.25)),(29.18,(sg*.15,.24,1.10))])
nodh(g13,[(27.55,(-.30,0,0)),(28.7,(-.32,0,0)),(29.15,(0,0,0))])
# ===== 14  30 minutes (29.22 - 33.15) =====
g14=anna("A14",x-.10,0,PI,s14,mood="smile"); rest(g14); glowmat("g14",[(29.22,0),(30.9,.03),(32.9,1)]); P14,_=padmesh("P14",drape,"g14"); P14.location=(x-.10,0,0); P14.rotation_euler=(0,0,PI); only(P14,*s14); tb14=box("t14",(0,.200,1.262),(.13,.012,.062),"wht",.005,rot=(-.20,0,0)); tb14.parent=P14; only(tb14,*s14)
ar(g14,"L",[(29.22,(-.27,.05,.86)),(29.45,(-.15,.24,1.30)),(29.75,(-.15,.21,1.30)),(30.0,(-.15,.235,1.30)),(30.3,(-.15,.21,1.30)),(30.9,(-.27,.05,.86))]); nodh(g14,[(29.22,(-.25,0,.2)),(30.2,(-.28,0,.2)),(30.9,(.05,0,-.55)),(32.2,(.05,0,-.5)),(33.0,(0,0,0))])
CK=clock("CK",(x+.36,1.33,1.98),.27,s14,[(29.22,0),(30.35,0),(32.9,30),(33.1,30)]); snd("clock",30.5,1); snd("clock",31.3,1); snd("clock",32.1,1); snd("breath",32.7,.5)
# ===== 15  sleeping with it? no (33.15 - 36.33) =====
s15=[(33.15,36.33)]; s17=[(39.15,40.60)]; x=X(12); NB=s15+s17
LY=[]
def bed(x,spans):
    e=empty("bed"); parent([box("bf",(x,-.55,.16),(1.30,2.3,.32),"dkw",.02),box("bm",(x,-.55,.41),(1.22,2.2,.20),"wht",.06,5),box("hb",(x,.64,.62),(1.40,.07,1.0),"dkw",.02),ball("pl",(x,.31,.56),.32,"wht",(1.05,.70,.24),28)],e); visible(e,spans)
    v=[];f=[]; nx,ny=26,26
    for j in range(ny+1):
        for i in range(nx+1):
            a,b=2*i/nx-1,j/ny; body_=math.exp(-(a/.60)**4); v.append((x+a*.68,-1.72+b*1.43,.545+.31*body_*min(1,b*5+.7)-.12*abs(a)**16+.010*math.sin(a*17+b*7)+.012*math.sin(b*23+a*5)))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; d=mesh_("duvet",v,f,"duv"); q=d.modifiers.new("s","SOLIDIFY"); q.thickness=.05; visible(d,spans)
setroom(12,NB,"bgC","flw",key=0,fill=0,tz=.6); bed(x,NB)
def lie(g,x):
    LY.append(g); g["root"].location=(x,-1.33,.625); g["root"].rotation_euler=(PI/2,0,PI)
for n,sp_,e in(("nl",[(33.15,35.50),(39.15,40.60)],1),("dl",[(35.50,36.33)],0)):
    if e: light("AREA",n,(x-1.8,-1.6,2.8),(x,-.1,.6),58,(.50,.64,1),sp_,shape="DISK",size=1.6); light("AREA",n+"2",(x+1.6,-1.0,2.2),(x,-.1,.6),24,(.5,.65,1),sp_,shape="DISK",size=1.0)
    else: light("AREA",n,(x-1.3,-1.5,2.4),(x,-.1,.6),40,(1,.86,.62),sp_,shape="DISK",size=.9); light("AREA",n+"2",(x+1.6,-1.0,2.2),(x,-.1,.6),26,(1,.9,.8),sp_,shape="DISK",size=1.2)
g15=anna("A15",x,0,PI,[(33.15,35.50)]); lie(g15,x); rest(g15); shut(g15,[(33.15,35.50)]); glowmat("g15",[(33.15,.8),(34.0,1),(34.8,.8),(35.5,1)]); P15,_=padmesh("P15",drape,"g15"); P15.location=(x,-1.33,.625); P15.rotation_euler=(PI/2,0,PI); only(P15,*s15); rk(g15["head"],[(33.15,(0,0,-.35)),(35.4,(0,0,-.25))]); snd("breath",33.6,1); snd("breath",34.7,.9)
g15b=anna("A15b",x,0,PI,[(35.50,36.33)],mood="open"); lie(g15b,x); rest(g15b); rk(g15b["head"],[(35.50,(0,0,-.25)),(35.72,(-.28,0,.0)),(36.3,(-.30,0,.05))]); snd("click",35.50,1.6); snd("cloth",35.62,.9)
# ===== 16  skin: gentle heat burns after hours (36.33 - 39.15) and 18 the T-shirt goes between (40.60 - 41.90) =====
s16=[(36.33,39.15)]; s18=[(40.60,41.90)]; x=X(13); setroom(13,s16+s18,"bgE",key=40,kz=2.0,tz=.2,fill=15,fz=-.6); only(box("tb",(x,.35,-.04),(3,2.6,.08),"honL",.01),*(s16+s18))
sore("skinS",(.76,.47,.34),[(0,0,.045)],.21,[(36.33,.0),(37.0,.15),(38.3,1),(39.1,1)],red=(.80,.035,.02),e=.12,fab=False)
def skinblock(n,m,sp): e=empty(n,(x,.02,0)); parent([box("s1",(0,0,.05),(.62,.50,.10),"flesh",.012),box("s2",(0,0,.135),(.622,.502,.07),"fat",.012),box("s3",(0,0,.215),(.625,.505,.09),m,.022,5)],e); visible(e,sp); return e
SK=skinblock("SK","skinS",s16); skinblock("SK2","skinp",s18)
def patch(n,m,sp):
    e=empty(n); P=[box("pf",(0,0,.012),(.42,.34,.024),"fleece",.010,4)]
    for i in(-1,1): P.append(ball("pc",(i*.098,0,.026),.090,m,(.95,1.45,.32),28))
    parent(P,e); visible(e,sp); return e
glowmat("g16",[(36.33,.6),(37.2,1),(39.1,1)]); PA=patch("PA","g16",s16); lk(PA,[(36.33,(x,.02,.262)),(37.55,(x,.02,.262)),(38.15,(x+.05,.10,.56)),(39.1,(x+.06,.12,.60))]); rk(PA,[(36.33,(0,0,0)),(37.55,(0,0,0)),(38.15,(.55,.25,0)),(39.1,(.62,.28,0))]); snd("sizzle",36.5,.35,dur=1.1); snd("cloth",37.6,.9)
glowmat("g18",[(0,.9)]); PB=patch("PB","g18",s18); lk(PB,[(40.60,(x,.02,.60)),(41.12,(x,.02,.52)),(41.45,(x,.02,.300)),(41.55,(x,.02,.306)),(41.85,(x,.02,.300))])
v=[];f=[]; nx=30
for j in range(nx+1):
    for i in range(nx+1): a,b=2*i/nx-1,2*j/nx-1; v.append((a*.40,b*.33,.010*math.sin(a*9+b*3)*abs(a)**2-.05*max(0,abs(a)-.80)*5*.6-.05*max(0,abs(b)-.80)*5*.5))
SH=mesh_("shirt",v,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nx) for i in range(nx)],"tee"); SH.modifiers.new("s","SOLIDIFY").thickness=.010; only(SH,*s18); lk(SH,[(40.60,(x-.62,.02,.40)),(41.02,(x+.01,.02,.33)),(41.18,(x,.02,.276)),(41.85,(x,.02,.276))]); snd("cloth",40.7,1); snd("thud_soft",41.45,.8)
# ===== 17  never asleep: the pad waits on the night stand (39.15 - 40.60) =====
g17=anna("A17",X(12),0,PI,s17); lie(g17,X(12)); rest(g17); shut(g17,s17); rk(g17["head"],[(39.15,(0,0,.30)),(40.5,(0,0,.38))]); xb=X(12); glowmat("g17",[(39.15,.8),(40.5,.15)])
NS=empty("ns17"); parent([box("n1",(xb+.98,.18,.28),(.50,.48,.56),"dkw",.012),box("n2",(xb+.98,-.07,.40),(.42,.02,.18),"plk",.008),cyl("n3",(xb+.98,-.09,.40),.016,.03,"brass",rot=(PI/2,0,0),n=20)],NS); only(NS,*s17)
P17,_=padmesh("P17",flat,"g17"); P17.scale=(.86,.86,.86); only(P17,*s17); lk(P17,[(39.15,(xb+.96,.10,.98)),(39.42,(xb+.97,.14,.585)),(39.52,(xb+.97,.14,.60)),(39.62,(xb+.97,.14,.585)),(40.5,(xb+.97,.14,.585))]); rk(P17,[(39.15,(.5,.2,.3)),(39.42,(.05,0,.15)),(39.62,(0,0,.12)),(40.5,(0,0,.12))]); snd("bag_drop",39.42,.6); snd("breath",39.9,1)
# ===== 19  look every hour (41.90 - 44.02) =====
s19=[(41.90,44.02)]; x=X(14); setroom(14,s19,"bgB",key=60); g19=anna("A19",x-.08,0,PI,s19); rest(g19); glowmat("g19",[(0,.9)]); P19,L19=padmesh("P19",drape,"g19",openkey=[(41.9,0),(42.35,0),(42.75,.75),(43.4,.75),(43.8,.1)]); P19.location=(x-.08,0,0); P19.rotation_euler=(0,0,PI); only(P19,*s19)
ar(g19,"L",[(41.9,(-.24,.12,1.10)),(42.35,(-.07,.235,1.25)),(42.75,(-.20,.24,1.27)),(43.4,(-.20,.24,1.27)),(43.8,(-.09,.235,1.25))]); nodh(g19,[(41.9,(0,0,0)),(42.4,(-.30,0,.35)),(43.4,(-.34,0,.45)),(43.95,(.02,0,0))]); clock("CK2",(x+.37,1.33,1.98),.27,s19,[(41.9,0),(43.9,60)]); snd("clock",42.0,.9); snd("cloth",42.45,.9); snd("clock",43.0,.9); snd("cloth",43.5,.7); snd("clock",43.85,.9)
# ===== 20  ask the doctor first (44.02 - 47.94) =====
s20=[(44.02,47.94)]; x=X(15); setroom(15,s20,"wmo","tile",key=64); g20=anna("A20",x+.33,0,PI/2+.55,s20,mood="smile"); rest(g20)
dc=person("DOC","coatw","gry",hair="hair",glasses=True,tie="sblu",mus=False); dc["root"].location=(x-.36,0,0); dc["root"].rotation_euler=(0,0,-PI/2-.50); show(dc,s20,smile=s20)
cb=empty("clip",(0,0,0)); parent([box("cb1",(0,0,0),(.21,.016,.29),"dkw",.005),box("cb2",(0,-.011,-.010),(.18,.004,.24),"papr",0),box("cb3",(0,-.014,.128),(.08,.012,.028),"silv",.004)]+[box("cl",(.012,-.015,.07-.035*i),(.12,.002,.006),"ink",0) for i in range(5)],cb); cb.parent=dc["root"]; cb.location=(-.02,.33,1.15); cb.rotation_euler=(.55,0,0); only(cb,*s20); dc["head"].location.z+=.055; dn=cyl("nk",(0,0,1.55),.050,.15,"skin",.054,n=28,bev=0); dn.parent=dc["root"]; only(dn,*s20)
ar(dc,"L",[(44.02,(-.12,.31,1.08)),(47.9,(-.12,.31,1.08))]); ar(dc,"R",[(44.02,(.12,.30,1.12)),(44.6,(.05,.29,1.21)),(44.9,(.09,.29,1.18)),(45.3,(.03,.29,1.17)),(45.8,(.08,.29,1.14)),(46.4,(.22,.42,1.34)),(47.0,(.24,.44,1.38)),(47.8,(.22,.42,1.34))])
nodh(dc,[(44.02,(-.30,0,0)),(45.9,(-.32,0,0)),(46.35,(0,0,0)),(46.8,(-.18,0,0)),(47.1,(.03,0,0)),(47.4,(-.16,0,0)),(47.8,(0,0,0))]); nodh(g20,[(44.02,(0,0,0)),(45.0,(-.1,.08,0)),(46.9,(0,0,0)),(47.3,(-.18,0,0)),(47.7,(0,0,0))]); snd("pen",44.7,1); snd("pen",45.4,.9); snd("paper",46.1,.6)
ar(g20,"R",[(44.02,(.27,.05,.86)),(44.3,(.27,.05,.86)),(44.9,(.07,.20,1.28)),(46.0,(.07,.20,1.28)),(46.8,(.27,.05,.86))])
PS=empty("poster"); parent([box("p1",(x+.02,1.37,1.92),(.44,.02,.44),"whitep",.01),box("p2",(x+.02,1.355,1.92),(.10,.012,.30),"green",.005),box("p3",(x+.02,1.354,1.92),(.30,.012,.10),"green",.005)],PS); only(PS,*s20)
# ===== 21  into the bin (47.94 - 50.75) =====
s21=[(47.94,50.75)]; x=X(16); setroom(16,s21,"bgF","tile",key=56,tz=.4); BN=empty("bin",(x,0,0)); parent([lathe("b1",[(.19,0),(.20,.012),(.235,.50),(.247,.505),(.247,.525),(.232,.525),(.225,.50),(.192,.03),(.01,.03)],"gry",n=64),cyl("bp",(0,-.21,.03),.05,.03,"iro",rot=(PI/2,0,0))],BN); only(BN,*s21)
LD=empty("lid",(x,.235,.53)); parent([lathe("l1",[(.250,0),(.250,.03),(.18,.07),(.01,.085)],"iro",(0,-.235,0),n=64)],LD); only(LD,*s21); rk(LD,[(47.94,(0,0,0)),(48.5,(0,0,0)),(48.95,(-1.75,0,0)),(50.10,(-1.75,0,0)),(50.38,(0,0,0)),(50.44,(-.06,0,0)),(50.50,(0,0,0))]); snd("latch",48.5,1); snd("metal_plate",50.38,.8)
P21,_=padmesh("P21",flat,"cellc"); P21.scale=(.78,.78,.78); only(P21,(47.94,50.75)); sk(P21,[(47.94,(.78,.78,.78)),(49.25,(.78,.78,.78)),(49.62,(.52,.74,.78)),(50.7,(.52,.74,.78))]); lk(P21,[(47.94,(x-.02,.0,1.13)),(49.1,(x,0,1.10)),(49.35,(x,0,1.02)),(49.84,(x,0,.30)),(49.95,(x,0,.265)),(50.7,(x,0,.265))]); rk(P21,[(47.94,(PI/2,.12,0)),(48.6,(PI/2,-.08,0)),(49.1,(PI/2,.02,0)),(49.86,(PI/2-.1,.1,.2))]); snd("bag_drop",49.84,1); HA=hand("HA","skin",.9); only(HA,(47.94,50.0)); lk(HA,[(47.94,(x+.135,-.03,1.285)),(49.05,(x+.155,-.03,1.255)),(49.25,(x+.19,-.05,1.30)),(49.9,(x+.75,-.1,1.42))]); rk(HA,[(47.94,(0,-.25,0)),(49.9,(0,-.25,0))])
# ===== 22  the iron is stiff now (50.75 - 53.72) =====
x=X(2); rustmat("boltr",[(0,1.0)],scale=6); B3=bolt("BR","boltr"); only(B3,*s2b); lk(B3,[(50.75,(x,0,.045)),(53.6,(x,0,.045))]); rk(B3,[(50.75,(0,0,.45)),(53.6,(0,0,.45))])
WR=empty("wr",(0,0,.52)); parent([plate("wp",[[(.24*math.cos(a),.24*math.sin(a)) for a in[math.radians(35+290*i/24) for i in range(25)]]+[(.17*math.cos(a),.17*math.sin(a)) for a in[math.radians(325-290*i/24) for i in range(25)]]],.055,"silv",(0,0,0),.006),box("wh",(-.44,0,0),(.46,.085,.045),"silv",.012)],WR); WR.parent=B3; only(WR,*s2b); rk(WR,[(50.75,(0,0,.0)),(51.2,(0,0,.0)),(51.45,(0,0,.10)),(51.62,(0,0,-.02)),(51.9,(0,0,.11)),(52.05,(0,0,-.02)),(52.35,(0,0,.12)),(52.5,(0,0,0)),(53.6,(0,0,.02))])
for t in(51.4,51.86,52.31): snd("creak",t,1.1)
for i in range(26):
    o=rock("fl",(0,0,0),Q.uniform(.006,.012),"boltr",i+90); t=51.4+.46*(i%3)+Q.uniform(0,.1); a=Q.uniform(0,6.28); p=(x+.13*math.cos(a),-.13*abs(math.sin(a)),.48); lk(o,[(50.75,p),(t,p),(t+.32,(p[0]+Q.uniform(-.08,.08),p[1]-.05,.148)),(53.7,(p[0]+Q.uniform(-.08,.08),p[1]-.05,.148))]); only(o,(t,53.72))
# ===== 23  the neck moves again (53.72 - 56.1) =====
s23=[(53.72,57)]; x=X(17); setroom(17,s23,"bgA",key=62); g23=anna("A23",x,0,0,s23); rk(g23["root"],[(53.72,(0,0,.06)),(56.0,(0,0,-.10))])
nodh(g23,[(53.72,(0,0,.1)),(54.2,(0,.30,.5)),(54.75,(-.15,0,0)),(55.25,(0,-.30,-.6)),(55.8,(.05,0,-.95)),(56.1,(.05,0,-1.0))])
for k,sg in(("L",-1),("R",1)): ar(g23,k,[(53.72,(sg*.27,.03,.86)),(54.4,(sg*.40,-.02,.95)),(55.2,(sg*.42,-.05,1.0)),(56.0,(sg*.30,.02,.87))])
snd("breath",53.9,1); snd("cloth",54.6,.6); snd("step_wood",55.4,.4)
for g in LY:
    for s_,k in((-1,"L"),(1,"R")): g["sh"+k].rotation_euler=(-.16,-s_*.06,0); g["el"+k].rotation_euler=(.05,0,0)
# ---------- camera ----------
a=X
shots([
 (0,(.10,-1.34,1.78),(0,0,1.47),(-.06,-1.18,1.72),(0,0,1.46)),
 (CT[0],(a(1)+.05,-1.05,.62),(a(1)+.02,.2,.30),(a(1)-.02,-.92,.56),(a(1)+.03,.2,.28)),
 (CT[1],(a(2)-.08,-1.02,.82),(a(2),0,.29),(a(2)+.05,-.86,.74),(a(2),0,.30)),
 (CT[2],(a(3)+.02,-.66,.66),(a(3),-.06,.0),(a(3)+.03,-.44,.29),(a(3)+.005,-.155,.02)),
 (CT[3],(a(4)-.10,-.92,.70),(a(4),.1,.33),(a(4)+.05,-.82,.76),(a(4),.1,.38)),
 (CT[4],(a(5)-.10,-.86,.62),(a(5),0,.09),(a(5)+.06,-.62,.50),(a(5),0,.08)),
 (CT[5],(a(6)-.14,-1.05,.56),(a(6)+.01,0,.27),(a(6)+.04,-.90,.50),(a(6)+.02,0,.29)),
 (CT[6],(a(7)-.10,-1.30,1.66),(a(7)+.01,0,1.36),(a(7)+.04,-1.10,1.62),(a(7)+.01,0,1.38)),
 (CT[7],(a(8)+.10,-2.05,1.30),(a(8)-.01,0,.93),(a(8)+.04,-1.88,1.26),(a(8)-.01,0,.95)),
 (CT[8],(a(9)-.12,-1.95,1.42),(a(9),0,1.14),(a(9)+.04,-1.78,1.40),(a(9),0,1.16)),
 (CT[9],(a(10)-.05,-2.35,1.15),(a(10)+.06,0,.96),(a(10)-.08,-2.20,1.15),(a(10)-.10,0,.98)),
 (CT[10],(a(11)-.12,-1.50,1.50),(a(11),0,1.28),(a(11)+.04,-1.36,1.46),(a(11),0,1.28)),
 (CT[11],(a(11)+.25,-1.75,1.92),(a(11),0,1.42),(a(11)+.10,-1.42,1.80),(a(11),0,1.36)),
 (CT[12],(a(11)-.10,-1.42,1.52),(a(11),0,1.36),(a(11)+.02,-1.20,1.46),(a(11),0,1.36)),
 (CT[13],(a(11)+.02,-1.86,1.56),(a(11)+.02,0,1.50),(a(11)-.03,-1.62,1.55),(a(11)+.02,0,1.49)),
 (CT[14],(a(12)+.12,-1.00,2.08),(a(12),.06,.66),(a(12)+.02,-.72,1.84),(a(12),.10,.68)),
 (CT[15],(a(13)-.12,-1.10,.92),(a(13),0,.24),(a(13)+.03,-1.02,.90),(a(13)+.01,0,.29)),
 (CT[16],(a(12)+.50,-1.72,2.20),(a(12)+.60,.05,.56),(a(12)+.56,-1.55,2.10),(a(12)+.60,.05,.58)),
 (CT[17],(a(13)+.12,-1.10,.86),(a(13),0,.27),(a(13)+.02,-.98,.80),(a(13),0,.25)),
 (CT[18],(a(14)-.02,-1.80,1.56),(a(14)+.03,0,1.49),(a(14)+.02,-1.58,1.54),(a(14)+.03,0,1.48)),
 (CT[19],(a(15)-.04,-2.02,1.52),(a(15),0,1.38),(a(15)+.04,-1.82,1.50),(a(15),0,1.38)),
 (CT[20],(a(16)-.16,-1.72,1.25),(a(16),0,.62),(a(16)+.05,-1.52,1.22),(a(16),0,.52)),
 (CT[21],(a(2)-.12,-1.14,.98),(a(2)-.07,0,.31),(a(2)+.0,-1.0,.90),(a(2)-.05,0,.31)),
 (CT[22],(a(17)+.08,-1.30,1.68),(a(17),0,1.36),(a(17)-.03,-1.18,1.64),(a(17),0,1.40)),
],END)
cut_holds(CT)
finish(END,{"T40":(A40,(0,0,0)),"TEE":(g11["root"],(-.26,.10,1.18)),"MIN":(CK,(-.12,0,-.34)),"STD":(bpy.data.objects["CK2"],(-.12,0,-.34)),"PULV":(P3,(.05,-.22,.05)),"MUL":(BN,(-.16,-.25,.36))})
