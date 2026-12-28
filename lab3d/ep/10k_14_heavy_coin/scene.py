"""10k 14 The coin that weighs 43 pounds. Sets: snowy street (x 0, walls y=3, bank house x 7.4 to 12.6), quay (QY), mint (MT), inside the bank (BI), print room (PR), court (CT), prison (PS), the same market today (MD)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
END=48.2; QY,MT,BI,PR,CT,PS,MD=60,90,120,150,180,210,240; WY=3.0
C_=[0,3.72,5.83,8.25,10.55,13.88,15.75,18.45,21.95,24.10,25.50,27.04,27.92,28.75,31.65,34.04,35.42,37.79,39.96,41.46,43.25,45.33,46.75,48.4]
def sp(i,j=None): return [(C_[i],C_[(i if j is None else j)+1])]
STREET=sp(0)+sp(4,6)+sp(9)+sp(12,14); BANK=sp(7,8)+sp(15,18); PRINT=sp(10,11)
# ---------- materials ----------
for n,c in dict(blu=(.30,.46,.56),och=(.80,.44,.13),rdh=(.56,.13,.08),crm=(.80,.68,.46),grn=(.28,.42,.30),pnk=(.74,.42,.32)).items(): bump(m_(n,c,.9),34,.18)
bump(m_("stn",(.46,.45,.45),.9),30,.4,.01); bump(m_("stn2",(.36,.36,.38),.9),30,.4,.01); bump(m_("stn3",(.56,.55,.53),.9),30,.4,.01)
for i,c in enumerate([(.34,.33,.35),(.42,.41,.41),(.29,.29,.32),(.38,.36,.35)]): bump(m_("cob%d"%i,c,.8),40,.4,.006)
bump(m_("cu",(.98,.40,.10),.30,Metallic=.55,Coat_Weight=.4,Emission_Color=(1,.34,.05,1),Emission_Strength=.10),16,.35,.006); m_("cug",(1.0,.62,.16),.25,Metallic=.45,Emission_Color=(1,.55,.08,1),Emission_Strength=.22); bump(m_("cud",(.62,.20,.06),.45,Metallic=.5),20,.4,.006)
m_("silv",(.82,.84,.88),.22,Metallic=.8); m_("shw",(.90,.88,.83),.7); m_("glw",(1,.74,.38),.5,Emission_Color=(1,.62,.24,1),Emission_Strength=2.6); m_("flam",(1,.75,.3),.4,Emission_Color=(1,.55,.12,1),Emission_Strength=14); m_("wax",(.92,.86,.70),.5,Subsurface_Weight=.2)
bump(m_("pap",(.93,.86,.68),.85),50,.1); m_("inkb",(.09,.06,.05),.8); m_("seal",(.72,.05,.03),.4,Coat_Weight=.5); m_("iro",(.05,.052,.06),.5,Metallic=.6)
for n,c in dict(green=(.06,.26,.13),wine=(.40,.05,.07),blue=(.06,.16,.38),ochr=(.62,.36,.06),gry=(.24,.25,.29),brwn=(.24,.12,.06),blck=(.022,.022,.03),apr=(.82,.78,.68),robe=(.05,.045,.06),teal=(.05,.32,.34)).items(): fabric_(n,c)
m_("mouth",(.16,.02,.02),.6); m_("eyew",(.93,.93,.90),.2); m_("app",(.72,.03,.02),.22,Coat_Weight=.7); m_("app2",(.55,.62,.08),.25,Coat_Weight=.6); m_("bread",(.70,.36,.12),.8); m_("wig",(.80,.78,.74),.85)
M["plk"]=wood("plk",(.46,.29,.15),(.30,.17,.08),0); M["plv"]=wood("plv",(.34,.20,.11),(.20,.11,.055),2); M["dkw"]=wood("dkw",(.20,.10,.05),(.11,.05,.025),0); M["dkv"]=wood("dkv",(.22,.11,.055),(.12,.055,.03),2); M["flw"]=wood("flw",(.38,.23,.12),(.25,.14,.07),1)
m_("shut",(.05,.22,.16),.6); m_("shut2",(.40,.07,.05),.6); m_("shut3",(.10,.20,.34),.6); bump(m_("tilr",(.50,.16,.08),.8),20,.4); bump(m_("sea",(.05,.20,.30),.06,Coat_Weight=1.0),5,.5,.05); bump(m_("cloud",(.95,.96,.98),.9,Emission_Color=(.9,.95,1,1),Emission_Strength=.4),2,.2)
for i,c in enumerate([(.50,.17,.10),(.58,.22,.13),(.44,.14,.09)]): bump(m_("bri%d"%i,c,.8),50,.3)
m_("sky_",(.70,.84,1),.6,Emission_Color=(.60,.78,1,1),Emission_Strength=1.5); m_("nsky",(.10,.16,.34),.6,Emission_Color=(.12,.22,.55,1),Emission_Strength=.8)
bump(m_("hillw",(.80,.86,.94),.9),1.5,.6,.2); m_("bl1",(.03,.27,.62),.6); m_("awr",(.78,.07,.05),.7); m_("dash",(1,.58,.10),.4,Emission_Color=(1,.50,.06,1),Emission_Strength=.75)
# ---------- small helpers ----------
def near2(o,L): lk(o,L)
def toss(o,t0,t1,p,v,floor,bounce=.35,spin_=(0,0,0),fric=.6,step=2):
    """thrown thing with bounces, stays on the floor"""
    p=list(p); v=list(v); w=list(spin_); r=[0,0,0]; f=fr(t0); dt=1/FPS/4; o.location=p; o.keyframe_insert("location",frame=1 if t0<.1 else f); o.rotation_euler=r; o.keyframe_insert("rotation_euler",frame=f)
    while f<fr(t1):
        for _ in range(step*4):
            v[2]-=9.81*dt
            for i in range(3): p[i]+=v[i]*dt; r[i]+=w[i]*dt
            if p[2]<floor:
                p[2]=floor
                if v[2]<-.5: v[2]*=-bounce; v[0]*=fric+.2; v[1]*=fric+.2; w=[q*.6 for q in w]
                else: v[2]=0; k=max(0,1-3.0*dt); v[0]*=k; v[1]*=k; w=[q*k for q in w]
        f+=step; o.location=p; o.rotation_euler=r; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o)
def flut(o,t0,t1,a,b,seed,amp=.18,turn=2.2,flat=None):
    """a sheet of paper that sways down from a to b"""
    q=random.Random(seed); n=max(2,int((t1-t0)/.17)); ph=q.uniform(0,6.28); L=[];K=[]; rz=q.uniform(0,6.28); w=q.uniform(3.2,4.6)
    for i in range(n+1):
        u=i/n; t=t0+(t1-t0)*u; k=min(1,(1-u)*4) if flat is not None else 1; s=math.sin(w*(t-t0)+ph)*amp*k; L.append((t,(a[0]+(b[0]-a[0])*u+s*math.cos(rz),a[1]+(b[1]-a[1])*u+s*math.sin(rz),a[2]+(b[2]-a[2])*u+abs(s)*.25))); K.append((t,(.75*math.cos(w*(t-t0)+ph)*k+(.0 if flat is not None else .5),.5*math.sin(w*.8*(t-t0)+ph)*k,(rz+turn*(t-t0) if flat is None else flat+(1-u)*turn))))
    lk(o,L); rk(o,K)
def snowfall(name,x0,x1,y0,y1,n,spans,h=5,sp_=.9,r=.012,seed=1,wind=.2):
    q=random.Random(seed); v=[];f=[]; T=spans[-1][1]-spans[0][0]
    for i in range(n):
        x,y,z=q.uniform(x0-1,x1+1),q.uniform(y0,y1),q.uniform(-.2,h+sp_*T); s=r*q.uniform(.6,1.3); b=len(v); v+=[(x+s,y,z),(x-s,y,z),(x,y+s,z),(x,y-s,z),(x,y,z+s),(x,y,z-s)]; f+=[tuple(b+k for k in t) for t in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    o=mesh_(name,v,f,"flake"); lk(o,[(spans[0][0],(0,0,0)),(spans[-1][1],(wind*T,0,-sp_*T))],"LINEAR"); visible(o,spans); return o
def ink(L,z,m="inkb",h=.0012): return [(x,y,z,w,d,h,m) for x,y,w,d in L]
# ---------- the plate coin: 70 x 30 cm, five round stamps, nothing copied; centre at the origin, face +z ----------
def coinmesh(name="PLT",stamps=True,W=.70,D=.30,T=.022):
    e=empty(name); q=random.Random(3); O=[]
    for (x0,y0),(x1,y1) in zip([(-W/2,-D/2),(W/2,-D/2),(W/2,D/2),(-W/2,D/2)],[(W/2,-D/2),(W/2,D/2),(-W/2,D/2),(-W/2,-D/2)]):
        n=8 if x0!=x1 else 5
        for i in range(n): u=i/n; O.append((x0+(x1-x0)*u+q.uniform(-.004,.004)-(.008*math.copysign(1,x0) if i==0 else 0),y0+(y1-y0)*u+q.uniform(-.004,.004)-(.008*math.copysign(1,y0) if i==0 else 0)))
    P=[plate("pl",[O],T,"cu",(0,0,0),.005)]
    if stamps:
        for x,y in((-W/2+.065,D/2-.062),(W/2-.065,D/2-.062),(-W/2+.065,-D/2+.062),(W/2-.065,-D/2+.062)):
            P+=[cyl("s1",(x,y,T/2+.001),.045,.006,"cug",n=32,bev=.002),cyl("s2",(x,y,T/2+.004),.036,.004,"cud",n=32,bev=0)]+[cyl("s3",(x+.019*math.cos(a),y+.019*math.sin(a),T/2+.007),.0085,.006,"cug",n=14,bev=.001) for a in[k*2*PI/5+.3 for k in range(5)]]+[cyl("s4",(x,y,T/2+.007),.008,.006,"cug",n=14,bev=.001)]
        P+=[cyl("c1",(0,0,T/2+.001),.085,.007,"cug",n=48,bev=.002),cyl("c2",(0,0,T/2+.004),.072,.005,"cud",n=48,bev=0),text3d("ct","10",(0,-.033,T/2+.006),.092,"cug",.003,rot=(0,0,0))]
    parent(P,e); return bake(name,e)
PLT=coinmesh(); BLK=coinmesh("BLK",False)
def coin_(name,loc=(0,0,0),rot=(0,0,0),s=1): o=inst(name,PLT,loc); o.rotation_euler=rot; o.scale=(s,s,s); return o
# ---------- the note: 28 x 20 cm, handwriting, a gold picture of the plate, a red seal ----------
def notemesh(name,hi,seal=True):
    W,D=.28,.20; e=empty(name); q=random.Random(5); n=10 if hi else 4; v=[];f=[]
    for j in range(3):
        for i in range(n+1): x=-W/2+W*i/n; v.append((x,-D/2+D*j/2+(q.uniform(-.002,.002) if hi else 0),.010*math.sin(PI*(x/W+.5))-.004*(j==1)))
    for j in range(2):
        for i in range(n): a=j*(n+1)+i; f.append((a,a+1,a+n+2,a+n+1))
    o=mesh_("n",v,f,"pap"); P=[o]; Z=lambda x:.010*math.sin(PI*(x/W+.5))
    for side in(1,-1) if not hi else (1,):
        L=[]; zz=lambda x,h:(Z(x)-.002+h) if side>0 else (Z(x)-.002-h)
        def q4(x,y,w,d,m,h=.003): L.append((x,y,zz(x if m==0 else 0,h),w,d,.0012,m))
        for r_ in range(4 if hi else 2):
            y=.075-.018*r_ if hi else .070-.03*r_
            x=-.115
            while x<.115:
                w=q.uniform(.014,.034) if hi else .10
                if x+w>.12: break
                q4(x+w/2,y+(q.uniform(-.0015,.0015) if hi else 0),w,.0042 if hi else .008,0); x+=w+(.007 if hi else .02)
        q4(0,-.022,.115,.052,1,.0035)
        for x,y in((-.043,-.008),(.043,-.008),(-.043,-.036),(.043,-.036),(0,-.022)): q4(x,y,.013 if (x,y)!=(0,-.022) else .024,.009 if (x,y)!=(0,-.022) else .020,2,.0045)
        for r_ in range(2 if hi else 1): q4(-.03+.02*r_,-.066-.014*r_,.12,.004 if hi else .007,0)
        P.append(boxes("nk",L,["inkb","cug","cud"],0))
        if hi and not seal: pass
        elif hi: P+=[lathe("se",[(.026,.0),(.027,.004),(.021,.006),(.019,.004),(.01,.005)],"seal",(.095,-.066,Z(.095)),n=20)]
        else: P.append(cyl("se",(.095,-.066,zz(.095,.003)),.024,.003,"seal",n=10,bev=0))
    parent(P,e); return bake(name,e)
NH,NL,NQ=notemesh("NH",True),notemesh("NL",False),notemesh("NQ",True,False)
def note(name,loc=(0,0,0),rot=(0,0,0),s=1,hi=False): o=inst(name,NH if hi else NL,loc); o.rotation_euler=rot; o.scale=(s,s,s); return o
# ---------- people of 1650 ----------
def person(name,coat,legs="brwn",hat="wide",hm="blck",hair="hair",collar=True,skirt=False,apron=None,beard=False,smile=1):
    g=figure(name,coat,legs,head=hair); eyes(g); H=[ball("ns",(0,.114,.085),.020,"skin",(.8,1,1),12)]; B=[]
    def mo(k): v=[];f=[]; tube(v,f,[(x*.036,.1125-.018*x*x,.046+.014*k*(x*x)) for x in[-1+i/5 for i in range(11)]],.0058,8); return mesh_("sm",v,f,"mouth")
    g["smile"]=mo(1); g["frown"]=mo(-1.1); g["open"]=ball("mo",(0,.100,.040),.028,"mouth",(.85,.45,1.2),14); H+=[g["smile"],g["frown"],g["open"]]
    if hat=="wide": H+=[lathe("hw",[(.235,.158),(.238,.166),(.130,.168),(.124,.180),(.112,.265),(.095,.285),(.01,.288)],hm,sy=1.04),lathe("hb",[(.1285,.170),(.1285,.196),(.122,.200)],"ochr" if hm!="ochr" else "brwn",sy=1.04)]
    if hat=="cap": H+=[lathe("hc",[(.116,.120),(.122,.135),(.128,.175),(.100,.235),(.05,.262),(.01,.268)],hm,sy=1.06),lathe("hf",[(.119,.112),(.130,.118),(.130,.145),(.119,.150)],"apr",sy=1.05)]; [setattr(o,"location",(0,-.004,.030)) for o in H[-2:]]
    if hat=="scarf": H+=[ball("sc",(0,-.022,.112),.128,hm,(.98,1.0,1.1),20),lathe("sk",[(.10,-.02),(.135,-.05),(.09,.02)],hm)]
    if collar: B.append(lathe("cl",[(.205,1.385),(.208,1.392),(.085,1.525),(.075,1.525)],"shw",sy=.86))
    if skirt: B.append(lathe("sr",[(.36,.03),(.365,.05),(.30,.45),(.20,.90),(.165,1.00)],legs,sy=.92))
    else: B.append(lathe("ct",[(.285,.50),(.288,.515),(.235,.75),(.186,.98),(.17,1.03)],coat,sy=.90)); B.append(lathe("be",[(.178,.985),(.186,.99),(.184,1.035),(.174,1.04)],"brwn",sy=.86))
    if not skirt: B+=[ball("bt",(0,.150+.022*(k<2)+.0,1.08+k*.075),.011,"brass",seg=8) for k in range(4)]
    if apron: B+=[plate("ap",[[(-.13,.42),(.13,.42),(.12,1.0),(.09,1.28),(-.09,1.28),(-.12,1.0)]],.012,apron,(0,.376,0),.003,rot=(PI/2+.19,0,0))]
    if beard: H+=[ball("mu",(s*.026,.108,.062),.026,hair,(1.25,.5,.5),12) for s in(-1,1)]+[ball("bd",(0,.098,.002),.030,hair,(.8,.6,1.3),12)]
    parent(H,g["head"]); parent(B,g["root"]); mouth(g,smile=[(0,END+1)]); return g
def mouth(g,**k):
    for n in("smile","frown","open"): visible(g[n],k.get(n,[]) or [(-2,-1)])
def show(g,spans,**k):
    visible(g["root"],spans); k=k or dict(smile=spans); mouth(g,**k)
def banker(name):
    g=person(name,"blck","blck",hat=None,hair="hair2",beard=True); H=[]; q=random.Random(2)
    for i in range(34):
        a=PI*(1.02+.96*(i%12)/11); z=.17-.075*(i//12)-.02*(i%2); r=.105+.012*(i//12); H.append(ball("cu",(r*math.cos(a),r*math.sin(a)*1.0-.012,z),.040,"hair2",seg=12))
    H+=[ball("tp",(s*.045,.045,.205),.050,"hair2",(1.2,1,.7),12) for s in(-1,1)]; parent(H,g["head"]); parent([lathe("ch",[(.150,1.20),(.158,1.205),(.158,1.225),(.150,1.23)],"cug",sy=1)] if False else [curve("ch",crom([(-.15,.10,1.38),(-.09,.150,1.24),(0,.165,1.18),(.09,.150,1.24),(.15,.10,1.38)],6),.010,"cug"),cyl("cm",(0,.172,1.165),.030,.010,"cug",rot=(PI/2,0,0),n=20)],g["root"]); return g
def ar(g,k,L,w=0):
    """hand k ("L","R") goes to these places (figure's own space, front +y)"""
    X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def hop(g,t0,t1,h=.10,d=.42,z=None):
    r=g["root"]; x,y,z0=r.location; z0=z if z is not None else z0; L=[]; t=t0
    while t<t1-.02: L+=[(t,(x,y,z0)),(min(t+d/2,t1),(x,y,z0+h))]; t+=d
    lk(r,L+[(t1,(x,y,z0))])
def static(name,arm=True,pose_=None,**k):
    g=person(name,**k)
    for n in("smile","frown","open"):
        if n!=k.get("m","smile"): bpy.data.objects.remove(g[n])
    for s in("L",): g["sh"+s].rotation_euler=(.35,.12,0); g["el"+s].rotation_euler=(.9,0,0)
    if pose_:
        for a,b in pose_.items(): g[a].rotation_euler=b
    A=None
    if arm: a=g["shR"]; a.parent=None; a.rotation_euler=(0,0,0); a.location=(0,0,0); A=bake(name+"A",a)
    return bake(name,g["root"]),A
FOLK=[dict(coat="green",hat="wide",hm="blck"),dict(coat="wine",legs="gry",hat="scarf",hm="apr",skirt=True,collar=False,apron="apr"),dict(coat="blue",hat="cap",hm="wine",hair="hair2"),dict(coat="ochr",legs="blue",hat="wide",hm="brwn",hair="hair2"),dict(coat="teal",legs="wine",hat="scarf",hm="ochr",skirt=True,collar=True),dict(coat="gry",hat="cap",hm="green")]
CR=[static("CR%d"%i,**k) for i,k in enumerate(FOLK)]
def folk(name,i,x,y,rz,spans,paper=True,z=0,s=1):
    """light person: body + arm that turns around the shoulder; returns (body, arm)"""
    b=inst(name,CR[i%6][0],(x,y,z),rz,s); a=inst(name+"A",CR[i%6][1],(.215,0,1.37)); a.parent=b
    if paper: n=note(name+"N",(0,.02,-.60+.0),(PI/2,0,0),1.15); n.parent=a; n.location=(.0,.0,-.70); n.rotation_euler=(PI/2,PI,0)
    visible(b,spans); return b,a
# ---------- houses ----------
def house(x0,x1,h,wall,wins,door=None,sh="shut",steps=4,snow=True,holes=(),lit=(),body=True,y=WY):
    w=x1-x0; c=(x0+x1)/2; sw=w/2/(steps+.55); sz=.46; P=[(x0,0),(x1,0),(x1,h)]; A=[]
    for i in range(1,steps+1): P+=[(x1-i*sw,h+(i-1)*sz),(x1-i*sw,h+i*sz)]; A.append((x1-(i-.5)*sw,h+(i-1)*sz)); A.append((x0+(i-.5)*sw,h+(i-1)*sz))
    for i in range(steps,0,-1): P+=[(x0+i*sw,h+i*sz),(x0+i*sw,h+(i-1)*sz)]
    P.append((x0,h)); plate("ho",[P]+[list(q)[::-1] for q in holes],.4,wall,(0,y+.2,0),.004,rot=(PI/2,0,0))
    if body: box("hb",(c,y+2.4,h/2),(w-.02,4,h-.02),wall,0)
    boxes("led",[(a,y+.17,z+.03,sw+.10,.56,.07,0) for a,z in A]+[(c,y+.17,h+steps*sz+.03,w-2*steps*sw+.12,.56,.07,0)],["stn3"],.01)
    if snow: boxes("sn",[(a,y+.15,z+.12,sw+.06,.52,.14,0) for a,z in A]+[(c,y+.15,h+steps*sz+.14,w-2*steps*sw+.10,.54,.17,0)],["snow"],.055)
    L=[(c,y-.03,.28,w-.02,.14,.56,0),(c,y-.02,h-.02,w-.02,.12,.10,1)]; G=[];SH=[];SN=[]
    for x,z,ww,hh in wins:
        L+=[(x,y-.02,z,ww+.20,.08,hh+.20,1),(x,y-.045,z,ww,.05,hh,2),(x,y-.08,z-hh/2-.12,ww+.30,.20,.07,1)]
        n=3; k=4; L+=[(x-ww/2+ww*i/n,y-.075,z,.028,.03,hh,3) for i in range(n+1)]+[(x,y-.075,z-hh/2+hh*i/k,ww,.03,.028,3) for i in range(k+1)]
        if (x,z) in lit: G.append((x,y-.072,z,ww,.004,hh,0))
        room_=min([abs(x-a[0]) for a in wins if a[1]==z and a[0]!=x]+[9])>1.93
        for s in(-1,1) if room_ else (): X=x+s*(ww/2+.31); SH+=[(X,y-.04,z,.40,.05,hh+.06,0)]+[(X,y-.075,z+b*hh*.32,.36,.03,.07,1) for b in(-1,1)]
        if snow: SN.append((x,y-.09,z-hh/2-.055,ww+.26,.19,.09,0))
    if door is not None:
        x=door; L+=[(x,y-.03,1.15,1.35,.16,2.34,1),(x,y-.30,.08,1.7,.7,.16,0)]; SH+=[(x+(-2+i)*.21,y-.125,1.08,.20,.05,2.0,2) for i in range(5)]+[(x,y-.16,z,1.0,.025,.08,3) for z in(.5,1.65)]; ball("kn",(x+.38,y-.17,1.05),.04,"brass",seg=12)
        if snow: SN.append((x,y-.06,2.36,1.45,.30,.12,0))
    boxes("hw",L,["stn","stn3","glass","shw"],.008); boxes("hs",SH,[sh,"shw" if sh=="x" else sh,"plv","iro"],.008)
    if G: boxes("hg",G,["glw"],0)
    if SN: boxes("hn",SN,["snow"],.04)
def snowbank(name,x0,x1,y,h,d,seed,z=0):
    q=random.Random(seed); n=int((x1-x0)/.16); m=7; v=[];f=[]; a=[q.uniform(0,6.28) for _ in range(4)]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n; k=1+.35*math.sin(1.7*x+a[0])+.25*math.sin(3.9*x+a[1]); e=min(1,i/3,(n-i)/3)
        for j in range(m): u=j/(m-1); v.append((x,y-d*k*(1-u)*e+0*u,z+h*k*math.sin(u*PI/2)**1.3*e-.006))
    for i in range(n):
        for j in range(m-1): b=i*m+j; f.append((b,b+m,b+m+1,b+1))
    return mesh_(name,v,f,"snow")
def cobbles(name,x0,x1,y0,y1,z=0):
    L=[]; q=random.Random(8); dy=.20; j=0; y=y0
    while y<y1:
        x=x0-(.14 if j%2 else 0)
        while x<x1: w=q.uniform(.20,.32); L.append((x+w/2,y+dy/2,z-.06+q.uniform(-.006,.006),w-.022,dy-.022,.12,q.randrange(4))); x+=w
        y+=dy; j+=1
    boxes(name,L,["cob%d"%i for i in range(4)],.022); box(name+"b",((x0+x1)/2,(y0+y1)/2,z-.10),(x1-x0,y1-y0,.12),"snow",0)
def patch(x,y,r,seed,z=0):
    q=random.Random(seed); a0=q.uniform(0,6); L=[(r*(1+.16*math.sin(3*a+a0)+.1*math.sin(5*a+2*a0))*math.cos(a),.62*r*(1+.16*math.sin(3*a+a0)+.1*math.sin(5*a+2*a0))*math.sin(a)) for a in[2*PI*i/36 for i in range(36)]]; plate("pa",[L],.036,"snow",(x,y,z+.006),.016)
def barrel(x,y,s=1,z=0): lathe("br",[(.20*s,0),(.235*s,.12*s),(.255*s,.30*s),(.235*s,.50*s),(.20*s,.62*s),(.185*s,.62*s),(.185*s,.58*s)],"plv",(x,y,z),n=28); [lathe("bh",[(r*s,a*s),(r*s+.006,a*s+.004),(r*s+.006,a*s+.034*s),(r*s,a*s+.04*s)],"iro",(x,y,z),n=28) for r,a in((.226,.08),(.250,.22),(.250,.37),(.226,.51))]
def apple(name,loc,m="app",r=.052): e=empty(name); parent([lathe("a",[(.012,-.040),(.030,-.046),(.048,-.022),(.052,.006),(.046,.032),(.026,.044),(.008,.034)],m,n=20),cyl("s",(0,0,.050),.004,.030,"brwn",n=6,bev=0)],e); return bake(name,e)
APM=[apple("AP0",0),apple("AP1",0,"app2")]
def crate(x,y,z=0,rz=0,n=12,seed=1,m=0):
    e=empty("cr",(x,y,z)); e.rotation_euler[2]=rz; parent([boxes("cb",[(0,s*.17,.05+.11*k,.52,.02,.085,0) for s in(-1,1) for k in range(3)]+[(s*.25,0,.05+.11*k,.02,.34,.085,0) for s in(-1,1) for k in range(3)]+[(sx*.235,sy*.155,.16,.035,.035,.33,0) for sx in(-1,1) for sy in(-1,1)]+[(0,0,.20,.48,.32,.02,0)],["plk"],.006)],e); q=random.Random(seed)
    for i in range(n): o=inst("ca",APM[m],(-.18+.12*(i%4)+q.uniform(-.01,.01),-.11+.11*((i//4)%3),.265+.0*(i%2)),q.random()*6,1.05,q.uniform(-.4,.4)); o.parent=e
    return e
# ========== STREET ==========
cobbles("COB",-6.5,13.5,-3.6,3.0)
house(-7.2,-2.3,5.2,"crm",[(-6.1,1.75,.8,1.15),(-3.3,1.75,.8,1.15),(-6.1,4.1,.8,1.1),(-4.7,4.1,.8,1.1),(-3.3,4.1,.8,1.1)],door=-4.75,sh="shut3")
house(-2.3,3.0,5.8,"blu",[(-1.3,1.85,.95,1.2),(1.55,1.85,.95,1.2),(-1.3,4.4,.9,1.1),(.1,4.4,.9,1.1),(1.55,4.4,.9,1.1)],sh="shut2",steps=5)
house(3.0,7.4,5.0,"rdh",[(3.95,1.8,.8,1.15),(6.4,1.8,.8,1.15),(3.95,4.1,.8,1.1),(5.2,4.1,.8,1.1),(6.4,4.1,.8,1.1)],door=5.2,sh="shut")
BW=(8.75,1.80,1.30,1.35); BD=11.0
house(7.4,12.6,5.6,"och",[(8.85,4.5,.9,1.15),(11.1,4.5,.9,1.15)],door=BD,sh="shut",steps=5,holes=[[(BW[0]-BW[2]/2,BW[1]-BW[3]/2),(BW[0]+BW[2]/2,BW[1]-BW[3]/2),(BW[0]+BW[2]/2,BW[1]+BW[3]/2),(BW[0]-BW[2]/2,BW[1]+BW[3]/2)]],body=False)
house(12.6,17.4,5.2,"pnk",[(13.7,1.8,.8,1.15),(16.2,1.8,.8,1.15),(13.7,4.2,.8,1.1),(16.2,4.2,.8,1.1)],door=15,sh="shut3")
# the bank's open window: frame, room behind, shutters open
x,z,ww,hh=BW; boxes("bwf",[(x,WY-.03,z+s*(hh/2+.06),ww+.36,.16,.12,0) for s in(-1,1)]+[(x+s*(ww/2+.06),WY-.03,z,.12,.14,hh-.004,0) for s in(-1,1)]+[(x,WY-.10,z-hh/2-.12,ww+.46,.30,.08,0)],["stn3"],.01)
boxes("bws",[(x+s*(ww/2+.36),WY-.05,z,.46,.05,hh+.1,0) for s in(-1,1)]+[(x+s*(ww/2+.36),WY-.085,z+b*.42,.42,.03,.08,0) for s in(-1,1) for b in(-1,1)],["shut"],.01)
boxes("bwr",[(x,WY+1.7,z,2.4,.1,2.4,0),(x-1.1,WY+1.0,z,.1,1.4,2.4,0),(x+1.1,WY+1.0,z,.1,1.4,2.4,0),(x,WY+1.0,z+1.1,2.4,1.5,.1,0),(x,WY+1.0,z-.75,2.4,1.5,.1,1)]+[(x-.6+i*.17,WY+1.55,z+.32,.11,.2,.34+.05*(i%3),2+i%3) for i in range(8)]+[(x,WY+1.55,z+.12,1.6,.24,.05,1)],["pnk","dkw","shut2","shut3","shut"],.006)
light("POINT","bwl",(x+.5,WY+.75,z+.55),(0,0,0),34,(1,.66,.30),STREET,shadow_soft_size=.1)
boxes("bsn",[(x,WY-.12,z-hh/2-.05,ww+.40,.24,.07,0)],["snow"],.03)
# the bank's sign: a wooden board with the gold plate, on an iron arm
SGN=empty("SGN",(9.95,WY-.62,2.95)); parent([box("sb",(0,0,-.32),(.62,.05,.46),"dkw",.015),plate("sp",[[(-.21,-.10),(.21,-.10),(.21,.10),(-.21,.10)]],.02,"cug",(0,-.035,-.32),.004,rot=(PI/2,0,0))]+[cyl("sd",(a,-.05,-.32+b),.030 if a else .045,.012,"cud",rot=(PI/2,0,0),n=20,bev=.002) for a,b in((-.15,.055),(.15,.055),(-.15,-.055),(.15,-.055),(0,0))]+[cyl("sc",(s*.22,0,-.05),.010,.10,"iro",n=8) for s in(-1,1)],SGN); boxes("sar",[(9.95,WY-.62,2.97,.62,.035,.035,0),(9.95,WY-.30,2.97,.035,.66,.035,0)],["iro"],.006)
rk(SGN,[(15.75,(0,0,0)),(16.5,(.05,0,0)),(17.3,(-.05,0,0)),(18.4,(.03,0,0)),(27.92,(0,0,0)),(28.1,(.28,0,0)),(28.4,(-.18,0,0)),(28.7,(.1,0,0)),(31.65,(.05,0,0)),(32.6,(-.05,0,0)),(33.2,(.12,0,0)),(33.6,(-.1,0,0)),(33.98,(.08,0,0))])
for i,(a,b,s) in enumerate(((-7,-2.4,.30),(-2.2,2.9,.26),(3.2,4.5,.34),(5.9,8.0,.30),(8.0,10.2,.22),(11.8,13.5,.36))): snowbank("SB%d"%i,a,b,WY-.08,s,.55,i)
for i,(a,b,r) in enumerate(((-1.6,-.6,.55),(1.5,-1.0,.6),(2.6,.9,.5),(-3.5,-.8,.6),(-5.3,.6,.6),(5.8,-.9,.65),(4.0,.9,.45),(7.4,.2,.6),(9.6,-.8,.7),(11.6,.4,.55),(12.6,-1.2,.6),(.2,-2.4,.7),(8.3,-2.6,.6),(5.0,-2.6,.5))): patch(a,b,r,i)
barrel(2.45,2.35); barrel(-2.55,2.3,1.1); barrel(7.3,2.35,1.1); barrel(12.0,2.3)
box("far",(22,3,3.2),(.4,16,6.4),"grn",0); box("fas",(21.7,3,6.5),(1.2,16.4,.3),"snow",.1); boxes("fw",[(21.76,y,z,.05,.8,1.1,0) for y in(-3,-1,1,2.4) for z in(1.8,4.4)]+[(21.74,y+s*.62,z,.05,.38,1.1,1) for y in(-3,-1,1,2.4) for z in(1.8,4.4) for s in(-1,1)],["glass","shut2"],.01)
# ---------- 0 the hook: the coin breaks the table ----------
S0=sp(0); TX,TY,TH_=0,.55,.72; HIT_=.70
PL=empty("PL",(TX,TY,1.2)); plm=coin_("plm"); plm.parent=PL
lk(PL,[(0,(TX,TY,1.17)),(.14,(TX,TY,1.21)),(.30,(TX,TY,1.18)),(.40,(TX,TY,1.17))]); keys(PL,"location",[(.40,(TX,TY,1.17)),(HIT_,(TX,TY,TH_+.03))],"QUAD"); 
for fc in fcurves(PL):
    for k in fc.keyframe_points:
        if abs(k.co.x-(1+.40*24))<.6: k.interpolation="QUAD"; k.easing="EASE_IN"
        elif k.co.x<9: k.interpolation="SINE"
keys(PL,"location",[(HIT_+.24,(TX,TY-.02,.37)),(HIT_+.36,(TX,TY-.02,.44)),(HIT_+.48,(TX,TY-.02,.375)),(3.66,(TX,TY-.02,.375))],"SINE")
rk(PL,[(0,(1.10,.05,0)),(.14,(1.05,-.04,0)),(.30,(1.12,.05,0)),(.40,(1.08,0,0)),(HIT_,(.50,.02,0)),(HIT_+.24,(1.0,.13,.03)),(HIT_+.36,(.92,-.05,.03)),(HIT_+.50,(1.02,.05,.03)),(HIT_+.62,(1.0,.03,.03)),(3.66,(1.0,.03,.03))]); visible(PL,S0)
HALF=[]
for s in(-1,1):
    e=empty("TB%d"%s,(TX+s*.60,TY,TH_)); q=random.Random(s+3); T=[]
    for j in range(4): l=.60+s*(.035,-.04,.05,-.03)[j]; T.append((-s*l/2+s*.05,-.27+j*.18,0,l+.10,.172,.042,0))
    T+=[(0,0,-.05,.07,.70,.07,0),(-s*.30,0,-.035,.07,.62,.035,0)]
    top=boxes("tt",T,["plk"],.006); top.parent=e; HALF.append(e)
    for y in(-.27,.27):
        l=empty("lg",(0,y,-.02)); lg=box("l",(0,0,-.35),(.065,.065,.70),"plk",.008); lg.parent=l; l.parent=e; rk(l,[(0,(0,0,0)),(HIT_,(0,0,0)),(HIT_+.24,(0,s*.86-s*.20,0)),(HIT_+.36,(0,s*.72-s*.20,0)),(HIT_+.48,(0,s*.84-s*.20,0)),(3.66,(0,s*.84-s*.20,0))])
    rk(e,[(0,(0,0,0)),(HIT_,(0,0,0)),(HIT_+.24,(0,-s*.86,0)),(HIT_+.36,(0,-s*.74,0)),(HIT_+.48,(0,-s*.84,0)),(3.66,(0,-s*.84,0))])
    p=(TX+s*.60,TY,TH_); d=(TX+s*.62,TY,.70); lk(e,[(0,p),(HIT_,p),(HIT_+.24,d),(3.66,d)]); visible(e,S0)
q=random.Random(12); AP=[]
for i in range(15):   # the apples that lie on the table
    s=-1 if i%2 else 1; x=TX+s*q.uniform(.37,.60); y=TY+q.uniform(-.22,.24); o=inst("ap",APM[0],(x,y,TH_+.07),q.random()*6); visible(o,S0); lk(o,[(0,(x,y,TH_+.07))]); toss(o,HIT_,3.6,(x,y,TH_+.07),(s*q.uniform(-.1,.9),q.uniform(-1.3,.3),q.uniform(1.6,3.1)),.05,.38,(q.uniform(-9,9),q.uniform(-9,9),0)); AP.append(o)
for i in range(16):   # splinters
    s=q.choice([-1,1]); o=box("spl",(0,0,0),(q.uniform(.05,.14),.014,.010),"plk",.002); o.location=(TX,TY,TH_-.02); toss(o,HIT_,3.0,(TX+q.uniform(-.05,.05),TY+q.uniform(-.3,.2),TH_),(s*q.uniform(.3,1.6),q.uniform(-1.4,.2),q.uniform(1.0,2.9)),.012,.25,(q.uniform(-15,15),q.uniform(-15,15),q.uniform(-9,9))); visible(o,[(HIT_,C_[1])])
# one apple comes down last, on the coin; your hand takes it
LAP=inst("LAP",APM[0],(0,0,0)); lk(LAP,[(HIT_+.02,(TX+.12,TY,TH_+.08))]); 
P0,P1=Vector((TX+.12,TY,TH_+.08)),Vector((TX+.02,TY-.02,.475))
for i in range(0,25): u=i/24; T_=1.02; p=P0.lerp(P1,u); vz=(P1.z-P0.z+4.905*T_*T_)/T_; tt=u*T_; LAP.location=(p.x,p.y,P0.z+vz*tt-4.905*tt*tt); LAP.rotation_euler=(u*7,u*3,0); [LAP.keyframe_insert(k,frame=fr(HIT_)+i) for k in("location","rotation_euler")]
lin(LAP); tb=HIT_+1.02; keys(LAP,"location",[(tb+.08,(P1.x,P1.y,P1.z+.07)),(tb+.18,tuple(P1)),(2.72,tuple(P1)),(3.05,(P1.x+.12,P1.y-.30,P1.z+.30)),(3.5,(P1.x+.40,P1.y-1.1,P1.z+.45))]); rk(LAP,[(tb+.18,(0,0,0)),(3.5,(.4,0,0))]); visible(LAP,S0)
def povhand(name,s,sleeve):
    h=hand(name,sleeve,1.3); h.scale=(s*1.25,1.25,1.25); return h
HA=[]
for s in(-1,1):
    h=povhand("H%d"%s,s,"brwn"); rz=-s*1.0; G=Vector((TX+s*.34,TY-.05,1.19)); lk(h,[(0,G+Vector((0,0,-.02))),(.14,G+Vector((0,0,.03))),(.30,G+Vector((0,0,.0))),(.40,G),(.52,G+Vector((s*.10,-.03,.06))),(.75,G+Vector((s*.18,-.15,.05))),(1.35,G+Vector((s*.5,-1.0,-.25)))]); rk(h,[(0,(0,s*.35,rz)),(1.35,(0,s*.35,rz))]); visible(h,[(0,1.35)]); HA.append(h)
HP=povhand("HP",1,"brwn"); a=Vector(P1)+Vector((0,-.01,.045)); lk(HP,[(2.05,a+Vector((.75,-1.3,.15))),(2.60,a),(2.72,a),(3.05,a+Vector((.12,-.30,.30))),(3.5,a+Vector((.40,-1.1,.45)))]); rk(HP,[(2.05,(0,-.25,-1.05)),(3.5,(0,-.25,-1.05))]); visible(HP,[(2.05,3.6)])
SE=person("SE","ochr","brwn",hat="cap",hm="shut" if False else "green",apron="apr",collar=False,beard=True); show(SE,S0+sp(4),smile=[(0,.72)]+sp(4),open=[(.72,3.72)]); pos(SE,0,TX,TY+1.0,.20,PI); lk(SE["root"],[(0,(TX,TY+1.0,.20)),(HIT_,(TX,TY+1.0,.20)),(HIT_+.14,(TX,TY+1.06,.33)),(HIT_+.30,(TX,TY+1.12,.20)),(3.66,(TX,TY+1.12,.20))]); visible(boxes("pal",[(TX-.36+.18*i,TY+1.08,.185,.17,.62,.03,0) for i in range(5)]+[(TX+x,TY+1.08,.085,.07,.60,.17,0) for x in(-.38,0,.38)],["plk"],.006),S0)
arm_=lambda t,x,y,z:(t,(x,y,z))
ar(SE,"L",[(0,(-.14,.30,1.05)),(.6,(-.14,.30,1.05)),(.86,(-.36,.22,1.62)),(1.5,(-.33,.24,1.58)),(2.1,(-.10,.20,1.50)),(3.66,(-.10,.20,1.50))]); ar(SE,"R",[(0,(.14,.30,1.05)),(.6,(.14,.30,1.05)),(.86,(.36,.22,1.62)),(1.5,(.33,.24,1.58)),(2.1,(.10,.20,1.50)),(3.66,(.10,.20,1.50))])
limb(SE,"head",[(0,(-.15,0,0)),(.6,(-.25,0,0)),(.9,(-.05,0,0)),(1.3,(-.42,0,0)),(2.0,(-.45,.08,0)),(2.7,(-.42,-.06,.1)),(3.3,(-.12,0,.12)),(3.66,(-.12,0,.12))])
[visible(o,S0) for o in(crate(-1.02,1.35,0,.12,seed=1),crate(-1.02,1.35,.335,.05,seed=4),crate(1.02,1.32,0,-.15,seed=2,m=1))]
snd("cloth",.05,.5); snd("breath",.12,.5,pitch=.8); snd("wood_heavy",HIT_,1.6,pitch=.7); snd("plank",HIT_+.04,1.3); snd("metal_plate_heavy",HIT_+.24,1.1,pitch=.7); snd("twig",HIT_+.12,.9,pitch=.7); snd("thud_soft",1.28,.5); snd("thud_soft",1.45,.4,pitch=1.2); snd("metal_plate",tb,.5,pitch=1.5); snd("thud_soft",1.95,.3); snd("cloth",2.3,.4); snd("cloth",2.95,.4)
def arw(g,k,L,x,y,rz,z=0):
    """hand k goes to these places of the world while the figure stands at x,y,z turned by rz"""
    c,s=math.cos(-rz),math.sin(-rz); ar(g,k,[(t,((p[0]-x)*c-(p[1]-y)*s,(p[0]-x)*s+(p[1]-y)*c,p[2]-z)) for t,p in L])
# ========== 1 + 2 THE QUAY ==========
SQ=sp(1,2)
paving("QP",QY-9,QY+9,-4.4,14,.62,.60,["stn","stn2","stn3"],.10); boxes("QE",[(QY-9+i*1.2,4.12,-.12,1.18,.42,.36,0) for i in range(16)],["stn3"],.03); box("QW",(QY,4.2,-1),(20,.3,1.7),"stn2",0)
box("QS",(QY,40,-.75),(130,72,.1),"sea",0)
for i,(a,b,r) in enumerate(((-3.5,-1.2,.7),(1.2,-1.6,.8),(3.0,2.6,.8),(-1.0,2.9,.6),(-5.5,1.5,.8),(5.2,.2,.7))): patch(QY+a,b,r,40+i)
def ingots(name,x,y,nx,ny,nz,seed,rz=0,z=0):
    q=random.Random(seed); L=[]
    for k in range(nz):
        for i in range(nx-k):
            for j in range(ny-k): L.append(((i-(nx-k-1)/2)*.40+q.uniform(-.02,.02),(j-(ny-k-1)/2)*.235+q.uniform(-.012,.012),.068+k*.128,.37,.20,.125,q.choice([0,0,0,1])))
    o=boxes(name,L,["cu","cud"],.022); o.location=(x,y,z); o.rotation_euler[2]=rz; return o
for i,(x,y,nx,ny,nz,rz) in enumerate(((-2.6,1.3,7,8,7,.1),(.4,2.6,6,6,5,-.15),(2.9,1.0,7,8,7,-.1),(5.6,2.6,7,7,6,.2),(-5.6,2.2,7,7,6,0),(.0,-1.75,3,3,2,.4))): visible(ingots("IG%d"%i,QY+x,y,nx,ny,nz,i,rz),SQ)
def ship(name,x,y,L=13,W=3.8):
    e=empty(name,(x,y,-.75)); v=[];f=[]; n=22; m=9
    for i in range(n+1):
        u=i/n; X=(u-.5)*L; w=W/2*max(.02,math.sin(PI*min(1,.10+u*.98))**.55); zt=1.9+1.5*(2*u-1)**2; zk=-.6
        for j in range(-m,m+1): a=abs(j)/m*PI/2; v.append((X,math.copysign(1,j)*w*math.sin(a)**.7 if j else 0,zk+(zt-zk)*(1-math.cos(a))))
    k=2*m+1
    for i in range(n):
        for j in range(k-1): b=i*k+j; f.append((b,b+1,b+k+1,b+k))
    P=[mesh_("hu",v,f,"plv")]
    for h,r in((1.0,.05),(1.5,.06)):
        Q=[]
        for i in range(n+1): u=i/n; w=W/2*max(.02,math.sin(PI*min(1,.10+u*.98))**.55); zt=1.9+1.5*(2*u-1)**2; Q.append(((u-.5)*L,-w-.02,h*(.55+.45*(zt/1.9))))
        P.append(curve("st",Q,r,"cug" if h>1.2 else "dkw"))
    P+=[box("dk",(0,0,1.75),(L*.86,W*.72,.08),"plv",0)]
    for X,h in((-3.6,7.4),(.2,9.2),(3.7,7.6)):
        P.append(cyl("ma",(X,0,1.5+h/2),.13,h,"dkw",.07,n=16))
        for z,wy in((.52,3.6),(.80,2.7)):
            zz=1.5+h*z; P+=[cyl("ya",(X,-.12,zz),.05,wy,"dkw",rot=(0,PI/2,0),n=10),cyl("sf",(X,-.16,zz-.10),.15,wy*.86,"shw",rot=(0,PI/2,0),n=14,bev=.05),cyl("sn",(X,-.14,zz+.04),.07,wy*.84,"snow",rot=(0,PI/2,0),n=10,bev=.02)]
        for s in(-1,1): P.append(curve("rg",[(X+s*1.5,-W*.42,2.0),(X,0,1.5+h*.9)],.014,"iro"))
    P.append(curve("bs",[(L/2-.4,0,3.0),(L/2+2.2,0,4.3)],.08,"dkw")); P.append(box("sr",(-L/2+1.4,0,2.75),(2.4,W*.6,.10),"snow",.04))
    P+=[box("wd",(-L/2+.75+i*.7,-W/2*.80,2.05),(.34,.12,.32),"glw",.02) for i in range(2)]
    parent(P,e); keys(e,"rotation_euler",[(3.6,(.0,0,0)),(5.0,(.03,0,.0)),(6.6,(-.02,0,0)),(8.3,(.02,0,0))]); return e
visible(ship("SHP",QY+2.2,8.6),SQ)
L=[];SNL=[]; q=random.Random(4)
for i in range(24):   # the town on the other side of the water
    x=QY-22+i*1.9; w=1.8; h=q.uniform(2.6,4.6); y=38+q.uniform(-1,1); L.append((x,y,h/2-.7,w,2,h,i%5)); SNL.append((x,y-.1,h-.62,w+.1,2.1,.22,0))
    for z in(.6,1.7,2.8):
        if z<h-.9: L+=[(x+s*.42,y-1.02,z,.34,.05,.55,5) for s in(-1,1)]
visible(boxes("tow",L,["och","rdh","crm","blu","pnk","glass"],.02),SQ); visible(boxes("tos",SNL,["snow"],.08),SQ)
visible(lathe("tur",[(1.0,0),(1.0,5.5),(1.25,5.6),(.75,7.0),(.35,8.2),(.06,11.5)],"shut3",(QY-3.5,41,-.7),n=8),SQ); visible(lathe("hil",[(34,0),(26,2.4),(15,4.2),(5,5.0),(.1,5.2)],"hillw",(QY+8,72,-1),n=60),SQ)
snowfall("SFQ",QY-4,QY+4,-2.6,4,420,SQ,r=.016,seed=3)
W1=person("W1","blue","gry",hat="cap",hm="wine",collar=False); W2=person("W2","ochr","brwn",hat="cap",hm="green",collar=False); show(W1,sp(1)); show(W2,sp(1))
ing=lambda n,g:(lambda o:(setattr(o,"parent",g["root"]),visible(o,sp(1))))(boxes(n,[(0,.33,1.06,.40,.20,.125,0),(0,.33,1.19,.38,.19,.12,1)],["cu","cud"],.022))
walk(W1,3.6,5.9,(QY-1.7,-.75),(QY+1.0,-.55),arms=False,step="step_stone",vol=.5,seen=sp(1)[0]); walk(W2,3.6,5.9,(QY+2.4,.0),(QY+.2,-.10),arms=False); ing("i1",W1); ing("i2",W2)
for g in(W1,W2): ar(g,"L",[(3.6,(-.20,.32,1.02)),(5.9,(-.20,.32,1.02))]); ar(g,"R",[(3.6,(.20,.32,1.02)),(5.9,(.20,.32,1.02))])
# 2 more than it can sell: the heap grows, nobody buys
HX_,HY_=QY-2.6,1.3; q=random.Random(9); n_=0
for i in range(30):
    k=i//10; a=q.uniform(0,6.28); d=q.uniform(0,.62-.16*k); x,y=HX_+d*math.cos(a)*1.2,HY_+d*math.sin(a)*.9-.12; z=.068+.128*(6.6+k*.9)-d*.55; t=5.75+i*.072; o=box("fi",(x,y,z),(.37,.20,.125),"cu" if i%4 else "cud",.022); rz=q.uniform(-.8,.8); lk(o,[(5.7,(x,y,z+3.2)),(t,(x,y,z+3.2)),(t+.38,(x,y,z)),(t+.44,(x,y,z+.035)),(t+.50,(x,y,z))],"LINEAR"); rk(o,[(t,(q.uniform(-2,2),q.uniform(-2,2),0)),(t+.38,(q.uniform(-.12,.12),q.uniform(-.12,.12),rz))],"LINEAR"); visible(o,[(5.83,C_[3])])
    if i%3==0: snd("metal" if i%2 else "metal_heavy",t+.38,.55+.2*(i%2),pitch=.9+.1*(i%4))
MER=person("MER","wine","gry",hat="wide",hm="blck",hair="hair2",beard=True); show(MER,sp(2),smile=[(5.83,6.9)],frown=[(6.9,8.25)]); pos(MER,5.83,QY-1.75,-.62,0,PI+.12)
ar(MER,"L",[(5.83,(-.17,.36,1.15)),(6.5,(-.17,.42,1.22)),(7.0,(-.42,.24,1.12)),(7.25,(-.46,.24,1.24)),(7.6,(-.42,.24,1.12)),(8.18,(-.42,.24,1.14))]); ar(MER,"R",[(5.83,(.17,.36,1.15)),(6.5,(.17,.42,1.22)),(7.0,(.42,.24,1.12)),(7.25,(.46,.24,1.24)),(7.6,(.42,.24,1.12)),(8.18,(.42,.24,1.14))])
limb(MER,"head",[(5.83,(0,0,.3)),(6.4,(0,0,.5)),(6.9,(0,0,-.4)),(7.25,(-.1,.14,0)),(8.18,(-.1,-.10,0))]); mi=box("mi",(0,.40,1.24),(.36,.19,.12),"cu",.022); mi.parent=MER["root"]; visible(mi,sp(2)); lk(mi,[(5.83,(0,.36,1.22)),(6.5,(0,.42,1.29)),(6.85,(0,.40,1.22)),(7.15,(0,.40,.065)),(8.18,(0,.40,.065))]); snd("metal",7.12,.9,pitch=.8); snd("cloth",7.0,.4)
B1=person("B1","teal","wine",hat="scarf",hm="ochr",skirt=True); show(B1,sp(2),frown=sp(2)); walk(B1,5.7,8.3,(QY-.2,.35),(QY-3.4,.25-1.4),step="step_stone",vol=.4,seen=sp(2)[0]) if False else walk(B1,5.7,8.3,(QY-.9,.55),(QY+1.6,.3),step="step_stone",vol=.35,seen=sp(2)[0]); limb(B1,"head",[(5.7,(0,0,.5)),(6.3,(0,0,.9)),(6.6,(0,0,.4)),(6.9,(0,0,.9)),(7.3,(0,0,.1)),(8.2,(0,0,0))])
# ========== 3 THE MINT ==========
SM=sp(3); boxes("mf",[(MT-2.4+i*.42,.6,-.03,.41,5,.06,0) for i in range(12)],["plv"],.006)
L=[]; q=random.Random(6)
for r in range(24):
    for c in range(16):
        x=MT-2.7+c*.36+(.18 if r%2 else 0); z=.07+r*.145
        if abs(x-(MT-1.05))<.55 and z<1.45: continue
        L.append((x,2.35+q.uniform(-.012,.012),z,.345,.2,.13,q.randrange(3)))
boxes("mw",L,["bri0","bri1","bri2"],.012); box("mwb",(MT,2.55,1.7),(6,.2,3.6),"stn2",0)
boxes("fur",[(MT-1.05,2.15,.35,1.5,.9,.10,0),(MT-1.72,2.1,.75,.18,.8,1.5,0),(MT-.38,2.1,.75,.18,.8,1.5,0),(MT-1.05,2.1,1.55,1.6,.9,.18,0),(MT-1.05,2.2,2.6,1.0,.7,2.0,0)],["stn"],.03)
fl=[lathe("fl",[(.10*s,0),(.13*s,.08*s),(.07*s,.24*s),(.01,.40*s)],"flam",(MT-1.35+i*.15,2.05,.40),n=10) for i,s in enumerate((.8,1.2,1.5,1.1,.7))]
for i,o in enumerate(fl): keys(o,"scale",[(8.2+.13*k,(1,1,1+.35*math.sin(k*2.1+i*1.7))) for k in range(20)]); visible(o,SM)
AX,AY=MT+.18,.42; cyl("stu",(AX,AY,.34),.40,.68,"plv",.36); [lathe("sth",[(.385-.03*z,z),(.40-.03*z,z+.01),(.395-.03*z,z+.06),(.38-.03*z,z+.07)],"iro",(AX,AY,0)) for z in(.10,.50)]; box("anv",(AX,AY,.72),(.86,.44,.09),"iro",.02)
boxes("mfr",[(AX+s*.60,AY+.36,1.45,.15,.18,2.9,0) for s in(-1,1)]+[(AX,AY+.20,2.85,1.5,.60,.18,0),(AX,AY+.36,.06,1.6,.4,.12,0)],["dkv"],.02)
HM=empty("HM",(AX,AY,1.75)); parent([box("h1",(0,0,.17),(.80,.34,.30),"iro",.03),box("h2",(0,.22,.36),(1.04,.44,.12),"dkw",.02),cyl("h3",(0,0,.62),.030,.5,"iro",n=14)],HM); K1,K2=9.22,9.96; ZD=.79; lk(HM,[(8.25,(AX,AY,1.25)),(8.95,(AX,AY,1.72)),(K1-.14,(AX,AY,1.72)),(K1,(AX,AY,ZD)),(K1+.05,(AX,AY,ZD+.05)),(K1+.10,(AX,AY,ZD)),(K1+.42,(AX,AY,1.72)),(K2-.13,(AX,AY,1.72)),(K2,(AX,AY,ZD)),(K2+.05,(AX,AY,ZD+.04)),(K2+.10,(AX,AY,ZD)),(K2+.36,(AX,AY,1.6)),(10.49,(AX,AY,1.66))]); visible(HM,SM)
def piece(n,ti,tk,to):
    a=inst(n+"a",BLK,(0,0,0)); b=inst(n+"b",PLT,(0,0,0)); z=.778
    lk(a,[(ti,(AX-1.1,AY-.05,z)),(ti+.26,(AX,AY-.05,z))] if ti>8.3 else [(8.25,(AX,AY-.05,z))]); visible(a,[(max(ti,8.25),tk)]); lk(b,[(tk,(AX,AY-.05,z)),(to,(AX,AY-.05,z)),(to+.26,(AX+1.15,AY-.10,z))]); visible(b,[(tk,C_[4])]); rk(b,[(tk,(0,0,0)),(to,(0,0,0)),(to+.26,(0,.25,-.2))])
piece("p1",8.0,K1,K1+.30); piece("p2",K1+.33,K2,11)
for t in(K1,K2):
    for i in range(14): q=random.Random(i+int(t*10)); a=q.uniform(0,6.28); o=ball("spk",(0,0,0),.009,"flam",seg=6); toss(o,t,t+.5,(AX+.36*math.cos(a),AY+.16*math.sin(a),.81),(1.7*math.cos(a),1.5*math.sin(a)-.4,q.uniform(.6,1.9)),0,.2,step=1); visible(o,[(t,min(t+.40,C_[4]))])
    snd("metal_heavy",t,1.5,pitch=.7); snd("clang",t+.01,.7)
snd("chain",8.45,.4,dur=.4) if False else snd("creak",8.6,.35,pitch=.8); snd("metal_plate",K1+.42,.6); snd("metal_plate",K1+.56,.4)
SM1=person("SM1","ochr","brwn",hat="cap",hm="wine",collar=False); show(SM1,SM); pos(SM1,8.25,MT-.95,.60,0,-PI/2-.12); 
arw(SM1,"R",[(8.25,(MT-.52,.35,1.1)),(K1+.28,(MT-.58,.30,1.05)),(K1+.33,(MT-.62,.35,.95)),(K1+.60,(MT-.48,.35,.92)),(K1+.72,(MT-.56,.30,1.1)),(10.49,(MT-.56,.30,1.1))],MT-.95,.60,-PI/2-.12); arw(SM1,"L",[(8.25,(MT-.55,.80,1.2)),(8.95,(MT-.55,.80,1.7)),(K1-.1,(MT-.55,.80,1.7)),(K1,(MT-.55,.80,1.15)),(K1+.4,(MT-.55,.80,1.7)),(K2-.1,(MT-.55,.80,1.7)),(K2,(MT-.55,.80,1.15)),(10.49,(MT-.55,.80,1.6))],MT-.95,.60,-PI/2-.12)
rp=curve("rp",[(MT-.55,.80,1.0),(MT-.55,.80,2.8)],.014,"apr"); limb(SM1,"head",[(8.25,(-.1,0,0)),(K1-.1,(.05,0,0)),(K1,(-.25,0,0)),(9.6,(-.15,0,-.2)),(K2-.1,(.05,0,0)),(K2,(-.25,0,0)),(10.49,(-.2,0,-.35))])
for i in range(9): o=coin_("ms",(MT+1.42+.012*(i%3),.95,.55+.024*i),(0,0,.1*(i%3)-.1)); visible(o,SM)
box("mt2",(MT+1.42,.95,.27),(.8,.5,.52),"plk",.02)
# ========== 4 IT HAS TO BE ENORMOUS ==========
S4=sp(4); GX,GY,GZ=-5.62,1.25,.80
visible(boxes("t2",[(GX-.10,GY-.24+j*.162,GZ-.022,1.12,.155,.044,0) for j in range(4)]+[(GX-.10+sx*.47,GY+sy*.22,.38,.07,.07,.76,0) for sx in(-1,1) for sy in(-1,1)]+[(GX-.10,GY-.26,.68,.95,.03,.12,0)],["plk"],.008),S4)
GP=coin_("GP"); STEP=[(10.55,.12),(11.18,.12),(11.32,.27),(11.80,.27),(11.96,.50),(12.36,.50),(12.52,.74),(12.70,.74),(12.92,1.0),(13.82,1.0)]; X0=GX-.33
def gp(s): return (X0+.35*s,GY,GZ+.15*s*math.sin(1.32)+.004)
lk(GP,[(t,gp(s)) for t,s in STEP]); L=[]
for i,(t,s) in enumerate(STEP): L.append((t,s*(1.0)))
sk(GP,L); rk(GP,[(10.55,(1.32,0,0)),(12.92,(1.32,0,0)),(13.0,(1.28,.0,0)),(13.1,(1.32,0,0)),(13.8,(1.32,0,0))]); visible(GP,S4)
SV=empty("SV",(GX-.42,GY-.02,GZ+.042)); parent([cyl("s1",(0,0,0),.042,.008,"silv",rot=(PI/2,0,0),bev=.002),lathe("s2",[(.036,.004),(.041,.007),(.036,.007)],"silv",rot=(PI/2,0,0)),text3d("s3","1",(0,-.0045,-.021),.055,"silv",.002)],SV); SV.rotation_euler=(-.15,0,0); visible(SV,S4); visible(box("svb",(GX-.42,GY+.022,GZ+.02),(.06,.025,.04),"plk",.004),S4)
MG=empty("MG",(GX+.20,GY,GZ)); parent([lathe("mg",[(.045,0),(.052,.006),(.050,.10),(.054,.105),(.047,.105),(.044,.02)],"iron" if False else "stn3",n=28),curve("mh",crom([(.050,0,.085),(.085,0,.08),(.088,0,.04),(.050,0,.022)],6),.008,"stn3")],MG); visible(MG,S4)
MGt=12.80; lk(MG,[(10.55,(GX+.20,GY,GZ)),(12.62,(GX+.20,GY,GZ)),(MGt+.12,(GX+.43,GY,GZ)),(MGt+.22,(GX+.50,GY,GZ-.03)),(MGt+.52,(GX+.62,GY-.03,.04)),(13.8,(GX+.66,GY-.05,.04))],"LINEAR"); rk(MG,[(10.55,(0,0,-.4)),(MGt+.12,(0,.1,-.4)),(MGt+.22,(0,.8,-.4)),(MGt+.52,(0,1.6,-.4)),(13.8,(0,1.6,-.4))],"LINEAR")
bd=lathe("bd",[(.02,-.13),(.055,-.10),(.075,0),(.055,.10),(.02,.13)],"bread",(GX-.02,GY+.20,GZ+.055),n=24,rot=(0,PI/2,0)); visible(bd,S4)
pos(SE,10.55,GX+.10,GY+.62,0,PI); lk(SE["root"],[(10.55,(GX+.10,GY+.62,0)),(12.5,(GX+.10,GY+.62,0)),(12.92,(GX+.12,GY+.80,0)),(13.8,(GX+.12,GY+.80,0))]); 
for k,s in(("L",-1),("R",1)): ar(SE,k,[(10.55,(s*.25,.28,1.0)),(12.3,(s*.25,.28,1.0)),(12.9,(s*.40,.22,1.45)),(13.8,(s*.38,.22,1.40))])
limb(SE,"head",[(10.55,(-.45,0,.25)),(11.9,(-.45,0,.2)),(12.6,(-.35,0,0)),(13.0,(-.30,.0,0)),(13.4,(-.40,.1,0)),(13.8,(-.35,-.08,0))]); mouth(SE,smile=[(0,.72),(10.55,12.4)],open=[(.72,3.72),(12.4,13.88)])
for t,p in((11.25,1.5),(11.88,1.2),(12.44,1.0),(12.82,.8)): snd("metal_plate",t,.8,pitch=p)
snd("creak",12.6,.5,pitch=.9); snd("china",MGt+.52,1.1); snd("stone",12.72,.3,pitch=1.6)
# ========== 5 THE POCKET ==========
S5=sp(5); MAN=person("MAN","green","brwn",hat="wide",hm="blck"); show(MAN,sp(5,7)+sp(13),smile=[(13.88,15.1),(20.0,21.95)],open=[(15.1,15.75)],frown=[(15.75,20.0),(28.75,31.65)])
XP,YP=4.55,.35; RP_=15.06; GD=15.40; pos(MAN,13.88,XP,YP,0,PI); lk(MAN["root"],[(13.88,(XP,YP,0)),(14.25,(XP,YP,0)),(14.36,(XP,YP,-.03)),(14.5,(XP,YP,0)),(14.72,(XP,YP,0)),(14.82,(XP,YP,-.04)),(14.95,(XP,YP,0)),(GD,(XP,YP,0)),(GD+.10,(XP+.02,YP+.05,.13)),(GD+.20,(XP+.03,YP+.10,0)),(GD+.28,(XP+.03,YP+.10,.09)),(15.70,(XP+.03,YP+.10,0))])
PK=empty("PK",(.17,.27,.80)); parent([box("k1",(0,0,-.12),(.23,.035,.25),"shut",.012),box("k2",(0,.012,.0),(.25,.035,.05),"cug",.008)],PK); PK.parent=MAN["root"]; lk(PK,[(13.88,(.17,.27,.80)),(14.36,(.17,.27,.77)),(14.5,(.17,.27,.80)),(14.82,(.17,.275,.75)),(RP_,(.17,.28,.76)),(GD-.02,(.17,.30,.13)),(15.7,(.18,.34,.02))]); rk(PK,[(RP_,(0,0,0)),(GD-.02,(.3,.5,0)),(15.7,(-1.4,.5,0))]); visible(PK,S5)
PC=coin_("PC"); a=(PI/2,PI/2,PI); PC.parent=MAN["root"]; rk(PC,[(13.88,(PI/2,PI/2,PI)),(RP_,(PI/2,PI/2,PI)),(GD,(PI/2,PI/2+.1,PI)),(15.7,(PI/2,PI/2+.16,PI))]); zp=[(13.88,1.18),(14.25,1.18),(14.36,1.06),(14.5,1.12),(14.72,1.12),(14.82,.98),(14.95,1.03),(RP_,.96)]; lk(PC,[(t,(.17,.30,z)) for t,z in zp]+[(GD,(.17,.36,.36)),(15.70,(.17,.36,.355))]); visible(PC,S5)
hold2(MAN,[(t,(.17,.30,min(1.45,z+.18))) for t,z in zp],.15)
for k,s in(("L",-1),("R",1)): ar(MAN,k,[(RP_+.02,(.17+s*.15,.28,1.28)),(15.30,(s*.36,.25,1.55)),(15.70,(s*.38,.2,1.62))])
rk(MAN["knL"],[(13.88,(0,0,0)),(GD,(0,0,0)),(GD+.1,(-1.5,0,0)),(15.7,(-1.5,0,0))]); rk(MAN["hipL"],[(13.88,(0,0,0)),(GD,(0,0,0)),(GD+.1,(1.1,0,0)),(15.7,(1.1,0,0))])
limb(MAN,"head",[(13.88,(-.4,0,-.12)),(14.8,(-.45,0,-.15)),(RP_,(-.5,0,-.15)),(15.3,(-.55,0,-.1)),(15.45,(.1,.1,0)),(15.7,(.1,-.1,0))])
snd("cloth",14.34,.7); snd("cloth",14.80,.8); snd("zipper",RP_,1.2,pitch=.8); snd("metal_plate_heavy",GD,1.3,pitch=.8); snd("step_stone",GD+.2,.6); snd("step_stone",15.68,.5)
# ========== 6 THE BANKER AT THE WINDOW ==========
S6=sp(6); BK=banker("BK"); show(BK,sp(6,7)+sp(10,11)+sp(15)+sp(17,18)+sp(19,21),smile=[(15.75,33)],open=[(26.9,28)],frown=[(34.04,48)])
bx,by=BW[0]+.05,WY+.62; pos(BK,15.75,bx,by,.36,PI); neutral(BK,15.75); lk(BK["root"],[(15.75,(bx,by,.36)),(17.3,(bx,by-.05,.36)),(17.6,(bx,by-.16,.36)),(18.38,(bx,by-.20,.36))]); rk(BK["root"],[(15.75,(0,0,PI+.45)),(16.6,(0,0,PI+.25)),(17.35,(0,0,PI-.15)),(17.6,(0,0,PI)),(18.38,(0,0,PI))])
limb(BK,"head",[(15.75,(-.25,0,.45)),(16.5,(-.25,0,.15)),(17.2,(-.25,0,-.55)),(17.55,(.0,0,0)),(17.75,(-.05,.12,0)),(18.38,(-.05,-.06,0))])
ar(BK,"R",[(15.75,(.17,.32,1.0)),(17.3,(.17,.32,1.0)),(17.62,(.30,.30,1.72)),(17.75,(.30,.30,1.66)),(17.95,(.30,.30,1.72)),(18.38,(.30,.30,1.70))]); ar(BK,"L",[(15.75,(-.17,.32,1.0)),(18.38,(-.17,.32,1.0))]); 
FG=cyl("fg",(0,.01,-.36),.013,.10,"skin",n=10,bev=.004); FG.parent=BK["elR"]; visible(FG,S6)
neutral(MAN,15.75); pos(MAN,15.75,7.7,1.35,0,-PI/2); walk(MAN,15.76,18.45,(7.75,1.35),(10.6,1.35),arms=False,step="step_snow",vol=.7,seen=S6[0])
for f in range(fr(15.76),fr(18.45)): MAN["root"].rotation_euler=(-.30,0,-PI/2); MAN["root"].keyframe_insert("rotation_euler",frame=f)
for k,s in(("L",-1),("R",1)): ar(MAN,k,[(15.76,(s*.05+.02,.22,1.25)),(18.4,(s*.05+.02,.22,1.25))])
limb(MAN,"head",[(15.75,(.1,0,0)),(18.4,(.1,0,0))]); DP_=coin_("DP"); visible(DP_,S6); RO=cyl("RO",(0,0,0),.010,1,"apr",n=8,bev=0); visible(RO,S6); RO.rotation_mode="QUATERNION"
for f in range(fr(15.75),fr(18.45)):
    u=(f-fr(15.76))/(fr(18.45)-fr(15.76)); xm=7.75+2.85*u; a=Vector((xm-.10+.62,1.33,1.20)) if False else Vector((xm+.52,1.30,1.05)); xc=xm-1.0+.03*math.sin(f*.5); DP_.location=(xc,1.30,.075+.012*math.sin(f*.9)); DP_.rotation_euler=(.35,-.16,.0); b=Vector((xc+.33,1.30,.14)); RO.location=(a+b)/2; RO.rotation_quaternion=(b-a).to_track_quat("Z","Y"); RO.scale=(1,1,(b-a).length)
    for o in(DP_,RO): [o.keyframe_insert(p,frame=f) for p in(("location","rotation_euler") if o is DP_ else ("location","rotation_quaternion","scale"))]
for t in(15.8,16.4,17.0,17.6): snd("metal_plate",t,.35,pitch=.6)
snd("creak",17.35,.3,pitch=1.3)
# ========== INSIDE THE BANK ==========
boxes("bf",[(BI-3+i*.30,.2,-.03,.292,6,.06,0) for i in range(21)],["flw"],.005); box("bw",(BI,2.1,2),(7,.2,4.4),"grn",0); boxes("bp",[(BI-2.9+i*.62,1.97,.52,.58,.06,.98,0) for i in range(11)]+[(BI,1.95,1.06,7,.12,.07,1),(BI,1.96,.06,7,.10,.12,1)]+[(BI,1.9,2.98,7,.30,.16,1)],["dkw","dkw"],.012)
def shelf(x,y,w,z0,rows,seed,m=("shut2","shut3","shut","ochr","crm")):
    q=random.Random(seed); L=[(x+s*(w/2+.03),y,z0+rows*.21,.05,.30,rows*.42+.06,5) for s in(-1,1)]
    for r in range(rows+1): L.append((x,y,z0+r*.42,w,.30,.04,5))
    for r in range(rows):
        X=x-w/2+.04
        while X<x+w/2-.09: d=q.uniform(.05,.095); h=q.uniform(.26,.35); L.append((X+d/2,y-.02,z0+.02+r*.42+h/2,d-.006,.22,h,q.randrange(5))); X+=d
    boxes("sh",L,list(m)+["dkw"],.005)
shelf(BI-1.05,1.82,1.25,1.25,4,1); shelf(BI+1.35,1.82,1.05,1.25,4,2)
boxes("bwi",[(BI+.20,1.98,2.05,.86,.10,1.5,0),(BI+.20,1.94,2.05,.70,.05,1.34,1)]+[(BI+.20-.35+.233*i,1.91,2.05,.025,.03,1.34,2) for i in range(4)]+[(BI+.20,1.91,1.38+.268*i,.70,.03,.025,2) for i in range(6)],["dkw","sky_","iro"],.004)
def candle(name,x,y,z,spans,e=11):
    q=empty(name,(x,y,z)); parent([lathe("c1",[(.07,0),(.075,.01),(.03,.02),(.018,.05),(.03,.07),(.022,.075)],"brass",n=24),cyl("c2",(0,0,.13),.017,.12,"wax",n=16)],q); f=lathe("c3",[(.004,0),(.013,.018),(.009,.045),(.001,.07)],"flam",(0,0,.195),n=10); f.parent=q; keys(f,"scale",[(spans[0][0]+.15*k,(1,1,1+.2*math.sin(k*1.9))) for k in range(int((spans[-1][1]-spans[0][0])/.15)+1)]); visible(q,spans); light("POINT",name+"l",(x,y-.03,z+.30),(0,0,0),e,(1,.62,.28),spans,shadow_soft_size=.03)
candle("CN1",BI+.05,1.55,1.32,BANK,14); candle("CN2",BI-1.7,1.6,1.32,BANK,14)
box("cns",(BI+.05,1.72,1.30),(.40,.36,.04),"dkw",.01)
# 7 the swap, seen from the side
S7=sp(7); CA=[boxes("ca",[(BI,.45,.98,.86,1.6,.07,0),(BI,.45,.48,.72,1.45,.94,1)]+[(BI+(-.27+.18*i),-.285,.48,.16,.03,.74,0) for i in range(4)],["dkw","dkw"],.012)]; [visible(o,S7) for o in CA]
XM,XB,YY=BI-.86,BI+.86,.15; CZ=1.017
pos(MAN,18.45,XM,YY,0,-PI/2); neutral(MAN,18.45); pos(BK,18.45,XB,YY+.10,0,PI/2); neutral(BK,18.45)
CO=coin_("CO"); T1=19.50; lk(CO,[(18.45,(XM+.36,-.08,1.16)),(19.05,(XM+.36,-.08,1.18)),(19.30,(XM+.62,.14,1.24)),(T1,(BI-.02,.34,CZ+.011)),(T1+.07,(BI-.02,.34,CZ+.035)),(T1+.14,(BI-.02,.34,CZ+.011)),(20.15,(BI-.02,.34,CZ+.011)),(20.60,(BI+.16,.34,CZ+.011)),(21.9,(BI+.16,.34,CZ+.011))]); rk(CO,[(18.45,(1.35,.08,0)),(19.05,(1.35,.0,0)),(19.30,(.9,0,0)),(T1,(.0,0,0)),(21.9,(0,0,0))]); visible(CO,S7)
W_=lambda g,k,L:arw(g,k,L,*( (XM,YY,-PI/2) if g is MAN else (XB,YY+.10,PI/2) ))
NP=note("NP",s=1.35,hi=True); Pa=(BI+.24,-.12,CZ+.004); Pb=(BI-.20,-.12,CZ+.004)
up=lambda dx,z,dy=0:(XM+.22+dx,-.10+dy,z)
hv=[(20.05,(BI-.30,-.10,1.06)),(20.35,(XM+.42,-.10,1.25)),(20.85,up(.05,1.82)),(21.10,up(-.05,1.88)),(21.35,up(.07,1.84)),(21.6,up(-.05,1.88)),(21.9,up(.05,1.85))]
lk(NP,[(18.45,Pa),(18.62,Pa),(19.0,Pb),(20.05,Pb)]+[(t,(p[0]+.05,p[1]-.02,p[2]+.13)) for t,p in hv[1:]]); rk(NP,[(18.45,(0,0,.1)),(20.05,(0,0,-.05)),(20.35,(.8,.2,0)),(20.85,(1.45,.25,0)),(21.10,(1.45,-.25,0)),(21.35,(1.45,.25,0)),(21.6,(1.45,-.25,0)),(21.9,(1.45,.2,0))]); visible(NP,S7)
W_(MAN,"R",[(18.45,(XM+.36,-.10,1.02)),(19.05,(XM+.36,-.10,1.04)),(19.30,(XM+.50,.05,1.12)),(T1,(BI-.33,.20,1.07)),(19.75,(BI-.40,.02,1.12))]+hv); W_(MAN,"L",[(18.45,(XM+.36,.32,1.05)),(19.05,(XM+.36,.32,1.08)),(T1,(BI-.33,.40,1.07)),(19.8,(BI-.45,.40,1.05)),(21.0,(XM+.18,.50,1.05)),(21.9,(XM+.18,.50,1.05))])
W_(BK,"L",[(18.45,(Pa[0]+.14,-.10,1.06)),(18.62,(Pa[0]+.14,-.10,1.06)),(19.0,(BI+.30,-.05,1.06)),(19.4,(BI+.38,.0,1.10)),(20.10,(BI+.35,.24,1.07)),(20.60,(BI+.50,.24,1.07)),(20.95,(BI+.42,.24,1.16)),(21.1,(BI+.40,.24,1.06)),(21.3,(BI+.42,.24,1.16)),(21.45,(BI+.40,.24,1.06)),(21.9,(BI+.40,.24,1.06))]); W_(BK,"R",[(18.45,(BI+.46,.50,1.07)),(20.10,(BI+.36,.46,1.07)),(20.60,(BI+.50,.46,1.07)),(21.9,(BI+.50,.46,1.07))])
limb(MAN,"head",[(18.45,(-.25,0,0)),(20.2,(-.3,0,0)),(20.85,(.25,0,-.25)),(21.9,(.25,0,-.3))]); limb(BK,"head",[(18.45,(-.12,0,0)),(19.4,(-.2,0,0)),(20.6,(-.35,0,0)),(21.0,(-.1,.1,.2)),(21.9,(-.05,-.08,.25))])
lk(MAN["root"],[(18.45,(XM,YY,0)),(20.9,(XM,YY,0)),(21.1,(XM,YY,.05)),(21.3,(XM,YY,0)),(21.5,(XM,YY,.05)),(21.7,(XM,YY,0)),(21.9,(XM,YY,.03))])
snd("paper",18.65,.9); snd("metal_plate_heavy",T1,1.4,pitch=.75); snd("wood_heavy",T1,.8); snd("paper",20.1,.7); snd("metal_plate",20.2,.5,pitch=.7); snd("paper",20.9,.7); snd("step_wood",21.3,.5); snd("step_wood",21.7,.5); snd("fist",21.1,.2); snd("fist",21.45,.2)
# wide counter for 8, 16, 17, 18
SC=sp(8)+sp(16,18); CBZ=1.0; visible(boxes("cb",[(BI,.05,CBZ-.035,2.9,.86,.07,0),(BI,.05,.46,2.7,.70,.92,0)]+[(BI-1.2+.4*i,-.32,.46,.34,.04,.72,0) for i in range(7)],["dkw"],.012),SC)
# 8 the first note gets its seal
S8=sp(8); N1=inst("N1",NQ,(BI,-.02,CBZ+.004),.06); N1.scale=(1.5,)*3; visible(N1,S8); ts=22.44
SX_=Vector((BI,-.02,CBZ+.004))+Euler((0,0,.06)).to_matrix()@Vector((.095*1.5,-.066*1.5,.012)); se=lathe("se",[(.026*1.6,.0),(.028*1.6,.006),(.021*1.6,.009),(.019*1.6,.006),(.01,.007)],"seal",SX_,n=24); visible(se,[(ts,C_[9])])
ST=empty("ST"); parent([cyl("s1",(0,0,.018),.036,.036,"brass",n=30),lathe("s2",[(.014,.036),(.018,.07),(.030,.12),(.028,.15),(.008,.165)],"dkw",n=24)],ST); hs=hand("HS","blck"); hs.location=(.0,0,.125); hs.rotation_euler=(0,-.25,.2); hs.parent=ST; lk(ST,[(21.95,SX_+Vector((.10,.05,.26))),(ts-.20,SX_+Vector((.02,.0,.20))),(ts,SX_),(ts+.20,SX_),(ts+.45,SX_+Vector((.08,.02,.16))),(23.0,SX_+Vector((.45,.05,.22)))]); visible(ST,[(21.95,23.0)]); snd("fist",ts,.9,pitch=.8); snd("wood",ts,.7); snd("paper",23.12,.7); snd("paper",23.42,.7)
for i,(t,x,y,rz) in enumerate(((23.02,-.30,.20,.32),(23.32,.33,.22,-.28))): o=inst("nn",NH,(0,0,0)); o.scale=(1.35,)*3; lk(o,[(t,(BI+x*4.5,y+.5,CBZ+.02)),(t+.34,(BI+x,y,CBZ+.006))]); rk(o,[(t,(0,0,rz+1.4)),(t+.34,(0,0,rz))]); visible(o,[(t,C_[9])])
candle("CN3",BI-.34,-.12,CBZ,S8,5); q=empty("INK",(BI+.36,.0,CBZ)); parent([lathe("ik",[(.045,0),(.05,.01),(.045,.05),(.02,.06),(.024,.075),(.018,.075)],"iro",n=24),curve("qu",crom([(0,0,.05),(.02,.02,.16),(.07,.05,.27)],6),.004,"shw"),plate("qf",[[(-.004,0),(.014,.05),(.016,.13),(0,.17),(-.016,.12),(-.012,.04)]],.003,"shw",(.03,.03,.13),.001,rot=(PI/2,.3,.2))],q); visible(q,S8)
# ========== 9 PEOPLE LOVE THEM ==========
def wave(a,t0,t1,lo,hi,hz,ph): rk(a,[(t0+k/(2*hz),(lo if (k+ph)%2 else hi,(.15 if k%2 else -.12),0)) for k in range(int((t1-t0)*2*hz)+1)])
S9=sp(9); q=random.Random(3)
for i,(x,y) in enumerate(((6.15,.0),(7.0,-.15),(7.85,.05),(5.75,.85),(6.6,.75),(7.45,.85),(8.3,.9),(6.1,1.65),(7.0,1.7),(7.9,1.75),(8.7,1.7))):
    b,a=folk("f9%d"%i,[0,1,2,3,4,5,1,2,0,4,3][i],x,y,PI+q.uniform(-.25,.25),S9); wave(a,24.0,25.6,2.55,3.05,2.6,i); L=[]; t=24.05-q.uniform(0,.3)
    while t<25.45: L+=[(t,(x,y,0)),(t+.17,(x,y,.12)),(t+.34,(x,y,0))]; t+=.40
    lk(b,L)
for t in(24.35,24.75,25.15): snd("step_snow",t,.7); snd("paper",t-.12,.5)
# ========== 10 + 11 THE PRESS ==========
SP=PRINT; boxes("pf",[(PR-3+i*.30,.2,-.03,.292,6,.06,0) for i in range(21)],["plv"],.005); box("pw",(PR,2.2,2),(7,.2,4.4),"crm",0); boxes("pb",[(PR-2.2+i*1.45,2.05,2,.18,.14,4.2,0) for i in range(4)]+[(PR,2.02,2.75,7,.14,.18,0),(PR,2.00,.95,7,.12,.10,0)],["dkv"],.02)
boxes("pwi",[(PR-1.05,2.06,1.85,.95,.08,1.25,0),(PR-1.05,2.02,1.85,.80,.04,1.10,1)]+[(PR-1.45+.2*i,1.99,1.85,.025,.03,1.10,2) for i in range(5)]+[(PR-1.05,1.99,1.3+.22*i,.80,.03,.025,2) for i in range(6)],["dkw","sky_","iro"],.004)
for i in range(6): o=note("ln",(PR+.35+i*.30,1.75,2.35-.02*(i%2)),(PI/2,0,.05*(i%3)),1.1); visible(o,SP)
curve("lin",crom([(PR+.05,1.75,2.52),(PR+1.1,1.75,2.44),(PR+2.3,1.75,2.52)],8),.007,"apr")
PX,PY=PR+.10,.70; boxes("pr",[(PX+s*.52,PY,1.15,.18,.24,2.3,0) for s in(-1,1)]+[(PX,PY,2.25,1.45,.30,.22,0),(PX,PY,1.72,.95,.22,.14,0),(PX,PY-.12,.78,.86,.86,.10,0),(PX,PY,.40,.60,.5,.70,0),(PX,PY,.06,1.5,.7,.12,0)],["dkv"],.02)
SCR=empty("SCR",(PX,PY,1.45)); AN0,AN1=PI+.38,PI+.86; parent([cyl("sw",(0,0,.10),.065,.75,"iro",n=24)]+[lathe("th",[(.065,-.2+.06*k),(.080,-.185+.06*k),(.065,-.17+.06*k)],"brass",n=24) for k in range(9)]+[cyl("ba",(.42,0,-.02),.026,.95,"plk",rot=(0,PI/2,0),n=14),ball("bk",(.90,0,-.02),.045,"dkw",seg=14)],SCR); PT=empty("PT",(PX,PY-.12,1.15)); parent([box("pt",(0,0,0),(.62,.46,.10),"iro",.02),box("pt2",(0,.06,.12),(.20,.2,.18),"dkw",.02)],PT); visible(SCR,SP); visible(PT,SP)
PUL=[25.95,26.42,26.86,27.18,27.42,27.66,27.88]; BX_,BY_,BR=PR-.97,-.13,-PI/2+.71; KA=[];KP=[];HL=[];HR=[]
def barend(a,r=.86): return (PX+r*math.cos(a),PY+r*math.sin(a),1.43)
t_=25.5; KA=[(25.5,AN0)]; KP=[(25.5,1.15)]
for i,t in enumerate(PUL):
    d=min(.20,(t-(PUL[i-1] if i else 25.5))*.45); KA+=[(t-d,AN0),(t,AN1)]; KP+=[(t-d,1.12),(t,.905)]
    snd("creak",t-d,.5,pitch=1.0+.08*i,dur=None) if False else snd("creak",t-d,.45,pitch=1+.08*i); snd("wood_heavy",t,1.0,pitch=.9+.05*i); snd("paper",t+.09,.7)
rk(SCR,[(t,(0,0,a)) for t,a in KA]); lk(PT,[(t,(PX,PY-.12,z)) for t,z in KP])
pos(BK,25.5,BX_,BY_,0,BR); neutral(BK,25.5); arw(BK,"L",[(t,barend(a,.80)) for t,a in KA],BX_,BY_,BR); arw(BK,"R",[(t,barend(a,.90)) for t,a in KA],BX_,BY_,BR); limb(BK,"head",[(t,((-.25 if a==AN1 else .05),0,-.35)) for t,a in KA])
rk(BK["root"],[(t,((.12 if a==AN1 else -.06),0,BR)) for t,a in KA])
bed=note("bed",(PX,PY-.14,.838),(0,0,0),1.6,True); visible(bed,SP)
STK=[box("sk%d"%i,(PR+.28+.012*(i%3-1),-.78+.01*(i%2),.03+.0),(.44,.32,.034),"pap" if i%2 else "shw",.012) for i in range(34)]
for i,o in enumerate(STK):
    k=i//6; t=PUL[min(k,6)]+.22+(i%6)*.012; x,y,_=o.location; z=.02+i*.0355; lk(o,[(25.5,(x,y,z-2.4 if i>5 else z)),(t-.01,(x,y,z-2.4 if i>5 else z))]+([(t,(x,y,z+.30)),(t+.10,(x,y,z))] if i>5 else [])); visible(o,[(25.5 if i<6 else t,C_[12])])
for i,t in enumerate(PUL): o=note("fly",s=1.5); lk(o,[(t+.03,(PX+.1,PY-.3,.88)),(t+.13,(PX+.5,-.35,1.5+.05*i)),(t+.24,(PR+.28,-.78,.06+.213*(min(i,4)+2)))]); rk(o,[(t+.03,(0,0,0)),(t+.13,(.5,.8,0)),(t+.24,(0,.0,0))]); visible(o,[(t+.03,min(t+.30,C_[12]))])
# the sea of paper
SEA=empty("SEA",(PR,0,-.30)); q=random.Random(21); v=[box("sea0",(0,.1,-.15),(5,3.6,.30),"pap",.05)]
for i in range(210): o=note("sn",(q.uniform(-1.9,1.9),q.uniform(-1.9,1.5),q.uniform(-.02,.07)),(q.uniform(-.45,.45),q.uniform(-.45,.45),q.uniform(0,6.3)),1.35); v.append(o)
parent(v,SEA); SEAm=bake("SEAm",SEA); SEA=bpy.data.objects.new("SEAo",SEAm); C.objects.link(SEA); lk(SEA,[(27.04,(PR,0,.10)),(27.86,(PR,0,.74))]); visible(SEA,sp(11))
for i in range(46):
    t=27.0+q.uniform(-.2,.75); a=q.uniform(0,6.28); o=note("sp",s=1.35); x,y=PX+q.uniform(-.3,.5),PY-.5; toss(o,t,27.92,(x,y,1.0),(1.5*math.cos(a),-1.2*abs(math.sin(a))-.2,q.uniform(2.2,4.8)),.3,.1,(q.uniform(-7,7),q.uniform(-7,7),3)); visible(o,[(max(t,27.04),C_[12])])
# ========== 12 OUT OF THE WINDOW ==========
S12=sp(12); q=random.Random(31); WX,WZ=BW[0],BW[1]
for i in range(120):
    t=27.66+.90*(i/120); o=note("bu",s=q.uniform(1.25,1.6)); p=(WX+q.uniform(-.5,.5),WY+q.uniform(-.1,.5),WZ+q.uniform(-.45,.4)); vv=(q.uniform(-2.8,3.0),q.uniform(-7.5,-2.6),q.uniform(.6,4.0)); f0=fr(t); w=[q.uniform(-9,9) for _ in range(3)]
    for k in range(0,int((28.79-t)*24)+2,2): u=k/24; dr=1/(1+1.3*u); o.location=(p[0]+vv[0]*u*dr,p[1]+vv[1]*u*dr,p[2]+vv[2]*u*dr-1.6*u*u); o.rotation_euler=(w[0]*u,w[1]*u,w[2]*u); o.keyframe_insert("location",frame=f0+k); o.keyframe_insert("rotation_euler",frame=f0+k)
    lin(o); visible(o,[(max(t,C_[12]),C_[13])])
for i,(k,x,y,rz) in enumerate(((3,7.75,1.2,-.35),(4,10.1,1.1,.45),(2,10.8,.6,.6))): b,a=folk("f12%d"%i,k,x,y,rz,S12,paper=False); rk(a,[(27.9,(.4,0,0)),(28.25,(2.7,-.2,0)),(28.72,(2.6,.1,0))]); b.rotation_euler=(.12,0,rz)
for k in range(7): snd("paper",27.96+k*.11,.8,pitch=.9+.06*(k%3))
snd("wood",27.95,.8)
# ========== 13 ARE THE COINS REALLY THERE? ==========
S13=sp(13); MX,MY=6.75,.05; q=random.Random(41)
pos(MAN,28.75,MX,MY,0,PI-.10); neutral(MAN,28.75); rk(MAN["root"],[(28.75,(0,0,PI-.10)),(30.05,(0,0,PI-.10)),(30.45,(0,0,PI+.75)),(31.6,(0,0,PI+.80))])
NM=note("NM",s=1.45,hi=True); NM.parent=MAN["root"]
H13=[(28.75,(.10,.36,1.40)),(29.1,(.27,.32,1.66)),(29.6,(.28,.33,1.70)),(30.0,(.27,.32,1.66)),(30.45,(.05,.38,1.28)),(31.6,(.05,.38,1.24))]
lk(NM,[(t,(p[0],p[1]+.03,p[2]+.05)) for t,p in H13]); rk(NM,[(28.75,(PI/2,0,PI)),(29.1,(PI/2,.0,PI)),(29.6,(PI/2+.2,.12,PI)),(30.0,(PI/2,-.12,PI)),(30.45,(PI/2-.5,0,PI)),(31.6,(PI/2-.5,0,PI))]); visible(NM,S13); hold2(MAN,H13,.19)
limb(MAN,"head",[(28.75,(-.1,0,-.2)),(29.2,(.12,0,-.45)),(29.6,(.12,.12,-.45)),(30.0,(.10,-.1,-.4)),(30.45,(.0,0,.15)),(31.0,(.0,.10,.2)),(31.6,(-.05,0,.15))])
for i,(k,x,y,rz) in enumerate(((1,5.75,1.35,PI+.3),(2,7.75,1.25,PI-.3),(3,8.5,1.7,PI),(4,5.05,1.9,PI),(5,6.75,1.95,PI),(0,9.2,1.2,PI+.2))):
    b,a=folk("f13%d"%i,k,x,y,rz,S13); rk(a,[(28.75,(2.7,.1,0)),(29.6,(2.6,-.05,0)),(30.2,(2.5,0,0)),(30.9,(.7,0,0)),(31.6,(.6,0,0))]); d=30.35+.12*i; rk(b,[(28.75,(0,0,rz)),(d,(0,0,rz)),(d+.35,(0,0,PI+.85)),(31.6,(0,0,PI+.9))])
for i in range(46):
    x,y=q.uniform(4.6,9.2),q.uniform(-1.0,2.4); x=x if y>.45 or abs(x-MX)>.95 else MX+math.copysign(1.0+q.random()*.8,x-MX); z=q.uniform(.0,4.6); T_=31.65-28.75; v_=q.uniform(.65,1.0); e_=z-v_*T_; o=note("fa",s=1.3)
    if e_<.03: t1=28.75+max(.3,(z-.03)/v_); flut(o,28.75,min(t1,31.58),(x,y,max(z,.35)),(x+q.uniform(-.2,.2),y,.03),i,flat=q.uniform(0,6))
    else: flut(o,28.75,31.58,(x,y,z),(x+q.uniform(-.2,.2),y,e_),i)
    visible(o,S13)
for i in range(40): x,y=q.uniform(4.2,9.8),q.uniform(-2.2,2.2); o=note("fg",(x,y,.022+.002*(i%4)),(q.uniform(-.05,.05),q.uniform(-.05,.05),q.uniform(0,6)),1.3); visible(o,sp(12,14))
snd("paper",29.05,.8); snd("paper",30.4,.6); snd("step_snow",30.45,.4); snd("step_snow",30.75,.3); snd("step_snow",31.05,.3)
# ========== 14 EVERYBODY RUNS TO THE BANK ==========
S14=sp(14); q=random.Random(51); RUN=[]
for i in range(14):
    s=-1 if i%5<3 else 1; k=i%6; ex=BD-.95+(i%5)*.48; ey=1.95-.52*(i//5)-.1*(i%2); d=q.uniform(1.5,3.4) if s<0 else q.uniform(1.4,2.8); sx,sy=ex+s*d,ey-q.uniform(.1,1.2); t1=32.40+.04*i+.3*(i//5); t0=31.55; rz=math.atan2(ey-sy,ex-sx)-PI/2; b,a=folk("r%d"%i,k,sx,sy,rz,S14); L=[];K=[]; n=int((t1-t0)/.13)
    for j in range(n+1): u=j/n; L.append((t0+(t1-t0)*u,(sx+(ex-sx)*u,sy+(ey-sy)*u,.09*(j%2)))); K.append((t0+(t1-t0)*u,(-.16,.10*(1 if (j//2)%2 else -1),rz)))
    t=t1+.12; K.append((t1+.2,(0,0,q.uniform(-.25,.25))))
    while t<33.9: L+=[(t,(ex,ey,0)),(t+.13,(ex,ey,.13)),(t+.26,(ex,ey,0))]; t+=q.uniform(.30,.42)
    lk(b,L); rk(b,K); wave(a,31.6,34.0,2.5,3.1,3.0,i)
for k in range(9): snd("step_snow",31.72+k*.13,.7,pitch=.9+.05*(k%3))
for t in(32.75,33.0,33.25,33.55,33.8): snd("fist",t,.8,pitch=.8)
snd("paper",32.9,.5); snd("paper",33.4,.5)
# ========== 15 ONE SINGLE COIN ==========
S15=sp(15); CHY=.15; CH=empty("CH",(BI,CHY,0)); L=[(0,s*.29,.30,1.10,.05,.56,0) for s in(-1,1)]+[(s*.53,0,.30,.05,.56,.56,0) for s in(-1,1)]+[(0,0,.05,1.06,.56,.06,0)]+[(x,-.325,.30,.07,.02,.57,1) for x in(-.42,0,.42)]+[(0,-.325,.555,1.12,.025,.05,1),(0,-.325,.045,1.12,.025,.05,1)]; ld=empty("LD",(0,.315,.585)); L2=[]
for i in range(9): a=PI*i/8; L2.append((0,-.315-.315*math.cos(a)*.93,.02+.17*math.sin(a),1.12,.13,.035,0))
lp=[]
for i in range(8):
    a=PI*(i+.5)/8; b_=box("lb",(0,-.315-.315*math.cos(a),.02+.18*math.sin(a)),(1.12,.130,.035),"plk",.008,rot=(-(PI/2-a)*.72*-1,0,0)); lp.append(b_)
    for x in(-.42,0,.42): lp.append(box("lb",(x,-.315-.328*math.cos(a),.02+.198*math.sin(a)),(.07,.133,.02),"iro",.004,rot=((PI/2-a)*.72,0,0)))
lp+=[plate("le",[[(-.31*math.cos(PI*k/12)-.315,.18*math.sin(PI*k/12)) for k in range(13)]],.04,"plk",(s*.53,0,.02),.004,rot=(PI/2,0,PI/2)) for s in(-1,1)]+[box("lk",(0,-.655,-.02),(.14,.03,.16),"cug",.01)]
parent(lp,ld); parent([boxes("cs",L,["plk","iro"],.010),ld],CH); visible(CH,S15); rk(ld,[(34.04,(0,0,0)),(34.12,(0,0,0)),(34.42,(-1.95,0,0)),(34.52,(-1.80,0,0)),(35.36,(-1.85,0,0))])
o=coin_("ONE",(BI,CHY+.02,.31),(.80,.05,.05)); visible(o,S15); visible(box("dkb",(BI,CHY,.085),(1.0,.5,.01),"iro",0),S15)
pos(BK,34.04,BI,1.20,0,PI); neutral(BK,34.04); rk(BK["root"],[(34.04,(-.16,0,PI)),(34.6,(-.16,0,PI)),(34.95,(-.03,0,PI)),(35.36,(-.03,0,PI))]); limb(BK,"head",[(34.04,(-.35,0,0)),(34.55,(-.5,0,0)),(34.85,(-.05,0,0)),(35.36,(-.05,.12,0))])
for k,s in(("L",-1),("R",1)): ar(BK,k,[(34.04,(s*.22,.50,1.05)),(34.40,(s*.28,.42,1.36)),(34.7,(s*.28,.40,1.36)),(35.0,(s*.46,.24,1.18)),(35.36,(s*.46,.24,1.24))])
snd("latch",34.08,.8); snd("creak",34.15,1.0); snd("wood",34.45,.8); snd("cloth",34.95,.4)
# ========== 16 ONLY A PROMISE ==========
S16=sp(16); N3=note("N3",(BI,-.08,CBZ+.004),(0,0,.04),1.9,True); visible(N3,S16); GH=empty("GH",(BI,.02,1.36)); DS=[]
def dl(a,b,n,t0,t1):
    for i in range(n):
        u=(i+.5)/n; p=Vector(a).lerp(Vector(b),u); l=(Vector(b)-Vector(a)).length/n*.62; o=box("ds",p,(l,.014,.014) if a[2]==b[2] else (.014,.014,l),"dash",.004); o.parent=GH; t=t0+(t1-t0)*u; visible(o,[(t,36.98)]); DS.append(o)
w,h=.35,.15; dl((-w,0,-h),(w,0,-h),11,35.55,35.75); dl((w,0,-h),(w,0,h),5,35.75,35.85); dl((w,0,h),(-w,0,h),11,35.85,36.05); dl((-w,0,h),(-w,0,-h),5,36.05,36.15)
for i,(x,z,r) in enumerate(((-w+.065,h-.06,.040),(w-.065,h-.06,.040),(-w+.065,-h+.06,.040),(w-.065,-h+.06,.040),(0,0,.075))): o=curve("dr",[(x+r*math.cos(2*PI*k/28),0,z+r*math.sin(2*PI*k/28)) for k in range(28)],.006,"dash",True); o.parent=GH; visible(o,[(36.15+.03*i,36.98)])
lk(GH,[(35.42,(BI,.02,1.33)),(36.2,(BI,.02,1.36)),(36.98,(BI,.02,1.37))]); sk(GH,[(35.42,1),(36.72,1),(36.80,1.06),(36.96,.02)])
hg=hand("HG","green"); hg.scale=(1.2,)*3; rz=-.55; lk(hg,[(35.9,(BI+1.15,-.75,1.25)),(36.55,(BI+.36,.0,1.33)),(36.72,(BI+.33,.0,1.33)),(36.86,(BI+.06,.0,1.34)),(37.15,(BI+.04,.0,1.32)),(37.72,(BI+.22,-.12,1.25))]); rk(hg,[(35.9,(0,-.1,rz)),(37.72,(0,-.1,rz))]); visible(hg,[(35.9,C_[17])])
candle("CN4",BI-.62,.22,CBZ,S16+sp(17,18),6); snd("cloth",36.4,.6); snd("fist",36.9,.4,pitch=1.4); snd("paper",35.5,.5); snd("cloth",37.45,.4)
# ========== 17 FAR TOO MUCH ==========
S17=sp(17); pos(BK,37.79,BI,.88,0,PI); neutral(BK,37.79); q=random.Random(61)
def stackmesh(name,n,seed): q=random.Random(seed); e=empty(name); parent([boxes("st",[(q.uniform(-.012,.012),q.uniform(-.01,.01),-i*.022-.011,.36,.26,.020,i%2) for i in range(n)],["pap","shw"],.004)]+[note("tn",(0,0,.004),(0,0,q.uniform(-.1,.1)),1.28)],e); return bake(name,e)
SKM=[stackmesh("SK%d"%i,40,i) for i in range(3)]; tops=[(-.42,-.12,.46,.0),(.0,-.02,.55,.25),(.42,-.12,.50,.15),(-.84,.02,.62,.35),(.84,.02,.66,.3),(-.62,.22,.70,.5),(.62,.22,.74,.55),(.21,.24,.585,.65),(-.21,.24,.575,.6)]
for i,(x,y,h,d) in enumerate(tops):
    o=inst("sk",SKM[i%3],(BI+x,y,CBZ),q.uniform(-.12,.12)); L=[(37.79,(BI+x,y,CBZ+.03))]; n=6
    for k in range(1,n+1): t=37.82+d+(k-1)*.17; z=CBZ+.03+(h-.03)*k/n; L+=[(t,L[-1][1]),(t+.09,(BI+x,y,z))]
    lk(o,L); visible(o,S17)
for i in range(60):
    t=37.6+q.uniform(0,2.0); X,Y,H_,D_=tops[i%9]; t1=t+.75; n6=0 if t1<37.82+D_ else min(6,int((t1-37.82-D_)/.17)+1); zt=CBZ+.03+(H_-.03)*n6/6+.012; o=note("rn",s=1.3); flut(o,t,t1,(BI+X+q.uniform(-.35,.35),Y+q.uniform(-.25,.15),2.9),(BI+X,Y,zt),i+70,amp=.10,turn=3,flat=q.uniform(-.2,.2)); visible(o,[(max(t,37.79),min(t1+.04,C_[18]))])
o=coin_("LONE",(BI+.02,-.335,CBZ+.142),(1.25,0,0)); visible(o,S17)
for k,s in(("L",-1),("R",1)): ar(BK,k,[(37.79,(s*.30,.30,1.12)),(38.3,(s*.32,.30,1.45)),(38.7,(s*.24,.18,1.78)),(39.0,(s*.26,.18,1.84)),(39.3,(s*.24,.18,1.78)),(39.90,(s*.26,.18,1.84))])
limb(BK,"head",[(37.79,(-.3,0,.3)),(38.1,(-.2,0,-.4)),(38.5,(-.1,0,.3)),(38.9,(.1,.08,0)),(39.4,(.1,-.08,0)),(39.9,(.1,.08,0))])
for k in range(9): snd("paper",37.9+k*.22,.7,pitch=.85+.06*(k%4)); 
for k in range(5): snd("book_put",38.05+k*.36,.5)
# ========== 18 THE BANK COLLAPSES: a house of notes ==========
S18=sp(18); q=random.Random(71); hc,ang=.27,.36; CW=.28*1.35; CHh=.20*1.35; KO=40.38; CARD=[]; dz=CHh*math.cos(ang); dx=CHh*math.sin(ang)
def card(x,z,r,flat=False,lv=0): o=note("cd",(BI+x,-.02,z),(0,0,0),1.35); o.rotation_euler=(PI/2,r,0) if False else (0,0,0); CARD.append((o,x,z,r,flat,lv))
for lv,n in enumerate((4,3,2)):
    z0=CBZ+.008+lv*(dz+.012); pw=2*dx+.055
    for i in range(n):
        xc=(i-(n-1)/2)*pw
        card(xc-dx/2,z0+dz/2,-ang,False,lv); card(xc+dx/2,z0+dz/2,ang,False,lv)
        if i<n-1: card(xc+pw/2,z0+dz+.006,0,True,lv)
for i,(o,x,z,r,flat,lv) in enumerate(CARD):
    E0=(0,0,PI/2) if flat else (0,PI/2+r,PI/2*0)
    # a card stands on its long edge: long side along y, short side goes up, leaning by r around y
    if flat: m=Euler((0,0,PI/2)).to_matrix()
    else: m=Matrix.Rotation(r,3,"Y")@Matrix.Rotation(PI/2,3,"X").to_3x3() if False else Matrix.Rotation(r,3,"Y")@Matrix(((0,0,-1),(1,0,0),(0,1,0))).transposed().to_3x3().transposed()
    e=m.to_euler(); p=(BI+x,-.02,z); s=1 if x>0 else -1; dl_=.0+(2-lv)*.05+abs(x)*.05; t=KO+dl_; fx=BI+x*1.7+q.uniform(-.25,.25); fy=q.uniform(-.38,.30); fz=CBZ+.010+.004*(i%7); K=(q.uniform(-.12,.12),q.uniform(-.12,.12),q.uniform(-3,3)); out=abs(fx-BI)>1.35 or fy<-.36
    lk(o,[(39.96,p),(t,p),(t+.16,((p[0]+fx)/2,(p[1]+fy)/2,(z*1.0+fz)/2+.10)),(t+.36,(fx,fy,fz)),(41.40,(fx,fy,fz))]); rk(o,[(39.96,tuple(e)),(t,tuple(e)),(t+.36,K),(41.40,K)]); visible(o,S18)
ZT=CBZ+.008+3*(dz+.012); HO=coin_("HO"); L=[(39.96,(BI,-.02,ZT+.13)),(40.20,(BI,-.02,ZT+.02)),(KO,(BI,-.02,ZT+.012)),(KO+.33,(BI,-.06,CBZ+.075)),(KO+.41,(BI,-.06,CBZ+.12)),(KO+.50,(BI,-.06,CBZ+.075)),(41.4,(BI,-.06,CBZ+.075))]; lk(HO,L,"SINE"); rk(HO,[(39.96,(.0,0,0)),(KO,(0,0,0)),(KO+.33,(.30,.12,.1)),(KO+.41,(.36,-.05,.1)),(KO+.5,(.32,.05,.1)),(41.4,(.32,.05,.1))]); visible(HO,S18)
pos(BK,39.96,BI,.62,0,PI); neutral(BK,39.96)
for k,s in(("L",-1),("R",1)): ar(BK,k,[(39.96,(s*.38,.55 if False else .48,1.55)),(40.20,(s*.38,.48,1.50)),(KO,(s*.44,.40,1.52)),(40.75,(s*.30,.22,1.62)),(41.0,(s*.14,.14,1.62)),(41.4,(s*.13,.14,1.62))])
limb(BK,"head",[(39.96,(-.15,0,0)),(KO,(-.15,0,0)),(40.8,(-.45,0,0)),(41.4,(-.35,.08,0))])
snd("paper",KO,1.2); snd("cards_fan",KO+.1,1.0); snd("metal_plate_heavy",KO+.33,1.5,pitch=.7); snd("wood_heavy",KO+.34,1.0); snd("breath",41.05,.5,pitch=.8)
# ========== 19 THE COURT ==========
S19=sp(19); boxes("cf",[(CT-3.2+.8*i,-3+.8*j,-.03,.79,.79,.06,(i+j)%2) for i in range(9) for j in range(7)],["stn2","stn3"],.006); box("cw",(CT,2.9,2.6),(8,.2,5.4),"rdh",0)
boxes("cp",[(CT-2.8+i*.70,2.76,1.6,.64,.06,3.0,0) for i in range(9)]+[(CT,2.72,3.15,8,.16,.12,1)],["dkv","dkw"],.02)
boxes("cj",[(CT,1.55,.78,3.3,.16,1.56,0),(CT,1.52,1.60,3.5,.46,.09,1),(CT,1.42,.10,3.5,.30,.20,1)]+[(CT-1.35+.675*i,1.45,.82,.56,.05,1.10,1) for i in range(5)]+[(CT,1.0,.05,4.2,1.2,.10,1)],["dkv","dkw"],.02)
boxes("cwi",[(CT+s*1.55,2.80,4.05,.9,.05,1.3,0) for s in(-1,1)]+[(CT+s*1.55+.225*(i-2),2.76,4.05,.03,.04,1.3,1) for s in(-1,1) for i in range(5)],["sky_","iro"],.004)
JU=[]
for i,x in enumerate((-1.0,0,1.0)):
    g=person("JU%d"%i,"wine" if i==1 else "robe","robe",hat=None,hair="wig",smile=-1); show(g,S19,frown=S19); H=[]; q=random.Random(i)
    for k in range(40): a=PI*(1.0+1.0*(k%10)/9); z=.17-.07*(k//10); r=.115+.018*(k//10); H.append(ball("wg",(r*math.cos(a)*1.12,r*math.sin(a)*.9-.0,z),.040,"wig",seg=10))
    H+=[ball("wt",(s*.055,.030,.205),.058,"wig",(1.1,1,.8),12) for s in(-1,1)]; parent(H,g["head"]); pos(g,41.46,CT+x,2.05,.42,PI-x*.12); JU.append(g)
    limb(g,"head",[(41.46,(-.30,0,0)),(42.3+.1*i,(-.35,0,0)),(42.6,(-.22,.05,0)),(43.2,(-.35,0,0))]) if i!=1 else limb(g,"head",[(41.46,(-.2,0,0)),(42.25,(-.05,0,0)),(42.40,(-.4,0,0)),(43.2,(-.38,0,0))])
    if i!=1:
        for k,s in(("L",-1),("R",1)): ar(g,k,[(41.46,(s*.20,.36,1.24)),(43.2,(s*.20,.36,1.24))])
GV=empty("GV",(0,0,-.28)); parent([cyl("g1",(0,0,-.11),.015,.26,"plk",n=12),cyl("g2",(0,0,-.25),.050,.16,"plk",rot=(PI/2,0,0),n=24,bev=.01)],GV); GV.parent=JU[1]["elR"]; visible(GV,S19); D1,D2=42.36,42.80
ar(JU[1],"R",[(41.46,(.34,.22,1.62)),(42.12,(.34,.16,1.80)),(D1,(.32,.30,1.33)),(42.58,(.34,.16,1.76)),(D2,(.32,.30,1.33)),(43.2,(.32,.30,1.33))]); ar(JU[1],"L",[(41.46,(-.20,.36,1.24)),(43.2,(-.20,.36,1.24))]); snd("gavel",D1,1.5) ; snd("wood_heavy",D2,1.4,pitch=1.2)
visible(cyl("gb",(CT-.32,1.50,1.655),.085,.04,"plk",n=28),S19)
B2=banker("B2"); show(B2,S19,frown=S19); X2,Y2=CT-.36,.25; pos(B2,41.46,X2,Y2,0,-.22); lk(B2["root"],[(41.46,(X2,Y2,0)),(D1,(X2,Y2,0)),(D1+.08,(X2,Y2,.06)),(D1+.18,(X2,Y2,0)),(D2,(X2,Y2,0)),(D2+.08,(X2,Y2-.02,.05)),(D2+.18,(X2,Y2-.04,0)),(43.2,(X2,Y2-.04,0))]); limb(B2,"head",[(41.46,(.2,0,0)),(D1,(.2,0,0)),(D1+.2,(-.25,0,0)),(43.2,(-.45,0,0))])
for k,s in(("L",-1),("R",1)): ar(B2,k,[(41.46,(s*.08,.30,1.10)),(43.2,(s*.08,.30,1.14))])
# ========== 20 PRISON ==========
S20=sp(20); q=random.Random(81)
def stonewall(name,x0,x1,z0,z1,y,holes=(),dy=.3,sx=.52,sz=.30):
    L=[];r=0; z=z0
    while z<z1:
        x=x0-(sx/2 if r%2 else 0)
        while x<x1:
            a,b=max(x,x0),min(x+sx,x1); cx=(a+b)/2
            segs=[(a,b)]
            for hx0,hx1,hz0,hz1 in holes:
                if z+sz>hz0+.02 and z<hz1-.02: segs=[u for s0,s1 in segs for u in((s0,min(s1,hx0)),(max(s0,hx1),s1)) if u[1]-u[0]>.03]
            for s0,s1 in segs: L.append(((s0+s1)/2,y+q.uniform(-.015,.015),z+sz/2,s1-s0-.012,dy,sz-.012,q.randrange(3)))
            x+=sx
        z+=sz; r+=1
    return boxes(name,L,["stn","stn2","stn3"],.02)
stonewall("pf1",PS-2.4,PS+2.4,0,3.6,.15,((PS-.62,PS+.62,-1,2.1),)); stonewall("pb1",PS-1.8,PS+1.8,0,3.3,2.45,((PS-.05,PS+.55,1.8,2.4),)); [box("ps",(PS+s*1.75,1.3,1.6),(.2,2.4,3.4),"stn2",0) for s in(-1,1)]; box("pc",(PS,1.3,3.25),(3.8,2.6,.1),"stn2",0)
boxes("pfl",[(PS-2.7+.6*i,-3+.6*j,-.03,.59,.59,.06,(i*3+j)%2) for i in range(10) for j in range(10)],["stn2","stn"],.012); boxes("pbk",[(PS-1.05,1.75,.42,1.1,.7,.07,0),(PS-1.5,1.75,.2,.07,.6,.4,0),(PS-.6,1.75,.2,.07,.6,.4,0)],["plv"],.01)
box("pn",(PS+.25,2.75,2.1),(.9,.05,.9),"nsky",0); [cyl("pbar",(PS+.05+.13*i,2.45,2.1),.018,.62,"iro",n=10) for i in range(4)]
v=[];f=[]
for i in range(240): a=q.uniform(0,3.14); x,y,l=PS+q.uniform(-1.2,1.3),q.uniform(.4,2.2),.11; tube(v,f,[(x-l*math.cos(a),y-l*math.sin(a),.015+q.random()*.03),(x+l*math.cos(a),y+l*math.sin(a),.02+q.random()*.04)],.005,4)
mesh_("str",v,f,"ochr" if False else "bread")
DR=empty("DR",(PS-.60,-.02,0)); parent([boxes("db",[(.60,0,.06,1.18,.06,.08,0),(.60,0,2.02,1.18,.06,.08,0),(.60,0,1.02,1.18,.07,.10,0),(.04,0,1.03,.07,.07,2.04,0),(1.16,0,1.03,.07,.07,2.04,0),(1.10,-.05,1.02,.16,.05,.22,1)],["iro","brass"],.008)]+[cyl("dc",(.18+.14*i,0,1.03),.020,1.98,"iro",n=14,bev=0) for i in range(7)],DR); SL=44.70; rk(DR,[(43.25,(0,0,-1.75)),(44.28,(0,0,-1.70)),(SL,(0,0,0)),(SL+.06,(0,0,-.05)),(SL+.14,(0,0,0)),(45.28,(0,0,0))]); visible(DR,S20)
Y0=1.35; pos(BK,43.25,PS+.0,Y0,0,PI); neutral(BK,43.25); lk(BK["root"],[(43.25,(PS+.02,Y0+.1,0)),(43.9,(PS+.02,Y0,0)),(44.3,(PS+.02,Y0,0)),(SL,(PS+.0,Y0-.05,0)),(44.95,(PS,.58,0)),(45.28,(PS,.56,0))])
ar(BK,"R",[(43.25,(.14,.24,1.62)),(43.45,(-.02,.23,1.72)),(43.7,(.16,.23,1.72)),(43.95,(.34,.3,1.35)),(SL,(.26,.30,1.2)),(44.98,(.21,.50,1.42)),(45.28,(.21,.50,1.42))]); ar(BK,"L",[(43.25,(-.20,.26,1.05)),(SL,(-.24,.28,1.15)),(44.98,(-.21,.50,1.42)),(45.28,(-.21,.50,1.42))]); limb(BK,"head",[(43.25,(.12,0,0)),(43.9,(.12,.1,0)),(44.25,(0,0,0)),(SL-.05,(0,0,.3)),(44.98,(-.05,0,0)),(45.28,(-.1,.1,0))]); 
mouth(BK,smile=[(15.75,33),(43.25,44.45)],open=[(26.9,28),(44.45,44.9)],frown=[(34.04,43.25),(44.9,48)]); snd("breath",43.4,.7,pitch=.8); snd("creak",44.3,.8,pitch=.8); snd("metal_heavy",SL,1.6,pitch=.7); snd("gate",SL+.02,1.0); snd("step_stone",44.85,.5); snd("metal",44.98,.6)
light("POINT","trd",(PS-.95,1.0,2.35),(0,0,0),48,(1,.66,.34),S20,shadow_soft_size=.1); light("POINT","trc",(PS+1.0,-.65,1.9),(0,0,0),26,(1,.60,.26),S20,shadow_soft_size=.08)
# ========== 21 HIS IDEA GETS OUT ==========
S21=sp(21); OX=PS+15; stonewall("ow",OX-2.6,OX+2.6,0,5.4,0,((OX-.36,OX+.36,2.4,3.15),),.4); boxes("owf",[(OX,-.24,2.34,1.0,.24,.12,0),(OX,-.23,3.21,1.0,.16,.12,0)]+[(OX+s*.42,-.22,2.78,.12,.14,.80,0) for s in(-1,1)],["stn3"],.02); boxes("ows",[(OX,-.26,2.44,.94,.20,.09,0)],["snow"],.04); [cyl("ob",(OX-.24+.16*i,-.16,2.78),.020,.78,"iro",n=12) for i in range(4)]
boxes("orm",[(OX,1.5,2.8,2,.1,2.2,0),(OX-.9,.85,2.8,.1,1.4,2.2,0),(OX+.9,.85,2.8,.1,1.4,2.2,0),(OX,.85,3.85,2,1.4,.1,0)],["stn"],0); box("ogr",(OX,-3,-.05),(9,6,.1),"snow",0); snowbank("obk",OX-2.6,OX+2.6,-.18,.5,1.0,9)
pos(BK,45.33,OX-.02,.30,1.36,PI); neutral(BK,45.33); limb(BK,"head",[(45.33,(-.1,.0,.2)),(45.8,(-.1,0,-.2)),(46.05,(-.3,0,0)),(46.7,(-.45,0,0))]); ar(BK,"L",[(45.33,(-.17,.44,1.30)),(46.7,(-.17,.44,1.30))]); ar(BK,"R",[(45.33,(.16,.40,1.26)),(45.95,(.05,.46,1.24)),(46.7,(.15,.44,1.28))])
NO=note("NO",s=1.35,hi=True); lk(NO,[(45.33,(OX+.03,.10,2.62)),(45.70,(OX+.03,.02,2.62)),(45.98,(OX+.03,-.30,2.62)),(46.20,(OX+.20,-.55,2.50)),(46.45,(OX-.12,-.85,2.32)),(46.69,(OX+.10,-1.12,2.10))]); rk(NO,[(45.33,(PI/2,PI/2,0)),(45.98,(PI/2,PI/2,0)),(46.20,(1.0,.4,.3)),(46.45,(1.2,-.4,-.2)),(46.69,(1.1,.3,.2))]); visible(NO,S21)
snowfall("SFP",OX-1.6,OX+1.6,-2.6,-.4,330,S21,h=5,r=.014,seed=6); light("POINT","orl",(OX+.22,.0,3.06),(0,0,0),7,(1,.62,.28),S21,shadow_soft_size=.05); snd("paper",45.85,.9); snd("paper",46.25,.4)
# ========== 22 THE SAME MARKET TODAY ==========
S22=sp(22); paving("MP",MD-4,MD+5,-3.6,20,.55,.335,["slab0","slab1","slab2","slab3"],.06)
SV_=WY; house(MD-2.3,MD+3.0,5.8,"blu",[(MD-1.3,1.85,.95,1.2),(MD+1.55,1.85,.95,1.2),(MD-1.3,4.4,.9,1.1),(MD+.1,4.4,.9,1.1),(MD+1.55,4.4,.9,1.1)],sh="shut2",steps=5,snow=False); house(MD-7.2,MD-2.3,5.2,"crm",[(MD-3.3,1.75,.8,1.15),(MD-6.1,1.75,.8,1.15)],door=MD-4.75,sh="shut3",snow=False); house(MD+3,MD+7.4,5.0,"rdh",[(MD+3.95,1.8,.8,1.15),(MD+6.4,1.8,.8,1.15)],door=MD+5.2,sh="shut",snow=False)
boxes("mtb",[(MD,TY-.27+j*.18,TH_,1.25,.172,.042,0) for j in range(4)]+[(MD+sx*.56,TY+sy*.27,.35,.06,.06,.70,0) for sx in(-1,1) for sy in(-1,1)],["pine"],.008)
q=random.Random(5)
for s in(-1,1):
    for i in range(9): inst("ma",APM[0],(MD+s*(.36+.10*(i%3)),TY-.10+.11*(i//3),TH_+.07),q.random()*6)
crate(MD-1.02,1.35,0,.12,seed=1); crate(MD-1.02,1.35,.335,.05,seed=4); crate(MD+1.02,1.32,0,-.15,seed=2,m=1)
for x,y in((MD-1.75,2.4),(MD+2.0,2.5)): plant(x,y,1.1)
S2=figure("S2","blue","jean",head="hat"); eyes(S2); [setattr(o,"location",o.location+Vector((0,-.008,.040))) for o in kids(S2["head"]) if o.name.split(".")[0] in("ha","hb")]; parent([ball("hq",(0,-.022,.10),.107,"hair2",(1,1,1),20)],S2["head"]); parent([ball("ns",(0,.114,.085),.020,"skin",(.8,1,1),12),(lambda v,f:(tube(v,f,[(x*.036,.1125-.018*x*x,.046+.016*(x*x)) for x in[-1+i/5 for i in range(11)]],.0058,8),mesh_("sm",v,f,"mouth"))[1])([],[])],S2["head"]); parent([plate("ap",[[(-.13,.62),(.13,.62),(.12,1.0),(.09,1.28),(-.09,1.28),(-.12,1.0)]],.012,"awr",(0,.155,0),.003,rot=(PI/2,0,0))],S2["root"]); pos(S2,46.75,MD,TY+.86,0,PI); neutral(S2,46.75); visible(S2["root"],S22)
MN=empty("MN"); parent([boxes("mn",[(0,0,0,.40,.20,.005,0),(0,0,.004,.37,.17,.003,1),(-.10,0,.0065,.10,.12,.002,0),(.09,.035,.0065,.12,.018,.002,2),(.09,-.005,.0065,.12,.012,.002,2),(.09,-.035,.0065,.08,.012,.002,2)],["cug","gold","signw"],0)],MN); LT=47.42
lk(MN,[(46.75,(MD+.03,TY-.05,1.14)),(46.88,(MD+.02,TY-.05,1.10)),(47.05,(MD-.10,TY-.08,.98)),(47.24,(MD+.08,TY-.02,.86)),(LT,(MD,TY-.06,TH_+.026)),(48.2,(MD,TY-.06,TH_+.026))]); rk(MN,[(46.75,(1.0,.05,0)),(46.88,(1.0,0,0)),(47.05,(.7,-.35,.1)),(47.24,(.45,.30,-.1)),(LT,(.02,0,.05)),(48.2,(.02,0,.05))]); visible(MN,S22)
hm=povhand("HMn",1,"bl1"); G=Vector((MD+.22,TY-.09,1.13)); lk(hm,[(46.75,G),(46.88,G),(47.02,G+Vector((.10,-.10,.05))),(47.35,G+Vector((.6,-1.1,-.1)))]); rk(hm,[(46.75,(0,-.25,-1.0)),(47.35,(0,-.25,-1.0))]); visible(hm,[(46.75,47.35)])
ap=inst("lap",APM[0],(0,0,0)); ap.scale=(1.25,)*3; A_=[(46.75,(.20,.36,1.10)),(47.3,(.20,.36,1.10)),(47.70,(.08,.50,1.24)),(48.2,(.07,.52,1.25))]; ar(S2,"R",A_); ar(S2,"L",[(46.75,(-.24,.30,1.02)),(48.2,(-.24,.30,1.02))]); lk(ap,[(t,(MD-p[0],TY+.86-p[1]-.03,p[2]+.075)) for t,p in A_]); visible(ap,S22); limb(S2,"head",[(46.75,(-.2,0,0)),(47.4,(-.35,0,0)),(47.75,(-.02,.10,0)),(48.2,(-.02,.12,0))])
snd("paper",47.0,.6); snd("card",LT,.9); snd("cloth",47.6,.4)
# ---------- clouds, light ----------
def cloud(x,y,z,s,seed): q=random.Random(seed); e=empty("cl",(x,y,z)); parent([ball("c",(q.uniform(-1.6,1.6)*s,q.uniform(-.3,.3)*s,q.uniform(0,.5)*s),q.uniform(.5,.9)*s,"cloud",(1.2,1,.8),14) for i in range(9)],e); return e
for i,(x,y,z,k) in enumerate(((QY-14,68,20,3.0),(QY+12,75,27,3.6),(QY-2,80,34,3.0))): visible(cloud(x,y,z,k,i),SQ)
visible(snowfall("SF6",7,10.6,-.6,2.6,170,S6,r=.012,seed=8),S6); snowfall("SF5",3,6.2,-1.2,2.4,150,S5,r=.011,seed=9); snowfall("SF4",GX-1,GX+1,.2,2.6,60,S4,r=.008,seed=10)
OUT=STREET+SQ+S22; light("SUN","sun",(-5,-7,7.5),(0,0,0),4.9,(1,.90,.76),OUT,angle=.05)
def inlight(n,x,s_,e1,c1,e2,c2,y=-1.9,z=2.9): light("AREA",n+"k",(x-1.7,y,z),(x,.5,.9),e1,c1,s_,shape="DISK",size=1.2); light("AREA",n+"f",(x+1.9,y,z-.9),(x,.5,.9),e2,c2,s_,shape="DISK",size=1.6)
inlight("mi",MT,SM,170,(1,.80,.58),70,(.55,.72,1)); light("POINT","fu",(MT-1.05,1.75,.75),(0,0,0),55,(1,.42,.12),SM,shadow_soft_size=.15)
inlight("bk",BI,BANK,125,(1,.82,.60),42,(.62,.78,1)); inlight("pr",PR,PRINT,150,(1,.86,.66),50,(.62,.78,1),y=-2.3,z=3.0)
inlight("ct",CT,S19,110,(1,.80,.60),45,(.55,.70,1),y=-2.2,z=3.2); light("SPOT","ctb",(CT+1.6,2.2,4.6),(CT-.36,.25,.8),420,(.70,.84,1),S19,spot_size=.55,spot_blend=.5,shadow_soft_size=.12)
light("AREA","ps1",(PS-1.2,-2.2,2.6),(PS,.6,1.0),70,(1,.74,.50),S20,shape="DISK",size=1.0); light("SPOT","ps2",(PS+.9,3.6,3.6),(PS,.9,.6),900,(.45,.62,1),S20,spot_size=.7,spot_blend=.5,shadow_soft_size=.1)
light("SUN","moon",(-4,-6,7),(0,0,0),1.7,(.50,.66,1),S21,angle=.06)
daylight(((0,.62,1.05),(8.25,.12,.2),(10.55,.62,1.05),(18.45,.20,.4),(24.10,.62,1.05),(25.50,.25,.4),(27.92,.62,1.05),(34.04,.20,.4),(41.46,.14,.3),(43.25,.09,.1),(45.33,.16,.10),(46.75,.62,1.05)),sky=(.42,.64,.95))
LA1=empty("LA1",(QY-.9,2.6,3.1)); LA2=empty("LA2",(8.80,WY-.2,2.72)); LA3=empty("LA3",(BI+.02,.24,1.30))
# ---------- camera ----------
B=BI
shots([
 (0,    (.0,-1.62,1.46),(.0,.60,.80),            (.0,-1.40,1.36),(.0,.60,.72)),
 (3.72, (QY-1.9,-4.6,2.3),(QY+.5,4,1.35),         (QY-.7,-4.2,1.9),(QY+.7,4,1.45)),
 (5.83, (QY-1.2,-3.2,1.35),(QY-2.1,1.0,1.00),     (QY-1.6,-2.9,1.45),(QY-2.15,1.0,1.10)),
 (8.25, (MT+.65,-2.45,2.20),(MT-.12,.6,.98),      (MT+.30,-1.95,2.05),(MT-.08,.6,.96)),
 (10.55,(GX-.36,GY-.62,1.06),(GX-.30,GY,.845),    (GX-.05,GY-1.80,1.30),(GX-.04,GY,.93)),
 (13.88,(XP+.30,-2.0,1.30),(XP,.35,1.02),         (XP+.05,-1.95,1.15),(XP,.35,.88)),
 (15.75,(8.6,-2.2,1.55),(8.85,3,1.40),            (8.80,1.12,1.86),(8.78,3,1.90)),
 (18.45,(B+.20,-3.30,1.55),(B,.3,1.20),           (B-.10,-3.05,1.60),(B-.05,.3,1.28)),
 (21.95,(B+.10,-.70,1.62),(B+.02,.0,1.00),        (B-.02,-.74,1.80),(B+.02,.08,1.00)),
 (24.10,(7.0,-3.3,1.35),(7.1,1,1.25),             (7.15,-2.7,1.45),(7.15,1,1.30)),
 (25.50,(PR+.45,-3.35,1.75),(PR-.28,.4,1.08),     (PR+.15,-3.05,1.70),(PR-.28,.4,1.10)),
 (27.04,(PR-.45,-3.0,1.95),(PR-.28,.4,1.15),      (PR-.20,-2.75,2.0),(PR-.28,.4,1.25)),
 (27.92,(9.3,-2.4,1.25),(8.95,3,2.05),            (9.1,-2.9,1.35),(8.95,3,1.95)),
 (28.75,(MX+.25,-2.5,1.55),(MX,.1,1.32),          (MX+.05,-1.95,1.50),(MX,.1,1.32)),
 (31.65,(BD-1.3,-3.0,2.25),(BD-.15,2,1.15),       (BD-.5,-2.2,2.10),(BD-.0,2,1.25)),
 (34.04,(B+.30,-1.70,2.20),(B,.35,.74),           (B+.08,-1.42,2.08),(B,.35,.84)),
 (35.42,(B+.15,-1.45,1.55),(B,.05,1.14),          (B-.02,-1.25,1.45),(B,.05,1.16)),
 (37.79,(B-.25,-2.25,1.55),(B,.2,1.24),           (B+.08,-1.95,1.55),(B,.2,1.30)),
 (39.96,(B+.25,-1.95,1.45),(B,.1,1.30),           (B+.05,-1.80,1.50),(B,.1,1.22)),
 (41.46,(CT+.55,-2.35,1.30),(CT+.02,1.5,1.62),     (CT+.32,-1.90,1.35),(CT-.02,1.5,1.68)),
 (43.25,(PS+.35,-2.6,1.45),(PS,.6,1.12),          (PS+.02,-1.65,1.45),(PS,.6,1.35)),
 (45.33,(OX+.5,-3.3,1.75),(OX,0,2.62),            (OX+.2,-2.6,1.90),(OX+.02,0,2.55)),
 (46.75,(MD,-1.62,1.42),(MD,.60,.78),             (MD,-1.40,1.36),(MD,.60,.84)),
],END)
cut_holds(C_[1:-1])
S.render.resolution_x,S.render.resolution_y=720,1280
finish(END,{"SW":(LA1,(0,0,0)),"ST":(LA2,(0,0,0)),"EU":(LA3,(0,0,0))},exposure=.05)
