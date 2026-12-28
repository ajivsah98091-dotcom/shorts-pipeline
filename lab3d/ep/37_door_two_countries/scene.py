"""37 The door that changed countries. Sets: the house (x=0, front at y=0), town street (SX), shop (CX), living room (VX), bedroom (BX), American passport desk (UX).
One idea holds it together: everything outdoors is warm on the Belgian side (left) and cool on the Dutch side (right) of LINE; the border glows on every surface it crosses. The house itself follows TINT (= the country of its front door)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import lib3d
visible=lib3d.visible=visible_j
END=42.5; SX=300; CX=80; VX=110; BX=140; UX=170; R=random.Random(37); A=math.radians
CUT=[round(round(x*24)/24,4) for x in(3.17,5.33,8.42,9.71,10.96,14.63,17.92,21.75,25.25,28.21,31.08,34.0,35.25,37.54,40.08)]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15=CUT
HOUSE=[(0,c1),(c7,c14),(c15,60)]; TOWN=[(c1,c3)]; SHOP=[(c3,c4)]; LIV=[(c4,c5)]; BEDR=[(c5,c7)]; USA=[(c14,c15)]
LINE=empty("LINE"); TINT=empty("TINT")
# ---------- two-country material ----------
def split(n,a,b,rough=.8,ns=0,nst=.35,bs=0,bd=.004,by=None,glow=1,**k):
    m=mat(n,a,rough,**k); M[n]=m; N=m.node_tree.nodes; L=m.node_tree.links.new; b_=N["Principled BSDF"]
    def nd(t,**q): x=N.new(t); [setattr(x,i,j) for i,j in q.items()]; return x
    def mth(op,x,y=None):
        q=nd("ShaderNodeMath",operation=op); 
        for s,v in zip(q.inputs,(x,y)):
            if v is None: continue
            if isinstance(v,(int,float)): s.default_value=v
            else: L(v,s)
        return q.outputs[0]
    def cx(o): t=nd("ShaderNodeTexCoord",object=o); s=nd("ShaderNodeSeparateXYZ"); L(t.outputs["Object"],s.inputs[0]); return s.outputs[0]
    side=mth("GREATER_THAN",cx(by or LINE),0.); mx=nd("ShaderNodeMix",data_type="RGBA"); q=[i for i in mx.inputs if i.enabled]; L(side,q[0]); q[1].default_value=(*a,1); q[2].default_value=(*b,1); col=next(o for o in mx.outputs if o.enabled)
    if ns:
        t=nd("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=ns; t.inputs["Detail"].default_value=5; g=nd("ShaderNodeTexCoord"); L(g.outputs["Object"],t.inputs["Vector"]); r=nd("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.3; r.inputs["From Max"].default_value=.7; r.inputs["To Min"].default_value=1-nst; r.inputs["To Max"].default_value=1+nst*.6; L(t.outputs[0],r.inputs["Value"])
        h=nd("ShaderNodeHueSaturation"); L(r.outputs[0],h.inputs["Value"]); L(col,h.inputs["Color"]); col=h.outputs[0]
    if bs: g=nd("ShaderNodeTexCoord"); t=nd("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=bs; L(g.outputs["Object"],t.inputs["Vector"]); bp=nd("ShaderNodeBump"); bp.inputs["Strength"].default_value=.5; bp.inputs["Distance"].default_value=bd; L(t.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b_.inputs["Normal"])
    if glow:
        d=mth("ABSOLUTE",cx(LINE)); core=mth("LESS_THAN",d,.045); halo=mth("MULTIPLY",mth("EXPONENT",mth("MULTIPLY",d,-9.)),.55); e=mth("ADD",mth("MULTIPLY",core,1.6*glow),mth("MULTIPLY",halo,glow))
        b_.inputs["Emission Color"].default_value=(1,.13,.0,1); L(e,b_.inputs["Emission Strength"]); m2=nd("ShaderNodeMix",data_type="RGBA"); q=[i for i in m2.inputs if i.enabled]; L(core,q[0]); L(col,q[1]); q[2].default_value=(1,.13,.0,1); col=next(o for o in m2.outputs if o.enabled)
    L(col,b_.inputs["Base Color"]); return m
BW,NW=(.86,.55,.17),(.30,.50,.74)
split("lawn",(.33,.42,.045),(.03,.27,.22),.95,3,.35,45,.02); split("pave",(.66,.52,.36),(.36,.47,.60),.85,2,.15,40)
split("pave2",(.60,.46,.31),(.31,.42,.55),.85,2,.15,40); split("leafs",(.40,.42,.03),(.02,.25,.24),.8,0,0,9,.05); split("leafs2",(.52,.46,.05),(.04,.34,.31),.8,0,0,9,.05); split("petal",(.95,.45,.01),(.50,.10,.62),.5); split("petal2",(.80,.05,.02),(.85,.80,.90),.5)
split("wallH",BW,NW,.85,0,0,50,.003,by=TINT); split("roofH",(.52,.13,.045),(.07,.15,.33),.7,5,.2,14,.02,by=TINT); split("plinH",(.50,.36,.24),(.24,.31,.42),.85,by=TINT)
for i,(a,b) in enumerate((((.86,.55,.17),(.30,.50,.74)),((.72,.27,.12),(.13,.36,.52)),((.90,.62,.24),(.38,.58,.80)),((.60,.40,.10),(.16,.42,.46)))): split("w%d"%i,a,b,.85,0,0,50,.003)
split("rf0",(.52,.13,.045),(.07,.15,.33),.7,5,.2); split("rf1",(.38,.12,.07),(.12,.20,.28),.7,5,.2); split("road",(.52,.38,.24),(.20,.29,.42),.9,3,.12,60)
split("floorS",(.72,.42,.17),(.30,.42,.56),.45,2,.18); split("wallS",(.84,.60,.30),(.34,.52,.72),.9); split("woodS",(.55,.28,.10),(.20,.34,.50),.5,3,.15); split("clothS",(.92,.66,.34),(.44,.62,.84),.9,0,0,300,.002); split("pillS",(.96,.82,.56),(.66,.80,.95),.9,0,0,300,.002); split("shelfS",(.42,.22,.09),(.13,.24,.38),.5)
m_("fblk",(.012,.012,.014),.6); m_("fyel",(1.0,.52,.0),.6); m_("fred",(.72,.02,.03),.6); m_("fwht",(.90,.90,.88),.6); m_("fblu",(.03,.12,.48),.6)
m_("dred",(.70,.05,.02),.25,Coat_Weight=.8); m_("dred2",(.55,.03,.015),.3,Coat_Weight=.6); m_("inw",(.55,.36,.20),.9); m_("shut",(.88,.87,.83),.5); m_("bread",(.62,.32,.09),.7); m_("bread2",(.78,.50,.20),.7); m_("nvy",(.03,.06,.17),.6); m_("passp",(.02,.06,.26),.45); m_("page",(.90,.86,.76),.8); m_("ovr",(.05,.16,.40),.8); m_("stp",(.45,.05,.10),.6); m_("wallA",(.52,.62,.72),.9); m_("skyw",(.45,.68,.92),.8,Emission_Color=(.40,.66,1,1),Emission_Strength=.45); m_("deskA",(.20,.11,.06),.4); m_("carpA",(.16,.20,.30),.95); m_("capr",(.75,.08,.03),.6); fabric_("pjA",(.70,.30,.28)); fabric_("strA",(.80,.12,.08)); fabric_("strB",(.92,.88,.80)); fabric_("green",(.12,.36,.14)); fabric_("plum",(.40,.10,.26)); m_("tooth",(.20,.12,.05),.6); m_("wine",(.55,.02,.05),.1); m_("glassc",(.75,.88,.95),.05,Transmission_Weight=.9)
def grp(name,objs,loc=(0,0,0),rz=0):
    e=empty(name,loc); parent(objs,e); e.rotation_euler[2]=rz; return e
def lx(o,L,kind="SINE"): keys(o,"location",L,kind,0)
def rz(o,L,kind="SINE"): keys(o,"rotation_euler",L,kind,2)
def rx(o,L,kind="SINE"): keys(o,"rotation_euler",L,kind,0)
# ---------- flags: plain stripes, front Belgium, back Netherlands ----------
def flagpanel(w,h,t=.02,be=True,nl=True):
    P=[]
    if be: P.append(boxes("fbe",[(-w/3,-t/2,0,w/3,t,h,0),(0,-t/2,0,w/3,t,h,1),(w/3,-t/2,0,w/3,t,h,2)],["fblk","fyel","fred"],0))
    if nl: P.append(boxes("fnl",[(0,t/2,h/3,w,t,h/3,0),(0,t/2,0,w,t,h/3,1),(0,t/2,-h/3,w,t,h/3,2)],["fred","fwht","fblu"],0))
    return P
FL=grp("FLAG",flagpanel(1.35,.90)+[box("fr",(0,0,.49),(1.45,.05,.05),"shut",.01),cyl("fp",(0,0,.55),.02,.14,"brass")],(0,-.85,3.42))
FARM=[box("fa",(0,-.42,4.04),(.05,.95,.05),"iron",.01)]
def flip(t,to,d=.34):
    """to 'be' or 'nl': the flag board turns round on its pole"""
    a=FL.get("a",0.); b=a+PI
    keys(FL,"rotation_euler",[(t,(0,0,a)),(t+d*.75,(0,0,b+.22)),(t+d,(0,0,b-.10)),(t+d+.12,(0,0,b))]); FL["a"]=b; snd("cloth",t+.02,.9,pitch=1.1); snd("metal_light",t+d*.75,.5,pitch=.8)
def flagset(t,to):
    """at a cut: the flag of the front door's country"""
    n=round(FL.get("a",0.)/PI)+1; n+= (n%2)!=(to=="nl"); keys(FL,"rotation_euler",[(t,(0,0,n*PI))]); FL["a"]=n*PI
def tset(t,v): keys(TINT,"location",[(t,(v,0,0))])
# ---------- the house ----------
W=5.6; EV=2.95; RI=5.25; HX=1.05; PWD=1.5; PH=2.45; PZ=.10
def rect(x,z,w,h): return [(x-w/2,z),(x+w/2,z),(x+w/2,z+h),(x-w/2,z+h)]
HS=[plate("front",[[(-W/2,0),(W/2,0),(W/2,EV),(0,RI),(-W/2,EV)],rect(-HX,PZ,PWD+.01,PH)[::-1],rect(HX,PZ,PWD+.01,PH)[::-1]],.30,"wallH",(0,.15,0),.004,rot=(PI/2,0,0)),
 boxes("sides",[(s*(W/2-.15),3.3,EV/2,.30,6.0,EV,0) for s in(-1,1)]+[(0,6.2,EV/2,W,.3,EV,0)],["wallH"],0)]
sl=math.atan2(RI-EV,W/2); LN=math.hypot(W/2,RI-EV)+.42
for s in(-1,1):
    m_x=s*(W/4+.12); HS.append(box("roof",(m_x+s*.03,3.0,(EV+RI)/2+.02),(LN,7.0,.16),"roofH",.02,rot=(0,s*sl,0))); HS.append(box("barge",(m_x+s*.03,-.53,(EV+RI)/2-.02),(LN+.02,.07,.24),"shut",.01,rot=(0,s*sl,0)))
    for i in range(9): HS.append(box("tl",(m_x+s*.03,-.40+.8*i,(EV+RI)/2+.115),(LN,.03,.03),"roofH",.005,rot=(0,s*sl,0)))
HS.append(box("tip",(0,-.53,RI-.02),(.24,.075,.24),"shut",.01,rot=(0,PI/4,0))); HS.append(box("ridge",(0,3.0,RI+.10),(.26,7.0,.14),"roofH",.05)); HS.append(box("chim",(1.5,4.2,5.0),(.55,.55,1.5),"plinH",.02)); HS.append(box("chc",(1.5,4.2,5.78),(.68,.68,.10),"shut",.01))
HS+=[boxes("pli",[(s*2.3,-.02,.22,1.0,.06,.44,0) for s in(-1,1)]+[(0,-.02,.22,.58,.06,.44,0)],["plinH"],.01)]
HS+=[lathe("rw",[(.34,-.05),(.34,.05),(.26,.05)],"shut",(0,-.02,4.42),rot=(PI/2,0,0)),cyl("rg",(0,-.075,4.42),.27,.03,"glass",rot=(PI/2,0,0)),box("rb",(0,-.10,4.42),(.52,.03,.04),"shut",.005),box("rb",(0,-.10,4.42),(.04,.03,.52),"shut",.005)]
HS+=FARM+[FL]
HS+=[boxes("inn",[(0,3.2,.08,5.0,5.6,.10,0),(0,4.0,1.55,5.0,.1,2.9,1),(0,3.2,2.9,5.0,5.6,.06,1),(0,.75,1.5,.10,.9,2.8,1)],["oakx","inw"],0),box("pic",(-1.75,3.93,1.9),(.5,.04,.6),"art2",.01),box("pic",(.35,3.93,1.9),(.5,.04,.6),"art3",.01)]
# wall piece with the window
WP=empty("WINP"); wp=[boxes("wpa",[(0,.15,PZ+.45,PWD,.30,.90,0),(0,.15,PZ+PH-.14,PWD,.30,.28,0),(-.655,.15,PZ+1.535,.19,.30,1.27,0),(.655,.15,PZ+1.535,.19,.30,1.27,0)],["wallH"],0),
 boxes("wfr",[(0,-.025,2.31,1.30,.11,.08,0),(-.60,-.02,1.63,.08,.08,1.25,0),(.60,-.02,1.63,.08,.08,1.25,0),(0,-.10,.97,1.42,.28,.08,0)],["shut"],.01),box("fbx",(0,-.17,1.09),(1.15,.20,.17),"pot",.02)]
q=random.Random(3)
for i in range(16): wp.append(ball("fl",(q.uniform(-.52,.52),-.17+q.uniform(-.07,.07),1.20+q.uniform(0,.08)),q.uniform(.035,.06),q.choice(["petal","petal2","foli","foli2"]),seg=10))
wp.append(boxes("wpb",[(0,-.02,.27,PWD-.01,.06,.34,0)],["plinH"],0))
CS=[]
for s in(-1,1):
    e=empty("CASE",(s*.555,.02,0)); parent([boxes("cs",[(-s*.27,0,2.21,.54,.05,.07,0),(-s*.27,0,1.09,.54,.05,.07,0),(-s*.036,0,1.65,.066,.058,1.05,0),(-s*.504,0,1.65,.066,.058,1.05,0),(-s*.27,0,1.72,.44,.03,.035,0)],["shut"],.006),box("cg",(-s*.27,.005,1.65),(.44,.012,1.10),"glass",0)],e); e.parent=WP; CS.append((s,e))
parent(wp,WP); WP.location=(-HX,0,0)
# wall piece with the door
DP=empty("DOORP"); dp=[boxes("dpa",[(-.655,.15,PZ+PH/2,.19,.30,PH,0),(.655,.15,PZ+PH/2,.19,.30,PH,0),(0,.15,PZ+PH-.09,1.12,.30,.18,0)],["wallH"],0),boxes("dfr",[(-.60,-.03,1.235,.10,.10,2.25,0),(.60,-.03,1.235,.10,.10,2.25,0),(0,-.035,2.43,1.32,.13,.13,0),(0,-.14,2.545,1.47,.34,.07,0)],["shut"],.012),box("stp",(0,-.12,.07),(1.36,.62,.13),"plinH",.02)]
DL=empty("LEAF",(-.55,.0,.14)); dl=[box("dl",(.55,0,1.12),(1.09,.06,2.20),"dred",.01),box("dg",(.55,-.035,1.78),(.62,.02,.42),"glass",.01),*[box("dgf",(.55,-.045,z),(.70,.03,.05),"dred2",.01) for z in(1.55,2.01)],*[box("dgv",(.55+x,-.045,1.78),(.05,.03,.50),"dred2",.01) for x in(-.33,.33)],*[box("dpn",(.55+x,-.04,.72),(.38,.035,1.10),"dred2",.015) for x in(-.24,.24)],ball("kn",(.98,-.09,1.05),.045,"brass"),ball("kn",(.98,.08,1.05),.045,"brass"),box("lb",(.55,-.045,1.38),(.30,.03,.08),"brass",.008)]
parent(dl,DL); DL.parent=DP; parent(dp,DP); DP.location=(HX,0,0)
HOUSEG=grp("HOUSE",HS+[WP,DP])
# ---------- garden and town around ----------
box("ground",(0,20,-.1),(120,90,.2),"lawn",0)
paving("terr",-5.4,5.4,-2.7,3,.9,.9,["pave","pave2"],.05,gap=.02).location.z=.045
paving("path",.6,1.5,-12.3,11,.9,.9,["pave","pave2"],.05,gap=.02,off=0).location.z=.045
def tulips():
    P=[]; q=random.Random(1); 
    for k,pm in enumerate(("petal","petal2")):
        o=[]
        for i in range(9):
            x,y=q.uniform(-.35,.35),q.uniform(-.25,.25); h=q.uniform(.26,.40); o+=[cyl("ts",(x,y,h/2),.010,h,"leafs",n=6,bev=0),lathe("tp",[(.012,h-.02),(.052,h+.03),(.055,h+.08),(.035,h+.13)],pm,(x,y,0),n=10),ball("tl",(x+.03,y,h*.4),.03,"leafs2",(.4,1,3.2),8)]
        e=grp("tul",o); P.append(bake("tulm%d"%k,e))
    return P
TU=tulips()
for i,(x,y) in enumerate([(-4.4,-3.6),(-3.5,-3.5),(-2.6,-3.6),(-1.7,-3.5),(-.8,-3.6),(.0,-3.5),(2.2,-3.6),(3.1,-3.5),(4.0,-3.6),(4.9,-3.5),(-3.9,-5.4),(-2.2,-5.7),(-.6,-5.3),(2.6,-5.5),(4.2,-5.2),(-1.5,-7.0),(-.1,-6.9),(2.3,-7.1)]): inst("tu",TU[i%2],(x,y,0),R.uniform(0,6),1.25)
def treem(seed,s=1):
    q=random.Random(seed); o=[cyl("tr",(0,0,1.1),.13,2.2,"bark",.08)]
    for i in range(18): a=q.uniform(0,6.28); r=q.uniform(0,.9); o.append(ball("fo",(r*math.cos(a),r*math.sin(a),2.4+q.uniform(0,1.7)),q.uniform(.45,.70),q.choice(["leafs","leafs2"]),seg=14))
    return bake("trm%d"%seed,grp("t",o))
T1,T2=treem(1),treem(2)
for i,(x,y,s) in enumerate([(-4.6,1.6,1.0),(4.7,2.6,1.1),(-7.5,6,1.3),(8,7,1.4),(-3.6,13,1.4),(3.9,14,1.5)]): inst("tree",(T1,T2)[i%2],(x,y,0),i,s)
def hus(k,wall,roof,step,w=4.6,ev=5.2,ri=7.4,d=7.0,floors=2):
    """a town house, front at y=0 looking to -y"""
    o=[]
    if step:
        n=4; L=[(0,.15,ev/2,w,.3,ev,0)]+[(0,.15,ev+(ri-ev+.5)*(i+.5)/n,w*(1-(i+.0)/n)-.15,.3,(ri-ev+.5)/n+.01,0) for i in range(n)]; o.append(boxes("hf",L,[wall],0)); o.append(boxes("hst",[(s*(w*(1-i/n)/2-.075-w/n/4),.15,ev+(ri-ev+.5)*(i+1)/n+.03,w/n/2+.06,.38,.07,0) for i in range(n) for s in(-1,1)],["shut"],0))
    else: o.append(plate("hf",[[(-w/2,0),(w/2,0),(w/2,ev),(0,ri),(-w/2,ev)]],.3,wall,(0,.15,0),.002,rot=(PI/2,0,0)))
    o.append(boxes("hb",[(0,d/2+.1,ev/2,w-.02,d-.2,ev,0)],[wall],0)); a=math.atan2(ri-ev,w/2); l=math.hypot(w/2,ri-ev)+(.0 if step else .3)
    for s in(-1,1): o.append(box("hr",(s*(w/4+(.0 if step else .08)),d/2+(.2 if step else 0),(ev+ri)/2+(.0 if step else -.02)),(l,d-(.1 if step else -.5),.14),roof,0,rot=(0,s*a,0)))
    o.append(plate("hbk",[[(-w/2,0),(w/2,0),(w/2,ev),(0,ri),(-w/2,ev)]],.1,wall,(0,d,0),.002,rot=(PI/2,0,0)))
    G=[];F=[]; xs=[-w*.28,w*.28]
    for f in range(floors):
        for x in xs+([0] if f==1 and w>4.4 else []):
            if f==0 and x>0: continue
            z=1.65+2.6*f; G.append((x,-.012,z,.86,.03,1.35,0)); F+=[(x,-.03,z+.71,1.0,.07,.08,0),(x,-.05,z-.72,1.08,.14,.08,0),(x-.46,-.03,z,.07,.06,1.34,0),(x+.46,-.03,z,.07,.06,1.34,0),(x,-.03,z+.2,.86,.05,.05,0),(x,-.03,z,.05,.05,1.35,0)]
    G.append((0,-.012,ev+.75,.6,.03,.8,0)); F+=[(0,-.03,ev+1.18,.74,.07,.07,0),(0,-.03,ev+.32,.78,.1,.07,0),(-.33,-.03,ev+.75,.06,.06,.79,0),(.33,-.03,ev+.75,.06,.06,.79,0)]
    o+=[boxes("hg",G,["glass"],0),boxes("hfr",F,["shut"],0),box("hd",(w*.24,-.02,1.15),(1.0,.08,2.3),("doorU","car1","car4","tooth")[k%4],.01),boxes("hdf",[(w*.24,-.05,2.38,1.25,.14,.12,0),(w*.24-.57,-.04,1.21,.10,.11,2.2,0),(w*.24+.57,-.04,1.21,.10,.11,2.2,0),(w*.24,-.2,.06,1.3,.5,.12,0)],["shut"],0),box("hch",(w*.2,d*.6,ri-.2),(.5,.5,1.3),roof,0)]
    return bake("hus%d"%k,grp("hu",o))
HU=[hus(0,"w0","rf0",False),hus(1,"w1","rf1",True),hus(2,"w2","rf0",True,4.2,5.6,7.6),hus(3,"w3","rf1",False,4.8,4.9,7.0),hus(4,"w1","rf0",False,4.2,5.4,7.7),hus(5,"w2","rf1",True,4.6,5.0,7.0)]
for i,(x,y,z) in enumerate([(-9.6,9,.15),(-4.6,19,.0),(.4,21,0),(5.4,19,0),(10.4,10,-.15),(-12.5,17,.1),(12.5,18,-.1)]): inst("nb",HU[(i*2+1)%6],(x,y,0),z)
box("hedge",(0,8.6,.6),(30,.7,1.2),"leafs",.08)
# ---------- town street ----------
def sx(x): return SX+x
box("tg",(sx(0),30,-.12),(120,160,.2),"lawn",0); box("troad",(sx(0),24,-.04),(5.0,70,.1),"road",0)
for s in(-1,1): paving("tp",sx(-3.55 if s<0 else 2.55),sx(-2.6 if s<0 else 3.4),-10,60,1.0,1.0,["pave","pave2"],.12,gap=.02,off=0).location.z=.09
HY=[]
y=-7.5
for i in range(9):
    for s in(-1,1): inst("th",HU[(i*2+(s>0)*3+(i//3))%6],(sx(s*3.6),y+(1.3 if s>0 else 0),0),s*-PI/2)
    y+=4.85
inst("the",HU[2],(sx(.35),38.5,0),0,1.15)
for i,(x,y_,r) in enumerate([(-5.2,39,0),(5.9,39,0),(-10.4,38,0),(11,39,0),(-2.6,53,0),(2.5,54,0),(7.4,52,0),(-7.8,52,0),(-13,54,0),(12.6,53,0),(0,68,0),(-5.2,67,0),(5.2,69,0),(-10.6,67,0),(10.6,68,0)]): inst("th",HU[(i*5+1)%6],(sx(x),y_,0),r)
for i in range(8):
    for s in(-1,1): inst("th",HU[(i+2+s)%6],(sx(s*19.5),-6+5.2*i,0),s*PI/2)
for i,(x,y_) in enumerate([(-13.8,0),(13.9,3),(-13.5,10),(13.6,13),(-13.9,20),(13.5,24),(-13.6,30),(13.8,33),(0,47.5),(-5.4,48),(5.6,48),(-8,63),(8,62),(2,63)]): inst("tr",(T1,T2)[i%2],(sx(x),y_,0),i,1.15)
# ---------- things ----------
def bike(name,m="car3"):
    e=empty(name); P=[]; w=[]
    for y in(-.52,.52):
        h=empty(name+"w",(0,y,.34)); P_=[curve("ty",[(0,.33*math.cos(a),.33*math.sin(a)) for a in[i*2*PI/28 for i in range(28)]],.020,"tyre",True)]+[curve("sp",[(0,.31*math.cos(a),.31*math.sin(a)),(0,-.31*math.cos(a),-.31*math.sin(a))],.004,"rim") for a in[i*PI/5 for i in range(5)]]; parent(P_,h); w.append(h); P.append(h)
    BB,ST,HD=(0,-.10,.30),(0,-.26,.86),(0,.36,.84)
    for a,b,r in((BB,ST,.018),(BB,HD,.02),(ST,HD,.018),((0,-.52,.34),BB,.014),((0,-.52,.34),(0,-.22,.72),.012),((0,.52,.34),HD,.017),(HD,(0,.33,1.0),.016),((-.27,.24,1.03),(.27,.24,1.03),.014)): P.append(curve("fr",[a,b],r,m))
    P+=[box("sd",(0,-.28,.90),(.17,.27,.07),"tyre",.03),ball("li",(0,.42,.80),.05,"lampf"),box("rk",(0,-.52,.72),(.16,.34,.02),"iron",.004)]; parent(P,e); return e,w
def rider(name,j,p,h):
    e,w=bike(name); g=figure(name+"F",j,p,h); eyes(g); g["root"].location=(0,-.24,.12); g["root"].parent=e; rot(g["head"],0,.12)
    for k,s in(("L",-1),("R",1)): a,b=ik(k,(s*.25,.46,.88)); g["sh"+k].rotation_euler=a; g["el"+k].rotation_euler=(b,0,0)
    return e,w,g
def ride(e,w,g,t0,t1,a,b):
    d=math.dist(a,b); e.rotation_euler[2]=math.atan2(b[1]-a[1],b[0]-a[0])-PI/2; keys(e,"location",[(t0,(*a,0)),(t1,(*b,0))],"LINEAR")
    for h in w: keys(h,"rotation_euler",[(t0,(0,0,0)),(t1,(-d/.34,0,0))],"LINEAR")
    for f in range(fr(t0),fr(t1)+1):
        ph=(f-fr(t0))/FPS*7.5
        for k,o in(("L",0),("R",PI)): c=math.sin(ph+o); g["hip"+k].rotation_euler[0]=.98+.38*c; g["kn"+k].rotation_euler[0]=-(1.02+.42*c); [g[n+k].keyframe_insert("rotation_euler",frame=f) for n in("hip","kn")]
def seat(g,z_hip,x,y,h,t=0,sp=.10):
    g["root"].location=(x,y,z_hip-.86); g["root"].rotation_euler=(0,0,h)
    for k,s in(("L",-1),("R",1)): g["hip"+k].rotation_euler=(PI/2-.05,0,-s*sp); g["kn"+k].rotation_euler=(-PI/2+.05,0,0)
def arm(g,k,L): X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def look(g,L): keys(g["head"],"rotation_euler",[(t,(p,0,y)) for t,p,y in L])
def cat(name,loc,m="lf1"):
    c=grp(name,[ball("cb",(0,0,.15),.13,m,(.85,1,1.25)),*[ball("cp",(s*.055,-.11,.035),.035,"signw",(1,1.2,.8),12) for s in(-1,1)],curve("ct",crom([(.08,.05,.05),(.22,.06,.03),(.30,-.02,.03),(.28,-.10,.05)],6),.022,m)],loc)
    h=grp(name+"H",[ball("cc",(0,-.02,.36-.34),.085,m,(1.05,.95,.95)),*[lathe("ce",[(.032,0),(.004,.065)],m,(s*.048,-.01,.075),n=12) for s in(-1,1)],*[ball("cy",(s*.032,-.092,.035),.016,"ink",(1,.6,1.2),12) for s in(-1,1)],ball("cn",(0,-.10,.005),.011,"flower",seg=8)],(0,0,.34)); h.parent=c; return c,h
for n,c in dict(lf1=(.80,.30,.03),).items(): m_(n,c,.7)
def helmet(g,m="yel"):
    parent([lathe("he",[(.155,.115),(.150,.125),(.125,.13),(.122,.17),(.10,.215),(.06,.245),(.01,.255)],m,sy=1.1),box("hb",(0,.14,.122),(.16,.10,.015),m,.006)],g["head"]); parent([lathe("vs",[(.196,1.16),(.202,1.19),(.202,1.22),(.199,1.25)],"refl",sy=.68),lathe("vs",[(.176,.95),(.178,.98),(.180,1.01),(.180,1.04)],"refl",sy=.68)],g["root"])
# =============== ACTION ===============
# where the border is, and to which country the front door belongs
keys(LINE,"location",[(0,(1.35,0,0)),(.35,(.95,0,0)),(2.05,(-2.7,0,0)),(3.1,(-6.6,0,0)),(c1,(SX,0,0)),(c3,(CX,0,0)),(c4,(VX,0,0)),(c5,(BX,0,0)),(c7,(2.15,0,0)),(19.36,(2.15,0,0)),(19.72,(.12,0,0)),(20.42,(.12,0,0)),(20.78,(2.15,0,0)),
 (c8,(2.05,0,0)),(23.55,(2.05,0,0)),(23.85,(1.95,0,0)),(c9,(1.95,0,0)),(25.72,(1.95,0,0)),(25.95,(1.72,0,0)),(26.80,(1.72,0,0)),(27.12,(.0,0,0)),(c10,(0,0,0)),(37.4,(0,0,0)),(c14,(400,0,0)),(c15,(0,0,0)),(42.5,(0,0,0))])
keys(LINE,"scale",[(0,(1,1,1)),(36.05,(1,1,1)),(36.3,(2.2,1,1)),(36.7,(1,1,1)),(41.72,(1,1,1)),(41.95,(2.6,1,1)),(42.4,(1.2,1,1))])
keys(TINT,"location",[(0,(1.35,0,0)),(.35,(.95,0,0)),(2.05,(-2.7,0,0)),(3.1,(-6.6,0,0)),(c7,(9,0,0)),(19.62,(9,0,0)),(19.64,(3.2,0,0)),(19.86,(-3.2,0,0)),(20.62,(-3.2,0,0)),(20.86,(3.2,0,0)),(21.7,(3.2,0,0)),(c8,(9,0,0)),(27.02,(9,0,0)),(27.04,(3.2,0,0)),(27.30,(-3.2,0,0)),(36.12,(-3.2,0,0)),(36.45,(3.2,0,0)),(42.5,(3.2,0,0))])
for o_ in(LINE,TINT):
    for fc in fcurves(o_):
        for k in fc.keyframe_points:
            if k.co.x<fr(2.2) and fc.data_path=="location": k.interpolation="LINEAR"
# --- 0.0 the border slides through the house, the house stands still
FL.rotation_euler[2]=0; flip(.72,"nl"); 
keys(HOUSEG,"location",[(2.22,(0,0,0)),(2.28,(.06,0,0)),(2.36,(-.06,0,0)),(2.44,(.04,0,0)),(2.52,(-.02,0,0)),(2.60,(0,0,0))]); snd("thud",2.26,1.0,pitch=.6); snd("glass_light",2.34,.5); snd("leaves",.15,.7); snd("leaves",.95,.6); snd("bird",.35,.5); snd("creak",.05,.6,pitch=.5,dur=1.0)
SM=[]
for i in range(9):
    o=ball("smk",(1.5,4.2,5.9),.17,"fwht",seg=12); t=-1.6+.62*i
    t0,t1=max(0,t),min(c1-.06,t+2.6); P=lambda x:(1.5+.25*(x-t),4.2,5.9+.88*(x-t)); Z=lambda x:.35+.38*(x-t) if x-t<2.0 else max(.001,1.11*(1-(x-t-2.0)/.6)); K=sorted({t0,t1,*[x for x in(t+2.0,) if t0<x<t1]})
    if t1-t0<.15: visible(o,[]); continue
    keys(o,"location",[(x,P(x)) for x in K],"LINEAR"); keys(o,"scale",[(x,(Z(x),)*3) for x in K],"LINEAR"); visible(o,[(t0,t1 if t1<c1-.07 else c1)])
CTA,CTAH=cat("CATA",(-.0,-.55,.05)); CTA.scale=(1.35,)*3; visible(CTA,[(0,c1),(c7,c8)])
keys(CTAH,"rotation_euler",[(0,(0,0,.9)),(1.2,(0,0,.3)),(1.9,(0,0,-1.0)),(3.1,(0,0,-.9)),(c7,(0,0,.9)),(19.3,(0,0,.9)),(19.75,(0,0,.1)),(20.4,(0,0,.1)),(20.85,(0,0,.95)),(21.7,(0,0,.8))]); snd("cat",2.75,.5)
# --- 3.2 town street
g=figure("P1","coat1","jean","hat"); eyes(g); walk(g,c1,c2,(sx(-1.9),3.0),(sx(1.35),3.35),step="step_stone",vol=.5); visible(g["root"],[(c1,c2)]); P1=g
g=figure("P2","coat2","beige","hair"); eyes(g); walk(g,c1,c2,(sx(2.1),5.4),(sx(-1.0),5.0),step="step_stone",vol=.35,ph0=1); visible(g["root"],[(c1,c2)])
g=figure("P3","plum","jean","hair2"); eyes(g); walk(g,c1,c2,(sx(-2.2),9.0),(sx(.9),8.6),ph0=2); visible(g["root"],[(c1,c2)])
e,w,g=rider("B1","coat3","jean","hair"); ride(e,w,g,c1,c3-.06,(sx(1.25),12.5),(sx(1.35),-7)); visible(e,[(c1,c3)]); snd("bike_bell",3.75,.7); snd("machine",c1,.15,dur=2.0,pitch=1.6)
e,w,g=rider("B2","green","beige","hair2"); ride(e,w,g,c2,c3-.06,(sx(-1.3),6),(sx(-1.1),20)); visible(e,[(c2,c3)]); snd("bike_bell",6.3,.35)
for i,(j,p,h,a,b,s) in enumerate((("coat1","jean","hat",(-3.0,12),(3.1,13.5),0),("coat2","beige","hair",(2.9,21),(-2.8,20),1),("coat3","jean","hair2",(-3.0,3.5),(-3.0,8),2),("plum","beige","hair",(3.0,17),(3.0,12),3),("green","jean","hair2",(-2.2,28),(2.6,28.5),4))):
    g=figure("Q%d"%i,j,p,h); walk(g,c2,c3,(sx(a[0]),a[1]),(sx(b[0]),b[1]),ph0=s); visible(g["root"],[(c2,c3)])
[snd("step_stone",5.6+.42*i,.22) for i in range(6)]; snd("bird",5.7,.5); snd("bird",7.4,.4)
# --- 8.4 shop
def cbox(n,x,y,z,dx,dy,dz,m,b=.01): return box(n,(CX+x,y,z),(dx,dy,dz),m,b)
cbox("sf",0,0,-.05,9,9,.1,"floorS",0); cbox("sw",0,2.2,1.8,9,.1,3.7,"wallS",0); cbox("ct",0,.1,.98,3.6,.75,.08,"woodS",.015); cbox("cf",0,.05,.47,3.4,.60,.94,"shelfS",.01)
for x in(-1.35,-.68,0,.68,1.35): cbox("cp",x,-.27,.48,.58,.03,.72,"woodS",.012)
for z in(1.35,1.85,2.35): cbox("sh",0,1.98,z,3.8,.36,.05,"woodS",.008)
q=random.Random(8)
for z in(1.38,1.88,2.38):
    x=-1.75
    while x<1.75:
        k=q.random(); m=q.choice(("bread","bread2"))
        if k<.5: ball("br",(CX+x+.13,1.95,z+.09),.13,m,(1.1,.9,.72),16); x+=.32
        elif k<.8: [cyl("bg",(CX+x+.05+.09*i,1.95,z+.22),.035,.44,"bread2",.028,rot=(.12,.05*i,0),n=12) for i in range(3)]; x+=.34
        else: box("bl",(CX+x+.17,1.95,z+.085),(.30,.20,.17),m,.07,5); x+=.40
BK=figure("BK","fwht","fwht","hair2"); eyes(BK); stand(BK,c3,CX-.38,.95,PI); visible(BK["root"],SHOP); parent([lathe("bh",[(.112,.155),(.115,.195),(.15,.22),(.16,.29),(.10,.33),(.01,.335)],"fwht")],BK["head"])
CU=figure("CU","coat2","jean","hair"); eyes(CU); stand(CU,c3,CX+.98,-.66,.30); visible(CU["root"],SHOP)
LO=grp("LOAF",[ball("lo",(0,0,.08),.17,"bread",(1.35,.8,.62),20),*[box("lc",(x,0,.178-x*x*2.2),(.022,.13,.016),"bread2",.008,rot=(0,0,.4)) for x in(-.12,-.04,.04,.12)]],(CX-.5,.12,1.02))
lx(LO,[(c3,CX-.50),(8.60,CX-.50),(9.02,CX+.34),(c4,CX+.36)]); visible(LO,SHOP); snd("wood_light",8.62,.6); snd("cloth",8.75,.7,dur=.3)
arm(BK,"L",[(c3,(-.10,.60,1.12)),(8.60,(-.10,.60,1.12)),(8.95,(-.46,.66,1.13)),(9.25,(-.30,.45,1.12)),(c4,(-.30,.45,1.10))]); arm(BK,"R",[(c3,(.26,.45,1.10)),(c4,(.26,.45,1.10))])   # his front looks to the camera, so his right hand is on the left
CO=[cyl("coi",(0,0,0),.045,.012,"brass",n=20,bev=.002) for _ in range(3)]
for i,o in enumerate(CO): keys(o,"location",[(c3,(CX+.62+.02*i,-.16,1.03+.013*i)),(9.02+.1*i,(CX+.62+.02*i,-.12,1.03+.013*i)),(9.36+.1*i,(CX-.42+.12*i,-.12,1.028))]); visible(o,SHOP); snd("coin",9.10+.1*i,.8)
arm(CU,"L",[(c3,(-.18,.52,1.10)),(9.02,(-.18,.52,1.10)),(9.42,(-.52,.42,1.12)),(c4,(-.48,.40,1.12))]); arm(CU,"R",[(c3,(.25,.15,.88)),(c4,(.25,.15,.88))]); look(BK,[(c3,.1,.3),(9.0,.25,.35),(c4,.05,.5)]); look(CU,[(c3,-.15,.1),(9.6,-.25,.3)])
# --- 9.7 living room: two people at one table, a glass meets a glass on the border
def vbox(n,x,y,z,dx,dy,dz,m,b=.01): return box(n,(VX+x,y,z),(dx,dy,dz),m,b)
vbox("vf",0,0,-.05,9,9,.1,"floorS",0); vbox("vw",0,1.9,1.8,9,.1,3.7,"wallS",0); vbox("vsk",0,1.83,.08,9,.03,.16,"shut",.004)
vbox("vwin",0,1.84,1.95,1.7,.06,1.4,"shut",.01); [vbox("vg",x,1.80,1.95,.72,.02,1.2,"sheet",0) for x in(-.4,.4)]; [box("vc",(VX+s*1.02,1.76,1.85),(.36,.07,1.9),"clothS",.03) for s in(-1,1)]
cyl("vt",(VX,0,.74),.40,.05,"clothS"); cyl("vtl",(VX,0,.37),.06,.72,"woodS"); cyl("vtc",(VX,0,.66),.39,.14,"clothS",.41,bev=0)
lathe("bowl",[(.05,.765),(.17,.80),(.20,.88),(.19,.88)],"fwht",(VX,.10,0)); [ball("fru",(VX+a,.10+b,.90),.062,m,seg=14) for a,b,m in((-.08,0,"petal2"),(.07,.05,"fyel"),(.02,-.07,"doorU"),(0,.09,"petal"))]
cyl("vlc",(VX,0,2.75),.008,1.0,"iron"); VLP=lathe("vl",[(.05,.22),(.10,.20),(.27,.0),(.26,.0)],"iron",(VX,0,2.12)); ball("vlb",(VX,0,2.14),.06,"glow",seg=14)
for s,j,h in((-1,"coat1","hair2"),(1,"green","hair")):
    vbox("chs",s*.65,0,.44,.44,.44,.05,"woodS"); vbox("chb",s*.86,0,.80,.05,.40,.75,"woodS"); [vbox("chl",s*.65+a,b,.22,.04,.04,.44,"woodS",.004) for a in(-.19,.19) for b in(-.19,.19)]
    g=figure("V%d"%s,j,"jean","hair" if s>0 else "hair2"); eyes(g); seat(g,.53,VX+s*.61,0,s*PI/2); visible(g["root"],LIV); k="R" if s<0 else "L"; kk="L" if s<0 else "R"
    # front of the figure looks to the table; the arm nearest to the camera holds the glass
    q=1 if k=="R" else -1; GL=[(c4,(.16*q,.42,1.42)),(9.95,(.14*q,.44,1.46)),(10.28,(.10*q,.520,1.50)),(10.42,(.10*q,.47,1.49)),(10.88,(.14*q,.34,1.62))]
    m=lathe("gl",[(.035,0),(.037,.008),(.007,.014),(.007,.09),(.040,.115),(.050,.20),(.046,.21)],"wine",n=20); keys(m,"location",[(t,(VX+s*(.61-p[1]-.03),-.03-abs(p[0]),p[2]-.33-.06)) for t,p in GL]); keys(m,"rotation_euler",[(c4,(0,0,0)),(10.0,(0,0,0)),(10.28,(0,-s*.16,0)),(10.5,(0,0,0)),(10.88,(0,s*.45,0))]); visible(m,LIV)
    arm(g,k,[(t,(p[0],p[1],p[2])) for t,p in GL]); arm(g,kk,[(c4,(-.22*q,.36,1.17)),(10.9,(-.22*q,.36,1.17))]); look(g,[(c4,-.05,0),(10.3,.08,0),(10.9,.12,0)])
snd("glass_light",10.28,1.1); snd("glass_light",10.31,.6,pitch=1.2); snd("cloth",9.9,.4)
# --- 11.0 bedroom from above
def bbox(n,x,y,z,dx,dy,dz,m,b=.01,seg=3,**k): return box(n,(BX+x,y,z),(dx,dy,dz),m,b,seg,**k)
bbox("bf",0,-1,-.05,9,9,.1,"floorS",0); bbox("bw",0,1.42,1.8,9,.1,3.7,"wallS",0); bbox("rug",0,-1.0,.012,3.2,1.9,.024,"clothS",.012)
bbox("bfr",0,0,.24,2.16,2.2,.26,"woodS",.03); bbox("bm",0,0,.46,2.04,2.08,.28,"clothS",.07,5); bbox("hdb",0,1.14,.78,2.24,.10,1.25,"woodS",.04,4); bbox("ftb",0,-1.13,.42,2.18,.08,.52,"woodS",.03,4)
for s in(-1,1): bbox("pw",s*.52,.74,.66,.80,.46,.17,"pillS",.08,6,rot=(.12,0,0)); [bbox("bl",s*1.0,y,.08,.10,.10,.18,"woodS",.01) for y in(-1.0,1.0)]
for s in(-1,1):
    bbox("ns",s*1.48,.95,.30,.48,.44,.55,"woodS",.015); bbox("nsd",s*1.48,.72,.36,.38,.02,.18,"shelfS",.008); ball("nsk",(BX+s*1.48,.70,.36),.02,"brass"); lathe("la",[(.09,0),(.09,.02),(.02,.04),(.015,.25)],"brass",(BX+s*1.48,1.0,.575)); o=lathe("lsh",[(.16,.0),(.10,.20)],"shade",(BX+s*1.48,1.0,.80)); o.visible_shadow=False
    light("POINT","bul",(BX+s*1.48,1.0,.90),(0,0,0),9,(1,.72,.42),BEDR,shadow_soft_size=.08)
    f=grp("bflag",flagpanel(.42,.28,.012,be=s<0,nl=s>0),(BX+s*.62,1.30 if s<0 else 1.30,1.86),0 if s<0 else PI); f.scale=(1.25,)*3; bbox("bfp",s*.62,1.33,1.86,.62,.03,.44,"shut",.01)
def cocoon(m1,m2):
    n=40; pr=[(.10,.14),(.17,.18),(.205,.40),(.225,.80),(.24,1.15),(.235,1.34),(.20,1.42),(.16,1.43)]; v=[(r*math.cos(2*PI*i/n),.88*r*math.sin(2*PI*i/n),z) for r,z in pr for i in range(n)]; f=[];mi=[]
    for k in range(len(pr)-1):
        for i in range(n): j=(i+1)%n; f.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i)); mi.append((i//4)%2)
    f.append(tuple(range(n))[::-1]); mi.append(0); me=bpy.data.meshes.new("coc"); me.from_pydata(v,[],f); o=link(bpy.data.objects.new("coc",me)); [me.materials.append(M[x]) for x in(m1,m2)]
    for p,k in zip(me.polygons,mi): p.material_index=k
    smooth(o); return o
def nightcap():
    P=[lathe("nc",[(.113,.11),(.120,.135),(.120,.165),(.108,.17)],"strB",sy=1.02),lathe("nd",[(.112,.16),(.095,.23),(.055,.30),(.02,.38),(.005,.40)],"strA",sy=1.02,rot=(.10,.18,0)),ball("ne",(.075,-.04,.395),.032,"strB",seg=12)]
    for o in P: o.location.z+=.035; o.location.y-=.012
    return P
SL=figure("SL","pjA","pjA","hair2"); parent([*[box("lid",(s*.040,.103,.112),(.036,.010,.007),"ink",.003) for s in(-1,1)],box("mo",(0,.100,.055),(.03,.01,.006),"ink",.003),*nightcap()],SL["head"]); parent([cocoon("strA","strB")],SL["root"])
for k in("L","R"): SL["sh"+k].scale=(.001,)*3
RO=empty("ROLL",(BX-.50,-.02,.85)); SL["root"].parent=RO; SL["root"].location=(0,.92,0); SL["root"].rotation_euler=(PI/2,0,PI); SL["root"].location=(0,-.92,0)
visible(RO,[(c5,c6)])
keys(RO,"location",[(c5,(BX-.50,-.02,.84)),(11.5,(BX-.50,-.02,.855)),(12.05,(BX-.50,-.02,.84)),(12.50,(BX-.50,-.02,.85)),(12.68,(BX-.56,-.02,.85)),(13.0,(BX-.10,-.02,.90)),(13.40,(BX+.52,-.02,.85)),(13.55,(BX+.47,-.02,.84)),(13.70,(BX+.50,-.02,.845)),(14.2,(BX+.50,-.02,.86)),(14.55,(BX+.50,-.02,.845))]); keys(RO,"rotation_euler",[(c5,(0,-.05,0)),(12.5,(0,.03,0)),(12.68,(0,-.22,0)),(13.40,(0,2*PI+.12,0)),(13.55,(0,2*PI-.06,0)),(13.70,(0,2*PI,0))]); snd("breath",11.05,.7); snd("breath",12.0,.6); snd("cloth",12.66,1.1,pitch=.7); snd("creak",12.9,.8,pitch=.7,dur=.4); snd("thud_soft",13.40,1.0,pitch=.8); snd("breath",13.95,.7)
BR=[(c5,(1,1,1)),(11.5,(1.05,1.10,1)),(12.05,(1,1,1)),(12.5,(1.05,1.10,1)),(12.68,(1,1,1)),(13.7,(1,1,1)),(14.2,(1.05,1.10,1)),(14.55,(1,1,1))]; keys(SL["root"],"scale",BR); keys(SL["head"],"rotation_euler",[(c5,(0,0,.05)),(11.45,(-.10,0,.12)),(12.0,(0,0,-.02)),(12.5,(-.08,0,.05)),(12.68,(0,0,0)),(13.7,(0,0,0)),(14.2,(-.10,0,.1)),(14.55,(0,0,.05))])
# --- 14.7 he sits up on the border: left? right?
SI=figure("SI","pjA","pjA","hair2"); eyes(SI); parent(nightcap(),SI["head"]); seat(SI,.74,BX,.42,PI); visible(SI["root"],[(c6,c7)]); keys(SI["root"],"rotation_euler",[(c6,(.95,0,PI)),(14.98,(-.10,0,PI)),(15.12,(0,0,PI)),(17.9,(0,0,PI))])
o=box("duv",(BX,-.42,.74),(1.96,1.18,.24),"clothS",.10,6); visible(o,[(c6,c7)]); snd("cloth",14.72,.9); snd("creak",14.9,.6,pitch=.8,dur=.3)
look(SI,[(c6,0,0),(15.2,0,0),(15.45,.15,1.0),(15.95,.15,1.0),(16.25,.15,-1.0),(16.62,.15,-1.0),(16.86,0,0),(17.3,.10,.0),(17.9,.05,.1)])
for k,s in(("L",-1),("R",1)): arm(SI,k,[(c6,(s*.33,.30,.98)),(16.72,(s*.33,.30,.98)),(16.98,(s*.52,.24,1.28)),(17.40,(s*.52,.24,1.26)),(17.75,(s*.33,.30,.98))])
snd("cloth",15.3,.5); snd("cloth",16.1,.5); snd("cloth",16.85,.7)
# --- 17.9 the front door decides
flagset(c7,"be"); flip(19.62,"nl"); flip(20.62,"be"); snd("latch",18.45,.7); snd("creak",18.55,.5,dur=.3); snd("door_close",21.25,.8)
keys(DL,"rotation_euler",[(c7,(0,0,0)),(18.42,(0,0,0)),(18.85,(0,0,-1.45)),(20.90,(0,0,-1.45)),(21.25,(0,0,0))])
RD=figure("RD","coat3","jean","hair"); eyes(RD); stand(RD,c7,HX+.02,.52,PI,.14); visible(RD["root"],[(18.35,21.3)]); look(RD,[(c7,.25,0),(19.3,.3,-.5),(19.75,.3,.55),(20.4,.3,.55),(20.85,.3,-.5),(21.2,0,0)])
arm(RD,"R",[(c7,(.24,.05,.85)),(21,(.24,.05,.85))]); keys(RD["shL"],"rotation_euler",[(c7,(0,.10,0))])
# --- 21.8 surveyors: measured again
def tripod():
    P=[curve("tp",[(0,0,1.28),(.42*math.cos(a),.42*math.sin(a),0)],.022,"yel") for a in(.5,2.6,4.7)]+[cyl("th",(0,0,1.31),.10,.05,"iron"),box("tb",(0,0,1.45),(.15,.20,.20),"yel",.03),cyl("tl",(0,.13,1.47),.045,.16,"iron",rot=(PI/2,0,0)),cyl("tl2",(0,-.12,1.47),.030,.10,"iron",rot=(PI/2,0,0)),box("tt",(0,0,1.58),(.05,.14,.04),"iron",.01)]; return P
TRI=grp("TRI",tripod(),(-.55,-5.2,0),-.62); visible(TRI,[(c8,c9)])
SA=figure("SA","coat2","beige","none_"); eyes(SA); helmet(SA); stand(SA,c8,-.95,-5.72,-.62); visible(SA["root"],[(c8,c9)]); keys(SA["root"],"rotation_euler",[(c8,(-.12,0,-.62)),(22.6,(-.12,0,-.62)),(22.9,(0,0,-.62)),(24.6,(0,0,-.62)),(25.0,(-.12,0,-.62))])
keys(SA["shL"],"rotation_euler",[(c8,(.3,.1,0)),(22.65,(.3,.1,0)),(22.95,(1.5,1.0,0)),(23.2,(1.5,.35,0)),(23.45,(1.5,1.0,0)),(23.7,(1.5,.35,0)),(23.95,(1.5,1.0,0)),(24.2,(1.4,.5,0)),(24.5,(.3,.1,0))]); rot(SA["elL"],c8,.35); arm(SA,"R",[(c8,(.18,.42,1.42)),(25,(.18,.42,1.42))])
SB=figure("SB","ovr","jean","none_"); eyes(SB); helmet(SB,"fred"); visible(SB["root"],[(c8,c9)])
POLE=empty("POLE"); parent([cyl("po",(0,0,.15+.3*i),.022,.30,("fred","fwht")[i%2],n=14) for i in range(7)],POLE); visible(POLE,[(c8,c9)])
stand(SB,c8,2.45,-2.5,PI+.5); f0=fr(23.0); walk(SB,23.0,24.1,(2.45,-2.5),(1.45,-2.55),step="step_stone",vol=.6,stop=True); keys(SB["root"],"rotation_euler",[(24.1,(0,0,PI/2)),(24.35,(0,0,PI+.3)),(25.2,(0,0,PI+.3))]); keys(SB["root"],"rotation_euler",[(22.75,(0,0,PI+.5)),(22.98,(0,0,PI/2))])
arm(SB,"R",[(c8,(.10,.38,1.15)),(25.2,(.10,.38,1.15))]); arm(SB,"L",[(c8,(-.02,.38,1.35)),(25.2,(-.02,.38,1.35))]); look(SB,[(c8,0,-.1),(24.3,0,0),(24.5,.35,0),(24.75,.35,0),(24.95,-.1,0)])
keys(POLE,"location",[(c8,(2.24,-2.84,.05)),(22.95,(2.24,-2.84,.05)),(23.1,(2.05,-2.6,.22)),(24.0,(1.12,-2.62,.22)),(24.3,(1.40,-2.93,.05)),(25.2,(1.40,-2.93,.05))]); snd("wood",24.30,.9,pitch=.8); snd("metal_light",22.1,.5); snd("click",22.45,.6); snd("cloth",22.9,.5); snd("cloth",23.4,.5)
# --- 25.3 the border moves, the door does not
flip(27.12,"nl"); snd("thud",27.24,1.1,pitch=.55); snd("glass_light",27.30,.5)
keys(HOUSEG,"location",[(27.18,(0,0,0)),(27.24,(.05,0,0)),(27.32,(-.05,0,0)),(27.40,(.03,0,0)),(27.5,(0,0,0))])
PO=figure("PO","coat1","jean","hat"); eyes(PO); stand(PO,c9,2.40,-2.1,PI-.5); visible(PO["root"],[(c9,c10)]); look(PO,[(c9,.35,.2),(26.8,.35,.2),(27.15,.35,-.55),(27.6,0,-.4),(28.1,.2,-.4)])
for k,s in(("L",-1),("R",1)): arm(PO,k,[(c9,(s*.25,.12,.85)),(27.12,(s*.25,.12,.85)),(27.34,(s*.15,.16,1.62)),(28.2,(s*.15,.16,1.62))])
# --- 28.2 the people inside want to stay Belgian
CASE_=[(c10,0),(28.24,0),(28.50,1.95),(28.62,1.80),(28.72,1.88)]
for s,e in CS:
    keys(e,"rotation_euler",[(0,(0,0,0))]+[(t,(0,0,s*v)) for t,v in CASE_]+[(c11-.05,(0,0,s*1.88)),(c11,(0,0,0))])
snd("latch",28.22,.8); snd("wood",28.50,1.0); snd("glass_light",28.53,.5)
WM=figure("WM","green","beige","hair2"); eyes(WM); MN=figure("MN","coat3","jean","hair"); eyes(MN); parent([ball("bun",(0,-.11,.20),.055,"hair2",seg=14)],WM["head"])
stand(WM,c10,-HX-.24,.42,PI,.14); stand(MN,c10,-HX+.27,.55,PI,.14)
for g in(WM,MN): visible(g["root"],[(c10,c11)])
keys(WM["root"],"location",[(c10,(-HX-.24,.9,.14)),(28.55,(-HX-.24,.34,.14))]); keys(MN["root"],"location",[(c10,(-HX+.27,1.1,.14)),(28.65,(-HX+.27,.42,.14))])
look(MN,[(c10,0,0),(28.75,.35,.55),(29.35,.35,.55),(29.6,.05,-.75),(30.1,.05,-.75),(30.35,.05,-.1),(31,.0,0)]); look(WM,[(c10,0,0),(28.75,.35,.65),(29.35,.35,.65),(29.6,.05,.75),(30.05,.05,.7),(30.3,-.05,.1),(31,-.05,0)])
WF=empty("WFLAG",(-HX,-.36,.985)); parent([boxes("wfl",[(-.31,0,-.27,.31,.02,.54,0),(0,0,-.27,.31,.02,.54,1),(.31,0,-.27,.31,.02,.54,2)],["fblk","fyel","fred"],0),cyl("wro",(0,0,0),.022,1.02,"shut",rot=(0,PI/2,0),n=14)],WF)
visible(WF,[(29.42,c11)]); keys(WF,"scale",[(29.42,(1,1,.02)),(29.62,(1,1,.02)),(29.86,(1,1,1.08)),(29.98,(1,1,.97)),(30.1,(1,1,1))]); keys(WF,"rotation_euler",[(29.62,(.5,0,0)),(29.9,(-.10,0,0)),(30.2,(.10,0,0)),(30.55,(-.02,0,0)),(31.0,(.06,0,0))])
[arm(WM,k,[(c10,(s_*.17,.32,1.10)),(29.15,(s_*.17,.32,1.10)),(29.40,(s_*.15,.46,1.45)),(29.66,(s_*.16,.52,1.10)),(30.0,(s_*.17,.40,1.06)),(31,(s_*.17,.40,1.06))]) for k,s_ in(("L",-1),("R",1))]; arm(MN,"L",[(c10,(-.2,.40,1.02)),(31,(-.2,.40,1.02))]); arm(MN,"R",[(c10,(.2,.40,1.02)),(30.1,(.2,.40,1.02)),(30.4,(.12,.42,1.60)),(30.55,(.12,.42,1.52)),(30.7,(.12,.42,1.60)),(31,(.12,.42,1.56))])
snd("cloth",29.64,1.2,pitch=.8); snd("wood_light",29.45,.5); snd("cloth",30.35,.6)
# --- 31.1 they do not move out, they move the door
CP=figure("CP","ovr","ovr","none_"); eyes(CP); parent([lathe("cc",[(.114,.13),(.120,.16),(.112,.22),(.05,.25),(.01,.255)],"capr",sy=1.05),box("cv",(0,.14,.145),(.17,.13,.016),"capr",.006)],CP["head"]); parent([lathe("belt",[(.170,.86),(.182,.875),(.182,.925),(.172,.94)],"tooth",sy=.70),box("bkl",(0,.125,.90),(.07,.02,.06),"brass",.006),box("poc",(.175,-.01,.83),(.06,.13,.14),"tooth",.015),box("bib",(0,.118,1.22),(.20,.02,.20),"nvy",.01)],CP["root"]); visible(CP["root"],[(c11,c13),(c15,60)])
def hammer(): return [cyl("hm",(0,0,0),.014,.30,"bread2",n=12),cyl("hh",(0,.01,.15),.028,.13,"iron",rot=(PI/2,0,0),n=16)]
walk(CP,c11,32.0,(2.75,-2.9),(2.1,-2.15),step="step_stone",vol=.7); 
MV=figure("MV","coat3","jean","hair"); eyes(MV); visible(MV["root"],[(c11,c13)]); stand(MV,c11,-1.92,-1.85,PI-.1)
CASEB=grp("SUIT",[box("s1",(0,0,.24),(.20,.62,.42),"tooth",.04),box("s2",(0,0,.24),(.215,.05,.43),"brass",.01),curve("s3",[(0,-.09,.45),(0,-.08,.51),(0,.08,.51),(0,.09,.45)],.014,"iron")],(-2.24,-1.98,.36)); visible(CASEB,[(c11,c13)])
keys(CASEB,"location",[(c11,(-2.24,-1.98,.36)),(31.50,(-2.24,-1.98,.36)),(31.70,(-2.32,-2.05,.05))],"QUAD"); keys(CASEB,"rotation_euler",[(31.70,(0,0,.3)),(31.80,(0,-.5,.3)),(31.98,(0,-1.5,.3))],"QUAD"); snd("thud",31.70,1.0,pitch=1.1); snd("wood",31.98,.8,pitch=.8)
arm(MV,"R",[(c11,(.27,.10,.86)),(31.50,(.27,.10,.86)),(31.68,(.36,.18,.95)),(32.0,(.18,.42,1.25)),(33.2,(.18,.42,1.25)),(33.35,(.25,.1,.85)),(33.6,(.25,.1,.85))]); arm(MV,"L",[(c11,(-.27,.10,.86)),(31.75,(-.27,.10,.86)),(32.0,(-.18,.42,1.25)),(33.2,(-.18,.42,1.25)),(33.35,(-.25,.1,.85))])
look(MV,[(c11,0,0),(31.45,.3,.35),(31.7,0,.3),(32.0,0,0)])
walk(MV,31.72,32.24,(-1.92,-1.85),(-2.28,-1.10)); keys(MV["root"],"rotation_euler",[(32.12,(0,0,-.3)),(32.25,(0,0,-PI/2))])
D0,D1=32.36,33.02
def slide(o,xa,xb,yo,t0,t1): keys(o,"location",[(t0,(xa,0,0)),(D0,(xa,yo,0))],"SINE"); keys(o,"location",[(D0,(xa,yo,0)),(D1,(xb,yo,0)),(t1-.05,(xb,-.12,0)),(t1,(xb,0,0))])
slide(DP,HX,-HX,-2.25,31.98,33.32); slide(WP,-HX,HX,-1.05,32.02,33.36)
walk(CP,D0-.04,D1,(1.38,-2.30),(-.10,-2.30),step="step_stone",vol=.5) if 0 else None
def push(g,xa,xb,y,sgn):
    r=g["root"]
    for f in range(fr(D0-.12),fr(D1)+1):
        t=(f-1)/FPS; u=max(0,min(1,(t-D0)/(D1-D0))); u=.5-.5*math.cos(PI*u); x=xa+(xb-xa)*u; r.location=(x,y,0); r.rotation_euler=(-.16,0,sgn*PI/2); r.keyframe_insert("rotation_euler",frame=f); pose(g,f,abs(x-xa)/1.1*2*PI,1,False)
push(CP,2.24,.14,-2.05,1); push(MV,-2.28,-.18,-1.0,-1)
for k,s in(("L",-1),("R",1)): arm(CP,k,[(c11,(s*.25,.12,.86)),(32.0,(s*.25,.12,.86)),(32.22,(s*.18,.46,1.28)),(D1,(s*.18,.46,1.28)),(33.25,(s*.3,.15,.95)),(33.45,(s*.10,.30,1.25)),(33.55,(s*.16,.30,1.25)),(33.65,(s*.10,.30,1.25)),(33.75,(s*.16,.30,1.25))])
for g_ in(CP,MV):
    for k in("hipL","hipR","knL","knR"): keys(g_[k],"rotation_euler",[(D1,tuple(g_[k].rotation_euler)),(D1+.14,(0,0,0))])
walk(CP,33.17,33.62,(.14,-2.05),(.92,-2.2),arms=False,stop=True,step="step_stone",vol=.5); keys(CP["root"],"rotation_euler",[(D1,(-.16,0,PI/2)),(33.17,(0,0,-PI/2+.2)),(33.62,(0,0,-PI/2+.1)),(33.9,(0,0,-PI*.8))]); keys(CP["root"],"location",[(D1,(.14,-2.05,0)),(33.16,(.14,-2.05,0))])
keys(MV["root"],"rotation_euler",[(D1,(-.16,0,-PI/2)),(33.25,(0,0,-PI/2)),(33.5,(0,0,-PI*.75))]); keys(MV["root"],"location",[(D1,(-.18,-1.0,0)),(33.35,(-.06,-1.2,0))])
snd("stone",32.0,1.2,pitch=.5); snd("wood_heavy",32.05,1.0,pitch=.6); snd("sawing",32.05,.0,dur=.1) if 0 else None; snd("ground",32.4,1.0,pitch=.6); snd("ground",32.7,.8,pitch=.6); snd("wood_heavy",33.31,1.5,pitch=.55); snd("stone",33.36,1.0,pitch=.6); snd("cloth",33.55,.5)
# --- 34.0 a few steps to the side: the door opens on the Belgian side
keys(DL,"rotation_euler",[(c12,(0,0,0)),(34.06,(0,0,0)),(34.42,(0,0,-1.75)),(34.55,(0,0,-1.66)),(37.4,(0,0,-1.66))]); snd("latch",34.05,.8); snd("creak",34.12,.6,dur=.25); snd("wood",34.45,.6)
W2=figure("W2","green","beige","hair2"); eyes(W2); parent([ball("bun",(0,-.11,.20),.055,"hair2",seg=14)],W2["head"]); KD=figure("KD","coat1","jean","hair"); eyes(KD); KD["root"].scale=(.66,)*3
visible(W2["root"],[(c12,c14)]); visible(KD["root"],[(c12,c14)])
def out(g,t0,t1,a,b,ph=0):
    walk(g,t0,t1,a,b,step="step_stone",vol=.5,ph0=ph)
    for f in range(fr(t0),fr(t1)+1): u=(f-fr(t0))/(fr(t1)-fr(t0)); y=a[1]+(b[1]-a[1])*u; z=.14 if y>-.42 else max(.045,.14-(-.42-y)*.4); g["root"].location=(a[0]+(b[0]-a[0])*u,y,z); g["root"].keyframe_insert("location",frame=f)
out(KD,c12,c13,(-HX+.02,.9),(-HX+.35,-1.75)); out(W2,c12,c13,(-HX-.02,2.0),(-HX-.12,-.75),1.0)
CP["shR"].rotation_euler=(0,0,0)
stand(CP,c12,.80,-2.0,PI/2+.5,.045); stand(MV,c12,-2.75,-1.8,-PI/2-.2,.045); rot(CP["root"],c12,0,0); rot(MV["root"],c12,0,0); look(MV,[(c12,0,0),(35.2,.1,0)]); look(CP,[(c12,0,0),(35.2,.1,.1)])
for g_ in(CP,MV):
    for k,s in(("L",-1),("R",1)): arm(g_,k,[(c12,(s*.25,.12,.86)),(35.2,(s*.25,.12,.86))])
# 35.25 the whole house turns Belgian again
visible(MV["root"],[(c11,c14)]); visible(CP["root"],[(c11,c14),(c15,60)])
stand(W2,c13,-1.75,-1.55,PI,.045); stand(KD,c13,-1.0,-1.95,PI,.045); stand(MV,c13,-2.3,-1.45,PI-.1,.045); stand(CP,c13,.75,-1.7,PI+.5,.045)
NG=figure("NG","plum","jean","hair"); eyes(NG); stand(NG,c13,2.05,-2.2,PI/2+.75,.045); visible(NG["root"],[(c13,c14)])
flip(36.35,"be"); snd("thud",36.45,.9,pitch=.6)
for g_,h0 in((W2,0),(KD,0),(MV,0),(CP,0),(NG,0)): look(g_,[(c13,0,.0),(35.5,-.15,.3*(1 if g_ is not NG else -1)),(36.4,-.3,.2)])
for g_,d in((W2,0),(KD,.08),(MV,.05)):
    for k,s in(("L",-1),("R",1)):
        arm(g_,k,[(c13,(s*.25,.12,.86)),(36.40+d,(s*.25,.12,.86)),(36.66+d,(s*.36,.06,1.90)),(36.9+d,(s*.44,.06,1.84)),(37.1+d,(s*.34,.06,1.90)),(37.35+d,(s*.44,.06,1.84))])
def hop(g,ts,h=.10,z=.045):
    r=g["root"]; p=tuple(r.location)
    for t in ts: keys(r,"location",[(t,(p[0],p[1],z)),(t+.13,(p[0],p[1],z+h)),(t+.26,(p[0],p[1],z))]); snd("step_stone",t+.26,.5)
hop(KD,(36.55,36.86,37.17)); hop(MV,(36.62,)); hop(W2,(36.72,))
for k,s in(("L",-1),("R",1)):
    L=[(c13,(s*.22,.34,1.20))]
    for i in range(7): t=35.95+.22*i; L+=[(t,(s*.20,.36,1.24)),(t+.11,(s*.035,.38,1.24))]
    arm(NG,k,L+[(37.5,(s*.2,.36,1.24))]); arm(CP,k,[(c13,(s*.25,.12,.86)),(36.4,(s*.25,.12,.86)),(36.7,(s*.27,.14,1.02)),(37.5,(s*.27,.14,1.02))])
[snd("fist",36.06+.22*i,.8,pitch=1.6) for i in range(7)]
# --- 37.5 America: a passport is stamped at a counter
def ubox(n,x,y,z,dx,dy,dz,m,b=.01,**k): return box(n,(UX+x,y,z),(dx,dy,dz),m,b,**k)
ubox("uf",0,3,-.05,16,16,.1,"carpA",0); ubox("uw",0,7,2.2,16,.1,4.5,"wallA",0); ubox("dk",0,.2,1.04,3.2,.95,.07,"deskA",.02); ubox("dk2",0,.25,.5,3.0,.75,1.02,"us",.02); ubox("dkt",0,-.13,.94,3.02,.02,.05,"shut",.004)
ubox("mon",1.05,.45,1.42,.62,.05,.42,"iron",.02,rot=(0,0,-.35)); ubox("mos",1.05,.47,1.14,.08,.08,.16,"iron",.01); ubox("mob",1.05,.45,1.085,.30,.22,.02,"iron",.008); ubox("pad",.50,.44,1.095,.22,.16,.04,"iron",.01); ubox("pad2",.50,.44,1.12,.18,.12,.012,"stp",.003)
ubox("uwin",0,6.92,2.35,9.4,.04,2.3,"skyw",0); ubox("uwb",0,6.88,1.55,9.4,.05,.75,"conc0",0)
for x in(-4.6,-2.3,0,2.3,4.6): ubox("uwf",x,6.80,2.35,.12,.10,2.4,"shut",0)
for z in(1.15,3.52): ubox("uwf",0,6.80,z,9.5,.12,.12,"shut",0)
PLN=grp("PLANE",[lathe("pf",[(.02,-1.7),(.16,-1.4),(.27,-.9),(.29,-.2),(.29,.9),(.26,1.3),(.10,1.7),(.01,1.78)],"fwht",rot=(0,PI/2,0)),plate("pt",[[(-1.75,.1),(-1.2,.15),(-1.55,.85),(-1.85,.85)]],.05,"fred",rot=(PI/2,0,0)),plate("pw",[[(.45,-.08),(-.15,-.08),(-.75,-.42),(-.50,-.42)]],.04,"rim",(0,-.27,0),rot=(PI/2,0,0)),*[box("pq",(-1.1+.22*i,-.285,.08),(.09,.02,.09),"nvy",0) for i in range(10)],*[cyl("pg",(x,-.05,-.38),.09,.06,"tyre",rot=(PI/2,0,0),n=16) for x in(-.3,1.1)]],(UX,6.60,2.40)); lx(PLN,[(c14,UX-3.4),(c15-.06,UX+2.4)],"LINEAR"); visible(PLN,USA)
for x in(-2.2,-1.1,1.1,2.2,3.3): cyl("qp",(UX+x,3.4,.5),.035,1.0,"rim"); cyl("qb",(UX+x,3.4,.02),.17,.04,"iron")
for x in(-2.2,1.1,2.2): curve("qr",[(UX+x+1.1*u,3.4,.92-.35*u*(1-u)) for u in[i/10 for i in range(11)]],.022,"nvy")
OF=figure("OF","nvy","nvy","hair"); eyes(OF); stand(OF,c14,UX-.05,.84,PI); visible(OF["root"],USA); parent([box("tie",(0,.128,1.30),(.05,.015,.24),"iron",.005)],OF["root"])
TV=figure("TV","coat1","jean","hat"); stand(TV,c14,UX+.60,-.66,.22); visible(TV["root"],USA)
for i,(x,j,h) in enumerate(((-1.7,"coat2","hair2"),(1.7,"coat3","hair"))): g=figure("UQ%d"%i,j,"jean",h); eyes(g); walk(g,c14,c15,(UX+x,4.6),(UX+x*.35,4.2),step=None); visible(g["root"],USA)
PS=empty("PASS"); parent([box("pc",(-.098,0,.006),(.20,.27,.012),"passp",.006),box("pc",(.098,0,.006),(.20,.27,.012),"passp",.006),box("pg",(-.096,0,.016),(.182,.25,.012),"page",.004),box("pg",(.096,0,.016),(.182,.25,.012),"page",.004),*[box("pl",(-.096+.0,.07-.035*i,.0225),(.12,.008,.002),"wallA",0) for i in range(4)]],PS); visible(PS,USA)
MK=empty("MARK",(.096,.0,.0235)); parent([curve("mk",[(.062*math.cos(a),.062*math.sin(a),0) for a in[i*2*PI/36 for i in range(36)]],.005,"fred",True),curve("mk",[(.045*math.cos(a),.045*math.sin(a),0) for a in[i*2*PI/36 for i in range(36)]],.0025,"fred",True),box("mb",(0,0,0),(.085,.018,.004),"fred",0)],MK); MK.rotation_euler[2]=.35; MK.parent=PS; visible(MK,[(38.45,c15)])
keys(PS,"location",[(c14,(UX+.42,-.05,1.078)),(37.62,(UX+.42,-.05,1.078)),(37.92,(UX+.0,.27,1.078)),(39.05,(UX+.0,.27,1.078)),(39.40,(UX+.40,-.02,1.078)),(40.0,(UX+.40,-.02,1.078))]); keys(PS,"rotation_euler",[(c14,(0,0,.3)),(37.92,(0,0,0)),(39.05,(0,0,0)),(39.4,(0,0,.25))])
STM=empty("STAMP"); parent([cyl("sa",(0,0,.02),.065,.04,"iron"),lathe("sb",[(.03,.04),(.016,.07),(.022,.12),(.036,.15),(.026,.185),(.01,.19)],"tooth",n=24)],STM); visible(STM,USA)
SPT=[(c14,(.50,.44,1.135)),(37.85,(.50,.44,1.135)),(38.10,(.34,.40,1.42)),(38.30,(.10,.32,1.46)),(38.44,(.096,.29,1.105)),(38.54,(.096,.29,1.105)),(38.78,(.26,.38,1.38)),(39.10,(.49,.44,1.16)),(40.0,(.50,.44,1.135))]
keys(STM,"location",[(t,(UX+x,y,z)) for t,(x,y,z) in SPT]); arm(OF,"L",[(t,(-(x+.05),.84-y,z+.17)) for t,(x,y,z) in SPT]); arm(OF,"R",[(c14,(.26,.38,1.14)),(38.9,(.26,.38,1.14)),(39.08,(.10,.50,1.14)),(39.30,(-.10,.52,1.14)),(39.7,(.20,.40,1.14))])
look(OF,[(c14,0,-.25),(37.9,.40,0),(39.3,.40,.0),(39.6,.0,-.5),(40.0,.0,-.45)]); arm(TV,"L",[(c14,(-.22,.80,1.14)),(37.62,(-.22,.80,1.14)),(37.88,(-.34,.88,1.14)),(38.1,(-.25,.55,1.10)),(39.2,(-.25,.55,1.10)),(39.45,(-.20,.80,1.14)),(40,(-.20,.80,1.14))]); arm(TV,"R",[(c14,(.25,.1,.85)),(40,(.25,.1,.85))])
snd("book_put",37.90,.6); snd("wood_heavy",38.44,1.4,pitch=1.1); snd("paper",39.12,.7); snd("wood",39.12,.5,pitch=1.3)
# --- 40.1 all this house needed was a carpenter
place_c=(.02,-1.45); stand(CP,c15,*place_c,.55,.045); rot(CP["root"],c15,0,0); keys(CP["root"],"rotation_euler",[(c15,(0,0,.62)),(42.4,(0,0,.62))])
HB=grp("HAMB",hammer(),(.235,-.02,.93)); HB.scale=(1.35,)*3; HB.parent=CP["root"]; visible(HB,[(c11,c13+2.2),(40.80,60)]); HA=grp("HAMH",hammer(),(0,.12,-.30)); HA.scale=(1.35,)*3; HA.rotation_euler=(-1.45,0,0); HA.parent=CP["elR"]; visible(HA,[(c15,40.80)])
arm(CP,"R",[(c15,(.44,.22,1.45)),(40.32,(.46,.20,1.58)),(40.62,(.34,.04,1.15)),(40.80,(.29,.02,.98)),(41.0,(.36,.12,.90)),(42.5,(.36,.14,.88))]); snd("leather",40.62,.8); snd("wood",40.80,.7)
DLA=[(c15,-.78),(41.14,-.78),(41.18,-.80),(41.80,.0),(42.5,0)]; keys(DL,"rotation_euler",[(t,(0,0,v)) for t,v in DLA]); snd("fist",41.16,.6,pitch=1.4); snd("creak",41.24,.6,dur=.4); snd("door_close",41.80,1.0,pitch=1.05)
arm(CP,"L",[(c15,(-.25,.12,.86)),(40.75,(-.25,.12,.86)),(41.02,(-.18,.42,1.38)),(41.16,(-.24,.52,1.40)),(41.34,(-.22,.50,1.38)),(41.8,(-.25,.14,.90))]); look(CP,[(c15,.2,-.3),(40.75,.2,-.3),(40.98,0,.35),(41.8,0,.3),(42.1,-.25,.2)])
# ---------- light ----------
light("SUN","sun",(-5,-7,8),(0,0,0),4.2,(1,.90,.74),HOUSE+TOWN,angle=.035)
light("POINT","inl",(-.6,2.0,2.5),(0,0,0),70,(1,.74,.44),HOUSE,shadow_soft_size=.2); light("POINT","inl2",(1.0,2.0,2.5),(0,0,0),70,(1,.74,.44),HOUSE,shadow_soft_size=.2)
def inlight(n,x,s_,e1=150,c1=(1,.90,.76),e2=60,c2=(.75,.86,1),y=-2.4,z=3.1,ty=.4): light("AREA",n+"k",(x-1.8,y,z),(x,ty,.9),e1,c1,s_,shape="DISK",size=1.2); light("AREA",n+"f",(x+2.1,y,z-.8),(x,ty,.9),e2,c2,s_,shape="DISK",size=1.8)
inlight("sh",CX,SHOP,190,e2=80); inlight("vi",VX,LIV,150,e2=80); light("POINT","vlp",(VX,0,2.05),(0,0,0),30,(1,.75,.45),LIV,shadow_soft_size=.1)
inlight("bd",BX,BEDR,120,e2=60,z=3.4,ty=0); inlight("us",UX,USA,170,e2=90); light("AREA","usb",(UX,4,4.2),(UX,6.5,1.5),220,(.9,.95,1),USA,shape="RECTANGLE",size=7,size_y=1.5)
daylight(((0,.62,1.05),(c3,.25,.6),(c7,.62,1.05),(c14,.30,.6),(c15,.62,1.05)))
# ---------- camera ----------
shots([
 (0,   (.55,-10.9,3.35),(0,0,2.72),     (.25,-10.3,3.15),(0,0,2.68)),
 (c1,  (sx(.55),-2.6,.62),(sx(-.05),6,1.15),  (sx(.25),.2,.78),(sx(0),8,1.35)),
 (c2,  (sx(.6),-6.5,6.0),(sx(0),12,1.6),  (sx(.2),6,17.5),(sx(0),35,2.0)),
 (c3,  (CX+.30,-3.25,1.95),(CX+.16,.4,1.20), (CX+.02,-2.95,1.85),(CX+.18,.4,1.20)),
 (c4,  (VX-.45,-3.15,1.75),(VX,0,1.05), (VX-.1,-2.75,1.62),(VX,0,1.10)),
 (c5,  (BX-.10,-2.35,4.35),(BX,.0,.55),   (BX+.12,-2.0,4.05),(BX,.02,.55)),
 (c6,  (BX+.28,-2.65,1.72),(BX,.4,1.22),(BX-.05,-2.15,1.60),(BX,.4,1.27)),
 (c7,  (1.9,-6.3,1.75),(.72,0,1.92),    (1.25,-5.6,1.75),(.72,0,1.95)),
 (c8,  (-2.3,-9.2,2.0),(.55,-2.0,1.45),  (-1.7,-8.9,1.95),(.65,-2.0,1.45)),
 (c9,  (2.0,-8.4,2.5),(.55,0,1.95),    (1.2,-7.6,2.3),(.45,0,2.0)),
 (c10, (-.35,-3.7,1.70),(-.92,0,1.22),   (-.62,-3.15,1.70),(-.96,0,1.20)),
 (c11, (.75,-10.6,2.4),(0,-.8,1.80),       (.2,-9.7,2.3),(0,-.8,1.80)),
 (c12, (.7,-6.0,1.7),(-.72,-.6,1.35),   (.2,-5.4,1.65),(-.72,-.6,1.32)),
 (c13, (-.35,-10.7,2.5),(-.06,-.4,2.0),    (-.1,-9.9,2.4),(-.04,-.4,2.02)),
 (c14, (UX-.35,-2.45,2.25),(UX+.10,.4,1.32),(UX-.22,-2.05,2.15),(UX+.08,.4,1.30)),
 (c15, (.95,-4.9,1.75),(-.55,-.4,1.45),  (1.2,-8.4,2.15),(-.05,-.2,2.2)),
],END)
cut_holds(CUT)
LA=lambda n,p,par=None:(lambda e:(setattr(e,"parent",par) if par else None,e)[1])(empty(n,p))
finish(END,{"BE":(LA("LBE",(-1.75,-3.1,.15),LINE),(0,0,0)),"NL":(LA("LNL",(.25,-3.1,.15),LINE),(0,0,0)),"BA":(LA("LBA",(sx(-1.6),14,8.4)),(0,0,0)),"B1":(LA("LB1",(BX-1.0,-.9,.8)),(0,0,0)),"N1":(LA("LN1",(BX+.08,-.9,.8)),(0,0,0)),"M1":(LA("LM1",(sx(-9),24,8)),(0,0,0)),"M2":(LA("LM2",(sx(3.5),24,8)),(0,0,0))},exposure=.05)
