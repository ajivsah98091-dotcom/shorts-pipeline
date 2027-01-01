"""Things for mythical_Minds 07 (one grain): mist() one colour of the air for the whole scene, trees with leaves that let the sun through, people() = thousands of copies for no memory,
vessel (Akshaya Patra), grain, heap, leaf plate, rishi's disciples with faces, Krishna with a real back (sitting / walking), Draupadi with open hair, Durvasa from behind, cosmos() = a body full of stars."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from hanuman3d import *
import lib3d,myth3d,nature3d,parts,squirrel3d,vanar3d,hanuman3d
visible=lib3d.visible=myth3d.visible=nature3d.visible=parts.visible=squirrel3d.visible=vanar3d.visible=hanuman3d.visible=visible_j
ss=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
def kf(o,t,**k):
    for p,v in k.items(): setattr(o,p,v); o.keyframe_insert(p,frame=1+t*FPS)
def ekey(o,L):
    for t,v in L: o.data.energy=v; o.data.keyframe_insert("energy",frame=1+t*FPS)
def ar(name,loc,tgt,e,col,spans,sx=1.2,sy=1.2,L=None):
    o=light("AREA",name,loc,tgt,e,col,spans,shape="RECTANGLE",size=sx,size_y=sy)
    if L: ekey(o,L)
    return o
def pt(name,loc,e,col,spans,r=.05,L=None):
    o=light("POINT",name,loc,(loc[0],loc[1],loc[2]-1),e,col,spans,shadow_soft_size=r)
    if L: ekey(o,L)
    return o
# ---------- air ----------
def mist(K_,skip=()):
    """K_=[(second,colour,amount per metre)], jumps at a cut. LAST step before finish(): every material gets the same air"""
    g=bpy.data.node_groups.new("MIST","ShaderNodeTree"); g.interface.new_socket("S",in_out="INPUT",socket_type="NodeSocketShader"); g.interface.new_socket("S",in_out="OUTPUT",socket_type="NodeSocketShader"); N=g.nodes; L=g.links.new
    gi,go=N.new("NodeGroupInput"),N.new("NodeGroupOutput"); cd=N.new("ShaderNodeCameraData"); mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; ex=N.new("ShaderNodeMath"); ex.operation="EXPONENT"; su=N.new("ShaderNodeMath"); su.operation="SUBTRACT"; su.inputs[0].default_value=1; em=N.new("ShaderNodeEmission"); mx=N.new("ShaderNodeMixShader"); lp=N.new("ShaderNodeLightPath"); m2=N.new("ShaderNodeMath"); m2.operation="MULTIPLY"
    L(cd.outputs["View Distance"],mu.inputs[0]); L(mu.outputs[0],ex.inputs[0]); L(ex.outputs[0],su.inputs[1]); L(su.outputs[0],m2.inputs[0]); L(lp.outputs["Is Camera Ray"],m2.inputs[1]); L(m2.outputs[0],mx.inputs[0]); L(gi.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],go.inputs[0])
    for t,c,k in K_:
        em.inputs[0].default_value=(*c,1); em.inputs[0].keyframe_insert("default_value",frame=fr(t)); mu.inputs[1].default_value=-k; mu.inputs[1].keyframe_insert("default_value",frame=fr(t))
    const(g)
    for m in bpy.data.materials:
        if not m.node_tree or m.name in skip: continue
        N2=m.node_tree.nodes; out=next((n for n in N2 if n.type=="OUTPUT_MATERIAL"),None)
        if not out or not out.inputs[0].links: continue
        src=out.inputs[0].links[0].from_socket; q=N2.new("ShaderNodeGroup"); q.node_tree=g; m.node_tree.links.new(src,q.inputs[0]); m.node_tree.links.new(q.outputs[0],out.inputs[0])
# ---------- materials ----------
def leafmat(n,c,tr=.55):
    m=M[n]=bpy.data.materials.new(n); m.use_nodes=True; N,L=nodes(m); N.clear(); o=N.new("ShaderNodeOutputMaterial"); d=N.new("ShaderNodeBsdfDiffuse"); t=N.new("ShaderNodeBsdfTranslucent"); x=N.new("ShaderNodeMixShader"); x.inputs[0].default_value=tr; oi=N.new("ShaderNodeObjectInfo"); hs=N.new("ShaderNodeHueSaturation"); mr=N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value=.72; mr.inputs["To Max"].default_value=1.25; L(oi.outputs["Random"],mr.inputs["Value"]); L(mr.outputs[0],hs.inputs["Value"]); hs.inputs["Color"].default_value=(*c,1); L(hs.outputs[0],d.inputs[0]); L(hs.outputs[0],t.inputs[0]); L(d.outputs[0],x.inputs[1]); L(t.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0]); return m
leafmat("lfA",(.15,.30,.035)); leafmat("lfB",(.26,.36,.035)); leafmat("lfC",(.09,.22,.04)); leafmat("grA",(.20,.33,.05),.4); leafmat("banL",(.10,.34,.05),.25)
rockmat("gnd",(.40,.25,.13),(.25,.145,.07),(.15,.20,.045),1.1,.03,-.02); rockmat("barkT",(.30,.19,.11),(.13,.075,.045),(.12,.20,.05),3.0,.05,.25); rockmat("slabS",(.56,.47,.38),(.36,.29,.23),None,3.0,.012); rockmat("hillg",(.46,.37,.16),(.33,.26,.11),None,.5,.04)
bump(m_("copper",(.80,.27,.10),.26,Metallic=1.0),38,.16,.004,"noise"); m_("copperD",(.20,.065,.028),.62,Metallic=.35); m_("brassV",(.95,.58,.18),.24,Metallic=1.0)
m_("rice",(.94,.90,.80),.42,Subsurface_Weight=.25,Subsurface_Radius=(.01,.008,.006),Subsurface_Scale=.6); m_("riceG",(.96,.92,.82),.36,Subsurface_Weight=.2,Emission_Color=(1,.86,.55,1),Emission_Strength=.12); m_("plateL",(.24,.27,.07),.6); m_("plateR",(.42,.30,.10),.7); bump(m_("straw",(.62,.43,.17),.95),40,.8,.02); m_("dust",(.72,.52,.33),.9); m_("dhG",(1,.7,.3),1,Emission_Color=(1,.55,.16,1),Emission_Strength=5)
for n_,c_ in dict(rbA=(.88,.30,.03),rbB=(.80,.42,.06),rbC=(.70,.17,.03),rbD=(.80,.66,.42)).items(): fabric_(n_,c_)
m_("skD0",(.42,.22,.12),.5,Subsurface_Weight=.08); m_("skD1",(.56,.32,.19),.5,Subsurface_Weight=.08); m_("skD2",(.30,.15,.08),.5,Subsurface_Weight=.08); m_("beardG",(.55,.52,.48),.8)
parts.m_("flO",(.05,.01,0),.9,Emission_Color=(1,.13,.004,1),Emission_Strength=.75); parts.m_("flI",(.05,.02,0),.9,Emission_Color=(1,.40,.03,1),Emission_Strength=1.4)
m_("haloN",(1,.8,.4),1,Emission_Color=(1,.62,.22,1),Emission_Strength=1.5); m_("ringM",(1,.7,.3),1,Emission_Color=(1,.60,.20,1),Emission_Strength=3.2); m_("tearM",(.16,.42,.70),.04,Coat_Weight=1,Emission_Color=(.15,.5,.9,1),Emission_Strength=.22); m_("wetM",(.075,.030,.016),.03,Coat_Weight=1)
# ---------- copies ----------
def people(name,child,P,spans):
    """child (one object) stands on every point of P, all in one object that moves as a whole"""
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P],[],[]); o=bpy.data.objects.new(name,me); C.objects.link(o); child.parent=o; child.location=(0,0,0); o.instance_type="VERTS"; o.show_instancer_for_render=False; visible(o,spans); return o
# ---------- forest ----------
def tree(seed,h=9.0,r=.24,lm=("lfA","lfB","lfC"),n=150,size=.34,cl=15,spread=2.5):
    q=random.Random(seed); e=empty("tr"); P=[]; a=q.uniform(0,6.28); T=[(.25*math.sin(a+k*.9)*k/5,.25*math.cos(a+k*.7)*k/5,h*.72*k/6) for k in range(7)]; P.append(rope("tk",T,r,r*.45,"barkT"))
    for k in range(5): b=2*PI*k/5+q.random(); P.append(rope("rt",[(0,0,.45),(r*1.1*math.cos(b),r*1.1*math.sin(b),.14),(r*3*math.cos(b),r*3*math.sin(b),-.08)],r*.42,r*.1,"barkT"))
    top=Vector(T[-1]); CL=[]
    for k in range(cl):
        b=k*2.4; rr=spread*(.25+.75*((k+.5)/cl)**.6)*q.uniform(.75,1.1); c=top+Vector((rr*math.cos(b),rr*math.sin(b),q.uniform(-.5,2.6)*(1.25-rr/spread*.7))); CL.append(c)
        if k%2: s=Vector(T[4]) if k%4==1 else Vector(T[5]); P.append(rope("br",[tuple(s),tuple(s.lerp(c,.5)+Vector((0,0,.25))),tuple(c)],r*.34,r*.08,"barkT"))
    for mi,m in enumerate(lm):
        v=[];f=[]
        for k,c in enumerate(CL):
            if k%len(lm)!=mi: continue
            for i in range(n):
                d=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,.72))); d=d.normalized()*(q.random()**.45)*1.02; p=c+d; u=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,.5))).normalized(); w=u.cross(Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1)))).normalized(); s=size*q.uniform(.6,1.15); b=len(v); v+=[tuple(p-u*s*.5),tuple(p+w*s*.24),tuple(p+u*s*.5),tuple(p-w*s*.24)]; f.append((b,b+1,b+2,b+3))
        P.append(mesh_("lv",v,f,m))
    parent(P,e); return bake("TREE%d"%seed,e)
def tuft(seed,h=.24,n=16,m="grA",w=.010,rad=.10):
    q=random.Random(seed); v=[];f=[]
    for i in range(n):
        a=q.uniform(0,6.28); r=rad*q.random(); x,y=r*math.cos(a),r*math.sin(a); l=h*q.uniform(.5,1.1); le=q.uniform(.1,.6); b=len(v); d=Vector((math.cos(a),math.sin(a),0)); t=Vector((-d.y,d.x,0))*w
        for k in range(4): u=k/3; p=Vector((x,y,0))+d*le*l*u*u+Vector((0,0,l*u*(1-.25*u*le))); v+=[tuple(p-t*(1-u*.9)),tuple(p+t*(1-u*.9))]
        f+=[(b+2*k,b+2*k+1,b+2*k+3,b+2*k+2) for k in range(3)]
    return mesh_("tuft",v,f,m)
# ---------- vessel, rice, leaf plate ----------
VPRO=[(.0001,0),(.10,.004),(.17,.030),(.245,.090),(.290,.165),(.302,.225),(.290,.290),(.245,.352),(.195,.385),(.176,.405),(.172,.430),(.182,.452),(.212,.474),(.224,.480),(.226,.492),(.214,.496)]
VIN=[(.200,.486),(.172,.462),(.160,.436),(.163,.405),(.182,.375),(.232,.342),(.276,.285),(.287,.225),(.275,.165),(.232,.100),(.160,.045),(.09,.022),(.0001,.018)]
def vessel(name):
    """Akshaya Patra: hammered copper, belly .60 wide, .50 high, really hollow; foot at the origin"""
    e=empty(name); n=96; P=[]
    def ring(prof,m): return strip_mesh("vr",[[(r*math.cos(a),r*math.sin(a),z) for a in[2*PI*i/n for i in range(n+1)]] for r,z in prof],m,0)
    P+=[ring(crom_(VPRO),"copper"),ring(crom_([VPRO[-1]]+VIN),"copperD")]
    P+=[curve("vb",[(r*math.cos(a),r*math.sin(a),z) for a in[2*PI*i/n for i in range(n)]],w,"brassV",True) for r,z,w in((.3005,.246,.0055),(.299,.204,.0055),(.1745,.418,.006))]
    for i in range(28): a=2*PI*i/28; P.append(ball("vd",(.3035*math.cos(a),.3035*math.sin(a),.225),.0095,"brassV",seg=10))
    for i in range(20):   # lotus leaves on the shoulder and the foot
        a=2*PI*i/20
        for z0,r0,z1,r1,s in((.262,.3005,.338,.262,1),(.188,.2995,.085,.240,1)):
            L=[]; 
            for k in range(13):
                u=k/12; w=.040*math.sin(PI*u**.75)*s; zz=z0+(z1-z0)*u; rr=rat(zz)+.0015
                L.append([(rr*math.cos(a+x*w/rr),rr*math.sin(a+x*w/rr),zz) for x in(-1,1)])
            P.append(rope("vl",[L[k][0] for k in range(0,13,2)]+[L[k][1] for k in range(12,-1,-2)],.0034,.0034,"brassV"))
    parent(P,e); return e
def crom_(Q): return [(p[0],p[2]) for p in crom([(r,0,z) for r,z in Q],4)]
def rat(z):
    for (a,b),(c,d) in zip(VPRO,VPRO[1:]):
        if b<=z<=d: return a+(c-a)*(z-b)/max(1e-6,d-b)
    return .2
def grainmesh(L_=1.0,m="rice",seg=20,name="grain"):
    """one grain of cooked rice, length L_, lies along x, slightly bent, a little groove"""
    v=[];f=[]; n=seg; k_=14
    for j in range(k_+1):
        t=.5-.5*math.cos(PI*j/k_); x=(t-.5); r=.172*(max(0,1-abs(2*t-1)**2.3))**.5*(1-.16*(t-.5)); zc=-.10*(2*x)**2*.8
        for i in range(n): a=2*PI*i/n; g=1-.07*math.exp(-((a-PI/2)/.25)**2); v.append((L_*x,L_*r*1.06*math.cos(a)*g,L_*(zc+r*.90*math.sin(a)*g)))
    f=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for j in range(k_) for i in range(n)]; o=mesh_(name,v,f,m); return o
def heap(R0,H0,n,L_=.030,seed=1,m="rice"):
    """heap of rice, foot at the origin"""
    q=random.Random(seed); e=empty("hp"); g=grainmesh(L_,m,8); me=g.data; bpy.data.objects.remove(g); fz=lambda r:H0*(1-min(1,r/R0)**1.9); P=[strip_mesh("hc",[[(r*math.cos(a),r*math.sin(a),max(0,fz(r)-.35*L_*.4)) for a in[2*PI*i/40 for i in range(41)]] for r in[R0*(1-j/16) for j in range(17)]],m,0)]
    for i in range(n):
        r=R0*1.03*q.random()**.5; a=q.uniform(0,6.28); o=inst("g",me,(r*math.cos(a),r*math.sin(a),fz(r)+L_*q.uniform(.02,.12))); o.rotation_euler=(q.uniform(-.5,.5),q.uniform(-.5,.5),q.uniform(0,6.28)); P.append(o)
    parent(P,e); return bake("HEAP%d"%seed,e)
def leafplate(R0=.17,seed=1,m="plateL"):
    """patravali: a plate of leaves pinned together"""
    q=random.Random(seed); e=empty("lp"); P=[]
    for i in range(9):
        a=2*PI*i/9; rows=[]
        for j in range(13):
            t=j/12; r=R0*(.02+1.0*t); w=R0*.46*math.sin(PI*min(1,.12+.88*t))**.7*(1 if j<12 else .25); z=.030*(t**2.4)+.0035*(i%2)+.002*q.random()*0
            rows.append([(r*math.cos(a)-w*u*math.sin(a),r*math.sin(a)+w*u*math.cos(a),z+.010*abs(u)*t+.002) for u in(-1,-.5,-.06,0,.06,.5,1)])
        P.append(strip_mesh("pl",rows,m if i%3 else "plateR",.003)); P.append(curve("pv",[(R0*t*math.cos(a),R0*t*math.sin(a),.030*(t**2.4)+.008) for t in(.05,.3,.6,.95)],.0016,"plateR"))
    parent(P,e); return bake("LPL%d"%seed,e)
# ---------- people ----------
def topknot(hair="jata",beard=None,face=True,skin="skD0",i=0):
    hp=[ball("h",(0,.005,.10),.105,skin,(.92,1,1.12)),ball("hr",(0,-.022,.125),.117,hair,(1,1.02,1.06)),ball("bun",(0,-.03,.262),.050,hair,(1,1,1.1)),lathe("bd",[(.040,.222),(.048,.228),(.040,.234)],"bowm",(0,-.03,0),n=16)]+[ball("er",(s*.098,.0,.092),.022,skin,(.5,1,1.3),12) for s in(-1,1)]
    if face:
        hp+=[ball("nz",(0,.108,.088),.019,skin,(.9,1.0,1.15),12)]+[curve("ey",[(s*(.018+.042*k/6),.101-.012*(k/6),.112-.007*math.sin(PI*k/6)) for k in range(7)],.0040,"ink") for s in(-1,1)]+[curve("eb",[(s*(.016+.048*k/6),.103-.014*(k/6),.136+.008*math.sin(PI*k/6)) for k in range(7)],.0048,hair) for s in(-1,1)]+[lathe("tl",[(.001,-.001),(.006,0),(.001,.002)],"cream",(0,.113,.140),rot=(-PI/2,0,0),n=10)]
        if beard: hp+=[ball("be",(0,.070,.008),.062,beard,(1.0,.72,1.25),14),ball("be2",(0,.072,-.055),.036,beard,(1,.7,1.7),12)]
        else: hp+=[curve("mo",[(.022*math.sin(u),.101-.004*abs(u),.048-.006*math.cos(u)) for u in[-1+k/4 for k in range(9)]],.0035,"dred")]
    return hp
def sash(rb,w_=.13):
    """the cloth that lies over the left shoulder, close to the body, front and back"""
    o=[]
    for s in(1,-1):
        R_=[]
        for j in range(13):
            w=-.05+1.20*j/12; R_.append([(x:=(-.165+.33*w)+w_*(u-.5)*.72,s*(.67*math.sqrt(max(0,.212**2-min(abs(x),.20)**2))+.012+(.012 if s>0 else .004)*math.sin(max(0,min(1,w))*PI)),1.455-.43*w+w_*(u-.5)) for u in[k/6 for k in range(7)]])
        o.append(strip_mesh("sh",R_,rb,.006))
    return o
def disciple(i,arms_="fold",face=True,long_=True,low=False):
    """a young hermit, bare shoulder, robe to the ankles, front +y; returns a baked mesh"""
    rb=("rbA","rbB","rbC","rbA","rbD","rbB")[i%6]; sk=("skD0","skD1","skD2","skD1")[i%4]; g=figure("ds",sk,sk,"none_",shoe=sk); e=g["root"]; reskin(e,sk); parent([o for o in topknot("jata" if i%5!=4 else "beardG",("jata",None,"beardG",None,"jata")[i%5],face,sk,i)],g["head"])
    P=[lathe("sk",[(.250,.06),(.256,.07),(.236,.35),(.208,.65),(.190,.90),(.178,1.02)],rb,sy=.80,n=36),*sash(rb)]; parent(P,e)
    A={"fold":((-.022,.27,1.28),(.022,.27,1.28)),"side":((-.27,.05,.84),(.27,.05,.84)),"carry":((-.10,.24,1.08),(.10,.24,1.08)),"belly":((-.10,.22,1.03),(.10,.22,1.03)),"up":((-.10,.16,1.86),(.10,.16,1.86))}[arms_]
    for k,t in zip("LR",A): x=ik(k,t); g["sh"+k].rotation_euler=x[0]; g["el"+k].rotation_euler=(x[1],0,0)
    return bake("DS%d%s"%(i,arms_),e)
def fitsash(T_,rb,s=1,w_=.15):
    """cloth from the left shoulder to the right hip that lies exactly on the body (rays onto the torso), s=1 front, -1 back"""
    from mathutils.bvhtree import BVHTree
    bvh=BVHTree.FromPolygons([v.co.copy() for v in T_.data.vertices],[tuple(p.vertices) for p in T_.data.polygons]); R_=[]
    for j in range(29):
        w=j/28; L=[]
        for k in range(13):
            u=k/12-.5; x=-.155+.30*w+w_*u*.80; z=1.475-.50*w+w_*u*.70; y=None
            for q in(1,.9,.8,.7,.6,.5,.3):
                h=bvh.ray_cast(Vector((x*q,s*1.0,z)),Vector((0,-s,0)))
                if h[0]: y=h[0].y; break
            L.append([x,y if y is not None else .0,z+.006*math.sin(u*14+w*5)])
        R_.append(L)
    for _ in range(3):   # calm it
        R_=[[[p[0],(p[1]*2+R_[max(0,j-1)][k][1]+R_[min(28,j+1)][k][1]+L[max(0,k-1)][1]+L[min(12,k+1)][1])/6,p[2]] for k,p in enumerate(L)] for j,L in enumerate(R_)]
    return strip_mesh("sh",[[(p[0],p[1]+s*(.019+.005*math.sin((k/12-.5)*22+j*.25)),p[2]) for k,p in enumerate(L)] for j,L in enumerate(R_)],rb,.005)
def beard3(H,i):
    """three beards that leave the mouth free: 0 short, 1 long, 2 white"""
    m=("jata","jata","beardG")[i]; P=[ball("be",(0,.056,-.014),.060,m,(1.12,.78,(.85,1.0,1.0)[i]),20)]+[ball("bs",(s*.072,.040,.030),.030,m,(.60,1,1.7),14) for s in(-1,1)]+[rope("mu",[(s*.004,.113,.063),(s*.024,.109,.064),(s*.046,.092,.050),(s*.058,.078,.030)],.0085,.004,m) for s in(-1,1)]
    if i: P.append(ball("bl",(0,.070,-.075 if i==1 else -.065),.040,m,(1,.7,1.9 if i==1 else 1.5),18))
    parent(P,H)
def hermit(name,sk,rb,beard=None,walk_=False,big=.62):
    """a hermit for near pictures: organic back and arms, bare belly g["bel"] that can grow, robe, head with topknot; walk_=True has short robe and legs with knees (hipL, knL ..). Arms: arms(g,..,b=big)"""
    g=muscles(name,sk,big,"bowm",("flat","flat")); e=g["root"]; H=g["head"]; H.location=(0,0,1.550); parent(topknot("jata",beard,False,sk),H); d,h=dhoti(rb,.225 if walk_ else .250,.46 if walk_ else .10,1.0,.045 if walk_ else .05,19); P=[d,strip_mesh("hm",h,"rbC" if rb!="rbC" else "rbB",.004)]; 
    for v in g["torso"].data.vertices:   # flat chest of a thin man
        if v.co.z>1.16 and v.co.y>.095: v.co.y=.095+(v.co.y-.095)*.22
    P.append(fitsash(g["torso"],rb,-1 if walk_ else 1)); B=ball("bel",(0,.03,1.06),.165,sk,(1.02,.86,1.05),40); parent(P+[B],e); g["bel"]=B
    if walk_:
        f=figure(name+"f",sk,sk,"none_",shoe=sk); reskin(f["root"],sk)
        for k in("hipL","hipR"): f[k].parent=e; g[k]=f[k]
        g["knL"],g["knR"]=f["knL"],f["knR"]; [bpy.data.objects.remove(o) for o in reversed(kids(f["root"]))]
    return g
def openhair(H,hair="jata",L_=.62,n=17,seed=2):
    q=random.Random(seed); h=empty("OH",(0,-.03,.08)); P=[ball("hr",(0,.010,.045),.121,hair,(1.0,1.02,1.08))]
    for i in range(n):
        u=-1+2*i/(n-1); x=.118*math.sin(u*1.45); y=-.118*math.cos(u*1.45)+.02; l=L_*(1-.22*abs(u))*q.uniform(.92,1.05); P.append(rope("st",[(x*.8,y*.8,.10),(x*1.06,y*1.02,.0),(x*1.15,y*1.06-.02,-.16),(x*1.12+.012*math.sin(i*2),y*1.0-.055,-l*.62),(x*.92+.02*math.sin(i*3),y*.9-.065,-l)],.0235,.005,hair))
    parent(P,h); h.parent=H; return h
def draupadi(name):
    """from behind: open hair, simple red sari of the years in the forest, flowers for jewels; front +y"""
    g=lady(name,"sariR","goldp","blouseG",False,False)
    for o in list(g["head"].children):
        if o.name.split(".")[0] in("hr","bun"): bpy.data.objects.remove(o)
    g["hair"]=openhair(g["head"]); return g
def krishna2(name="KR",sit=True,jewel=True):
    """Krishna from behind with a real back; sit=True sits cross-legged, root = the seat"""
    F="skinB"; g=muscles(name,F,.88,"goldm",("flat","flat")); e=g["root"]; H=g["head"]
    hp=[sculpt("hd",[el((0,.0,.075),.108,(.95,1.02,1.12)),el((0,.0,-.01),.072)],F,.008,3),ball("hr",(0,-.018,.095),.1215,"jata",(1.0,1.04,1.08))]
    q=random.Random(4)
    for j in range(4):
        for i in range(7):
            a=-1.25+i*2.5/6+.18*(j%2); r=.108+.018*min(j,2); x,y,z=r*math.sin(a),-r*math.cos(a)*.98-.016*j*.6,.045-.072*j; c=[]
            for k in range(15): t=k/14*2*PI*1.25; rr=.030*(1-.35*k/14); c.append((x+rr*math.cos(t+i)*math.cos(a)*.95,y+rr*math.cos(t+i)*math.sin(a)*.95-.012,z+rr*math.sin(t+i)))
            hp.append(rope("cu",c,.0165,.010,"jata")); hp.append(ball("cb",(x*.93,y*.93,z),.034,"jata",seg=12))
    hp+=[lathe("cr",[(.114,.110),(.132,.116),(.136,.138),(.128,.158),(.130,.19),(.134,.225),(.124,.265),(.096,.305),(.066,.335),(.070,.345),(.044,.372),(.022,.392),(.026,.405),(.004,.43)],"goldm",sy=1.04,n=48)]+[plate("lf",[[(-.026,0),(-.032,.034),(0,.095),(.032,.034),(.026,0)]],.008,"goldm",(.133*math.cos(a),.138*math.sin(a),.150),.002,rot=(PI/2-.05,0,a+PI/2)) for a in[k*PI/5+.1 for k in range(10)]]+[ball("gm",(.136*math.cos(a),.141*math.sin(a),.128),.010,"dred" if i%2 else "tG",seg=10) for i,a in enumerate([k*PI/9 for k in range(18)])]
    hp+=[ball("er",(s*.104,.004,.065),.022,F,(.5,1,1.35),14) for s in(-1,1)]+[lathe("ek",[(.010,-.030),(.024,-.016),(.012,0)],"goldm",(s*.113,.004,.040),n=16) for s in(-1,1)]
    pf=feather(.40); pf.location=(.050,-.080,.20); pf.rotation_euler=(.10,.30,0); hp.append(pf); g["feather"]=pf; parent(hp,H)
    P=[]
    for i in range(40):
        a=2*PI*i/40; bk=math.cos(a)>0; x=.185*math.sin(a); z=1.515-.215*(1+math.cos(a))/2 if bk else 1.40-.42*(-math.cos(a))**1.2; y=(-.155-.030*math.cos(a)) if bk else .17; y=y if abs(math.cos(a))>.25 else (-.155 if bk else .05); P.append(ball("gl",(x,y,z),.027,"petal" if i%3 else "marig",(1,1,1),10))
    P+=[strip_mesh("shw",[[((-.235+.47*i/22)*(1-.10*math.sin(PI*w)),-.168-.060*math.sin(w*PI*.9)*(1-(i/11-1)**2*.55)-.014*math.sin(i*1.3+w*4)*(.35+w),1.375-.50*w*(.45+.55*math.sin(PI*i/22))-.10*math.sin(PI*i/22)) for i in range(23)] for w in[j/16 for j in range(17)]],"pita",.007)]
    P+=[lathe("bt",[(.165,.945),(.188,.950),(.194,.975),(.190,1.000),(.166,1.008)],"goldm",sy=.80,n=56)]
    fl=empty("flu",(.03,-.205,1.03)); fl.rotation_euler=(0,1.15,0); parent([cyl("fl",(0,0,0),.0150,.60,"bowm",n=20)]+[lathe("fb",[(.0155,-.02),(.019,-.015),(.019,.015),(.0155,.02)],"goldm",(0,0,z),n=18) for z in(-.27,-.10,.12,.27)]+[ball("ts",(0,0,-.32-.03*k),.014,"dred",seg=8) for k in range(3)],fl); P.append(fl); parent(P,e)
    if sit:
        Q=[sculpt("lg",[el((0,-.01,.855),.212,(1.06,.90,.62))]+[x for s in(-1,1) for x in(tb([(s*.08,.0,.86),(s*.26,.10,.875),(s*.44,.23,.862)],[.118,.112,.098]),el((s*.44,.23,.862),.096),tb([(s*.44,.23,.860),(s*.22,.36,.825),(-s*.04,.40+.02*s,.815)],[.090,.080,.062]))],"pita",.012,4)]+[ball("ft",(-s*.12,.41,.80),.05,F,(1.7,.9,.7)) for s in(-1,1)]; parent(Q,e)
        inner=empty(name+"S")
        for o in list(e.children): o.parent=inner
        inner.parent=e; inner.location=(0,0,-.735); g["inner"]=inner
    else:
        d,h=dhoti("pita",.215,.12,.98,.060,19); L_=[d,strip_mesh("hm",h,"goldm",.004)]
        for s,k in((-1,"L"),(1,"R")): q_=empty(name+"lg"+k,(s*.115,0,.52)); parent(leg(F,s,"goldm",1.05),q_); g["leg"+k]=q_; L_.append(q_)
        parent(L_,e)
    return g
def drape(rb,L_=1.0,F_=1.0):
    """a long cloth over the left shoulder: begins on the chest, goes over the shoulder, falls down the back in soft folds"""
    Q=crom([(-.13,.155,1.22),(-.15,.145,1.38),(-.165,.06,1.525),(-.165,-.09,1.500),(-.14,-.185,1.33),(-.10,-.185,1.12),(-.06,-.205,1.12-.32*L_),(-.03,-.235,1.12-.68*L_)],5); R_=[]; n=len(Q)-1
    for j,p in enumerate(Q):
        w=j/n; hw=.060+.135*ss((w-.38)/.45)+.02*(w<.3); R_.append([(p[0]+hw*u,p[1]+(.045*u*u if p[1]<-.1 else 0)+.011*F_*math.sin(u*9+w*3)*(.5+w)*(1 if p[1]>0 else -1),p[2]-(.035*u if .15<w<.45 else 0)+.012*math.sin(u*6+1)*(w>.9)) for u in[-1+i/9 for i in range(19)]])
    return strip_mesh("shw",R_,rb,.006)
def durvasa(name="DV"):
    """the sage from behind: heap of matted hair, saffron robe, prayer beads, long staff in the right hand"""
    F="skinN"; g=muscles(name,F,.84,"bowm",("flat","hold")); e=g["root"]; H=g["head"]; q=random.Random(9)
    hp=[sculpt("hd",[el((0,.0,.075),.108,(.95,1.02,1.12)),el((0,.0,-.01),.072)],F,.008,3),ball("hr",(0,-.018,.100),.123,"jataD",(1.0,1.04,1.08))]
    for i in range(15): u=-1+2*i/14; x=.118*math.sin(u*1.5); y=-.118*math.cos(u*1.5)+.01; l=.55*(1-.25*abs(u))*q.uniform(.85,1.1); hp.append(rope("dl",[(x*.7,y*.8,.15),(x*1.05,y*1.05,.04),(x*1.25,y*1.15-.02,-.12),(x*1.3+q.uniform(-.02,.02),y*1.1-.06,-l*.6),(x*1.15+q.uniform(-.03,.03),y-.055,-l)],.024,.012,"jataD" if i%3 else "jataE"))
    for k in range(4): hp.append(curve("kn",[((.066-.012*k)*math.cos(a),-.03+(.066-.012*k)*math.sin(a),.215+.040*k+.010*math.sin(2*a)) for a in[2*PI*j/24 for j in range(24)]],.027-.003*k,"jataD" if k%2 else "jataE",True))
    hp+=[ball("kt",(0,-.03,.37),.036,"jataD",(1,1,1.2))]+[ball("rb",(.080*math.cos(a),-.03+.080*math.sin(a),.195),.012,"bowm",seg=8) for a in[k*PI/9 for k in range(18)]]+[ball("er",(s*.106,.004,.070),.022,F,(.5,1,1.35),14) for s in(-1,1)]; parent(hp,H)
    d,h=dhoti("rbA",.235,.05,1.0,.075,21); P=[d,strip_mesh("hm",h,"rbC",.004)]
    for s in(-1,1): P.append(box("sd",(s*.115,.06,.018),(.085,.25,.022),"bowm",.008)); P.append(ball("ft",(s*.115,.07,.045),.045,F,(.95,2.2,.62),14)); P.append(cyl("kb",(s*.115,.135,.05),.010,.05,"bowm",n=12))
    P+=[drape("rbA",1.0)]
    P+=[ball("ml",(.170*math.sin(a),-.170*math.cos(a)*(1 if math.cos(a)>0 else .9),1.50-.10*(1+math.cos(a))/2-.30*max(0,-math.cos(a))),.017,"bowm",seg=8) for a in[i*PI/18 for i in range(36)]]; parent(P,e); return g
m_("jataD",(.20,.125,.075),.85); m_("jataE",(.30,.20,.125),.85)
def staff(name="ST",L_=1.95):
    """foot at the origin"""
    e=empty(name); q=random.Random(2); parent([rope("sf",[(.010*q.uniform(-1,1),.010*q.uniform(-1,1),L_*k/8) for k in range(9)],.021,.019,"bowm"),ball("kn",(0,0,L_),.038,"bowm",(1,1,1.2)),lathe("fr",[(.018,0),(.025,.004),(.025,.06),(.021,.064)],"bronze",n=20)]+[lathe("sb",[(.021,-.014),(.027,-.01),(.027,.01),(.021,.014)],"dred",(0,0,z),n=16) for z in(1.62,1.68)],e); return e
# ---------- a body full of stars ----------
def cosmos(n,L_):
    """L_=[(second, 0 dark .. 1 the whole sky)]; calm gold rim"""
    m=M[n]=bpy.data.materials.new(n); m.use_nodes=True; N,L=nodes(m); N.clear(); out=N.new("ShaderNodeOutputMaterial"); em=N.new("ShaderNodeEmission"); tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(1,1.778,1); L(tc.outputs["Window"],mp.inputs[0]); kf_=mp.inputs["Location"]
    for t,v in((L_[0][0],(0,0,0)),(L_[-1][0]+3,(.10,.07,0))): kf_.default_value=v; kf_.keyframe_insert("default_value",frame=fr(t))
    nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=3.2; nz.inputs["Detail"].default_value=9; nz.inputs["Roughness"].default_value=.62; nz.inputs["Distortion"].default_value=.7; L(mp.outputs[0],nz.inputs["Vector"]); rp=N.new("ShaderNodeValToRGB"); E_=rp.color_ramp.elements; E_[0].position=.30; E_[0].color=(.004,.006,.035,1); E_[1].position=.80; E_[1].color=(1,.62,.25,1)
    for p,c in((.46,(.020,.030,.17)),(.56,(.14,.06,.42)),(.66,(.62,.16,.45))): k=E_.new(p); k.color=(*c,1)
    L(nz.outputs[0],rp.inputs[0]); cur=rp.outputs[0]
    for sc,th,st in((16,.10,3.2),(34,.13,2.0),(64,.16,1.1)):
        vo=N.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=sc; L(mp.outputs[0],vo.inputs["Vector"]); mr=N.new("ShaderNodeMapRange"); mr.interpolation_type="SMOOTHSTEP"; mr.inputs["From Min"].default_value=th; mr.inputs["From Max"].default_value=.0; mr.inputs["To Max"].default_value=st; L(vo.outputs["Distance"],mr.inputs["Value"]); ad=N.new("ShaderNodeMix"); ad.data_type="RGBA"; ad.blend_type="ADD"; ad.inputs[0].default_value=1; L(cur,ad.inputs[6]); cc=N.new("ShaderNodeCombineColor"); [L(mr.outputs[0],cc.inputs[i]) for i in range(3)]; L(cc.outputs[0],ad.inputs[7]); cur=ad.outputs[2]
    mu=N.new("ShaderNodeMix"); mu.data_type="RGBA"; mu.inputs[6].default_value=(.010,.009,.022,1); L(cur,mu.inputs[7])
    for t,v in L_: mu.inputs[0].default_value=v; mu.inputs[0].keyframe_insert("default_value",frame=fr(t))
    lw=N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.30; pw_=N.new("ShaderNodeMath"); pw_.operation="POWER"; pw_.inputs[1].default_value=2.6; L(lw.outputs["Facing"],pw_.inputs[0]); rm=N.new("ShaderNodeMix"); rm.data_type="RGBA"; rm.inputs[7].default_value=(1.5,.72,.22,1); L(pw_.outputs[0],rm.inputs[0]); L(mu.outputs[2],rm.inputs[6]); L(rm.outputs[2],em.inputs[0]); em.inputs[1].default_value=1.15; L(em.outputs[0],out.inputs[0]); return m
def paintall(e,m):
    for o in kids(e):
        if o.type in("MESH","CURVE","META","FONT") and o.data.materials: o.data=o.data.copy(); [o.data.materials.__setitem__(i,M[m]) for i in range(len(o.data.materials))]

def faster():
    """a third less render time, same look (2027-01-01): call before finish()"""
    c=S.cycles; c.use_light_tree=False; c.caustics_reflective=c.caustics_refractive=False
    for m in bpy.data.materials:
        for n in(m.node_tree.nodes if m.node_tree else []):
            if n.type=="TEX_NOISE" and n.inputs["Detail"].default_value>4: n.inputs["Detail"].default_value=4
