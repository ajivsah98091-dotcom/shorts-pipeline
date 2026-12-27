"""10k 17 He traded a paperclip for a house. Sets: desk (x 0), yard (YD), club (K), stage door (SD), globe room (E), film studio (F), prairie town (P)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
END=46.0; YD,K,SD,E,F,P=40,80,100,120,160,240
C_=[0,3.30,5.25,8.25,11.80,13.42,17.02,19.22,21.12,22.82,24.15,25.46,28.10,30.0,33.40,35.46,37.70,39.05,39.96,41.86,43.36,44.75,46.1]
def sp(i,j=None): return [(C_[i],C_[(i if j is None else j)+1])]
DESK=sp(0,2); YARD=sp(3,5); DOOR=sp(6); CLUB=sp(7,10); ROOM=sp(11,13); FILM=sp(14); PRA=sp(15,21)
# ---------- materials ----------
m_("clip",(.80,.012,.012),.22,Coat_Weight=.8,Emission_Color=(1,.02,.02,1),Emission_Strength=.10); m_("au",(1.0,.52,.03),.28,Metallic=.35,Emission_Color=(1,.50,.02,1),Emission_Strength=.28); m_("aud",(.80,.36,.01),.4,Emission_Color=(1,.40,.01,1),Emission_Strength=.12)
m_("wht",(.86,.84,.78),.55); m_("crmw",(.86,.70,.36),.8); m_("blw",(.20,.36,.56),.8); m_("grw",(.40,.55,.40),.8); m_("rdw",(.62,.17,.11),.8); m_("tnw",(.72,.56,.40),.8); m_("rfr",(.52,.09,.05),.75); m_("rfg",(.16,.17,.20),.8); m_("drg",(.05,.28,.17),.45); m_("blk",(.008,.008,.01),.15,Coat_Weight=1.0); m_("eyew",(.93,.93,.90),.2)
bump(m_("wallr",(.62,.70,.66),.9),40,.08); bump(m_("wallc",(.10,.22,.26),.9),40,.08); bump(m_("wallo",(.44,.20,.12),.9),40,.08); m_("scr",(.70,.86,1),.5,Emission_Color=(.62,.82,1,1),Emission_Strength=.75); m_("lapt",(.42,.44,.48),.3,Metallic=.7); m_("keyb",(.05,.05,.06),.5)
fabric_("hood",(.06,.20,.46)); fabric_("denim",(.10,.13,.22)); fabric_("leath",(.03,.03,.035)); fabric_("plaid",(.55,.09,.05)); fabric_("olive",(.20,.25,.10)); fabric_("teal",(.03,.28,.30)); fabric_("must",(.70,.38,.05)); fabric_("plum",(.30,.07,.22)); fabric_("curt",(.42,.02,.03)); m_("mouth",(.16,.01,.015),.5)
m_("fish",(.98,.34,.03),.25,Coat_Weight=.8); m_("fin",(.95,.62,.05),.4); m_("stov",(.05,.30,.13),.3,Coat_Weight=.6); m_("flm",(.10,.35,1),.4,Emission_Color=(.08,.30,1,1),Emission_Strength=5); m_("genr",(.80,.05,.03),.3,Coat_Weight=.6); m_("snob",(.02,.16,.62),.2,Coat_Weight=1.0); m_("vanw",(.82,.80,.74),.3,Coat_Weight=.6); m_("vanb",(.03,.30,.42),.25,Coat_Weight=1.0)
gm=mat("glob",(.80,.92,1),.03,Alpha=.16,Coat_Weight=1.0); M["glob"]=gm; bump(m_("snoww",(.90,.93,.98),.8),40,.2); m_("pinet",(.03,.22,.09),.8); m_("glowp",(1,.35,.75),.5,Emission_Color=(1,.22,.65,1),Emission_Strength=1.6); m_("wallp",(.16,.05,.20),.9); m_("dust2",(.40,.32,.24),1); m_("flk",(1,1,1),.6,Emission_Color=(1,1,1,1),Emission_Strength=.9)
for i,c in enumerate([(.42,.05,.04),(.05,.16,.34),(.30,.17,.07),(.06,.26,.14)]): m_("gb%d"%i,c,.35,Coat_Weight=.5)
for n,c in dict(lr=(1,.10,.06),lb=(.10,.35,1),ly=(1,.62,.15),lp=(.85,.12,.9)).items(): m_(n,c,.4,Emission_Color=(*c,1),Emission_Strength=7)
bump(m_("wheat",(.72,.46,.12),.95),30,.8,.02); bump(m_("wheat2",(.58,.40,.13),.95),30,.8,.02); bump(m_("dirt",(.46,.34,.22),.95),30,.5,.006); m_("wstem",(.86,.58,.16),.8); m_("dustc",(.72,.62,.48),1,Alpha=.38); m_("cld",(.95,.96,.98),.9,Emission_Color=(.9,.95,1,1),Emission_Strength=.55); m_("sky_",(.60,.80,1),.6,Emission_Color=(.60,.80,1,1),Emission_Strength=1.3)
def cloud(x,y,z,s,seed,sp_):
    q=random.Random(seed); e=empty("cl",(x,y,z)); parent([ball("c",(q.uniform(-1.6,1.6)*s,q.uniform(-.3,.3)*s,q.uniform(0,.5)*s),q.uniform(.5,.9)*s,"cld",(1.2,1,.8),14) for i in range(9)],e); visible(e,sp_)
def resample(L,n):
    L=[Vector(p) for p in L]; D=[0]
    for a,b in zip(L,L[1:]): D.append(D[-1]+(b-a).length)
    o=[]; j=0
    for i in range(n):
        d=D[-1]*i/(n-1)
        while j<len(D)-2 and D[j+1]<d: j+=1
        o.append(L[j].lerp(L[j+1],(d-D[j])/max(1e-9,D[j+1]-D[j])))
    return o
# ---------- the paperclip (plane x,z; about 1 high) ----------
def clip_path():
    p=[]; arc=lambda cx,cz,r,a0,a1,n=12:[(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),0,cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    p+=[(-.19,0,.30)]+arc(0,.78,.19,180,0)+arc(-.03,.20,.22,0,-180)+arc(-.0,.84,.25,180,0)[:0]
    p+=arc(.03,.72,.28,180,0)+[(.31,0,.34)]
    return p
def clip(name,s=1,r=.028,loc=(0,0,0)):
    v=[];f=[]; tube(v,f,resample(clip_path(),110),r,12); o=mesh_(name,v,f,"clip"); e=empty(name+"E",loc); o.parent=e; o.location=(0,0,.05); e.scale=(s,s,s); return e
# ---------- houses ----------
def house(name,wall,roof,door="drg",w=4.6,d=4.4,h=4.9,gh=1.9):
    e=empty(name); L=[(0,d/2,h/2,w,d,h,0),(0,d/2,.18,w+.06,d+.06,.36,2)]+[(0,-.012,.45+i*.20,w-.02,.03,.17,0) for i in range(int((h-.4)/.20))]+[(s*(w/2-.04),-.03,h/2,.16,.10,h,1) for s in(-1,1)]
    G=[]
    for x,z,ww,hh in((-1.35,3.65,.9,1.25),(1.35,3.65,.9,1.25),(1.15,1.65,1.25,1.25),(0,5.55,.62,.62)):
        L+=[(x,-.05,z,ww+.22,.08,hh+.22,1),(x,-.075,z,ww,.07,hh,3),(x,-.10,z,.05,.05,hh-.01,1),(x,-.10,z+.02,ww-.01,.045,.05,1),(x,-.12,z-hh/2-.12,ww+.34,.18,.07,1)]
    L+=[(-1.15,-.05,1.35,1.22,.10,2.22,1),(-1.15,-.10,1.32,.98,.06,2.04,4)]+[(-1.15+a*.23,-.135,z,.34,.03,q,4) for a in(-1,1) for z,q in((.78,.6),(1.75,.75))]
    # porch
    L+=[(-1.15,-.75,.24,2.1,1.4,.14,5),(-1.15,-1.60,.10,1.5,.35,.16,5),(-1.15,-.72,2.72,2.3,1.5,.12,1)]+[(-1.15+a*.95,-1.35,1.5,.11,.11,2.4,1) for a in(-1,1)]
    P_=[boxes("hb",L,[wall,"wht","plinth","glass",door,"wht"],.010),ball("kn",(-.76,-.16,1.28),.05,"brass",seg=12)]
    v=[(-w/2,0,h),(w/2,0,h),(0,0,h+gh),(-w/2,d,h),(w/2,d,h),(0,d,h+gh)]; P_.append(mesh_("gb",v,[(0,1,2),(5,4,3)],wall)); [setattr(p,"use_smooth",False) for p in P_[-1].data.polygons]
    a=math.atan2(gh,w/2); LL=math.hypot(gh,w/2)+.35
    for s in(-1,1): P_.append(box("rf",(s*(w/4+.10),d/2,h+gh/2-.02),(LL,d+.7,.13),roof,.02,rot=(0,s*a,0))); P_.append(box("rt",(s*(w/4+.10),-.33+s*.004,h+gh/2-.05),(LL,.06,.20),"wht",.01,rot=(0,s*a,0)))
    P_.append(box("prf",(-1.15,-.76,2.90),(2.45,1.62,.12),roof,.02,rot=(.12,0,0))); P_.append(box("ch",(1.35,d*.6,h+gh*.75),(.5,.5,1.5),"rdw",.02)); parent(P_,e); return e
HM=dict(cream=bake("hc",house("a","crmw","rfr")),blue=bake("hb",house("b","blw","rfg","doorU")),green=bake("hg",house("c","grw","rfr","doorU")),tan=bake("ht",house("d","tnw","rfg")),red=bake("hr",house("e","rdw","rfg","wht")))
def tree_mesh(seed):
    e=empty("tr"); q=random.Random(seed); P_=[cyl("t",(0,0,1.2),.12,2.4,"bark",.07,n=14)]
    for i in range(16):
        a=q.uniform(0,6.28); r=q.uniform(0,.9); z=2.4+q.uniform(0,1.6); o=ball("fo",(r*math.cos(a),r*math.sin(a),z),q.uniform(.42,.68),q.choice(["foli","foli2"]),seg=16); P_.append(o)
        t=bpy.data.textures.get("cl") or bpy.data.textures.new("cl","CLOUDS"); t.noise_scale=.16; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=.25
    parent(P_,e); return bake("TR%d"%seed,e)
TR=[tree_mesh(1),tree_mesh(2)]
def grass(cx,x0,x1,y0,y1,n,seed,skip=None,m="blade",h0=.05,h1=.15,z=0,w=.008):
    q=random.Random(seed); v=[];f=[]
    for i in range(n):
        x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if skip and skip(x,y): continue
        b=len(v); h=q.uniform(h0,h1); a=q.uniform(0,3.1); c,s=math.cos(a)*w,math.sin(a)*w; v+=[(cx+x-c,y-s,z-.01),(cx+x+c,y+s,z-.01),(cx+x+q.uniform(-.3,.3)*h,y,z+h)]; f.append((b,b+1,b+2))
    return mesh_("gr",v,f,m)
# ---------- people ----------
def ik(side,t,sw=.9):
    """shoulder and elbow angles that bring the hand of a figure to t (in the figure's own space, front = +y)"""
    from mathutils import Quaternion
    sx=-1 if side=="L" else 1; T=Vector(t)-Vector((sx*.215,0,1.37)); d=min(.545,max(.12,T.length)); e=PI-2*math.asin(d/2/.28); u=Vector((0,0,-.28)); h=u+Euler((e,0,0)).to_matrix()@Vector((0,.005,-.28)); q=h.rotation_difference(T); best=None
    for i in range(48):
        w=Quaternion(T.normalized(),2*PI*i/48)@q; el=w@u; sc=-el.z*1.0+sx*el.x*sw-abs(el.y)*.2
        if best is None or sc>best[0]: best=(sc,w)
    a=best[1].to_euler("XYZ"); return (tuple(a),e)
from mathutils import Euler
def near(L):
    """no arm turns the long way round between two keys"""
    o=[]
    for t,(a,e) in L:
        if o: a=tuple(x+2*PI*round((p-x)/(2*PI)) for x,p in zip(a,o[-1][1]))
        o.append((t,a,e))
    return o
def neutral(g,t):
    for k in("hipL","hipR","knL","knR"): g[k].rotation_euler=(0,0,0); g[k].keyframe_insert("rotation_euler",frame=fr(t))
def hold2(g,L,w):
    """both hands on the sides of a thing: L=[(t,(x,y,z))] in the figure's space, w = half width"""
    for k,sx in(("L",-1),("R",1)):
        X=near([(t,ik(k,(p[0]+sx*w,p[1]-.02,p[2]))) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def person(name,j,p,head="hair",smile=1,mouth=False,shoe="boot"):
    g=figure(name,j,p,head=head,shoe=shoe); [setattr(o,"location",o.location+Vector((0,-.006,.034))) for o in kids(g["head"]) if o.name.split(".")[0] in("ha","hb")]; [parent([ball("hq",(0,-.022,.095),.105,"hair2",(1,1,1),20)],g["head"]) for _ in range(head=="hat")]; eyes(g); Q=[ball("ns",(0,.114,.085),.018,"skin",(.8,1,1),12)]
    if mouth: Q.append(ball("mo",(0,.098,.040),.030,"mouth",(.85,.45,1.15),14))
    elif smile:
        v=[];f=[]; tube(v,f,[(x*.036,.1115-.018*x*x,.050+.014*smile*(x*x)) for x in[-1+k/5 for k in range(11)]],.0055,8); Q.append(mesh_("sm",v,f,"mouth"))
    parent(Q,g["head"]); return g
HERO=dict(j="hood",p="denim",head="hat")
def hero(name,**k): return person(name,HERO["j"],HERO["p"],HERO["head"],**k)
def arms(g,L,R):
    """L, R = [(t,(shx,shy,shz),elbow)]"""
    for k,X in(("L",L),("R",R)): limb(g,"sh"+k,[(t,a) for t,a,b in X]); limb(g,"el"+k,[(t,(b,0,0) if isinstance(b,(int,float)) else b) for t,a,b in X])
def hop(g,t0,t1,h=.10,d=.42,z=0):
    r=g["root"]; x,y=r.location[0],r.location[1]; L=[]; t=t0
    while t<t1-.02: L+=[(t,(x,y,z)),(min(t+d/2,t1),(x,y,z+h))]; t+=d
    lk(r,L+[(t1,(x,y,z))])
def static_man(name,j,p,head,mouth=False,arm=None,pose_=None):
    """a baked body, and the right arm as its own mesh that turns around the shoulder"""
    g=person(name,j,p,head,mouth=mouth)
    if pose_:
        for k,v in pose_.items(): g[k].rotation_euler=v
    A=None
    if arm:
        a=g["shR"]; a.parent=None; a.rotation_euler=(0,0,0); a.location=(0,0,0); A=bake(name+"A",a)
    return bake(name,g["root"]),A
CL=[("plaid","jean","hair"),("teal","beige","hair2"),("must","denim","hair"),("olive","jean","hat"),("plum","beige","hair2"),("coat2","denim","hair")]
MEN=[static_man("TM%d"%i,*c,arm=True) for i,c in enumerate(CL)]
FANS=[static_man("FA%d"%i,*c,mouth=True,pose_=dict(shL=(1.05,.35,0),shR=(1.05,-.35,0),elL=(2.1,0,0),elR=(2.1,0,0)) if i%2 else dict(shL=(.5,.1,0),shR=(.5,-.1,0),elL=(.8,0,0),elR=(.8,0,0),head=(.05,0,0)))[0] for i,c in enumerate(CL)]
# ---------- things ----------
def fishpen(name):
    e=empty(name); parent([lathe("fb",[(.012,-.30),(.05,-.22),(.095,-.08),(.105,.04),(.08,.15),(.035,.22),(.02,.24)],"fish",n=28,sy=.62),lathe("fc",[(.018,-.46),(.034,-.44),(.034,-.26),(.02,-.24)],"can",n=20),lathe("ft",[(.002,-.54),(.018,-.46)],"brass",n=16),plate("tl",[[(-.02,.20),(-.13,.36),(-.05,.33),(0,.36),(.05,.33),(.13,.36),(.02,.20)]],.02,"fin",(0,0,0),.004,rot=(PI/2,0,0)),plate("tf",[[(.08,-.05),(.17,.08),(.09,.10)]],.02,"fin",(0,0,0),.004,rot=(PI/2,0,0)),ball("ey",(-.035,-.055,-.12),.024,"eyew",seg=12),ball("ep",(-.037,-.075,-.12),.012,"blk",seg=10)],e); return e
def knob(name):
    e=empty(name); parent([cyl("kp",(0,.03,0),.15,.03,"brass",rot=(PI/2,0,0)),cyl("ks",(0,-.04,0),.045,.12,"brass",rot=(PI/2,0,0)),lathe("kb",[(.05,0),(.11,.03),(.135,.08),(.12,.13),(.07,.16),(.01,.168)],"brass",(0,-.08,0),n=36,rot=(PI/2,0,0))],e); return e
def stove(name):
    e=empty(name); parent([box("sb",(0,0,.07),(.58,.36,.14),"stov",.02),box("sl",(0,.20,.32),(.58,.03,.36),"stov",.012,rot=(-.15,0,0)),box("sg",(0,-.02,.150),(.50,.28,.012),"can",.003)]+[cyl("br",(s*.14,-.02,.165),.055,.03,"iron",n=24) for s in(-1,1)]+[lathe("fl",[(.045,.18),(.05,.21),(.028,.25),(.004,.28)],"flm",(s*.14,-.02,0),n=9) for s in(-1,1)]+[cyl("kn",(s*.14,-.19,.075),.028,.03,"red",rot=(PI/2,0,0),n=20) for s in(-1,1)],e); return e
def generator(name):
    e=empty(name); T=[]
    for s in(-1,1): v=[];f=[]; tube(v,f,crom([(-.42,s*.26,.03),(-.42,s*.26,.62),(-.30,s*.26,.70),(.30,s*.26,.70),(.42,s*.26,.62),(.42,s*.26,.03),(-.42,s*.26,.03)],4),.022,10); T.append(mesh_("fr",v,f,"blk"))
    parent(T+[box("gt",(0,0,.55),(.66,.42,.20),"genr",.05,4),cyl("gc",(.1,0,.68),.05,.05,"blk"),box("gm",(-.14,0,.26),(.34,.36,.34),"can",.03),cyl("ga",(.18,0,.25),.16,.34,"genr",rot=(0,PI/2,0)),cyl("gp",(.36,0,.25),.13,.03,"iron",rot=(0,PI/2,0)),box("gn",(-.14,-.19,.27),(.22,.02,.16),"iron",.01)]+[cyl("so",(-.19+i*.10,-.205,.29),.030,.012,"wht",rot=(PI/2,0,0),n=16) for i in range(2)]+[cyl("bx",(0,s*.26,.12),.018,.82,"blk",rot=(0,PI/2,0),n=10) for s in(-1,1)],e); return e
def snowmobile(name):
    e=empty(name); T=[lathe("bo",[(.02,-1.05),(.16,-.98),(.27,-.70),(.30,-.30),(.26,.05),(.18,.20)],"snob",(0,0,.52),n=28,sy=1.0,rot=(0,PI/2,0)),box("se",(.55,0,.62),(1.0,.36,.20),"blk",.07,4),box("tk",(.35,0,.20),(1.5,.40,.32),"tyre",.14,5),box("tu",(.45,0,.44),(1.35,.44,.18),"snob",.05,4),box("ws",(-.18,0,.94),(.03,.46,.34),"visor",.012,rot=(0,.55,0)),cyl("hb",(.02,0,.98),.018,.70,"blk",rot=(PI/2,0,0)),cyl("hp",(-.02,0,.84),.022,.34,"iron"),box("hl",(-1.0,0,.60),(.05,.22,.09),"lampf",.02),box("st",(-.45,0,.665),(.7,.10,.17),"wht",.03)]
    for s in(-1,1): v=[];f=[]; tube(v,f,crom([(-1.35,s*.42,.22),(-1.22,s*.42,.06),(-1.0,s*.42,.035),(-.30,s*.42,.035)],5),.035,8); T+=[mesh_("sk",v,f,"red"),cyl("sl",(-.72,s*.34,.28),.025,.50,"iron",rot=(s*-.35,0,0)),cyl("hg",(.02,s*.33,.98),.028,.12,"red",rot=(PI/2,0,0))]
    parent(T,e); return e
def truck(name):
    e=empty(name); T=[box("bx",(.75,0,1.62),(3.0,1.9,2.05),"vanw",.06,4),box("bs",(.75,-.96,1.30),(3.0,.02,.30),"vanb",0),box("bs",(.75,.96,1.30),(3.0,.02,.30),"vanb",0),box("ch",(.2,0,.50),(4.4,1.0,.18),"blk",.02),box("cb",(-1.42,0,1.30),(1.15,1.75,1.35),"vanb",.14,5),box("hd",(-2.15,0,.88),(.75,1.65,.62),"vanb",.12,5),box("wd",(-1.93,0,1.62),(.10,1.45,.52),"glass",.03,rot=(0,.28,0)),box("gr",(-2.53,0,.80),(.04,.9,.26),"blk",.01),box("bm",(-2.56,0,.50),(.12,1.7,.16),"can",.04)]
    for s in(-1,1):
        T+=[box("sw",(-1.42,s*.88,1.62),(.72,.03,.46),"glass",.03),box("lh",(-2.52,s*.62,.85),(.06,.24,.20),"lampf",.04),box("mi",(-1.85,s*1.02,1.55),(.08,.16,.26),"blk",.03)]
        for x in(-1.75,1.45): T+=[cyl("ty",(x,s*.82,.40),.40,.26,"tyre",rot=(PI/2,0,0),bev=.05),cyl("ri",(x,s*.955,.40),.22,.03,"rim",rot=(PI/2,0,0)),cyl("hu",(x,s*.975,.40),.07,.03,"can",rot=(PI/2,0,0))]
    parent(T,e); return e
def guitar(name):
    e=empty(name); O=[(.17*math.cos(a)*(1+.12*math.sin(2*a+1.2)),.24*math.sin(a)*(1-.22*math.exp(-((abs(math.sin(a))-.25)/.2)**2)*.6)) for a in[2*PI*i/48 for i in range(48)]]
    parent([plate("gb",[O],.06,"au",(0,0,0),.012,rot=(PI/2,0,0)),box("gn",(0,-.01,.55),(.05,.035,.70),"walnut",.01),box("gh",(0,-.0,.95),(.085,.03,.16),"walnut",.012),cyl("gp",(0,-.035,.05),.05,.012,"blk",rot=(PI/2,0,0)),box("gs",(0,-.034,.42),(.022,.006,.95),"can",0),box("gr",(0,-.035,-.12),(.10,.02,.03),"iron",.004)],e); return e
def globe(name,b=0,inside=0,lo=False,flakes=0):
    e=empty(name); n=20 if lo else 40; T=[lathe("gb",[(.115,0),(.118,.012),(.098,.05),(.092,.075),(.085,.08)],"gb%d"%b,n=n),lathe("gm",[(.100,.055),(.103,.060),(.100,.066)],"brass",n=n),ball("gs",(0,0,.185),.125,"glob",seg=20 if lo else 40),lathe("sn",[(.098,.105),(.085,.122),(.05,.135),(.004,.14)],"snoww",n=n)]
    if inside==0: T+=[lathe("p%d"%i,[(.045-.011*i,.13+i*.032),(.004,.185+i*.032)],"pinet",(-.028,0,0),n=10) for i in range(3)]+[box("h",(.040,.0,.155),(.045,.045,.04),"red",.003),mesh_("hr",[(.012,-.028,.174),(.068,-.028,.174),(.040,-.028,.205),(.012,.028,.174),(.068,.028,.174),(.040,.028,.205)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],"snoww")]
    elif inside==1: T+=[ball("s1",(0,0,.152),.030,"snoww",seg=12),ball("s2",(0,0,.192),.021,"snoww",seg=12),ball("s3",(0,0,.221),.014,"snoww",seg=12),lathe("s4",[(.018,.230),(.012,.232),(.010,.250)],"blk",n=10)]
    else: T+=[lathe("p%d_%d"%(i,k),[(.036-.009*i,.13+i*.026),(.004,.175+i*.026)],"pinet",(x,y,0),n=9) for i in range(3) for k,(x,y) in enumerate(((-.045,.01),(.012,-.02),(.052,.02)))]
    parent(T,e); q=random.Random(4)
    if flakes:
        for i in range(flakes):
            a=q.uniform(0,6.28); d=.09*math.sqrt(q.random()); o=ball("fk",(d*math.cos(a),d*math.sin(a),.2),q.uniform(.0022,.004),"flk",seg=6); o.parent=e; top=.185+math.sqrt(max(0,.112**2-d*d)); T0=q.uniform(-2,0)
            L=[]; t=21.0+T0
            while t<26: L+=[(t,(o.location[0],o.location[1],top)),(t+1.9,(o.location[0]+q.uniform(-.01,.01),o.location[1],.14)),(t+1.92,(o.location[0],o.location[1],top))]; t+=1.93
            lk(o,L,"LINEAR")
    return e
def ticket(name):
    e=empty(name); O=[]; w,h=.17,.085
    for (x0,y0),(x1,y1) in(((-w,-h),(w,-h)),((w,-h),(w,h)),((w,h),(-w,h)),((-w,h),(-w,-h))): O.append((x0,y0))
    st=[(.045*math.cos(PI/2+i*PI/5)*(1 if i%2==0 else .45),.045*math.sin(PI/2+i*PI/5)*(1 if i%2==0 else .45)) for i in range(10)]
    parent([plate("tk",[O,[(.012*math.cos(a)-w*.62,.012*math.sin(a)) for a in[-2*PI*i/14 for i in range(14)]]],.008,"au",(0,0,0),.002,rot=(PI/2,0,0)),plate("ts",[st],.008,"wht",(-.10,-.007,0),.001,rot=(PI/2,0,0)),text3d("tt","MOVIE",(.045,-.006,.005),.060,"ink",.001),text3d("tu","ROLE",(.045,-.006,-.055),.060,"ink",.001)],e); return e
# ========== DESK ==========
box("dt",(0,.25,.76),(1.9,1.0,.05),"oakx",.012); boxes("dl",[(s*.86,.25+a*.42,.37,.07,.07,.74,0) for s in(-1,1) for a in(-1,1)],["oakx"],.008)
for i in range(15): box("pl",(-2.6+.37*i,.2,-.02),(.365,4.6,.04),"floorG",.003,1)
boxes("dw",[(0,1.62,1.7,5.4,.16,3.4,0),(0,1.52,.07,5.4,.05,.14,1),(-2.62,0,1.7,.16,3.4,3.4,0),(2.62,0,1.7,.16,3.4,3.4,0)],["wallr","wht"],.005)
box("sk",(.42,1.525,1.72),(1.05,.02,1.15),"sky_",0); boxes("wf",[(.42+a*.56,1.50,1.72,.09,.08,1.30,0) for a in(-1,1)]+[(.42,1.50,1.72+b*.61,1.03,.08,.09,0) for b in(-1,1)]+[(.42,1.495,1.72,.045,.05,1.13,0),(.42,1.44,1.05,1.36,.20,.05,0)],["wht"],.006)
for i,(x,z,r_) in enumerate(((.20,1.35,.30),(.62,1.32,.26),(.42,1.50,.22))): ball("tv",(x,1.515,z),r_,"foli2" if i%2 else "foli",(1,.02,1),20)
boxes("sf",[(-1.05,1.42,1.42,1.0,.24,.035,0),(-1.05,1.42,1.95,1.0,.24,.035,0)],["walnut"],.005); q=random.Random(5); BK=[]; x=-1.50
for z in(1.44,1.97):
    x=-1.50
    while x<-.75+(z<1.6)*.0: w_=q.uniform(.035,.065); h_=q.uniform(.22,.32); BK.append((x+w_/2,1.42,z+h_/2,w_-.004,.18,h_,q.randrange(4))); x+=w_
boxes("bk",BK,["gb0","gb1","fin","pap" if "pap" in M else "wht"],.004); lamp_=empty("lm"); 
def mug(x,y): 
    lathe("mg",[(.034,0),(.038,.004),(.040,.09),(.036,.09),(.034,.02)],"gb1",(x,y,.785),n=28); v=[];f=[]; tube(v,f,[(x+.040+.026*math.sin(a),y,.785+.045+.028*math.cos(a)) for a in[PI*k/10 for k in range(11)]],.006,8); mesh_("mh",v,f,"gb1")
mug(-.52,.20); boxes("ps",[(-.36,.42,.795,.20,.27,.018,0),(-.37,.42,.812,.18,.25,.016,1)],["gb0","gb3"],.004)
plant(-1.9,1.05,1.05)
# the wire bends by its angles, like real wire: one mesh per picture
N_=190; hs=.049; cs=.325; ZF=.004
ww_,hh_,gg_=4.6*hs/2,4.9*hs,1.9*hs; rx=ww_+.30*hs*1.2; rz_=hh_-.30*hs; top_=hh_+gg_+.06*hs; rl=lambda x:top_-(top_-rz_)*abs(x)/rx
cp=resample([(p[0]*cs,0,p[2]*cs) for p in clip_path()],N_); d0,d1,dh=-1.64*hs,-.66*hs,2.36*hs
ho=resample([(d0,0,0),(-ww_,0,0),(-ww_,0,rl(ww_)),(-rx,0,rz_),(0,0,top_),(1.10*hs,0,rl(1.10*hs)),(1.10*hs,0,7.12*hs),(1.60*hs,0,7.12*hs),(1.60*hs,0,rl(1.60*hs)),(rx,0,rz_),(ww_,0,rl(ww_)),(ww_,0,0),(d1,0,0),(d1,0,dh),(d0,0,dh),(d0,0,.004)],N_)
def angs(P_):
    A=[];last=0
    for a,b in zip(P_,P_[1:]):
        x=math.atan2(b.z-a.z,b.x-a.x); x+=2*PI*round((last-x)/(2*PI)); A.append(x); last=x
    return A
Ac,Ah=angs(cp),angs(ho); lc=(cp[1]-cp[0]).length; lh=(ho[1]-ho[0]).length
def wire(u):
    """u 0 = paperclip, 1 = house"""
    x=z=0; P_=[Vector((0,0,0))]; l=lc+(lh-lc)*u
    for a,b in zip(Ac,Ah):
        t=a+(b-a)*u; x+=l*math.cos(t); z+=l*math.sin(t); P_.append(Vector((x,0,z)))
    if u<=0: P_=[Vector(p) for p in cp]
    if u>=1: P_=[Vector(p) for p in ho]
    X=[p.x for p in P_]; Z=[p.z for p in P_]; k=min(1,.33/max(1e-6,max(X)-min(X)),.42/max(1e-6,max(Z)-min(Z))); cx=(max(X)+min(X))/2*min(1,4*u) if 0<u<1 else 0; zz=min(Z)
    return [Vector(((p.x-cx)*k,0,(p.z-zz)*k+.0095)) for p in P_]
HK=empty("HK",(0,.10,.785)); es=lambda u:u*u*(3-2*u); fA,fB=fr(.10),fr(1.36); gA_,gB_=fr(2.48),fr(2.66); wobz=[(0,(0,0,-.12)),(.10,(0,0,.06)),(.5,(0,0,0)),(2.60,(0,0,0)),(2.80,(0,0,.35)),(2.96,(0,0,-.2)),(3.12,(0,0,.05)),(3.28,(0,0,0))]
rk(HK,wobz)
def wobj(u,spans):
    v=[];f=[]; tube(v,f,wire(u),.0095,12); o=mesh_("WR",v,f,"clip"); o.parent=HK; visible(o,spans)
tt_=lambda f:(f-1)/FPS
wobj(0,[(0,tt_(fA)),(tt_(gB_),3.30)]); wobj(1,[(tt_(fB),tt_(gA_))])
for f in range(fA,fB): wobj(es((f-fA+1)/(fB-fA+1)),[(tt_(f),tt_(f+1))])
for f in range(gA_,gB_): wobj(1-es((f-gA_+1)/(gB_-gA_+1)),[(tt_(f),tt_(f+1))])
hh=inst("hh",HM["cream"],(.0,.10,.785),0,.001); keys(hh,"scale",[(0,(.0001,)*3),(1.40,(hs,.0001,hs)),(1.72,(hs*1.03,hs*1.12,hs*1.03)),(1.86,(hs,hs,hs)),(2.44,(hs,hs,hs)),(2.52,(hs*1.12,hs*1.12,hs*1.06)),(2.64,(.0001,)*3)]); visible(hh,[(1.38,2.64)]); hh.location=(0,.112,.785)
snd("metal_light",.14,.6,pitch=1.6); snd("creak",.18,.4,pitch=2.0,dur=.42); snd("metal_light",.62,.5,pitch=1.9); snd("creak",.80,.4,pitch=1.8,dur=.5); snd("metal_light",1.35,.6,pitch=1.4); snd("wood",1.74,1.1,pitch=1.2); snd("wood_light",1.84,.7); snd("metal_ring",2.62,.7,pitch=1.7); snd("metal_light",2.80,.6,pitch=1.6); snd("metal_light",2.96,.5,pitch=1.7); snd("metal_light",3.12,.4,pitch=1.8)
# laptop + guy
LP=empty("LP",(.10,.18,.785)); LL=empty("LL",(0,.13,.02)); parent([box("lb",(0,0,.010),(.38,.26,.018),"lapt",.006),box("lk",(0,.02,.020),(.33,.13,.004),"keyb",.001),box("lp",(0,-.085,.020),(.10,.06,.003),"keyb",.001)],LP); parent([box("ls",(0,.0,.125),(.38,.012,.25),"lapt",.006),box("ld",(0,-.008,.128),(.35,.004,.215),"scr",0)],LL); LL.parent=LP; LL.rotation_euler=(-.22,0,0); LP.rotation_euler=(0,0,0)
visible(LP,sp(1,2))
# 1: the guy sits behind the desk, seen from the front side of the table; the laptop looks at him
LPg=sp(1); LP.rotation_euler=(0,0,PI); LP.location=(.32,.25,.785); LP.keyframe_insert("location",frame=fr(3.30)); LP.keyframe_insert("rotation_euler",frame=fr(3.30))
H1=hero("H1"); r=H1["root"]; pos(H1,3.30,.30,.92,-.38,PI); neutral(H1,3.30); 
for k in"LR": H1["hip"+k].rotation_euler=(1.5,0,0); H1["kn"+k].rotation_euler=(-1.5,0,0)
arms(H1,[(3.30,(.75,.05,0),1.0),(3.6,(.78,.05,0),.95),(3.75,(.75,.05,0),1.0),(3.95,(.78,.05,0),.95),(4.2,(.75,.05,0),1.0),(5.25,(.75,.05,0),1.0)],[(3.30,(.78,-.05,0),.95),(3.5,(.75,-.05,0),1.0),(3.7,(.78,-.05,0),.95),(3.9,(.75,-.05,0),1.0),(4.35,(.75,-.05,0),1.0),(4.75,(1.35,.15,0),.65),(5.25,(1.35,.12,0),.6)])
limb(H1,"head",[(3.30,(-.35,0,0)),(4.3,(-.35,0,0)),(4.7,(-.10,0,.15)),(5.25,(-.05,0,.12))]); visible(H1["root"],sp(1))
c1=clip("CLa",.13,.03); c1.parent=H1["elR"]; c1.location=(0,.02,-.42); visible(c1,sp(1)); [snd("plastic",3.42+i*.13,.35,pitch=1.6) for i in range(7)]; snd("metal_light",4.72,.5,pitch=1.8)
# 2: online
LP.rotation_euler=(0,0,.0); LP.location=(.0,.40,.785); LP.keyframe_insert("location",frame=fr(5.25)); LP.keyframe_insert("rotation_euler",frame=fr(5.25)); LP.scale=(1.35,1.35,1.35)
c2=clip("CLb",.17,.03); lk(c2,[(5.25,(-.02,-.02,1.10)),(5.55,(-.02,.0,.80)),(5.66,(-.02,.0,.83)),(5.78,(-.02,.0,.788)),(8.25,(-.02,.0,.788))]); rk(c2,[(5.25,(0,.3,0)),(5.6,(0,0,0)),(8.25,(0,0,.0))]); visible(c2,sp(2)); 
hh2=hand("HN","hood"); rk(hh2,[(5.25,(0,-.7,0)),(6,(0,-.7,0))]); lk(hh2,[(5.25,(-.0,-.02,1.27)),(5.55,(0,0,.965)),(5.70,(0,0,.965)),(5.95,(.18,.0,1.2)),(6.2,(.7,0,1.6))]); hh2.scale=(.8,.8,.8); visible(hh2,[(5.25,6.2)])
sc=empty("SC",(0,-.013,.055)); ci=clip("ci",.135,.04); ci.parent=sc; sc.parent=LL; sk(sc,[(5.25,.001),(6.55,.001),(6.72,1.15),(6.85,1),(8.25,1)]); visible(sc,sp(2))
fl=light("AREA","flash",(0,-.6,1.5),(0,0,.85),0,(1,1,1),sp(2),shape="DISK",size=.4)
for t,e_ in((5.25,0),(6.16,0),(6.20,95),(6.30,18),(6.42,0)): fl.data.energy=e_; fl.data.keyframe_insert("energy",frame=fr(t))
snd("cloth",5.35,.4); snd("metal_light",5.57,.9,pitch=1.5); snd("camera",6.18,1.1); snd("click",6.62,.9)
AR=empty("AR",(0,-.02,.128))   # swap arrows on the screen
for i in(0,1):
    v=[];f=[]; a0=i*PI; pts=[(.128*math.cos(a0+a),0,.092*math.sin(a0+a)) for a in[.35+k*(PI-.95)/14 for k in range(15)]]; tube(v,f,pts,.0065,8); o=mesh_("ar",v,f,"au"); d=(Vector(pts[-1])-Vector(pts[-2])).normalized(); n=Vector((-d.z,0,d.x)); p=Vector(pts[-1]); tip=mesh_("at",[tuple(p+n*.020),tuple(p-n*.020),tuple(p+d*.036),tuple(p+n*.020+Vector((0,.006,0))),tuple(p-n*.020+Vector((0,.006,0))),tuple(p+d*.036+Vector((0,.006,0)))],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2),(0,3,4,1)],"au"); parent([o,tip],AR)
AR.parent=LL; rk(AR,[(7.25,(0,0,0)),(8.25,(0,-1.9,0))]); sk(AR,[(5.25,.001),(7.28,.001),(7.44,1.1),(7.55,1),(8.25,1)]); visible(AR,sp(2)); snd("click",7.32,.5,pitch=1.3); snd("click",7.72,.5,pitch=1.4)
# ========== YARD ==========
X=YD; YB=empty("YB"); ydir=sp(3,5); 
gd=mesh_("yg",[(X-30,-14,0),(X+30,-14,0),(X+30,12,0),(X-30,12,0)],[(0,1,2,3)],"grass"); grass(X,-7,7,-4.5,6,15000,3,lambda x,y:abs(x-1.0)<.75 and y>.7)
for j in range(9): box("pth",(X+1.0,1.0+j*.62,.01),(1.2,.57,.05),"slab%d"%(j%4),.02)
for i,(x,m) in enumerate(((-7.4,"tan"),(-.15+.0,"blue"),(7.2,"green"),(14.5,"red"),(-14.8,"cream"))): inst("yh",HM[m],(X+2.15+x,6.4,0))
for i,(x,y) in enumerate(((-2.9,5.2),(5.9,5.0),(-9.2,5.0),(12.8,4.6))): inst("yt",TR[i%2],(X+x,y,0),i,1.05)
FL_=[]
for i in range(56):
    x=-8+i*.24
    if -.0<x-0<1.95: continue
    FL_.append((X+x,3.4,.42,.11,.025,.74,0))
boxes("fn",FL_+[(X-4.1,3.42,z,7.9,.03,.06,0) for z in(.28,.62)]+[(X+3.65,3.42,z,3.4,.03,.06,0) for z in(.28,.62)],["wht"],.006)
for i in range(26): q=random.Random(i); ball("yf",(X+q.uniform(-6,6),q.uniform(2.6,3.2),q.uniform(.10,.2)),.05,q.choice(["flower","fin","wht"]),seg=8)
# the table: two halves that fold at the middle
TX,TY,TZ=X,0,.80; TL_=empty("TBL",(TX-.80,TY,0)); TBa=empty("TBa",(TX,TY,TZ)); TBb=empty("TBb",(TX,TY,TZ))
for e,s in((TBa,-1),(TBb,1)): parent([box("ta",(s*.42,j*.155-.31,-.022),(.84,.150,.045),"pine",.006) for j in range(5)]+[box("tb",(s*.62,0,-.07),(.07,.70,.06),"pine",.006)],e)
LGa,LGb=empty("LGa",(TX-.62,TY,TZ-.09)),empty("LGb",(TX+.62,TY,TZ-.09))
for e in(LGa,LGb): parent([box("lg",(0,j*.28,-.355),(.06,.06,.74),"pine",.006) for j in(-1,1)]+[box("lh",(0,0,-.45),(.05,.56,.05),"pine",.005)],e)
def bend(L):   # L = [(t, angle)] ; the middle goes down, the outer ends stay on the legs
    for e,s in((TBa,-1),(TBb,1)): rk(e,[(t,(0,s*-a,0)) for t,a in L]); lk(e,[(t,(TX,TY,TZ-.62*math.sin(a))) for t,a in L])
LN=[(8.25,0),(13.87,0),(13.95,.13),(14.05,.09),(14.70,.09),(14.78,.30),(14.90,.25),(15.62,.25),(15.68,0)]; bend(LN)
for e,s in((TBa,-1),(TBb,1)): lk(e,[(t,(TX,TY,TZ-.62*math.sin(a))) for t,a in LN[:-1]]+[(15.70,(TX+s*.1,TY-.3,.05)),(17,(TX+s*.1,TY-.3,.05))]); rk(e,[(t,(0,s*-a,0)) for t,a in LN[:-1]]+[(15.70,(0,s*.03,s*.1)),(17,(0,s*.03,s*.1))])
for e,s in((LGa,-1),(LGb,1)): lk(e,[(8.25,tuple(e.location)),(15.62,tuple(e.location)),(15.82,(TX+s*1.9,TY-1.3,.55)),(16.05,(TX+s*2.6,TY-1.75,.06)),(17,(TX+s*2.6,TY-1.75,.06))]); rk(e,[(8.25,(0,0,0)),(15.62,(0,0,0)),(15.82,(0,s*1.0,0)),(16.05,(0,s*1.55,s*.4)),(17,(0,s*1.55,s*.4))])
def swap(o,t,z,h_in,first=None,out=None,rz=0,sc=1,grip=.18,lean=(0,0,0),dy=0,hy=0):
    """o comes from the right at t, leaves to the left at out"""
    c=Vector((TX,TY+dy,z)); L=[(t-.55,c+Vector((1.9,0,.18))),(t-.02,c+Vector((0,0,.05))),(t+.07,c)]
    if first is not None: L=[(first,c)]
    if out: L+=[(out-.42,c),(out-.36,c+Vector((0,0,.05))),(out-.02,c+Vector((-1.9,0,.18)))]
    lk(o,L+([(18,c)] if not out else [])); o.rotation_euler=(lean[0],lean[1],rz); o.scale=(sc,)*3; visible(o,[(max(8.25,t-.55) if first is None else 8.25,(out if out else 17.02))])
SW=[]
yc=clip("yc",.42,.030); swap(yc,0,TZ,0,first=8.25,out=8.79)
yp=fishpen("yp"); swap(yp,8.74,TZ+.195,0,out=11.24,sc=1.0,lean=(0,.95,0)); yp.rotation_euler=(0,1.25,0)
YPC=Vector((TX,TY,TZ+.195)); FLP=[(9.30,0),(9.42,.30),(9.56,0),(9.68,.20),(9.80,0),(10.40,0),(10.52,.24),(10.66,0)]   # the pen flops like a real fish
lk(yp,[(8.19,YPC+Vector((1.9,0,.18))),(8.72,YPC+Vector((0,0,.05))),(8.81,YPC)]+[(t,YPC+Vector((0,0,h))) for t,h in FLP]+[(10.82,YPC),(10.88,YPC+Vector((0,0,.05))),(11.22,YPC+Vector((-1.9,0,.18)))]); rk(yp,[(8.25,(0,1.25,0)),(9.30,(0,1.25,0)),(9.42,(0,1.75,0)),(9.56,(0,1.25,0)),(9.68,(0,.85,0)),(9.80,(0,1.25,0)),(10.40,(0,1.25,0)),(10.52,(0,1.70,0)),(10.66,(0,1.25,0)),(11.3,(0,1.25,0))])
for t in(9.56,9.80,10.66): snd("squish",t,.7,pitch=1.5); snd("wood_light",t,.7,pitch=1.2)
yk=knob("yk");  swap(yk,11.19,TZ+.27,0,out=12.81,sc=1.75,rz=-.75); rk(yk,[(8.3,(0,0,-.75)),(11.45,(0,0,-.75)),(11.70,(0,0,-.35)),(11.95,(0,0,-1.05)),(12.20,(0,0,-.65)),(12.40,(0,0,-.75))]); snd("latch",11.60,.6); snd("latch",11.90,.6); ys_=stove("ys"); swap(ys_,12.76,TZ,0,out=13.70,sc=1.35)
def reach(name,sleeve,t,z,side,x0,h=.9):
    """a hand that brings (side 1, from the right) or takes (side -1, to the left) a thing"""
    e=empty(name); a=hand(name+"h",sleeve); a.parent=e; a.scale=(1.5,)*3
    if side<0: a.rotation_euler=(0,0,PI)
    if side>0: L=[(t-.55,(TX+x0+1.9,TY-.05,z+.18)),(t-.02,(TX+x0,TY-.05,z+.05)),(t+.10,(TX+x0+.03,TY-.05,z+.02)),(t+.5,(TX+x0+1.6,TY-.05,z+.3))]; s_=[(max(8.25,t-.55),t+.5)]
    else: L=[(t-.80,(TX+x0-1.6,TY-.05,z+.25)),(t-.44,(TX+x0,TY-.05,z)),(t-.36,(TX+x0,TY-.05,z+.05)),(t-.02,(TX+x0-1.9,TY-.05,z+.18))]; s_=[(max(8.25,t-.80),t)]
    lk(e,L); visible(e,s_)
reach("r1","hood",8.79,TZ+.30,-1,-.16); reach("r2","plaid",8.74,TZ+.22,1,.30); reach("r3","hood",11.24,TZ+.20,-1,-.30); reach("r4","teal",11.19,TZ+.27,1,.24); reach("r5","hood",12.81,TZ+.27,-1,-.24); reach("r6","must",12.76,TZ+.12,1,.42); reach("r7","hood",13.70,TZ+.12,-1,-.42)
for t in(8.74,11.19,12.76): snd("cloth",t-.45,.5)
snd("metal_light",8.70,.5,pitch=1.4); snd("wood_light",8.80,1.0,pitch=1.1); snd("wood",11.25,1.1); snd("metal",11.27,.8,pitch=1.1); snd("wood",12.82,1.0,pitch=.8); snd("tin",12.83,1.0,pitch=.8); snd("lighter",12.95,.6); snd("fire_near",13.02,.35,dur=.9)
def drop(o,t,z,h=5,x=0,y=0,rz=0,sc=1,out=None,amp=.10):
    c=Vector((TX+x,TY+y,z)); L=[(t-.40,c+Vector((0,0,h))),(t,c),(t+.09,c+Vector((0,0,amp))),(t+.18,c)]
    keys(o,"location",L+(out or [(17.0,c)])); o.rotation_euler=(0,0,rz); sk(o,[(t-.4,(sc,sc,sc)),(t,(sc,sc,sc)),(t+.05,(sc*1.05,sc*1.05,sc*.88)),(t+.16,(sc,sc,sc)),(17,(sc,sc,sc))])
gz=TZ-.09
yg=generator("yg_"); g1=Vector((TX,TY,TZ-.06)); drop(yg,13.89,TZ-.06,3.2,sc=1.25,out=[(14.40,g1),(14.55,g1+Vector((-.9,-.2,.55))),(14.80,(TX-2.5,TY+.5,.0)),(17,(TX-2.5,TY+.5,.0))],amp=.06); visible(yg,[(13.49,17.02)])
sn=snowmobile("sn"); s1=Vector((TX,TY,TZ-.18)); drop(sn,14.70,TZ-.18,4.5,rz=.12,sc=1.0,out=[(15.30,s1),(15.45,s1+Vector((1.0,-.2,.75))),(15.72,(TX+2.6,TY-1.0,.02)),(17,(TX+2.6,TY-1.0,.02))],amp=.08); visible(sn,[(14.30,17.02)])
vt=truck("vt"); drop(vt,15.62,.10,7,x=.15,y=.75,rz=.10,sc=.92,amp=.14); visible(vt,[(15.22,17.02)])
snd("thud",13.89,1.2,pitch=.8); snd("metal_heavy",13.89,1.0,pitch=.7); snd("creak",13.95,.7,pitch=.7,dur=.4); snd("machine",14.05,.35,dur=.5); snd("thud",14.80,.9,pitch=.7); snd("thud",14.70,1.2,pitch=.65); snd("creak",14.74,.9,pitch=.6,dur=.5); snd("ground",15.72,.8,pitch=.7); snd("plank",15.62,1.5,pitch=.6); snd("thud",15.63,1.5,pitch=.42); snd("metal_plate_heavy",15.68,1.1,pitch=.6); snd("wood_light",16.05,.7)
for i in range(34):
    q=random.Random(i); a=q.uniform(0,2*PI); d=q.uniform(1.0,4.2); o=ball("du",(0,0,0),q.uniform(.10,.46),"dustc",seg=12); b=Vector((TX+1.4*math.cos(a),TY-.2+.6*math.sin(a),.10)); lk(o,[(15.60,b),(16.0,b+Vector((d*math.cos(a)*.6,d*math.sin(a)*.4,q.uniform(.1,.9)))),(16.5,b+Vector((d*math.cos(a)*.8,d*math.sin(a)*.5,q.uniform(.4,1.5))))]); sk(o,[(15.60,.001),(15.80,1.1),(16.1,.9),(16.55,.001)]); visible(o,[(15.60,16.55)])
H2=hero("H2"); pos(H2,13.42,X-1.25,-1.0,0,PI-.35); neutral(H2,13.42); visible(H2["root"],sp(5))
arms(H2,[(13.42,(.3,.1,0),.8),(13.9,(1.3,.5,0),1.0),(14.3,(.6,.2,0),1.0),(14.72,(1.6,.7,0),.9),(15.1,(.8,.3,0),1.0),(15.62,(1.5,.9,0),1.2),(16.1,(1.0,.4,0),1.0),(16.3,(2.7,-.45,0),.2),(17,(2.8,-.55,0),.2)],[(13.42,(.3,-.1,0),.8),(13.9,(1.3,-.5,0),1.0),(14.3,(.6,-.2,0),1.0),(14.72,(1.6,-.7,0),.9),(15.1,(.8,-.3,0),1.0),(15.62,(1.5,-.9,0),1.2),(16.1,(1.0,-.4,0),1.0),(16.3,(2.7,.45,0),.2),(17,(2.8,.55,0),.2)])
limb(H2,"head",[(13.42,(0,0,-.7)),(13.7,(.35,0,-.7)),(13.92,(-.1,0,-.8)),(14.5,(.4,0,-.8)),(14.75,(0,0,-.8)),(15.4,(.5,0,-.8)),(15.66,(.1,0,-.8)),(16.2,(0,0,0)),(17,(.05,.1,0))]); hx,hy=X-1.25,-1.0
lk(H2["root"],[(13.42,(hx,hy,0)),(13.89,(hx,hy,0)),(13.98,(hx,hy,.07)),(14.08,(hx,hy,0)),(14.70,(hx,hy,0)),(14.80,(hx-.05,hy,.10)),(14.92,(hx-.08,hy,0)),(15.62,(hx-.08,hy,0)),(15.74,(hx-.1,hy-.05,.18)),(15.90,(hx-.1,hy-.05,0)),(16.25,(hx-.1,hy-.05,0)),(16.40,(hx-.1,hy-.05,.16)),(16.55,(hx-.1,hy-.05,0)),(16.70,(hx-.1,hy-.05,.16)),(16.85,(hx-.1,hy-.05,0)),(17,(hx-.1,hy-.05,.1))])
snd("step_grass",16.55,.7); snd("step_grass",16.85,.7); snd("cloth",16.25,.6)
# ========== STAGE DOOR ==========
X=SD; boxes("sdw",[(X-1.95,1.3,1.8,2.5,.2,3.6,0),(X+1.95,1.3,1.8,2.5,.2,3.6,0),(X,1.3,3.0,1.42,.2,1.2,0),(X,1.18,2.46,1.70,.10,.14,1)]+[(X+s*.78,1.18,1.2,.14,.10,2.4,1) for s in(-1,1)]+[(X+s*2.2,1.17,.35,1.7,.05,.70,2) for s in(-1,1)],["wallc","wht","vanb"],.006); box("sdf",(X,-1.0,-.03),(7,6,.06),"slab1",0)
for i in range(9):
    for j in range(8): box("tl",(X-2.4+i*.6,-2.2+j*.5,.0),(.592,.492,.02),"slab%d"%((i+j)%2*2),.004,2)
DO=empty("DO",(X-.70,1.22,0)); st=[(.24*math.cos(PI/2+i*PI/5)*(1 if i%2==0 else .42),.24*math.sin(PI/2+i*PI/5)*(1 if i%2==0 else .42)) for i in range(10)]; parent([box("d",(.70,0,1.19),(1.38,.05,2.36),"curt",.01),plate("s",[st],.03,"au",(.70,-.045,1.98),.006,rot=(PI/2,0,0)),ball("k",(1.25,-.06,1.10),.045,"brass",seg=14)],DO); rk(DO,[(17.02,(0,0,0)),(18.10,(0,0,0)),(18.45,(0,0,1.55)),(19.22,(0,0,1.6))]); visible(DO,DOOR)
for i in range(13):
    a=PI*i/12; bx,bz=(X-.95*math.cos(a)*1.0,2.62+.42*math.sin(a)); ball("bl",(bx,1.14,bz),.045,"ly",seg=12)
box("sdg",(X,4.0,1.4),(5,.05,4),"lp",0) if False else None
for s,m in((-1,"stov"),(1,"genr")): lathe("cn",[(.20,0),(.22,.02),(.22,.50),(.20,.52)],"can" if s<0 else "gb1",(X+s*1.75,.75,0),n=28)
boxes("cr",[(X+1.72,.2,.25,.62,.55,.50,0),(X-1.8,.0,.20,.55,.5,.40,0)],["plk" if "plk" in M else "pine"],.01)
light("AREA","sdl",(X,3.4,1.5),(X,0,1.0),110,(1,.30,.75),[(18.10,19.22)],shape="RECTANGLE",size=1.3,size_y=2.2); box("sdb",(X,3.9,1.3),(4,.05,4),"scr",0) if False else None
bk=box("sdk",(X,2.9,1.3),(3.0,.05,3.0),"glowp",0); visible(bk,[(18.10,19.22)])
H3=hero("H3"); visible(H3["root"],DOOR); pos(H3,17.02,X+.05,-.45,0,PI+.05); neutral(H3,17.02)
arms(H3,[(17.02,(.1,.1,0),.3),(17.3,(.7,.55,0),1.4),(17.6,(.7,.5,0),1.45),(17.95,(.2,.1,0),.5)],[(17.02,(.1,-.1,0),.3),(17.3,(.7,-.55,0),1.4),(17.6,(.7,-.5,0),1.45),(17.95,(.2,-.1,0),.5)]); limb(H3,"head",[(17.02,(0,0,.3)),(17.3,(0,.18,0)),(17.8,(0,.15,0)),(18.1,(0,0,.5))])
rk(H3["root"],[(17.02,(0,0,PI+.05)),(17.85,(0,0,PI+.05)),(18.25,(0,0,0))]); walk(H3,18.42,19.22,(X+.05,-.45),(X+.02,1.55),step="step_stone",vol=.7)
snd("cloth",17.25,.6); snd("door_open",18.12,1.2); snd("step_stone",18.05,.5); snd("breath",17.45,.4)
# ========== CLUB ==========
X=K; 
for i in range(20): box("cf",(X-3.8+i*.4,.2,-.02),(.392,4.4,.04),"walnut",.004,1)
box("cfr",(X,2.45,-.45),(8,.06,.86),"blk",.01); box("cpit",(X,8,-.95),(16,11,.06),"rfg",0); 
v=[];f=[]
for i in range(161): x=-4+i*.05; y=-2.7+.10*math.sin(i*.9); v+=[(X+x,y,-.02),(X+x,y,4.4)]; 
for i in range(160): f.append((2*i,2*i+2,2*i+3,2*i+1))
mesh_("cur",v,f,"curt")
def amp(x,y,z,rz,s=1): e=empty("am",(X+x,y,z)); parent([box("a",(0,0,.42),(.80,.42,.84),"blk",.03),box("ag",(0,-.215,.34),(.70,.02,.58),"grey",.01),box("ap",(0,-.215,.73),(.70,.02,.10),"can",.005)]+[cyl("ak",(-.28+i*.08,-.23,.73),.018,.02,"blk",rot=(PI/2,0,0),n=12) for i in range(7)],e); e.rotation_euler=(0,0,rz); e.scale=(s,)*3
for x,z in((-2.3,0),(-2.3,.86),(2.35,0)): amp(x,-1.9,z,PI)
amp(-1.75,1.9,0,.0,.62); amp(1.75,1.95,0,.0,.62)
boxes("trs",[(X,6.8,4.25,12,.10,.10,0),(X,6.8,3.75,12,.10,.10,0)]+[(X-5.8+i*.5,6.8,4.0,.05,.05,.60,0) for i in range(24)],["can"],.004)
bmm=mat("beam",(1,1,1),1,Alpha=.0)
for n_,c_ in dict(lr=(1,.10,.06),lb=(.10,.35,1),ly=(1,.62,.15),lp=(.85,.12,.9)).items(): m_("bm"+n_,(0,0,0),1,Alpha=.085,Emission_Color=(*c_,1),Emission_Strength=1.3)
for i in range(11):
    m=("lr","ly","lb","lp")[i%4]; e=empty("sp",(X-5+i*1.0,6.7,3.60)); parent([lathe("sl",[(.10,-.02),(.17,.0),(.17,.28),(.12,.36)],"blk",n=20,rot=(-PI/2-.45,0,0)),ball("sf",(0,-.06,-.03),.15,m,seg=16)],e)
    if i%2: b_=lathe("bmc",[(.13,0),(1.05,5.2)],"bm"+m,(X-5+i*1.0,6.6,3.56),n=28,rot=(PI/2+.42,0,(5-i)*.07)); b_.visible_shadow=False; visible(b_,sp(7))
box("cbk",(X,11.6,1.6),(18,.1,6.5),"wallp",0)
for i in range(60): ball("cbl",(X-8+i*.27,11.4,2.0+.35*abs(math.sin(i*.42))),.045,("ly","lp","lb")[i%3],seg=8)
FN=[]; q=random.Random(9)
for j in range(4):
    for i in range(9): x=-3.6+i*.9+(j%2)*.45+q.uniform(-.12,.12); y=3.35+j*.85+q.uniform(-.1,.1); o=inst("fa",FANS[(i*2+j)%6],(X+x,y,-.92),PI+q.uniform(-.25,.25)+.10*x,1); FN.append((o,x,y))
for i,(o,x,y) in enumerate(FN):
    q=random.Random(i); L=[]; t=19.22+q.random()*.3; b=Vector((X+x,y,-.92))
    while t<21.0: L+=[(t,b),(t+.2,b+Vector((0,0,.13))),(t+.4,b)]; t+=.42
    lk(o,L+[(22.82,b),(22.95+q.random()*.2,b+Vector((0,-.10,0))),(24.1,b+Vector((0,-.12,0)))])
ST=figure("ST","leath","leath",head="hair",shoe="boot"); parent([lathe("hl",[(.05,-.24),(.115,-.16),(.135,0),(.135,.12),(.10,.23),(.02,.255)],"hair",(0,-.03,0),n=24)],ST["head"]); parent([plate("sb",[[(a*.45,b*.45) for a,b in st]],.012,"au",(0,-.137,1.20),.003,rot=(PI/2,0,0))],ST["root"]); pos(ST,19.22,X-.42,.75,0,.10); neutral(ST,19.22); visible(ST["root"],sp(7))
gt=guitar("gt"); gt.parent=ST["root"]; gt.location=(.02,.20,1.02); gt.rotation_euler=(0,-1.05,PI)
arms(ST,[(19.22,(.9,.75,0),.75),(20.2,(.95,.85,0),.7),(21.1,(.9,.75,0),.75)],[(19.22+i*.21,(.45,-.05,0),1.15 if i%2 else 1.45) for i in range(10)]); rk(ST["root"],[(19.22+i*.42,(.0,.05*(1 if i%2 else -1),.10)) for i in range(6)]); limb(ST,"head",[(19.22+i*.21,(.25 if i%2 else -.05,0,0)) for i in range(10)])
H4=hero("H4"); visible(H4["root"],sp(7)); pos(H4,19.22,X+.52,.80,0,.25); neutral(H4,19.22); arms(H4,[(19.22+i*.42,(2.5 if i%2 else 2.8,-.42,0),.3) for i in range(6)],[(19.22+i*.42,(2.8 if i%2 else 2.5,.42,0),.3) for i in range(6)]); limb(H4,"head",[(19.22,(0,0,.9)),(20.0,(0,.1,.95)),(20.5,(0,0,.2)),(21.1,(0,0,.9))]); H4["root"].location=(X+.52,.80,0); hop(H4,19.22,21.1,.11,.42)
for i in range(9): snd("drum",19.28+i*.21,.8 if i%2==0 else .5,pitch=.8 if i%2==0 else 1.1)
snd("crowd",19.22,1.0,dur=1.88); visible(ST["root"],sp(7))
# the swap for the globe, then why
H5=hero("H5"); visible(H5["root"],sp(8)+sp(10)); pos(H5,21.12,X,.35,0,0); neutral(H5,21.12)
G1=globe("G1",0,0,flakes=26); G1.scale=(1.5,)*3; visible(G1,sp(8)+sp(10)); gz_=[(21.12,(0,.36,.86)),(21.5,(0,.36,.86)),(21.95,(0,.40,.97)),(24.15,(0,.40,.97)),(24.7,(0,.44,1.00)),(25.4,(0,.46,1.00))]; lk(G1,[(t,(X+p[0],.35+p[1],p[2])) for t,p in gz_]); hold2(H5,[(t,(p[0],p[1],p[2]+.05)) for t,p in gz_],.165)
limb(H5,"head",[(21.12,(0,0,0)),(21.6,(-.28,0,0)),(22.2,(-.32,0,0)),(22.8,(-.32,0,0)),(24.15,(-.32,0,0)),(24.45,(-.05,.0,0)),(24.8,(-.02,.18,0)),(25.4,(-.02,.18,0))])
snd("cloth",21.55,.5); snd("glass_light",21.95,.6,pitch=.9); snd("breath",22.3,.4); snd("cloth",24.45,.4); snd("glass_light",24.72,.35)
# one fan slaps his forehead
SF=person("SF","must","jean","hat",mouth=True); visible(SF["root"],sp(9)); pos(SF,22.82,X-.10,2.72,-.92,PI); neutral(SF,22.82); arms(SF,[(22.82,(.2,.1,0),.4),(24.1,(.3,.2,0),.7)],near([(22.82,((.2,-.1,0),.4)),(23.12,ik("R",(.42,.22,1.60))),(23.42,ik("R",(.035,.135,1.70))),(24.1,ik("R",(.035,.135,1.70)))])); limb(SF,"head",[(22.82,(0,0,0)),(23.40,(0,0,0)),(23.48,(.10,0,0)),(23.65,(0,0,0)),(24.05,(0,0,0))])
snd("fist",23.42,.8,pitch=1.4); snd("breath",22.95,.7,pitch=.8); snd("cloth",23.2,.5)
# ========== GLOBE ROOM ==========
X=E; GW=2.2
for i in range(17): box("gf",(X-3.0+i*.375,.0,-.02),(.368,5.4,.04),"floorU",.003,1)
boxes("gw",[(X,GW+.35,2.0,6.6,.1,4.4,0)]+[(X+s*3.1,.2,2.0,.1,4.6,4.4,0) for s in(-1,1)],["wallo"],0); cyl("rug",(X,.1,.012),1.5,.02,"plum" if False else "rugG",n=64)
RW,CO_=6,17; dx=.335; z0=.42; dz=.46; LSH=[(X,GW+.12,z0+j*dz-.02,CO_*dx+.12,.36,.035,0) for j in range(RW+1)]+[(X+s*(CO_*dx/2+.06),GW+.12,z0+RW*dz/2-.02,.05,.36,RW*dz+.04,0) for s in(-1,0,1) if s]+[(X,GW+.12,.20,CO_*dx+.12,.38,.40,1)]; boxes("shv",LSH,["walnut","walnut"],.005); box("shb",(X,GW+.29,z0+RW*dz/2),(CO_*dx+.1,.02,RW*dz),"oakx",0)
GMs=[bake("gm%d"%i,globe("gg%d"%i,i%4,i%3,lo=True)) for i in range(8)]; HOLE=(2,8)
for j in range(RW):
    for i in range(CO_):
        if (j,i)==HOLE: continue
        q=random.Random(j*40+i); inst("gl",GMs[q.randrange(8)],(X+(i-(CO_-1)/2)*dx,GW+.10,z0+j*dz),q.uniform(-.4,.4),1.18)
hz_=z0+HOLE[0]*dz; ring_=empty("RG",(X,GW+.08,hz_)); plate("dst",[[(-.15,-.15),(.15,-.15),(.15,.16),(-.15,.16)],[(.135*math.cos(-a),.135*math.sin(-a)) for a in[2*PI*i/30 for i in range(30)]]],.004,"dust2",(X,GW+.10,hz_+.002),.001)
for k in range(18):   # the dashed gold outline of the missing globe
    a0,a1=2*PI*k/18,2*PI*(k+.55)/18; v=[];f=[]; tube(v,f,[(.148*math.cos(a0+(a1-a0)*i/4),0,.215+.148*math.sin(a0+(a1-a0)*i/4)) for i in range(5)],.007,8); o=mesh_("ds",v,f,"au"); o.parent=ring_
for s in(-1,0,1): o=box("db",(s*.075,0,.012),(.05,.012,.014),"au",.003); o.parent=ring_
sk(ring_,[(25.46,.001),(28.35,.001),(28.55,1.12),(28.7,1),(29.1,1.06),(29.5,1),(30,1.06)]); visible(ring_,sp(11,12))
boxes("ldr",[(X-1.95+s*.22,1.62,1.45,.05,.05,2.95,0) for s in(-1,1)]+[(X-1.95,1.62,.3+i*.32,.42,.05,.035,0) for i in range(9)],["pine"],.006)
plant(X+2.55,.9,1.2)
light("SPOT","gsp",(X,.9,2.4),(X,GW+.1,hz_+.15),55,(1,.80,.45),[(28.10,30.0)],spot_size=.45,spot_blend=.7,shadow_soft_size=.05)
G2=globe("G2",0,0); G2.scale=(1.18,)*3; h6=hand("H6","hood"); G2.parent=h6; h6.scale=(1.2,)*3; G2.scale=(1.0,)*3; G2.location=(-.06,-.02,-.16); h6.rotation_euler=(0,-.25,.7); lk(h6,[(28.10,(X+1.3,1.0,hz_+.0)),(29.15,(X+1.3,1.0,hz_+.0)),(29.65,(X+.20,1.86,hz_+.235)),(30.0,(X+.17,1.88,hz_+.23))]); visible(h6,[(29.1,30.0)])
snd("step_wood",25.75,.4); snd("step_wood",26.3,.4); snd("glass_light",27.0,.25); snd("cloth",29.25,.5); snd("glass_light",29.62,.5); snd("clock",25.6,.3) ; snd("clock",26.6,.3); snd("clock",27.6,.3); snd("clock",28.6,.3)
# the collector turns round: director's chair
DC=empty("DC",(X+.05,.15,0)); cw,cz=.31,.55; parent([box("se",(0,0,cz),(.56,.44,.025),"blk",.01),box("bk",(0,-.21,1.02),(.60,.02,.24),"blk",.008)]+[box("po",(s*cw,-.21,.86),(.035,.035,.62),"oakx",.006) for s in(-1,1)]+[box("pf",(s*cw,.19,.68),(.035,.035,.26),"oakx",.006) for s in(-1,1)]+[box("ar",(s*cw,-.0,.81),(.06,.50,.025),"oakx",.006) for s in(-1,1)]+[box("xl",(0,y,.28),(.80,.03,.035),"oakx",.005,rot=(0,s*.72,0)) for s in(-1,1) for y in(-.19,.19)]+[box("xf",(s*cw,0,.02),(.04,.48,.035),"oakx",.005) for s in(-1,1)],DC)
MV=person("MV","plum","denim","none_"); MH=[lathe("be",[(.09,.17),(.150,.195),(.150,.225),(.09,.25),(.01,.255)],"curt",(0,-.02,0),n=28),ball("bs",(0,-.02,.262),.014,"curt",seg=8),ball("hr",(0,-.028,.115),.106,"hair",(1,1,.98),24),lathe("brd",[(.02,-.03),(.075,-.005),(.098,.035),(.100,.055)],"hair",(0,.012,0),n=24)]
for s in(-1,1): v=[];f=[]; tube(v,f,[(s*.040+.029*math.cos(a),.116,.112+.029*math.sin(a)) for a in[2*PI*k/18 for k in range(19)]],.0045,8); MH.append(mesh_("gls",v,f,"blk"))
MH.append(box("gbr",(0,.118,.114),(.024,.006,.007),"blk",.001)); parent(MH,MV["head"]); MV["root"].parent=DC; MV["root"].location=(0,-.03,-.28)
for k,s in(("L",-1),("R",1)): MV["hip"+k].rotation_euler=(1.45,-s*.08,0); MV["kn"+k].rotation_euler=(-1.35,0,0)
rk(DC,[(30.0,(0,0,.12)),(31.95,(0,0,.12)),(32.28,(0,0,PI+.12)),(32.38,(0,0,PI-.05)),(33.4,(0,0,PI))]); visible(DC,sp(13))
arms(MV,near([(30.0,((.6,.05,0),1.0)),(31.9,((.6,.05,0),1.0)),(32.3,ik("L",(-.215,.56,1.34))),(33.4,ik("L",(-.215,.56,1.34)))]),near([(30.0,ik("R",(.34,.10,1.95))),(30.9,ik("R",(.34,.10,1.95))),(31.0,ik("R",(.40,.10,1.92))),(31.1,ik("R",(.28,.10,1.95))),(31.2,ik("R",(.40,.10,1.92))),(31.3,ik("R",(.28,.10,1.95))),(31.4,ik("R",(.34,.10,1.95))),(31.75,ik("R",(.20,.46,1.35))),(32.3,ik("R",(.10,.58,1.60))),(32.42,ik("R",(.10,.58,1.62))),(32.56,ik("R",(.10,.58,1.555))),(33.4,ik("R",(.10,.58,1.555)))])); limb(MV,"head",[(30.0,(-.1,0,0)),(31.3,(0,0,.35)),(31.9,(0,0,0)),(32.4,(0,0,0)),(32.62,(.05,0,.0)),(33.4,(0,.1,0))])
CB=empty("CB",(-.04,.60,1.12)); CT=empty("CT",(-.17,0,.125)); parent([box("cb",(0,0,0),(.34,.02,.24),"blk",.004)]+[box("cs",(-.13+i*.085,.012,.095),(.034,.004,.024),"wht",0,rot=(0,.4,0)) for i in range(4)]+[box("cl",(0,.012,z),(.29,.003,.006),"wht",0) for z in(.05,-.02,-.075)],CB); parent([box("ct",(.17,0,.015),(.34,.022,.035),"blk",.003)]+[box("cu",(.04+i*.085,.0125,.015),(.034,.004,.024),"wht",0,rot=(0,-.4,0)) for i in range(4)],CT); CT.parent=CB; CB.parent=DC; CB.rotation_euler=(0,0,0); rk(CT,[(30.0,(0,-.55,0)),(32.42,(0,-.65,0)),(32.56,(0,0,0)),(32.62,(0,-.05,0)),(32.68,(0,0,0)),(33.4,(0,0,0))])
visible(DC,sp(13)); snd("creak",30.5,.3,dur=.4); G6=globe("G6",3,1); G6.scale=(.95,)*3; G6.parent=MV["root"]; lk(G6,[(30.0,(.34,.10,1.98)),(30.9,(.34,.10,1.98)),(31.0,(.40,.10,1.95)),(31.1,(.28,.10,1.98)),(31.2,(.40,.10,1.95)),(31.3,(.28,.10,1.98)),(31.4,(.34,.10,1.98)),(31.75,(.12,.42,1.10))]); visible(G6,[(30.0,31.80)]); snd("glass_light",31.0,.5,pitch=1.2); snd("glass_light",31.2,.5,pitch=1.2); snd("cloth",31.5,.4); snd("wood",31.98,.7,pitch=.8); snd("creak",32.0,.6,dur=.28); snd("wood_light",32.56,1.5,pitch=1.3)
# ========== FILM STUDIO ==========
X=F; box("ff",(X,0,-.03),(9,8,.06),"grey",0); box("fw",(X,3.4,2.2),(9,.1,4.6),"wallc",0); 
BD=boxes("bd",[(X-.1,2.6,1.75,4.2,.05,2.7,0)]+[(X-.1+s*2.13,2.58,1.75,.08,.10,2.8,1) for s in(-1,1)]+[(X-.1,2.58,3.13,4.3,.10,.08,1)]+[(X-.1+s*1.7,2.9,.9,.07,.07,1.9,1) for s in(-1,1)],["sky_","pine"],.004)
def hillp(m,y,L): plate("hl",[[(X-2.15,.42)]+[(X-2.15+4.1*i/24,.42+f_) for i,f_ in enumerate(L)]+[(X+1.95,.42)]],.02,m,(0,y,0),.002,rot=(PI/2,0,0))
hillp("hedge",2.545,[.95+.35*math.sin(i*.45+1) for i in range(25)]); hillp("blade",2.52,[.50+.22*math.sin(i*.35+3) for i in range(25)]); cyl("sun",(X+.95,2.56,2.45),.30,.02,"au",rot=(PI/2,0,0),n=48,bev=0)
box("fgr",(X-.1,1.9,.02),(4.2,1.3,.05),"grass",0); 
MC=empty("MC",(X+1.55,.55,0)); parent([box("cb",(0,0,1.42),(.24,.52,.30),"blk",.03),cyl("cl",(0,.36,1.42),.075,.24,"iron",rot=(PI/2,0,0)),cyl("cl",(0,.50,1.42),.10,.06,"blk",rot=(PI/2,0,0)),cyl("r1",(0,-.12,1.70),.15,.07,"blk",rot=(0,PI/2,0)),cyl("r2",(0,.18,1.70),.15,.07,"blk",rot=(0,PI/2,0)),cyl("r3",(-.04,-.12,1.70),.05,.03,"can",rot=(0,PI/2,0)),cyl("r4",(-.04,.18,1.70),.05,.03,"can",rot=(0,PI/2,0)),box("rl",(-.125,-.12,1.50),(.01,.04,.03),"lr",.002)]+[curve("tl",[(0,0,1.25),(.45*math.cos(a),.45*math.sin(a),0)],.022,"iron") for a in(.5,2.6,4.7)],MC); MC.rotation_euler=(0,0,.75)
for s,x,y in((1,-1.75,.9),(1,2.0,1.6)): parent([cyl("ls",(0,0,1.1),.02,2.2,"iron"),box("lb",(0,-.02,2.3),(.55,.16,.45),"blk",.03),box("lf",(0,-.11,2.3),(.49,.02,.39),"ly",.01)]+[curve("lt",[(0,0,.4),(.4*math.cos(a),.4*math.sin(a),.02)],.015,"iron") for a in(.5,2.6,4.7)],empty("LS",(X+x,y,0)))
H7=hero("H7"); pos(H7,33.40,X-.62,-.02,0,-PI/2); neutral(H7,33.4); M7=MV; visible(H7["root"],FILM)
M2=person("M2","plum","denim","none_"); parent([o.copy() for o in MH] and [],M2["head"])
for o in MH: c=o.copy(); C.objects.link(c); c.parent=M2["head"]; c.animation_data_clear(); c.hide_render=False
pos(M2,33.40,X+.62,-.02,0,PI/2); neutral(M2,33.4); visible(M2["root"],FILM)
gA=Vector((X-.24,-.02,1.10)); gB=Vector((X+.24,-.02,1.10)); G3=globe("G3",0,0); G3.scale=(1.35,)*3; lk(G3,[(33.40,gA),(33.62,gA),(34.05,(X+.0,-.16,1.24)),(34.40,gB),(34.75,gB+Vector((.05,0,.10))),(35.46,gB+Vector((.05,0,.10)))]); visible(G3,FILM)
TK=ticket("TK"); TK.scale=(1.5,)*3; lk(TK,[(33.40,gB+Vector((.02,-.05,.22))),(33.75,gB+Vector((.02,-.05,.22))),(34.15,(X,-.28,1.52)),(34.55,gA+Vector((0,-.24,.26))),(34.85,gA+Vector((-.02,-.24,.36))),(35.46,gA+Vector((-.02,-.24,.36)))]); rk(TK,[(33.4,(0,0,0)),(34.15,(0,.15,0)),(34.55,(0,-.1,0)),(35.46,(0,.08,0))]); visible(TK,FILM)
GP=lambda sx,L:[(t,(0,(x-(X+sx*.62))*-sx+0,z)) for t,x,z in L]
hold2(H7,GP(-1,[(33.4,X-.24,1.17),(33.62,X-.24,1.17),(34.0,X-.10,1.26),(34.5,X-.26,1.38),(34.85,X-.28,1.45),(35.46,X-.28,1.45)]),.16); hold2(M2,GP(1,[(33.4,X+.26,1.30),(33.75,X+.26,1.30),(34.1,X+.12,1.30),(34.40,X+.24,1.17),(34.75,X+.29,1.27),(35.46,X+.29,1.27)]),.16); limb(H7,"head",[(33.4,(-.15,0,.2)),(34.5,(-.05,0,.2)),(34.9,(.05,0,.75)),(35.46,(.05,0,.8))]); limb(M2,"head",[(33.4,(-.1,0,-.2)),(34.4,(-.3,0,-.1)),(35.46,(-.3,0,-.1))]); lk(M2["root"],[(33.4,(X+.62,-.02,0)),(34.75,(X+.62,-.02,0)),(34.88,(X+.62,-.02,.06)),(35.0,(X+.62,-.02,0)),(35.13,(X+.62,-.02,.06)),(35.26,(X+.62,-.02,0)),(35.46,(X+.62,-.02,0))])
snd("cloth",33.65,.6); snd("glass_light",34.40,.7); snd("paper",34.52,.9); snd("motor",33.45,.25,dur=1.9); snd("step_carpet",35.0,.5); snd("step_carpet",35.26,.5)
# ========== PRAIRIE TOWN ==========
X=P; pg_=mesh_("pg",[(X-300,-80,-.02),(X+300,-80,-.02),(X+300,300,-.02),(X-300,300,-.02)],[(0,1,2,3)],"wheat"); visible(pg_,PRA); PD=[]; q=random.Random(12)
for j in range(6):
    for i in range(-6,13): PD.append((X+i*17+(j%2)*7,26+j*17,-.02+.004*((i+j)%3),16,15.6,.06,q.randrange(4)))
boxes("pd",PD,["wheat","wheat2","grass","wheat"],0); box("yard",(X,6.0,-.0),(34,11,.05),"grass",0); box("st",(X,-1.2,.01),(80,4.6,.06),"dirt",0); box("sw",(X,1.45,.03),(34,.9,.09),"conc0",.01); box("rdl",(X-2.5,-30,.005),(4.2,54,.05),"dirt",0)
grass(X,-13,13,2.1,3.6,9000,8); grass(X,-14,14,-9,-3.7,15000,9,lambda x,y:abs(x+2.5)<2.2,m="wstem",h0=.25,h1=.55,w=.010)
box("rd2",(X+90,-4,.005),(3.4,70,.05),"dirt",0); grass(X+90,-9,9,-16,6,15000,19,lambda x,y:abs(x)<1.8,m="wstem",h0=.35,h1=.75,w=.012)
for i in range(9): boxes("tph",[(X+93.2,-14+i*9,2.6,.16,.16,5.2,0),(X+93.2,-14+i*9,4.7,1.3,.10,.12,0)],["bark"],.01)
TH=[(-13.2,"red"),(-6.6,"blue"),(6.6,"green"),(13.2,"tan")]; HL=(X,4.2,0)
for x,m in TH: inst("th",HM[m],(X+x,4.2,0))
fin=inst("fin",HM["cream"],HL); 
for i,(x,y) in enumerate(((-9.9,4.6),(9.9,4.7),(-3.4,7.4),(3.6,8.2),(16.6,6),(-16.4,7))): inst("pt",TR[i%2],(X+x,y,0),i,1.0)
# grain elevator
ge=empty("ge",(X+19.5,11,0)); v=[(-2,0,0),(2,0,0),(2,4,0),(-2,4,0),(-2,0,8),(2,0,8),(2,4,8),(-2,4,8),(-1,0,10),(1,0,10),(1,4,10),(-1,4,10),(-1,0,12),(1,0,12),(1,4,12),(-1,4,12),(0,0,13),(0,4,13)]; o=mesh_("gq",v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,13,12),(9,10,14,13),(10,11,15,14),(11,8,12,15),(12,13,16),(15,17,14),(13,14,17,16),(15,12,16,17)],"rdw"); [setattr(p,"use_smooth",False) for p in o.data.polygons]; o.parent=ge
ge2=empty("ge2",(X-20,12,0)); parent([cyl("s1",(0,0,2.6),1.6,5.2,"can"),lathe("s2",[(1.7,5.2),(.2,6.3),(.1,6.4)],"can",n=36)],ge2)
for i,(x,y,z,k) in enumerate(((84,70,22,3.0),(96,75,28,3.3),(90,80,17,2.4),(-14,75,24,3.2),(8,80,29,3.6),(26,80,22,3.0),(-34,85,31,4),(-3,85,38,3.2))): cloud(X+x,y,z,k,i,PRA)
for i,(x,y,z,k) in enumerate(((-6,45,20,2.4),(7,50,25,2.8),(0,52,31,2.2))): cloud(YD+x,y,z,k,i+9,YARD)
# 15: nobody there yet
H8=hero("H8"); pos(H8,35.46,X+90,-13,0,PI); neutral(H8,35.46); visible(H8["root"],sp(15)); T8=ticket("T8"); T8.scale=(1.25,)*3; T8.parent=H8["elR"]; T8.location=(0,.03,-.40); T8.rotation_euler=(PI,0,PI) ; visible(T8,sp(15))
arms(H8,[(35.46,(.05,.1,0),.2),(36.55,(.05,.1,0),.2),(36.8,(.7,.5,0),1.4),(37.7,(.7,.45,0),1.4)],[(35.46,(.4,-.1,0),.6),(35.85,(2.75,-.12,0),.15),(36.3,(2.7,-.05,0),.15),(36.7,(2.75,-.2,0),.15),(37.1,(2.7,-.05,0),.15),(37.5,(2.75,-.2,0),.15),(37.7,(2.7,-.1,0),.15)]); limb(H8,"head",[(35.46,(0,0,0)),(36.0,(.05,0,0)),(36.5,(.0,0,.75)),(36.85,(0,0,.75)),(37.2,(0,0,-.75)),(37.6,(0,0,-.75))])
snd("cloth",35.75,.5); snd("wind_soft",35.5,.5,dur=2.2); snd("bird",36.4,.4); snd("paper",36.1,.4); snd("crow",37.2,.35)
# 16..18 the town
TW=[]; q=random.Random(21); PO=[(-1.9,.35),(-1.1,.05),(-.35,.45),(.45,.10),(1.2,.40),(1.95,.05),(-2.6,.95),(-1.5,1.10),(-.7,1.25),(.1,1.0),(.85,1.25),(1.65,1.05),(2.5,.85),(-3.3,.4),(3.2,.35)]
for i,(x,y) in enumerate(PO):
    b,a=MEN[(i*5+i//6)%6]; s=(1,.94,1.03,.78 if i%5==3 else .97)[i%4]; o=inst("tm",b,(X+x,y,.05),PI+q.uniform(-.12,.12)-.06*x,s); ar=inst("ta",a,(.215,0,1.37)); ar.parent=o; t=37.78+q.uniform(0,.45); ar.rotation_euler=(.1,-.1,0)
    rk(ar,[(37.70,(.1,-.1,0)),(t,(.1,-.1,0)),(t+.22,(3.05,-.12,0)),(t+.34,(2.85,-.1,0)),(39.0,(2.95,-.15,0)),(39.96,(3.0,-.02,0)),(41.8,(3.0,-.02,0))]); al=inst("tl",a,(-.215,0,1.37)); al.parent=o; rk(al,[(37.70,(.1,.1,0)),(39.0,(.1,.1,0)),(39.96,(3.0,.02,0)),(41.8,(3.0,.02,0))])
    L=[(37.70,(X+x,y,.05)),(t,(X+x,y,.05)),(t+.12,(X+x,y,.13)),(t+.24,(X+x,y,.05)),(39.0,(X+x,y,.05)),(39.96,(X+x*.72,y*1.0-.1,.05))]; tt=40.1
    while tt<41.7: L+=[(tt,(X+x*.72,y-.1-(tt-40)*.55,.05)),(tt+.13,(X+x*.72,y-.1-(tt+.13-40)*.55,.10))]; tt+=.27
    lk(o,L); visible(o,sp(16,18))
H9=hero("H9"); pos(H9,37.70,X+.86,-2.6,.04,.30); neutral(H9,37.7); visible(H9["root"],sp(16)+sp(17)); T9=ticket("T9"); T9.scale=(1.3,)*3; T9.parent=H9["elR"]; T9.location=(0,.0,-.40); T9.rotation_euler=(0,PI,0); visible(T9,sp(16)); arms(H9,[(37.7,(.1,.1,0),.3)],[(37.7,(2.7,-.1,0),.2),(38.2,(2.75,-.2,0),.2),(38.7,(2.7,-.05,0),.2),(39.05,(2.75,-.2,0),.2)]); limb(H9,"head",[(37.7,(0,0,0)),(38.1,(0,0,.4)),(38.7,(0,0,-.3)),(39.05,(0,0,0))])
snd("cloth",37.95,.7); snd("cloth",38.15,.6); snd("crowd",37.9,.6,dur=1.1); snd("step_gravel",38.2,.5); snd("step_gravel",38.4,.5); snd("wind_soft",39.05,.8,dur=.9); snd("dog",39.45,.4)
hc=inst("hc_",HM["cream"],(X,-.4,2.0),0,.62); lk(hc,[(39.96,(X,.95,1.62)),(40.2,(X,.70,2.20)),(40.5,(X,.50,2.03)),(40.77,(X,.35,2.10)),(41.04,(X,.20,2.03)),(41.31,(X,.05,2.10)),(41.58,(X,-.10,2.03)),(41.8,(X,-.22,2.08))]); rk(hc,[(39.96,(0,-.05,0)),(40.3,(.02,.05,0)),(40.6,(0,-.035,0)),(40.9,(0,.035,0)),(41.2,(0,-.035,0)),(41.5,(0,.035,0)),(41.8,(0,0,0))]); visible(hc,sp(18)); visible(fin,sp(19,21))
snd("wood_heavy",40.05,1.1,pitch=.6); snd("creak",40.15,.7,pitch=.5,dur=.6); [snd("step_gravel",40.1+i*.27,.8,pitch=.9) for i in range(7)]; snd("creak",40.9,.6,pitch=.5,dur=.6)
# 19 the row of all things
S19=sp(19); RY=.2; Q=[]
def ped(x,h): Q.append((X+x,RY,h/2+.03,.62,.62,h,0)); return h+.06
rw=[(-6.9,.78),(-5.9,.74),(-4.95,.70),(-3.95,.62)]
o=clip("rc",.95,.030,(X-6.9,RY,ped(-6.9,.66))); visible(o,S19); o.rotation_euler=(0,0,.35); keys(o,"rotation_euler",[(41.86,(0,0,.20)),(43.3,(0,0,-.15))])
o=fishpen("rp"); o.location=(X-5.8,RY,ped(-5.8,.62)+.50); o.scale=(1.15,)*3; o.rotation_euler=(0,.25,.35); visible(o,S19)
o=knob("rk"); o.location=(X-4.75,RY,ped(-4.75,.62)+.27); o.scale=(1.8,)*3; o.rotation_euler=(0,0,.5); visible(o,S19)
o=stove("rs"); o.location=(X-3.65,RY,ped(-3.65,.5)); o.scale=(1.25,)*3; o.rotation_euler=(0,0,.45); visible(o,S19)
o=generator("rg"); o.location=(X-2.35,RY,.04); o.scale=(1.35,)*3; o.rotation_euler=(0,0,.5); visible(o,S19)
o=snowmobile("rsn"); o.location=(X-.2,RY+.2,.04); o.rotation_euler=(0,0,.9); visible(o,S19)
o=truck("rt"); o.location=(X+3.2,RY+.3,.03); o.rotation_euler=(0,0,.75); o.scale=(.95,)*3; visible(o,[(41.86,43.36)])
visible(boxes("pdq",Q,["wht"],.02),[(41.86,43.36)])
for n_ in("rc","rp","rk","rs","rg","rsn"): pass
snd("wind_soft",41.9,.6,dur=1.4); snd("bird",42.3,.5); snd("bird",43.0,.4)
# 20 everybody got what he wanted more: in front of the porch
S20=sp(20); DXh=X-1.15
A1=hero("A1"); pos(A1,43.36,X-.62,1.55,.07,PI); neutral(A1,43.36); A2=person("A2","plum","denim","none_"); [ (lambda c:(C.objects.link(c),setattr(c,"parent",A2["head"]),c.animation_data_clear(),setattr(c,"hide_render",False)))(o.copy()) for o in MH]; pos(A2,43.36,X-1.52,1.50,.07,PI-.12); neutral(A2,43.36); A3=person("A3","plaid","jean","hair2"); pos(A3,43.36,X+.14,1.50,.07,PI+.12); neutral(A3,43.36)
for g in(A1,A2,A3): visible(g["root"],S20)
ky=empty("KY",(0,.02,-.42)); parent([lathe("k1",[(.030,-.008),(.050,-.008),(.050,.008),(.030,.008)],"au",(0,0,-.02),n=24,rot=(PI/2,0,0)),cyl("k2",(0,0,-.14),.012,.16,"au",n=12),box("k3",(.025,0,-.20),(.045,.012,.018),"au",.002),box("k4",(.020,0,-.165),(.035,.012,.018),"au",.002)],ky); ky.parent=A1["elR"]; ky.scale=(1.5,)*3; visible(ky,S20)
G4=globe("G4",0,0); G4.scale=(1.25,)*3; G4.location=(X-1.52-.40*math.sin(PI-.12),1.50+.40*math.cos(PI-.12),1.15); visible(G4,S20); T4=ticket("T4"); T4.scale=(1.3,)*3; T4.parent=A3["elL"]; T4.location=(0,.03,-.40); T4.rotation_euler=(PI,0,PI); visible(T4,S20)
arms(A1,[(43.36,(.1,.1,0),.3),(44.7,(.1,.1,0),.3)],[(43.36,(.8,-.1,0),1.0),(43.65,(2.7,-.10,0),.25),(44.0,(2.7,-.22,0),.25),(44.35,(2.7,-.08,0),.25),(44.7,(2.7,-.2,0),.25)]); hold2(A2,[(43.36,(0,.40,1.14)),(44.7,(0,.40,1.14))],.15); arms(A3,[(43.36,(.8,.1,0),1.0),(43.8,(2.7,.10,0),.25),(44.2,(2.7,.22,0),.25),(44.7,(2.7,.1,0),.25)],[(43.36,(.1,-.1,0),.3),(44.7,(.1,-.1,0),.3)])
limb(A2,"head",[(43.36,(-.1,0,0)),(43.9,(-.4,0,0)),(44.4,(-.05,.1,0)),(44.7,(0,.1,0))]); limb(A1,"head",[(43.36,(0,0,0)),(44.0,(.05,.12,0)),(44.7,(.05,-.1,0))]); limb(A3,"head",[(43.36,(0,0,.4)),(43.9,(.1,0,.2)),(44.7,(.05,-.12,0))])
for g,t in((A1,43.55),(A3,43.75)): hop(g,t,44.65,.09,.44,.07)
snd("metal_light",43.68,.9,pitch=1.7); snd("metal_light",44.0,.5,pitch=1.8); snd("paper",43.85,.6); snd("glass_light",44.1,.5); snd("step_stone",43.99,.6); snd("step_stone",44.19,.6); snd("step_stone",44.43,.6)
# 21 the clip is the door sign
DSx,DSy,DSz=X-1.15,4.2-.17,1.92; DS=empty("DS",(DSx,DSy,DSz+.33)); dc=clip("dc",.56,.032,(0,-.03,-.60)); dc.parent=DS; nl=cyl("nl",(DSx,DSy+.02,DSz+.30),.018,.08,"brass",rot=(PI/2,0,0),n=16); visible(nl,sp(20,21)); keys(DS,"rotation_euler",[(43.36,(0,0,0)),(44.75,(0,.22,0)),(45.05,(0,-.16,0)),(45.35,(0,.10,0)),(45.65,(0,-.05,0)),(45.95,(0,0,0))]); visible(DS,sp(20,21))
snd("wood_light",44.8,.5,pitch=1.2); snd("metal_light",45.0,.5,pitch=1.3); snd("metal_light",45.32,.4,pitch=1.35); snd("metal_light",45.62,.3,pitch=1.4)
hd=hand("HD","hood"); hd.scale=(1.35,)*3; hd.rotation_euler=(0,-.15,.35); lk(hd,[(44.75,(DSx+.02,DSy-.10,DSz+.28)),(44.88,(DSx+.02,DSy-.10,DSz+.28)),(45.05,(DSx+.25,DSy-.25,DSz+.25)),(45.4,(DSx+1.3,DSy-.6,DSz+.0))]); visible(hd,[(44.75,45.4)])
# ---------- light ----------
light("SUN","sun",(-5,-7,8),(0,0,0),5.4,(1,.88,.70),YARD+PRA,angle=.05)
def inlight(n,x,s_,e1=150,c1=(1,.86,.66),e2=50,c2=(.65,.80,1),y=-1.9,z=2.9): light("AREA",n+"k",(x-1.7,y,z),(x,.5,.9),e1,c1,s_,shape="DISK",size=1.2); light("AREA",n+"f",(x+1.9,y,z-.9),(x,.5,.9),e2,c2,s_,shape="DISK",size=1.6)
inlight("de",0,DESK,115,z=2.7,y=-1.5); light("AREA","dw",(.42,1.35,1.8),(0,-.2,.8),26,(.85,.93,1),DESK,shape="RECTANGLE",size=1,size_y=1.1)
inlight("sd",SD,DOOR,130,(1,.82,.60),40)
light("SPOT","kb",(K-2.6,-2.2,3.9),(K-.2,.8,1.2),420,(1,.55,.25),CLUB,spot_size=.9,spot_blend=.5,shadow_soft_size=.15); light("SPOT","kr",(K+3.0,5.6,3.7),(K,.8,1.2),620,(.30,.50,1),CLUB,spot_size=.8,spot_blend=.5,shadow_soft_size=.15); light("SPOT","kl",(K-3.0,5.6,3.7),(K,.8,1.2),620,(1,.20,.55),CLUB,spot_size=.8,spot_blend=.5,shadow_soft_size=.15)
light("AREA","kf",(K+.9,3.4,2.4),(K,.4,1.3),95,(1,.86,.70),sp(8)+sp(10),shape="DISK",size=.8); light("AREA","ka",(K-1.2,.6,2.7),(K,4,.6),240,(1,.80,.60),sp(9),shape="DISK",size=1.2); light("AREA","kc",(K,1.8,3.4),(K,5,.4),260,(.60,.45,1),sp(7),shape="RECTANGLE",size=4,size_y=1); light("AREA","kbk",(K+1.2,-2.3,2.6),(K,.9,1.1),75,(1,.62,.40),sp(7),shape="DISK",size=.7); light("AREA","kwl",(K,8,5.5),(K,11.5,1.5),260,(.7,.3,1),CLUB,shape="RECTANGLE",size=8,size_y=1)
inlight("er",E,ROOM,170,(1,.80,.55),55,y=-2.0,z=3.1); inlight("fs",F,FILM,170,(1,.84,.62),70,y=-2.4,z=3.0)
daylight(((0,.40,.9),(8.25,.62,1.05),(17.02,.14,.3),(19.22,.05,.03),(25.46,.22,.5),(33.40,.25,.5),(35.46,.62,1.05)))
LA1=empty("LA1",(-.55,1.3,2.0)); 
# ---------- camera ----------
X=P
shots([
 (0,    (.10,-.68,1.13),(.0,.12,1.00),           (-.02,-.60,1.08),(.0,.12,.985)),
 (3.30, (-.55,-1.55,1.45),(.12,.8,1.05),         (-.25,-1.25,1.35),(.16,.8,1.07)),
 (5.25, (.10,-.95,1.20),(.0,.2,.93),             (.0,-.62,1.12),(.0,.3,.96)),
 (8.25, (YD+.15,-1.95,1.42),(YD,0,1.06),          (YD-.10,-1.70,1.32),(YD,0,1.05)),
 (11.80,(YD-.35,-1.85,1.35),(YD,0,1.02),          (YD+.10,-1.95,1.38),(YD,0,1.02)),
 (13.42,(YD-.6,-4.0,1.35),(YD-.2,0,1.15),         (YD-.1,-7.6,2.1),(YD+.1,0,1.70)),
 (17.02,(SD+.35,-2.9,1.45),(SD,.6,1.25),          (SD+.05,-2.3,1.40),(SD,.8,1.22)),
 (19.22,(K+.55,-2.35,1.75),(K+.0,1.6,1.20),       (K-.25,-2.05,1.62),(K+.0,1.6,1.22)),
 (21.12,(K+.45,2.45,1.50),(K,.5,1.24),            (K+.10,2.0,1.42),(K,.5,1.28)),
 (22.82,(K+.35,.60,1.05),(K,3.4,.42),              (K-.05,.95,.95),(K-.05,3.4,.45)),
 (24.15,(K+.30,2.05,1.36),(K,.6,1.33),            (K+.10,1.75,1.34),(K,.6,1.34)),
 (25.46,(E+.25,.75,1.55),(E+.1,GW,1.52),          (E-.35,-2.0,1.65),(E+.0,GW,1.62)),
 (28.10,(E+.30,.95,1.62),(E+.03,GW,hz_+.20),      (E+.08,1.18,1.58),(E+.02,GW,hz_+.19)),
 (30.0, (E-.35,-2.45,1.30),(E+.04,.2,1.00),       (E+.05,-2.05,1.25),(E+.04,.2,1.02)),
 (33.40,(F+.40,-2.55,1.45),(F,.3,1.20),           (F-.10,-2.25,1.42),(F,.3,1.24)),
 (35.46,(X+89.6,-16.4,1.30),(X+90.05,-12,1.45),     (X+90.0,-15.9,1.40),(X+90.05,-12,1.45)),
 (37.70,(X+.4,-5.9,1.95),(X-.05,.6,1.25),         (X+.1,-5.4,1.80),(X-.05,.6,1.28)),
 (39.05,(X-18,-29,12),(X+.5,6,1.0),                   (X-14.5,-30,14.5),(X+.5,6,.6)),
 (39.96,(X-1.2,-7.0,1.35),(X,.2,2.55),            (X-.5,-6.6,1.25),(X,.2,2.65)),
 (41.86,(X-9.0,-2.5,1.60),(X-3.6,1.45,1.30),     (X-9.5,-2.15,1.58),(X-3.9,1.5,1.25)),
 (43.36,(X-.2,-3.1,1.45),(X-.58,2.2,1.42),        (X-.55,-2.75,1.45),(X-.58,2.2,1.48)),
 (44.75,(X-.70,1.65,1.85),(X-1.12,4.1,1.76),      (X-1.02,2.45,1.90),(X-1.14,4.1,1.90)),
],END)
cut_holds(C_[1:-1])
S.render.resolution_x,S.render.resolution_y=720,1280
finish(END,{"CA":(LA1,(0,0,0))},exposure=.05)
