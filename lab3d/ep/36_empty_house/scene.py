"""36 Nobody lives in this house. Sets: Brooklyn row (x around 0, fronts at y=0, shaft and tunnel below), London terrace (x around LX, open railway cutting behind)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import kit3d as K_
END=45.05; LX=-120; TY=8.0; TZ=-26.5; R=random.Random(36)
CUT=[2.9,5.8,9.3,10.75,13.3,19.5,22.1,24.35,26.95,28.75,30.5,31.72,32.95,36.65,38.55,40.45,42.6]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17=CUT
NIGHT=[(c1,c2),(c8,c9),(c16,c17)]; DAY=[(0,c1),(c2,c8),(c9,c16),(c17,50)]
# ---------- materials ----------
def bricks(name,c1_,c2_,mortar,sc=1.0,rough=.85):
    m=mat(name,c1_,rough); n=m.node_tree; b=n.nodes["Principled BSDF"]; L=n.links.new
    tc=n.nodes.new("ShaderNodeTexCoord"); s=n.nodes.new("ShaderNodeSeparateXYZ"); a=n.nodes.new("ShaderNodeMath"); a.operation="ADD"; k=n.nodes.new("ShaderNodeCombineXYZ"); t=n.nodes.new("ShaderNodeTexBrick")
    L(tc.outputs["Object"],s.inputs[0]); L(s.outputs[0],a.inputs[0]); L(s.outputs[1],a.inputs[1]); L(a.outputs[0],k.inputs[0]); L(s.outputs[2],k.inputs[1]); L(k.outputs[0],t.inputs["Vector"])
    t.inputs["Color1"].default_value=(*c1_,1); t.inputs["Color2"].default_value=(*c2_,1); t.inputs["Mortar"].default_value=(*mortar,1); t.inputs["Scale"].default_value=1; t.inputs["Brick Width"].default_value=.24*sc; t.inputs["Row Height"].default_value=.08*sc; t.inputs["Mortar Size"].default_value=.007*sc
    L(t.outputs["Color"],b.inputs["Base Color"]); bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; bp.inputs["Distance"].default_value=.01; bp.invert=True; L(t.outputs["Fac"],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); M[name]=m; return m
bricks("bred",(.46,.10,.055),(.36,.07,.04),(.40,.33,.28)); bricks("bbrown",(.30,.17,.11),(.24,.13,.085),(.33,.27,.22)); bricks("bcream",(.62,.50,.34),(.54,.42,.28),(.50,.45,.38)); bricks("bblue",(.20,.30,.40),(.17,.26,.36),(.28,.36,.43)); bricks("bgreen",(.24,.33,.25),(.20,.28,.21),(.30,.36,.30))
bricks("bin",(.34,.30,.27),(.28,.25,.23),(.22,.20,.19),1.3); bricks("blon",(.52,.42,.28),(.42,.33,.22),(.36,.32,.27),1.2)
bump(m_("stone",(.60,.53,.44),.8),50,.12); bump(m_("shaft",(.30,.33,.36),.9),18,.35,.01); bump(m_("stucco",(.86,.85,.80),.75),70,.06); m_("groove",(.52,.51,.48),.9)
m_("blk",(.004,.004,.006),.10,Coat_Weight=1.0); m_("grey",(.36,.38,.40),.75); m_("doorB",(.03,.13,.10),.22,Coat_Weight=.8); m_("doorN",(.02,.05,.16),.22,Coat_Weight=.8)
m_("stair",(.17,.25,.26),.45,Metallic=.4); m_("rail",(.95,.52,.03),.35,Coat_Weight=.4); m_("lampw",(1,.8,.5),.4,Emission_Color=(1,.66,.30,1),Emission_Strength=9)
m_("train",(.66,.68,.71),.28,Metallic=.75); m_("trainb",(.03,.20,.52),.3,Coat_Weight=.6); m_("trainr",(.62,.06,.04),.3,Coat_Weight=.6); m_("twin",(1,.85,.6),.4,Emission_Color=(1,.80,.50,1),Emission_Strength=3.2); m_("hlight",(1,1,.9),.3,Emission_Color=(1,.95,.8,1),Emission_Strength=25)
m_("air",(.8,.92,1),.4,Emission_Color=(.45,.75,1,1),Emission_Strength=.9); m_("lf1",(.80,.30,.03),.7); m_("lf2",(.72,.52,.05),.7); m_("lf3",(.50,.12,.03),.7)
m_("room",(.50,.34,.20),.9); m_("sil",(.03,.018,.012),.9); m_("wp1",(.62,.30,.24),.9); m_("wp2",(.24,.42,.40),.9); m_("wp3",(.72,.55,.26),.9); m_("rust",(.24,.12,.07),.8); m_("ballast",(.20,.18,.16),.95); bump(M["ballast"],14,1,.03)
m_("bird",(.30,.33,.40),.6); m_("birdd",(.11,.13,.17),.6); m_("beak",(.85,.42,.10),.5); m_("env",(.93,.90,.80),.7); m_("stamp",(.70,.10,.06),.7); fabric_("post",(.60,.05,.04)); fabric_("postb",(.04,.07,.16)); fabric_("bagm",(.36,.18,.07))
m_("doorin",(.10,.03,.02),.35,Coat_Weight=.6); m_("canm",(.10,.45,.38),.35,Coat_Weight=.4)
# ---------- small helpers ----------
def grp(name,objs,loc=(0,0,0)):
    e=empty(name,loc); parent(objs,e); return e
def inst(o,loc):
    q=bpy.data.objects.new(o.name,o.data); q.location=loc; C.objects.link(q)
    for m in o.modifiers:
        k=q.modifiers.new(m.name,m.type)
        for a in("width","segments","limit_method","split_angle"):
            if hasattr(m,a): setattr(k,a,getattr(m,a))
    return q
nwin=[]
def win(x,z,w=.95,h=1.7,y=0,kind="live",lit=False,fb=False,sill="stone",sil=0,pr=None):
    """a window on a front that looks to -y; returns its parts"""
    P=[boxes("wf",[(x,y-.03,z+h/2+.04,w+.16,.09,.08,0),(x,y-.03,z-h/2-.02,w+.16,.09,.06,0),(x-w/2-.04,y-.03,z,.08,.09,h,0),(x+w/2+.04,y-.03,z,.08,.09,h,0),(x,y-.05,z+.02,w,.05,.05,0),(x,y-.045,z+h*.25,.03,.035,h*.5,0)],["frame"],.008)]
    P.append(box("li",(x,y-.05,z+h/2+.19),(w+.40,.14,.22),sill,.015)); P.append(box("si",(x,y-.08,z-h/2-.10),(w+.36,.24,.10),sill,.015))
    if kind=="live":
        P.append(box("wr",(x,y-.008,z),(w,.012,h),"room",0))
        for s in(-1,1): P.append(box("wc",(x+s*(w/2-.13),y-.02,z),(.26,.012,h),"curtain",0))
        if lit: g=box("wl",(x,y-.016,z),(w,.006,h),"glow",0); visible(g,NIGHT); P.append(g)
        if sil:
            b=[(-.20,-.85),(.20,-.85),(.22,-.10),(.15,-.02),(.05,.02),(.09,.10),(.10,.20),(.06,.29),(0,.32),(-.06,.29),(-.10,.20),(-.09,.10),(-.05,.02),(-.15,-.02),(-.22,-.10)]
            g=plate("sil",[[(a,c) for a,c in b]],.006,"sil",(x,y-.024,z-.02),.001,rot=(math.pi/2,0,0)); visible(g,NIGHT); P.append(g)
            for a,b_ in NIGHT: keys(g,"location",[(a+(b_-a)*u,x+sil*.16*v) for u,v in((0,-1),(.3,.2),(.55,.1),(.99,1))],"SINE",0)
    else: P.append(box("wg",(x,y-.012,z),(w,.02,h),{"black":"blk","grey":"grey"}[kind],0))
    if fb:
        P.append(box("fb",(x,y-.20,z-h/2+.06),(w,.20,.18),"pot",.02))
        for i in range(12): P.append(ball("fl",(x+R.uniform(-w/2,w/2),y-.21+R.uniform(-.08,.08),z-h/2+.19+R.uniform(0,.10)),R.uniform(.035,.06),R.choice(["flower","lf2","foli","foli2","foli"]),seg=10))
    if pr: parent(P,pr)
    return P
# ---------- car (generic) ----------
def car(name,x,y,m,flip=False):
    e=empty(name,(x,y,-.10)); rows=[]
    # station x, floor z, half width, belt z, roof z, roof half width (0 = no cabin)
    st=[(-2.05,.38,.62,.62,.64,.50),(-2.00,.30,.76,.74,.78,.62),(-1.85,.24,.84,.84,.90,.70),(-1.55,.22,.87,.88,.96,.74),(-1.42,.22,.87,.89,.99,.74),(-.72,.22,.88,.91,1.40,.60),(-.40,.22,.88,.92,1.47,.60),(.35,.22,.88,.92,1.49,.60),(1.05,.22,.88,.92,1.46,.59),(1.42,.22,.87,.92,1.38,.58),(1.86,.24,.85,.92,1.02,.66),(1.98,.28,.80,.90,.95,.62),(2.05,.38,.68,.72,.76,.52)]
    for X,z0,w,zb,zr,wr in st:
        rows.append([(X,0,z0),(X,-w*.80,z0),(X,-w*.97,z0+.10),(X,-w,z0+(zb-z0)*.55),(X,-w*.955,zb),(X,-w*.93,zb+.015),(X,-wr,zr-.03),(X,-wr*.86,zr),(X,0,zr+.015)])
    n=len(rows[0]); v=[p for r in rows for p in r]; f=[];mi=[]
    for i in range(len(rows)-1):
        for k in range(n-1):
            f.append((i*n+k,(i+1)*n+k,(i+1)*n+k+1,i*n+k+1)); mi.append(0)
            if k==5 and 4<=i<=9: mi[-1]=1
            if k in(6,7) and i in(4,9): mi[-1]=1
    f+=[tuple(range(n)),tuple((len(rows)-1)*n+i for i in range(n))[::-1]]; mi+=[0,0]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me)); me.materials.append(M[m]); me.materials.append(M["glass"])
    for p,q in zip(me.polygons,mi): p.material_index=q
    mm=o.modifiers.new("m","MIRROR"); mm.use_axis=(False,True,False); mm.use_clip=True
    s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2; smooth(o); q=[o]
    for s_ in(-1,1):
        for X in(-1.28,1.25):
            q+=[cyl("ar",(X,s_*.80,.33),.375,.17,"tyre",rot=(math.pi/2,0,0)),cyl("ty",(X,s_*.82,.31),.315,.20,"tyre",rot=(math.pi/2,0,0),bev=.03),cyl("ri",(X,s_*.905,.31),.205,.05,"rim",rot=(math.pi/2,0,0)),cyl("hu",(X,s_*.935,.31),.05,.02,"dark",rot=(math.pi/2,0,0))]
            for i in range(5): a=i*2*math.pi/5; q.append(cyl("rh",(X+.125*math.cos(a),s_*.928,.31+.125*math.sin(a)),.034,.012,"tyre",rot=(math.pi/2,0,0),n=16,bev=0))
        q+=[box("mir",(-.78,s_*.96,.98),(.10,.16,.11),m,.04,4),box("hl",(-1.93,s_*.60,.66),(.14,.24,.11),"lampf",.04,4),box("tl",(1.97,s_*.62,.76),(.12,.20,.13),"lampr",.03,4)]
        for X in(-.05,.75): q.append(box("dh",(X,s_*.878,.80),(.15,.025,.03),"rim",.01))
    q+=[box("lp",(2.03,0,.55),(.05,.46,.10),"frame",.01),box("bu",(-2.03,0,.42),(.08,1.1,.12),"tyre",.03),box("bu",(2.02,0,.36),(.08,1.1,.10),"tyre",.03)]
    parent(q,e); 
    if flip: e.rotation_euler[2]=math.pi
    return e
def tree(x,y,s=1,seed=1):
    q=random.Random(seed); cyl("tr",(x,y,1.3*s),.12*s,2.6*s,"bark",.08*s)
    for i in range(20):
        a=q.uniform(0,6.28); r=q.uniform(0,.95)*s; z=2.7*s+q.uniform(0,1.7)*s; o=ball("fo",(x+r*math.cos(a),y+r*math.sin(a),z),q.uniform(.42,.68)*s,q.choice(["foli","foli2"]),seg=20)
        t=bpy.data.textures.get("cl") or bpy.data.textures.new("cl","CLOUDS"); t.noise_scale=.16; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=.28*s; d.texture_coords="GLOBAL"
# ========== BROOKLYN ==========
HW=2.6; RH=10.0
def cornice(cx,w,z,m,y=0,out=.38,ex=1):
    L=[(cx,y-.06,z-.42,w,.16,.16,0),(cx,y-.10,z-.10,w,.26,.30,0),(cx,y-out/2,z+.12,w+.06*ex,out+.12,.14,0),(cx,y-out/2-.03,z+.24,w+.12*ex,out+.20,.10,0)]
    n=int(w/.30)
    for i in range(n): L.append((cx-w/2+w*(i+.5)/n,y-.20,z-.08,.13,.22,.20,0))
    return boxes("cor",L,[m],.01)
def stoop(cx,m="stone",rails=True):
    P=[boxes("stp",[(cx,-.20,.44,1.9,.42,.12,0),(cx,-.20,.19,1.8,.40,.38,0),(cx,-.55,.27,1.8,.32,.12,0),(cx,-.55,.10,1.7,.30,.21,0),(cx,-.87,.11,1.8,.32,.12,0)],[m],.015)]
    if rails:
        for s in(-1,1): P+=[curve("srl",[(cx+s*.86,-1.0,.16),(cx+s*.86,-1.0,1.05),(cx+s*.86,-.30,1.45),(cx+s*.86,-.02,1.45)],.022,"iron"),*[curve("srp",[(cx+s*.86,-.85+.17*i,.2),(cx+s*.86,-.85+.17*i,1.12+.40*(.15+.17*i)/.7 if i<4 else 1.45)],.010,"iron") for i in range(5)]]
    return P
# --- the front of the house: one big cupboard door, hinge on the left
FR=empty("FRONT",(-HW,.15,0)); fp=[]
fp.append(boxes("fw",[(-(HW+.6)/2,.15,RH/2,HW-.6,.30,RH,0),((HW+.6)/2,.15,RH/2,HW-.6,.30,RH,0),(0,.15,(2.95+RH)/2,1.2,.30,RH-2.95,0),(0,.15,.25,1.2,.30,.5,0)],["bred"],0))
fp.append(boxes("fb",[(-(HW+.6)/2,.325,RH/2,HW-.62,.05,RH-.02,0),((HW+.6)/2,.325,RH/2,HW-.62,.05,RH-.02,0),(0,.325,(2.95+RH)/2,1.2,.05,RH-2.97,0),*[(0,.37,z,5.0,.06,.12,1) for z in(3.4,6.4,9.4)],*[(x,.37,6,.12,.06,7.5,1) for x in(-2.4,2.4)]],["shaft","stair"],0))
fp.append(boxes("fpl",[(-(HW+.62)/2,-.03,.26,HW-.62,.08,.50,0),((HW+.62)/2,-.03,.26,HW-.62,.08,.50,0)],["stone"],.012))
fp.append(cornice(0,2*HW,RH,"stone"))
BW=[(-1.7,1.9),(1.7,1.9)]+[(x,z) for z in(5.0,7.95) for x in(-1.7,0,1.7)]
for x,z in BW: fp+=win(x,z,kind="black")
fp+=[boxes("df",[(-.70,-.05,1.75,.20,.16,2.5,0),(.70,-.05,1.75,.20,.16,2.5,0),(0,-.07,3.12,1.75,.22,.28,0),(0,-.14,3.30,1.95,.38,.10,0)],["stone"],.015)]+stoop(0)
for o in fp: o.location.x+=HW; o.location.y-=.15; o.parent=FR
bpy.context.view_layer.update()
DR=empty("DOOR",(-.58,.14,.5)); dp=[box("dl",(.58,0,1.22),(1.16,.07,2.42),"doorin",.01)]
for z,h in((.55,.70),(1.30,.55),(2.0,.60)):
    for s in(-1,1): dp.append(box("dpn",(.58+s*.27,-.04,z),(.40,.03,h),"doorin",.012))
dp+=[ball("dkn",(1.05,-.08,1.05),.04,"brass"),ball("dkn",(1.05,.08,1.05),.04,"brass")]; parent(dp,DR); DR.location.x+=HW; DR.location.y-=.15; DR.parent=FR
FV=[(0,c6),(c8,60)]; visible(FR,FV)
# --- the shell behind it, and the shaft
SHELL=[boxes("shs",[(s*(HW-.1),3.05,RH/2,.18,5.5,RH-.05,0) for s in(-1,1)]+[(0,5.72,RH/2,5.2,.2,RH-.05,0)],["bin"],0)]
SHELL.append(boxes("shd",[(s*(HW-.1),3.05,TZ/2,.18,5.5,-TZ,0) for s in(-1,1)]+[(0,5.72,(TZ+4.1)/2,5.2,.2,-TZ-4.1,0)],["shaft"],0))
SHF=boxes("shf",[(0,.20,TZ/2,5.2,.2,-TZ-.02,0)],["shaft"],0); visible(SHF,[(0,c7),(c8,60)])
RF=grp("ROOF",[box("rf",(0,2.9,.08),(5.3,5.9,.16),"roofU",.02),box("rf2",(0,2.6,.35),(1.6,1.6,.5),"stone",.03)],(0,0,RH)); 
# one storey of steel stairs: landing at the front, down along the right wall, landing at the back, down along the left wall
def storey(name):
    L=[(0,.80,-.04,4.7,.98,.08,0),(0,4.95,-1.54,4.7,1.1,.08,0)]
    for i in range(1,8):
        y=1.30+3.1*(i-.5)/7.; L.append((1.86,y,-1.5*i/8-.03,1.0,.40,.05,0)); L.append((-1.86,4.40-3.1*(i-.5)/7.,-1.5-1.5*i/8-.03,1.0,.40,.05,0))
    L+=[(0,1.27,.02,2.7,.05,.14,1),(0,4.42,-1.48,2.7,.05,.14,1)]
    o=[boxes(name,L,["stair","rail"],.006)]
    rl=[[(1.34,1.30,1.0),(1.34,4.40,-.5)],[(-1.34,4.40,-.5),(-1.34,1.30,-2.0)],[(-1.34,1.27,1.0),(1.34,1.27,1.0)],[(-1.34,4.42,-.5),(1.34,4.42,-.5)],[(-1.34,1.27,.5),(1.34,1.27,.5)],[(1.34,1.30,.5),(1.34,4.40,-1.0)],[(-1.34,4.40,-1.0),(-1.34,1.30,-2.5)],[(1.34,1.30,-.10),(1.34,4.40,-1.60)],[(-1.34,4.40,-1.60),(-1.34,1.30,-3.10)]]
    for p in((-1.34,1.27,0),(1.34,1.27,0),(0,1.27,0),(-1.34,4.42,-1.5),(1.34,4.42,-1.5),(0,4.42,-1.5),(1.34,2.85,-.75),(-1.34,2.85,-2.25)): rl.append([p,(p[0],p[1],p[2]+1.0)])
    for a,b in rl: o.append(curve(name+"r",[a,b],.024,"rail"))
    o.append(ball(name+"l",(0,5.55,.75),.13,"lampw",(1,.7,1),16)); o.append(boxes(name+"lb",[(0,5.60,.92,.34,.10,.05,0)],["iron"],.01)); return o
base=storey("STY"); LV=[.5-3*k for k in range(-2,8)]; UPS=[]
for z in LV:
    q=[inst(o,o.location+Vector((0,0,z))) for o in base]
    if z>0: UPS+=q
for o in base: bpy.data.objects.remove(o)
UP=grp("UPSTAIRS",UPS); visible(UP,[(0,c6),(c6+1.95,60)])
for i,z in enumerate(LV):
    l=light("POINT","lp",(0,5.1,z+.70),(0,0,z),135 if z<1 else 110,(1,.68,.38),[(0,60)],shadow_soft_size=.15)
boxes("last",[(0,.80,TZ+2.96,4.7,.98,.08,0),(0,1.27,TZ+3.02,2.7,.05,.14,1)]+[(1.86,1.35+.225*i,TZ+2.75-.215*i,1.0,.24,.05,0) for i in range(13)],["stair","rail"],.006)
for a,b in(((1.34,1.30,TZ+4.0),(1.34,4.3,TZ+1.0)),((1.34,1.30,TZ+2.9),(1.34,4.3,TZ)),((-1.34,1.27,TZ+4),(1.34,1.27,TZ+4)),((-1.34,1.27,TZ+3.5),(1.34,1.27,TZ+3.5)),((1.34,4.3,TZ),(1.34,4.3,TZ+1))): curve("lr",[a,b],.024,"rail")
# --- tunnel at the bottom, parallel to the street
boxes("tun",[(0,(5.0+10.8)/2-2.4,TZ-.15,44,10.8,.3,0),(0,10.7,TZ+2,44,.3,4.4,0),(0,8.2,TZ+4.25,44,5.2,.3,0),*[(x,5.75,TZ+2.1,.5,.4,4.2,0) for x in[s*(2.75+3.3*i) for s in(-1,1) for i in range(6)]]],["shaft"],0)
boxes("trk",[(0,TY+s*.72,TZ+.10,44,.07,.14,0) for s in(-1,1)]+[(-22+.6*i,TY,TZ+.03,.22,2.2,.08,1) for i in range(74)],["rust","ballast"],0)
for x in(-13,-7.5,7.5,13): ball("tl",(x,10.4,TZ+3.2),.13,"lampw"); 
for x in(-9,0,9): light("POINT","tp",(x,6.4,TZ+3.7),(x,0,0),170,(1,.74,.45),[(0,60)],shadow_soft_size=.2)
def train(name,cars,stripe,L=13.0):
    """runs along +x; the front is at x=0"""
    e=empty(name); P=[]; W=1.32; bx=[]
    for c in range(cars):
        x0=-c*(L+.5)-L/2; prof=[(-W,.45),(-W,2.5),(-W+.18,2.95),(-W+.55,3.15),(W-.55,3.15),(W-.18,2.95),(W,2.5),(W,.45)]
        v=[];n=len(prof)
        for X in(x0-L/2,x0+L/2-.35,x0+L/2): v+=[(X,y*(.92 if X==x0+L/2 else 1),z if X<x0+L/2 else .45+(z-.45)*.95) for y,z in prof]
        f=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in(0,1) for i in range(n)]+[tuple(range(n)),tuple(2*n+i for i in range(n))[::-1]]
        me=bpy.data.meshes.new("tb"); me.from_pydata(v,[],f); o=link(bpy.data.objects.new("tb",me),"train"); b=o.modifiers.new("b","BEVEL"); b.width=.05; b.segments=2; P.append(o)
        for s in(-1,1):
            bx.append((x0,s*(W+.005),1.02,L-.5,.02,.20,1))
            for i in range(8):
                X=x0-L/2+.95+i*(L-1.9)/7
                if i in(1,4,6): bx+=[(X,s*(W+.012),1.62,1.05,.03,1.95,2),(X-.26,s*(W+.03),1.95,.40,.02,.85,0),(X+.26,s*(W+.03),1.95,.40,.02,.85,0)]
                else: bx.append((X,s*(W+.012),1.95,1.15,.03,.82,0))
        for q in(-.36,.30): bx.append((x0+q*L,0,.33,1.9,1.9,.40,3))
    bx+=[(.0,0,2.15,.05,1.55,.80,4),(.0,-.75,1.05,.08,.24,.16,5),(.0,.75,1.05,.08,.24,.16,5),(0,0,1.42,.04,2.2,.22,1),(.0,0,.62,.10,2.1,.22,3)]
    P.append(boxes("td",bx,["twin",stripe,"rim","iron","glass","hlight"],.015)); parent(P,e); return e
T1=train("TRAIN1",3,"trainb"); T1.location=(-60,TY,TZ+.12)
def ride(o,t0,t1,a,b,ax=0):
    keys(o,"location",[(t0,a),(t1,b)],"LINEAR",ax)
# --- neighbours
NB=[(-5.2,5.2,10.5,"bcream",True),(-10.4,5.2,9.6,"bblue",False),(-15.6,5.2,10.6,"bbrown",True),(5.2,5.2,9.7,"bbrown",True),(10.4,5.2,10.7,"bgreen",False),(15.6,5.2,9.8,"bcream",True)]
for k,(cx,w,h,m,l0) in enumerate(NB):
    boxes("ho",[(cx,3,h/2,w-.02,6,h,0)],[m],0); boxes("pl",[(cx,-.03,.26,w-.04,.08,.5,0)],["stone"],.012); cornice(cx,w-.06,h,"stone" if k%2 else "frame")
    s=-1 if cx<0 else 1; near=k in(0,3); dx=1.7*(-1 if cx<0 else 1)
    for fl,z in enumerate((1.9,4.95,7.75)):
        for j,q in enumerate((-1.7,0,1.7)):
            if fl==0 and q==dx: continue
            win(cx+q,z,lit=(fl*2+j+k)%4!=1,fb=near and((fl,j) in((1,1),(2,0),(2,2))),sill="stone" if k%2 else "frame",sil=(1 if j%2 else -1) if near and(fl,j) in((1,0),(1,2),(2,1),(0,1)) else 0)
    boxes("ndf",[(cx+dx-.62,-.05,1.7,.18,.14,2.4,0),(cx+dx+.62,-.05,1.7,.18,.14,2.4,0),(cx+dx,-.10,3.0,1.6,.28,.24,0)],["frame"],.012); box("ndd",(cx+dx,-.03,1.66),(1.06,.05,2.32),"doorB" if k%2 else "doorN",.01)
    for z,hh in((1.15,.8),(2.15,.8)): box("ndp",(cx+dx,-.065,z),(.74,.03,hh),"doorB" if k%2 else "doorN",.012)
    ball("ndk",(cx+dx+.40,-.10,1.55),.035,"brass"); stoop(cx+dx,rails=near)
# --- street
WALK=[paving("USP",-19,19,-3.6,2,1.8,1.8,["conc0","conc1"],.08,gap=.02,off=0),boxes("ucurb",[(-18+2*i,-3.70,-.10,1.985,.19,.22,0) for i in range(19)],["curb"],.02),box("uroad",(0,-12,-.22),(40,16.4,.2),"asph",0),box("under",(0,-1.8,-.14),(40,3.6,.11),"sand",0)]


TREE0=len(S.objects)
tree(-7.9,-2.6,1.15,3); tree(8.0,-2.6,1.2,5); tree(-15,-2.6,1.2,8); tree(15,-2.6,1.2,9)
CARX=car("CARX",-22,-5.4,"car3",True); CARX.location.z=-.12
CP=[car("CP1",-12.5,-5.0,"car1"),car("CP2",11.5,-5.0,"car2",True)]
for o in[*WALK,*CP]: visible(o,[(0,c7),(c8,60)])
visible(CARX,[(c2,c3)])
# --- ground cut open (only seen in the section)
SL=[]
for z1,z0,m in((0,-.9,0),(-.9,-3.2,1),(-3.2,-9.5,2),(-9.5,TZ+4.4,3)):
    for s in(-1,1): SL.append((s*(HW+10.05),5.5,(z1+z0)/2,20,10.6,z1-z0,m))
boxes("SOIL",SL,["sand","gravel","earth","deep"],0)
for i in range(150):
    x=R.choice((-1,1))*R.uniform(2.9,9.5); z=R.uniform(-21.5,-1.2); o=ball("pb",(x,.22,z),R.uniform(.07,.24),"peb%d"%R.randrange(1,3),(1.25,.5,R.uniform(.6,.9)),10); visible(o,[(c7,c8)])
box("dp2",(0,5.5,TZ-4.3),(44,10.6,8),"deep",0); boxes("yl",[(0,6.25,TZ+.02,44,.22,.04,0)],["rail"],0); light("POINT","btm",(0,3.0,TZ+3.0),(0,0,0),260,(1,.86,.68),[(c5,c6)],shadow_soft_size=.3)
# ========== LONDON ==========
def lx(x): return LX+x
LH=12.2; LG=[]; LRIGHT=[]
def london(cx,fake,dcol):
    """one terrace house 5 m wide: door and porch on the side of the middle"""
    P=[]; s=-1 if cx<0 else 1; d=-s*1.1; X=lx(cx); y=0
    if fake: P.append(boxes("lw",[(X,.75,LH/2,4.99,1.5,LH,0)],["stucco"],0)); P.append(boxes("lbk",[(X,1.52,LH/2-.02,4.99,.06,LH-.04,0)],["blon"],0))
    else: P.append(boxes("lw",[(X,6,LH/2,4.99,12,LH,0)],["stucco"],0)); q=cx-s*2.5; P.append(boxes("lsd",[(lx(cx-s*2.49),6.75,LH/2,.05,10.4,LH-.02,0)],["blon"],0))
    P.append(boxes("lgr",[(X,-.004,.62+.36*i,4.99,.02,.03,0) for i in range(8)],["groove"],0)); P.append(boxes("lbd",[(X,-.06,3.55,4.99,.16,.22,0),(X,-.04,.25,4.99,.10,.5,0),(X,-.04,6.75,4.99,.10,.14,0)],["stucco"],.012)); P.append(cornice(X,4.99,LH,"stucco",out=.5,ex=0))
    k="grey" if fake else "live"
    P+=win(X-d*1.35,1.95,1.10,1.75,kind=k,sill="stucco")
    for z,h in((5.15,2.1),(8.15,1.8),(10.55,1.25)):
        for q in(-1.25,1.25): P+=win(X+q,z,1.0,h,kind=k,sill="stucco")
    D=X+d; q=[]
    q+=[boxes("pdf",[(D-.66,-.03,1.60,.16,.10,2.61,0),(D+.66,-.03,1.60,.16,.10,2.61,0),(D,-.03,2.98,1.48,.10,.14,0)],["frame"],.01),box("pdd",(D,-.03,1.55),(1.14,.06,2.5),dcol,.01),box("pdg",(D,-.035,2.68),(1.0,.05,.22),"grey" if fake else "glow",.004)]
    for sx in(-1,1):
        for z,hh in((.95,.85),(1.98,.80)): q.append(box("pdp",(D+sx*.27,-.07,z),(.40,.03,hh),dcol,.012))
    q+=[ball("pkn",(D,-.12,1.46),.05,"brass")]
    if not fake: q+=[box("lbx",(D,-.10,1.30),(.34,.03,.09),"brass",.008)]
    for sx in(-1,1):
        c=(D+sx*.98,-1.35); q+=[lathe("col",[(.19,.30),(.19,.36),(.155,.40),(.150,1.2),(.128,2.95),(.17,3.02),(.18,3.10)],"stucco",(*c,0)),box("cob",(*c,.22),(.44,.44,.22),"stucco",.01),box("coc",(*c,3.14),(.40,.40,.08),"stucco",.01)]
    q+=[boxes("ent",[(D,-.78,3.32,2.45,1.62,.30,0),(D,-.80,3.52,2.65,1.75,.10,0)],["stucco"],.012),boxes("pst",[(D,-.78,.11,2.45,1.62,.22,0),(D,-1.76,.055,2.2,.34,.11,0)],["stone"],.012)]
    bl=[(D+a,-1.62,3.95,.05,.05,.66,0) for a in[-1.2+.2*i for i in range(13)]]+[(D,-1.62,4.28,2.5,.07,.06,0),(D-1.22,-.8,4.28,.06,1.6,.06,0),(D+1.22,-.8,4.28,.06,1.6,.06,0)]; q.append(boxes("bal",bl,["iron"],0)); P+=q
    rl=[(X-d*1.35+a,-1.35,.62,.035,.035,1.0,0) for a in[-1.0+.2*i for i in range(11)]]+[(X-d*1.35,-1.35,1.05,2.2,.05,.05,0)]; P.append(boxes("lrl",rl,["iron"],0))
    return P
london(-2.5,True,"doorB"); london(2.5,True,"doorN"); london(-7.5,False,"doorN"); london(-12.5,False,"doorB"); london(-17.5,False,"doorN"); london(-22.5,False,"doorB")
LRIGHT+=london(7.5,False,"doorB")+london(12.5,False,"doorN")
# street
def street(x0,n,name):
    return [boxes("lpv"+name,[(lx(x0+.9*i),-.45-.9*j,-.03,.885,.885,.06,R.randrange(4)) for i in range(n) for j in range(4)],["slab0","slab1","slab2","slab3"],.006),boxes("lcb"+name,[(lx(x0-.45+.9*n*(i+.5)/int(.9*n)),-3.68,-.07,.99,.16,.16,0) for i in range(int(.9*n))],["curb"],.015),box("lrd"+name,(lx(x0-.45+.45*n),-11.8,-.17),(.9*n,16,.1),"asph",0)]
street(-30.55,40,"L"); LRIGHT+=street(5.45,18,"R")
# the cutting behind the wall
PZ=-5.6; YE=24
boxes("pit",[(lx(-5.25),(1.5+YE)/2,PZ/2+.01,.5,YE-1.5,-PZ+.02,0)],["blon"],0); LRIGHT.append(boxes("pit",[(lx(5.25),(1.5+YE)/2,PZ/2+.01,.5,YE-1.5,-PZ+.02,0)],["blon"],0))
boxes("ptf",[(lx(0),10,PZ-.15,10.4,34,.3,0)],["ballast"],0)
boxes("pw",[(lx(s*4.35),.75,PZ/2-.005,1.5,1.5,-PZ-.01,0) for s in(-1,1)],["blon"],0)
arch=[(-3.6,-.012),(3.6,-.012),(3.6,-2.6)]+[(3.6*math.cos(a),-2.6+1.35*math.sin(a)) for a in[i*math.pi/16 for i in range(1,16)]]+[(-3.6,-2.6)]
plate("arch",[[(x,z) for x,z in arch]],1.5,"blon",(lx(0),.75,0),.002,rot=(math.pi/2,0,0))
box("dark",(lx(0),-7,PZ/2),(9.8,.2,-PZ),"blk",0); boxes("tsd",[(lx(s*4.3),-3.5,PZ/2-.2,1.2,7,-PZ-.4,0) for s in(-1,1)]+[(lx(0),-3.5,-.75,9,7,.5,0)],["blon"],0)
# soil under the street, seen when the wall is cut open
boxes("lso",[(lx(5.0),-7.5,-.35,.06,18,.55,0),(lx(5.0),-7.5,-2.1,.06,18,3.0,1),(lx(5.0),-7.5,-4.8,.06,18,2.4,2)],["sand","earth","deep"],0)
for i in range(30): visible(ball("pb",(lx(5.02),R.uniform(-9,1.2),R.uniform(-5,-.7)),R.uniform(.06,.16),"peb%d"%R.randrange(3),(.5,1.25,.8),10),[(c14,60)])
for tx in(-1.9,1.9): boxes("ltk",[(lx(tx+s*.72),9,PZ+.12,.07,34,.14,0) for s in(-1,1)]+[(lx(tx),-6+.7*i,PZ+.04,2.3,.24,.10,1) for i in range(44)],["rust","stone"],0)
# struts that hold the wall up from behind
def beam(a,b,w,m):
    a,b=Vector(a),Vector(b); o=box("bm",(a+b)/2,(w,w,(b-a).length),m,.01); o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); return o
for x in(-4.2,0,4.2):
    k=1 if x>0 else -1
    if x: beam((lx(k*3.2),1.5,8.6),(lx(k*5.15),6.6,0),.24,"stair"); beam((lx(k*3.6),1.5,4.6),(lx(k*5.15),4.2,0),.20,"stair")
beam((lx(-5),5.0,.2),(lx(5),5.0,.2),.22,"stair"); beam((lx(-5),9.5,.2),(lx(5),9.5,.2),.22,"stair")
for z in(4.6,8.6): box("wal",(lx(0),1.62,z),(9.9,.16,.24),"stair",.01)
# bricked-up openings on the back
for x in(-3.75,-1.25,1.25,3.75):
    for z,h in((5.15,2.1),(8.15,1.8)): box("bup",(lx(x),1.56,z),(1.0,.05,h),"bin",0)
# far end of the cutting
boxes("fend",[(lx(0),YE+.5,-1.0,11,1,1.6,0),(lx(0),YE+.2,.4,11,.4,1.2,0),(lx(-4.6),YE+.5,-3.705,1.8,1,3.8,0),(lx(4.6),YE+.5,-3.705,1.8,1,3.8,0)],["blon"],0); box("dark2",(lx(0),YE+3,-3.5),(8,.2,5),"blk",0)
for i,(x,m,h) in enumerate(((-9,"bcream",11.5),(-3.2,"blon",12.6),(2.6,"bbrown",11.2),(8.6,"bcream",12.2),(14.5,"blon",11.6),(-15,"bbrown",12))):
    boxes("far",[(lx(x),YE+13,h/2,5.7,6,h,0)],[m],0)
    for a in(-1.6,1.6):
        for z in(2,5,8): win(lx(x+a),z,1.0,1.6,y=YE+9.98)
tree(lx(-6.5),YE+5,1.5,21); tree(lx(6.8),YE+5,1.6,22)
box("lgd",(lx(-20),13,-.15),(29.4,24,.1),"grass",0); LRIGHT.append(box("lgd",(lx(20),13,-.15),(29.4,24,.1),"grass",0)); box("lgd3",(lx(0),YE+12,-.16),(70,23,.1),"grass",0); LCUT=[box("cutf",(lx(5.0),.75,LH/2),(.03,1.5,LH),"blon",0),box("cutf",(lx(5.003),.015,LH/2),(.03,.06,LH),"stucco",0)]
SIDE=[(c14,c15),(c17,60)]
for o in LCUT: visible(o,SIDE)
for o in LRIGHT: visible(o,[(0,c14),(c15,c17)])
tree(lx(-15),-2.9,1.1,31)
T2=train("TRAIN2",2,"trainr",12.0); T2.rotation_euler[2]=math.pi/2; T2.location=(lx(1.9),-40,PZ+.12)
# ========== ACTION: Brooklyn ==========
def rk(o,L,ax,kind="SINE"): keys(o,"rotation_euler",L,kind,ax)
A=math.radians
# 0.0 the whole front swings open like a cupboard door and claps shut
rk(FR,[(0,A(-20)),(.62,A(-84)),(.95,A(-80)),(1.72,A(-82)),(2.27,0),(2.36,A(-2.2)),(2.46,0)],2)
snd("creak",.02,.9,pitch=.5,dur=.6); snd("wood_heavy",.62,.5,pitch=.6); snd("creak",1.76,.7,pitch=.6,dur=.45); snd("door_close",2.27,1.5,pitch=.55); snd("thud",2.28,1.0,pitch=.5)
snd("wind",.25,.8,dur=1.7); snd("warehouse",.6,.01,dur=.3)
pl=light("POINT","trainflash",(0,2.9,-1.6),(0,4.0,9),0,(1,.95,.82),[(0,c1)],shadow_soft_size=.25)
for t,v in((0,0),(.85,0),(1.0,2600),(1.12,700),(1.24,2600),(1.36,600),(1.48,2400),(1.6,500),(1.75,0)): pl.data.energy=v; pl.data.keyframe_insert("energy",frame=1+t*FPS)
snd("truck",.80,.9,dur=1.1,pitch=.7)
def leaves(name,n,src,sp,vel,t0,t1,spans,seed,life=1.7,floor=.02,s=.075):
    q=random.Random(seed); O=[]
    for i in range(n):
        w=q.uniform(.7,1.3)*s; o=plate("lf",[[(0,-w),(w*.55,-w*.2),(w*.42,w*.55),(0,w*1.15),(-w*.42,w*.55),(-w*.55,-w*.2)]],.004,"lf%d"%q.randrange(1,4),(0,0,0),.001)
        T=t0+(t1-t0)*q.random(); p=Vector([src[k]+q.uniform(-1,1)*sp[k] for k in range(3)]); v=Vector([vel[k]*q.uniform(.6,1.25)+q.uniform(-1,1)*1.1 for k in range(3)]); a=[q.uniform(0,6) for _ in range(3)]; b=[q.uniform(-7,7) for _ in range(3)]
        for k in range(0,int(life*FPS)+1,2):
            u=k/FPS; dr=(1-math.exp(-1.3*u))/1.3; z=p.z+v.z*dr-1.15*u*u*.8; g=z<floor
            o.location=(p.x+v.x*dr+.10*math.sin(5*u+a[0]),p.y+v.y*dr,max(z,floor)); 
            if not g: o.rotation_euler=[a[j]+b[j]*u for j in range(3)]
            elif abs(o.rotation_euler[0])>.2: o.rotation_euler=(.1,.05,a[2])
            f=fr(T)+k; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
        lin(o); visible(o,[(max(T,x0),min(x1,60)) for x0,x1 in spans if T<x1]); O.append(o)
    return O
leaves("L1",46,(0,1.0,3.2),(1.9,.6,2.6),(.2,-5.2,2.0),.12,1.5,[(0,c1)],1,life=2.6,s=.12)
snd("leaves",.45,.8); snd("leaves",1.1,.7)
# 2.9 evening: the neighbours' windows are lit, this one stays dark
snd("latch",3.35,.25); snd("dog",4.6,.25)
# 5.8 the row; a neighbour waters flowers, a car and a walker pass
NG=figure("NG","coat2","beige","hair2"); eyes(NG); stand(NG,c2,-5.05,-1.05,-math.pi/2); visible(NG["root"],[(c2,c3)])
for k,v,e in(("R",.80,.55),("L",.55,.75)): rk(NG["sh"+k],[(c2,v),(7.4,v+.12),(c3,v)],0); rot(NG["el"+k],c2,e)
rk(NG["head"],[(c2,-.25),(7,-.32),(c3,-.2)],0)
can=grp("CAN",[lathe("cn",[(.10,0),(.12,.02),(.115,.20),(.08,.22)],"canm"),cyl("cs",(0,.19,.13),.018,.28,"canm",.026,rot=(-1.0,0,0)),lathe("cr",[(.02,0),(.045,.05),(.045,.06)],"canm",(0,.31,.205),rot=(-1.0,0,0)),curve("ch",[(0,-.10,.18),(0,-.17,.24),(0,-.12,.33),(0,.02,.34),(0,.08,.22)],.012,"canm")],(-4.42,-1.12,1.02)); can.rotation_euler=(-.55,0,-math.pi/2); visible(can,[(c2,c3)])
PLT=grp("PLANT",[box("pb",(0,0,.30),(1.1,.50,.60),"pot",.03),*[ball("pf",(R.uniform(-.5,.5),R.uniform(-.2,.2),.62+R.uniform(0,.28)),R.uniform(.06,.11),R.choice(["foli","foli2","foli","flower","lf2"]),seg=12) for _ in range(60)]],(-3.75,-1.1,0)); visible(PLT,[(0,c1),(c2,c5)])
jet("WAT1",(-4.10,-1.13,1.02),(.55,0,.15),.22,260,.011,c2-.6,9.05,[(c2,c3)],life=.42,r0=.03,floor=.75); snd("sprinkle",c2,.8,dur=3.2)
ride(CARX,5.9,8.2,-15,17); snd("car_pass",6.45,.8,dur=1.8)
WK=figure("WK","coat1","jean","hat"); eyes(WK); walk(WK,c2,c3,(3.9,-2.5),(-1.7,-2.5),step="step_stone",vol=.35); lin(WK["root"]); visible(WK["root"],[(c2,c3)])
# 9.3 along the windows: a cat in the neighbour's window, then only black
CAT=grp("CAT",[ball("cb",(0,0,.15),.13,"lf1",(.85,1,1.25)),ball("cc",(0,-.02,.36),.085,"lf1",(1.05,.95,.95)),*[lathe("ce",[(.032,0),(.004,.065)],"lf1",(s*.048,-.01,.415),n=12) for s in(-1,1)],*[ball("cy",(s*.032,-.092,.375),.016,"ink",(1,.6,1.2),12) for s in(-1,1)],ball("cn",(0,-.10,.345),.011,"flower",seg=8),*[ball("cp",(s*.055,-.11,.035),.035,"signw",(1,1.2,.8),12) for s in(-1,1)]],(-3.42,-.10,1.0)); visible(CAT,[(c3,c4)])
CT=empty("CTAIL",(.10,.0,.04)); parent([curve("ct",crom([(0,0,0),(.10,-.02,-.01),(.17,-.05,-.10),(.20,-.05,-.22),(.17,-.05,-.30)],6),.022,"lf1")],CT); CT.parent=CAT; visible(CT,[(c3,c4)]); rk(CT,[(9.3,-.3),(9.7,.35),(10.1,-.3),(10.5,.35),(10.75,0)],1); rk(CAT,[(9.3,.5),(9.9,.5),(10.25,-.35),(10.75,-.3)],2); snd("cat",9.62,.5)
# 10.75 a pigeon lands on the dark window, looks in, knocks, leaves
BD=empty("BIRD"); bw=[]
parent([ball("bb",(0,0,.10),.075,"bird",(.9,1.5,1)),ball("bh",(0,.115,.205),.045,"birdd"),lathe("bn",[(.045,0),(.038,.07),(.034,.10)],"birdd",(0,.085,.12),rot=(-.35,0,0)),lathe("bk",[(.012,0),(.002,.045)],"beak",(0,.155,.200),n=10,rot=(-1.6,0,0)),box("bt",(0,-.155,.085),(.07,.15,.015),"birdd",.006,rot=(.25,0,0)),*[ball("be",(s*.036,.130,.215),.008,"hlight",seg=8) for s in(-1,1)],*[cyl("bl",(s*.03,.01,.02),.006,.06,"beak",n=8) for s in(-1,1)]],BD)
for s in(-1,1):
    w=empty("wing",(s*.055,.01,.13)); parent([plate("wg",[[(0,.09),(s*.16,.10),(s*.30,.0),(s*.24,-.09),(0,-.10)]],.012,"bird",(0,0,0),.003)],w); w.parent=BD; bw.append(w)
def fly(t0,t1,a,b,arc,ph=0):
    for f in range(fr(t0),fr(t1)+1):
        u=(f-fr(t0))/(fr(t1)-fr(t0)); u2=u*u*(3-2*u); BD.location=[a[i]+(b[i]-a[i])*u2 for i in range(3)]; BD.location.z+=arc*math.sin(math.pi*u); BD.keyframe_insert("location",frame=f)
        for s,w in zip((-1,1),bw): w.scale=(1,1,1); w.keyframe_insert("scale",frame=f); w.rotation_euler[1]=-s*(.15+.95*math.sin(f*1.75)); w.keyframe_insert("rotation_euler",frame=f)
def fold(t):
    for s,w in zip((-1,1),bw): w.rotation_euler=(-.1,s*1.15,0); w.keyframe_insert("rotation_euler",frame=fr(t)); w.scale=(.42,1.15,1); w.keyframe_insert("scale",frame=fr(t))
P0=(.05,-.13,4.10)
rk(BD,[(10.75,.9),(11.15,.2),(11.3,0),(11.95,0),(12.1,.35),(12.35,.35),(12.55,2.4)],2); rk(BD,[(11.35,0),(11.62,0),(11.70,-.42),(11.78,0),(11.86,-.42),(11.94,0)],0)
fly(10.66,11.24,(.75,-.85,4.75),P0,.12); fold(11.33); fold(12.42); fly(12.47,13.25,P0,(2.6,-4.6,8.6),.2); visible(BD,[(c4,c5)])
snd("wings",10.78,.9,dur=.5); snd("glass_light",11.70,.8); snd("glass_light",11.86,.8); snd("wings",12.47,1.0,dur=.7)
# 13.3 the door opens a hand wide, warm wind; then all the way
rk(DR,[(c5,0),(13.72,0),(14.02,A(24)),(14.70,A(20)),(15.08,A(100))],2); snd("latch",13.70,.9); snd("creak",13.78,.9,dur=.4,pitch=.8); snd("creak",14.72,.7,dur=.35,pitch=.7); snd("wood",15.08,.7,pitch=.7)
leaves("L2",20,(.05,.35,1.5),(.35,.1,.8),(.2,-3.0,1.4),13.85,14.8,[(c5,c6)],2,life=1.5,s=.06); snd("wind",13.85,.9,dur=1.2); snd("leaves",14.1,.6)
# the dive
for i,t in enumerate((16.0,16.35,16.65,16.92,17.17,17.42,17.67,17.95)): snd("metal_light",t,.35,pitch=.55)
snd("wind",15.5,1.2,dur=2.8); ride(T1,17.3,19.44,-14,17); snd("truck",17.9,1.5,dur=1.6,pitch=.8); [snd("metal_heavy",18.30+.25*i,.55,pitch=.7) for i in range(4)]
# 19.5 the house without its front: everything goes out through the top
RV=[(c6,c7)]
def room_(z,wp,fl): return grp("ROOM",[box("rs",(0,2.45,-.02),(4.98,4.5,.16),fl,.01),box("rb",(0,4.72,1.42),(4.98,.06,2.76),wp,0),box("rk",(0,4.66,.14),(4.98,.05,.18),"frame",.006),box("rwf",(-1.2,4.67,1.7),(1.0,.05,1.3),"frame",.01),box("rwg",(-1.2,4.64,1.7),(.86,.03,1.16),"sheet",0)],(0,0,z))
R1,R2,R3=room_(.56,"wp3","oakx"),room_(3.5,"wp2","floorU"),room_(6.5,"wp1","oakx")
BED=grp("BED",[box("b1",(0,0,.28),(1.7,2.1,.22),"walnut",.02),box("b2",(0,0,.50),(1.62,2.0,.28),"matt",.08,5),box("b3",(0,-.32,.60),(1.72,1.5,.18),"navy",.07,5),box("b4",(-.40,.72,.70),(.62,.40,.16),"pillow",.07,5),box("b5",(.40,.72,.70),(.62,.40,.16),"pillow",.07,5),box("b6",(0,1.05,.75),(1.8,.10,1.25),"walnut",.03),*[box("bl",(a,b,.09),(.10,.10,.18),"walnut",.01) for a in(-.75,.75) for b in(-.9,.9)]],(.75,2.6,6.56))
LMP=grp("LAMP",[cyl("l1",(0,0,.02),.17,.04,"brass"),cyl("l2",(0,0,.75),.018,1.45,"brass"),cyl("l3",(0,0,1.55),.24,.34,"shade",.15,bev=0)],(-1.4,2.6,6.56))
STV=grp("STOVE",[box("s1",(0,0,.50),(.95,.75,.80),"iron",.03),box("s2",(0,0,.93),(1.05,.85,.07),"iron",.02),box("s3",(0,-.385,.52),(.55,.03,.40),"tyre",.02),box("s4",(0,-.405,.50),(.36,.02,.18),"glow",.01),cyl("s5",(.25,.2,1.75),.085,1.6,"iron"),*[box("sl",(a,b,.06),(.09,.09,.12),"iron",.01) for a in(-.38,.38) for b in(-.28,.28)],lathe("pot",[(.13,.97),(.17,1.0),(.17,1.16),(.18,1.17)],"red",(-.20,-.08,0))],(1.25,2.7,3.56))
TBL=grp("TABLE",[cyl("t1",(0,0,.74),.62,.05,"walnut"),cyl("t2",(0,0,.38),.05,.70,"walnut"),cyl("t3",(0,0,.04),.30,.05,"walnut"),lathe("vase",[(.05,.77),(.08,.85),(.04,.97),(.05,1.0)],"sheet"),*[ball("vf",(R.uniform(-.09,.09),R.uniform(-.09,.09),1.08+R.uniform(0,.12)),.05,R.choice(["flower","lf2"]),seg=12) for _ in range(8)]],(-1.05,2.5,3.56))
def sofa(m): return [box("f1",(0,0,.28),(2.1,.85,.30),m,.07,5),box("f2",(0,.36,.62),(2.1,.24,.75),m,.09,5),*[box("f3",(s*1.0,0,.46),(.22,.88,.50),m,.08,5) for s in(-1,1)],*[box("f4",(s*.45,-.05,.48),(.86,.70,.16),m,.06,5) for s in(-1,1)]]
SOF=grp("SOFA",sofa("linen"),(.75,2.9,.62)); CLK=grp("CLOCK",[box("k1",(0,0,1.0),(.42,.30,2.0),"walnut",.02),cyl("k2",(0,-.16,1.65),.15,.02,"signw",rot=(math.pi/2,0,0)),box("k3",(0,-.18,1.70),(.015,.01,.10),"ink",0),box("k4",(.035,-.18,1.65),(.08,.01,.015),"ink",0),box("k5",(0,-.16,.85),(.26,.02,.75),"tyre",.01),cyl("k6",(0,-.18,.70),.07,.02,"brass",rot=(math.pi/2,0,0))],(-1.55,2.9,.62))
def out(o,t,dz=15,d=1.0,tilt=.25):
    b=tuple(o.location); q=random.Random(o.name)
    for f in range(fr(t),fr(t+d)+1):
        u=(f-fr(t))/(fr(t+d)-fr(t)); o.location=(b[0]*(1-.25*min(1,u*1.6)),b[1],b[2]+dz*(.10*u+.90*u**2.6)); o.keyframe_insert("location",frame=f); a=tilt*math.sin(u*3)*q.choice((-1,1)); o.rotation_euler=(a*.5,a,0); o.keyframe_insert("rotation_euler",frame=f)
visible(RF,[(0,c6+.65),(c7,60)]); move(RF,c6+.05,.6,dz=9,over=False); place(RF,c7); snd("wood_heavy",c6+.06,.8,pitch=.6)
for o,t in((BED,20.15),(LMP,20.22),(R3,20.45),(STV,20.62),(TBL,20.70),(R2,20.90),(SOF,21.02),(CLK,21.08),(R1,21.22)): out(o,t,d=1.0 if o not in(SOF,CLK,R1) else .85,tilt=.05 if o in(R1,R2,R3) else .28); visible(o,RV)
for t,n,p in((20.17,"wood",.7),(20.24,"metal",.7),(20.50,"plank",.6),(20.66,"metal_heavy",.7),(20.74,"china",1),(20.95,"plank",.55),(21.06,"thud_soft",.8),(21.25,"plank",.5)): snd(n,t,.7,pitch=p)
place(UP,21.45,dz=-9.4); move(UP,21.5,.5,over=False); snd("metal_plate_heavy",21.98,1.1,pitch=.7)
# 22.1 the tunnel breathes: the train pushes the air up through the house
ride(T1,22.1,24.28,-4.5,26); snd("truck",c7,1.0,dur=1.5,pitch=.8); snd("wind",22.5,1.4,dur=1.8)
jet("AIR",(0,2.85,TZ+3),(0,0,17),1.3,620,.038,19.0,30,[(c7,c8)],life=2.35,r0=1.15,floor=-60,stretch=7,g=-1.0,m="air")
for t,z,a in((c7,0,0),(23.25,0,0),(23.45,1.1,.12),(23.65,.75,-.08),(23.85,1.15,.10),(24.05,.8,-.05),(24.3,1.05,.08)):
    RF.location=(0,0,RH+z); RF.keyframe_insert("location",frame=fr(t)); RF.rotation_euler[1]=a; RF.keyframe_insert("rotation_euler",frame=fr(t))
RF.location=(0,0,RH); RF.keyframe_insert("location",frame=fr(c8)); RF.rotation_euler[1]=0; RF.keyframe_insert("rotation_euler",frame=fr(c8)); snd("plank",23.27,.7,pitch=.6); snd("plank",23.68,.5,pitch=.6); snd("plank",24.05,.5,pitch=.6)
# 24.35 in an emergency: out through the door
rot(DR,c8,A(100),2); rot(DR,c9,0,2)
def outwalk(g,t0,y0,y1,x1,v,ph0=0):
    e=g["root"]; T=(y0-y1)/v
    for f in range(fr(t0),fr(min(t0+T,c9))+1):
        u=(f-fr(t0))/FPS*v; y=y0-u; q=max(0,min(1,(-1.0-y)/2.6)); x=x1*q*q*(3-2*q); g["z"]=(.5-(y-1.2)*.55 if y>1.2 else .5 if y>-.3 else max(0,.5-(-.3-y)*.62)); e.location=(x,y,g["z"]); e.rotation_euler[2]=math.pi-(-1 if x1>0 else 1)*0-math.atan2(x1*(6*q*(1-q))/2.6,1)*(-1); e.keyframe_insert("rotation_euler",frame=f); pose(g,f,ph0+u/1.35*2*math.pi,.9,False)
        if math.floor((ph0+u/1.35*2*math.pi)/math.pi)!=math.floor((ph0+(u-v/FPS)/1.35*2*math.pi)/math.pi) and y<.6: snd("step_stone" if y<0 else "step_wood",(f-1)/FPS,.5)
    lin(e)
for i,(j,p,h,ff) in enumerate((("ffU","ffp","none_",True),("coat3","jean","hair",False),("coat1","beige","hair2",False),("coat2","jean","hat",False))):
    g=figure("E%d"%i,j,p,h,ff=ff,helm="helmU" if ff else "helm")
    if not ff: eyes(g)
    outwalk(g,c8,-.15+1.15*i,-5.6,(-1.9,-.5,-1.6,-.2)[i],1.75,i*1.3); visible(g["root"],[(c8,c9)])
    rot(g["shR"],c8,.55); rot(g["elR"],c8,.95); rot(g["shL"],c8,.15); rot(g["elL"],c8,.35)
    to=empty("TORCH%d"%i,(0,.03,-.30)); parent([cyl("tb",(0,0,0),.022,.18,"dark"),cyl("tc",(0,0,-.10),.034,.05,"hlight")],to); to.rotation_euler=(.35,0,0); to.parent=g["elR"]; visible(to,[(c8,c9)])
    if i<3: s=light("SPOT","ts",(0,0,-.14),(0,0,-5),70,(1,.92,.75),[(c8,c9)],spot_size=.75,spot_blend=.5,shadow_soft_size=.02); s.parent=to; s.rotation_euler=(0,0,0)
light("AREA","doorglow",(0,1.4,3.2),(0,-1,.6),90,(1,.70,.38),[(c8,c9)],shape="DISK",size=.8)
snd("door_open",c8+.02,.6,pitch=.8)
# 40.45 again the dark house: somebody knocks, nobody is home
GU=figure("GU","coat3","jean","hair"); stand(GU,c16,.12,-.52,0,.5); visible(GU["root"],[(c16,c17)]); rot(GU["elR"],c16,1.0)
rk(GU["shR"],[(c16,.75),(40.62,.75),(40.72,1.15),(40.82,.8),(40.92,1.15),(41.02,.8),(41.12,1.15),(41.4,.2)],0); rk(GU["elR"],[(41.12,1.0),(41.4,.3)],0); [snd("fist",t,.9) for t in(40.72,40.92,41.12)]
rk(GU["head"],[(41.3,0),(41.6,.6),(41.95,.6),(42.3,-.6)],2); rk(GU["head"],[(41.35,0),(41.7,.38),(42.2,.38)],0)
# ========== ACTION: London ==========
PM=figure("PM","post","postb","hair2"); eyes(PM); cap=grp("CAP",[lathe("c1",[(.118,.14),(.125,.18),(.12,.235),(.02,.25)],"postb",sy=1.05),box("c2",(0,.13,.150),(.17,.12,.018),"ink",.006)]); cap.parent=PM["head"]
bagp=[box("g1",(-.27,-.02,.86),(.16,.40,.34),"bagm",.03),curve("g2",[(-.24,-.14,1.0),(-.02,-.155,1.28),(.13,-.10,1.44),(.13,.09,1.44),(-.02,.155,1.28),(-.24,.10,1.0)],.016,"bagm")]; parent(bagp,PM["root"])
LET=grp("LETTER",[box("e1",(0,0,0),(.012,.24,.16),"env",.002),box("e2",(.008,.075,.045),(.004,.045,.05),"stamp",0)],(0,.02,-.38)); LET.parent=PM["elR"]; LET.rotation_euler=(-1.2,0,0)
visible(PM["root"],[(c9,c13),(c17,60)])
walk(PM,c9,c10,(lx(-4.9),-2.75),(lx(-2.2),-2.55),step="step_stone",vol=.5,arms=True)
walk(PM,c10,29.95,(lx(-2.4),-2.9),(lx(-.2),-2.6),step="step_stone",vol=.5,stop=True); rk(PM["root"],[(29.95,PM["root"].rotation_euler[2]),(30.15,0)],2); rk(PM["head"],[(c10,0),(29.9,0),(30.08,.75),(30.22,.75),(30.40,-.75),(30.46,-.75)],2)
snd("bird",27.4,.4); snd("car_pass",27.0,.35,dur=1.5)
stand(PM,c11,lx(-4.62),-.62,-.42); rot(PM["elR"],c11,1.1); rk(PM["shR"],[(c11,.75),(30.66,.75),(30.76,1.22),(30.86,.9),(30.98,1.22),(31.08,.9),(31.20,1.22),(31.32,.9),(31.7,.8)],0); [snd("stone",t,.9) for t in(30.76,30.98,31.20)]; rk(PM["head"],[(c11,-.1),(31.35,-.1),(31.6,-.75)],2); rot(PM["shL"],c11,.1); rot(PM["elL"],c11,.3)
stand(PM,c12,lx(-1.86),-.66,-.30,.22); rk(PM["shR"],[(c12,1.0),(31.90,1.28),(32.02,1.05),(32.20,.80),(32.34,1.10),(32.46,.85),(32.9,.7)],0); rk(PM["shR"],[(c12,.0),(32.02,0),(32.20,-.25),(32.9,-.2)],2); rot(PM["elR"],c12,.55); rk(PM["head"],[(c12,-.25),(32.1,-.25),(32.4,.1),(32.9,-.1)],0); rk(PM["head"],[(c12,-.5),(32.9,-.35)],2)
rk(PM["shL"],[(c12,.1),(32.35,.1),(32.60,1.55),(32.72,1.45),(32.84,1.58)],0); rk(PM["elL"],[(c12,.3),(32.35,.3),(32.60,2.1),(32.72,1.9),(32.84,2.15)],0)
snd("paper",31.88,.8); snd("wood",31.90,.6); snd("paper",32.32,.8); snd("wood",32.34,.6); snd("cloth",32.5,.5); snd("cloth",32.7,.35)
# 36.65 the wall is only five feet thick
BAR=empty("BAR",(lx(5.10),0,2.35)); parent([box("br",(0,.75,0),(.05,1.5,.07),"gold",.008)],BAR); keys(BAR,"scale",[(37.40,(1,.001,1)),(37.85,(1,1,1))]); visible(BAR,[(37.40,c15)])
for y,t in((0,37.40),(1.5,37.80)): o=box("bt",(lx(5.10),y,2.35),(.05,.05,.42),"gold",.008); grow(o,t,.001,1,.15); visible(o,[(t,c15)])
snd("belt",37.42,.7); snd("metal_light",37.86,.6); snd("bird",36.8,.5); snd("crow",38.1,.25)
# 38.55 behind it: a hole with train tracks
keys(T2,"location",[(38.55,-.2),(40.40,16.5),(42.6,-4.5),(45.05,12.0)],"LINEAR",1); visible(T2,[(38.3,40.45),(c17,60)])
snd("truck",38.6,1.4,dur=1.8,pitch=.85); [snd("metal_heavy",38.95+.3*i,.45,pitch=.7) for i in range(5)]
# 33.0 over the top
snd("wind_soft",33.4,1.2,dur=3.0); snd("bird",33.2,.4); snd("wings",34.3,.4)
# 42.6 the mail carrier waits at a door that belongs to no house, and leaves with the letter
stand(PM,c17,lx(1.42),-.66,0,.22); rot(PM["elR"],c17,1.0); rk(PM["shR"],[(c17,.8),(42.72,1.2),(42.82,.85),(42.94,1.2),(43.06,.85),(43.5,.5)],0); rot(PM["shR"],c17,0,2); [snd("fist",t,.8) for t in(42.72,42.94)]; rot(PM["shL"],c17,.1); rot(PM["elL"],c17,.3)
rk(PM["head"],[(c17,0),(43.15,0),(43.35,.55),(43.6,-.3)],2); rot(PM["head"],c17,0,0)
f0=fr(43.75)
for f in range(f0,fr(END)+3):
    u=(f-f0)/FPS; y=-.66-1.55*u; h=min(1,u/.3); PM["z"]=.22 if y>-1.6 else max(0,.22-(-1.6-y)*.6); PM["root"].location=(lx(1.42),y,PM["z"]); PM["root"].rotation_euler[2]=math.pi*h; PM["root"].keyframe_insert("rotation_euler",frame=f); pose(PM,f,u*1.55/1.35*2*math.pi,h)
for t in(44.05,44.45,44.85): snd("step_stone",t,.55)
for fc in fcurves(PM["root"]):
    for k in fc.keyframe_points: k.interpolation="LINEAR"
snd("truck",42.7,.8,dur=2.2,pitch=.85)
# ---------- light ----------
light("SUN","sun",(-5,-7,8),(0,0,0),3.5,(1,.88,.70),DAY,angle=.03)
light("SUN","moon",(3,-6,9),(0,0,0),.75,(.34,.50,1),NIGHT,angle=.08)
for x in(-6.2,6.2): light("AREA","streetl",(x,-3.0,5.0),(x*.8,0,1.0),75,(1,.62,.28),NIGHT,shape="DISK",size=.4)
light("AREA","backsky",(lx(0),14,16),(lx(0),2,2),2600,(.80,.88,1),[(c13,c16),(c17,60)],shape="DISK",size=8)
daylight([(0,.62,1.15),(c1,.26,.22),(c2,.62,1.15),(c8,.18,.14),(c9,.62,1.15),(c16,.26,.22),(c17,.62,1.15)])
# ---------- camera ----------
L=lx
shots([
 (0,   (1.5,-13.2,8.6),(0,0,7.25),  (1.1,-12.3,8.2),(0,0,7.1)),
 (c1,  (-1.0,-13.6,3.0),(0,0,5.4),  (-.2,-10.8,3.3),(0,0,5.3)),
 (c2,  (-4.6,-14.6,3.3),(-1.9,0,4.1),(-2.6,-13.2,2.7),(-1.3,0,3.9)),
 (c3,  (-3.75,-2.5,1.75),(-3.42,0,1.75),(-1.75,-2.4,1.85),(-1.65,0,1.88)),
 (c4,  (.75,-2.5,4.75),(.05,0,4.62), (1.0,-10.5,5.6),(0,0,5.9)),
 (c5,  (.15,-3.7,1.95),(0,0,1.75),  (0,1.1,-24.7),(0,8,-24.7)),
 (c6,  (3.0,-12.4,8.8),(0,1,6.2),   (1.4,-11.4,8.2),(0,1,5.9)),
 (c7,  (.8,-23,-18),(0,3,-18.5),     (.3,-20.5,5.5),(0,3,4.0)),
 (c8,  (1.9,-6.4,1.75),(-.15,0,1.55),(1.1,-5.8,1.65),(-.35,0,1.5)),
 (c9,  (L(-5.6),-13.0,2.2),(L(-1.6),0,5.1),(L(-3.6),-12.0,2.0),(L(-1.2),0,4.5)),
 (c10, (L(.5),-10.2,1.9),(L(0),0,2.25),(L(0),-9.0,1.8),(L(0),0,2.05)),
 (c11, (L(-3.2),-3.5,1.85),(L(-4.05),0,1.75),(L(-3.45),-3.0,1.8),(L(-4.1),0,1.75)),
 (c12, (L(-1.0),-2.7,1.75),(L(-1.52),0,1.62),(L(-1.12),-2.35,1.72),(L(-1.52),0,1.62)),
 (c13, (L(0),-9.5,2.4),(L(0),0,4.4),(L(0),1.4,16.6),(L(0),8.6,-3)),
 (c14, (L(17.5),2.6,3.6),(L(5),.8,2.2),(L(14.8),1.0,2.6),(L(5),.8,1.9)),
 (c15, (L(-3.0),17.5,1.6),(L(.2),1.5,2.4),(L(-2.4),14.8,.4),(L(.3),1.5,1.7)),
 (c16, (1.7,-10.6,2.0),(0,0,4.4),(.7,-8.6,2.1),(0,0,4.0)),
 (c17, (L(14.6),.9,2.0),(L(5),.55,1.35),(L(13.0),.4,1.8),(L(5),.15,1.15)),
],END)
def path(pts):
    """extra camera points inside one shot (cam, target)"""
    for t,a,b in pts:
        for o,p in((co,a),(tg,b)): o.location=p; o.keyframe_insert("location",frame=fr(t))
    t0,t1=pts[0][0],pts[-1][0]
    for o in(co,tg):
        for fc in fcurves(o):
            if fc.data_path!="location": continue
            for k in fc.keyframe_points:
                if fr(t0)-.5<=k.co.x<fr(t1)-.5: k.interpolation="BEZIER"; k.handle_left_type=k.handle_right_type="AUTO_CLAMPED"
path([(c4,(.95,-1.55,4.55),(.05,0,4.42)),(11.72,(.80,-1.45,4.58),(.05,0,4.42)),(13.25,(1.0,-10.8,5.6),(0,0,5.7))])
path([(c5,(.15,-3.7,1.95),(0,0,1.75)),(14.72,(.08,-2.7,1.95),(0,.4,1.75)),(15.25,(0,-.4,2.1),(0,3,1.0)),(15.75,(0,1.65,2.0),(0,3.55,-4)),(16.3,(0,2.35,-1.5),(0,3.5,-10)),(18.1,(0,2.3,-21),(0,4.4,-28)),(18.6,(0,1.75,-24.3),(0,7.2,-25.2)),(19.45,(0,1.5,-24.6),(0,8,-24.6))])
path([(c13,(L(0),-9.8,2.4),(L(0),0,4.4)),(33.8,(L(0),-7.6,9.0),(L(0),0,9.0)),(34.6,(L(0),-4.2,16.0),(L(0),2.5,9.5)),(35.4,(L(0),-.6,17.6),(L(0),7,-2)),(36.6,(L(0),1.0,16.0),(L(0),7.8,-4))])
cut_holds(CUT)
finish(END,{"BK":(FR,(HW,-.2,RH-1.2)),"LO":(empty("LOA",(lx(-2.5),0,7.6)),(0,0,0)),"FT":(BAR,(0,.75,.45))},exposure=.05)
