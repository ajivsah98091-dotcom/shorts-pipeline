"""de 02 The coffee cup that quits: promo for a real kiosk in Frankfurt-Nied. Sets: kiosk inside and outside (x 0), street (x ST), tram stop (x TR), supermarket (x SU), river (x RI).
No tobacco, vapes, alcohol, lottery or real brands anywhere. The seller is an invented person."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from toon3d import *
import lib3d
from lib3d import visible_j
WD=json.load(open("words.json"))["words"]; LD=json.load(open("loud.json")); SG=json.load(open("segs.json")); EPI=[w for w in WD]
def W(x,n=0): return [w["s"] for w in WD if w["w"].startswith(x)][n]
END=47.3; ST,TR,SU,RI=60,120,180,240; S0=.34; q=random.Random(5)
C2=SG["B1"][0]-.10; C3=SG["E2"][0]-.06; C4=W("Nur")-.08; C5=W("Straßenbahn")-.10; C6=W("Supermarkt")-.10; C7=SG["E4"][0]-.08; C8=SG["E5"][0]-.12; C9=W("Chips")-.08; C10=W("Eis.")-.06; C11=W("Kalte")-.06; C12=W("Und")-.06; C14=SG["B3"][0]-.12; C15=SG["K2"][0]-.14; C16=SG["K2"][1]+.02; C17=SG["E6"][0]-.06; C18=W("Alle",1)-.06; C19=W("Pixie")-.14; C20=SG["B4"][0]-.12
CUTS_=[C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C14,C15,C16,C17,C18,C19,C20]
# ---------- materials ----------
m_("cup_",(.92,.85,.72),.5); m_("sleeve",(.82,.05,.04),.5); m_("lid_",(.03,.026,.028),.22,Coat_Weight=.7); m_("lip",(.33,.07,.05),.45); m_("iris",(.10,.32,.30),.2); m_("shoe_",(.82,.05,.04),.25,Coat_Weight=.7)
m_("skin_",(.50,.27,.16),.5,Subsurface_Weight=.08); m_("shirt_",(.90,.86,.78),.8); m_("apron_",(.05,.30,.26),.7); m_("hair_",(.015,.012,.012),.5); m_("lipm_",(.36,.12,.09),.5)
E_=lambda n,c,s:m_(n,c,.5,Emission_Color=(*c,1),Emission_Strength=s)
E_("lampw",(1,.86,.66),9); E_("neonR",(1,.84,.58),0); E_("neonP",(1,.10,.45),3.2); E_("neonB",(.10,.55,1),3.0); E_("winy",(1,.50,.14),.85); E_("wind",(1,.42,.12),.16); E_("fridgeL",(.62,.84,1),1.5); E_("shp",(.95,.16,.42),.35); E_("shb",(.08,.34,.95),.40); E_("shy",(1,.48,.14),.40); E_("moon",(.92,.95,1),7); E_("starl",(1,.95,.85),4); E_("redsig",(1,.06,.03),5); E_("tramw",(1,.72,.40),.95); E_("snowf",(.85,.92,1),1.1); E_("ceil",(1,.90,.74),3.0); E_("dash",(1,.95,.85),3.0)
bump(m_("wet",(.018,.020,.026),.13,Coat_Weight=.5),3.2,.28,.02); bump(m_("pav",(.075,.078,.088),.17,Coat_Weight=.35),14,.35,.008); m_("nite",(.010,.013,.024),.9); m_("steel_",(.55,.57,.60),.3,Metallic=1); m_("black_",(.02,.02,.022),.4)
for i,c in enumerate([(.10,.13,.22),(.15,.11,.17),(.08,.14,.17),(.17,.13,.12)]): bump(m_("fac%d"%i,c,.9),30,.15)
bump(m_("kwall",(.34,.25,.20),.85),30,.15); bump(m_("tile_",(.30,.10,.05),.3,Coat_Weight=.5),8,.1); m_("frameK",(.16,.09,.06),.4); bump(m_("sillm",(.34,.27,.22),.35,Coat_Weight=.3),20,.15); m_("signb",(.50,.012,.010),.35,Emission_Color=(1,.012,.006,1),Emission_Strength=.0,Coat_Weight=.5); bump(m_("purple",(.13,.05,.30),.7),9,.5,.01); m_("white_",(.86,.85,.82),.5); m_("floorK",(.34,.33,.32),.35)
m_("paperw",(.95,.94,.90),.7,Emission_Color=(1,1,.95,1),Emission_Strength=.25); m_("inkr",(.75,.02,.02),.5); m_("case",(.90,.48,.04),.35,Coat_Weight=.5); m_("cased",(.28,.11,.02),.4); m_("icec",(.72,.90,1.0),.05,Coat_Weight=1,Emission_Color=(.5,.8,1,1),Emission_Strength=.35); m_("straw",(.95,.10,.25),.3); m_("tramc",(.02,.36,.40),.22,Coat_Weight=1); m_("shut",(.40,.42,.46),.35,Metallic=.7); E_("lett",(1,.98,.92),1.6); m_("supg",(.08,.38,.14),.5,Emission_Color=(.10,.60,.20,1),Emission_Strength=.5); bump(m_("river",(.010,.028,.05),.06,Coat_Weight=1.0),2.2,.5,.05); m_("rail",(.10,.11,.12),.35,Metallic=.8)
PC=[(.85,.04,.03),(.95,.50,.02),(.03,.30,.75),(.02,.50,.18),(.55,.06,.50),(.95,.78,.06),(.90,.18,.40),(.05,.55,.62)]
for i,c in enumerate(PC): m_("pk%d"%i,c,.25,Coat_Weight=.5)
def glassmat(n,f=.07,tint=(1,1,1)):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputMaterial"); x=t.nodes.new("ShaderNodeMixShader"); a=t.nodes.new("ShaderNodeBsdfTransparent"); g=t.nodes.new("ShaderNodeBsdfGlossy"); a.inputs[0].default_value=(*tint,1); g.inputs["Roughness"].default_value=.03; x.inputs[0].default_value=f; t.links.new(a.outputs[0],x.inputs[1]); t.links.new(g.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0]); M[n]=m
glassmat("gls"); glassmat("glsb",.10,(.90,.97,1))
def puffmat():   # steam: soft edge, more transparent at the rim
    m=bpy.data.materials.new("puff"); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new("ShaderNodeOutputMaterial"); x=t.nodes.new("ShaderNodeMixShader"); a=t.nodes.new("ShaderNodeBsdfTransparent"); e=t.nodes.new("ShaderNodeEmission"); l=t.nodes.new("ShaderNodeLayerWeight"); r=t.nodes.new("ShaderNodeMapRange"); e.inputs[0].default_value=(.85,.90,1,1); e.inputs[1].default_value=.55; l.inputs[0].default_value=.5; r.inputs["From Min"].default_value=.95; r.inputs["From Max"].default_value=.25; r.inputs["To Max"].default_value=.34; t.links.new(l.outputs["Facing"],r.inputs["Value"]); t.links.new(r.outputs[0],x.inputs[0]); t.links.new(a.outputs[0],x.inputs[1]); t.links.new(e.outputs[0],x.inputs[2]); t.links.new(x.outputs[0],o.inputs[0]); M["puff"]=m
puffmat()
# ---------- things ----------
def bagmesh(k):
    nx,ny=14,18; v=[];f=[];mi=[]
    for sd in(-1,1):
        for j in range(ny+1):
            for i in range(nx+1):
                u,w=i/nx*2-1,j/ny*2-1; th=.30*(1-abs(u)**2.6)**.7*(1-abs(w)**3.2)**.8; v.append((u*.5*(1-.06*(1-w*w)),sd*th*.5,(w+1)/2))
    n=(nx+1)*(ny+1)
    for sd in(0,1):
        for j in range(ny):
            for i in range(nx): a=sd*n+j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1) if sd==0 else (a,a+nx+1,a+nx+2,a+1)); u,w=(i+.5)/nx*2-1,(j+.5)/ny*2-1; mi.append(1 if sd==0 and (u/.62)**2+((w-.05)/.42)**2<1 else 0)
    me=bpy.data.meshes.new("bag"); me.from_pydata(v,[],f); me.materials.append(M["pk%d"%k]); me.materials.append(M["pk%d"%((k*3+5)%8)] if k%3 else M["white_"]); me.polygons.foreach_set("material_index",mi); me.polygons.foreach_set("use_smooth",[True]*len(f)); return me
def bagmat(k):   # a round label drawn by the shader: clean edge, also very close
    m=M["pk%d"%k].copy(); t=m.node_tree; N=t.nodes; b=next(x for x in N if x.type=="BSDF_PRINCIPLED"); tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); mp.vector_type="POINT"; mp.inputs["Location"].default_value=(0,0,-.52/.23); mp.inputs["Scale"].default_value=(1/.33,0,1/.23); ln=N.new("ShaderNodeVectorMath"); ln.operation="LENGTH"; rp=N.new("ShaderNodeValToRGB"); rp.color_ramp.interpolation="CONSTANT"; c2=PC[(k*3+5)%8] if k%3 else (.90,.88,.82); e=rp.color_ramp.elements; e[0].color=(*c2,1); e[1].position=.5; e[1].color=(*PC[k],1); x=e.new(.44); x.color=(.95,.93,.86,1); h=N.new("ShaderNodeMath"); h.operation="MULTIPLY"; h.inputs[1].default_value=.5
    L=t.links.new; L(tc.outputs["Object"],mp.inputs["Vector"]); L(mp.outputs[0],ln.inputs[0]); L(ln.outputs["Value"],h.inputs[0]); L(h.outputs[0],rp.inputs[0]); L(rp.outputs[0],b.inputs["Base Color"]); return m
BAG=[bagmesh(k) for k in range(8)]
for k,me in enumerate(BAG): me.materials.clear(); me.materials.append(bagmat(k)); me.polygons.foreach_set("material_index",[0]*len(me.polygons))
def tmpl(o): me=o.data; bpy.data.objects.remove(o); return me
CAN=[]; BOT=[]
for k in range(8):
    o=lathe("can",[(0,0),(.028,.0),(.033,.010),(.033,.115),(.027,.128),(0,.126)],"pk%d"%k,n=20); CAN.append(tmpl(o))
    o=lathe("bo",[(0,0),(.032,0),(.036,.015),(.036,.055),(.0365,.056),(.0365,.120),(.036,.121),(.034,.150),(.017,.186),(.017,.192),(.021,.193),(.021,.216),(0,.217)],"pk%d"%k,n=20); o.data.materials.append(M["white_"]); [setattr(g,"material_index",1) for g in o.data.polygons if .056<=g.center[2]<=.120 or g.center[2]>.1925]; BOT.append(tmpl(o))
def put(me,x,y,z,s=1,rz=0,rx=0):
    o=bpy.data.objects.new("i",me); C.objects.link(o); o.location=(x,y,z); o.scale=s if isinstance(s,tuple) else (s,)*3; o.rotation_euler=(rx,0,rz); return o
def snowfall(x0,x1,y0,y1,t0,t1,n=70,h=3.2):
    for i in range(n):
        x,y=q.uniform(x0,x1),q.uniform(y0,y1); z=q.uniform(0,h)+.55*(t1-t0); o=put(SNOWM,x,y,z,q.uniform(.5,1.1)); o.keyframe_insert("location",frame=fr(t0)); o.location=(x+q.uniform(-.3,.3),y,z-.75*(t1-t0)); o.keyframe_insert("location",frame=fr(t1)); lin(o); visible_j(o,[(t0,t1)])
o=sph("sn",(0,0,0),.011,"snowf",None,8); SNOWM=tmpl(o)
def house(x,y,w,h,k,lit=0,ry=0,d=3):
    box("ho",(x,y+d/2,h/2),(w,d,h),"fac%d"%(k%4),.02); n=max(1,int(w/1.15))
    for r in range(1,int(h/1.9)+1):
        for i in range(n):
            wx=x-w/2+w*(i+.5)/n; z=1.9*r+.55
            if z+.6>h: continue
            box("wf",(wx,y-.01,z),(.66,.06,1.0),"white_" if k%2 else "frameK",.01); box("wi",(wx,y-.045,z),(.54,.02,.88),"winy" if q.random()<lit else "wind" if q.random()<.3 else "nite",0)
def lamp_(x,y,h=3.4,e=150,spans=None,arm=.5):
    cyl("po",(x,y,h/2),.035,h,"black_"); box("ar",(x+arm/2,y,h),(abs(arm)+.05,.05,.05),"black_",.01); sph("lb",(x+arm,y,h-.10),(.12,.12,.09),"lampw",None,16); l=light("SPOT","la",(x+arm,y,h-.2),(x+arm,y-.05,0),e,(1,.70,.38),spans or [(0,END+1)],spot_size=2.3,spot_blend=.8,shadow_soft_size=.10)
# ---------- the kiosk ----------
def kiosk():
    box("road",(0,-6.5,-.12),(40,9,.1),"wet",0); box("pave",(0,-1.0,-.05),(40,2.0,.1),"pav",.01); [box("slab",(x*.8-8,-1.0,.002),(.012,2.0,.004),"black_",0) for x in range(21)]
    X0,X1=-1.55,1.0; box("base",(-.30,0,.24),(3.0,.22,.48),"tile_",.01); box("sill",(-.28,-.20,.50),(2.72,.56,.07),"sillm",.015)
    for x,w in((-1.70,.30),(1.08,.16),(2.02,.16)): box("pil",(x,0,1.2),(w,.24,2.4),"frameK",.01)
    box("mul",(-.72,.01,1.42),(.07,.08,1.78),"frameK",.008); box("top",(.15,0,2.42),(4.0,.24,.24),"frameK",.01); box("win",(-.28,.03,1.42),(2.6,.012,1.78),"gls",0); box("door",(1.55,.03,1.15),(.78,.014,2.2),"gls",0); [box("df",(1.55+s*.41,.02,1.15),(.07,.07,2.3),"white_",.01) for s in(-1,1)]; cyl("hd",(1.24,-.06,1.1),.014,.5,"steel_")
    box("up",(0,1.5,5.0),(4.3,3.3,3.9),"kwall",.02)
    for i in(-1.35,0,1.35): box("wf",(i,-.17,4.3),(.80,.06,1.15),"white_",.01); box("wi",(i,-.205,4.3),(.68,.02,1.03),"nite",0)
    box("sign",(.10,-.24,2.86),(3.9,.20,.62),"signb",.03); s=text3d("PX","PIXIE KIOSK",(.10,-.36,2.69),.47,"neonR",.03); s.data.space_character=1.10; visible_j(s,[(C18,END+1)]); visible_j(box("sl",(.10,-.35,2.62),(3.4,.02,.025),"neonR",0),[(C18,END+1)])
    # inside
    visible_j(box("ped",(.60,.50,.49),(.50,.50,1.0),"oakx",.02),[(C16,C17)]); box("fl",(0,1.9,.0),(4.1,3.7,.03),"floorK",0); box("ce",(0,1.9,2.72),(4.1,3.7,.05),"white_",0); box("bw",(0,3.72,1.35),(4.1,.08,2.8),"purple",0); box("lw",(-2.03,1.9,1.35),(.08,3.7,2.8),"purple",0); box("rw",(2.10,1.9,1.35),(.08,3.7,2.8),"white_",0); [box("cl",(x,y,2.68),(.85,.50,.02),"ceil",0) for x in(-.9,.9) for y in(1.1,2.7)]
    for z in[.35+.40*i for i in range(6)]:   # back shelves full of chips, up to the ceiling
        box("sh",(.55,3.50,z),(2.75,.36,.03),"white_",.004)
        for i in range(13): k=(i//2+int(z*5))%8; put(BAG[k],-.72+.21*i+q.uniform(-.01,.01),3.42+q.uniform(-.02,.02),z+.016,(.20,.26,.30),q.uniform(-.12,.12),-.06)
    for z in(.5,.9,1.3,1.7,2.1):
        box("sr",(1.90,1.7,z),(.30,2.3,.03),"white_",.004)
        for i in range(19): put((CAN+BOT)[(i//3+int(z*7))%16],1.84,.65+.115*i,z+.015,.95)
    for fx,m0 in((-1.52,0),):   # fridge
        box("fb",(fx,3.45,1.05),(.86,.06,2.06),"fridgeL",0); [box("fs",(fx+s*.43,3.15,1.05),(.05,.64,2.1),"pk0",.015) for s in(-1,1)]; box("ft",(fx,3.15,2.12),(.91,.64,.16),"pk0",.02); box("fu",(fx,3.15,.06),(.91,.64,.14),"pk0",.02); box("fg",(fx,2.84,1.05),(.80,.01,1.9),"glsb",0); cyl("fh",(fx+.34,2.80,1.1),.012,.5,"steel_")
        for z in(.22,.60,.98,1.36,1.72): box("fsh",(fx,3.15,z),(.80,.50,.015),"steel_",0); [put((BOT if z<1.4 else CAN)[(i//2+int(z*6))%8],fx-.32+.092*i,3.0+.16*(j),z+.01,1.15) for i in range(8) for j in range(2)]
    light("AREA","frl",(-1.52,2.95,1.1),(-1.52,0,1.0),22,(.70,.88,1),[(0,END+1)],shape="RECTANGLE",size=.7,size_y=1.8)
    # counter with sweets, freezer
    box("co",(.40,2.0,.48),(2.1,.56,.96),"white_",.02); box("ct",(.40,1.98,.985),(2.2,.66,.05),"oakx",.012)
    for r in range(3):
        for i in range(8): x=-.52+.262*i; z=.30+.22*r; box("bx",(x,1.66-.05*(2-r),z),(.235,.17,.09),"pk%d"%((i+r*3)%8),.008); [box("ri",(x-.08+.04*j,1.64-.05*(2-r),z+.055),(.028,.13,.05),"pk%d"%((i*3+r+4)%8),.006) for j in range(5)]
    for i in range(3): cyl("gl",(1.18+.0*i,1.86+.15*i,1.09),.055,.16,"glsb",n=24); [sph("cd",(1.18+q.uniform(-.03,.03),1.86+.15*i+q.uniform(-.03,.03),1.03+.024*j),.019,"pk%d"%((i*3+j)%8),None,10) for j in range(5)]
    box("fz",(-1.45,1.05,.40),(.86,1.25,.78),"white_",.05); box("fzi",(-1.45,1.05,.785),(.74,1.10,.02),"fridgeL",0); box("fzg",(-1.45,1.05,.905),(.84,1.2,.012),"glsb",0); [box("fzr",(-1.45+s*.40,1.05,.86),(.06,1.25,.10),"pk2",.02) for s in(-1,1)]; [box("fzr",(-1.45,1.05+s*.60,.86),(.86,.06,.10),"pk2",.02) for s in(-1,1)]
    for i in range(6):
        for j in range(5): x,y=-1.72+.108*i,.64+.20*j; k=(i*2+j)%8; w=box("lo",(x,y,.835),(.072,.125,.030),"pk%d"%k,.014,3,(rad(8),0,q.uniform(-.3,.3))); box("st",(x,y-.085,.832),(.016,.06,.008),"oakx",.002)
    text3d("EIS","EIS",(-1.97,1.05,1.55),.42,"neonB",.02,(PI/2,0,PI/2))
    for x,y,e in((-.9,1.1,24),(.9,1.1,24),(-.9,2.7,15),(.9,2.7,18)): light("AREA","in",(x,y,2.60),(x,y,0),e,(1,.90,.74),[(0,END+1)],shape="RECTANGLE",size=.9,size_y=.6)
    house(-4.6,0,4.9,5.6,0,0); house(4.9,0,5.2,6.4,2,0); house(-9.6,0,5,6.0,3,0); house(10,0,5,5.4,1,0)
kiosk()
# ---------- characters ----------
cup=Toon("cup",S0); man=Toon("man"); CA=empty("case")     # the suitcase hangs on the right hand
parent([box("cb",(0,0,-.20),(.13,.50,.32),"case",.045,5),box("cs",(0,-.13,-.20),(.14,.045,.33),"cased",.01),box("cs",(0,.13,-.20),(.14,.045,.33),"cased",.01),*[box("ck",(-.072,y,-.10),(.014,.05,.05),"steel_",.006) for y in(-.13,.13)]],CA); o=curve("ch",[(0,.09*math.cos(a),-.045+.075*math.sin(a)) for a in[PI*i/10 for i in range(11)]],.014,"cased"); o.parent=CA; CA.parent=cup.root
ICE=empty("ice",(0,0,1.10)); ICE.parent=cup.body; parent([box("ic",(-.10,-.06,.07),(.19,.19,.19),"icec",.03,4,(.3,.5,.2)),box("ic",(.13,.05,.06),(.18,.18,.18),"icec",.03,4,(-.4,.2,.8)),box("ic",(-.02,.14,.05),(.17,.17,.17),"icec",.03,4,(.6,-.3,.1)),cyl("sw",(.13,-.10,.28),.024,.62,"straw",rot=(0,.28,0)),*[cyl("iz",(.415*math.sin(a),-.415*math.cos(a),-.20),.004,.15+.05*(i%3),"icec",r2=.022,n=10,bev=0) for i,a in enumerate([-1.5,-1.15,-.85,.80,1.05,1.4])]],ICE)
def case_(t0,t1,hand): act([CA],t0,t1,lambda t:hand(t))
def hold(t0,t1,fn,stand=None):   # the case follows the hand of the same movement
    def f(t):
        p=dict(Toon.D); p.update(fn(t)); h=V3(p["hr"]); CA.location=h+V3((.0,0,-.01)) if stand is None else stand; CA.rotation_quaternion=Quaternion((1,0,0),rad(p.get("csw",0))); CA.scale=(1,1/max(.05,p["flat"])*p["flat"],1)
    act([CA],t0,t1,f)
ss=sst
STK=dict(flat=.10,fl=(-.40,.0,.22),fr=(.30,0,.02),pl=0,pr=0,hl=(-.66,0,.98),hr=(.55,0,.40),roll=8,bob=.03,blink=False,lean=0)   # the pose of the sticker: running, one hand up, suitcase
# feet turned sideways in the sticker look like running
SX,SY,SZ=-.05,-.075,.60
# ---------- 1 the sticker quits ----------
POP=.38
def s1(t):
    P0=dict(STK,loc=(SX,SY,SZ),look=(0,0)); u=ss(t,POP,POP+.22); hop=max(0,math.sin(PI*min(1,max(0,(t-POP)/.38))))
    P1=dict(loc=(SX,-.30,.535),flat=1,hl=(-.50,-.20,.50),hr=(.55,-.15,.45),brow=(-.1,.75),lid=.18,lean=0)
    sl=ss(t,1.02,1.22); bk=ss(t,1.75,2.15); P2=dict(P1,hr=(.62,.35,1.02),twist=28,look=(.9,.4),roll=4); P3=dict(P1,hl=(-.40,-.20,.34),hr=(.40,-.20,.34),brow=(-.1,.9),lid=.30,twist=0,lean=3)
    p=mix(mix(mix(P0,P1,u),P2,sl),P3,bk); x,y,z=p["loc"]; p["loc"]=(x,y,z+.16*hop); p["sq"]=1+.16*math.sin(min(1,max(0,(t-POP)/.62))*4*PI)*math.exp(-4*max(0,t-POP)); p["blink"]=t>1; return p
cup.anim(0,C2-.03,s1); hold(0,C2-.03,s1,V3((-.85,.25,.33)))
NOTE=empty("note",(.235,-.005,1.06)); pap=box("pa",(0,0,0),(.27,.004,.19),"paperw",0); tx=text3d("kt","KÜNDIGUNG",(0,-.005,.005),.040,"inkr",.0008); ty=[box("li",(0,-.004,z),(.19,.002,.006),"ink",0) for z in(-.02,-.04,-.06)]; tp=[box("tp",(s*.125,-.006,.088),(.05,.002,.022),"case",0,3,(0,s*.7,0)) for s in(-1,1)]; parent([pap,tx,*ty,*tp],NOTE); NOTE.rotation_euler=(0,-.06,0)
visible_j(NOTE,[(1.22,C3),(C15,C17)]); keys(NOTE,"scale",[(1.18,(1.25,1.25,1.25)),(1.30,(1,1,1))]); snd("plastic",POP+.03,1.3); snd("thud_soft",POP+.36,1.0); snd("paper",1.08,1.0); snd("glass",1.22,1.3)
# ---------- 2 he complains ----------
T5=W("Mir")
def s2(t):
    b=math.sin(t*7)*.03; P1=dict(loc=(SX,-.30,.535),hl=(-.58,-.34,.72+b),hr=(.58,-.34,.72-b),brow=(-.05,.8),lid=.16,lean=-2+b*40,look=(0,.05),roll=3*math.sin(t*3.1)); P2=dict(P1,hl=(-.62,-.12,1.18),hr=(.62,-.12,1.18),brow=(.5,.7),lid=0,lean=-8,sq=1.04)
    return mix(P1,P2,ss(t,T5-.10,T5+.14)*(1-.35*ss(t,T5+.75,T5+.95)))
cup.anim(C2,C3-.03,s2); hold(C2,C3-.03,s2,V3((-.85,.25,.33)))
B=[w for w in WD if w["who"]=="B"]; cup.say(B,LD); man.say([w for w in WD if w["who"]=="K"],LD)
# ---------- 3, 4 out into the night ----------
X=ST; box("road",(X,-5.6,-.12),(44,7.4,.1),"wet",0); box("pave",(X,-.9,-.05),(44,2.0,.1),"pav",.01); [box("slab",(X+x*.8-16,-.9,.002),(.012,2.0,.004),"black_",0) for x in range(41)]
for i,(w,h) in enumerate([(5,6),(4.4,5.2),(5.4,7),(4.6,5.8),(5,6.6),(4.6,5.4)]): house(X-13+5.05*i,.1,w,h,i,.16)
for i,c in enumerate(["neonP","neonB","winy","neonP","neonB"]): box("shopw",(X-9+4.3*i,.05,.92),(2.0,.05,1.25),["shp","shb","shy"][i%3],.01); [box("nn",(X-9+4.3*i+dx,.0,.92+dz),sz,c,.01) for dx,dz,sz in((0,.66,(2.08,.04,.035)),(0,-.66,(2.08,.04,.035)),(-1.03,0,(.035,.04,1.34)),(1.03,0,(.035,.04,1.34)))]; [cyl("ob",(X-9.6+4.3*i+.32*j,.02,.42+.10*(j%3)),.10,.34+.20*(j%3),"nite",r2=.06,n=12) for j in range(5)]; light("AREA","nl",(X-9+4.3*i,-.15,1.9),(X-9+4.3*i,-2,0),120,dict(neonP=(1,.15,.5),neonB=(.15,.55,1),winy=(1,.6,.25))[c],[(C3,C5)],size=.9)
for x in(-6,-1.2,3.6,8.4): lamp_(X+x,-.35,3.2,620,[(C3,C5)])
V=1.75; XS=X-2.6; light("AREA","f3",(X+.5,-4.2,1.5),(X-.8,-1.1,.35),150,(.60,.74,1),[(C3,C4)],size=2.2); light("AREA","f3w",(X+2.2,-3.0,.9),(X-.6,-1.1,.3),60,(1,.62,.32),[(C3,C4)],size=1)
def s3(t):
    ph=(t-C3)*13.5; p=run(ph); p.update(loc=(XS+V*(t-C3),-1.15,0),yaw=44,brow=(.1,.55),lid=.06,look=(.25,0),csw=14*math.cos(ph)); return p
cup.anim(C3,C4-.03,s3); hold(C3,C4-.03,s3); [snd("step_stone",C3+.10+i*PI/13.5,.55,pitch=1.35) for i in range(int((C4-C3)/(PI/13.5)))]; snd("suitcase_drop",C3+.06,.7,pitch=1.3)
X4=X+2.2; TN=W("Noch."); light("AREA","k4",(X4-1.0,-4.0,1.4),(X4,-1.8,.4),70,(1,.80,.58),[(C4,C5)],size=1); light("AREA","r4",(X4+1.2,-.9,1.3),(X4,-1.8,.35),60,(.95,.25,.60),[(C4,C5)],size=.7); light("AREA","r5",(X4-1.3,-.9,1.1),(X4,-1.8,.35),55,(.25,.55,1),[(C4,C5)],size=.7)
def s4(t):
    ph=(t-C4)*7.6; a=1-ss(t,TN-.55,TN-.30); p=mix(dict(loc=(0,0,0),hr=(.52,0,.40)),run(ph,.55),a); y=-1.0-.62*min(t-C4,TN-.42-C4); u=ss(t,TN-.25,TN); p=mix(p,dict(p,look=(.1,1),brow=(.7,-.55),lid=0,lean=-6,hl=(-.46,-.16,.86)),u); p.update(loc=(X4,y,0),yaw=8,csw=8*math.cos(ph)*a); return p
cup.anim(C4,C5-.03,s4); hold(C4,C5-.03,s4); [snd("step_stone",C4+.2+i*PI/7.6,.5,pitch=1.3) for i in range(int((TN-.5-C4)/(PI/7.6)))]; snd("steam",W("heiß")+.02,1.1,dur=.9); snd("drip",TN+.05,.9)
for i in range(16):   # steam from the lid until "Noch."
    t0=C3+.1+i*(TN-C3)/16; L=1.15; o=sph("pf",(0,0,0),1,"puff",None,16); a=q.uniform(-.05,.05)
    def pf(t,t0=t0,a=a,o=o):
        u=max(0,min(1,(t-t0)/L)); tt=min(t,t0)
        if t0<C4: bx,by,bz=XS+V*(t0-C3)+.02,-1.15,.55
        else: bx,by,bz=X4,-1.0-.62*min(t0-C4,TN-.42-C4),.55
        o.location=(bx+a+.05*math.sin(4*u+a*40),by+.02,bz+.50*u); r=.035+.10*u; r*=1-max(0,u-.55)/.45; o.scale=(max(r,1e-3),)*3; o.rotation_quaternion=(1,0,0,0)
    e1=min(t0+L,C4 if t0<C4 else C5)-.03
    if e1>t0+.1: act([o],t0,e1,pf); visible_j(o,[(t0,e1)])
    else: bpy.data.objects.remove(o)
snowfall(X-4,X+5,-2.4,.0,C3,C5,110)
# ---------- 5 the tram is gone ----------
X=TR; box("road",(X,-3.5,-.12),(40,12,.1),"wet",0); box("pave",(X,-2.2,.02),(40,1.7,.16),"pav",.02); [box("rl",(X,y,-.06),(40,.06,.05),"rail",.008) for y in(-.2,1.0)]
for i,(w,h) in enumerate([(5,6),(4.4,7),(5.4,5.6),(4.6,6.8),(5,6)]): house(X-10+5.05*i,3.0,w,h,i+1,.14)
cyl("po",(X+.95,-1.75,1.3),.03,2.5,"steel_"); box("hs",(X+.95,-1.78,2.28),(.50,.05,.50),"pk5",.02); text3d("H","H",(X+.95,-1.83,2.10),.40,"pk3",.01); box("hn",(X+.95,-1.78,1.88),(.92,.04,.20),"paperw",.01); text3d("NK","Nied Kirche",(X+.95,-1.81,1.825),.135,"ink",.004)
TM=empty("tram",(X,.4,0)); light("AREA","k5",(X-3.2,-3.0,1.5),(X-.7,-1.6,.5),85,(1,.78,.52),[(C5,C6)],size=.9); light("AREA","k6",(X-2.0,1.4,2.2),(X-.4,-1.6,.4),90,(.40,.60,1),[(C5,C6)],size=1.4); L_=[box("tb",(0,0,1.45),(9.6,2.0,2.3),"tramc",.22,6),box("tw",(0,-1.005,1.85),(8.8,.02,.85),"tramw",.01),box("tl",(0,-1.008,.95),(9.3,.02,.10),"white_",0),box("tk",(0,0,.22),(8.8,1.8,.3),"black_",.05),box("bk",(-4.81,0,1.95),(.02,1.5,.8),"tramw",.01)]+[box("tp",(x,-1.02,1.85),(.10,.02,.9),"tramc",0) for x in(-3.2,-1.6,0,1.6,3.2)]+[sph("rl",(-4.82,y,.75),.09,"redsig",None,12) for y in(-.7,.7)]; parent(L_,TM)
TG=W("Weg."); act([TM],C5,C6-.03,lambda t:(setattr(TM,"location",(X+5.0+1.6*(t-C5)+5.5*max(0,t-C5-.10)**2,.4,0)),setattr(TM,"rotation_quaternion",(1,0,0,0)),setattr(TM,"scale",(1,1,1))))
for x in(-2.8,3.0): lamp_(X+x,-2.9,3.3,560,[(C5,C6)],.4)
def s5(t):
    ph=(t-C5)*15; a=1-ss(t,TG,TG+.25); p=run(ph,a*1.05); x=X-1.35+1.15*min(t-C5,TG+.02-C5); p.update(loc=(x,-1.62,.10),yaw=100-178*ss(t,TG+.02,TG+.26),brow=(.6,-.4),look=(.5,.1),csw=14*math.cos(ph)*a); w=dict(p,hl=(-.30,-.52,1.12+.08*math.sin(t*16)),lid=0); p=mix(p,w,ss(t,C5+.1,C5+.4)); return mix(p,dict(p,hl=(-.52,-.02,.38),brow=(.2,-.8),lid=.25,lean=8,sq=.95,look=(.6,-.1)),ss(t,TG+.10,TG+.30))
cup.anim(C5,C6-.03,s5); hold(C5,C6-.03,s5); snd("train_pass",C5+.05,1.0,dur=C6-C5-.05); [snd("step_stone",C5+.05+i*PI/15,.5,pitch=1.35) for i in range(4)]; snowfall(X-1.2,X+4,-3.0,2.0,C5,C6,90)
# ---------- 6 the supermarket is shut ----------
X=SU; box("road",(X,-5,-.12),(40,10,.1),"wet",0); box("pave",(X,-.9,-.02),(40,1.9,.1),"pav",.02); box("wall",(X,.6,2.2),(9,1,4.4),"fac2",.02); box("op",(X,.085,1.0),(2.3,.04,2.0),"nite",0); [box("fr",(X+s*1.20,.06,1.0),(.10,.14,2.05),"white_",.01) for s in(-1,1)]; box("ft",(X,.02,2.12),(2.6,.24,.24),"white_",.02); box("sg",(X,.0,2.62),(3.3,.14,.50),"supg",.04); setattr(text3d("sp","SUPERMARKT",(X,-.09,2.47),.33,"lett",.012).data,"space_character",1.14)
SH=empty("shut",(X,0,0)); parent([box("sl",(0,.02,.05+.098*i),(2.28,.05,.092),"shut",.018,3) for i in range(21)],SH); ZU=W("Zu."); SO=W("Sonntag.")
act([SH],C6,C7-.03,lambda t:(setattr(SH,"location",(X,0,1.72*(1-min(1,max(0,(t-ZU+.26)/.26))**2)+.03*abs(math.sin(28*(t-ZU)))*math.exp(-9*(t-ZU))*(t>ZU))),setattr(SH,"rotation_quaternion",(1,0,0,0)),setattr(SH,"scale",(1,1,1))))
PL=empty("plate",(X+.34,-.10,1.36)); parent([box("pp",(0,0,0),(.84,.03,.40),"paperw",.02),text3d("p1","SONNTAG",(0,-.022,.035),.125,"inkr",.004),text3d("p2","GESCHLOSSEN",(0,-.022,-.125),.098,"ink",.004)],PL); visible_j(PL,[(SO-.02,C7)]); act([PL],SO-.02,C7-.03,lambda t:(setattr(PL,"rotation_quaternion",Quaternion((0,1,0),.30*math.exp(-5*(t-SO))*math.cos(18*(t-SO)))),setattr(PL,"scale",(1,1,1)),setattr(PL,"location",(X+.34,-.10,1.36)))); snd("gate",ZU-.16,.9); snd("metal_plate_heavy",ZU,1.5); snd("wood",SO,1.3)
lamp_(X-1.9,-1.1,3.2,420,[(C6,C7)],.5); light("AREA","k8",(X+1.3,-3.2,1.2),(X-.3,-.7,.4),60,(1,.80,.58),[(C6,C7)],size=.8); light("AREA","sgl",(X,-.5,2.7),(X,-1.5,0),60,(.35,1,.45),[(C6,C7)],size=1.2); light("AREA","fr6",(X+1.6,-3.6,1.6),(X,0,.8),34,(.55,.68,1),[(C6,C7)],size=1.4)
def s6(t):
    ph=(t-C6)*13; st=ZU-.22; a=1-ss(t,st-.15,st); p=run(ph,a); y=-1.95+1.25*min(t-C6,st-C6); j=ss(t,ZU-.02,ZU+.10)*(1-ss(t,ZU+.25,ZU+.55)); tu=ss(t,ZU+.45,ZU+.80); p=mix(p,dict(p,sq=.80,hl=(-.56,-.1,1.05),brow=(.8,-.4)),j); p=mix(p,dict(p,hl=(-.56,-.18,.60),brow=(.1,-.7),lid=.34,look=(0,-.25),sq=.97),tu); p.update(loc=(X-.20,y,.03+.10*math.sin(PI*min(1,max(0,(t-ZU)/.28)))),yaw=158-142*tu,csw=12*math.cos(ph)*a); return p
cup.anim(C6,C7-.03,s6); hold(C6,C7-.03,s6); [snd("step_stone",C6+.05+i*PI/13,.5,pitch=1.35) for i in range(4)]; snowfall(X-1.4,X+1.4,-1.7,-.2,C6,C7,50)
# ---------- 7 frozen at the river ----------
X=RI; box("bank",(X,-1.1,-.05),(30,2.2,.1),"pav",.02); box("wat",(X,9,-.55),(60,18,.1),"river",0); box("far",(X,18.5,-.2),(60,2,.9),"nite",.1); EK=W("Eiskaffee")
for i in range(13): cyl("rp",(X-4.2+.7*i,.0,.44),.022,.88,"rail")
for z in(.45,.88): cyl("rr",(X,.0,z),.026,9,"rail",rot=(0,PI/2,0))
for i in range(15): sph("tr",(X-15+2.2*i+q.uniform(-.5,.5),18+q.uniform(-.5,.5),.9+q.uniform(0,.5)),(1.5,1,1.3+q.uniform(0,.7)),"nite",None,14)
for i in range(16): x=X-14+1.9*i+q.uniform(-.6,.6); z=.5+q.uniform(0,1.5); sph("bl",(x,16.8,z),.075+.05*q.random(),["starl","winy","winy","neonB"][i%4],None,10)
sph("mo",(X+2.2,30,10.2),1.15,"moon",None,32); [sph("sr",(X-14+28*q.random(),32,5+13*q.random()),.035+.03*q.random(),"starl",None,6) for i in range(46)]
light("SUN","mn",(X+5,20,12),(X,0,0),.9,(.55,.70,1),[(C7,C8)],angle=.05); light("AREA","k7",(X-1.5,-2.6,1.7),(X,-.7,.4),30,(.62,.78,1),[(C7,C8)],size=.9); light("AREA","r7",(X+1.1,.5,1.1),(X,-.7,.45),26,(.45,.65,1),[(C7,C8)],size=.5); light("AREA","w7",(X+1.8,-2.2,.9),(X,-.7,.4),13,(1,.62,.35),[(C7,C8)],size=.6); light("AREA","kf7",(X+.4,-2.3,.8),(X,-.7,.45),14,(1,.90,.80),[(C7,C8)],size=.5)
visible_j(ICE,[(EK-.02,C17)])
act([ICE],EK-.02,C17-.03,lambda t:(setattr(ICE,"location",(0,0,1.085)),setattr(ICE,"rotation_quaternion",(1,0,0,0)),setattr(ICE,"scale",(max(.02,min(1,(t-EK+.02)/.12)*(1+.45*math.exp(-9*max(0,t-EK-.1))*math.sin(26*max(0,t-EK-.1)))),)*3)))
def s7(t):
    sh=.022*math.sin(t*78)*(1-.5*ss(t,EK,EK+.3)); u=ss(t,EK-.10,EK+.08); P=dict(loc=(X+sh*.5,-.72,0),yaw=-4,hl=(-.12,-.50,.62+sh),hr=(.14,-.50,.52-sh),brow=(.45,-.85),lid=.20,roll=sh*90,look=(0,.1),sq=.96,fl=(-.10,0,0),fr=(.10,0,0)); return mix(P,dict(P,hl=(-.58,-.25,.72),hr=(.58,-.25,.72),lid=.38,brow=(0,-.5),look=(0,.55)),u)
cup.anim(C7,C8-.03,s7); hold(C7,C8-.03,s7,V3((.82,.10,.38))); snd("china",C7+.25,.8,pitch=1.5); snd("china",C7+.70,.8,pitch=1.6); snd("ice",EK-.01,1.6); snowfall(X-1.5,X+1.6,-2.0,1.5,C7,C8,90,2.4)
# ---------- 8 one window is still lit ----------
def s8(t):
    ph=(t-C8)*5.2; p=run(ph,.40); u=ss(t,W("Nur",1)+.05,W("Nur",1)+.35); p=mix(p,dict(loc=(0,0,0),hr=(.52,0,.40),hl=(-.5,0,.45),sq=1.05),u); k=min(t,W("Nur",1)+.15)-C8; p.update(loc=(-.55,-7.1+.34*k,-.07),yaw=176,csw=6*math.cos(ph)*(1-u)); return p
cup.anim(C8,C9-.03,s8); hold(C8,C9-.03,s8); [snd("step_stone",C8+.15+i*PI/5.2,.45,pitch=1.2) for i in range(3)]; light("AREA","b8",(-2.6,-9.4,2.4),(-.5,-7,.3),130,(.45,.60,1),[(C8,C9)],size=1.2); snowfall(-2.6,2.2,-7.6,-1,C8,C9,120,3.4)
# ---------- 12, 13, 15 the seller ----------
def mn(t):
    a=math.sin(t*1.9); P=dict(loc=(.35,2.62,0),hl=(-.34,-.36,1.04),hr=(.34,-.36,1.04),head=(4+1.5*a,3*a,-8),look=(-.35,-.45),brow=(.25,-.1),lid=.05,lean=2+a)
    k=ss(t,SG["K1"][0]-.05,SG["K1"][0]+.25)*(1-ss(t,C14-.05,C14)); P=mix(P,dict(P,hl=(-.40,-.55,1.32),head=(8+2*math.sin(t*5),8,-10),brow=(.9,-.2)),k); z=ss(t,C15+.02,C15+.3); return mix(P,dict(P,hr=(.30,-.66,1.40),head=(3,-7,12),look=(.15,-.25),brow=(.7,.05),lid=(.05,.45)),z)
man.anim(0,C17-.03,mn); man.anim(C17,END,lambda t:dict(loc=(.52,2.62,0),hl=(-.34,-.36,1.04),hr=(.34,-.36,1.04),head=(3+2*math.sin(t*1.9),3*math.sin(t*1.3),0),look=(-.2,-.2),brow=(.2,-.1),lid=.04)); visible_j(man.root,[(0,C9),(C12,C14),(C15,C16),(C17,END+1)]); man.mood([(0,{"SMILE":.9}),(SG["K1"][0]-.1,{"SMILE":1}),(SG["K1"][0]+.1,{"SMILE":.55}),(SG["K1"][1],{"SMILE":.6}),(SG["K1"][1]+.25,{"SMILE":1}),(C15,{"SMILE":1}),(C15+.2,{"SMILE":.5}),(SG["K2"][1]-.05,{"SMILE":.5}),(SG["K2"][1]+.2,{"SMILE":1})])
# ---------- 14 the cup on the counter, 16 he sees his own outline ----------
def s14(t):
    b=.05*abs(math.sin((t-C14)*6)); P=dict(loc=(-.02,1.98,1.01+b*.34),yaw=168,hl=(-.42,-.36,.66),hr=(.42,-.36,.66),brow=(.9,-.35),lid=0,look=(.1,.35),lean=-5); u=ss(t,W("Hier")-.1,W("Hier")+.2); return mix(P,dict(P,hl=(-.60,-.22,.95+.05*math.sin(t*9)),hr=(.60,-.22,.95-.05*math.sin(t*9)),sq=1.04,roll=5*math.sin(t*4.5),look=(-.2,.2)),u)
cup.anim(C14,C15-.03,s14); hold(C14,C15-.03,s14,V3((-.80,.20,.33))); cup.anim(C15,C16-.03,s14); hold(C15,C16-.03,s14,V3((-.80,.20,.33)))
def s16(t):
    u=ss(t,C16+.02,C16+.30); return mix(dict(loc=(.60,.50,1.0),yaw=-150,brow=(.5,0)),dict(loc=(.60,.50,1.0),yaw=-184,twist=0,brow=(1.1,-.5),lid=0,sq=1.07,lean=-6,look=(.95,-.15),hl=(-.55,-.1,.95),hr=(.55,-.1,.95)),u)
cup.anim(C16,C17-.03,s16); hold(C16,C17-.03,s16,V3((-.9,.2,.33)))
def cupline():   # dashed outline where he used to hang, on the glass
    P=[(-.27,.42),(-.40,1.38),(-.44,1.40),(-.42,1.50),(-.36,1.53),(.36,1.53),(.42,1.50),(.44,1.40),(.40,1.38),(.27,.42),(-.27,.42)]; L=[((-.14,.42),(-.30,.28)),((-.30,.28),(-.46,.34)),((.14,.42),(.24,.24)),((.24,.24),(.30,.04)),((.30,.04),(.44,.06)),((-.34,.95),(-.56,.80)),((-.56,.80),(-.66,1.02)),((.34,.95),(.50,.70)),((.50,.70),(.55,.42))]; o=[]
    for a,b in list(zip(P,P[1:]))+L:
        d=math.dist(a,b); n=max(1,round(d/.12))
        for i in range(n): u0,u1=(i+.18)/n,(i+.82)/n; o.append(curve("da",[(SX+S0*(a[0]+(b[0]-a[0])*u),-.012,SZ+S0*(a[1]+(b[1]-a[1])*u)) for u in(u0,u1)],.0065,"dash"))
    e=empty("outline"); parent(o,e); return e
OL=cupline(); visible_j(OL,[(C15,W("wieder",0)+.35)]); snd("glass_light",C16+.06,1.1)
# ---------- 17 back on the glass ----------
HF=W("Fenster.",0)
def s17(t):
    P=dict(loc=(SX-.27,-.40,.535),yaw=-10,hl=(-.5,-.2,.6),hr=(.52,-.05,.40),brow=(.5,.1),look=(.5,.3)); Q=dict(STK,loc=(SX,SY,SZ),yaw=0,brow=(.35,.0),look=(0,0)); a=ss(t,HF-.42,HF+.02); p=mix(P,Q,a); x,y,z=p["loc"]; cr=ss(t,HF-.62,HF-.44)*(1-ss(t,HF-.44,HF-.30)); p["loc"]=(x,y,z+.13*math.sin(PI*a)); p["sq"]=(1-.20*cr)*(1+.14*math.exp(-7*max(0,t-HF))*math.sin(30*max(0,t-HF))*(t>HF)); p["blink"]=t<HF; p["roll"]+=6*math.exp(-5*max(0,t-HF))*math.sin(22*max(0,t-HF))*(t>HF); return p
def still(t): return dict(STK,loc=(SX,SY,SZ),brow=(.35,0),look=(0,0))
cup.anim(C17,C18-.03,s17); hold(C17,C18-.03,s17); cup.anim(C18,C20-.03,still); hold(C18,C20-.03,still); snd("cloth",HF-.40,1.0); snd("glass",HF+.01,1.4); snd("plastic",HF+.05,1.0); snd("latch",W("Koffer",1)+.02,1.0)
# ---------- 18, 19 the sign comes on ----------
ON=W("Pixie")-.02; bn=next(n for n in M["neonR"].node_tree.nodes if n.type=="BSDF_PRINCIPLED"); bs=next(n for n in M["signb"].node_tree.nodes if n.type=="BSDF_PRINCIPLED")
for t,v in((0,0),(ON-.10,0),(ON-.07,1),(ON-.02,.1),(ON+.05,1),(ON+.10,.35),(ON+.15,1)):
    bn.inputs["Emission Strength"].default_value=2.6*v; bn.inputs["Emission Strength"].keyframe_insert("default_value",frame=fr(t)); bs.inputs["Emission Strength"].default_value=.42*v; bs.inputs["Emission Strength"].keyframe_insert("default_value",frame=fr(t))
const(M["neonR"].node_tree); const(M["signb"].node_tree); light("AREA","sg",(.1,-.75,2.85),(.1,-2.4,0),60,(1,.42,.26),[(ON,END+1)],shape="RECTANGLE",size=3.4,size_y=.4); light("AREA","sg2",(.1,-1.8,3.5),(.1,0,3.0),20,(1,.62,.42),[(ON,C20)],size=2); light("AREA","stl",(-.5,-1.3,1.5),(SX,0,.9),7,(1,.88,.72),[(C18,C20)],size=.5); snd("switch",ON-.08,1.4); snd("electric",ON,.5,dur=1.2)
light("AREA","xf",(-1.6,-2.6,2.0),(0,0,1.0),42,(1,.84,.66),[(0,C3),(C17,C18),(C20,END+1)],size=1.0); light("AREA","xc",(1.9,-1.8,1.8),(0,-.1,.9),22,(.45,.60,1),[(0,C3),(C17,C18),(C20,END+1)],size=.8); light("AREA","xw",(-3,-6.5,3.4),(0,0,1.6),60,(.50,.62,1),[(C18,C20)],size=2); snowfall(-2.2,2.4,-4.2,-.5,C18,C20,130,3.6); snowfall(-.8,.9,-1.3,-.45,0,C3,26,2.0); snowfall(-.8,.9,-1.3,-.45,C20,END,26,2.0)
lamp_(-3.0,-1.5,3.5,160,[(C18,C20)],.5)
# ---------- 20 the sticker speaks ----------
WK=W("da!")+.18
def s20(t):
    u=ss(t,C20+.05,C20+.3); p=dict(STK,loc=(SX,SY,SZ),brow=(.35+.45*u,-.1),look=(0,0),blink=False,flat=.10+.10*u,bob=.03+.015*abs(math.sin(t*6.5))*u); p["hl"]=(-.66+.07*math.sin(t*15)*u,0,1.02); k=ss(t,WK,WK+.08)*(1-ss(t,WK+.38,WK+.48)); p["lid"]=(0,k); p["roll"]=8-6*k; return p
cup.anim(C20,END,s20); hold(C20,END,s20); snd("glass_light",WK+.02,.9)
cup.mood([(0,{"SMILE":.9}),(POP,{"SMILE":.9}),(POP+.25,{"SAD":.9}),(C2,{"SAD":.55}),(C3-.1,{"SAD":.5}),(C3,{"SMILE":.7}),(TN-.3,{"SMILE":.7}),(TN,{"OH":.8}),(C5,{"OH":.6}),(TG+.2,{"OH":.6}),(TG+.4,{"SAD":1}),(C6,{"SMILE":.3}),(ZU,{"OH":1}),(ZU+.5,{"OH":.5}),(ZU+.8,{"SAD":1}),(C7,{"SAD":.9}),(C7+.3,{"SAD":.5}),(C8,{"SAD":.8}),(C14-.05,{"GRIN":.2}),(C14,{"SMILE":.6}),(C15-.2,{"SMILE":.6}),(C15,{"GRIN":.7}),(C16+.05,{"GRIN":.6}),(C16+.25,{"OH":1.1}),(C17-.04,{"OH":1.1}),(C17,{"SMILE":1}),(C18,{"SMILE":1}),(C20,{"SMILE":.7}),(W("da!")+.25,{"SMILE":.7}),(W("da!")+.42,{"GRIN":.8})])
for o in S.objects:
    if o.type=="LIGHT" and o.name.split(".")[0] in("xw","sg2","stl","xf","xc","sg","in"): o.visible_glossy=False
visible_j(CA,[(0,END+1)]); S.cycles.use_light_tree=False
for m in bpy.data.materials:
    if m.name.split(".")[0] not in("ceil","neonR","fridgeL"): m.cycles.emission_sampling="NONE"
world((.16,.22,.46),.55); cam.lens=33; cam.dof.aperture_fstop=1.8
# ---------- camera ----------
shots([(0,(.10,-1.50,1.02),(.05,0,.90),(.08,-1.34,1.00),(.05,0,.91)),
 (C2,(-.16,-1.12,.92),(-.04,-.28,.82),(-.10,-.98,.90),(-.04,-.28,.83)),
 (C3,(XS+.75,-2.55,.40),(XS+.10,-1.1,.38),(XS+.75+V*(C4-C3),-2.40,.44),(XS+.10+V*(C4-C3),-1.1,.40)),
 (C4,(X4-.28,-3.55,.34),(X4,-1.05,.42),(X4+.10,-3.50,.40),(X4+.0,-1.0-.62*(C5-C4),.50)),
 (C5,(TR-3.05,-2.45,.62),(TR+.1,-1.15,.72),(TR-2.45,-2.30,.58),(TR+.3,-1.15,.66)),
 (C6,(SU+.20,-3.45,.60),(SU+.05,-.4,.98),(SU+.06,-2.60,.62),(SU+.04,-.5,.82)),
 (C7,(RI-.30,-2.02,.62),(RI+.02,-.5,.50),(RI-.06,-1.66,.52),(RI+.0,-.6,.45)),
 (C8,(-.15,-9.3,.72),(-.25,-2.0,1.05),(-.25,-8.55,.80),(-.25,-2.0,1.05)),
 (C9,(.55,2.12,1.35),(.55,3.5,1.28),(.50,2.10,1.60),(.50,3.5,2.12)),
 (C10,(-1.05,.10,1.52),(-1.48,1.05,.80),(-1.25,.28,1.40),(-1.50,1.10,.80)),
 (C11,(-1.10,1.45,1.10),(-1.52,3.1,1.05),(-1.35,1.85,1.15),(-1.52,3.1,1.12)),
 (C12,(.02,1.02,1.50),(.33,2.6,1.56),(.10,1.32,1.56),(.34,2.6,1.60)),
 (C14,(.22,3.15,1.42),(-.02,1.98,1.26),(.16,3.02,1.36),(-.02,1.98,1.27)),
 (C15,(.50,1.42,1.60),(.33,2.6,1.62),(.48,1.50,1.62),(.33,2.6,1.64)),
 (C16,(.52,1.95,1.36),(.33,.0,1.06),(.48,1.80,1.32),(.31,.0,1.06)),
 (C17,(-.30,-1.72,.98),(-.16,0,.86),(-.02,-1.42,.96),(-.05,0,.88)),
 (C18,(-.05,-1.50,.95),(-.05,0,.88),(.05,-4.55,1.25),(.10,0,1.50)),
 (C19,(.05,-4.85,1.18),(.10,0,1.62),(.12,-5.35,1.25),(.10,0,1.66)),
 (C20,(.02,-1.36,.93),(-.02,0,.88),(0,-1.16,.92),(-.03,0,.89))],END)
for o in(co,tg):     # the camera runs at his speed
    for fc in fcurves(o):
        for k in fc.keyframe_points:
            if int(round(k.co.x)) in(fr(C3),fr(C4)): k.interpolation="LINEAR"
finish(END,{"ADR":(NOTE,(-.875,-.3,2.42)),"ZEI":(NOTE,(-1.10,-.3,1.38))})
