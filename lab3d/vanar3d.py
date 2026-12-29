"""vanar3d (2026-12-29, mm_11_squirrel): vanaras with real fur and faces that laugh, look, blink; Ram from behind with muscles.  from vanar3d import *   (brings squirrel3d, myth3d and parts.py of mm_10)
V=vanara2("VA",kind 0..3,dens)  1.75 m before its scale, front +y; joints root, head, jaw, browL/R, lidL/R, eyeL/R, shL elL waL shR elR waR, legL legR, tail
face(V,[(t,jaw 0..1,lids 0 open..1 closed,brows -1 angry..1 up)])   laugh(V,t0,t1,phase)   armsv(V,[(t,left target,right target)]) hands reach a point (own space, front +y)   strut(V,t0,t1,a,b,z) walks
ram2("R")  from behind: bun of hair, locks, saffron dhoti and shawl, bow, quiver; arms(g,..) of parts.py"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H); sys.path.insert(0,os.path.join(_H,"ep","mm_10_sindoor"))
from squirrel3d import *
from parts import *
import parts
m_("skinB",(.050,.135,.300),.42,Subsurface_Weight=.12)
_l=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
KIND=[dict(a=(.40,.215,.095),b=(.20,.095,.040),f=(.60,.36,.24),cloth="cYe",gold="goldm"),dict(a=(.300,.165,.092),b=(.145,.077,.043),f=(.50,.29,.19),cloth="cRo",gold="goldm"),dict(a=(.50,.34,.18),b=(.27,.165,.085),f=(.64,.42,.30),cloth="cTe",gold="goldm"),dict(a=(.34,.30,.255),b=(.165,.140,.120),f=(.46,.31,.24),cloth="cPu",gold="goldm")]
for i,k in enumerate(KIND): k["f"]=tuple(c*f for c,f in zip(k["f"],(.80,.66,.60))); m_("vf%d"%i,k["f"],.55,Subsurface_Weight=.12); bump(M["vf%d"%i],45,.16,.003); m_("vl%d"%i,tuple(c*.62 for c in k["f"]),.5)
m_("eyeI",(.115,.045,.010),.12,Coat_Weight=1.0); m_("eyeB",(.86,.82,.74),.18,Coat_Weight=1.0); m_("tooth",(.88,.84,.74),.25,Coat_Weight=.5); m_("mouthD",(.13,.012,.012),.55); m_("tongue",(.62,.14,.13),.4,Subsurface_Weight=.2)
def vanara2(name="VA",kind=0,dens=1.0,scale=.86,cloth=True,tail_=True):
    def fur(o,n,ln,*a,r=.0003,**k):   # figures in the distance: fewer, longer, wilder hairs, so that the fur still shows
        if dens>=.8: return globals()["fur"](o,n,ln,*a,r=r,**k)
        L=(lambda p:1.55*ln(p)) if callable(ln) else 1.55*ln; k["lift"]=.52; k["jit"]=.42; return globals()["fur"](o,n,L,*a,r=r*1.7,**k)
    K=KIND[kind]; m=name+"m"; furmat_(m); fm="vf%d"%kind; g=muscles(name,m,.92,K["gold"],("hold","hold")); g["mat"]=M[m]; e=g["root"]
    bc=lambda p,u:_l(_l(K["b"],K["a"],u),_l(K["a"],(.8,.66,.48),.55),.55*max(0,min(1,(p.y-.03)/.09))*max(0,1-abs(p.x)/.17))
    T=g["torso"]; paint(T,bc); fur(T,int(21000*dens),lambda p:.034-.010*max(0,min(1,(p.y)/.1)),bc,lambda p:(p.x*.6,-.12,-1),m,r=.00105,lift=.30,seed=kind+1,jit=.30)
    ac=lambda p,u:_l(K["b"],K["a"],u)
    for o in kids(e):
        b=o.name.split(".")[0]
        if b in("ua","fa") and o.type=="MESH": paint(o,ac); fur(o,int((5200 if b=="ua" else 4300)*dens),.030 if b=="ua" else .027,ac,lambda p:(0,-.15,-1),m,r=.0010,lift=.30,seed=kind+7,jit=.28)
        if b=="hd" and o.type=="MESH": o.data.materials[0]=M[fm]
    for s,k in((-1,"L"),(1,"R")):
        q=empty(name+"lg"+k,(s*.115,0,.52)); L_=leg(m,s,K["gold"],1.0); paint(L_[0],ac); fur(L_[0],int(5200*dens),.026,ac,lambda p:(0,-.15,-1),m,r=.0010,lift=.30,seed=kind+11,jit=.28,skip=lambda p:p.z<-.41); parent(L_,q); q.parent=e; g["leg"+k]=q
    if cloth:
        d,h=dhoti(K["cloth"],.200,.50,.98,.050,15); parent([d,strip_mesh("hm",h,"goldm",.004),lathe("bt",[(.158,.945),(.186,.950),(.192,.975),(.188,1.000),(.160,1.008)],"dred" if kind!=1 else "goldm",sy=.82,n=48),strip_mesh("ss",[[(.05+(u-.5)*.10,.158+.030*w-.008*math.sin(u*9+w*4),.965-.36*w) for u in[i/8 for i in range(9)]] for w in[j/8 for j in range(9)]],"dred" if kind!=1 else "cYe",.006)],e)
        parent([curve("nk",[(.128*math.cos(a),.012+.112*math.sin(a),1.478+.010*math.cos(a*2)) for a in[2*PI*i/40 for i in range(40)]],.0095,"goldm",True)]+[ball("bd",(.150*math.sin(a),.040+.112*math.cos(a),1.475-.075*math.cos(a)),.0135,"bowm" if i%3 else "goldm",seg=10) for i,a in enumerate([-1.6+3.2*i/22 for i in range(23)])],e)
    # head: skull with fur, bare face, jaw that opens
    H=g["head"]; hc=lambda p,u:_l(K["b"],K["a"],u)
    sk=sculpt("sk",[el((0,-.012,.085),.116,(1,1.04,1.06)),el((0,-.02,.0),.085,(1,1,1)),el((-.072,.035,.045),.052),el((.072,.035,.045),.052)],m,.0085,4); sk.parent=H; paint(sk,hc)
    fz=lambda p:p.y>.045 and (p.x/.070)**2+((p.z-.052)/.078)**2<1
    fur(sk,int(15000*dens),lambda p:.036 if p.y<.03 else .030,hc,lambda p:(p.x*2.2,-1.0+.6*max(0,p.y/.1),(.55 if p.z>.1 else -.75)),m,r=.0010,lift=.34,seed=kind+15,jit=.30,skip=fz)
    fc=sculpt("fc",[el((0,.046,.076),.076,(1.08,.80,1.14)),el((-.043,.060,.092),.045,(1.05,.75,1)),el((.043,.060,.092),.045,(1.05,.75,1)),el((-.052,.066,.022),.034,(1,.9,1.05)),el((.052,.066,.022),.034,(1,.9,1.05)),el((0,.088,.034),.054,(1.24,.92,.66)),el((-.040,.070,.052),.036,(1,.9,1)),el((.040,.070,.052),.036,(1,.9,1)),tb([(-.066,.082,.122),(-.030,.112,.128),(0,.112,.121),(.030,.112,.128),(.066,.082,.122)],[.011,.014,.011,.014,.011],None,5,12),tb([(0,.104,.112),(0,.122,.080),(0,.134,.054)],[.013,.015,.0165],None,5,12),el((-.013,.128,.050),.0125),el((.013,.128,.050),.0125)],fm,.0050,3); fc.parent=H
    from mathutils.bvhtree import BVHTree
    _t=BVHTree.FromPolygons([v.co.copy() for v in fc.data.vertices],[tuple(p.vertices) for p in fc.data.polygons])
    def snap(x,z,off=0):   # the point on the face at (x,z)
        h=_t.ray_cast(Vector((x,.4,z)),Vector((0,-1,0))); return (x,(h[0].y if h[0] else .08)+off,z)
    P=[ball("ns",(s*.0095,.1405,.0455),.0052,"mouthD",(1.1,.55,.75),10) for s in(-1,1)]
    P+=[ball("mi",(0,.082,.012),.044,"mouthD",(1.12,.92,.50),20)]
    # upper lip and teeth
    UT=empty(name+"ut"); UT.parent=H; g["utE"]=UT; ut=boxes("ut",[(-.0245+.0098*i,.1240-.55*(-.0245+.0098*i)**2*18,.0115,.0090,.006,.0115,0) for i in range(6)],["tooth"],.0018); ut.parent=UT
    parent(P,H)
    J=empty(name+"J",(0,.030,.018)); J.parent=H; g["jaw"]=J
    jw=sculpt("jw",[el((0,.050,-.026),.050,(1.20,.98,.52)),el((0,.076,-.022),.030,(1.45,.75,.60)),el((-.034,.052,-.012),.024),el((.034,.052,-.012),.024),el((-.044,.014,-.012),.028),el((.044,.014,-.012),.028)],fm,.0045,4); jw.parent=J
    LT=empty(name+"lt"); LT.parent=J; g["ltE"]=LT; lt=boxes("lt",[(-.0195+.0098*i,.0885-.55*(-.0195+.0098*i)**2*18,-.0150,.0086,.006,.0105,0) for i in range(5)],["tooth"],.0018); lt.parent=LT; parent([ball("tg",(0,.055,-.012),.028,"tongue",(1.0,1.25,.36),18)],J)
    jf=sculpt("jf",[el((0,.030,-.040),.045,(1.35,.95,.55))],m,.007,2); jf.parent=J; paint(jf,hc); fur(jf,int(2600*dens),.024,hc,lambda p:(p.x*1.4,-.2,-1),m,r=.0009,lift=.34,seed=kind+21,jit=.30,skip=lambda p:p.y>.058)
    for s,k in((-1,"L"),(1,"R")):
        ey=empty(name+"E"+k,(s*.0330,.0800,.0915)); ey.parent=H; g["eye"+k]=ey; g["ball"+k]=eb=empty(name+"eb"+k); eb.parent=ey; parent([ball("ew",(0,0,0),.0245,"eyeB",seg=24),ball("ir",(0,.0098,0),.0178,"eyeI",(1,.88,1),24),ball("pu",(0,.0190,0),.0098,"ink",(1,.68,1),18),ball("hl",(.0062,.0262,.0070),.0030,"eyeW",seg=8)],eb)
        for nm,up in(("lid",1),("lidb",-1)):
            ld=empty(name+nm+k); ld.parent=ey; v=[];f=[]; nu,nv=20,8
            for j in range(nv+1):
                a=PI*.5*j/nv*up
                for i in range(nu+1): t_=PI*i/nu; v.append((.0262*math.cos(t_),.0280*math.sin(t_)*math.cos(a+PI/2*up),.0272*math.sin(t_)*math.sin(a+PI/2*up)))
                if j: c=j*(nu+1); f+=[(c-nu-1+i,c-nu+i,c+1+i,c+i) for i in range(nu)]
            l=mesh_("ld",v,f,"vl%d"%kind); so=l.modifiers.new("s","SOLIDIFY"); so.thickness=.0016; l.parent=ld; g[nm+k]=ld
        bw=empty(name+"bw"+k,(s*.036,snap(s*.036,.126)[1]+.0015,.126)); g["bwy"]=bw.location.y; bw.parent=H; g["brow"+k]=bw; bo=sculpt("bo",[tb([(-s*.026,.002,-.004),(0,.006,.003),(s*.030,-.012,-.004)],[.0055,.0078,.004],None,5,10)],m,.0028,1); bo.parent=bw; paint(bo,lambda p,u:_l(K["b"],(.02,.01,.006),.45)); fur(bo,int(700*max(.6,dens)),.015,lambda p,u:_l(K["b"],(.02,.01,.006),.35*u),(lambda p,s=s:(s*1.0,.05,.45)),m,r=.0008,lift=.35,seed=kind+30)
        ea=empty(name+"ea"+k,(s*.116,-.012,.090)); ea.parent=H; ea.rotation_euler=(0,0,-s*.55); parent([sculpt("er",[lathe("o",[(.020,-.006),(.036,-.004),(.038,.004),(.030,.007),(.010,.002)],"white",(0,0,0),rot=(0,PI/2*s,0),n=28),el((0,0,-.030),.014,(.6,1,1.2))],fm,.0042,2)],ea)
        parent([lathe("rg",[(.006,-.003),(.0125,-.002),(.0125,.002),(.006,.003)],"goldm",(0,0,-.050),rot=(0,PI/2,0),n=16)],ea)
    gn=empty(name+"grin"); gn.parent=H; g["grin"]=gn; parent([sculpt("gr",[tb([snap(s*x,z,.0004) for x,z in((.040,.014),(.052,.020),(.060,.031),(.063,.045))],[.0026,.0034,.0030,.0010],None,5,10)],"mouthD",.0013,2) for s in(-1,1)],gn); gn.scale=(.001,)*3
    if tail_: parent([mktail([(0,-.13,.98),(.02,-.30,.80),(.05,-.52,.74),(.10,-.70,.90),(.12,-.72,1.16),(.06,-.60,1.34),(.0,-.50,1.28)],m,m,.026)],e); [paint(o,ac) for o in kids(e) if o.name.startswith("TL") and "col" not in o.data.attributes]
    H.location=(0,.022,1.600); H.scale=(1.26,)*3; e.scale=(scale,)*3; g["s"]=scale; face(g,[(0,0,0,0)]); gaze(g,[(0,0,0)]); return g
def face(g,L):
    """[(t, jaw 0..1, lids 0..1, brows -1..1)]"""
    keys(g["jaw"],"rotation_euler",[(t,(-.50*j,0,0)) for t,j,l,b in L])
    for s,k in((-1,"L"),(1,"R")):
        keys(g["lid"+k],"rotation_euler",[(t,(-.62-.92*l,0,0)) for t,j,l,b in L]); keys(g["lidb"+k],"rotation_euler",[(t,(.42+.95*l,0,0)) for t,j,l,b in L]); keys(g["brow"+k],"location",[(t,(s*(.036-.005*max(0,-b)),g["bwy"],.126+(.009*b if b>0 else .006*b))) for t,j,l,b in L]); keys(g["brow"+k],"rotation_euler",[(t,(0,s*(.22*b if b>0 else .50*b),0)) for t,j,l,b in L])
    if L: keys(g["utE"],"location",[(t,(0,-.016*(1-min(1,j*4)),.004*(1-min(1,j*4)))) for t,j,l,b in L])
    keys(g["ltE"],"location",[(t,(0,-.008*(1-min(1,j*4)),-.013*(1-min(1,j*4)))) for t,j,l,b in L])
def gaze(g,L):
    """[(t, side, up)] where the eyes look"""
    for k,o in(("L",.17),("R",-.17)): keys(g["ball"+k],"rotation_euler",[(t,(u,0,-s+o)) for t,s,u in L])   # .17 = eyes straight, otherwise they look cross-eyed
def laugh(g,t0,t1,ph=0,amp=1.0,head=(-.10,0,0),rate=4.6):
    """ha ha ha: jaw, half closed eyes, shoulders and head shake"""
    n=int((t1-t0)*rate*2); F=[]; H=[]; B=g["torso"]
    for i in range(n+1):
        t=t0+(t1-t0)*i/max(1,n); o=(i+int(ph))%2; F.append((t,(1.32 if o else .72)*amp,.60+.10*o,.25)); H.append((t,(head[0]-.09*o*amp,head[1]+.05*math.sin(i*1.3+ph),head[2]+.05*math.sin(i*.9+ph))))
    face(g,F)
    for k in "LR": keys(g["lidb"+k],"rotation_euler",[(t,(1.42+.10*((i+int(ph))%2),0,0)) for i,(t,*_) in enumerate(F)])
    keys(g["grin"],"scale",[(t0-.06,(.001,)*3),(t0-.02,(1,1,1)),(t1,(1,1,1)),(t1+.03,(.001,)*3)]); keys(g["head"],"rotation_euler",H); keys(B,"location",[(t,(0,0,.010*((i+int(ph))%2)*amp)) for i,(t,*_) in enumerate(F)])
def armsv(g,L,sw=.9): arms(g,L,sw=sw,k=1.0,b=.92)
def putv(g,t,x,y,z,rz,rx=0,ry=0):
    r=g["root"]; r.location=(x,y,z); r.rotation_euler=(rx,ry,rz); [r.keyframe_insert(p,frame=fr(t)) for p in("location","rotation_euler")]
def strut(g,t0,t1,a,b,z=0,L_=1.05,ph0=0,step=None,vol=.6,seen=None,bob=.035,sway=.05,pitch=.8):
    """heavy walk from a to b; legs swing in the hip"""
    r=g["root"]; D=math.dist(a,b); rz=math.atan2(b[1]-a[1],b[0]-a[0])-PI/2; last=None
    for f in range(fr(t0),fr(t1)+1):
        u=(f-fr(t0))/(fr(t1)-fr(t0)); t=(f-1)/FPS; ph=ph0+u*D/L_*2*PI; r.location=(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,(z(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u) if callable(z) else z)+bob*abs(math.cos(ph))-bob); r.rotation_euler=(.06,sway*math.sin(ph),rz); [r.keyframe_insert(k,frame=f) for k in("location","rotation_euler")]
        for k,o in(("L",0),("R",PI)): g["leg"+k].rotation_euler[0]=.42*math.sin(ph+o); g["leg"+k].keyframe_insert("rotation_euler",frame=f)
        q=math.floor((ph-PI/2)/PI)
        if step and last is not None and q!=last and(not seen or seen[0]<=t<seen[1]): snd(step,t,vol,pitch=pitch)
        last=q
def ram2(name="RM",hands=("flat","flat")):
    """Ram, seen from behind or as arms: broad shoulders, tied hair, forest clothes, bow and quiver"""
    F="skinB"; g=muscles(name,F,.90,"goldm",hands); e=g["root"]; d,h=dhoti("saffron",.215,.10,.98,.075,19); P=[d,strip_mesh("hm",h,"goldm",.004),lathe("bt",[(.165,.945),(.190,.950),(.196,.975),(.192,1.000),(.168,1.008)],"goldm",sy=.80,n=56)]
    for s,k in((-1,"L"),(1,"R")): q=empty(name+"lg"+k,(s*.115,0,.52)); parent(leg(F,s,"goldm",1.05),q); q.parent=e; g["leg"+k]=q
    R_=[[(-.235+.34*u+.10*w,-.155-.045*math.sin(w*PI)-.014*math.sin(u*10+w*5)*(.4+w)-.05*w,1.47-1.02*w-.06*math.sin(u*3)) for u in[i/14 for i in range(15)]] for w in[j/22 for j in range(23)]]; P.append(strip_mesh("shw",R_,"marig",.007))
    parent(P,e); H=g["head"]; hp=[sculpt("hd",[el((0,.0,.075),.110,(.95,1.02,1.12)),el((0,.0,-.01),.075)],F,.008,3),ball("hr",(0,-.016,.100),.1225,"jata",(1.0,1.04,1.10)),ball("bun",(0,-.040,.262),.062,"jata",(1,1,1.10)),lathe("br",[(.044,.212),(.056,.218),(.058,.232),(.048,.240)],"goldm",(0,-.034,0),n=32)]
    hp+=[rope("lk",[(x,-.105,.06),(x*1.25,-.150,-.05),(x*1.38,-.150,-.17),(x*1.12,-.160,-.28-.25*abs(x))],.024,.009,"jata") for x in(-.088,-.062,-.036,-.012,.012,.036,.062,.088)]+[ball("er",(s*.106,.004,.075),.022,F,(.5,1,1.35),14) for s in(-1,1)]+[lathe("ek",[(.008,-.024),(.020,-.012),(.010,0)],"goldm",(s*.114,.004,.050),n=16) for s in(-1,1)]; parent(hp,H)
    qv=empty(name+"q",(.075,-.200,1.20)); qv.rotation_euler=(.08,-.34,0); parent([lathe("qv",[(.044,-.28),(.058,-.26),(.066,.18),(.072,.20),(.066,.215)],"dred",n=32),lathe("qg",[(.068,.10),(.074,.11),(.074,.14),(.068,.15)],"goldm",n=32),lathe("qg",[(.060,-.22),(.066,-.21),(.066,-.19),(.060,-.18)],"goldm",n=32)]+[cyl("ar",(a*.026,b*.026,.27),.0045,.24,"cream",n=8,bev=0) for a,b in((-1,0),(1,.4),(0,-1),(.3,1),(-.6,.8),(.8,-.7))]+[box("fe",(a*.026,b*.026,.36),(.026,.003,.08),"dred",0,rot=(0,0,a*2)) for a,b in((-1,0),(1,.4),(0,-1),(.3,1),(-.6,.8),(.8,-.7))],qv)
    parent([qv,curve("sp",crom([(-.20,.05,1.44),(-.05,.165,1.26),(.13,.150,1.06),(.190,.0,1.0),(.13,-.165,1.06),(-.05,-.190,1.26),(-.20,-.04,1.44)]),.012,"dred")],e); return g
