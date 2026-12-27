"""10k 24 They paid cash for rat tails. Sets: Hanoi street (x 0, wall y=3), sewer cut (x SW), office (x OF), farm (x FA)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
from mathutils import Euler
END=46.5; SW,OF,FA=60,120,200; WY=3.0; YC=1.0; PI=math.pi
C_=[0,2.93,4.50,7.78,9.35,12.5,14.62,16.70,18.55,20.30,21.08,23.42,25.10,27.05,28.33,30.75,34.13,36.22,37.95,38.70,39.55,40.60,42.25,43.65,46.6]
def sp(i,j=None): return [(C_[i],C_[(i if j is None else j)+1])]
EV=sp(10,13); DAYST=[(0,4.5),(7.78,12.5),(16.7,21.08),(28.33,34.13),(40.6,46.6)]
# ---------- materials ----------
bump(m_("yel1",(.86,.52,.12),.9),40,.12); bump(m_("och",(.66,.30,.12),.9),40,.12); bump(m_("crm",(.80,.68,.48),.9),40,.12); bump(m_("mint",(.36,.52,.42),.9),40,.12)
m_("shg",(.02,.22,.13),.55); m_("shg2",(.03,.30,.18),.55); m_("wht",(.86,.83,.76),.6); m_("irn",(.02,.022,.025),.5,Metallic=.5)
for n,c in dict(fur=(.20,.155,.13),fur2=(.29,.20,.13),fur3=(.15,.145,.165)).items(): bump(m_(n,c,.85,Sheen_Weight=.5),60,.5,.01)
m_("furl",(.62,.50,.40),.85); m_("pink",(.86,.36,.33),.5); m_("eyew",(.93,.93,.90),.2,Coat_Weight=1.0); m_("blk",(.008,.008,.01),.1,Coat_Weight=1.0); m_("band",(.95,.80,.62),.7)
m_("au",(1.0,.52,.03),.28,Metallic=.35,Emission_Color=(1,.50,.02,1),Emission_Strength=.28); m_("aud",(.80,.36,.01),.4,Emission_Color=(1,.40,.01,1),Emission_Strength=.12)
fabric_("suit",(.84,.82,.76)); fabric_("brown",(.24,.13,.07)); fabric_("indigo",(.05,.08,.20)); fabric_("olive",(.22,.25,.12)); bump(m_("straw",(.72,.52,.24),.85),90,.5); m_("mus",(.10,.05,.02),.8)
bump(m_("dirt",(.46,.33,.21),.95),30,.5,.006)
for i,c in enumerate([(.56,.20,.11),(.64,.25,.14),(.50,.17,.10),(.68,.31,.19)]): bump(m_("br%d"%i,c,.7),60,.3)
m_("watr",(.015,.20,.34),.05,Coat_Weight=1.0,Emission_Color=(.01,.30,.50,1),Emission_Strength=.12); m_("wtop",(.55,.85,.95),.2,Emission_Color=(.4,.8,1,1),Emission_Strength=.4); bump(M["watr"],9,.5,.02)
m_("lea1",(.42,.13,.04),.5); m_("lea2",(.06,.20,.30),.5); m_("lea3",(.50,.05,.05),.5); m_("bulb",(1,.85,.55),.4,Emission_Color=(1,.62,.25,1),Emission_Strength=9)
bump(m_("thatch",(.55,.38,.17),.95),40,1,.03); m_("bamb",(.62,.55,.20),.5); m_("bamb2",(.48,.46,.16),.5); bump(m_("rice",(.30,.52,.08),.8),30,.8,.02); bump(m_("rice2",(.20,.42,.07),.8),30,.8,.02); m_("padw",(.35,.52,.60),.08,Coat_Weight=1.0); bump(m_("hill1",(.12,.30,.10),.95),2.5,1,.3); bump(m_("hill2",(.16,.33,.24),.95),2,1,.3)
m_("barnd",(.16,.09,.05),.9); M["plk"]=wood("plk",(.42,.26,.14),(.28,.16,.08),2); m_("dkin",(.05,.035,.025),1); m_("shade_",(.02,.02,.025),1)
bump(m_("offw",(.42,.55,.46),.9),40,.1); m_("pap",(.88,.82,.66),.8); m_("sky_",(.75,.88,1),.6,Emission_Color=(.75,.88,1,1),Emission_Strength=1.6)
# ---------- tools ----------
def visible(o,spans):
    """like the kit, but touching spans are joined and a second call replaces the first one"""
    J_=[]
    for a,b in sorted(spans):
        if J_ and a<=J_[-1][1]+.01: J_[-1][1]=max(b,J_[-1][1])
        else: J_.append([a,b])
    for q in kids(o):
        if q.animation_data and q.animation_data.action:
            for l in q.animation_data.action.layers:
                for st in l.strips:
                    for cb in st.channelbags:
                        for fc in list(cb.fcurves):
                            if fc.data_path=="hide_render": cb.fcurves.remove(fc)
    kit3d.visible(o,J_)
import lib3d; lib3d.visible=visible
def bake(name,root):
    """one mesh out of an empty with all its children (then copies are nearly free)"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); inv=root.matrix_world.inverted(); v=[];f=[];mi=[];ms=[]
    for o in kids(root):
        if o.type not in("MESH","CURVE","FONT"): continue
        ev=o.evaluated_get(dg); me=ev.to_mesh(); T=inv@o.matrix_world; b=len(v); v+=[tuple(T@q.co) for q in me.vertices]
        mm=[s.material for s in o.material_slots] or [None]
        for p in me.polygons:
            m=mm[min(p.material_index,len(mm)-1)]
            if m not in ms: ms.append(m)
            f.append(tuple(b+i for i in p.vertices)); mi.append(ms.index(m))
        ev.to_mesh_clear()
    for o in kids(root): bpy.data.objects.remove(o)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); [me.materials.append(m) for m in ms]
    for p,k in zip(me.polygons,mi): p.material_index=k; p.use_smooth=True
    return me
def inst(name,me,loc,rz=0,s=1,rx=0,ry=0):
    o=bpy.data.objects.new(name,me); C.objects.link(o); o.location=loc; o.rotation_euler=(rx,ry,rz); o.scale=(s,s,s); return o
def rk(o,L,kind="SINE"): keys(o,"rotation_euler",L,kind)
def lk(o,L,kind="SINE"): keys(o,"location",L,kind)
def sk(o,L,kind="SINE"): keys(o,"scale",[(t,(v,v,v) if isinstance(v,(int,float)) else v) for t,v in L],kind)
def tube(v,f,P,r,n=6,r1=None):
    b=len(v); N=len(P); P=[Vector(p) for p in P]; u=None
    for i,p in enumerate(P):
        d=(P[min(i+1,N-1)]-P[max(i-1,0)]).normalized()
        if u is None: u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0)))
        u=(u-d*u.dot(d)).normalized(); w=d.cross(u); q=r+((r1 if r1 is not None else r)-r)*i/(N-1)
        v+=[tuple(p+u*q*math.cos(a)+w*q*math.sin(a)) for a in [2*PI*k/n for k in range(n)]]
    for i in range(N-1):
        for k in range(n): j=(k+1)%n; f.append((b+i*n+k,b+i*n+j,b+(i+1)*n+j,b+(i+1)*n+k))
    f+=[tuple(b+k for k in range(n))[::-1],tuple(b+(N-1)*n+k for k in range(n))]
def mesh_(name,v,f,m):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update(); o=link(bpy.data.objects.new(name,me),m); smooth(o); return o
def rope(name,P,r,r1,m="au"):
    v=[];f=[]; tube(v,f,crom(P,8),r,10,r1); return mesh_(name,v,f,m)
# ---------- the rat: +x is forward, about 1 long; pose by the empties ----------
def rat(name,fur="fur",tail=True,plaster=False,bald=False):
    r={}; root=empty(name); body=empty(name+"B",(-.10,0,.36)); 
    P=[lathe("rb",[(.02,-.36),(.17,-.33),(.28,-.24),(.345,-.10),(.36,.06),(.335,.22),(.27,.36),(.20,.46),(.06,.53)],fur,n=28,rot=(0,PI/2,0)),ball("be",(.06,0,-.075),.30,"furl",(1.05,.90,.98),20)]
    hd=empty(name+"H",(.52,0,.17)); H=[lathe("rh",[(.02,-.19),(.13,-.17),(.20,-.07),(.205,.03),(.165,.14),(.105,.25),(.055,.33),(.012,.355)],fur,n=24,rot=(0,PI/2,0)),ball("no",(.355,0,.005),.048,"pink",seg=14),ball("mz",(.22,0,-.055),.105,"furl",(1.15,.95,.7),16),box("te",(.285,0,-.125),(.022,.055,.06),"eyew",.006)]
    for s in(-1,1):
        H+=[ball("ea",(-.07,s*.175,.185),.135,fur,(.28,1,1),18),ball("ei",(-.045,s*.178,.185),.10,"pink",(.25,1,1),16),ball("ew",(.125,s*.105,.115),.074,"eyew",(.85,.9,1.1),16),ball("ep",(.180,s*.112,.118),.038,"blk",(.6,.9,1.1),12)]
        for k in(-1,0,1): v=[];f=[]; tube(v,f,[(.27,s*.07,-.02),(.29,s*.18,-.01+k*.03),(.27,s*.30,k*.07)],.0045,4,.002); H.append(mesh_("wh",v,f,"eyew"))
    parent(H,hd); P.append(hd); r["head"]=hd
    for s,k in((-1,"R"),(1,"L")):
        a=empty(name+"F"+k,(.30,s*.19,-.13)); parent([cyl("fa",(0,0,-.07),.05,.17,fur,.07,n=16),ball("fp",(.035,0,-.195),.062,"pink",(1.35,.9,.55),14)],a); P.append(a); r["f"+k]=a
        h=empty(name+"G"+k,(-.22,s*.20,.20)); parent([ball("hq",(0,0,-.02),.17,fur,(1,.55,1),18),ball("hp",(.08,s*.02,-.165),.075,"pink",(1.75,.85,.5),14)],h); h.parent=root; r["h"+k]=h
    te=empty(name+"T",(-.345,0,-.06)); P.append(te); r["tail"]=te
    if tail: t=rope("rt",[(0,0,0),(-.16,.0,-.10),(-.34,.04,-.10),(-.50,.0,.06),(-.58,-.05,.27),(-.72,-.04,.40),(-.86,.0,.36)],.050,.014); t.parent=te
    else:
        parent([ball("st",(.005,0,0),.052,"pink",seg=14)]+([box("pl",(-.044,0,.0),(.02,.13,.045),"band",.008,rot=(.7,0,0)),box("pl",(-.046,0,.0),(.02,.13,.045),"band",.008,rot=(-.7,0,0))] if plaster else []),te)
    parent(P,body); body.parent=root; r.update(root=root,body=body); return r
def upright(r,a=1.05):
    r["body"].rotation_euler=(0,-a,0); r["body"].location=(-.10,0,.36); r["head"].rotation_euler=(0,a,0)
    for k in"LR": r["f"+k].rotation_euler=(0,a*.55,0)
def at(r,x,y,z=0,rz=0,s=1): q=r["root"]; q.location=(x,y,z); q.rotation_euler=(0,0,rz); q.scale=(s,s,s)
def trot(r,t0,t1,a,b,z=0,hz=5.5,amp=1,step=None,vol=.3,two=False,yaw=0):
    """run from a to b (x,y)"""
    q=r["root"]; q.rotation_euler=(0,0,math.atan2(b[1]-a[1],b[0]-a[0])+yaw); q.keyframe_insert("rotation_euler",frame=fr(t0))
    by=r["body"].rotation_euler[1]; bz=r["body"].location[2]; f0,f1=fr(t0),fr(t1); f=f0; last=None
    while f<=f1:
        u=(f-f0)/(f1-f0); ph=(f-f0)/FPS*hz*2*PI/2; q.location=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,z); q.keyframe_insert("location",frame=f)
        r["body"].location[2]=bz+.05*amp*abs(math.sin(ph)); r["body"].keyframe_insert("location",frame=f); r["body"].rotation_euler[1]=by+.07*amp*math.cos(ph); r["body"].keyframe_insert("rotation_euler",frame=f)
        for k,s in(("L",1),("R",-1)):
            r["h"+k].rotation_euler[1]=.65*amp*s*math.cos(ph); r["h"+k].keyframe_insert("rotation_euler",frame=f)
            if not two: r["f"+k].rotation_euler[1]=-.75*amp*s*math.cos(ph); r["f"+k].keyframe_insert("rotation_euler",frame=f)
        c=int(ph/PI+.5)
        if step and c!=last and last is not None: snd(step,(f-1)/FPS,vol,pitch=1.7)
        last=c; f+=2
    for o in(q,r["body"],r["hL"],r["hR"],r["fL"],r["fR"]):
        if o.animation_data: lin(o)
def still(r,t):
    for k in("body","hL","hR","fL","fR","head"):
        for p in("rotation_euler","location"): r[k].keyframe_insert(p,frame=fr(t))
# light copies
def rat_mesh(name,fur,tail,pose_=None):
    r=rat(name,fur,tail)
    if pose_=="up": upright(r); [r["f"+k].__setattr__("rotation_euler",(0,-.5,0)) for k in"LR"]
    return bake(name,r["root"])
RT=[rat_mesh("RT%d"%i,f,True) for i,f in enumerate(("fur","fur2","fur3"))]; RN=[rat_mesh("RN%d"%i,f,False) for i,f in enumerate(("fur","fur2","fur3"))]; RU=[rat_mesh("RU%d"%i,f,False,"up") for i,f in enumerate(("fur","fur2","fur3"))]; RUT=[rat_mesh("RUT%d"%i,f,True,"up") for i,f in enumerate(("fur","fur2","fur3"))]
def coin(name,loc,r=.075,rot=(0,0,0)):
    e=empty(name,loc); parent([cyl("c",(0,0,0),r,r*.24,"au",n=40,bev=r*.05),lathe("cr",[(r*.80,r*.12),(r*.82,r*.17),(r*.96,r*.17),(r*.99,r*.10)],"au",n=40),text3d("ct","1",(0,-r*.42,r*.10),r*1.15,"aud",r*.05,rot=(0,0,0))],e); e.rotation_euler=rot; return e
def tails(v,f,q,x,y,z,L,r=.012,n=5,steep=0,az=0):
    a=q.uniform(0,6.28); A=q.uniform(.12,.3)*L; w=q.uniform(5,9); P=[]
    for i in range(9):
        u=i/8; d=(u-.5)*L; s=A*math.sin(w*u+a); X=d*math.cos(a)-s*math.sin(a); Y=d*math.sin(a)+s*math.cos(a); down=-(X*math.cos(az)+Y*math.sin(az))*steep; P.append((x+X,y+Y,z+down+.012*math.sin(9*u+a)))
    tube(v,f,P,r,n,r*.35)
def pile(name,R_,H_,n,L=.34,r=.016,seed=1,top=0):
    """a mountain of gold tails, its foot at z=0"""
    q=random.Random(seed); v=[];f=[]; pr=lambda d:H_*(1-(d/R_))**1.25*(1+.0*d)
    for i in range(n):
        d=max(top,R_*math.sqrt(q.random())*.99); a=q.uniform(0,6.28); st=1.25*H_/R_*(1-d/R_)**.25; tails(v,f,q,d*math.cos(a),d*math.sin(a),pr(d)+q.uniform(-.01,.03),L*q.uniform(.7,1.2),r,5,st,a)
    e=empty(name); parent([mesh_("pt",v,f,"au"),lathe("pc",[(R_*.99,0)]+[(R_*k/12,pr(R_*k/12)-.01) for k in range(11,0,-1)]+[(.01,H_-.01)],"aud",n=40)],e); return e
def bucket(name,loc,s=1,full=True,seed=1,n=60):
    e=empty(name,loc); q=random.Random(seed); P=[lathe("bu",[(.105,0),(.112,.01),(.150,.235),(.158,.24),(.158,.255),(.148,.255),(.142,.24),(.128,.12)],"can",n=36)]
    for z,rr in((.06,.121),(.19,.145)): P.append(lathe("bh",[(rr,z),(rr+.006,z+.004),(rr+.008,z+.014),(rr+.003,z+.018)],"irn",n=36))
    if full:
        v=[];f=[]
        for i in range(n): a=q.uniform(0,6.28); d=.13*math.sqrt(q.random()); tails(v,f,q,d*math.cos(a),d*math.sin(a),.25+.09*(1-(d/.13)**2)+q.uniform(-.01,.02),.16,.0095,5,.5,a)
        for i in range(9):
            a=i*.7+q.random()*.3; c,s_=math.cos(a),math.sin(a); tube(v,f,[(c*k,s_*k,z) for k,z in((.05,.30),(.12,.325),(.170,.275),(.185,.20),(.18+q.uniform(-.0,.03),.13+q.uniform(-.03,.03)))],.010,5,.004)
        P+=[mesh_("bt",v,f,"au"),lathe("bc",[(.138,.20),(.12,.27),(.06,.315),(.01,.325)],"aud",n=24)]
    parent(P,e); e.scale=(s,s,s); return e
# ---------- people ----------
def official(name,helmet=True):
    g=figure(name,"suit","suit",head="hair2",shoe="lea1"); eyes(g); P=[]
    if helmet: P+=[lathe("ph",[(.175,.130),(.178,.138),(.128,.165),(.122,.20),(.095,.265),(.05,.295),(.012,.305)],"wht",sy=1.12),lathe("pb",[(.129,.163),(.131,.168),(.126,.190),(.122,.192)],"lea1",sy=1.12),ball("pk",(0,0,.305),.016,"wht",seg=10)]
    for s in(-1,1): P.append(ball("mu",(s*.028,.108,.062),.030,"mus",(1.25,.5,.55),14))
    P.append(ball("ns",(0,.115,.085),.020,"skin",(.8,1,1),12)); parent(P,g["head"])
    B=[ball("bn",(0,.128,z),.013,"brass",seg=10) for z in(1.02,1.12,1.22,1.32)]; parent(B,g["root"]); return g
def local(name,j,p,hat=True):
    g=figure(name,j,p,head="hair",shoe="lea1"); eyes(g); P=[ball("ns",(0,.112,.085),.018,"skin",(.8,1,1),12)]
    if hat: P.append(lathe("nl",[(.235,.150),(.236,.156),(.12,.235),(.012,.315)],"straw",n=40))
    parent(P,g["head"]); return g
def limb(g,k,L): rk(g[k],L)
def pos(g,t,x,y,z,rz): 
    r=g["root"]; r.location=(x,y,z); r.rotation_euler=(0,0,rz); r.keyframe_insert("location",frame=fr(t)); r.keyframe_insert("rotation_euler",frame=fr(t))
def neutral(g,t):
    for k in("hipL","hipR","knL","knR","elL","elR","head"): g[k].rotation_euler=(0,0,0); g[k].keyframe_insert("rotation_euler",frame=fr(t))
    for s,k in((-1,"shL"),(1,"shR")): g[k].rotation_euler=(0,-s*.10,0); g[k].keyframe_insert("rotation_euler",frame=fr(t))
def hand(name,sleeve="brown",L=1.1):
    """an arm that comes from +x, the fingers meet at the origin"""
    e=empty(name); P=[ball("pa",(.105,0,.035),.058,"skin",(1.15,.75,.95),20),cyl("wr",(.20,0,.055),.034,.13,"skin",rot=(0,PI/2,0)),lathe("sl",[(.052,.24),(.060,.245),(.075,.40),(.095,L)],sleeve,n=28,rot=(0,PI/2,0)),lathe("sc",[(.056,.235),(.066,.24),(.066,.275),(.058,.28)],"wht" if sleeve=="suit" else sleeve,n=28,rot=(0,PI/2,0))]
    P[2].location=P[3].location=(0,0,.055)
    for i,y in enumerate((-.036,-.012,.012,.036)):
        v=[];f=[]; tube(v,f,crom([(.10,y,.075),(.05,y*.95,.075),(.012,y*.8,.045),(.002,y*.7,.012)],5),.0155,10,.012); P+=[mesh_("fi",v,f,"skin"),ball("ft",(.002,y*.7,.012),.0125,"skin",seg=10)]
    v=[];f=[]; tube(v,f,crom([(.11,-.03,.01),(.06,-.036,-.012),(.012,-.012,-.008)],5),.018,10,.014); P+=[mesh_("th",v,f,"skin"),ball("tt",(.012,-.012,-.008),.0145,"skin",seg=10)]
    parent(P,e); return e
# ---------- houses ----------
def house(x0,x1,h,wall,wins,doors=(),balc=(),floors=2,lit=()):
    c=(x0+x1)/2; w=x1-x0; L=[(c,WY+.25,h/2,w-.01,.5,h,0),(c,WY+.19,.22,w-.01,.5,.44,1),(c,WY+.16,3.25,w-.01,.5,.12,2),(c,WY+.13,3.40,w-.01,.56,.06,2),(c,WY+.10,h,w,.7,.18,2),(c,WY+.02,h+.13,w+.1,.86,.08,2)]
    for x in(x0+.12,x1-.12): L.append((x,WY-.01,h/2+.2,.22,.08,h-.4,2))
    S_=[]; G_=[]
    for fl in range(floors):
        for x in wins:
            if fl==0 and x in doors: continue
            z=1.62+fl*3.15; hh=1.45 if fl==0 or x not in balc else 1.75; ww=.86; z=z if fl==0 or x not in balc else z+.02
            L+=[(x,WY-.02,z,ww+.18,.08,hh+.18,2),(x,WY-.05,z,ww,.04,hh,3),(x,WY-.075,z,.045,.03,hh,2),(x,WY-.075,z+hh*.18,ww,.03,.04,2),(x,WY-.09,z-hh/2-.10,ww+.34,.22,.06,2),(x,WY-.07,z+hh/2+.15,ww+.30,.18,.07,2)]
            if x in lit: G_.append((x,WY-.071,z,ww,.004,hh,0))
            for s in(-1,1):
                sx=x+s*(ww/2+.30); S_+=[(sx,WY-.055,z,.40,.035,hh,0)]+[(sx+a*.175,WY-.075,z,.05,.03,hh,1) for a in(-1,1)]+[(sx,WY-.075,z+b*(hh/2-.03),.296,.028,.06,1) for b in(-1,0,1)]
                n=int(hh/.085); S_+=[(sx,WY-.078,z-hh/2+.08+i*(hh-.16)/(n-1),.30,.028,.030,1) for i in range(n)]
        for x in balc:
            if fl: L+=[(x,WY-.40,3.62,2.1,.80,.12,2)]+[(x+s*.75,WY-.28,3.47,.10,.45,.20,2) for s in(-1,1)]
    IR=[]
    for x in balc:
        IR+=[(x,WY-.76,4.42,2.04,.045,.045,0),(x,WY-.76,3.76,2.04,.03,.03,0)]+[(x-1.0+i*.125,WY-.76,4.08,.018,.018,.70,0) for i in range(17)]+[(x+s*1.0,WY-.40,4.42,.045,.74,.045,0) for s in(-1,1)]+[(x+s*1.0,WY-.70+i*.13,4.08,.018,.018,.70,0) for s in(-1,1) for i in range(5)]
    for x in doors:
        L+=[(x,WY-.03,1.42,1.45,.12,2.62,2),(x,WY-.12,2.80,1.70,.26,.09,2),(x,WY-.40,.05,2.5,.96,.10,1),(x,WY-.28,.15,2.2,.68,.10,1)]
        S_+=[(x+s*.30,WY-.10,1.40,.56,.04,2.40,0) for s in(-1,1)]+[(x+s*.30,WY-.125,z,.40,.03,hh,1) for s in(-1,1) for z,hh in((.62,.6),(1.42,.72),(2.18,.56))]
        for s in(-1,1): ball("dk",(x+s*.07,WY-.15,1.20),.03,"brass",seg=12)
    boxes("ho",L,[wall,"plinth","wht","glass"],.010); boxes("sh",S_,["shg","shg2"],.004)
    if IR: boxes("ir",IR,["irn"],.003)
    if G_: visible(boxes("gl",G_,["glow"],0),EV)
    n=int(w/.22); boxes("rf",[(x0+(i+.5)*w/n,WY+.55,h+.62,w/n*.86,1.5,.10,0) for i in range(n)],["roof"],.03).rotation_euler=(0,0,0)
def frond_palm(x,y,h,seed,s=1,z0=0):
    q=random.Random(seed); lean=q.uniform(-.25,.25); P=[(x+lean*(k/6)**2,y,z0+h*k/6) for k in range(7)]; v=[];f=[]; tube(v,f,crom(P,5),.13*s,12,.075*s); mesh_("pt",v,f,"bark"); top=Vector(P[-1]); v=[];f=[]
    for i in range(15):
        a=i*2.399+q.random()*.3; up=q.uniform(.1,1.0); L=q.uniform(1.3,1.8)*s; prev=None
        for k in range(13):
            u=k/12; d=L*u; zz=up*d*.9-.75*d*d/L*1.05; c=top+Vector((d*math.cos(a),d*math.sin(a),zz)); side=Vector((-math.sin(a),math.cos(a),-.35)); side2=Vector((math.sin(a),-math.cos(a),-.35)); wd=.30*s*math.sin(PI*min(1,u*.9+.1))**.7
            if k:
                fw=Vector((math.cos(a),math.sin(a),-.3))*wd*.55
                for sd in(side,side2):
                    for m_u in(0,.5): 
                        p=prev.lerp(c,m_u); b=len(v); e=(c-prev)*.40; v+=[tuple(p),tuple(p+e),tuple(p+sd*wd+fw)]; f.append((b,b+1,b+2))
            prev=c
    mesh_("pf",v,f,"foli2" if seed%2 else "foli")
def lamppost(x,y):
    P=[lathe("lp",[(.13,0),(.13,.12),(.075,.18),(.055,.30),(.045,2.6),(.07,2.64),(.07,2.68),(.03,2.72)],"irn",(x,y,0),n=20),lathe("lh",[(.08,2.74),(.13,3.05)],"wht",(x,y,0),n=6),lathe("lt",[(.17,3.05),(.16,3.08),(.05,3.20),(.02,3.27)],"irn",(x,y,0),n=6)]
    visible(ball("lb",(x,y,2.9),.135,"bulb",(1,1,1.25),14),EV); light("POINT","lpl",(x,y-.25,2.9),(x,y,0),120,(1,.60,.26),EV,shadow_soft_size=.12)
def potplant(x,y,s=1,z=0):
    lathe("pp",[(.13,0),(.16,.05),(.20,.26),(.215,.27),(.215,.31),(.19,.31)],"pot",(x,y,z),n=28); q=random.Random(int(x*100)); v=[];f=[]
    for i in range(26):
        a=i*2.4; L=q.uniform(.35,.6)*s; up=q.uniform(.5,1.6); P=[(x+L*u*math.cos(a)*.6,y+L*u*math.sin(a)*.6,z+.30+L*up*(u-.55*u*u)) for u in[k/6 for k in range(7)]]
        for k in range(6):
            b=len(v); ww=.05*s; wa=ww*math.sin(PI*(k/6*.9+.1)); wb=ww*math.sin(PI*((k+1)/6*.9+.1)); sx,sy=-math.sin(a),math.cos(a); p,n_=P[k],P[k+1]; v+=[(p[0]+sx*wa,p[1]+sy*wa,p[2]),(p[0]-sx*wa,p[1]-sy*wa,p[2]),(n_[0]-sx*wb,n_[1]-sy*wb,n_[2]),(n_[0]+sx*wb,n_[1]+sy*wb,n_[2])]; f.append((b,b+1,b+2,b+3))
    mesh_("pl",v,f,q.choice(["foli2","leaf"]))
# ========== STREET ==========
DX=-1.6
house(-4.9,4.1,6.9,"yel1",[-3.75,DX,.75,3.0],doors=(DX,),balc=(DX,3.0),lit=(-3.75,3.0)); house(4.1,10.6,6.4,"mint",[5.4,7.35,9.3],doors=(7.35,),balc=(7.35,),lit=(5.4,)); house(10.6,17.4,7.2,"och",[11.9,14,16.1],doors=(14,),balc=(14,),lit=(16.1,)); house(17.4,25,6.6,"crm",[18.8,21,23.2],lit=(21,)); house(-12.5,-4.9,6.5,"och",[-11.3,-8.7,-6.2],doors=(-8.7,),balc=(-8.7,),lit=(-6.2,))
boxes("endh",[(26,-2,3.4,.6,14,6.8,0)]+[(25.66,y,z,.08,1.0,1.5,1) for y in(-6,-3.5,-1,1.4) for z in(1.7,4.8)]+[(25.6,y+s*.75,z,.05,.42,1.5,2) for y in(-6,-3.5,-1,1.4) for z in(1.7,4.8) for s in(-1,1)],["yel1","glass","shg2"],.01)
paving("PV",-12.5,26,YC,6,.55,.335,["slab0","slab1","slab2","slab3"],.06); boxes("CB",[(-12+i*1.0,YC-.08,-.06,.99,.16,.16,0) for i in range(38)],["curb"],.015)
HX,HY,HR=-3.6,-.35,.40; circ=lambda r,cx=0,cy=0,n=48:[(cx+r*math.cos(2*PI*i/n),cy+r*math.sin(2*PI*i/n)) for i in range(n)]
plate("RD",[[(-13,-9),(26,-9),(26,YC-.15),(-13,YC-.15)],circ(HR+.02,HX,HY)[::-1]],.10,"dirt",(0,0,-.15),.003)
qq=random.Random(5)
for i in range(130):
    x,y=qq.uniform(-7,14),qq.uniform(-4.5,.7)
    if math.hypot(x-HX,y-HY)>.6: ball("pb",(x,y,-.10),qq.uniform(.015,.04),"peb%d"%qq.randrange(3),(1.3,1,.5),8)
for x,y,h,sd in((5.2,1.35,4.3,1),(11.3,1.35,4.8,2),(17.5,1.35,4.4,3),(-7.0,1.35,4.6,4)): frond_palm(x,y,h,sd)
for x in(4.0,9.0,14.5,-5.4): lamppost(x,1.25)
for x in(-3.05,-.15,1.95,6.1,8.6): potplant(x,2.70,1.1)
def basket(x,y,m,n=16):
    lathe("bk",[(.17,0),(.24,.10),(.27,.20),(.285,.205),(.285,.225),(.25,.225)],"straw",(x,y,0),n=30); q=random.Random(int(x*77)); [ball("fr",(x+q.uniform(-.16,.16),y+q.uniform(-.16,.16),.22+q.uniform(0,.06)),.06,m,seg=12) for i in range(n)]
basket(2.55,2.45,"tO"); basket(3.15,2.35,"tG"); basket(5.75,2.4,"tR")
# ---------- 0 the hook ----------
S0=sp(0); hx,hy,hz,hs=-.10,1.75,PI+.46,.66
HK=rat("HK","fur",False); at(HK,hx,hy,0,hz,hs); T0=Vector((hx,hy,0))+Euler((0,0,hz)).to_matrix()@(Vector((-.445,0,.30))*hs)
TL=empty("TL",T0); TP=[(0,0,0),(.09,.02,-.035),(.20,.0,.01),(.265,-.03,.14),(.31,-.03,.27),(.40,-.02,.33),(.50,-.02,.30)]; t_=rope("tl",TP,.036,.013); t_.parent=TL
tag=empty("TAG",(.235,-.045,.075)); parent([plate("tg1",[[(-.075,-.19),(.075,-.19),(.075,-.045),(.035,-.01),(-.035,-.01),(-.075,-.045)],circ(.012,0,-.035,16)[::-1]],.008,"pap",(0,0,0),.002,rot=(PI/2,0,0)),text3d("tg2","1 ¢",(0,-.007,-.158),.108,"ink",.001,font="Bold"),curve("tg3",[(0,0,-.035),(.01,.0,.0),(0,.02,.03)],.003,"lea1")],tag); tag.parent=TL
A0=hand("A0","indigo"); G0=T0+Vector((.415,-.02,.335))
lk(A0,[(0,G0+Vector((.30,0,.10))),(.42,G0),(.55,G0),(.98,G0+Vector((.17,0,.05))),(1.04,G0+Vector((.30,0,.10))),(1.5,G0+Vector((1.1,-.1,.25)))]); rk(A0,[(0,(0,.0,0)),(.42,(0,-.15,0)),(.98,(0,-.05,0)),(1.5,(0,-.35,0))])
sk(TL,[(0,1),(.55,1),(.98,(1.38,1,1.12)),(1.04,(1,1,1))]); lk(TL,[(0,T0),(.98,T0),(1.04,T0+Vector((.30,0,.10))),(1.5,T0+Vector((1.1,-.1,.25)))]); rk(tag,[(0,(0,.25,0)),(.35,(0,-.2,0)),(.7,(0,.15,0)),(1.0,(0,-.3,0)),(1.15,(0,.8,0)),(1.5,(0,-.2,0))])
b=HK["body"]; keys(b,"scale",[(0,(1,1,1)),(.30,(1,1,1.04)),(.55,(1,1,1)),(.95,(1.10,.95,.95)),(1.06,(.88,1.05,1.12)),(1.25,(1.03,1,.97)),(1.4,(1,1,1)),(2.9,(1,1,1.02))])
R0=Vector((hx,hy,0)); lk(HK["root"],[(0,R0),(.55,R0),(.95,R0+Vector((.03,.01,0))),(1.10,R0+Vector((-.045,-.02,.10))),(1.24,R0+Vector((-.05,-.02,0))),(2.22,R0+Vector((-.05,-.02,0))),(2.34,R0+Vector((-.05,-.02,.07))),(2.46,R0+Vector((-.05,-.02,0))),(2.9,R0+Vector((-.05,-.02,0)))])
rk(HK["head"],[(0,(0,0,.75)),(.35,(0,.0,.85)),(.6,(0,-.15,.5)),(1.05,(0,-.35,.35)),(1.3,(0,0,.6)),(1.62,(0,.12,1.95)),(2.05,(0,.18,2.05)),(2.32,(0,-.05,1.08)),(2.9,(0,-.02,1.10))])
c0=coin("CO0",(.30,1.42,.012),.085); lk(c0,[(0,(.62,1.35,1.3)),(1.08,(.62,1.35,1.3)),(1.40,(.36,1.40,.095)),(1.52,(.30,1.41,.17)),(1.64,(.26,1.42,.09)),(1.95,(.22,1.42,.055)),(2.2,(.22,1.42,.012))]); rk(c0,[(1.08,(0,0,0)),(1.40,(PI/2,0,.5)),(1.64,(PI/2,0,1.4)),(1.95,(1.0,0,3.6)),(2.08,(.3,0,5.2)),(2.2,(0,0,2*PI)),(2.9,(0,0,2*PI))]); visible(c0,[(1.08,C_[1])])
visible(TL,[(0,1.55)]); visible(A0,[(0,1.55)])
snd("cloth",.18,.6); snd("leather",.62,.6,pitch=1.3); snd("creak",.60,.35,pitch=1.6,dur=.36); snd("squish",1.0,1.3,pitch=1.7); snd("coin",1.40,1.3); snd("coin",1.64,.8); snd("coins",1.98,.5); snd("step_stone",1.24,.6,pitch=1.6); snd("cloth",1.62,.35); snd("step_stone",2.46,.6,pitch=1.6)
# ---------- 1 Hanoi, 1902 ----------
S1=sp(1); W1=local("W1","brown","indigo"); W2=local("W2","olive","brown"); W3=official("W3")
walk(W1,2.8,4.6,(2.1,1.7),(4.0,1.75),step="step_stone",vol=.35); walk(W2,2.8,4.6,(9.4,-.3),(7.2,-.5),z=-.10); walk(W3,2.8,4.6,(7.6,2.0),(6.0,1.95))
RS=[inst("s1r",RT[i%3],(0,0,0),0,.42) for i in range(4)]
for i,o in enumerate(RS):
    y=.5-.42*i; x=.2+i*.55; o.location[2]=-.10; o.rotation_euler[2]=.05; L=[]
    for k in range(20): u=k/19; L.append((2.8+1.8*u,(x+3.0*u*(1+.08*i),y+.35*u,-.10+.07*(k%2))))
    lk(o,L,"LINEAR"); visible(o,S1)
for k in range(9): snd("step_gravel",2.98+k*.17,.22,pitch=1.8)
# ---------- 3 rats between the feet ----------
S3=sp(3); G=official("G"); pos(G,7.78,.95,.55,-.10,PI-.15); neutral(G,7.78); 
lk(G["root"],[(7.78,(.95,.55,-.10)),(7.95,(.95,.55,-.10)),(8.12,(.95,.55,.10)),(8.30,(.95,.55,-.10)),(8.42,(.95,.55,-.10)),(8.58,(.95,.55,.08)),(8.76,(.95,.55,-.10)),(9.34,(.95,.55,-.10))])
for k,s in(("L",-1),("R",1)):
    limb(G,"hip"+k,[(7.78,(0,0,0)),(7.95,(0,0,0)),(8.12,(.9 if s>0 else .25,0,0)),(8.30,(0,0,0)),(8.42,(0,0,0)),(8.58,(.25 if s>0 else .95,0,0)),(8.76,(0,0,0)),(9.34,(0,0,0))]); limb(G,"kn"+k,[(7.78,(0,0,0)),(7.95,(0,0,0)),(8.12,(-1.3 if s>0 else -.5,0,0)),(8.30,(0,0,0)),(8.42,(0,0,0)),(8.58,(-.5 if s>0 else -1.3,0,0)),(8.76,(0,0,0)),(9.34,(0,0,0))])
    limb(G,"sh"+k,[(7.78,(0,-s*.1,0)),(8.12,(.3,-s*1.5,0)),(8.4,(.3,-s*1.2,0)),(8.58,(.3,-s*1.6,0)),(8.95,(.5,-s*.5,0)),(9.34,(.5,-s*.5,0))]); limb(G,"el"+k,[(7.78,(.2,0,0)),(8.12,(.9,0,0)),(9.34,(1.0,0,0))])
limb(G,"head",[(7.78,(-.1,0,-.5)),(8.1,(-.55,0,-.35)),(8.6,(-.55,0,.45)),(9.0,(-.45,0,.6)),(9.34,(-.1,0,.0))])
for i in range(9):
    o=inst("s3r",RT[i%3],(0,0,0),PI if i%4!=3 else 0,.44); visible(o,S3); d=-1 if i%4!=3 else 1; y=(.10,.62,-.30,.95,.35,-.05,.78,-.45,.20)[i]; t0=7.4+i*.17; z=-.10 if y<.82 else .0; L=[]
    for k in range(18): u=k/17; L.append((t0+1.5*u,(.95-d*1.35+d*3.0*u,y,z+.08*(k%2))))
    lk(o,L,"LINEAR")
for k in range(16): snd("step_gravel",7.82+k*.095,.28,pitch=1.8)
snd("step_stone",8.30,.9,pitch=.9); snd("step_stone",8.76,.9,pitch=.85); snd("cloth",8.05,.5); snd("cloth",8.5,.5); snd("breath",8.95,.5,pitch=.8)
# ---------- 4 the offer ----------
S4=sp(4); SG=empty("SG",(1.875,2.62,1.72)); parent([box("sp",(a*.40,.045,-.78),(.07,.05,1.88),"plk",.008) for a in(-1,1)]+[box("s1",(0,0,0),(1.04,.045,.62),"plk",.01),box("s2",(0,-.028,0),(.95,.015,.53),"pap",.004)]+[cyl("sn",(a*.44,-.04,b*.225),.016,.02,"irn",rot=(PI/2,0,0),n=14) for a in(-1,1) for b in(-1,1)],SG)
ic=empty("IC1",(-.27,-.05,-.02)); parent([rope("i1",[(-.15,0,-.09),(-.08,0,-.13),(0,0,-.06),(.02,0,.05),(.08,0,.12),(.15,0,.09)],.028,.010)],ic); ie=empty("IC2",(.03,-.05,0)); parent([box("e",(0,0,z),(.11,.02,.032),"ink",.006) for z in(-.035,.035)],ie); ic2=coin("IC3",(.29,-.055,0),.125,(PI/2,0,0)); parent([ic,ie,ic2],SG)
sk(ic,[(9.35,.001),(11.10,.001),(11.28,1.18),(11.42,1)]); sk(ie,[(9.35,.001),(11.62,.001),(11.76,1.15),(11.86,1)]); sk(ic2,[(9.35,.001),(11.86,.001),(12.02,1.18),(12.16,1)])
visible(SG,[(9.35,12.5),(16.7,21.08),(40.6,46.6)])
GX=1.00; pos(G,9.35,GX,2.00,0,-.62); neutral(G,9.35); lk(G["root"],[(9.35,(GX,2.00,0)),(10.55,(GX,2.00,0)),(10.95,(GX-.05,1.98,0)),(12.45,(GX-.05,1.98,0))]); rk(G["root"],[(9.35,(0,0,-.62)),(10.5,(0,0,-.62)),(10.95,(0,0,PI-.35-2*PI+0)),(12.45,(0,0,PI-.30-2*PI))])
HM=empty("HM",(0,.0,-.30)); parent([cyl("h1",(0,.13,0),.016,.36,"oak",rot=(PI/2,0,0),n=16),box("h2",(0,.31,-.02),(.055,.06,.17),"iron",.01)],HM); HM.parent=G["elR"]; 
up=[(9.35,(1.75,0,-.2)),(9.55,(2.35,0,-.2)),(9.66,(1.62,0,-.2)),(9.90,(2.35,0,-.2)),(10.01,(1.62,0,-.2)),(10.25,(2.35,0,-.2)),(10.36,(1.62,0,-.2)),(10.55,(1.4,0,-.1)),(10.95,(.35,-.2,0)),(12.45,(.35,-.2,0))]; limb(G,"shR",up); limb(G,"elR",[(9.35,(.4,0,0)),(9.55,(1.0,0,0)),(9.66,(.18,0,0)),(9.90,(1.0,0,0)),(10.01,(.18,0,0)),(10.25,(1.0,0,0)),(10.36,(.18,0,0)),(10.95,(.5,0,0)),(12.45,(.5,0,0))])
limb(G,"shL",[(9.35,(1.75,0,.12)),(10.5,(1.75,0,.12)),(10.95,(.9,.9,0)),(11.15,(1.25,1.15,0)),(12.45,(1.25,1.15,0))]); limb(G,"elL",[(9.35,(.1,0,0)),(10.5,(.1,0,0)),(10.95,(.3,0,0)),(12.45,(.15,0,0))]); limb(G,"head",[(9.35,(.1,0,0)),(10.5,(.1,0,0)),(10.95,(0,0,.1)),(11.4,(0,0,.45)),(11.9,(0,0,.45)),(12.2,(-.05,0,0)),(12.45,(0,0,0))])
for t in(9.66,10.01,10.36): snd("hammer",t,1.15)
snd("step_stone",10.72,.5); snd("step_stone",10.95,.5); snd("paper",11.15,.35); snd("cloth",11.05,.4)
W4=local("W4","olive","indigo"); visible(W4["root"],S4); walk(W4,9.0,10.9,(5.6,1.9),(3.05,1.95)); stand(W4,10.95,3.05,1.95,.55); limb(W4,"head",[(9.35,(0,0,0)),(10.95,(.1,0,.2)),(12.4,(.1,0,.2))])
# ---------- 7..9 the drain ----------
visible(W1["root"],S1); visible(W2["root"],S1); visible(W3["root"],S1)
pt=mesh_("PIT",[(HX+HR*math.cos(2*PI*i/40),HY+HR*math.sin(2*PI*i/40),z) for z in(-1.0,-.10) for i in range(40)],[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)],"barnd"); plate("PR",[circ(HR+.075),circ(HR-.01)[::-1]],.03,"iron",(HX,HY,-.10),.004); cyl("PB",(HX,HY,-1.0),HR,.02,"shade_",bev=0)
LD=empty("LD",(HX,HY,-.085)); parent([cyl("ld",(0,0,0),HR-.015,.035,"iron",n=48),lathe("lr",[(.30,.015),(.30,.026),(.33,.026),(.33,.015)],"iron",n=48)]+[box("lb",(0,k*.085,.02),(2*math.sqrt(.27**2-(k*.085)**2)*.98,.035,.014),"iron",.004) for k in(-2,-1,0,1,2)]+[lathe("lk",[(.045,.02),(.045,.05),(.028,.05),(.028,.02)],"can",(0,-.20,0),n=20)],LD)
# hinge: the lid tips up around its back edge
LH=empty("LH",(HX,HY+HR,-.085)); LD.parent=LH; LD.location=(0,-HR,0)
rk(LH,[(0,(0,0,0)),(17.35,(0,0,0)),(18.1,(-1.75,0,0)),(18.5,(-1.72,0,0)),(20.35,(-1.72,0,0)),(20.98,(-.30,0,0)),(21.05,(-.22,0,0))])
rk(LH,[(28.33,(0,0,0)),(46.5,(0,0,0))])
pos(G,16.7,HX+.80,HY+.28,-.10,PI+.3); neutral(G,16.7); rk(G["root"],[(16.7,(0,0,PI+.3)),(17.2,(0,0,PI*.62)),(18.0,(0,0,PI*.62)),(18.4,(0,0,PI*.72)),(18.5,(0,0,PI*.72))]); lk(G["root"],[(16.7,(HX+.80,HY+.28,-.10)),(18.5,(HX+.80,HY+.28,-.10))])
for k,s in(("L",-1),("R",1)):
    limb(G,"hip"+k,[(16.7,(0,0,0)),(18.5,(0,0,0))])
limb(G,"shL",[(16.7,(-.15,.75,0)),(17.0,(-.1,.6,0)),(17.3,(.95,.1,0)),(17.4,(.95,.1,0)),(18.1,(1.35,.1,0)),(18.5,(1.35,.1,0))]); limb(G,"elL",[(16.7,(1.6,0,0)),(17.3,(.2,0,0)),(18.1,(.45,0,0)),(18.5,(.45,0,0))]); limb(G,"shR",[(16.7,(-.15,-.75,0)),(18.5,(-.15,-.75,0))]); limb(G,"elR",[(16.7,(1.6,0,0)),(18.5,(1.6,0,0))]); limb(G,"head",[(16.7,(.12,0,0)),(17.2,(-.35,0,.1)),(18.0,(-.2,0,.1)),(18.3,(.15,0,.75)),(18.5,(.15,0,.75))])
cd=curve("CD",[(0,0,0),(0,0,.8)],.010,"lea1"); bpy.data.objects.remove(cd)
snd("metal_heavy",17.38,.9,pitch=.7); snd("creak",17.45,.7,pitch=.6,dur=.6); snd("clang",18.12,.8,pitch=.6); snd("step_stone",16.85,.5); snd("cloth",18.25,.4)
S8=[(16.7,21.05)]; EY=[]
for i in range(52):
    q=random.Random(i+3); a=i*2.399; d=HR*.90*math.sqrt((i+.5)/52); z=-.34-.28*(1-d/HR)-q.uniform(0,.12); e=empty("EY",(HX+d*math.cos(a),HY+d*math.sin(a),z)); P=[]
    for s in(-1,1): P+=[ball("e",(s*.021,0,0),.0185,"eyeg",(1,1,1),12) if "eyeg" in M else ball("e",(s*.021,0,0),.0185,"eyew",(1,1,1),12),ball("p",(s*.021,-.006,.0155),.009,"blk",(1,1,.6),10)]
    parent(P,e); e.rotation_euler=(.25,0,q.uniform(-.4,.4)); b0=18.60+q.random()*.40; L=[(16.7,(1,.02,.02)),(b0,(1,.02,.02)),(b0+.10,(1,1,1))]; b1=19.5+q.random()*.7; L+=[(b1,(1,1,1)),(b1+.07,(1,.05,1)),(b1+.14,(1,1,1)),(21.0,(1,1,1))]; sk(e,L); visible(e,S8); EY.append(e)
UP=[]
for i,(a,tt) in enumerate(((-2.0,19.05),(-.9,19.22),(.35,19.36),(2.6,19.5),(1.45,19.62))):
    d=.24; o=inst("up",RUT[i%3],(HX+d*math.cos(a),HY+d*math.sin(a),-.75),-PI/2+(.5 if i%2 else -.4),.34); visible(o,[(18.55,21.05)]); X,Y=o.location[0],o.location[1]; lk(o,[(18.55,(X,Y,-1.5)),(tt-.12,(X,Y,-1.5)),(tt,(X,Y,-.85)),(tt+.22,(X,Y,-.30)),(tt+.34,(X,Y,-.34)),(20.3,(X,Y,-.34)),(20.36,(X,Y,-.34)),(20.60,(X,Y,-.95))]); snd("cloth",tt+.1,.4,pitch=1.5)
snd("breath",18.8,.4,pitch=1.5); snd("squish",19.15,.3,pitch=2); snd("squish",19.45,.3,pitch=2)
pos(G,20.3,HX+.80,HY+.28,-.10,PI*.70); neutral(G,20.3); limb(G,"shL",[(20.3,(1.25,.1,0)),(20.98,(.75,.05,0)),(21.05,(.72,.05,0))]); limb(G,"elL",[(20.3,(.3,0,0)),(21.05,(.2,0,0))]); limb(G,"shR",[(20.3,(.1,-.15,0)),(21.05,(.1,-.15,0))]); limb(G,"head",[(20.3,(-.45,0,.1)),(20.55,(-.4,0,.1)),(20.8,(.05,0,.95)),(21.05,(.05,0,.95))])
snd("creak",20.38,.7,pitch=.55,dur=.6)
visible(G["root"],[(7.78,12.5),(16.7,18.55),(20.3,21.08)]); visible(HM,S4)
# ---------- 10 evening: a rat runs by ----------
S10=sp(10); E1=rat("E1","fur2",False,True); at(E1,0,0,0,0,.50); trot(E1,20.95,23.40,(-.75,1.25),(3.05,1.30),step="step_stone",vol=.38)
N1=local("N1","brown","indigo"); pos(N1,21.08,1.15,2.25,0,PI+.9); neutral(N1,21.08); limb(N1,"head",[(21.08,(-.2,0,.45)),(21.6,(-.35,0,.6)),(22.5,(-.35,0,-.2)),(23.1,(-.25,0,-1.1)),(23.4,(-.2,0,-1.2))]); limb(N1,"shR",[(21.08,(.2,-.1,0)),(22.5,(.2,-.1,0)),(22.9,(1.35,.0,.6)),(23.4,(1.35,0,.75))]); limb(N1,"elR",[(21.08,(.4,0,0)),(22.9,(.1,0,0))]); limb(N1,"shL",[(21.08,(.2,.1,0))]); limb(N1,"elL",[(21.08,(.5,0,0))])
snd("cloth",22.75,.5); snd("breath",22.45,.4)
# ---------- 11 no tail ----------
S11=sp(11); E2=rat("E2","fur2",False,True); at(E2,1.92,1.45,0,.60,.62); still(E2,23.42); rk(E2["head"],[(23.42,(0,0,0)),(23.9,(0,0,0)),(24.3,(0,.15,-1.9)),(24.8,(0,.15,-1.9)),(25.05,(0,0,-1.55))]); keys(E2["body"],"scale",[(23.42,(1,1,1)),(23.8,(1,1,1.03)),(24.2,(1,1,1)),(24.6,(1,1,1.03)),(25.05,(1,1,1))])
tw=Vector((1.92,1.45,0))+Euler((0,0,.60)).to_matrix()@(Vector((-.47,0,.30))*.62); GD=[]; pth=crom([(0,0,0),(-.16,.0,-.10),(-.34,.04,-.10),(-.50,.0,.06),(-.58,-.05,.27),(-.72,-.04,.40),(-.86,.0,.36)],6)
for i in range(1,12):
    a=Vector(pth[i*3-1]); b_=a.lerp(Vector(pth[min(i*3+1,len(pth)-1)]),.72); v=[];f=[]; tube(v,f,[tuple(a*.62),tuple((a+b_)*.31),tuple(b_*.62)],.0135,8,.0125); o=mesh_("gd",v,f,"au"); o.parent=E2["root"].parent; o.location=tw; o.rotation_euler=(0,0,.60); mid=Euler((0,0,.60)).to_matrix()@((a+b_)*.31); o.data.transform(Matrix.Translation(-(a+b_)*.31)); o.location=tw+mid; sk(o,[(23.42,.001),(24.32+i*.035,.001),(24.44+i*.035,1.15),(24.52+i*.035,1),(25.05,1)]); visible(o,S11)
snd("step_stone",23.5,.5,pitch=1.5); snd("cloth",24.15,.4,pitch=1.4); snd("breath",24.5,.5,pitch=1.6)
# ---------- 12 caught, and let go ----------
S12=sp(12); E3=rat("E3","fur2",False,True); at(E3,2.2,1.55,0,PI+.35,.60); q=E3["root"]
P0=Vector((2.05,1.55,0)); lk(q,[(25.10,P0+Vector((0,0,.55))),(25.5,P0+Vector((0,0,.52))),(26.20,P0+Vector((0,0,.0)))]); 
rk(E3["head"],[(25.1,(0,-.2,.8)),(25.6,(0,-.2,1.2)),(26.2,(0,0,.9)),(26.45,(0,0,.1))])
for k,s in(("L",1),("R",-1)): rk(E3["h"+k],[(25.1,(0,.9*s,0)),(25.35,(0,-.9*s,0)),(25.6,(0,.9*s,0)),(25.85,(0,-.9*s,0)),(26.15,(0,0,0))]); rk(E3["f"+k],[(25.1,(0,-.9*s,0)),(25.35,(0,.9*s,0)),(25.6,(0,-.9*s,0)),(25.85,(0,.9*s,0)),(26.15,(0,0,0))])
trot(E3,26.42,27.02,(2.05,1.55),(1.05,1.18),step="step_stone",vol=.45); q.rotation_euler=(0,0,math.atan2(1.18-1.55,1.05-2.05)); q.keyframe_insert("rotation_euler",frame=fr(25.10))
HA=[]
for s in(-1,1):
    h=hand("HB","brown"); h.rotation_euler=(0,-.95,.0 if s>0 else 0); y=P0.y+s*.215; e=empty("HE",(P0.x+.03,y,.0)); h.parent=e; h.rotation_euler=(s*.35,-1.05,0); lk(e,[(25.10,(P0.x+.03,y,.55+.24)),(25.5,(P0.x+.03,y,.52+.24)),(26.20,(P0.x+.03,y,.24)),(26.38,(P0.x+.05,y+s*.10,.27)),(26.95,(P0.x+.35,y+s*.12,.85))]); visible(e,S12)
snd("cloth",25.2,.4); snd("squish",25.45,.3,pitch=2); snd("step_stone",26.20,.7,pitch=1.3); snd("cloth",26.5,.4)
# ---------- 13 why would you do that? ----------
S13=sp(13); pos(N1,27.05,2.35,1.75,0,PI+.1); neutral(N1,27.05)
for k,s in(("L",-1),("R",1)): limb(N1,"sh"+k,[(27.05,(.4,-s*.2,0)),(27.4,(.75,-s*.55,0)),(27.7,(.62,-s*.45,0)),(28.3,(.70,-s*.5,0))]); limb(N1,"el"+k,[(27.05,(1.2,0,0)),(27.4,(1.45,-s*.5,0)),(28.3,(1.45,-s*.5,0))])
limb(N1,"head",[(27.05,(-.1,0,0)),(27.4,(.05,.22,0)),(28.3,(.05,.18,0))]); NT=empty("NT",(0,.01,-.30)); parent([rope("nt",[(0,0,.03),(.02,.03,-.05),(-.03,.05,-.15),(.03,.03,-.25),(.0,.04,-.34),(-.06,.05,-.40)],.024,.009)],NT); NT.parent=N1["elR"]; NT.rotation_euler=(-1.9,0,0); visible(NT,S13); rk(NT,[(27.05,(-2.0,.3,0)),(27.5,(-2.0,-.25,0)),(27.9,(-2.0,.2,0)),(28.3,(-2.0,-.1,0))])
visible(N1["root"],[(21.08,23.42),(27.05,28.33)]); visible(NT,S13); snd("cloth",27.3,.6); snd("breath",27.55,.5,pitch=.9)
E4=rat("E4","fur2",False,True); upright(E4); at(E4,1.72,1.45,0,-PI/2+.2,.55); rk(E4["head"],[(27.05,(0,1.05,-.6)),(27.5,(0,1.05,-.6)),(27.8,(0,1.05,.1)),(28.3,(0,1.05,.1))]); visible(E4["root"],S13)
for r_,s_ in((E1,S10),(E2,S11),(E3,S12)): visible(r_["root"],s_)
# ---------- 14, 15 the sum on the front step ----------
S14=sp(14); S15=sp(15); SZ=.20; ZY=2.42; SM=S14+S15
DR=rat("DR","fur",False); at(DR,DX-.42,ZY,SZ+.27,.0,.42); DR["root"].rotation_euler=(PI*.96,0,.25); rk(DR["head"],[(28.33,(0,.35,0)),(34,(0,.35,0))]); visible(DR["root"],SM)
for k,s in(("L",1),("R",-1)): DR["f"+k].rotation_euler=(0,.7,0)
lk(DR["root"],[(28.33,(DX-.42,ZY,SZ+.75)),(28.62,(DX-.42,ZY,SZ+.27)),(28.74,(DX-.42,ZY,SZ+.33)),(28.86,(DX-.42,ZY,SZ+.27)),(34.1,(DX-.42,ZY,SZ+.27))])
c1=coin("C1",(DX-.40,2.20,.11),.085); lk(c1,[(28.33,(DX-.42,2.22,SZ+1.4)),(29.85,(DX-.42,2.22,SZ+1.4)),(30.12,(DX-.42,2.22,.115)),(30.24,(DX-.42,2.22,.20)),(30.36,(DX-.42,2.22,.115)),(34.1,(DX-.42,2.22,.115))]); rk(c1,[(29.85,(0,0,0)),(30.12,(PI*2,0,.3)),(30.24,(PI*2.1,0,.2)),(30.36,(PI*2,0,0)),(34.1,(PI*2,0,0))]); visible(c1,[(29.85,34.13)])
snd("thud_soft",28.62,.8,pitch=1.2); snd("coin",30.12,1.2); snd("coin",30.36,.7)
MM=rat("MM","fur2",True); at(MM,0,0,0,0,.42); mx=DX+.30
lk(MM["root"],[(30.75,(mx+.75,ZY,SZ)),(30.95,(mx+.42,ZY,SZ+.16)),(31.12,(mx+.22,ZY,SZ)),(31.28,(mx+.08,ZY,SZ+.12)),(31.42,(mx,ZY,SZ)),(34.1,(mx,ZY,SZ))]); MM["root"].rotation_euler=(0,0,PI+.55); MM["root"].keyframe_insert("rotation_euler",frame=fr(30.75)); rk(MM["head"],[(30.75,(0,0,.3)),(31.4,(0,0,.9)),(31.9,(0,.2,1.5)),(32.6,(0,.25,.4)),(33.3,(0,-.05,.9)),(34.1,(0,-.05,.95))]); visible(MM["root"],S15)
for t in(31.12,31.42): snd("step_stone",t,.6,pitch=1.4)
BB=[]
for i in range(16):
    q=random.Random(i); row=i//6; col=i%6; x=DX+.02+col*.135+(row%2)*.06-.12; y=(2.25,2.02,1.83)[row]; z=.10 if y>2.1 else 0; x+=.16*(row==2); rz=-PI/2+q.uniform(-.5,.5); t0=31.55+i*.055
    b_=inst("bb",RN[i%3],(x,y,z),rz,.17); lk(b_,[(30.75,(mx+.05,ZY+.05,SZ+.02)),(t0,(mx+.05,ZY+.05,SZ+.02)),(t0+.14,((x+mx)/2,(y+ZY)/2,SZ+.38)),(t0+.28,(x,y,z)),(t0+.36,(x,y,z+.04)),(t0+.44,(x,y,z)),(33.55+i*.012,(x,y,z)),(33.65+i*.012,(x,y,z+.06)),(33.78+i*.012,(x,y,z)),(34.1,(x,y,z))]); sk(b_,[(30.75,.001),(t0,.001),(t0+.2,.17),(34.1,.17)])
    tb=rope("tb",[(0,0,0),(-.14,0,.02),(-.24,0,.16),(-.22,.03,.36),(-.30,0,.52),(-.44,0,.58)],.085,.030); tb.location=(-.44,0,.32); tb.parent=b_; t1=32.95+i*.035; sk(tb,[(30.75,.001),(t1,.001),(t1+.12,1.75),(t1+.22,1.45),(34.1,1.45)]); visible(b_,S15); BB.append(b_)
    if i%3==0: snd("step_stone",t0+.28,.4,pitch=1.9)
    if i%4==1: snd("squish",t1+.08,.35,pitch=2)
visible(HK["root"],[(0,2.93)])
# ========== SEWER ==========
S2=sp(2); X=SW; 
boxes("sw_h",[(X,WY+.25,2,8,.5,4,0),(X,WY+.19,.22,8,.5,.44,1),(X+1.0,WY-.02,1.75,1.05,.08,1.6,2),(X+1.0,WY-.05,1.75,.86,.04,1.45,3),(X+1.0,WY-.075,1.75,.045,.03,1.45,2)],["yel1","plinth","wht","glass"],.01)
boxes("sw_s",[(X+1+s*.73,WY-.055,1.75,.40,.035,1.45,0) for s in(-1,1)]+[(X+1+s*.73,WY-.078,1.08+i*.084,.30,.028,.03,1) for s in(-1,1) for i in range(17)],["shg","shg2"],.004)
paving("sw_p",X-4,X+4,YC,6,.55,.335,["slab0","slab1","slab2","slab3"],.06); potplant(X-.7,2.6,1.2); 
TZ,TR,TY=-1.42,.80,YC   # the tunnel
def layer(z1,z0,m): box("ly",(X,YC+1.6,(z1+z0)/2),(9,3.2,z1-z0),m,0)
layer(-.06,-.18,"sand"); layer(-.18,-.36,"gravel"); layer(-2.55,-4.2,"deep")
v=[];f=[]; n_=28   # earth around the tunnel: front face with a round hole is a straight band here, so two slabs are enough
box("ly",(X,YC+1.6,(-.36+TZ+TR+.12)/2),(9,3.2,-.36-(TZ+TR+.12)),"earth",0); box("ly",(X,YC+1.6,(TZ-TR-.12-2.55)/2),(9,3.2,2.55-abs(TZ-TR-.12)),"earth",0); box("ly",(X,YC+2.3,TZ),(9,1.8,2*TR+.3),"earth",0)
def tunnel(x0,x1):
    v=[];f=[];mi=[]; na=15
    for j in range(na):
        a0=-PI/2+PI*j/na; a1=-PI/2+PI*(j+1)/na; nx=int((x1-x0)/.25)
        for i in range(nx+1):
            xa=x0+(i-(.5 if j%2 else 0))*.25+.006; xb=xa+.238; b=len(v); g=.008
            for xx in(xa,xb):
                for aa in(a0+g,a1-g):
                    for rr in(TR,TR+.12): v.append((xx,TY+rr*math.cos(aa),TZ+rr*math.sin(aa)))
            for q in[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: f.append(tuple(b+k for k in q)); mi.append(R.randrange(4))
    me=bpy.data.meshes.new("tun"); me.from_pydata(v,[],f); o=link(bpy.data.objects.new("tun",me)); [me.materials.append(M["br%d"%i]) for i in range(4)]
    for p,k in zip(me.polygons,mi): p.material_index=mi[(p.index//6)*6]
    bv=o.modifiers.new("b","BEVEL"); bv.width=.006; bv.segments=2; bv.limit_method="NONE"; smooth(o); o.modifiers.new("w","WEIGHTED_NORMAL")
tunnel(X-4,X+4); lathe("mort",[(TR+.05,-4),(TR+.05,4)],"conc0",(X,TY,TZ),n=60,rot=(0,PI/2,0)).modifiers.clear()
bpy.data.objects.remove(bpy.data.objects[[o.name for o in bpy.data.objects if o.name.startswith("mort")][-1]])
box("led",(X,TY+.58,TZ-.42),(8,.56,.34),"conc0",.015); wa=box("wat",(X,TY+.16,TZ-.62),(12,.31,.46),"watr",0); lk(wa,[(4.5,(X-.8,TY+.16,TZ-.62)),(7.78,(X+.8,TY+.16,TZ-.62))],"LINEAR"); LZ=TZ-.25
WB=empty("WB",(X,TY,TZ)); parent([box("wl",(0,-.002,-.395),(12,.008,.014),"wtop",0)]+[ball("wb",(R.uniform(-3,3),.003,R.uniform(-.70,-.43)),R.uniform(.006,.016),"wtop",seg=8) for i in range(90)]+[box("wr",(R.uniform(-3,3),R.uniform(.05,.28),-.388),(R.uniform(.10,.30),.010,.004),"wtop",.002) for i in range(40)],WB); lk(WB,[(4.5,(X-.8,TY,TZ)),(7.78,(X+.8,TY,TZ))],"LINEAR"); visible(WB,S2)
for x in(-1.35,1.05): cyl("lpw",(X+x,TY+.72,TZ+.42),.05,.10,"irn",rot=(PI/2,0,0)); ball("lbw",(X+x,TY+.62,TZ+.36),.065,"bulb",seg=16)
def suitcase(m,s=1):
    e=empty("sc"); parent([box("s",(0,0,-.17),(.36,.13,.26),m,.025,4),box("sb",(-.10,0,-.17),(.03,.136,.266),"band",.004),box("sb",(.10,0,-.17),(.03,.136,.266),"band",.004),curve("sh",[(-.06,0,-.04),(-.05,0,.01),(.05,0,.01),(.06,0,-.04)],.012,"irn")],e); e.scale=(s,s,s); return e
SRT=[]
for i in range(5):
    r=rat("SR%d"%i,("fur2","fur","fur3")[i%3],True); upright(r); s=.54; at(r,X,TY,LZ,0,s); x0=X-1.15-i*.60; dly=5.35; dist=1.95; end_=x0+dist
    trot(r,5.3,7.78,(x0,TY+.52),(end_+.1,TY+.50),z=LZ,hz=4.2,two=True,step="step_stone" if i<2 else None,vol=.3)
    r["fR"].rotation_euler=(0,.2,0); c=suitcase(("lea1","lea2","lea3")[i%3]); c.parent=r["fR"]; c.location=(.03,-.05,-.20); c.rotation_euler=(0,.85,0); rk(c,[(5.3+k*.24,(0,.85+(.12 if k%2 else -.12),0)) for k in range(11)]); limbw=r["fL"]; limbw.rotation_euler=(0,-1.0,0)
    if i in(0,2): rk(r["fL"],[(5.3+k*.18,(0,-1.9+(.35 if k%2 else -.35),0)) for k in range(14)])
    rk(r["head"],[(5.3,(0,1.05,0)),(6.2+i*.1,(0,1.0,-.9)),(6.9,(0,.8,-1.1)),(7.6,(0,1.05,-.6))]); visible(r["root"],[(5.3,7.78)]) if x0+.4<X-1.0 else visible(r["root"],S2); SRT.append(r)
SF=rat("SF","fur",True); upright(SF,-.0); at(SF,X+.4,TY+.205,TZ-.40,.0,.44); SF["root"].rotation_euler=(0,-.12,-.35); lk(SF["root"],[(4.5,(X+.05,TY+.205,TZ-.56)),(5.3,(X+.22,TY+.205,TZ-.58)),(6.1,(X+.38,TY+.205,TZ-.55)),(6.9,(X+.52,TY+.205,TZ-.58)),(7.78,(X+.68,TY+.205,TZ-.56))]); rk(SF["head"],[(4.5,(0,.1,-.4)),(5.8,(0,.0,-.9)),(6.8,(0,.1,.3)),(7.7,(0,.0,-.8))]); visible(SF["root"],S2)
for k,s in(("L",1),("R",-1)): rk(SF["f"+k],[(4.5+j*.4,(0,.5*s*(1 if j%2 else -1),0)) for j in range(9)]); rk(SF["h"+k],[(4.5+j*.4,(0,-.4*s*(1 if j%2 else -1),0)) for j in range(9)])
snd("splash",6.35,.45,pitch=1.2); snd("stream",4.9,.7,dur=2.85); snd("swim",5.6,.4); snd("leather",6.5,.3); snd("leather",7.1,.3)
# ========== OFFICE ==========
X=OF; SO=sp(5,6); OW=2.1
for i in range(17): box("of",(X-2.3+i*.28,.3,-.02),(.275,5.2,.04),"floorU",.003,1)
boxes("ow",[(X,OW+.1,2.3,4.7,.2,4.6,0),(X,OW-.02,.45,4.7,.04,.9,1),(X,OW-.04,.92,4.7,.06,.06,2),(X,OW-.03,.07,4.7,.06,.14,2)]+[(X+s*2.35,.4,2.3,.2,3.6,4.6,0) for s in(-1,1)],["offw","mint","wht"],.006)
box("sk",(X-1.05,OW-.02,1.85),(.80,.02,1.35),"sky_",0); boxes("swi",[(X-1.05+a*.44,OW-.05,1.85,.09,.08,1.49,0) for a in(-1,1)]+[(X-1.05,OW-.05,1.85+b*.70,.786,.078,.09,0) for b in(-1,1)]+[(X-1.05,OW-.06,1.20+i*.095,.80,.05,.022,1) for i in range(15)],["wht","shg2"],.004)
SHV=[(X+.95,OW-.17,z,1.35,.32,.04,0) for z in(1.02,1.45,1.88,2.31)]+[(X+.95+s*.68,OW-.17,1.66,.04,.32,1.32,0) for s in(-1,1)]; boxes("shv",SHV,["walnut"],.005); BK=[]; q=random.Random(3)
for z in(1.04,1.47,1.90):
    x=X+.32
    while x<X+1.55: w_=q.uniform(.05,.10); h_=q.uniform(.24,.34); BK.append((x+w_/2,OW-.16,z+h_/2,w_-.006,.22,h_,q.randrange(4))); x+=w_
boxes("bks",BK,["lea1","lea2","pap","lea3"],.006)
DT=.80; DY=.72; boxes("dsk",[(X,DY,DT-.03,1.75,.80,.06,0),(X,DY-.36,DT-.40,1.60,.04,.66,1),(X-.80,DY,.36,.08,.70,.72,1),(X+.80,DY,.36,.08,.70,.72,1)]+[(X+a*.40,DY-.385,DT-.36,.62,.02,.46,0) for a in(-1,1)],["walnut","oakx"],.010)
FN=empty("FN",(X,.75,2.72)); parent([cyl("f0",(0,0,0),.09,.14,"brass"),cyl("f1",(0,0,.35),.018,.6,"brass")]+[box("fb",(.42*math.cos(a),.42*math.sin(a),-.03),(.70,.16,.018),"oakx",.006,rot=(.18,0,a)) for a in(0,PI/2,PI,3*PI/2)],FN); keys(FN,"rotation_euler",[(12.5,(0,0,0)),(16.75,(0,0,11))],"LINEAR")
CK=figure("CK","brown","indigo",head="hair",shoe="boot"); eyes(CK); parent([lathe("vz",[(.108,.140),(.112,.150),(.112,.168),(.108,.176)],"shg2",sy=1.05),ball("ns",(0,.112,.085),.018,"skin",(.8,1,1),12)],CK["head"]); pos(CK,12.5,X+.28,1.35,-.06,PI); neutral(CK,12.5); visible(CK["root"],SO)
B1_=bucket("OB",(X-.30,DY-.02,DT),1.25,seed=2); lk(B1_,[(12.5,(X-.30,DY-.02,DT+.40)),(12.72,(X-.30,DY-.02,DT)),(16.8,(X-.30,DY-.02,DT))]); rk(B1_,[(12.5,(0,.12,0)),(12.72,(0,0,0)),(12.8,(0,-.04,0)),(12.9,(0,0,0))]); snd("metal",12.72,.9,pitch=.7); snd("wood",12.72,.8,pitch=.7)
for k,s in(("L",-1),("R",1)): limb(CK,"sh"+k,[(12.5,(1.05,0,0)),(13.2,(1.05,0,0)),(13.5,(1.0,-s*.35,0)),(14.6,(1.0,-s*.35,0)),(15.2,(1.0,-s*.3,0)),(15.7,(1.1,-s*2.2,0)),(16.6,(1.1,-s*2.4,0))]); limb(CK,"el"+k,[(12.5,(.9,0,0)),(13.5,(.8,0,0)),(15.2,(.8,0,0)),(15.7,(.3,0,0))])
limb(CK,"head",[(12.5,(-.25,0,.35)),(13.0,(-.3,0,.4)),(13.4,(.0,0,0)),(13.8,(-.3,0,.4)),(14.3,(.05,0,.6)),(14.62,(.05,0,.4)),(15.1,(-.1,0,-.5)),(15.6,(.3,0,0)),(16.6,(.35,0,0))]); lk(CK["root"],[(12.5,(X+.28,1.35,-.06)),(15.9,(X+.28,1.35,-.06)),(16.3,(X+.28,1.35,-.20)),(16.7,(X+.28,1.35,-.35))])
tl2=empty("TL2",(X+.30,DY-.18,DT+.02)); parent([box("lg",(0,0,0),(.42,.30,.03),"pap",.004),box("lg2",(0,.0,-.012),(.45,.33,.012),"lea3",.004)],tl2); PN_=curve("pn",[(0,0,0),(.03,.02,.17)],.006,"ink"); lk(PN_,[(13.0,(X+.22,DY-.15,DT+.04)),(13.2,(X+.36,DY-.17,DT+.04)),(13.4,(X+.22,DY-.19,DT+.04)),(13.6,(X+.36,DY-.21,DT+.04)),(13.8,(X+.22,DY-.23,DT+.04)),(14.0,(X+.36,DY-.25,DT+.04)),(14.6,(X+.36,DY-.25,DT+.04))]); snd("pen",13.02,.7,dur=1.0); visible(PN_,sp(5)); visible(tl2,SO)
XB=[(-.62,.12,13.42),(-.02,.16,13.72),(.62,.16,14.02)]
for i,(dx,dy,t) in enumerate(XB): b_=bucket("OX%d"%i,(X+dx,DY+dy,DT),1.0,seed=5+i); lk(b_,[(12.5,(X+dx,DY+dy-.3,DT+1.9)),(t-.32,(X+dx,DY+dy-.3,DT+1.9)),(t,(X+dx,DY+dy,DT)),(16.8,(X+dx,DY+dy,DT))]); visible(b_,[(t-.32,16.7)]); snd("metal",t,.7,pitch=.75); snd("wood",t,.6,pitch=.8)
for i in range(6):
    t=14.68+i*.10; x=X-.72+i*.285; b_=bucket("OY%d"%i,(x,DY-.62,0),1.15,seed=15+i); lk(b_,[(14.62,(x,DY-.72,1.9)),(t-.3,(x,DY-.72,1.9)),(t+.05,(x,DY-.72,0)),(16.8,(x,DY-.72,0))]); visible(b_,[(max(14.62,t-.3),16.7)]); snd("metal",t+.05,.6,pitch=.7+.03*i)
PM=pile("PM",1.30,1.75,1500,.36,.017,4); PM.location=(X+.18,.38,-.02); sk(PM,[(12.5,(.5,.5,.001)),(15.30,(.5,.5,.001)),(15.55,(.75,.75,.30)),(15.85,(.88,.85,.68)),(16.15,(1,.92,1.0)),(16.7,(1.02,.94,1.06))]); visible(PM,[(15.3,16.7)])
v0=[];f0=[]; q=random.Random(8); tails(v0,f0,q,0,0,0,.34,.017); FTm=mesh_("ftm",v0,f0,"au").data; bpy.data.objects.remove(bpy.data.objects["ftm"])
for i in range(110):
    q=random.Random(i+50); t=15.0+1.55*i/110; x=X+.05+q.gauss(0,.30); y=.35+q.gauss(0,.22); zt=min(1.8,max(.3,(t-15.2)*1.7)) if abs(x-X)<.35 else .5; o=inst("ft",FTm,(x,y,3),0,1); lk(o,[(t-.35,(x,y,3.2)),(t+.05,(x+q.uniform(-.05,.05),y,zt-.05))],"LINEAR"); rk(o,[(t-.35,(q.random()*6,q.random()*6,q.random()*6)),(t+.05,(q.random()*6,q.random()*6,q.random()*6))],"LINEAR"); visible(o,[(max(14.62,t-.35),16.7)])
snd("gravel" if False else "leaves",15.25,1.0,pitch=.8); snd("cloth",15.4,.8,pitch=.8); snd("leaves",15.7,1.1,pitch=.7); snd("leaves",16.15,1.1,pitch=.65); snd("cloth",16.3,.8,pitch=.7); snd("wood",15.6,.7,pitch=.5); snd("creak",16.0,.5,pitch=.6,dur=.5)
for o in kids(B1_): pass
visible(B1_,SO)
# ========== FARM ==========
X=FA; SF_=sp(16,20)
from mathutils import noise
def ground(x0,x1,y0,y1,n,h,m,name):
    nx,ny=int((x1-x0)/n),int((y1-y0)/n); v=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,h(x0+(x1-x0)*i/nx-X,y0+(y1-y0)*j/ny)) for j in range(ny+1) for i in range(nx+1)]; f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; return mesh_(name,v,f,m)
ground(X-14,X+16,-9,4.2,.4,lambda x,y:-.02+.03*noise.noise((x*.8,y*.8,0)),"grass","gg"); box("yard",(X,.8,-.045),(5.2,4.6,.10),"dirt",.04)
ground(X-40,X+45,4.2,40,1.2,lambda x,y:-.25+.05*noise.noise((x,y,0)),"rice2","gf")
ground(X-60,X+60,26,60,1.5,lambda x,y:-1+max(0,(y-26)/14)*(3.2+3.2*noise.noise((x*.10,.3,2)))*(1 if y<44 else max(0,1-(y-44)/16)),"hill1","h1"); ground(X-90,X+90,55,95,2.5,lambda x,y:-1+max(0,min(1,(y-55)/16))*(9+9*noise.noise((x*.05,.9,5))),"hill2","h2")
PD=[]; q=random.Random(2)
for j in range(4):
    for i in range(-5,6):
        PD.append((X+i*5.2+(j%2)*2,7.0+j*5.0,-.16+j*.02,4.8,4.5,.10,q.choice([0,0,1,2])))
boxes("pd",PD,["rice","rice2","padw"],.03)
v=[];f=[]
for i in range(1500):   # rice plants
    x=q.uniform(-9,10); y=q.uniform(4.9,13); b=len(v); h=q.uniform(.22,.42); a=q.uniform(0,3.1); c_,s_=math.cos(a)*.05,math.sin(a)*.05; v+=[(X+x-c_,y-s_,-.12),(X+x+c_,y+s_,-.12),(X+x+q.uniform(-.1,.1),y,-.12+h)]; f.append((b,b+1,b+2))
mesh_("rp",v,f,"blade")
v=[];f=[]
for i in range(6500):
    x=q.uniform(-7,8); y=q.uniform(-4.5,4.1)
    if abs(x)<2.6 and -1.5<y<3.1: continue
    b=len(v); h=q.uniform(.05,.13); a=q.uniform(0,3.1); c_,s_=math.cos(a)*.008,math.sin(a)*.008; v+=[(X+x-c_,y-s_,-.02),(X+x+c_,y+s_,-.02),(X+x+q.uniform(-.05,.05),y,h)]; f.append((b,b+1,b+2))
mesh_("gp",v,f,"blade")
for x,y,h,sd in((-4.6,4.5,4.2,11),(5.0,3.9,4.6,12),(7.6,6,5.2,13),(-8.5,8,5,14)): frond_palm(X+x,y,h,sd,1.2)
def barn(x,y,s=1,open_=False):
    e=empty("bn",(X+x,y,0)); P=[]; w,d,h=3.0,2.4,2.25; n=15
    P.append(boxes("bw",[(-w/2+(i+.5)*w/n,0,h/2,w/n-.012,.05,h,0) for i in range(n) if not(open_ and abs(-w/2+(i+.5)*w/n)<.72)]+([(0,0,h-.13,1.5,.05,.26,0)] if open_ else [])+[(a*w/2,d/2,h/2,.05,d,h,0) for a in(-1,1)]+[(0,d,h/2,w,.05,h,0)]+[(a*w/2,-.02,h/2,.12,.12,h,1) for a in(-1,1)]+[(0,-.04,h,w+.1,.10,.10,1)],["plk","bamb2"],.006))
    v=[(-w/2,0,h),(w/2,0,h),(-w/2,d,h),(w/2,d,h),(-w/2,d/2,h+1.0),(w/2,d/2,h+1.0)]; me=bpy.data.meshes.new("gb"); me.from_pydata(v,[],[(0,4,2),(1,3,5)]); P.append(link(bpy.data.objects.new("gb",me),"plk"))
    for sg in(-1,1):
        o=box("tr",(0,d/2+sg*.78,h+.42),(w+.7,1.95,.22),"thatch",.07,4,rot=(-sg*.70,0,0)); P.append(o)
    P.append(cyl("rdg",(0,d/2,h+1.05),.13,w+.7,"thatch",rot=(0,PI/2,0)))
    v=[];f=[]
    for i in range(170): xx=-w/2-.35+(w+.7)*i/170; tube(v,f,[(xx,-.36,h-.02+.0),(xx+q.uniform(-.02,.02),-.42,h-.14-q.uniform(0,.08))],.012,4,.004)
    P.append(mesh_("tf",v,f,"straw")); parent(P,e); e.scale=(s,s,s); return e
BN=barn(0,3.2-1.0,1,True); barn(-7.0,14,1.0); barn(7.0,19,1.0); barn(-1.5,24,1.0); BYF=2.2
DL=empty("DL",(X-.75,BYF-.05,0)); DRr=empty("DRr",(X+.75,BYF-.05,0))
for e,s in((DL,1),(DRr,-1)): parent([boxes("dd",[(s*(.045+i*.095+.0),0,.99,.088,.04,1.94,0) for i in range(8)]+[(s*.375,-.03,z,.72,.03,.10,1) for z in(.38,1.62)],["shg2","bamb2"],.005)],e); rk(e,[(34.1,(0,0,0)),(39.62,(0,0,0)),(40.0,(0,0,-s*1.95)),(40.12,(0,0,-s*1.85)),(40.6,(0,0,-s*1.88))])
box("inb",(X,BYF+2.2,1.1),(2.9,.05,2.2),"barnd",0)
def fence(x0,y0,x1,y1,n):
    for i in range(n+1): u=i/n; x,y=x0+(x1-x0)*u,y0+(y1-y0)*u; cyl("fp",(X+x,y,.36),.032,.80,"bamb",n=14); 
    L=math.dist((x0,y0),(x1,y1)); a=math.atan2(y1-y0,x1-x0)
    for z in(.30,.58): cyl("fr",(X+(x0+x1)/2,(y0+y1)/2,z),.024,L+.15,"bamb2",rot=(0,PI/2,a),n=12)
# the pig pen (left) and the chicken corner (right)
fence(-4.1,-.2,-2.0,-.2,5); fence(-4.1,1.9,-2.0,1.9,5); fence(-4.1,-.2,-4.1,1.9,5); fence(-2.0,.7,-2.0,1.9,3)
box("mud",(X-3.05,.85,-.0),(1.9,1.9,.05),"earth",.02); boxes("tro",[(X-3.05,.75,.10,1.0,.34,.04,0),(X-3.05,.59,.19,1.0,.04,.18,0),(X-3.05,.91,.19,1.0,.04,.18,0),(X-3.55,.75,.19,.04,.36,.18,0),(X-2.55,.75,.19,.04,.36,.18,0)],["plk"],.006)
boxes("coop",[(X+3.0,1.75,1.12,1.5,.75,.05,0),(X+3.0,1.75,.38,1.5,.75,.05,0),(X+3.0,2.10,.75,1.5,.04,.74,0)]+[(X+3.0+a*.765,1.755,.62,.05,.76,1.07,0) for a in(-1,1)]+[(X+3.0,1.76,.75,.045,.70,.685,0)]+[(X+3.0+a*.66,1.42,.12,.07,.07,.26,1) for a in(-1,1)],["plk","bamb2"],.006); box("crf",(X+3.0,1.70,1.24),(1.8,1.15,.14),"thatch",.05,4,rot=(-.18,0,0))
for x in(2.62,3.38):
    v=[];f=[]
    for i in range(70): a=q.uniform(0,6.28); d=q.uniform(.12,.24); tube(v,f,[(X+x+d*math.cos(a+k*.35),1.62+d*.8*math.sin(a+k*.35),.43+.05*(d/.24)+.02*k) for k in range(4)],.008,4,.005)
    mesh_("nest",v,f,"straw")
fe=[]; 
for i,(x,y) in enumerate(((2.75,1.18),(3.35,1.05))):
    v=[(0,0,0),(.05,.022,.004),(.13,.018,.006),(.17,0,.01),(.13,-.018,.006),(.05,-.022,.004)]; o=mesh_("fe",v,[(0,1,2,3,4,5)],"eyew"); lk(o,[(38.7,(X+x,y,.75)),(38.95,(X+x+.10,y,.50)),(39.2,(X+x-.04,y,.28)),(39.5,(X+x+.05,y,.12))]); rk(o,[(38.7,(.3,.2,0)),(39.1,(-.4,.5,.8)),(39.5,(.2,-.2,1.4))]); visible(o,sp(19))
fly=[]
I1=official("I1"); I2=official("I2"); walk(I1,34.0,36.22,(-1.9,-2.7),(-.75,-1.05)); walk(I2,34.0,36.22,(-1.0,-3.0),(.15,-1.25),ph0=1.5)
for g,x,y,hd,o_ in((I1,-.72,-.15,.95,0),(I2,.62,-.25,-.65,.2)):
    walk(g,36.22,37.1+o_*.5,(X*0+x-.35,y-1.15),(x,y),stop=True); stand(g,37.15+o_*.5,x,y,hd*.35); neutral(g,37.16+o_*.5); rk(g["head"],[(37.2,(0,0,0)),(37.5,(0,0,hd)),(37.9,(0,0,hd))])
for g in(I1,I2):
    for fc in fcurves(g["root"]):
        if fc.data_path=="location" and fc.array_index==0:
            for k in fc.keyframe_points: k.co.y+=X
    visible(g["root"],sp(16,17)+sp(20))
for k in range(9): snd("step_grass",34.3+k*.33,.4)
for t in(36.4,36.65,36.9,37.1): snd("step_gravel",t,.5)
for g,x,y,rz in((I1,-.80,-.10,-.25),(I2,.82,-.15,.25)):
    pos(g,39.55,X+x,y,0,rz); neutral(g,39.55); lk(g["root"],[(39.55,(X+x,y,0)),(40.05,(X+x,y,0)),(40.2,(X+x*1.08,y-.10,.05)),(40.32,(X+x*1.12,y-.16,0)),(40.6,(X+x*1.12,y-.16,0))])
    for k,s in(("L",-1),("R",1)): limb(g,"sh"+k,[(39.55,(.2,-s*.1,0)),(40.0,(.2,-s*.1,0)),(40.2,(.35,-s*.55,0)),(40.6,(.35,-s*.45,0))]); limb(g,"el"+k,[(39.55,(.3,0,0)),(40.2,(1.2,0,0))])
# rats in rows inside
boxes("shl",[(X,BYF+1.95-k*.42,.12+.30*(3-k)-.17,2.6,.40,.05,0) for k in range(4)],["bamb2"],.006); RI=[]
for k in range(4):
    for i in range(8):
        x=X-.98+i*.28+(k%2)*.10; y=BYF+1.95-k*.42; z=.12+.30*(3-k)-.145; o=inst("ri",RUT[(i+k)%3],(x,y,z),-PI/2+random.Random(i*9+k).uniform(-.35,.35),.33); visible(o,sp(20)); q=random.Random(i+k*8); L=[(39.55,(x,y,z))]; t=39.7+q.random()*.3
        lk(o,[(39.55,(x,y,z)),(t,(x,y,z)),(t+.1,(x,y,z+.05)),(t+.2,(x,y,z)),(40.3,(x,y,z)),(40.6,(x,y,z))]); r0=o.rotation_euler[2]; rk(o,[(39.55,(0,0,r0+q.uniform(-1.2,1.2))),(40.05,(0,0,r0)),(40.6,(0,0,r0))])
FM=local("FM","indigo","brown"); pos(FM,39.55,X+.42,BYF+.34,0,PI/2); neutral(FM,39.55); rk(FM["root"],[(39.55,(0,0,PI/2)),(40.0,(0,0,PI/2)),(40.22,(0,0,PI+.25)),(40.6,(0,0,PI+.25))]); limb(FM,"shR",[(39.55,(.9,0,0)),(39.8,(1.2,0,0)),(40.0,(.9,0,0)),(40.2,(.75,0,0)),(40.6,(.75,0,0))]); limb(FM,"elR",[(39.55,(.5,0,0)),(40.6,(.35,0,0))]); limb(FM,"shL",[(39.55,(.5,.1,0)),(40.2,(.2,1.0,0)),(40.6,(.2,.9,0))]); limb(FM,"elL",[(39.55,(.4,0,0)),(40.2,(.9,0,0))]); visible(FM["root"],sp(20))
FB=bucket("FB",(0,.02,-.50),.72,False); FB.parent=FM["elR"]; FB.rotation_euler=(-1.4,0,0); parent([curve("fh",[(.15*math.cos(a),0,.25+.26*math.sin(a)) for a in[PI*k/10 for k in range(11)]],.007,"irn"),lathe("fg",[(.13,.18),(.09,.21),(.01,.225)],"straw",n=24)],FB); visible(FB,sp(20))
light("AREA","bnf",(X,-1.6,1.6),(X+.2,BYF+.6,.8),50,(1,.92,.8),sp(20),shape="DISK",size=.9); light("AREA","bnl",(X,BYF-.35,2.05),(X,BYF+1.4,.5),150,(1,.85,.6),sp(20),shape="RECTANGLE",size=1.3,size_y=.3)
snd("creak",39.62,.9,pitch=.7,dur=.42); snd("gate",39.98,.9); snd("step_gravel",40.32,.7); snd("squish",40.1,.4,pitch=2); snd("tin",40.24,.6,pitch=.9); snd("wind_soft",37.95,.6,dur=1.6); snd("creak",38.05,.35,pitch=1.1,dur=.5); snd("wood_light",38.8,.35,pitch=.8)
# a small gate at the pen that swings, still empty
GT=empty("GT",(X-2.0,.70,0)); parent([cyl("g",(0,-.42,z),.022,.84,"bamb2",rot=(PI/2,0,0),n=12) for z in(.25,.60)]+[cyl("g",(0,-.80,.42),.026,.60,"bamb",n=12),cyl("g",(0,-.42,.42),.02,.42,"bamb",n=12)],GT); rk(GT,[(34,(0,0,.9)),(37.95,(0,0,.9)),(38.35,(0,0,.45)),(38.7,(0,0,.75))])
# ========== LAST ==========
SL=sp(21,23); MX,MY=.15,2.02; ML=pile("ML",1.62,1.52,2100,.40,.020,9,.24); ML.location=(MX,MY-.02,-.12); ML.scale=(1,.60,1); visible(ML,SL)
J=official("J"); JZ=.55; pos(J,40.6,MX,MY-.02,JZ,PI); neutral(J,40.6); visible(J["root"],SL)
for k,s in(("L",-1),("R",1)): limb(J,"hip"+k,[(40.6,(1.25,-s*.22,0)),(46.5,(1.25,-s*.22,0))]); limb(J,"kn"+k,[(40.6,(-.75,0,0)),(46.5,(-.75,0,0))])
BX=empty("BX",(MX,MY-.42,1.41)); parent([boxes("bx",[(0,0,0,.40,.28,.02,0),(0,-.13,.09,.40,.02,.18,0),(0,.13,.09,.40,.02,.18,0),(-.19,0,.09,.02,.28,.18,0),(.19,0,.09,.02,.28,.18,0)],["shg"],.005),box("bl",(0,-.145,.12),(.07,.02,.07),"brass",.008)],BX); LDx=empty("LDx",(0,.14,.19)); parent([box("bd",(0,-.14,.01),(.41,.29,.025),"shg2",.006)],LDx); LDx.parent=BX; LDx.rotation_euler=(-2.5,0,0); visible(BX,SL)
B_=(MX,MY-.48,1.51); lk(BX,[(40.6,B_),(41.0,B_),(41.35,(MX,MY-.50,1.77)),(41.9,(MX,MY-.50,1.77)),(42.2,(MX,MY-.48,1.53)),(43.4,(MX,MY-.48,1.43)),(46.5,(MX,MY-.48,1.43))]); rk(BX,[(40.6,(.25,0,0)),(41.0,(.25,0,0)),(41.35,(2.7,0,0)),(41.5,(2.5,.1,0)),(41.65,(2.8,-.1,0)),(41.8,(2.6,.1,0)),(41.95,(2.7,0,0)),(42.2,(.45,0,0)),(43.4,(.3,0,0)),(46.5,(.3,0,0))])
for k,s in(("L",-1),("R",1)): limb(J,"sh"+k,[(40.6,(1.05,-s*.02,0)),(41.0,(1.05,-s*.02,0)),(41.35,(1.50,0,0)),(41.9,(1.50,0,0)),(42.25,(1.05,0,0)),(43.5,(1.0,0,0)),(46.5,(1.0,0,0))]); limb(J,"el"+k,[(40.6,(.95,s*.25,0)),(41.35,(.7,s*.25,0)),(41.9,(.7,s*.25,0)),(42.25,(.95,s*.25,0)),(43.5,(.75,s*.25,0)),(46.5,(.75,s*.25,0))])
limb(J,"head",[(40.6,(-.35,0,0)),(41.0,(-.35,0,0)),(41.4,(-.05,0,0)),(41.95,(-.1,0,0)),(42.3,(-.1,0,.6)),(42.8,(-.25,0,.7)),(43.2,(-.25,0,-.6)),(43.65,(-.3,0,-.5)),(44.2,(-.3,0,.6)),(44.9,(.0,0,0)),(45.4,(.05,.18,0)),(46.5,(.05,.18,0))])
bt=coin("BT",(MX,MY-.55,1.3),.05); lk(bt,[(40.6,(MX,MY-.5,1.75)),(41.62,(MX,MY-.52,1.78)),(41.9,(MX+.02,MY-.72,1.05)),(42.05,(MX+.05,MY-.95,.95)),(42.24,(MX+.1,MY-1.1,.55))]); rk(bt,[(41.6,(1,0,0)),(42.24,(6,2,1))]); visible(bt,[(41.62,42.25)])
snd("wood_light",41.05,.5); snd("tin",41.5,.6,pitch=.8); snd("tin",41.65,.6,pitch=.8); snd("tin",41.8,.6,pitch=.8); snd("coin",42.02,.9); snd("latch",41.3,.4)
# rats without tails everywhere
RL=[]; spots=[(-1.15,1.35,0,-.6),(1.35,1.30,0,-2.2),(-1.75,2.0,0,.1),(1.9,1.95,0,2.6),(-.75,.95+.12,0,-2.4),(.95,.98+.1,0,-.8),(-1.55,.35,-.10,-1.2),(1.75,.30,-.10,-2.0),(-2.35,1.4,0,-.9),(2.6,1.35,0,-2.3),(DX-.6,2.45,.20,-.8),(DX+.35,2.5,.20,-1.8),(.75,WY-.12,.89,-1.2),(.45,WY-.14,.89,-1.9),(-3.7,WY-.12,.89,-1.5),(2.95,WY-.12,.89,-1.5),(DX-.7,2.35,3.68,-1.3),(DX,2.38,3.68,-1.6),(DX+.7,2.35,3.68,-1.9),(2.4,2.35,3.68,-1.3),(3.1,2.35,3.68,-1.7),(3.7,2.35,3.68,-1.9),(3.15,2.35,.22,-1.7),(-3.1,1.9,0,-.4),(3.3,1.7,0,-2.7),(-.60,1.90,.48,-1.4),(.93,1.90,.46,-1.7)]
for i,(x,y,z,rz) in enumerate(spots):
    q=random.Random(i+7); up=i%3!=0 or z>3; o=inst("rl",(RU if up else RN)[i%3],(x,y,z),rz,.46 if z<3 else .52); visible(o,sp(22,23)); L=[];t=42.25+q.random()*.5; L.append((42.25,(x,y,z)))
    while t<46.0: L+=[(t,(x,y,z)),(t+.10,(x,y,z+.07)),(t+.20,(x,y,z))]; t+=q.uniform(.5,1.1)
    lk(o,L); ry=rz; rk(o,[(42.25,(0,0,ry)),(43.65+q.random()*.6,(0,0,ry)),(44.5+q.random()*.4,(0,0,ry+q.choice([-1,1])*q.uniform(.4,1.0))),(46.4,(0,0,ry))])
for i in range(7):   # a line of tailless rats marches past
    r=rat("PRD%d"%i,("fur","fur2","fur3")[i%3],False,True); at(r,0,0,0,0,.52); x0=-2.3+i*.72-1.2; trot(r,42.1,43.70,(x0,1.02+.0),(x0+1.9,1.02),z=0,hz=5,step="step_stone" if i==2 else None,vol=.4); visible(r["root"],sp(22))
for k in range(12): snd("step_stone",44.0+k*.21,.22,pitch=1.8)
# the first rat again, in the same place
lk(HK["root"],[(43.65,(hx+.05,.62,-.10)),(46.5,(hx+.05,.62,-.10))]) if False else None
HK=rat("HK2","fur",False,True); at(HK,0,0,0,0,hs); visible(HK["root"],sp(23)); q=HK["root"]; F_=Vector((-.28,.98,0)); lk(q,[(43.65,F_+Vector((-1.5,0,0))),(44.2,F_+Vector((-.7,0,0))),(44.55,F_),(45.42,F_),(45.52,F_+Vector((0,0,.08))),(45.62,F_),(46.5,F_)]); rk(q,[(43.65,(0,0,-.35)),(44.55,(0,0,-.35)),(44.8,(0,0,PI*.15)),(45.4,(0,0,PI*.15)),(46.5,(0,0,PI*.15))]); rk(HK["head"],[(43.65,(0,0,-.2)),(44.55,(0,0,-.4)),(44.95,(0,.05,-1.9)),(45.4,(0,.0,-1.95)),(46.5,(0,-.03,-2.0))]); keys(HK["body"],"scale",[(43.65,(1,1,1)),(45.4,(1,1,1)),(45.52,(.94,1.02,1.07)),(45.7,(1,1,1)),(46.5,(1,1,1.02))])
for t in(43.8,43.95,44.1,44.25,44.4,44.55): HK["root"].location; snd("step_stone",t,.45,pitch=1.5)
snd("step_stone",45.62,.6,pitch=1.4)
m_("cld",(.95,.96,.98),.9,Emission_Color=(.9,.95,1,1),Emission_Strength=.55)
def cloud(x,y,z,s,seed):
    q=random.Random(seed); e=empty("cl",(x,y,z)); parent([ball("c",(q.uniform(-1.6,1.6)*s,q.uniform(-.3,.3)*s,q.uniform(0,.5)*s),q.uniform(.5,.9)*s,"cld",(1.2,1,.8),14) for i in range(9)],e); visible(e,DAYST+sp(16,20)); return e
for i,(x,y,z,k) in enumerate(((FA-9,70,24,3.2),(FA+10,75,30,3.6),(FA-1,80,37,3.0),(FA-24,80,33,4),(30,24,16,2.6),(36,14,20,2.4))): cloud(x,y,z,k,i)
LA1=empty("LA1",(2.6,2.4,2.55)); LA2=empty("LA2",(OF+.18,.38,2.28))
RP=box("RP",(0,0,0),(.016,.016,1),"lea1",0); visible(RP,[(17.2,18.55),(20.3,21.08)])
# ---------- light ----------
SUN=light("SUN","sun",(-5,-7,8),(0,0,0),5.6,(1,.88,.70),DAYST+S2+sp(16,20),angle=.05)
light("SUN","dusk",(-9,-3,3.2),(0,0,0),1.5,(1,.42,.16),EV,angle=.08); light("SUN","moonf",(5,-7,7),(0,0,0),.75,(.45,.58,1),EV,angle=.1)
light("AREA","ek",(1.0,-1.2,2.4),(1.9,1.6,.4),42,(1,.66,.36),EV,shape="DISK",size=1.2).visible_glossy=False
light("AREA","swk",(SW-.6,-1.4,-.9),(SW,1.4,-1.5),70,(1,.86,.66),S2,shape="DISK",size=1.4); light("POINT","sw1",(SW-1.35,TY+.45,TZ+.36),(0,0,0),9,(1,.62,.28),S2,shadow_soft_size=.06); light("POINT","sw2",(SW+1.05,TY+.45,TZ+.36),(0,0,0),9,(1,.62,.28),S2,shadow_soft_size=.06)
light("AREA","ofk",(OF-1.7,-1.7,2.9),(OF,.7,.9),150,(1,.86,.66),SO,shape="DISK",size=1.3); light("AREA","off",(OF+1.9,-1.9,1.9),(OF,.7,.9),45,(.65,.80,1),SO,shape="DISK",size=1.6); light("AREA","ofw",(OF-1.05,OW-.15,1.9),(OF+.1,0,.6),40,(.9,.95,1),SO,shape="RECTANGLE",size=.8,size_y=1.3)
light("AREA","pit",(HX,HY-.05,.9),(HX,HY,-.5),7,(1,.95,.85),[(18.55,20.3)],shape="DISK",size=.5)
daylight(((0,.62,1.05),(4.5,.62,1.0),(12.5,.35,.8),(16.7,.62,1.05),(21.08,.20,.16),(28.33,.62,1.05),(34.13,.62,1.1),(40.6,.62,1.05)))
# ---------- camera ----------
W=SW; O=OF; F=FA
shots([
 (0,    (.0,-.50,.90),(.035,1.72,.36),          (.0,-.40,.84),(.02,1.72,.35)),
 (2.93, (-1.9,-2.7,1.75),(3.3,1.9,1.25),        (-1.3,-2.5,1.55),(3.6,1.9,1.35)),
 (4.50, (W-.15,-2.0,.55),(W-.05,1.9,-.15),      (W+.0,-1.22,-1.18),(W+.0,1.4,-1.42)),
 (7.78, (.62,-2.15,.80),(.95,.6,.80),           (.80,-2.00,.68),(.95,.6,.78)),
 (9.35, (2.05,-.75,1.50),(1.45,2.6,1.42),        (1.60,-.35,1.55),(1.52,2.6,1.50)),
 (12.5, (O+.35,-1.35,1.55),(O+.0,.9,1.08),      (O+.10,-1.05,1.45),(O+.02,.9,1.10)),
 (14.62,(O+.20,-2.55,1.45),(O,.8,.98),          (O-.10,-2.85,1.60),(O,.8,1.02)),
 (16.70,(HX-.25,-3.05,1.05),(HX+.30,-.1,.72),   (HX-.05,-2.75,1.15),(HX+.32,-.1,.70)),
 (18.55,(HX-.10,HY-1.15,1.25),(HX,HY,-.16),     (HX+.02,HY-.80,1.05),(HX,HY+.02,-.16)),
 (20.30,(HX+.10,-2.45,1.25),(HX+.45,-.1,.95),   (HX+.20,-2.15,1.35),(HX+.50,-.1,1.02)),
 (21.08,(.05,-1.55,.80),(.05,1.8,.62),           (2.45,-1.30,.70),(2.50,1.8,.60)),
 (23.42,(1.30,-.35,.62),(1.80,1.42,.24),        (1.30,.02,.56),(1.70,1.42,.25)),
 (25.10,(1.80,-.45,.72),(2.02,1.55,.50),        (1.70,-.35,.60),(1.80,1.5,.30)),
 (27.05,(2.00,-.80,1.05),(2.15,1.7,.98),        (2.05,-.55,1.10),(2.15,1.7,1.00)),
 (28.33,(DX-.45,.70,.85),(DX-.30,2.42,.36),    (DX-.30,.85,.78),(DX-.27,2.42,.34)),
 (30.75,(DX+.30,.25,1.10),(DX+.08,2.2,.40),    (DX+.05,.22,1.05),(DX+.05,2.15,.40)),
 (34.13,(F+3.9,-7.2,4.4),(F-.5,4.8,.75),       (F+2.2,-6.0,2.5),(F-.45,4.5,1.05)),
 (36.22,(F+.9,-4.0,1.25),(F+.0,.8,1.02),        (F+.3,-3.7,1.15),(F+.0,.8,1.02)),
 (37.95,(F-2.85,-1.9,1.35),(F-3.02,.9,.25),      (F-2.95,-1.6,1.25),(F-3.02,.9,.25)),
 (38.70,(F+3.15,-.95,1.15),(F+3.0,1.7,.58),     (F+3.05,-.65,1.05),(F+3.0,1.7,.58)),
 (39.55,(F+.05,-2.75,1.35),(F,2.8,.92),        (F+.02,-2.15,1.25),(F,2.8,.92)),
 (40.60,(MX-.35,-.55,1.75),(MX,2.0,1.52),      (MX-.15,-.35,1.72),(MX,2.0,1.50)),
 (42.25,(.55,-1.95,.60),(.35,1.4,.62),          (.25,-1.85,.62),(.20,1.4,.65)),
 (43.65,(.10,-1.45,.95),(.10,1.7,.86),          (.02,-3.05,1.35),(.02,1.8,1.03)),
],END)
cut_holds(C_[1:-1])
def handL(): return G["elL"].matrix_world@Vector((0,.005,-.28))
RP.rotation_mode="QUATERNION"
for f in [*range(fr(17.2),fr(18.55)),*range(fr(20.3),fr(21.08))]:
    S.frame_set(f); a=LD.matrix_world@Vector((0,-.20,.05)); b=handL(); 
    if f<fr(17.32): a=b.lerp(a,max(0,(f-fr(17.2))/(fr(17.32)-fr(17.2))))
    RP.location=(a+b)/2; RP.rotation_quaternion=(b-a).to_track_quat("Z","Y"); RP.scale=(1,1,max(.01,(b-a).length))
    for p in("location","rotation_quaternion","scale"): RP.keyframe_insert(p,frame=f)
S.render.resolution_x,S.render.resolution_y=720,1280
finish(END,{"HA":(LA1,(0,0,0)),"DAY":(LA2,(0,0,0))},exposure=.05)
