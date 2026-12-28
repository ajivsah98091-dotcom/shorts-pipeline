"""mythical_Minds 2: gold can't lift him, one leaf can. The balance stands on a terrace above the sea at x=0 (everybody seen from behind, sea = +y).
x=-40 gate at sunset, x=-300 Dwarka from the sea, x=60 treasury, x=120 corridor, x=200 tulsi courtyard."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
from nature3d import *
from myth3d import *
import lib3d,myth3d,nature3d
visible=lib3d.visible=myth3d.visible=nature3d.visible=visible_j
END=39.25; q=random.Random(4); GX,DX,TX,CX,BX=-40,-300,60,120,200
c=[0,3.42,4.72,5.86,7.57,10.12,11.60,13.06,15.26,16.15,17.12,18.62,19.77,21.04,23.40,25.02,26.04,27.10,28.03,29.25,30.93,32.40,33.42,34.42,35.32,37.25]
HK,H2,CT,KS,NA,GT,SA,TR,NK,CR,PO,FU,FL,CO,RU,OFF,TU,PL,PR,PU,UP,WD,BM,TOP_,PRD,LAST=c; CUTS_=c[1:]
DAYA=[(0,CT)]; DAYB=[(KS,GT),(NK,CO)]; DUSK=[(RU,TU),(PU,40)]; TERR=[(0,CT),(KS,GT),(NK,CO),(RU,TU),(PU,40)]
def ss(u): u=max(0,min(1,u)); return u*u*(3-2*u)
def kf(o,t,**k):
    for p,v in k.items(): setattr(o,p,v); o.keyframe_insert(p,frame=1+t*FPS)
# ========== sea ==========
ocean("ocean",(.006,.10,.13)); W4=math.pi/2
def pw(x,y,t): return .22*math.sin(.35*x+W4*t)+.16*math.sin(.5*y-.2*x+W4*t+1)+.07*math.sin(1.1*x+.8*y+2*W4*t)
def sheet(name,cx,x0,x1,n,m,y0,y1,z,p=2.4):
    X=[x0+(x1-x0)*i/n for i in range(n+1)]; Y=[y0+(y1-y0)*(j/m)**p for j in range(m+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]
    P=lambda t:[(cx+x*(1+max(0,y-10)*.05),y,z+pw(x,y,t)*max(0,1-y/160)) for y in Y for x in X]; me=bpy.data.meshes.new(name); me.from_pydata(P(0),[],f); o=link(bpy.data.objects.new(name,me),"ocean"); smooth(o); o.shape_key_add(name="b")
    for i in range(1,16):
        k=o.shape_key_add(name="w%d"%i); [setattr(d,"co",v) for d,v in zip(k.data,P(i*.25))]
        for v,t in((0,(i-1)*.25),(1,i*.25),(0,(i+1)*.25)): k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
        k.value=0; k.keyframe_insert("value",frame=1+4*FPS); k.keyframe_insert("value",frame=1)
    for fc in fcurves(o.data.shape_keys):
        for kp in fc.keyframe_points: kp.interpolation="LINEAR"
        fc.modifiers.new("CYCLES")
    return o
visible(sheet("SEA",0,-26,26,90,90,5,1500,-5),TERR); visible(sheet("SEAG",GX,-20,20,60,60,9,1500,-3),[(GT,SA)]); visible(sheet("SEAD",DX,-40,40,110,110,-60,1500,0,1.6),[(CT,KS)])
# ========== stone things ==========
bump(m_("tA",(.46,.25,.14),.40),25,.12); bump(m_("tB_",(.62,.42,.25),.40),25,.12); m_("inlay",(.40,.09,.05),.4); bump(m_("rose",(.56,.25,.14),.85),24,.25); bump(m_("twall",(.045,.10,.12),.85),24,.2); bump(m_("warmw",(.70,.40,.24),.9),24,.2); bump(m_("nightw",(.46,.30,.24),.9),24,.2); fabric_("rope_",(.5,.36,.2))
def column(x,y,h,r,z=0,m="dstone"):
    L_=[(r*1.55,0),(r*1.55,.10),(r*1.35,.12),(r*1.42,.20),(r*1.15,.26),(r*1.0,.34)]
    n=26
    for i in range(n+1): t=i/n; L_.append((r*(1.0-.10*t)*(1+(.035 if i%2 else 0)),.34+(h-1.0)*t))
    L_+=[(r*1.15,h-.62),(r*1.0,h-.56),(r*1.35,h-.38),(r*1.7,h-.22),(r*1.75,h-.14),(r*1.75,h)]
    return [lathe("col",L_,m,(x,y,z),n=28),lathe("cg",[(r*.97,h-.72),(r*1.10,h-.70),(r*1.10,h-.66),(r*.97,h-.64)],"goldm",(x,y,z),n=28),lathe("cg",[(r*1.05,.30),(r*1.16,.32),(r*1.16,.36),(r*1.02,.38)],"goldm",(x,y,z),n=28)]
def archplate(x,y,w,h0,rise,W,H,m,th=.34,cusps=7,z=0):
    """wall with a pointed, cusped opening of half width w"""
    P=[]
    for i in range(121):
        u=-1+i/60; a=abs(u); base=h0+rise*(1-a**2.2)**.62+(.10 if a<.02 else 0); P.append((w*u,base-.10*abs(math.sin(math.pi*cusps*(u+1)/2))**.8*(1 if a<.97 else 0)))
    out=[(-W,z),(-w,z)]+P+[(w,z),(W,z),(W,H),(-W,H)]; o=plate("arch",[out],th,m,(x,y,0),.012,rot=(math.pi/2,0,0)); rim=curve("ar",[(x+a,y-th/2-.01,b) for a,b in P],.028,"goldm"); return [o,rim]
def garland(p,r,sag,n=26,m="marig"):
    a,b=Vector(p),Vector(r); return [ball("mg",tuple(a+(b-a)*(i/n)+Vector((0,0,-sag*4*(i/n)*(1-i/n)))),.052,m if i%5 else "petal",seg=8) for i in range(n+1)]
T=[]
# floor: big tiles, a round inlay under the balance
L_=[]; 
for i in range(-9,10):
    for j in range(-11,6): L_.append((i*.9,j*.9,-.03,.888,.888,.06,(i+j)%2))
T.append(boxes("floor",L_,["tA","tB_"],.008)); T.append(cyl("in1",(0,0,.002),2.35,.012,"inlay",n=96,bev=.003)); T.append(cyl("in2",(0,0,.004),2.22,.012,"tB_",n=96,bev=.003)); T.append(cyl("in3",(0,0,.006),1.98,.012,"inlay",n=96,bev=.003)); T.append(cyl("in4",(0,0,.008),1.93,.012,"tB_",n=96,bev=.003))
FZ=.014
T+=archplate(0,3.0,2.35,3.0,1.75,9,9.5,"rose",.5); T+=column(-2.72,2.45,4.4,.24)+column(2.72,2.45,4.4,.24)
for s in(-1,1): T+=garland((s*2.35,2.62,3.75),(s*.75,2.62,4.62),.35)+garland((s*2.42,2.62,3.75),(s*2.30,2.62,2.0),.0,14)
T.append(box("rail",(0,3.55,.92),(9,.26,.12),"dstone2",.03)); T.append(box("railb",(0,3.55,.08),(9,.30,.16),"dstone2",.03)); T+=[lathe("bal",[(.07,0),(.075,.06),(.05,.10),(.10,.30),(.055,.52),(.075,.60),(.075,.70)],"dstone",(-2.3+i*.24,3.55,.16),n=16) for i in range(20)]
for o in T: visible(o,TERR)
# ships far out
def ship(x,y,z,s,spans,dx=0,sail="cream"):
    e=empty("sh"); hull=[]; 
    for j in range(13): t=j/12; w=.62*math.sin(math.pi*(.08+.86*t))**.7; zz=.55*(2*t-1)**2; hull.append([(4.4*(t-.5),w*u,.95*(abs(u)**2.2)+zz+.0*u) for u in[-1+i/5 for i in range(11)]])
    P=[strip_mesh("hu",hull,"bowm",.08),cyl("ma",(.1,0,2.5),.05,4.2,"bowm",n=10,bev=0),strip_mesh("sa",[[(.1+(-1.35+2.7*u)*(1-.12*w),-.10-.55*math.sin(math.pi*u)*math.sin(math.pi*(.15+.7*w)),1.35+2.7*w) for u in[i/10 for i in range(11)]] for w in[j/8 for j in range(9)]],sail,.03),strip_mesh("fl",[[(.1+.8*u,.08*math.sin(u*6),4.55-.3*w*(1-u)) for u in[i/6 for i in range(7)]] for w in(0,1)],"saffron",.01)]
    parent(P,e); e.scale=(s,)*3
    for a,b in spans:
        for i in range(9): t=a+(b-.06-a)*i/8; kf(e,t,location=(x+dx*(t-a),y,z+.10*s*math.sin(W4*t+x)),rotation_euler=(.04*math.sin(W4*t+x),.03*math.cos(W4*t),0))
    visible(e,spans); return e
ship(-7,46,-5.12,1.5,TERR,.25); ship(5.5,70,-5.15,1.8,TERR,-.2,"saffron"); ship(15,110,-5.18,2.0,TERR,-.2)
# ========== the balance ==========
HB,AL,LC=2.72,1.15,2.085; A=math.asin(.53/AL)
lp=[(.42,0),(.44,.05),(.40,.08),(.42,.13),(.30,.18),(.33,.24),(.16,.30),(.10,.38)]+[(.082+(.012 if i%2 else 0),.42+.085*i) for i in range(22)]+[(.10,2.30),(.14,2.36),(.10,2.42),(.085,2.60),(.10,2.80),(.06,2.86)]
BAL=[lathe("pi",lp,"bowm",(0,.0,FZ)),lathe("pb",[(.425,.045),(.455,.055),(.455,.08),(.41,.09)],"goldm",(0,0,FZ)),lathe("pb",[(.10,1.18),(.125,1.21),(.125,1.29),(.10,1.32)],"goldm",(0,0,FZ)),lathe("pb",[(.12,2.33),(.155,2.36),(.12,2.40)],"goldm",(0,0,FZ)),lathe("ka",[(.05,2.82),(.10,2.86),(.115,2.93),(.07,3.0),(.035,3.03),(.05,3.07),(.02,3.12),(.004,3.20)],"goldm",(0,0,FZ)),cyl("ax",(0,-.0,HB),.055,.30,"goldm",rot=(math.pi/2,0,0))]
[visible(o,TERR) for o in BAL]
BE=empty("BE",(0,0,HB)); bp=[(.010,-1.25),(.030,-1.235),(.022,-1.20),(.040,-1.17),(.040,-1.13),(.026,-1.10)]+[(.030+.030*(i/10),-1.08+.0978*i) for i in range(11)]; bp+= [(r,-z) for r,z in bp[::-1]]
parent([lathe("bm",bp,"goldm",n=28,rot=(0,math.pi/2,0)),lathe("bd",[(.05,-.05),(.13,-.045),(.15,0),(.13,.045),(.05,.05)],"goldm",(0,-.03,0),rot=(math.pi/2,0,0)),lathe("be2",[(.02,-.085),(.085,-.08),(.09,-.07),(.02,-.065)],"dred",(0,-.02,0),rot=(math.pi/2,0,0)),lathe("nd",[(.012,0),(.020,.03),(.012,.20),(.002,.34)],"goldm",(0,-.10,.02))]+[ball("bb",(s*AL,0,-.045),.030,"goldm") for s in(-1,1)],BE); visible(BE,TERR)
CM=chainmesh(2.10); PANP=[(.004,-.100),(.25,-.095),(.42,-.075),(.54,-.035),(.60,.03),(.622,.085),(.640,.090),(.640,.075),(.618,.02),(.555,-.050),(.43,-.092),(.25,-.112),(.10,-.118),(.004,-.118)]
PN_={}
def ring_(prof,m): return strip_mesh("ring",[[(r*math.cos(a),r*math.sin(a),z) for a in[2*math.pi*i/72 for i in range(73)]] for r,z in prof],m,0)
for k in("L","R"):
    h=empty("HG"+k); pe=empty("PAN"+k); ch=[]
    for i in range(4):
        a=math.pi/4+i*math.pi/2; o=bpy.data.objects.new("ch",CM); C.objects.link(o); d=Vector((.615*math.cos(a),.615*math.sin(a),-LC+.085)); o.rotation_mode="QUATERNION"; o.rotation_quaternion=(-d).to_track_quat("Z","Y"); o.scale=(1,1,d.length/2.10); o.parent=h; ch.append((o,a))
    parent([lathe("pan",PANP,"goldm" if k=="R" else "goldm",n=64),ring_([(.640,.062),(.656,.070),(.656,.098),(.640,.106)],"bronze")]+[ring_([(r_-.010,z_),(r_,z_+.007),(r_+.010,z_)],"bronze") for r_,z_ in((.13,-.098),(.40,-.079),(.565,-.010))]+[plate("pt",[[(.030*math.sin(j_*math.pi/16),.155+.20*j_/16) for j_ in range(17)]+[(-.030*math.sin(j_*math.pi/16),.155+.20*j_/16) for j_ in range(16,-1,-1)]],.006,"bronze",(0,0,-.0935),.001,rot=(.045,0,i_*math.pi/8)) for i_ in range(16)],pe); r=lathe("hk",[(.012,-.05),(.030,-.03),(.030,.01),(.010,.03)],"goldm",(0,0,0),n=16); r.parent=h; PN_[k]=(h,pe,ch); visible(h,TERR); visible(pe,TERR)
def wob(t,t0,a,w=7.5,d=2.2): return a*math.exp(-d*(t-t0))*math.sin(w*(t-t0)) if t>t0 else 0
def theta(t):
    """positive = the left pan (gold, leaf) is up, Krishna's pan stands on the floor"""
    if t<CT:
        u=max(0,min(1,(t-2.60)/.52)); return A*(1-1.90*ss(u))+wob(t,3.12,-.045)
    if t<NA: return A-.115*(1-ss((t-KS)/.62)) if t>=KS else A
    if t<UP: return A
    u=max(0,min(1,(t-31.52)/.80)); return A*(1-1.84*ss(u))+wob(t,32.32,-.030,5,1.3)
tip1=lambda t:.98*(ss((t-1.02)/.26)-ss((t-1.62)/.35)); tip2=lambda t:.98*(ss((t-(OFF+.02))/.30)-ss((t-(OFF+.78))/.2)) if t>=OFF else 0
def tip(t): return tip1(t) if t<CT else tip2(t) if t<TU else 0
def panpos(k,t):
    s=-1 if k=="L" else 1; a=theta(t); return Vector((s*AL*math.cos(a),0,HB-s*AL*math.sin(a)*1.0-LC-.045 if False else HB+(-s)*AL*math.sin(a)-LC))
for f in range(1,int(END*FPS)+3):
    t=(f-1)/FPS; a=theta(t); BE.rotation_euler=(0,a,0); BE.keyframe_insert("rotation_euler",frame=f); tp=tip(t)
    for k in("L","R"):
        h,pe,ch=PN_[k]; p=panpos(k,t); h.location=p+Vector((0,0,LC-.045)); h.keyframe_insert("location",frame=f); pe.location=p; pe.keyframe_insert("location",frame=f)
        if k=="L":
            pe.rotation_euler=(tp,0,0); pe.keyframe_insert("rotation_euler",frame=f)
            if tp>0 or f in(1,fr(NK),fr(OFF),fr(TU)) or tip(t-1/FPS)>0:
                for o,al in ch: d=Euler((tp,0,0)).to_matrix()@Vector((.615*math.cos(al),.615*math.sin(al),.085))-Vector((0,0,LC-.045)); o.rotation_quaternion=(-d).to_track_quat("Z","Y"); o.scale=(1,1,d.length/2.10); o.keyframe_insert("rotation_quaternion",frame=f); o.keyframe_insert("scale",frame=f)
# Krishna on his cushion
KR=krishna("KR",True); KR["root"].parent=PN_["R"][1]; KR["root"].location=(0,-.02,.045); KR["root"].rotation_euler=(0,0,-.10); cu=lathe("cu",[(.30,-.098),(.42,-.085),(.46,-.03),(.43,.03),(.30,.055),(.004,.050)],"sariR",n=56); cu.parent=PN_["R"][1]; cg=lathe("cu2",[(.455,-.040),(.468,-.030),(.455,-.020)],"goldm",n=56); cg.parent=PN_["R"][1]; [visible(o,TERR) for o in(KR["root"],cu,cg)]
fe=KR["feather"]; r0=tuple(fe.rotation_euler)
for f in range(1,int(END*FPS)+3,4): t=(f-1)/FPS; fe.rotation_euler=(r0[0]+.05*math.sin(t*2.6),r0[1]+.06*math.sin(t*2.1+1),r0[2]); fe.keyframe_insert("rotation_euler",frame=f)
def nod(g,L): rk(g["head"],[(t,(x,0,z)) for t,x,z in L])
nod(KR,[(0,0,0),(1.2,0,.45),(2.2,0,.45),(2.7,.04,.30),(H2,-.06,.1),(KS,.0,0),(6.8,.0,-.18),(NA,0,.3),(9.2,0,.45),(GT-.1,0,.5),(FU,0,.25),(FL-.1,0,.55),(RU,0,-.2),(24.8,0,-.5),(UP,.05,.1),(31.5,.0,.1),(32.2,-.10,0),(WD,-.05,.1),(BM-.1,-.02,.3),(LAST,0,.35),(38.9,.02,.5)])
# ========== the gold ==========
m=M["goldcore"]=mat("goldcore",(1.0,.58,.12),.3,Metallic=1.0); N,LL=nodes(m); tc=N.new("ShaderNodeTexCoord"); vo=N.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=13; LL(tc.outputs["Object"],vo.inputs["Vector"]); bp_=N.new("ShaderNodeBump"); bp_.inputs["Distance"].default_value=.05; bp_.inputs["Strength"].default_value=1; LL(vo.outputs["Distance"],bp_.inputs["Height"]); bp_.invert=True; LL(bp_.outputs[0],N["Principled BSDF"].inputs["Normal"])
MH,MR=.96,.58; hz=lambda r:-.07+MH*(1-min(1,r/MR)**1.22)
def corerows(top): return [[(r*math.cos(a)*(1+.05*math.sin(3*a+1)),r*math.sin(a)*(1+.05*math.cos(2*a)),min(top,hz(r)-.045)) for a in[2*math.pi*i/40 for i in range(41)]] for r in[.50*(1-j/24) for j in range(25)]]
CORE=strip_mesh("CORE",corerows(9),"goldcore",0); CORE.shape_key_add(name="b"); k_=CORE.shape_key_add(name="low"); [setattr(d,"co",p) for d,p in zip(k_.data,[p for r in corerows(-.045) for p in r])]
FC=Vector((-1.15,-1.72,FZ)); FRX,FRY,FH=1.0,.66,.25; fz=lambda r:FH*(1-min(1,r)**1.25)
IT=[]
def tangent(a,sl,j): return (Euler((0,sl,a)).to_matrix()@Euler((q.uniform(-j,j),q.uniform(-j,j),q.uniform(0,6.28))).to_matrix()).to_quaternion()
def floorspot(k,top=False):
    b=q.uniform(0,2*math.pi); r=q.random()**.5*(1.0 if q.random()<.86 or k!="coin" else 1.75)
    if top: r*=.25
    x,y=FC.x+FRX*r*math.cos(b),FC.y+FRY*r*math.sin(b)
    if y>-.90 and x<-.30: y=-.90-q.uniform(0,.3)
    r=math.hypot((x-FC.x)/FRX,(y-FC.y)/FRY); H_={"coin":.012,"pot":.09,"crown":.05,"cup":.05,"bangle":.01,"bar":.02,"neck":.02}[k]; sl=.45 if r<1 else 0; rot=tangent(math.atan2(y-FC.y,x-FC.x),sl,.25 if r<1 else .02)
    if k in("pot","cup") : rot=(Euler((math.pi/2*q.uniform(.75,1.05),0,q.uniform(0,6.28)))).to_quaternion(); H_=.115 if k=="pot" else .062
    return Vector((x,y,FZ+fz(r)+H_)),rot
PZ_=lambda r:next((z0+(z1-z0)*(r-r0)/(r1-r0) for (r0,z0),(r1,z1) in zip(PANP[:6],PANP[1:6]) if r0<=r<=r1),.05)
def item(k,r,a,lift=.0,rot=None,s=1.0):
    r=min(r,.525 if k in("coin","bangle") else .45); p=Vector((r*math.cos(a),r*math.sin(a),max(hz(r)+lift,PZ_(r)+{"coin":.038,"bangle":.045,"bar":.07,"neck":.05,"pot":.125,"cup":.095,"crown":.08}[k]))); sl=math.atan2(MH*1.22/MR*(max(.05,r/MR))**.22,1); w=rot or tangent(a,sl,.35); o=bpy.data.objects.new("G"+k,gold_piece(k)); C.objects.link(o); o.rotation_mode="QUATERNION"; o.scale=(s,)*3; IT.append(dict(o=o,k=k,p=p,q=w,r=r,h=hz(r))); return IT[-1]
upq=lambda j=.2:Euler((q.uniform(-j,j),q.uniform(-j,j),q.uniform(0,6.28))).to_quaternion()
for n_,r in((7,.44),(5,.30),(4,.19),(2,.09)):
    for i in range(n_): item("pot",r,2*math.pi*i/n_+r*7,-.012,upq(.45),.92)
for i in range(380): r=MR*(q.random()**.58); item("coin",r,q.uniform(0,6.283),q.uniform(.015,.045))
for i in range(12): item("bar",MR*q.uniform(.35,.95),q.uniform(0,6.28),.02)
for i in range(9): item("cup",MR*q.uniform(.35,.85),q.uniform(0,6.28),.05,upq(.7))
for i in range(22): item("bangle",MR*q.uniform(.2,.95),q.uniform(0,6.28),.02)
for i in range(7): item("neck",MR*q.uniform(.45,.80),i*.9+.3,.028)
for r,a in((.40,-1.0),(.42,-2.3),(.22,-1.55),(.36,.3)): item("crown",r,a,.075,upq(.3),1.0)
TOPC=item("crown",.0,0,.10,upq(.05),1.15)
PILE=None
def pv(p,t): return panpos("L",t)+Euler((tip(t),0,0)).to_matrix()@p
from mathutils import Quaternion
GSP=[(0,CT),(NK,CO),(RU,TU),(PU,40)]; G2=[(0,CT),(PO,CO),(RU,TU),(PU,40)]
CORE.rotation_mode="XYZ"
def dump(T0,seed):
    """the pan tips, everything slides over the front rim and lies on the floor"""
    r_=random.Random(seed)
    for d in IT:
        o=d["o"]; fr_=(d["p"].y+MR)/(2*MR); ts=T0+.10+.42*fr_*(.75+.5*r_.random())+.12*(1-d["h"]/MH)*r_.random(); D=r_.uniform(.40,.56); p1,q1=d["f"],d["fq"]; f0=fr(T0); fs=max(f0+1,fr(ts)); ts=(fs-1)/FPS
        for f in range(f0,fs+1): t=(f-1)/FPS; o.location=pv(d["p"],t); o.rotation_quaternion=Euler((tip(t),0,0)).to_quaternion()@d["q"]; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_quaternion",frame=f)
        p0=o.location.copy(); q0=o.rotation_quaternion.copy(); ax=Vector((r_.uniform(-1,1),r_.uniform(-1,1),r_.uniform(-1,1))).normalized(); n_=int(math.ceil(D*FPS)); vz=(p1.z-p0.z+4.905*D*D)/D; tu=r_.choice((1,1,2))*2*math.pi
        for i in range(1,n_+1):
            u=i/n_; t=u*D; o.location=(p0.x+(p1.x-p0.x)*u,p0.y+(p1.y-p0.y)*u,p0.z+vz*t-4.905*t*t); o.rotation_quaternion=q0.slerp(q1,u)@Quaternion(ax,tu*u); o.keyframe_insert("location",frame=fs+i); o.keyframe_insert("rotation_quaternion",frame=fs+i)
        d["land"]=(fs+n_-1)/FPS
    f0=fr(T0); 
    for f in range(f0,fr(T0+.36)+1): t=(f-1)/FPS; CORE.location=pv(Vector((0,0,0)),t); CORE.rotation_euler=(tip(t),0,0); CORE.scale=(1,1,1); [CORE.keyframe_insert(p,frame=f) for p in("location","rotation_euler","scale")]
    p0=CORE.location.copy(); n_=11; f1=fr(T0+.36)
    for i in range(1,n_+1): u=i/n_; CORE.location=(p0.x+(FC.x-p0.x)*u,p0.y+(FC.y-p0.y)*u,p0.z+(.0-p0.z)*(u**1.7)+.02); CORE.rotation_euler=(tip(T0+.36)*(1-u),0,0); s=.8+.2*u; CORE.scale=(1+(FRX/MR*.93-1)*u,1+(FRY/MR*.93-1)*u,(1-u)*.8+u*FH/MH*.93); [CORE.keyframe_insert(p,frame=f1+i) for p in("location","rotation_euler","scale")]
for d in IT: d["f"],d["fq"]=floorspot(d["k"],d is TOPC)
# hook: the last crown lands on top, nothing moves
o=TOPC["o"]; 
for d in IT:
    if d is TOPC: continue
    kf(d["o"],0,location=pv(d["p"],0),rotation_quaternion=d["q"])
for f in range(1,9): t=(f-1)/FPS; z=max(0,.62*(1-(t/.25)**2)) if t<.25 else .04*max(0,math.sin((t-.25)*31)) if t<.35 else 0; o.location=pv(TOPC["p"],0)+Vector((0,0,z)); o.rotation_quaternion=TOPC["q"]; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_quaternion",frame=f)
kf(CORE,0,location=pv(Vector((0,0,0)),0),rotation_euler=(0,0,0),scale=(1,1,1)); kf(k_,0,value=0)
dump(1.0,1)
# the filling
VS=[d for d in IT]
for d in IT:   # what lies there already, what comes with the big pour
    o=d["o"]; b=pv(d["p"],PO)
    if d["h"]<.22: kf(o,NK,location=b,rotation_quaternion=d["q"]); d["in"]=NK
    else:
        u=(d["h"]-.22)/(MH-.22); ta=PO+.14+1.12*min(1,max(0,u*.86+q.uniform(-.07,.09))); 
        if d is TOPC: ta=18.42
        d["in"]=ta; D=.34; n_=9; st=Vector((-1.10+q.uniform(-.10,.10),-.02+q.uniform(-.16,.16),3.26)); ax=Vector((q.uniform(-1,1),q.uniform(-1,1),.3)).normalized(); f1=fr(ta); kf(o,NK,location=(-1.1,0,14),rotation_quaternion=d["q"]); o.location=(-1.1,0,14); o.keyframe_insert("location",frame=f1-n_-1)
        for i in range(n_+1): w=i/n_; o.location=(st.x+(b.x-st.x)*w,st.y+(b.y-st.y)*w,st.z+(b.z-st.z)*(.35*w+.65*w*w)); o.rotation_quaternion=d["q"]@Quaternion(ax,(1-w)*5); o.keyframe_insert("location",frame=f1-n_+i); o.keyframe_insert("rotation_quaternion",frame=f1-n_+i)
        for fc in fcurves(o):
            for kp in fc.keyframe_points:
                if fr(NK)-.5<=kp.co.x<=f1-n_-.5: kp.interpolation="CONSTANT"
kf(CORE,NK,location=pv(Vector((0,0,0)),NK),rotation_euler=(0,0,0),scale=(1,1,1)); [kf(k_,t_,value=v_) for t_,v_ in((NK,.80),(CR-.05,.80),(CR,.66),(PO,.66),(PO+1.3,0))]
for fc in fcurves(CORE.data.shape_keys):
    for kp in fc.keyframe_points: kp.interpolation="LINEAR"
dump(OFF,2)
for d in IT: visible(d["o"],[(0,CT),(PO,CO),(RU,TU),(PU,40)] if d["h"]>=.22 else [(0,CT),(NK,CO),(RU,TU),(PU,40)])
visible(CORE,GSP)
# loose pieces of the two close shots
sf=lambda r,v:max((1-v)*(hz(r)-.045)-v*.045,PZ_(r)+.005)
def loose(k,x,y,z,t_in,span,rot=None,s=1.0,h=.9,zz=None):
    o=bpy.data.objects.new("Q"+k,gold_piece(k)); C.objects.link(o); o.scale=(s,)*3; b=pv(Vector((x,y,z)),PO); rot=rot or (q.uniform(-.25,.25),q.uniform(-.25,.25),q.uniform(0,6.28))
    if t_in is None: o.location=b; o.rotation_euler=rot
    else:
        for i in range(8): w=i/7; kf(o,t_in-.30+.30*w,location=b+Vector((0,0,h*(1-w*w))),rotation_euler=(rot[0]+1.2*(1-w),rot[1]-.8*(1-w),rot[2]+1.5*(1-w)))
        kf(o,t_in+.07,location=b+Vector((0,0,.018))); kf(o,t_in+.14,location=b)
    visible(o,[(max(span[0],(t_in or 0)-.30),span[1])]); return o
for i in range(120): r=.50*q.random()**.5; a=q.uniform(0,6.28); loose("coin",r*math.cos(a),r*math.sin(a),sf(r,.80)+.012+q.uniform(0,.016),None,(NK,CR))
for i in range(150): r=.46*q.random()**.5; a=q.uniform(0,6.28); loose("coin",r*math.cos(a),r*math.sin(a),sf(r,.66)+.012+q.uniform(0,.016),None,(CR,PO))
for (x,y,t,rz) in((-.16,-.24,15.52,.2),(.20,-.20,15.76,1.0),(.02,.08,15.98,-.5)): loose("neck",x,y,sf(math.hypot(x,y),.80)+.055,t,(NK,CR),(.12,.05,rz),1.25,.9); snd("chain",t,.75,pitch=1.5); snd("coins",t+.02,.5,pitch=1.1)
for i,(x,y,rz) in enumerate(((-.27,.02,.3),(.24,.10,1.0),(.02,-.10,2.0))): loose("neck",x,y,sf(math.hypot(x,y),.66)+.050,None,(CR,PO),(.08,.05,rz),1.2)
for (x,y,t,s) in((-.22,-.16,16.42,1.35),(.24,-.12,16.68,1.25),(.02,.12,16.93,1.5)): loose("crown",x,y,sf(math.hypot(x,y),.66)+.085,t,(CR,PO),(.06*q.choice((-1,1)),.05,q.uniform(0,6)),s,1.0); snd("metal_heavy",t,.8,pitch=1.15); snd("coins_hit",t+.02,.6)
snd("coins",.24,.6); snd("metal",.25,.9,pitch=1.1); snd("creak",.45,.4,pitch=.7); snd("coins_hit",1.42,1.0); snd("coin_bag",1.50,.8); snd("coins_hit",1.68,1.2,pitch=.85); snd("coins",1.95,.6,pitch=.9)
# ========== the leaf ==========
LF=tulsi_leaf(.25,"LF")
for f in range(fr(1.30),fr(CT)+1):
    t=(f-1)/FPS; u=min(1,(t-1.30)/1.25); w=1-u; rest=panpos("L",t)+(Vector((-.22,-.22,-.030)) if t<H2 else Vector((-.15,-.12,-.050))); sw=w**.6
    LF.location=(rest.x+.34*math.sin(u*9.5)*sw,rest.y-.05*sw,rest.z+(1.75*(w**.9))+.10*abs(math.sin(u*9.5))*sw); LF.scale=(2.3,)*3 if t<H2 else (1.45,)*3; LF.keyframe_insert("scale",frame=f); LF.rotation_euler=(.22+(.95+.35*math.sin(u*9.5+.6))*min(1,sw*1.6),.75*math.cos(u*9.5)*sw,-.95+.6*w); [LF.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
snd("leaves",2.56,.9,pitch=1.2); snd("creak",2.64,1.1,pitch=.8); snd("chain",2.72,.8,pitch=.8); snd("metal_plate_heavy",3.12,.9,pitch=.7); snd("chain",3.55,.4,pitch=.9); snd("wave",4.0,.5)
def leafrest(t): return panpos("L",t)+Vector((-.10,-.10,-.050))
DROP=30.42
for f in range(fr(DROP),fr(END)+2):
    t=(f-1)/FPS; u=min(1,(t-DROP)/.34); w=1-u; b=leafrest(t); z=1.0*0+.30*(1-u*u); br=.0
    if t>=38.15: v=t-38.15; br=.42*math.sin(v*6.5)*math.exp(-.7*v)*min(1,v*5)
    p0=leafrest(DROP)+Vector((-.03+.09,.02-.17,.42-.055)); LF.location=(b.x+(p0.x-b.x)*w,b.y+(p0.y-b.y)*w,b.z+(p0.z-b.z)*(1-u*u)+max(0,br)*.03); LF.rotation_euler=(.18-.43*w+max(0,br)*.55,.35*w*math.sin(u*7)+br*.5,-.75+3.30*w+br*.35); [LF.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
kf(LF,PU,scale=(1.25,)*3); visible(LF,[(1.30,CT),(PU,40)]); snd("leaves",DROP+.33,.9,pitch=1.2)
# ========== people ==========
SB=lady("SAT","sariM","goldp","blouseG",False,True); RK=lady("RUK","sariC","bordR","bordR",True,False); NR=narada("NAR"); K2=krishna("KW",False)
def arm(g,t,k,s,e): rk(g["sh"+k],[(t,s)]); rk(g["el"+k],[(t,(e,0,0))])
def legs0(g,t): [rk(g[a+b],[(t,(0,0,0))]) for a in("hip","kn") for b in("L","R")]
RS,RN,RR,RK2=SB["root"],NR["root"],RK["root"],K2["root"]
def st(g,t,x,y,rz,z=FZ): kf(g["root"],t,location=(x,y,z),rotation_euler=(0,0,rz))
# 4.7 Dwarka from the sea
DW=dwarka("DW",DX,75,1.0); visible(DW,[(CT,KS)]); ship(DX-7.5,30,-.30,2.1,[(CT,KS)],1.6,"saffron"); ship(DX+9,46,-.28,1.9,[(CT,KS)],-1.2); isl=terrain("isl",DX,95,190,60,70,lambda a,b,N_:-1.5+5*max(0,1-((a-DX)/95)**2-((b-95)/30)**2)+.8*N_.noise((a*.1,b*.1,2)),"foli2"); visible(isl,[(CT,KS)]); snd("wave",4.85,.6); snd("seagull",5.15,.45)
# 5.9 his pan sets down
snd("chain",5.95,.7,pitch=.8); snd("thud",6.46,1.3,pitch=.6); snd("metal_plate_heavy",6.46,.6,pitch=.6); snd("creak",6.62,.5,pitch=.7)
# 7.6 Narada and the bet
st(NR,NA,-.10,-2.75,-.30); legs0(NR,NA); rk(NR["shL"],[(NA,(.55,.10,0))]); rk(NR["elL"],[(NA,(1.35,0,0))]); rk(NR["shR"],[(NA,(.75,-.15,0)),(8.0,(.75,-.15,0)),(8.45,(.95,-.10,0)),(9.35,(.95,-.1,0)),(9.75,(2.15,-.62,0)),(GT-.06,(2.10,-.60,0))]); rk(NR["elR"],[(NA,(1.5,0,0)),(9.35,(1.4,0,0)),(9.75,(.25,0,0)),(GT-.06,(.28,0,0))]); nod(NR,[(NA,0,-.5),(8.5,0,-.55),(9.3,0,-.4),(9.8,-.10,.42),(GT-.06,-.10,.45)])
for t in(7.75,8.05,8.35): snd("wood_light",t,.7,pitch=1.4); snd("coin",t+.01,.3,pitch=1.6)
snd("cloth",9.55,.6); snd("wave",9.9,.4)
# 10.1 or else: he walks away behind Narada
for g,x,y0,ph in((NR,GX-.62,1.5,0),(K2,GX+.55,.1,1.2)): walk(g,GT,SA,(x,y0),(x*1.0+(.12 if g is NR else -.08),y0+1.45),FZ*0,step="step_stone",vol=.6,seen=(GT,SA-.05),ph0=ph)
rk(NR["shR"],[(GT,(.8,-.1,0)),(SA-.06,(.8,-.1,0))]); rk(NR["elR"],[(GT,(1.3,0,0)),(SA-.06,(1.3,0,0))]); rk(NR["shL"],[(GT,(.5,.1,0)),(SA-.06,(.5,.1,0))]); nod(NR,[(GT,0,-.35),(SA-.06,0,-.1)]); nod(K2,[(GT,0,0),(SA-.06,.06,.1)])
fl_=boxes("gf",[(GX+i*.9,j*.9,-.03,.888,.888,.06,(i+j)%2) for i in range(-5,6) for j in range(-7,12)],["tA","tB_"],.008); GA=[fl_]+archplate(GX,4.6,1.75,2.6,1.7,7,7,"rose",.6); [visible(o,[(GT,SA)]) for o in GA]
# ---------- 11.6 the treasury ----------
def chest(name,s=1.0,m="bowm"):
    e=empty(name); P=[box("cb",(0,0,.17),(.62,.40,.34),m,.012)]+[box("bn",(x,0,.17),(.045,.412,.352),"goldm",.006) for x in(-.24,0,.24)]+[box("br",(0,0,.325),(.64,.42,.03),"goldm",.006)]; lid=empty(name+"L",(0,.20,.34)); a=[math.pi*i/14 for i in range(15)]
    P2=[strip_mesh("li",[[(x,-.20+.20*math.cos(b),.16*math.sin(b)) for b in a] for x in(-.31,-.1,.1,.31)],m,.02)]+[strip_mesh("lb",[[(x+w,-.20+.206*math.cos(b),.166*math.sin(b)) for b in a] for w in(-.022,.022)],"goldm",.012) for x in(-.24,0,.24)]+[lathe("lk",[(.005,0),(.04,.005),(.04,.02),(.005,.025)],"goldm",(0,-.415,.0),rot=(math.pi/2,0,0),n=20)]; parent(P2,lid); parent(P+[lid],e); e.scale=(s,)*3; return e,lid
r=empty("pl"); 
def pilemesh(n,seed,R0,H0):
    qq=random.Random(seed); r=empty("pl"); f=lambda x:H0*(1-min(1,x/R0)**1.2); P=[strip_mesh("co",[[(x*math.cos(a),x*math.sin(a),f(x)-.03) for a in[2*math.pi*i/40 for i in range(41)]] for x in[R0*(1-j/20) for j in range(21)]],"goldcore",0)]; sl=math.atan2(H0,R0)
    for i in range(n):
        x=R0*qq.random()**.55; a=qq.uniform(0,6.28); k=qq.choice(["coin"]*16+["pot","cup","bangle","bar","neck","crown"]); o=inst("i",gold_piece(k),(x*math.cos(a),x*math.sin(a),f(x)+(.05 if k in("pot","cup","crown") else .008)),1); o.rotation_mode="QUATERNION"; o.rotation_quaternion=(Euler((0,sl,a)).to_matrix()@Euler((qq.uniform(-.35,.35),qq.uniform(-.35,.35),qq.uniform(0,6))).to_matrix()).to_quaternion(); P.append(o)
    parent(P,r); return bake("PILE%d"%seed,r)
PM=pilemesh(420,1,1.05,.95); PM2=pilemesh(90,2,.27,.13); TS=[(SA,NK)]; TT=[]
TT+=archplate(TX,1.2,1.12,2.0,.95,7,6.2,"warmw",.5); TT+=[boxes("tf",[(TX+i*.9,j*.9,-.03,.888,.888,.06,(i+j)%2) for i in range(-5,6) for j in range(-7,10)],["tA","tB_"],.008)]; TT+=column(TX-1.55,.75,3.6,.16,0,"dstone")+column(TX+1.55,.75,3.6,.16,0,"dstone"); TT+=[box("tb",(TX,6.6,3),(9,.2,7),"twall",0),box("tl",(TX-3.4,4,3),(.2,5.2,7),"twall",0),box("tr",(TX+3.4,4,3),(.2,5.2,7),"twall",0),box("tc",(TX,4,5),(7,5.2,.2),"twall",0)]
for x,y,s,a in((-1.40,4.8,1.25,0),(1.4,5.0,1.35,1),(.0,5.7,1.7,2)): TT.append(inst("pm",PM,(TX+x,y,0),a,s))
for i,(x,y,s,rz) in enumerate(((-.74,3.25,1.0,.35),(.76,3.35,1.05,-.4),(.02,3.85,1.15,.0))):
    e,l=chest("CH%d"%i,s); e.location=(TX+x,y,0 if i<2 else .0); e.rotation_euler=(0,0,rz); p=inst("pm",PM2,(0,0,.33)); p.parent=e; rk(l,[(SA,(0,0,0)),(13.5+i*.18,(0,0,0)),(13.92+i*.18,(-1.75,0,0)),(14.05+i*.18,(-1.65,0,0)),(NK-.06,(-1.65,0,0))]); TT.append(e); snd("wood",13.92+i*.18,.6,pitch=1.0-.1*i); snd("coins",13.75+i*.18,.35)
for x,y in((-1.75,3.4),(1.8,3.5)): o=inst("po",gold_piece("pot"),(TX+x,y,.33),0,2.5); TT.append(o)
for s in(-1,1):   # door leaves
    h=empty("DO",(TX+s*1.12,1.52,0)); pts=[]
    P=[box("dl",(-s*.56,0,1.55),(1.11,.09,3.1),"bowm",.012)]+[box("db",(-s*.55,-.055,z),(1.02,.03,.09),"goldm",.008) for z in(.25,1.0,1.75,2.5)]+[ball("ds",(-s*(.18+.25*i),-.075,z),.032,"goldm",(1,.6,1),14) for i in range(4) for z in(.62,1.37,2.12)]+[curve("ri",[(-s*.98+.075*math.cos(a),-.10,1.32+.075*math.sin(a)) for a in[k*2*math.pi/24 for k in range(24)]],.013,"goldm",True)]
    parent(P,h); rk(h,[(SA,(0,0,0)),(12.55,(0,0,0)),(12.75,(0,0,s*-.06)),(TR,(0,0,s*-.30)),(13.65,(0,0,s*-1.62)),(NK-.06,(0,0,s*-1.68))]); TT.append(h)
[visible(o,TS) for o in TT]
st(SB,SA,TX,-1.35,0); arm(SB,SA,"L",(.15,.12,0),.35); arm(SB,SA,"R",(.15,-.12,0),.35); rk(SB["skirt"],[(SA,(0,0,0))]); nod(SB,[(SA,.08,0),(12.0,-.04,0),(12.45,-.10,.10),(TR,-.10,.05),(14.0,-.05,-.40),(14.8,-.06,.35),(NK-.06,-.06,.40)])
for k,s in(("L",-1),("R",1)): rk(SB["sh"+k],[(12.1,(.15,-s*.12,0)),(12.55,(1.35,-s*.10,0)),(TR,(1.05,s*-.65,0)),(13.5,(.25,-s*.20,0)),(NK-.06,(.20,-s*.15,0))]); rk(SB["el"+k],[(12.1,(.35,0,0)),(12.55,(.45,0,0)),(13.7,(.30,0,0)),(NK-.06,(.35,0,0))])
snd("chain",12.3,.45,pitch=1.9); snd("cloth",12.35,.5); snd("door_open",12.62,1.0,pitch=.7); snd("creak",13.0,.9,pitch=.7); snd("thud",13.62,.9,pitch=.6); snd("chain",14.35,.3,pitch=1.9)
# ---------- 17.1 the chest is emptied ----------
CE,CL=chest("CE",1.12); rk(CL,[(PO,(-1.9,0,0)),(FU-.06,(-1.9,0,0))]); visible(CE,[(PO,FU)])
for f in range(fr(PO),fr(FU)):
    t=(f-1)/FPS; w=ss((t-PO)/.35); a=1.75+.55*w+.10*math.sin((t-PO)*9)*(1-ss((t-18.2)/.3)); CE.location=(-1.12,.12,3.50+.03*math.sin((t-PO)*9)); CE.rotation_euler=(a,0,0); [CE.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
snd("coin_bag",PO+.10,1.0); snd("coins_hit",17.40,1.1); snd("coins_hit",17.68,1.0,pitch=.9); snd("coin_bag",17.85,.8,pitch=.9); snd("coins_hit",18.02,.9,pitch=1.1); snd("metal",18.42,.9,pitch=1.1)
# 18.6 everybody waits, nothing happens; 19.8 the coin that rolls against the pan
st(SB,FU,-1.62,-2.7,-.55); arm(SB,FU,"L",(.12,.12,0),.35); arm(SB,FU,"R",(.12,-.12,0),.35); rk(SB["shR"],[(18.8,(.12,-.12,0)),(19.35,(.75,-.10,.3)),(FL-.06,(.75,-.1,.3))]); rk(SB["elR"],[(18.8,(.35,0,0)),(19.35,(1.75,0,0)),(FL-.06,(1.75,0,0))]); nod(SB,[(FU,-.12,.3),(19.0,-.12,.25),(19.5,.10,-.35),(FL-.06,.12,-.4)])
st(NR,FU,1.75,-1.9,.35); legs0(NR,FU); arm(NR,FU,"L",(.55,.10,0),1.35); arm(NR,FU,"R",(.75,-.15,0),1.5); nod(NR,[(FU,0,.1),(FL-.06,.08,.2)])
snd("creak",18.80,.9,pitch=.6); snd("chain",19.1,.5,pitch=.7); snd("creak",19.45,.6,pitch=.55)
RC=inst("RC",gold_piece("coin"),(0,0,0),0,1.75); visible(RC,[(FL,CO)]); xe=panpos("R",20).x-.13; ye=-.62
for f in range(fr(FL),fr(CO)):
    t=(f-1)/FPS; u=min(1,(t-FL)/.62); x=xe-.62+.62*(u*(1.5-.5*u)); y=ye-.42+.40*u; an=(x-xe)/.09
    fa=ss((t-20.42)/.34); RC.location=(x-.02*fa,y-.03*fa,FZ+.091*math.cos(fa*1.45)+.0+.009*fa); RC.rotation_euler=(math.pi/2*(1-fa),0,.48) if False else (math.pi/2-fa*math.pi/2,-an*1.0,.48); [RC.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
snd("coin",FL+.62,1.0,pitch=.9); snd("coin",20.76,.7,pitch=1.05); snd("coin",20.86,.35,pitch=1.15); snd("sprinkle",FL+.05,.25,dur=.5,pitch=1.4)
# ---------- 21.0 the corridor with one door ----------
CS=[(CO,RU)]; CC=[boxes("cf",[(CX+i*.62,j*.62-4,-.03,.61,.61,.06,(i+j)%2) for i in range(-3,4) for j in range(0,20)],["tA","tB_"],.006),box("cc",(CX,1,3.55),(3.4,14,.1),"nightw",0),box("cr",(CX+1.55,1,1.7),(.2,14,3.6),"nightw",0)]
for j in range(5): CC+=archplate(CX,-2.2+j*2.0,1.02,1.9,.75,1.7,3.6,"nightw",.24)
for j in range(5):   # windows on the left let blue light in
    y=-3.2+j*2.0; CC+=[box("cl",(CX-1.55,y+1.0,1.7),(.2,.95,3.6),"nightw",0),box("cl",(CX-1.55,y,.45),(.2,1.1,.9),"nightw",0),box("cl",(CX-1.55,y,3.05),(.2,1.1,1.0),"nightw",0)]
CC+=[box("ce",(CX-1.12,7.0,1.7),(1.2,.2,3.6),"nightw",0),box("ce",(CX+1.12,7.0,1.7),(1.2,.2,3.6),"nightw",0),box("ce",(CX,7.03,2.75),(1.03,.2,1.55),"nightw",0),box("lt",(CX,6.93,2.02),(1.34,.16,.12),"dstone",.02)]; [visible(o,CS) for o in CC]
dh=empty("dh",(CX-.52,6.95,0)); parent([box("d",(.52,0,.98),(1.02,.07,1.96),"bowm",.01)]+[box("d2",(.52,-.045,z),(.94,.025,.07),"bronze",.006) for z in(.3,.95,1.6)]+[ball("dk",(.93,-.07,1.0),.032,"goldm")],dh); rk(dh,[(CO,(0,0,0)),(22.72,(0,0,0)),(23.32,(0,0,.62))]); visible(dh,CS); gl=box("gl",(CX,7.9,1.2),(2.4,.05,2.8),"glow",0); visible(gl,CS)
for s in(-1,1): st_=lathe("dst",[(.14,0),(.14,.03),(.03,.07),(.025,.62),(.04,.68),(.12,.74),(.12,.76),(.02,.77)],"goldm",(CX+s*.80,6.45,0),n=28); visible(st_,CS); diya((CX+s*.80,6.45,.755),1.7,CS)
snd("wind",CO,.35,dur=2.2,pitch=.8); snd("door_open",22.74,.9,pitch=.95); snd("creak",22.9,.7,pitch=1.0)
# ---------- 23.4 Rukmini comes, 25.0 the gold goes ----------
glide(RK,RU,OFF-.0,(.36,-5.3),(.12,-3.5),FZ,step="step_stone",vol=.45,seen=(RU,OFF-.05),face=.12); nod(RK,[(RU,.05,0),(24.4,.03,-.1),(24.9,0,.30)]); st(SB,RU,-1.86,.62,-.35); arm(SB,RU,"L",(.12,.12,0),.35); arm(SB,RU,"R",(.45,-.10,.3),1.5); nod(SB,[(RU,.10,-.1),(24.2,.05,-.35),(OFF-.06,.05,-.40)]); st(NR,RU,1.92,.60,.30); legs0(NR,RU); arm(NR,RU,"L",(.55,.10,0),1.35); arm(NR,RU,"R",(.75,-.15,0),1.5); nod(NR,[(RU,0,.0),(24.3,0,.35),(OFF-.06,0,.40)])
snd("chain",23.55,.25,pitch=2.0); snd("coins_hit",OFF+.42,1.2); snd("coin_bag",OFF+.50,.9); snd("metal_heavy",OFF+.62,.9,pitch=1.1); snd("coins_hit",OFF+.72,1.1,pitch=.85); snd("coins",OFF+.92,.6)
# ---------- 26.0 the tulsi in the courtyard ----------
BS=[(TU,PU)]; Q_=[boxes("bf",[(BX+i*.8,j*.8,-.03,.79,.79,.06,(i+j)%2) for i in range(-6,7) for j in range(-6,7)],["tA","tB_"],.006)]; Q_+=archplate(BX-1.9,4.2,.75,1.7,.8,1.9,4.2,"nightw",.4)+archplate(BX+1.9,4.2,.75,1.7,.8,1.9,4.2,"nightw",.4); Q_+=[box("bw",(BX-5.25,4.25,2.1),(3,.4,4.2),"nightw",0),box("bw",(BX+5.25,4.25,2.1),(3,.4,4.2),"nightw",0),box("bt",(BX,4.2,4.32),(14,.6,.24),"dstone",.03)]
AZ=.86; Q_+=[box("al",(BX,.55,.09),(1.25,1.25,.18),"dstone",.02),box("al",(BX,.55,.24),(1.02,1.02,.12),"sariR",.02),box("al",(BX,.55,.52),(.80,.80,.46),"dstone",.02),box("al",(BX,.55,.78),(.96,.96,.10),"dstone",.025),box("al",(BX,.55,.80),(.98,.98,.025),"goldm",.004),lathe("tp",[(.20,0),(.24,.02),(.30,.16),(.33,.20),(.33,.24),(.28,.24)],"clay",(BX,.55,AZ-.03),n=40),cyl("so",(BX,.55,AZ+.19),.28,.02,"soil",bev=0)]
for a in range(8): t=a*math.pi/4; Q_.append(ball("lp",(BX+.13*math.cos(t),.142,.52+.13*math.sin(t)),.050,"sariR" if a%2 else "marig",(1,.25,1),14))
Q_.append(ball("lp",(BX,.138,.52),.045,"goldm",(1,.3,1),14)); TP=tulsi("TP",.85,11); TP.location=(BX,.55,AZ+.20); Q_.append(TP); TP2=tulsi("TP2",.7,8,5); TP2.location=(BX-2.6,2.9,.0); Q_.append(TP2); [visible(o,BS) for o in Q_]
for f in range(fr(TU),fr(PU),6): t=(f-1)/FPS; TP.rotation_euler=(.012*math.sin(t*3),.016*math.sin(t*2.3),0); TP.keyframe_insert("rotation_euler",frame=f)
for x,y,z in[(-.40,.12,.83),(.40,.12,.83),(-.52,.05,.18),(.52,.05,.18),(-1.6,3.7,0),(1.6,3.7,0),(-2.3,3.8,0),(2.3,3.8,0),(0,-.02,.18)]: diya((BX+x,y,z+.0),1.25,BS)
st(RK,TU,BX+.10,-.98,.0); rk(RK["skirt"],[(TU,(0,0,0)),(PL,(0,0,0))]); rk(RK["shR"],[(TU,(.5,-.10,0)),(26.8,(1.45,-.12,.10)),(PL-.06,(1.52,-.12,.12))]); rk(RK["elR"],[(TU,(.7,0,0)),(26.8,(.35,0,0)),(PL-.06,(.30,0,0))]); rk(RK["shL"],[(TU,(.3,.10,0)),(PL-.06,(.3,.1,0))]); rk(RK["elL"],[(TU,(1.3,0,0)),(PL-.06,(1.3,0,0))]); nod(RK,[(TU,.0,-.1),(PL-.06,.10,-.18)]); snd("cloth",26.35,.5); snd("bangle" if False else "chain",26.7,.25,pitch=2.0)
# two fingers take one leaf
def orient(F,P):
    y=Vector(F).normalized(); z=Vector(P); z=(z-y*z.dot(y)).normalized(); x=y.cross(z); return Matrix((x,y,z)).transposed()
LP=tulsi_leaf(.150,"LP"); lx,ly,lz=BX+.02,-.02,AZ+.80; tw=curve("tw",crom([(BX+.0,.45,AZ+.55),(BX+.0,.20,AZ+.74),(BX-.02,-.06,AZ+.80)]),.006,"bark"); tk=[tw]
for i,(a,s) in enumerate(((2.6,.10),(1.9,.11),(3.6,.09),(.6,.10))): e=tulsi_leaf(s,"tx%d"%i); e.location=(BX-.012,-.03+.03*i,AZ+.79-.012*i); e.rotation_euler=orient(((-.55,-.2,.8),(.35,-.3,.9),(-.45,-.4,-.8),(.7,-.3,-.5))[i],(0,-.9,.35)).to_euler(); tk.append(e)
[visible(o,[(PL,PR)]) for o in tk]
HP=hand("HP","skinF",.92,True); hp=HP["root"]; showhand(HP,[(PL,PR)]); showhand
bend(HP,[(PL,.22),(27.40,.40),(27.60,.50),(PR-.06,.50)],1.30,(.95,1.05,1.25,1.35)); PK_=27.66; OM=orient((-.86,.30,-.30),(-.25,.10,-1)); lx,ly,lz=BX-.02,-.06,AZ+.80
for f in range(fr(PL),fr(PR)):
    t=(f-1)/FPS; a=ss((t-PL)/.42); b=ss((t-PK_)/.32); sn=.018*math.sin(math.pi*max(0,min(1,(t-27.46)/.2))); d=Vector((.20*(1-a)+.09*b+sn,-.03*b-.03*(1-a),.07*(1-a)+.05*b)); hp.location=Vector((lx,ly,lz))-OM@Vector((-.012,.118,.062))+d; hp.rotation_euler=OM.to_euler(); dl=Vector((.09*b+sn*.5,-.03*b,.05*b)); LP.location=Vector((lx,ly,lz))+dl; LP.rotation_euler=orient((-1,-.15,-.25+.25*b),(-.10,-.85,.50)).to_euler(); [o.keyframe_insert(p,frame=f) for o in(hp,LP) for p in("location","rotation_euler")]
visible(LP,[(PL,PR)]); snd("twig",27.66,.8,pitch=1.5); snd("leaves",27.70,.7,pitch=1.1)
# folded hands, the leaf between them, a lamp behind
ha,hb=hand("HA","skinF",1.0),hand("HB","skinF",1.0,True); PX=BX+.0; PY,PZ=-1.55,1.22; bend(ha,[(PR,.02),(PU,.02)],.25); bend(hb,[(PR,.02),(PU,.02)],.25); [showhand(h,[(PR,PU)]) for h in(ha,hb)]
LQ=tulsi_leaf(.14,"LQ"); visible(LQ,[(PR,PU)])
for f in range(fr(PR),fr(PU)):
    t=(f-1)/FPS; w=ss((t-PR)/.45); z=PZ+.012*math.sin((t-PR)*2.2); gp=.026+.05*(1-w)
    for h,s in((ha,-1),(hb,1)): r=h["root"]; r.location=(PX+s*(gp+.006),PY,z); r.rotation_euler=orient((-s*(.10+.12*(1-w)),.22,1),(-s,0,-.10)).to_euler(); r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f)
    LQ.location=(PX,PY+.030,z+.105); LQ.rotation_euler=(math.pi/2-.2,0,.0); LQ.keyframe_insert("location",frame=f); LQ.keyframe_insert("rotation_euler",frame=f)
light("AREA","pm",(lx-.35,ly-.75,lz+.55),(lx,ly,lz),7,(1,.88,.68),[(PL,PR)],shape="DISK",size=.35)
light("AREA","nm",(BX-.7,-2.3,1.9),(BX,PY,1.25),16,(1,.80,.58),[(PR,PU)],shape="DISK",size=.6)
for x,y in((-.26,-.55),(.27,-.45),(.0,-.30)): lathe_=lathe("ls",[(.10,0),(.10,.02),(.025,.05),(.02,.98),(.04,1.02),(.09,1.05),(.01,1.055)],"goldm",(BX+x,y,.0),n=24); visible(lathe_,[(PR,PU)]); diya((BX+x,y,1.05),1.4,[(PR,PU)])
snd("cloth",28.12,.4); snd("fist",28.44,.25,pitch=1.6); snd("fire",PR,.22,dur=1.2)
# ---------- 29.3 the leaf goes on the empty pan ----------
HD=hand("HD","skinF",.95); hd=HD["root"]; showhand(HD,[(PU,UP)]); bend(HD,[(PU,.50),(DROP-.12,.50),(DROP+.10,.14),(UP-.06,.10)],1.3,(1,1.1,1.25,1.3)); pl_=leafrest(PU)
for f in range(fr(PU),fr(UP)):
    t=(f-1)/FPS; a=ss((t-PU)/.80); b=ss((t-(DROP+.15))/.35); p=pl_+Vector((-.03-.10*b,.02,.42+.22*(1-a)+.10*b)); hd.location=p+Vector((.03,-.07,.03)); hd.rotation_euler=(-math.pi*.95,0,.45); [hd.keyframe_insert(k,frame=f) for k in("location","rotation_euler")]
    if t<DROP: LF.location=p+Vector((.090,-.170,-.055)); LF.rotation_euler=(-.25,.0,2.55); [LF.keyframe_insert(k,frame=f) for k in("location","rotation_euler")]
snd("cloth",29.5,.35); snd("chain",29.9,.25,pitch=2.0)
# ---------- 30.9 the big moment, 32.4 everybody looks up ----------
snd("chain",31.40,1.0,pitch=.8); snd("creak",31.50,1.5,pitch=.6); snd("stone",31.58,.7,pitch=.6); snd("chain",31.95,.6,pitch=.7); snd("creak",32.75,.5,pitch=.7); snd("chain",33.0,.35,pitch=.9)
st(SB,UP,-1.86,.62,-.35); st(RK,UP,-.02,-3.3,-.12); st(NR,UP,1.92,.60,.30); legs0(NR,UP); rk(RK["skirt"],[(UP,(0,0,0))])
for g,t0 in((SB,32.62),(RK,UP),(NR,32.5)):
    for k,s in(("L",-1),("R",1)):
        if g is NR and k=="L": arm(NR,UP,"L",(.55,.10,0),1.35); continue
        if t0==UP: rk(g["sh"+k],[(UP,(.95,0,s*.50))]); rk(g["el"+k],[(UP,(1.60,0,0))])
        elif g is NR: rk(g["shR"],[(UP,(.75,-.15,0)),(t0,(.75,-.15,0)),(t0+.4,(2.2,-.25,0)),(BM-.06,(2.25,-.25,0))]); rk(g["elR"],[(UP,(1.5,0,0)),(t0,(1.5,0,0)),(t0+.4,(.5,0,0)),(BM-.06,(.5,0,0))])
        else: rk(g["sh"+k],[(UP,(.12,-s*.12,0)),(t0,(.12,-s*.12,0)),(t0+.5,(.95,0,s*.50)),(BM-.06,(.95,0,s*.50))]); rk(g["el"+k],[(UP,(.35,0,0)),(t0,(.35,0,0)),(t0+.5,(1.60,0,0)),(BM-.06,(1.60,0,0))])
nod(SB,[(UP,.05,-.2),(WD,-.10,-.30),(32.8,-.32,-.35),(BM-.06,-.30,-.35)]); nod(RK,[(UP,.12,0),(WD,.10,-.1),(33.2,-.18,-.25),(BM-.06,-.18,-.25)]); nod(NR,[(UP,0,.1),(WD,-.1,.1),(32.7,-.30,.15),(BM-.06,-.32,.15)]); snd("wood_light",32.92,.5,pitch=1.4)
visible(RS,[(SA,NK),(RU,OFF),(WD,BM)]); visible(RN,[(NA,SA),(RU,OFF),(WD,BM)]); visible(RR,[(RU,OFF),(TU,PL),(WD,BM)]); visible(RK2,[(GT,SA)])
snd("creak",33.55,.5,pitch=.8); snd("wave",34.0,.4); snd("chain",34.55,.35,pitch=.9); snd("wave",37.6,.5); snd("leaves",38.2,.9)
# 35.3 the last coin slides down the dark heap
SC_=inst("SC",gold_piece("coin"),(0,0,0),0,1.3); visible(SC_,[(PRD,LAST)])
for f in range(fr(PRD),fr(LAST)):
    t=(f-1)/FPS; u=ss((t-35.75)/.75); r=.12+.95*u; x,y=FC.x+.55*FRX*r,FC.y-.83*FRY*r; SC_.location=(x,y,FZ+fz(min(1,math.hypot(.55*r,.83*r)))+.05*(1-u)+.012); SC_.rotation_euler=(.55*(1-u),.35*(1-u)+0,4*u); [SC_.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
snd("coins",35.80,.6); snd("coin",36.50,.8)
# lamps on the terrace at dusk
for x,y in((-2.55,1.2),(2.55,1.2),(-2.15,2.3),(2.15,2.3),(-3.0,-.6),(3.0,-.6)):
    o=lathe("ls",[(.16,0),(.16,.03),(.035,.08),(.03,.80),(.05,.86),(.14,.92),(.14,.94),(.02,.945)],"goldm",(x,y,FZ),n=28); visible(o,DUSK); diya((x,y,FZ+.94),2.0,DUSK)
# gulls
def gull(x,y,z,dx,spans,s=1.0):
    e=empty("gu"); W=[]
    for k in(-1,1): w=empty("gw",(k*.03,0,0)); parent([plate("wp",[[(0,-.05),(k*.22,-.03),(k*.48,.05),(k*.30,.06),(0,.06)][::k]],.012,"signw",(0,0,0),.003)],w); W.append((k,w))
    parent([ball("gb",(0,0,0),.055,"signw",(.8,2.3,.8),16)]+[w for _,w in W],e); e.scale=(s,)*3; e.rotation_euler[2]=-math.pi/2 if dx>0 else math.pi/2
    for a,b in spans:
        keys(e,"location",[(a,(x,y,z)),(b-.06,(x+dx,y,z+.4))],kind="LINEAR")
        for f in range(fr(a),fr(b),2):
            for k,w in W: w.rotation_euler[1]=-k*.55*math.sin(f*.55+x); w.keyframe_insert("rotation_euler",index=1,frame=f)
    visible(e,spans)
gull(-2.5,20,4.2,3.0,[(0,H2)],1.5); gull(1.5,24,3.4,2.4,[(0,H2)],1.4); gull(DX-6,20,13,6,[(CT,KS)],2.2); gull(DX+4,24,16,5,[(CT,KS)],2.0); gull(3,22,3.6,-3,[(NA,GT)],1.4)
# ========== light ==========
light("SUN","hk",(-5,-6,6.2),(0,0,0),3.9,(1,.86,.66),DAYA,angle=.03); light("SUN","hk2",(4,8,5),(0,0,0),1.3,(.75,.85,1),DAYA,angle=.2)
light("SUN","day",(-6.5,-4.2,4.6),(0,0,0),3.7,(1,.76,.48),DAYB+[(CT,KS)],angle=.03); light("SUN","day2",(3,9,3.4),(0,0,0),1.6,(1,.66,.36),DAYB,angle=.1); light("SUN","df",(5,-6,6),(0,0,0),.5,(.6,.72,1),DAYB+[(CT,KS)],angle=.4)
light("SUN","gate",(1.6,10,2.9),(0,0,0),3.6,(1,.55,.24),[(GT,SA)],angle=.03); light("SUN","gate2",(-3,-8,6),(0,0,0),.45,(.6,.62,1),[(GT,SA)],angle=.4)
light("AREA","t1",(TX-1.7,-3.4,3.6),(TX,-.5,1.1),150,(1,.80,.58),TS,shape="DISK",size=1.2); light("AREA","t1b",(TX+2.2,-3.0,2.0),(TX,-.6,1.1),35,(.65,.72,1),TS,shape="DISK",size=1.6)
for i,(x,y,z,e) in enumerate(((0,3.0,3.7,190),(-1.9,3.2,2.4,60),(1.9,3.2,2.4,60))):
    l=light("POINT","t2",(TX+x,y,z),(TX+x,y,0),e,(1,.80,.52),TS,shadow_soft_size=.35); keys(l.data,"energy",[(SA,e*.6),(TR,e),(NK-.06,e)])
light("AREA","cw",(CX-4.2,1.0,2.6),(CX,1.0,.6),1500,(.34,.50,1),CS,shape="RECTANGLE",size=9.5,size_y=1.6); light("AREA","cw2",(CX,-5.2,2.6),(CX,0,1.2),30,(.45,.55,1),CS,shape="DISK",size=1.6); light("POINT","cd",(CX,6.0,1.5),(CX,6,0),75,(1,.58,.24),CS,shadow_soft_size=.12); light("POINT","cd2",(CX+.1,7.5,1.5),(CX,6,0),120,(1,.66,.32),CS,shadow_soft_size=.2)
dk_=light("SUN","dk",(-5,-5,4.5),(0,0,0),1.15,(.62,.62,1),DUSK,angle=.2); dk2_=light("SUN","dk2",(2.5,9,2.3),(0,0,0),2.0,(1,.42,.24),DUSK,angle=.05)
for l_,e_ in((dk_,1.15),(dk2_,2.0)): keys(l_.data,"energy",[(PRD,e_),(35.7,e_),(37.0,e_*.16),(LAST-.05,e_*.16),(LAST,e_*.38)],"LINEAR")
for x,y,z,e in((-2.6,.6,1.5,34),(2.6,.6,1.5,34)): light("POINT","dl",(x,y,z),(x,y,0),e,(1,.56,.22),DUSK,shadow_soft_size=.10)
light("AREA","dw",(-1.6,-4.6,3.7),(-.2,0,.8),165,(1,.84,.66),[(RU,TU),(PU,PRD)],shape="DISK",size=1.1); light("AREA","dw3",(-.4,-3.6,3.4),(1.0,0,1.4),75,(1,.82,.62),[(LAST,40)],shape="DISK",size=.9); pk=light("AREA","pr",(-2.4,-3.2,2.6),(-1.1,-1.3,.2),120,(1,.70,.40),[(PRD,LAST)],shape="DISK",size=.7); keys(pk.data,"energy",[(PRD,130),(35.8,120),(37.0,9),(LAST-.06,7)])
pl=light("SPOT","ls",(-1.0,-.9,3.0),(-1.05,-.12,.1),90,(1,.86,.58),[(PU,40)],spot_size=.50,spot_blend=.8,shadow_soft_size=.10); keys(pl.data,"energy",[(PU,35),(UP,60),(LAST,130),(38.2,140),(38.7,230),(39.2,240)])
light("SUN","bm",(-4,-4,7),(0,0,0),1.1,(.60,.68,1),BS,angle=.15); light("AREA","bk",(BX-1.7,-2.6,2.7),(BX,.2,1.2),70,(1,.80,.56),BS,shape="DISK",size=1.0); light("POINT","bl",(BX,-.35,1.35),(BX,0,0),9,(1,.55,.20),BS,shadow_soft_size=.08); light("POINT","bl2",(BX-1.9,3.6,.7),(BX,0,0),26,(1,.52,.2),BS,shadow_soft_size=.08); light("POINT","bl3",(BX+1.9,3.6,.7),(BX,0,0),26,(1,.52,.2),BS,shadow_soft_size=.08)
m_("sund",(1,.7,.35),.5,Emission_Color=(1,.52,.18,1),Emission_Strength=2.0)
def disc(x,y,z,r,spans): o=ball("SUND",(x,y,z),r,"sund",seg=48); o.visible_shadow=False; o.visible_diffuse=False; visible(o,spans)
disc(GX+10,620,74,58,[(GT,SA)]); disc(55,620,42,24,DAYB); disc(-20,620,18,26,DUSK)
B1=((1,.80,.55),(.16,.42,.80)); B2=((1.0,.66,.34),(.26,.40,.66)); B3=((1.0,.36,.20),(.07,.08,.30)); BN=((.16,.20,.46),(.03,.05,.19))
sky([(0,*B1,1.0),(CT,*B2,1.0),(KS,*B2,.85),(GT,(1.0,.45,.15),(.20,.14,.36),.9),(SA,(.5,.35,.25),(.3,.25,.25),.30),(NK,*B2,.85),(CO,*BN,.25),(RU,*B3,.62),(TU,*BN,.75),(PU,*B3,.62)]+[(35.7+.1*i,*B3,.62-.032*i) for i in range(14)]+[(LAST,*B3,.40)])
# ========== camera ==========
R0=panpos("R",20); L0=panpos("L",20); LD=panpos("L",36); RU_=panpos("R",36)
shots([
 (0,   (.10,-6.75,1.70),(.0,0,1.78),              (-.04,-6.25,1.62),(-.02,0,1.72)),
 (H2,  (-1.40,-1.42,1.20),(-1.02,-.02,.05),        (-1.22,-1.02,1.02),(-1.02,-.05,.02)),
 (CT,  (DX-2,-10,3.6),(DX,60,9.5),                 (DX+1.5,2,6.0),(DX,60,11)),
 (KS,  (.52,-3.15,1.10),(1.0,0,.50),               (.74,-2.70,1.20),(1.0,0,.40)),
 (NA,  (.75,-6.2,1.75),(-.10,0,1.40),             (.45,-5.5,1.70),(-.18,0,1.48)),
 (GT,  (GX+.05,-3.4,1.15),(GX,4,1.55),            (GX-.05,-2.7,1.15),(GX,4,1.65)),
 (SA,  (TX+.55,-4.7,1.55),(TX,0,1.35),            (TX+.25,-4.3,1.55),(TX,0,1.38)),
 (TR,  (TX+.75,-3.7,1.75),(TX,2,1.20),            (TX+.62,-.75,1.75),(TX+.02,3.9,.80)),
 (NK,  (-1.35,-1.85,2.05),(-1.03,0,1.20),         (-1.22,-1.60,1.95),(-1.03,0,1.22)),
 (CR,  (-.55,-1.95,1.95),(-1.02,0,1.40),          (-.72,-1.65,1.85),(-1.03,0,1.43)),
 (PO,  (-1.35,-3.45,1.75),(-1.06,0,1.74),          (-1.10,-3.15,1.80),(-1.06,0,1.80)),
 (FU,  (-1.15,-3.5,2.0),(-.98,0,1.45),             (.75,-3.9,1.35),(.95,0,.62)),
 (FL,  (.55,-1.95,.30),(.98,-.45,.17),            (.72,-1.72,.24),(1.00,-.45,.16)),
 (CO,  (CX,-3.9,1.45),(CX,7,1.35),                (CX,2.9,1.30),(CX,7,1.15)),
 (RU,  (.70,-8.1,1.50),(.05,0,1.40),              (.45,-7.2,1.55),(.0,0,1.45)),
 (OFF, (-.35,-3.75,.62),(-1.08,-.35,1.02),        (-.45,-3.55,.60),(-1.10,-.6,.72)),
 (TU,  (BX-.85,-3.7,1.55),(BX+.02,.4,1.22),       (BX-.60,-3.0,1.60),(BX+.02,.4,1.30)),
 (PL,  (lx+.02,-.66,lz+.22),(lx-.0,ly,lz-.03),   (lx+.04,-.56,lz+.20),(lx+.02,ly,lz-.01)),
 (PR,  (BX+.30,-2.38,1.30),(BX,PY,1.235),         (BX+.18,-2.20,1.32),(BX,PY,1.245)),
 (PU,  (L0.x-.55,-1.75,L0.z+.72),(L0.x+.0,-.10,L0.z+.12), (L0.x-.35,-1.40,L0.z+.60),(L0.x,-.13,L0.z+.05)),
 (UP,  (.70,-2.85,.40),(1.02,0,.27),              (.62,-3.15,.55),(1.02,0,1.12)),
 (WD,  (.45,-8.4,1.75),(.05,0,1.75),              (.25,-7.6,1.70),(.05,0,1.80)),
 (BM,  (-.75,-2.3,2.05),(.0,0,2.62),              (.45,-2.2,2.10),(.05,0,2.60)),
 (TOP_,(-.95,-1.70,2.75),(-1.06,-.55,.08),        (-1.05,-1.25,2.25),(-1.06,-.42,.08)),
 (PRD, (-.15,-3.45,.95),(-1.05,-1.25,.22),        (-.35,-3.25,.85),(-1.05,-1.25,.20)),
 (LAST,(-2.55,-3.5,.98),(-.05,.0,.80),          (-1.26,-.84,.66),(-1.03,-.03,.17)),
],END)
cut_holds(CUTS_); S.render.resolution_x,S.render.resolution_y=720,1280; S.cycles.sample_clamp_direct=6
finish(END,{"DW":(DW,(0,7,31)),"NR":(RN,(0,0,2.25))},exposure=.02)
