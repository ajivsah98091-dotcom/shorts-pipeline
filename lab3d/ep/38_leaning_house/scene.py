"""38 The leaning house (Amsterdam). One brick house with a wooden lower front tips over the street; the same mesh (shape key LEAN) is used in every shot. Shot list: storyboard.md. Helpers partly from ep 45 and 37."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import lib3d
visible=lib3d.visible=visible_j
END=43.6; R=random.Random(38); K=.15
CUT=[round(round(x*24)/24,4) for x in(3.83,5.17,8.2,10.6,11.55,13.58,15.33,17.42,19.96,22.88,25.04,28.33,29.92,31.83,35.33,38.58,40.75)]
B=[0]+CUT+[60]; sp=lambda i,j=None:[(B[i],B[(i if j is None else j)+1])]
SX,BX,TX,WX,UX=100,200,300,400,500
def M2(n,c,r=.8,s=0,st=.4,d=.01,**k): m_(n,c,r,**k); s and bump(M[n],s,st,d); return M[n]
# ---------- materials ----------
def bricks(n,c1,c2,mo,bw=.40,rh=.135,ms=.014,uv=True,rough=.85,offs=.5,rot=0):
    """brick pattern on the rest position (uv RP of a house) or on object x,y (ground)"""
    m=mat(n,c1,rough); M[n]=m; N=m.node_tree; b=N.nodes["Principled BSDF"]; t=N.nodes.new("ShaderNodeTexBrick"); t.offset=offs
    for a,v in(("Color1",(*c1,1)),("Color2",(*c2,1)),("Mortar",(*mo,1))): t.inputs[a].default_value=v
    t.inputs["Scale"].default_value=1; t.inputs["Mortar Size"].default_value=ms; t.inputs["Mortar Smooth"].default_value=.1; t.inputs["Bias"].default_value=0; t.inputs["Brick Width"].default_value=bw; t.inputs["Row Height"].default_value=rh
    if uv: g=N.nodes.new("ShaderNodeUVMap"); g.uv_map="RP"; N.links.new(g.outputs[0],t.inputs["Vector"])
    else:
        g=N.nodes.new("ShaderNodeTexCoord"); mp=N.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(0,0,rot); N.links.new(g.outputs["Object"],mp.inputs[0]); N.links.new(mp.outputs[0],t.inputs["Vector"])
    N.links.new(t.outputs["Color"],b.inputs["Base Color"]); bp=N.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.5; bp.inputs["Distance"].default_value=.01; bp.invert=True; N.links.new(t.outputs["Fac"],bp.inputs["Height"]); N.links.new(bp.outputs[0],b.inputs["Normal"]); return m
bricks("brA",(.52,.13,.055),(.40,.09,.045),(.62,.50,.40)); bricks("brB",(.25,.13,.09),(.19,.10,.075),(.42,.36,.30)); bricks("brC",(.62,.36,.15),(.52,.29,.12),(.70,.60,.46)); bricks("brD",(.34,.10,.08),(.27,.08,.07),(.5,.42,.36)); bricks("brN",(.36,.15,.10),(.28,.11,.08),(.45,.38,.32))
bricks("boards",(.38,.20,.10),(.29,.15,.075),(.09,.05,.03),3.2,.26,.018); bricks("boards2",(.50,.34,.20),(.41,.27,.16),(.12,.08,.05),3.0,.24,.018)
bricks("klin",(.40,.22,.16),(.31,.17,.13),(.20,.17,.15),.34,.17,.014,False,.85,.5,.78); bricks("klinw",(.19,.095,.065),(.145,.075,.055),(.08,.065,.055),.34,.17,.014,False,.16,.5,.78); bricks("quay",(.33,.33,.34),(.27,.27,.29),(.16,.16,.17),.9,.32,.02,False); bricks("walk",(.52,.51,.49),(.47,.46,.45),(.30,.30,.30),1.2,1.2,.02,False,offs=0)
M2("wht",(.88,.87,.82),.5); M2("sandst",(.80,.72,.56),.7); M2("pui",(.025,.15,.105),.35,Coat_Weight=.4); M2("pui2",(.04,.21,.15),.35,Coat_Weight=.4); M2("nv",(.03,.07,.16),.35,Coat_Weight=.4); M2("nv2",(.05,.11,.24),.35,Coat_Weight=.4); M2("brp",(.22,.09,.04),.4); M2("brp2",(.30,.13,.06),.4); M2("gyp",(.30,.33,.33),.4); M2("gyp2",(.42,.45,.45),.4); M2("bk1",(.52,.14,.06),.85,40,.3); M2("bk2",(.42,.10,.05),.85,40,.3); M2("bk3",(.60,.20,.09),.85,40,.3); M2("rtile",(.42,.12,.06),.8,18,.6,.02); M2("rtil2",(.11,.12,.14),.7,18,.6,.02); M2("dk",(.03,.03,.035),.6); M2("mouth",(.16,.02,.02),.6)
M2("catm",(.85,.30,.04),.8,30,.3,.004); M2("cats",(.42,.13,.02),.8); M2("rugw",(.90,.86,.78),.8); M2("canal",(.035,.115,.12),.06,2.6,.35,.05,Coat_Weight=1.0); M2("canalC",(.05,.22,.25),.2); M2("peat",(.13,.075,.045),.95,9,1,.04); M2("sandb",(.55,.38,.20),.95,30,.7,.012); M2("pile",(.56,.34,.17),.8,30,.5,.01)
M2("sofa",(.95,.42,.03),.8,200,.25,.002); M2("sofa2",(1.0,.53,.07),.8,200,.25,.002); M2("rop",(.72,.55,.30),.9,90,.9,.004); M2("cheek",(.85,.14,.07),.6); M2("drop",(.55,.78,.95),.04,Coat_Weight=1.0,Emission_Color=(.5,.75,1,1),Emission_Strength=.35); M2("wet",(.10,.06,.05),.25); M2("plas",(.80,.70,.52),.9,30,.2); M2("leadw",(.16,.22,.22),.15,Coat_Weight=.8); M2("litw",(1,.66,.28),.6,Emission_Color=(1,.55,.20,1),Emission_Strength=1.3)
M2("umb",(.72,.03,.05),.5); M2("umb2",(.60,.02,.04),.5); M2("fblack",(.03,.03,.04),.8); M2("gold2",(.85,.55,.12),.3,Metallic=.8); M2("leadb",(.20,.21,.24),.4,Metallic=.8); M2("sack",(.60,.45,.27),.95,60,.6,.006); M2("hydy",(.95,.50,.02),.35,Coat_Weight=.5); M2("lime",(.86,.82,.72),.9); M2("petal",(.90,.05,.10),.6); M2("grd",(.28,.24,.19),.95,7,.8,.02)
for n,c in dict(oran=(.92,.30,.03),teal2=(.03,.36,.38),jeanb=(.06,.11,.24),brwn=(.28,.15,.08),brwn2=(.42,.26,.14),yelw=(.95,.62,.05),purp=(.36,.12,.40),blu=(.05,.20,.50),grn=(.10,.36,.14),linenw=(.80,.74,.62)).items(): fabric_(n,c)
# ---------- small helpers ----------
_seen={o.name for o in S.objects}
def closeset(spans):
    for o in list(S.objects):
        if o.name in _seen: continue
        _seen.add(o.name)
        if o in(co,tg) or(o.animation_data and o.animation_data.action and any(f.data_path=="hide_render" for f in fcurves(o))): continue
        o.hide_render=True; o.keyframe_insert("hide_render",frame=0)
        for a,b in spans: o.hide_render=False; o.keyframe_insert("hide_render",frame=fr(a)); o.hide_render=True; o.keyframe_insert("hide_render",frame=fr(b))
def grp(name,objs,loc=(0,0,0),rz=0): e=empty(name,loc); parent(objs,e); e.rotation_euler[2]=rz; return e
def arm(g,k,L): X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def look(g,L): rk(g["head"],[(t,(p,0,y)) for t,p,y in L])
def face(g,smile=True):
    eyes(g); v=[];f=[]; k=1 if smile else -1; tube(v,f,[(x*.036,.1125-.018*x*x,.046+.014*k*x*x) for x in[-1+i/5 for i in range(11)]],.0058,8); parent([mesh_("sm",v,f,"mouth"),ball("ns",(0,.114,.085),.019,"skin",(.8,1,1),12)],g["head"])
def guy(name,j,p,hr="hair",smile=True,hat=None,hem=True,long=False):
    g=figure(name,j,p,hr); face(g,smile)
    if hem: parent([lathe("hem",[(.215,.42),(.222,.44),(.205,.80),(.186,1.0),(.172,1.06)] if long else [(.196,.70),(.204,.715),(.200,.85),(.186,1.0),(.172,1.06)],j,sy=.78)],g["root"])
    if hat=="cap": parent([lathe("ca",[(.116,.135),(.122,.14),(.128,.175),(.118,.215),(.06,.245),(.01,.25)],"brwn2",sy=1.08)],g["head"])
    if hat=="beanie": parent([lathe("ca",[(.114,.136),(.121,.139),(.122,.178),(.113,.181),(.110,.215),(.065,.255),(.01,.268)],"teal2",sy=1.05)],g["head"])
    if hat=="flat": parent([lathe("ca",[(.195,.150),(.20,.158),(.19,.166),(.122,.17),(.126,.20),(.115,.245),(.01,.255)],"fblack",sy=1.0)],g["head"])
    return g
def put(g,x,y,rz,z=0): r=g["root"]; r.location=(x,y,z); r.rotation_euler=(0,0,rz)
# ---------- the house ----------
GF,EV,GH=3.0,7.9,2.75
def bell(w,ev,gh):
    """half outline of a bell gable from the eaves to the top"""
    h=w/2; P=[(h,ev),(h,ev+.18)]; 
    for i in range(1,13): t=i/12; P.append((h-(h-.86)*(t*t*(3-2*t)),ev+.18+gh*.52*t))
    P+=[(.82,ev+gh*.80)]+[(.98,ev+gh*.80),(.98,ev+gh*.86)]+[(.94*math.cos(a),ev+gh*.86+gh*.14*math.sin(a)) for a in[i*PI/2/6 for i in range(7)]]; return P
def stepg(w,ev,gh,n=5):
    P=[(w/2,ev)]; 
    for i in range(n): x=w/2-(w/2-.35)*i/(n-1); z=ev+gh*(i+1)/n; P+=[(x,z)]+([(w/2-(w/2-.35)*(i+1)/(n-1),z)] if i<n-1 else [])
    return P
def point(w,ev,gh): return [(w/2,ev),(.0,ev+gh)]
def win(x,z,w,h,lit=False,sh=None,tr="wht",n=2):
    L=[("leadw" if not lit else "litw",(x,-.005,z,w,.03,h))]; fw=.085
    L+=[(tr,(x+s*(w/2+fw/2),-.045,z,fw,.11,h+2*fw)) for s in(-1,1)]+[(tr,(x,-.045,z+s*(h/2+fw/2),w,.11,fw)) for s in(-1,1)]+[(tr,(x,-.09,z-h/2-fw-.03,w+.30,.22,.07)),("sandst",(x,-.02,z+h/2+fw+.09,w+.24,.07,.17))]
    L+=[(tr,(x,-.03,z+h*.12,w,.05,.06))]+[(tr,(x+w*(i/n-.5),-.03,z,.035,.05,h)) for i in range(1,n)]+[(tr,(x,-.03,z+h*(j/4-.5),w,.045,.028)) for j in(1,3)]
    if sh: L+=[(sh,(x+s*(w/2+fw+.20),-.04,z,.36,.06,h+.1)) for s in(-1,1)]
    return L
def hous(name,w,m,ev,gh,gab="bell",rows=((4.35,1.55),(6.75,1.30)),xs=(-1.25,0,1.25),beam=True,pui=True,tr="wht",roof="rtile",sh=None,lit=(),d=7.0,ww=.74,trim="wht",seed=1,pc=("pui","pui2")):
    half=dict(bell=bell,step=stepg,point=point)[gab](w,ev,gh); out=[(-w/2,0),(w/2,0)]+half+[(-x,z) for x,z in half[::-1] if x>1e-6]
    L0=[]; P=[plate("f",[out],.30,m,(0,.15,0),.002,rot=(PI/2,0,0)),boxes("sd",[(s*(w/2-.15),d/2+.15,ev/2,.30,d-.3,ev,0) for s in(-1,1)]+[(0,d-.15,ev/2,w-.6,.3,ev,0)],[m],0)]
    L=[]; zr=ev+gh*(.80 if gab!="point" else .97); a=math.atan2(zr-ev,w/2); l=math.hypot(w/2,zr-ev)
    for s in(-1,1): P.append(box("ro",(s*(w/4+.02),d/2+.28,(ev+zr)/2),(l+.12,d-.3,.14),roof,0,rot=(0,s*a,0)))
    P.append(plate("bk",[[(-w/2,ev),(w/2,ev),(0,zr)]],.2,m,(0,d-.1,0),.002,rot=(PI/2,0,0))); P.append(box("ch",(w*.22,d*.62,zr-.35),(.6,.6,2.2),m,0)); P.append(box("chc",(w*.22,d*.62,zr+.78),(.72,.72,.12),trim,0))
    if gab!="point": P.append(curve("tr",[(x,-.02,z) for x,z in half]+[(-x,-.02,z) for x,z in half[::-1]],.085,trim))
    k=0
    for i,(z,h) in enumerate(rows):
        for x in xs: L+=win(x,z,ww,h,k in lit,sh,tr); k+=1
    if gab!="point": L+=win(0,ev+gh*.30,.70,.95,False,None,tr)
    if beam:
        zb=ev+gh*.665; L+=[("dk",(0,-.46,zb,.17,1.30,.20)),(tr,(0,-.03,zb,.52,.09,.50))]
    if pui:   # wooden lower front with small panes
        L+=[("pui",(0,-.05,GF/2,w+.02,.14,GF,)),("pui2",(0,-.20,GF-.05,w+.16,.44,.16)),("wht",(0,-.24,GF+.06,w+.22,.54,.07)),("pui2",(0,-.14,GF-.28,w+.06,.10,.26))]
        L+=[("pui2",(x,-.15,GF/2-.15,.17,.10,GF-.4)) for x in(-w/2+.09,-.38,w/2-.09,w/2-1.35)]
        x0,x1=-w/2+.30,-.55; cx=(x0+x1)/2; W_=x1-x0; L+=[("leadw",(cx,-.135,1.62,W_,.03,1.5)),("pui2",(cx,-.16,.45,W_,.07,.62))]+[("wht",(cx+W_*(i/4-.5),-.15,1.62,.035,.05,1.5)) for i in range(5)]+[("wht",(cx,-.15,.87+1.5*j/4,W_+.04,.05,.035)) for j in range(5)]
        x0,x1=-.22,w/2-1.50; cx=(x0+x1)/2; W_=x1-x0; L+=[("leadw",(cx,-.135,1.62,W_,.03,1.5)),("pui2",(cx,-.16,.45,W_,.07,.62))]+[("wht",(cx+W_*(i/3-.5),-.15,1.62,.035,.05,1.5)) for i in range(4)]+[("wht",(cx,-.15,.87+1.5*j/4,W_+.04,.05,.035)) for j in range(5)]
        x0,x1=w/2-1.22,w/2-.22; cx=(x0+x1)/2; L+=[("doorU",(cx,-.14,1.17,.96,.06,2.05)),("wht",(cx,-.16,2.26,1.0,.09,.08)),("litw",(cx,-.14,2.48,.90,.04,.34)),("brass",(cx-.34,-.19,1.15,.05,.08,.05))]+[("pui2",(cx+x,-.18,z,.34,.03,h)) for x in(-.22,.22) for z,h in((.62,.75),(1.60,.85))]
    L=[(dict(pui=pc[0],pui2=pc[1]).get(m_n,m_n),b) for m_n,b in L]+([("wht",(s*w/2,-.03,ev+.02,.30,.24,.20)) for s in(-1,1)] if gab!="point" else [])
    if gab=="point": L=[("pile" if m_n=="sandst" else m_n,b) for m_n,b in L]
    return finish_house(name,P,L,d)
def finish_house(name,P,L,d):
    ms=sorted({m for m,_ in L})
    if L: P.append(boxes("pt",[(*b,ms.index(m)) for m,b in L],ms,0))
    me=bake(name,grp(name+"g",P)); me.name=name; uv=me.uv_layers.new(name="RP")
    for p in me.polygons:
        n=p.normal; side=abs(n.x)>.7
        p.use_smooth=False
        for li in p.loop_indices: v=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=((v.y+.13) if side else v.x,v.z)
    me["d"]=d; return me
def shear(co,k,d): return Vector((co.x,co.y-k*co.z*max(0,min(1,1-co.y/d)),co.z))
def leaned(me,k):
    q=me.copy(); d=me["d"]
    for v in q.vertices: v.co=shear(v.co,k,d)
    return q
HM=hous("main",4.5,"brA",EV,GH)
HO=bpy.data.objects.new("HOUSE",HM); C.objects.link(HO); HO.shape_key_add(name="rest"); kk=HO.shape_key_add(name="lean")
for i,v in enumerate(HM.vertices): kk.data[i].co=shear(v.co,.2,HM["d"])
def leankeys(L):
    for t,v in L: kk.value=v/.2; kk.keyframe_insert("value",frame=1+t*FPS)
TIP=[(0,.0),(.06,.006),(.50,.095),(.66,.082),(.86,.086),(1.28,.185),(1.44,.170),(1.60,.174),(2.0,.300),(2.14,.235),(2.28,.262),(2.44,.246),(B[1]-.05,.250),(B[3],K),(B[17],K),(42.10,K),(42.45,.200),(42.62,.182),(42.78,.190),(44,.190)]
leankeys(TIP); HM.shape_keys.animation_data.action
HL=leaned(HM,K); ZB=EV+GH*.665; HY=-1.00-K*ZB   # where the hook hangs
NB=[hous("n1",4.4,"brB",7.2,2.6,"step",((4.2,1.5),(6.2,1.2)),seed=2,beam=True,lit=(1,),pc=("nv","nv2")),hous("n2",5.0,"brC",8.3,2.5,"bell",((4.5,1.6),(7.0,1.3)),seed=3,lit=(3,),beam=False,pc=("brp","brp2")),hous("n3",4.2,"brD",7.6,2.3,"bell",((4.3,1.5),(6.6,1.2)),seed=4,roof="rtil2",pc=("pui","pui2")),hous("n4",4.6,"brN",8.0,2.6,"step",((4.4,1.5),(6.8,1.3)),seed=5,lit=(0,),beam=False,pc=("gyp","gyp2"))]
BACK=boxes("dummy",[(0,0,-50,.1,.1,.1,0)],["dk"],0)
# ---------- street set at the origin ----------
OUTS=[(0,B[1]),(B[3],B[6]),(B[7],B[11]),(B[12],B[15]),(B[17],60)]
def street(X,x0=-34,x1=22,far=True):
    o=box("st",(X+(x0+x1)/2,-3.2,-.05),(x1-x0,6.5,.1),"klin",0); box("st2",(X+(x0+x1)/2,3.5,-.08),(x1-x0,7,.1),"klin",0)
    boxes("qe",[(X+x0+(i+.5)*1.4,-6.25,-.03,1.38,.45,.18,0) for i in range(int((x1-x0)/1.4))],["curb"],.02); box("qw",(X+(x0+x1)/2,-6.3,-1.3),(x1-x0,.3,2.4),"quay",0); box("wa",(X+(x0+x1)/2,-13,-1.25),(x1-x0,13.6,.1),"canal",0)
    boxes("gu",[(X+x0+(i+.5)*.9,-4.35,.005,.88,.20,.03,0) for i in range(int((x1-x0)/.9))],["conc0"],.01)
def tree(seed):
    q=random.Random(seed); o=[cyl("tr",(0,0,1.6),.17,3.2,"bark",.10)]+[cyl("br",(q.uniform(-.2,.2),q.uniform(-.2,.2),3.4),.07,1.5,"bark",.03,rot=(q.uniform(-.6,.6),q.uniform(-.6,.6),0),n=10)for _ in range(4)]
    for i in range(26): a=q.uniform(0,6.28); r=q.uniform(.1,1.35); o.append(ball("fo",(r*math.cos(a),r*math.sin(a),3.9+q.uniform(0,2.3)),q.uniform(.45,.80),q.choice(["foli","foli2"]),seg=14))
    return bake("trm%d"%seed,grp("t",o))
T1,T2=tree(1),tree(2)
def post(): return bake("postm",grp("p",[lathe("po",[(.11,0),(.11,.10),(.085,.14),(.075,.70),(.095,.74),(.095,.80),(.06,.90),(.01,.93)],"car3",n=20)]))
PO=post()
def lampm(): return bake("lampm",grp("l",[lathe("lp",[(.13,0),(.13,.35),(.06,.45),(.045,2.9),(.07,2.95),(.03,3.0)],"fblack",n=16),lathe("lg",[(.10,3.0),(.17,3.38),(.17,3.40)],"litw",n=6),lathe("lc",[(.21,3.40),(.05,3.60),(.02,3.70)],"fblack",n=6)]))
LA=lampm()
def bike(name,m="car1"):
    P=[]
    for y in(-.52,.52): P+=[curve("ty",[(0,y+.33*math.cos(a),.34+.33*math.sin(a)) for a in[i*2*PI/24 for i in range(24)]],.022,"tyre",True)]+[curve("sp",[(0,y+.31*math.cos(a),.34+.31*math.sin(a)),(0,y-.31*math.cos(a),.34-.31*math.sin(a))],.004,"rim") for a in[i*PI/5 for i in range(5)]]
    BB,ST,HD=(0,-.10,.30),(0,-.26,.86),(0,.36,.84)
    for a,b,r in((BB,ST,.018),(BB,HD,.02),(ST,HD,.018),((0,-.52,.34),BB,.014),((0,-.52,.34),(0,-.22,.72),.012),((0,.52,.34),HD,.017),(HD,(0,.33,1.0),.016),((-.27,.24,1.03),(.27,.24,1.03),.014)): P.append(curve("fr",[a,b],r,m))
    P+=[box("sd",(0,-.28,.90),(.17,.27,.07),"tyre",.03),ball("li",(0,.42,.80),.05,"lampf"),box("rk",(0,-.52,.72),(.16,.34,.02),"iron",.004)]; return bake(name,grp("b",P))
BK=[bike("bkA"),bike("bkB","car3"),bike("bkC","tealc" if "tealc" in M else "car4")]
street(0)
for me,x in((NB[0],-4.47),(NB[1],-9.2),(NB[2],-13.85),(NB[3],-18.3),(NB[1],-23.2),(NB[2],-27.9)): inst("nb",me,(x,0,0))
for me,x in((NB[3],11.8),(NB[1],16.6)): inst("nb",me,(x,0,0))
for i,x in enumerate((-20,-13.4,-7.6)): inst("tr",(T1,T2)[i%2],(x,-5.35,0),i*1.3,1.0)
for x in(-16.5,-10.4,-4.6): inst("po",PO,(x,-4.7,0))
for x in(-11.9,): inst("la",LA,(x,-5.2,0))
for i,(x,y,r) in enumerate([(-5.6,-5.2,1.3),(-5.9,-5.5,1.5),(-9.2,-5.3,1.7),(-3.2,-.55,1.45),(-7.5,-.5,1.62)]): inst("bk",BK[i%3],(x,y,0),r,1,0,.10)
inst("step",bake("stpm",grp("s",[box("s1",(0,0,.07),(1.5,.55,.14),"curb",.02)])),(1.53,-.42,0))
# far side of the canal
for i in range(9): inst("fs",NB[(i*3+1)%4],(-32+5.0*i,-21,0),PI)
box("fq",(-8,-20.4,-.6),(70,1.3,1.3),"quay",0); [inst("ft",(T1,T2)[i%2],(-27+6.3*i,-20.2,0),i*2.1,.95) for i in range(7)]
# a canal boat
BOAT=grp("boat",[plate("hu",[[(-2.6,-.75),(1.6,-.80),(2.9,0),(1.6,.80),(-2.6,.75)]],.55,"car1",(0,0,.12),.04),plate("de",[[(-2.5,-.62),(1.5,-.66),(2.6,0),(1.5,.66),(-2.5,.62)]],.06,"oakx",(0,0,.42),.01),box("cb",(-.9,0,.80),(2.0,1.05,.75),"wht",.05),box("cr",(-.9,0,1.20),(2.2,1.2,.07),"car3",.02),boxes("cw",[(-.9+x,0,.88,.45,1.08,.34,0) for x in(-.6,0,.6)],["glass"],.01)]); BOAT.location=(0,-9.0,-1.25)
lk(BOAT,[(0,(-16,-9.2,-1.22)),(B[1],(-12.5,-9.2,-1.22))],"LINEAR"); lk(BOAT,[(B[3],(-15,-9.4,-1.22)),(B[4],(-12.6,-9.4,-1.22)),(B[8],(-9,-9.0,-1.22)),(B[9],(-6,-9.0,-1.22)),(B[17],(-16,-9.2,-1.22)),(END,(-13.5,-9.2,-1.22))],"LINEAR")
closeset(OUTS)
# the hook
def hookobj():
    v=[];f=[]; tube(v,f,crom([(0,0,0),(0,0,-.13),(.075,0,-.20),(.10,0,-.29),(.04,0,-.37),(-.05,0,-.35),(-.085,0,-.27)],7),.024,12,.012); return [mesh_("hk",v,f,"iron"),ball("ho",(0,0,.0),.045,"iron"),cyl("hp",(0,0,.06),.018,.16,"iron")]
HK=grp("HOOK",hookobj(),(0,HY,ZB-.14)); visible(HK,[(B[3],B[6]),(B[7],B[11]),(B[12],B[15])])
w=lambda a,b,A,f=2.4:[(a+i*.1,(0,A*math.exp(-.35*i*.1)*math.sin(f*i*.1+.5),0)) for i in range(int((b-a)/.1))]
rk(HK,[(B[4],(0,0,0))]+w(B[5]-.9,B[6]-.06,.55,4.2)); snd("metal_light",B[5]+.12,.5,pitch=.8); snd("creak",12.5,.6)
# ---------- cat that sits ----------
def sitcat(name,loc,rz=0,s=1.0,m="catm"):
    e=empty(name,loc); hd=grp(name+"h",[ball("h",(0,0,.05),.085,m,(1.08,.95,.92),20),ball("mz",(0,-.066,.028),.036,"rugw",(1.2,.8,.8),12),ball("no",(0,-.097,.040),.010,"mouth",seg=8)]+[lathe("er",[(.034,0),(.019,.034),(.002,.062)],m,(q*.050,.005,.112),n=4,rot=(0,q*.22,0)) for q in(-1,1)]+[ball("ew",(q*.034,-.070,.066),.021,"signw",(1,.6,1.1),12) for q in(-1,1)]+[ball("ep",(q*.034,-.082,.067),.012,"ink",(.8,.6,1.2),10) for q in(-1,1)]+[ball("hs",(x,.0,.118-.1*abs(x)),.014,"cats",(.8,2.4,.8),8) for x in(-.028,0,.028)],(0,-.04,.36))
    v=[];f=[]; tube(v,f,crom([(.06,.13,.05),(.20,.10,.04),(.22,-.06,.04),(.10,-.13,.04)],8),.030,12,.020)
    tl=mesh_("tl",v,f,m); parent([ball("bd",(0,.05,.15),.135,m,(.92,1.0,1.12),24),ball("bu",(0,-.01,.25),.095,m,(.9,.85,1.25),20),ball("ch",(0,-.075,.24),.055,"rugw",(.9,.6,1.3),14),hd,tl]+[cyl("fl",(q*.045,-.07,.09),.026,.18,m,n=14) for q in(-1,1)]+[ball("fp",(q*.045,-.09,.02),.032,"rugw",(1,1.3,.7),12) for q in(-1,1)]+[ball("th",(q*.085,.06,.08),.075,m,(.7,1.2,1),14) for q in(-1,1)]+[ball("sb",(0,.10+.05*i,.27-.05*i),.05,"cats",(1.6,.45,.45),10) for i in(-1,0,1)],e); e.scale=(s,)*3; e.rotation_euler[2]=rz; return e,hd,tl
CA=sitcat("CAT",(5.6,-4.0,0),PI*.72,1.5)   # first picture: looks at the house, then up
rk(CA[1],[(0,(0,0,0)),(.5,(.1,0,0)),(1.4,(-.62,0,0)),(2.1,(-.75,0,.1)),(3.1,(-.35,0,.5)),(3.3,(.15,0,1.1)),(B[1],(.10,0,1.2))]) 
keys(CA[0],"location",[(0,(5.6,-4.0,0)),(3.22,(5.6,-4.0,0)),(3.34,(5.68,-4.05,.30)),(3.5,(5.75,-4.1,0)),(B[1],(5.75,-4.1,0))]); visible(CA[0],[(0,B[1])]); snd("cat",3.36,.5)
# flower pot falls from the sill
def flowerpot(n):
    o=[lathe("pt",[(.10,0),(.14,.20),(.155,.20),(.155,.25),(.13,.25),(.12,.20)],"pot",n=24)]+[ball("fl",(.10*math.cos(i*1.3),.10*math.sin(i*1.3),.34+.05*(i%3)),.055,"petal" if i%2 else "foli2",seg=10) for i in range(9)]; return grp(n,o)
def onfront(x,y,z,k): return (x,y-k*z,z)
PT=flowerpot("POT"); z0=3.52; kat=lambda t:next(a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]) for a,b in zip(TIP,TIP[1:]) if a[0]<=t<=b[0])
Z1=5.86; PX=1.25
L=[(t,onfront(PX,-.20,Z1,kat(t))) for t in[i/12 for i in range(int(2.06*12)+1)]]; p0=L[-1][1]; t0=L[-1][0]; tf=math.sqrt(2*Z1/9.81)*.92
L+=[(t0+tf*u,(p0[0]+.5*u,p0[1]-.95*u,Z1*(1-u*u))) for u in[i/10 for i in range(1,11)]]; TH=t0+tf; lk(PT,L,"LINEAR"); rk(PT,[(0,(0,0,0)),(t0,(0,0,0)),(TH,(2.6,.8,0))],"LINEAR"); visible(PT,[(0,TH)]); HX,HYP=PX+.5,p0[1]-.95
qq=random.Random(5)
for i in range(16):
    o=ball("sh",(0,0,0),qq.uniform(.03,.08),("pot","pot","soil","petal","foli2")[i%5],(1,.6,.7),8); a=qq.uniform(0,6.28); v_=qq.uniform(.4,1.5); vz=qq.uniform(1.2,2.8); tt=2*vz/9.81
    lk(o,[(TH+tt*u,(HX+v_*tt*u*math.cos(a),HYP+v_*tt*u*math.sin(a),.03+vz*tt*u-4.905*(tt*u)**2)) for u in[j/5 for j in range(6)]],"LINEAR"); visible(o,[(TH,B[1])])
snd("china",TH,1.0); snd("creak",.12,1.3,pitch=.6); snd("creak",.92,1.3,pitch=.55); snd("wood_crack",1.64,.9,pitch=.6); snd("wood_heavy",2.02,1.5,pitch=.45); snd("thud",2.04,1.2,pitch=.5)
# ---------- 2: cut through the ground ----------
inst("hs",HL,(SX,0,0)); inst("nb",NB[0],(SX-4.47,0,0)); inst("nb",NB[1],(SX-9.2,0,0)); inst("nb",NB[2],(SX-13.9,0,0))
XF=SX+2.25
def slab(y0,y1,z0,z1,m,dx=0): return box("sl",(XF-10+dx,(y0+y1)/2,(z0+z1)/2),(20,y1-y0,z1-z0),m,0)
slab(-6.1,14,-.12,0,"klin"); slab(-6.0,14,-3.4,-.12,"peat"); slab(-30,14,-9,-3.4,"sandb",.01); slab(-30,-6.3,-2.9,-1.25,"canalC"); slab(-30,-6.3,-3.4,-2.9,"peat"); slab(-6.35,-5.95,-3.0,.05,"curb",.05)
inst("tr",T1,(SX-3.2,-5.3,0),1); inst("la",LA,(SX+1.4,-5.2,0)); [inst("po",PO,(SX+1.7-3.4*i,-4.6,0)) for i in range(3)]
q=random.Random(8)
for i in range(46):
    z=q.uniform(-7,-.4); o=ball("st",(XF+.0,q.uniform(-5.6,9),z),q.uniform(.05,.16),"peb%d"%(i%3),(.4,1.2,.8),10)
for i in range(7):
    y=.35+1.02*i; p=cyl("pi",(0,0,-2.15),.155,4.3,"pile",.11,n=20); e=grp("PILE%d"%i,[p],(XF+.14,y,-.42)); t=B[1]+.02+.11*i; sk(e,[(t,(1,1,.03)),(t+.16,(1,1,1))]); snd("wood_heavy",t+.15,.8,pitch=.7+.04*i)
box("sill",(XF+.14,3.4,-.28),(.42,7.1,.30),"pile",.03)
DK=grp("DUCK",[ball("db",(0,0,.06),.20,"wht",(.75,1.25,.62),18),ball("dh",(0,.20,.30),.095,"grn",seg=16),cyl("dn",(0,.17,.19),.05,.16,"grn",n=14),box("dbk",(0,.32,.28),(.07,.13,.035),"hydy",.012),ball("dt",(0,-.24,.12),.07,"wht",(.8,1.4,.7),10)],(XF+.25,-8.2,-1.25)); lk(DK,[(B[1]+.25*i,(XF+.25,-8.6+.17*i,-1.25+.035*(-1)**i)) for i in range(7)]); DK.scale=(1.5,)*3
FI=grp("FISH",[ball("fb",(0,0,0),.16,"hydy",(.45,1.5,.75),14),mesh_("ft",[(0,-.20,0),(0,-.38,.12),(0,-.38,-.12)],[(0,1,2)],"hydy")],(XF+.2,-9,-2.2)); lk(FI,[(B[1],(XF+.2,-9.6,-2.3)),(B[2]-.06,(XF+.2,-7.6,-2.1))],"LINEAR")
closeset(sp(1)); snd("duck",4.15,.45)
# ---------- 3: masons ----------
KB=.17; street(BX,-20,12); box("gr",(BX,3,-.02),(40,9,.1),"grd",0)
for me,x in((NB[0],-7.6),(NB[2],-12.2),(NB[1],-17)): inst("nb",leaned(me,.09),(BX+x,0,0))
inst("tr",T2,(BX-5.3,-5.3,0),2)
NR=15; RH=.27
for i in range(NR):
    L=[]; y=-KB*RH*(i+.5); x=-1.9-(.0 if i%2 else .19)
    while x<1.9-.01: a=max(x,-1.9); b=min(x+.38,1.9); x+=.38; (b-a>.04) and L.append(((a+b)/2,y,0,b-a-.014,.42,RH-.014,R.randrange(3)))
    o=boxes("row",L,["bk1","bk2","bk3"],.012); zf=RH*(i+.5); o.location=(BX,0,zf)
    if i>4: t=B[2]+.05+.245*(i-5); lk(o,[(t-.09,(BX,0,8.2)),(t+.17,(BX,0,zf-.01)),(t+.21,(BX,0,zf))],"LINEAR"); visible(o,[(max(B[2],t-.09),B[3])]); snd("stone",t+.17,.75,pitch=.75+.03*(i%4))
# scaffold behind the wall with a mason, one in front
boxes("sc",[(BX+x,y,1.9,.09,.09,3.8,0) for x in(-2.2,2.25) for y in(.75,1.9)]+[(BX,y,1.30,4.7,.07,.09,0) for y in(.75,1.9)]+[(BX,1.32,1.38,4.9,1.3,.06,0)],["pile"],.01)
m1=guy("MA1","linenw","brwn","hair2",hat="cap"); put(m1,BX+.5,1.12,PI-.1,1.41); arm(m1,"R",[(B[2]+.3*i,(.24,.36,1.20 if i%2 else 1.42)) for i in range(11)]); arm(m1,"L",[(B[2],(-.25,.40,1.15)),(B[3]-.06,(-.25,.42,1.25))]); look(m1,[(B[2]+.6*i,-.25+.15*(i%2),.1) for i in range(6)])
parent([box("tw",(0,.12,-.30),(.09,.22,.012),"rim",.003),cyl("th",(0,.01,-.29),.016,.10,"oak",rot=(PI/2,0,0),n=10)],m1["elR"])
m2=guy("MA2","brwn2","fblack","hair",hat="cap"); put(m2,BX+2.15,-2.5,.42); arm(m2,"R",[(B[2],(.3,.3,1.0)),(5.9,(.25,.35,1.25)),(6.6,(.22,.38,1.95)),(7.3,(.22,.40,1.85)),(B[3]-.06,(.22,.38,1.98))]); look(m2,[(B[2],.15,0),(6.4,.5,.1),(7.2,.35,.1),(B[3]-.06,.5,.05)]); parent([lathe("apr",[(.235,.50),(.232,1.0),(.20,1.05)],"linenw",sy=.80)],m2["root"])
# plumb line at the end of the wall: straight down, the wall goes its own way
ZT=RH*NR; YT=-KB*ZT-.25; PL=grp("PL",[curve("pl",[(0,0,0),(0,0,-ZT+.42)],.010,"wht"),lathe("bo",[(.003,-ZT+.16),(.055,-ZT+.30),(.055,-ZT+.38),(.012,-ZT+.44)],"gold2",n=20)],(BX+2.02,YT,ZT+.02)); box("pa",(BX+1.95,YT+.30,ZT+.05),(.07,.85,.07),"pile",.01); S.objects["pa"].name="PARM"; visible(S.objects["PARM"],[(6.95,B[3])]); lk(S.objects["PARM"],[(6.95,(BX+1.95,YT+.30,ZT+4.6)),(7.62,(BX+1.95,YT+.30,ZT+.05))]); sk(PL,[(7.64,(1,1,.02)),(7.86,(1,1,1))],"QUAD"); rk(PL,[(7.64,(.0,0,0)),(7.86,(.08,0,0)),(8.02,(-.05,0,0)),(8.13,(.02,0,0))]); visible(PL,[(7.64,B[3])]); snd("wood_light",7.62,.8); snd("metal_light",7.87,.5,pitch=.7)
boxes("pal",[(BX+3.0+.24*(i%4),-3.9+.42*(i//4%2),.07+.13*(i//8),.22,.40,.12,0) for i in range(24)],["bk1"],.01)
closeset(sp(2))
# ---------- 4: tourist bends like the house ----------
def tourist(n): 
    g=guy(n,"oran","jeanb","hair",hat="beanie"); parent([box("bp",(0,-.22,1.18),(.30,.18,.42),"blu",.06,4),box("bs",(0,-.33,1.10),(.22,.06,.2),"teal2",.03)]+[curve("st",[(s*.12,-.14,1.42),(s*.125,.02,1.44),(s*.12,.135,1.33),(s*.12,.145,1.12),(s*.14,.0,1.0)],.016,"blu") for s in(-1,1)],g["root"]); return g
T=tourist("TOU"); put(T,1.6,-2.15,-PI/2+.25); r=T["root"]
# tilt to -y (left in the picture): axis is his own y, he looks to +x
rk(r,[(B[3],(0,0,-PI/2+.15)),(8.6,(0,0,-PI/2+.15)),(9.35,(0,.42,-PI/2+.15)),(9.5,(0,.38,-PI/2+.15)),(10.0,(0,.40,-PI/2+.15)),(B[4]-.06,(0,.43,-PI/2+.15))]); rk(T["head"],[(B[3],(.25,0,.9)),(8.55,(.45,0,1.1)),(8.9,(.1,0,.2)),(9.4,(0,.25,0)),(9.9,(.05,.10,0)),(B[4]-.06,(.0,.3,0))])
limb(T,"shR",[(B[3],(0,-.1,0)),(8.7,(0,-.15,0)),(9.35,(0,-1.15,0)),(B[4]-.06,(0,-1.25,0))]); limb(T,"shL",[(B[3],(0,.1,0)),(8.7,(0,.12,0)),(9.35,(0,.35,0)),(B[4]-.06,(0,.45,0))]); limb(T,"hipR",[(8.7,(0,0,0)),(9.35,(0,-.45,0)),(B[4]-.06,(0,-.5,0))]); visible(r,sp(3)); snd("step_stone",9.3,.5); snd("cloth",8.9,.5)
# ---------- couch ----------
def couch(n):
    P=[box("se",(0,0,.28),(1.9,.86,.24),"sofa",.05,4),box("ba",(0,.34,.58),(1.9,.22,.62),"sofa",.08,5)]+[box("ar",(s*.90,-.02,.44),(.20,.88,.48),"sofa",.08,5) for s in(-1,1)]+[box("cu",(s*.40,-.08,.46),(.78,.66,.17),"sofa2",.06,5) for s in(-1,1)]+[box("cb",(s*.40,.20,.70),(.76,.17,.42),"sofa2",.07,5) for s in(-1,1)]+[cyl("le",(x,y,.08),.035,.16,"oak",.024,n=14) for x in(-.82,.82) for y in(-.34,.34)]
    return grp(n,P)
def slings(top=1.55): return [curve("sl",[(0,0,top),(s*.62,-.46,.60),(s*.62,-.46,.15),(s*.62,0,.13),(s*.62,.47,.15),(s*.62,.47,.86),(0,0,top)],.018,"rop") for s in(-1,1)]
# 7, 8, 9: couch on the rope, top of the sling = TOPZ over the couch's floor
CO=couch("COU"); parent(slings(),CO); CO.scale=(1,1,1); TOP=1.55; HZ=ZB-.50
RV=curve("rv",[(0,0,0),(0,0,-1)],.018,"rop"); RV.location=(0,HY,HZ)
ups=[(B[7],2.0),(B[8]-.06,4.25)],[(B[8],3.05),(18.25,3.25),(18.42,2.72),(18.55,2.84),(18.66,2.78),(B[9]-.06,2.95)],[(B[9],3.9),(B[10]-.06,6.45)]
def swing(a,b,A,f=3.0,seed=0): return [(a+i/12,(A*.35*math.sin(f*.8*i/12+seed),A*.5*math.sin(f*i/12+1+seed),A*2.2*math.sin(f*.55*i/12+seed))) for i in range(int((b-a)*12))]
for U,Aa in zip(ups,(.07,.10,.05)):
    lk(CO,[(t,(0,HY,z)) for t,z in U]); sk(RV,[(t,(1,1,max(.05,HZ-z-TOP))) for t,z in U]); rk(CO,swing(U[0][0],U[-1][0],Aa))
visible(CO,sp(7,9)); visible(RV,sp(7,9))
MP=(1.35,-3.75); hp=(MP[0]-.03,MP[1]+.33,1.45)
RP_=curve("rp",[(0,HY,HZ+.05),hp,(MP[0]+.12,MP[1]+.20,.9),(MP[0]+.35,MP[1]-.1,.03),(MP[0]+.75,MP[1]-.35,.03),(MP[0]+.45,MP[1]-.6,.03),(MP[0]+.1,MP[1]-.35,.03)],.018,"rop"); visible(RP_,sp(7)+sp(9)); h8=(MP[0]+.33*math.sin(1.72)+.27*math.cos(1.72)*-1,MP[1]+.33*math.cos(1.72)+.27*math.sin(1.72)); RP8=curve("rp8",[(0,HY,HZ+.05),(*h8,1.34),(*h8,1.0),(MP[0]+.45,MP[1]-.05,.03),(MP[0]+.2,MP[1]-.5,.03)],.018,"rop"); visible(RP8,sp(8))
P=guy("PULL","teal2","jeanb","hair2",smile=False); ang=math.atan2(HY-MP[1],0-MP[0])-PI/2; put(P,*MP,0.0)
def pullkeys(a,b,dt=.5):
    L=[];M_=[]; n=int((b-a)/dt)+1
    for i in range(n+1):
        t=min(b,a+dt*i); u=i%2; L.append((t,(.03,.36,1.62 if u else 1.30))); M_.append((t,(-.05,.36,1.28 if u else 1.58)))
    arm(P,"R",L); arm(P,"L",M_)
pullkeys(B[7],B[8]-.06); 
for i in range(4): snd("creak",B[7]+.1+.5*i,.55,pitch=.9+.05*(i%2))
arm(P,"L",[(B[8],(-.27,.33,1.34)),(18.25,(-.27,.33,1.30)),(18.42,(-.27,.33,1.48)),(B[9]-.06,(-.27,.33,1.38))]); arm(P,"R",[(B[8],(-.22,.33,1.12)),(18.25,(-.22,.33,1.08)),(18.42,(-.22,.33,1.26)),(B[9]-.06,(-.22,.33,1.16))]); pullkeys(B[9],B[10]-.06)
look(P,[(B[7],.45,.25),(B[8]-.06,.60,.3),(B[8],.22,.20),(18.25,.20,.20),(18.42,.0,.0),(18.7,.28,.22),(B[9]-.06,.24,.15)])
CK=[ball("ck",(q*.066,.070,.050),.040,"cheek",(1,.9,.9),16) for q in(-1,1)]; parent(CK,P["head"]); [sk(o,[(B[7],.01),(B[8],.55),(18.1,1.0),(18.45,1.35),(B[9]-.06,1.25)]) for o in CK]
SW=ball("sw",(.085,.085,.16),.016,"drop",(1,1,1.5),10); SW.parent=P["head"]; lk(SW,[(18.5,(.080,.092,.165)),(19.7,(.102,.072,.03))]); visible(P["root"],sp(7,9)); visible(SW,[(18.5,B[9])])
rk(P["root"],[(B[7],(0,0,ang)),(B[8]-.06,(0,0,ang)),(B[8],(.0,0,-1.72)),(18.25,(.0,0,-1.72)),(18.42,(-.10,0,-1.72)),(18.75,(.02,0,-1.72)),(B[9]-.06,(0,0,-1.72)),(B[9],(0,0,ang))]); snd("creak",17.6,.7,pitch=.7); snd("wood_heavy",18.42,.9,pitch=.8); snd("breath",18.75,.9); [snd("creak",B[9]+.2+.8*i,.5,pitch=.85) for i in range(3)]
# a pigeon on a sill is not touched
PG=grp("PIG",[ball("pb",(0,0,.10),.10,"hE" if 0 else "cap",(.75,1.35,.85),16),ball("ph",(0,-.12,.22),.052,"leadb",seg=14),box("pbk",(0,-.18,.215),(.022,.05,.018),"hydy",.004),ball("pt",(0,.15,.09),.05,"leadb",(.7,2,.35),10)],onfront(.55,-.21,5.86,K),-.5); visible(PG,sp(9)); keys(PG,"rotation_euler",[(B[9],(0,0,-.5)),(20.7,(0,0,.3)),(21.3,(0,0,-.1)),(22.0,(0,0,.9)),(B[10]-.06,(0,0,.7))]); PG.scale=(1.5,)*3
# ---------- 6: the stairs ----------
X=TX; HW=.47
for s in(-1,1): box("wl",(X+s*(HW+.1),1.5,3),(.2,8,8),"plas",0); curve("rail",[(X+s*(HW-.03),-1.2,.05),(X+s*(HW-.03),4.3,5.55)],.035,"oak")
ST_=[(X,.25*i+.0,.20*i+.02,2*HW,.30,.05,1) for i in range(16)]+[(X,.25*i+.13,.20*i-.08,2*HW,.03,.20,0) for i in range(16)]; ST_=[(a,b*1.0,c*1.25,d,e,f,g) for a,b,c,d,e,f,g in ST_]+[(X,2.0,-.1,.01,.01,.01,0)]; boxes("sta",ST_,["wht","oakx"],.006)
box("fl",(X,-1.0,-.12),(2*HW,7.0,.1),"oak",0); box("bw",(X,4.4,4),(2*HW,.1,8),"plas",0); box("win",(X,4.33,5.6),(.6,.04,.9),"litw",.0)
C6=couch("CO6"); C6.scale=(.98,)*3
k6=lambda t,z=0,a=0,r=0:(t,(X+r,1.50+z*.8,1.62+z),(1.02+a,.10,PI/2+a*.6)); K6=[k6(B[6]),k6(13.8,.12,.03,.01),k6(13.9,.05,-.06,-.02),k6(14.25,.05,-.04,-.02),k6(14.42,.16,.06,.02),k6(14.52,.08,-.05,.0),k6(14.85,.08,-.04,0),k6(15.02,.18,.08,-.02),k6(15.14,.09,-.03,.01),k6(15.27,.08,-.04,.01)]
E6=empty("E6"); C6.parent=E6; C6.rotation_euler=(0,0,PI/2); C6.location=(0,0,-.4)
lk(E6,[(t,p) for t,p,a in K6]); rk(E6,[(t,(a[0]-.28,a[1]*.3+ (a[0]-1.02),0)) for t,p,a in K6]); [snd("thud",t,.9,pitch=.8) for t in(13.88,14.50,15.12)]; [snd("wood",t+.03,.6) for t in(13.88,14.50)]
g6=guy("S6","teal2","jeanb","hair2",smile=False); put(g6,X+.02,-.05,0,.24); [arm(g6,k,[(B[6],(s*.20,.42,1.52)),(13.8,(s*.20,.50,1.66)),(13.9,(s*.20,.42,1.55)),(14.25,(s*.20,.40,1.52)),(14.42,(s*.20,.50,1.68)),(14.52,(s*.20,.42,1.55)),(14.85,(s*.20,.40,1.52)),(15.02,(s*.20,.50,1.70)),(15.27,(s*.20,.42,1.55))]) for k,s in(("L",-1),("R",1))]
limb(g6,"hipL",[(B[6],(.75,0,0))]); limb(g6,"knL",[(B[6],(-.75,0,0))]); rk(g6["root"],[(B[6],(-.10,0,0)),(13.8,(-.24,0,0)),(13.9,(-.10,0,0)),(14.25,(-.10,0,0)),(14.42,(-.26,0,0)),(14.52,(-.10,0,0)),(14.85,(-.1,0,0)),(15.02,(-.27,0,0)),(15.27,(-.12,0,0))])
g7=guy("S7","yelw","jeanb","hair",smile=False); put(g7,X,2.95,PI,2.95); look(g7,[(B[6],-.35,0),(14.5,-.15,.3),(15.27,-.4,-.2)]); [arm(g7,k,[(B[6],(s*.25,.45,1.0)),(15.27,(s*.25,.42,1.05))]) for k,s in(("L",-1),("R",1))]
area("a6",(X,-2.2,3.6),(X,2,2),(1.0,1.0),55,(1,.90,.76)); area("a7",(X,2.6,5.6),(X,1.4,2),(.8,.8),40,(1,.92,.80))
closeset(sp(6))
# ---------- 10: guide and group ----------
G=guy("GUI","purp","fblack","hair2"); put(G,-.15,-2.35,PI); visible(G["root"],sp(10)); arm(G,"R",[(B[10],(.45,.10,1.9)),(23.2,(.40,-.02,1.93)),(B[11]-.06,(.44,.02,1.9))])
fl=grp("FLG",[cyl("fp",(0,0,.35),.012,.95,"rim",n=10),box("ff",(.17,0,.72),(.34,.015,.22),"yelw",.004)],(0,.01,-.28)); fl.parent=G["elR"]; fl.rotation_euler=(-.3,0,0); rk(fl,[(B[10]+.3*i,(-.3,.16*(-1)**i,0)) for i in range(8)]); arm(G,"L",[(B[10],(-.30,.35,1.15)),(23.1,(-.35,.32,1.35)),(23.5,(-.30,.36,1.12)),(23.9,(-.36,.32,1.35)),(24.4,(-.30,.36,1.15)),(B[11]-.06,(-.33,.34,1.3))]); look(G,[(B[10],0,0),(23.3,.10,.2),(23.8,-.1,0),(24.3,.1,-.2),(B[11]-.06,0,0)])
GR=[]
for i,(x,y,j,h,hat) in enumerate([(-1.55,-4.1,"blu","hair",None),(-.88,-4.6,"yelw","hair2",None),(.66,-4.5,"oran","hair","beanie"),(1.38,-4.1,"grn","hair2","cap")]):
    g=guy("GR%d"%i,j,"jeanb" if i%2 else "beige",h,hat=hat); put(g,x,y,-.12*x); visible(g["root"],sp(10)); GR.append(g); d=.04*i
    rk(g["head"],[(B[10],(.42,0,0))]+[(23.30+.22*q_+d,(.42 if q_%2 else -.10,0,0)) for q_ in range(7)]+[(B[11]-.06,(.3,0,0))])
# ---------- 11 + 15: the old wooden house ----------
def oldh(name,w,m,ev,gh,roof="rtile"): return hous(name,w,m,ev,gh,"point",((3.55,1.05),(5.45,.95)),(-1.05,0,1.05),False,False,"pile",roof,None,(),6.5,.62,"pile")
def oldfront(w,ev,gh):
    """beams, door, small windows of the wooden front"""
    L=[("pile",(x,-.03,ev/2,.16,.14,ev,)) for x in(-w/2+.08,w/2-.08)]+[("pile",(0,-.06,z,w+.06,.20,.18)) for z in(2.55,4.55,ev)]
    L+=[("dk",(.95,-.0,1.05,.92,.05,2.05)),("pile",(.95,-.05,2.14,1.15,.14,.14)),("pile",(.42,-.05,1.05,.13,.14,2.1)),("pile",(1.48,-.05,1.05,.13,.14,2.1))]
    cx=-.75; L+=[("leadw",(cx,-.01,1.45,1.45,.04,1.0))]+[("pile",(cx+.725*s,-.04,1.45,.09,.12,1.15)) for s in(-1,0,1)]+[("pile",(cx,-.04,1.45+s*.53,1.55,.12,.09)) for s in(-1,1)]+[("pile",(cx,-.02,1.45,1.45,.05,.03)),("pile",(cx-.36,-.02,1.45,.03,.05,1.0)),("pile",(cx+.36,-.02,1.45,.03,.05,1.0))]
    return L
def old(name,w,m,ev,gh,roof):
    a=oldh(name,w,m,ev,gh,roof); o=bpy.data.objects.new("tmp",a); C.objects.link(o); L=oldfront(w,ev,gh); al=math.atan2(gh,w/2); l=math.hypot(w/2,gh)+.15
    P=[o]+[box("bg",(s*(w/4+.03),-.10,ev+gh/2+.06),(l,.12,.24),"pile",0,rot=(0,s*al,0)) for s in(-1,1)]
    for mm in list(a.materials): pass
    return finish_house(name+"x",P,L,6.5)
KO=.13; OLD=old("old",4.2,"boards",6.6,2.9,"rtil2"); OLL=leaned(OLD,KO); OL2=leaned(old("old2",3.9,"boards2",6.0,2.8,"rtile"),.10)
OH=inst("oh",OLL,(WX,0,0)); inst("oh2",OL2,(WX-4.15,0,0)); inst("oh3",OLL,(WX-8.4,0,0)); inst("oh4",OL2,(WX-12.6,0,0)); inst("oh5",OL2,(WX+9,0,0)); inst("oh6",OLL,(WX-16.9,0,0))
box("gr2",(WX-8,-2,-.05),(60,20,.1),"grd",0); boxes("plk",[(WX-9+.34*i,-3.0+R.uniform(-.05,.05),.01,.31,1.9,.05,i%2) for i in range(48)],["pile","oak"],.01)
[inst("tr",T1,(WX-11-9*i,-6.3,0),i,1.0) for i in range(2)]; lathe("brl",[(.24,0),(.31,.25),(.32,.45),(.31,.65),(.24,.90)],"oak",(WX-2.2+.25,-.85,0),n=28); lathe("brl2",[(.24,0),(.31,.25),(.32,.45),(.31,.65),(.24,.90)],"oak",(WX-2.75+.1,-1.1,0),n=28); boxes("hoop",[],["iron"],0) if 0 else None
closeset(sp(11)+sp(15))
CR=guy("CAR","linenw","brwn","hair2",hat="cap",smile=False); walk(CR,B[11],27.6,(WX+2.9,-3.4),(WX+.95,.9),arms=False,step="step_gravel",vol=.5); visible(CR["root"],[(B[11],27.75)]); ball("SK",(0,-.10,1.66),.27,"sack",(1.25,.85,.72),20); SK=S.objects["SK"]; SK.parent=CR["root"]; SK.location=(.10,-.20,1.52); SK2=ball("SKt",(.36,-.20,1.60),.08,"sack",(1,.8,1),12); SK2.parent=CR["root"]; visible(CR["root"],[(B[11],27.75)])
arm(CR,"R",[(B[11],(.22,-.0,1.66))]); arm(CR,"L",[(B[11],(-.20,-.0,1.66))]); rk(CR["head"],[(B[11],(-.18,0,0)),(27.5,(-.18,0,0))])
W2=guy("WOM","brwn","brwn","hair2",long=True); parent([lathe("cap",[(.118,.06),(.126,.10),(.124,.17),(.10,.225),(.02,.245)],"wht",sy=1.0)],W2["head"]); W2["head"].children[-1].location=(0,-.03,0); put(W2,WX-1.0,-1.9,-.5); visible(W2["root"],sp(11)); look(W2,[(B[11],0,-.5),(26.0,.1,-.3),(26.9,.55,.2),(B[12]-.06,.6,.2)]); arm(W2,"R",[(B[11],(.25,.25,1.0)),(26.4,(.25,.25,1.0)),(27.0,(.12,.20,1.50)),(B[12]-.06,(.12,.20,1.52))])
# ---------- 12: the drop on the nose ----------
C2=sitcat("CAT2",(.35,-3.1,0),.35,1.25); visible(C2[0],sp(12)); tn=28.83
rk(C2[1],[(B[12],(.05,0,0)),(28.55,(-.35,0,0)),(tn,(-.38,0,0)),(tn+.10,(.12,0,0)),(tn+.22,(.05,.30,.1)),(tn+.34,(.05,-.30,-.1)),(tn+.46,(0,.2,0)),(tn+.62,(-.1,0,0)),(29.5,(-.30,0,.35)),(B[13]-.06,(-.32,0,.4))]); rk(C2[2],[(B[12]+.3*i,(0,0,.14*(-1)**i)) for i in range(6)])
def drop(x,y,z,t,r=.03,spot=True,sp_=None,h=2.6,sz=1):
    o=ball("dr",(0,0,0),r,"drop",(1,1,1.9),12); lk(o,[(t-.34,(x,y,z+h)),(t,(x,y,z))],"LINEAR"); visible(o,[(t-.34,t)])
    for i in range(5):
        a=i*1.256+t; p=ball("dp",(0,0,0),r*.35,"drop",seg=8); lk(p,[(t+u*.26,(x+.20*sz*u*math.cos(a),y+.20*sz*u*math.sin(a),z+.22*sz*math.sin(PI*u))) for u in(0,.25,.5,.75,1)],"LINEAR"); visible(p,[(t,t+.26)])
    if spot: w_=cyl("ws",(x,y,.003),r*2.4,.004,"wet",n=18,bev=0); sk(w_,[(t,(.1,.1,1)),(t+.08,(1,1,1))]); visible(w_,[(t,sp_ or B[13])])
nx=(.41,-3.27,.545); drop(*nx,tn,.026,False,sz=.45); snd("drip",tn,1.4)
for i in range(16): t=29.0+.055*i; drop(R.choice((-1,1))*R.uniform(.32,1.0)+.35,R.uniform(-3.95,-2.3) if i%3 else -3.75,.01,t,.018); i%3==0 and snd("drip",t,.45,pitch=.8+.05*i)
# ---------- 13, 14, 17: rain ----------
YD=-K*(EV+GH)-.30
def rainx(name,x0,x1,y0,y1,n,spans,**k):
    o=rain(name,y0,y1,-x1,-x0,n,spans,**k); o.rotation_euler[2]=PI/2; return o
def rainset(i,cx0,cx1,y0,n,h=12.,top=None): (rain if i==17 else rainx)("RA%d"%i,cx0,cx1,y0,YD-.08,n,sp(i),h=h,seed=i,w=.0045,l=.26)
rainset(13,-9,3.5,-6.0,900); rainset(14,-9,2.9,-6.0,800); rainset(17,-14,5.5,-8.5,1700)
# the drops that fall from the gable and the cornice: a thin curtain in front of the wall
def curtain(i,spans,x0=-2.25,x1=2.25): 
    for j,(h,y) in enumerate(((EV+.1,-K*EV-.30),)): (rain if i==17 else rainx)("CU%d%d"%(i,j),x0,x1,y-.05,y+.05,58,spans,h=h-4.2,seed=40+i,w=.014,l=.26,m="drop")
for i in(13,14,17): curtain(i,sp(i))
rainx("CU2",-2.25,2.25,-K*EV-.36,-K*EV-.26,80,sp(14),h=EV-4.1,seed=91,w=.017,l=.24,m="drop")
for i in(13,14,17): jet("SPL%d"%i,(0,-K*EV-.30,.02),(0,0,1.15),.5,260,.014,B[i]-1,B[i+1]+1,sp(i),life=.34,r0=.03,floor=.0,stretch=1.2,seed=i) if 0 else None
q=random.Random(77)
for i in(13,14,17):
    a,b=sp(i)[0]; b=min(b,END); t=a-.1
    while t<b-.05:
        for c in range(3 if i!=17 else 2):
            x=q.uniform(-2.2,2.2); y=-K*EV-.30+q.uniform(-.04,.04)
            if q.random()<.35: x,y=q.uniform(-3,2.8),q.uniform(-4.5,YD-.2)
            n=5; 
            for j in range(n):
                an=j*1.256+t; p=ball("sp",(0,0,0),.011,"drop",seg=6); T0=max(a,t); lk(p,[(t+u*.24,(x+.16*u*math.cos(an),y+.16*u*math.sin(an),.01+.20*math.sin(PI*u))) for u in(0,.3,.6,1)],"LINEAR"); visible(p,[(T0,min(b,t+.24))])
        t+=.085
WP=box("wetp",(-6,(-6.0+YD)/2,.002),(56,6.0+YD,.008),"klinw",0); visible(WP,sp(13,14)+sp(17))
T3=tourist("TO3"); walk(T3,B[13],30.95,(1.9,-4.9),(.55,-.62),stop=True,step="step_stone",vol=.7); stand(T3,31.0,.55,-.62,-PI/2-.5); rk(T3["root"],[(30.95,(0,0,T3["root"].rotation_euler[2]+.0)),(31.25,(0,0,-PI/2-.45)),(B[14],(0,0,-PI/2-.45))]); visible(T3["root"],sp(13,14))
limb(T3,"shL",[(B[13],(-.2,.1,0)),(30.9,(0,.1,0)),(31.3,(0,.1,0))]); 
arm(T3,"R",[(31.0,(.25,.1,.9)),(31.5,(.30,.42,1.30)),(B[14]-.06,(.30,.46,1.32)),(B[14],(.30,.46,1.32)),(B[15],(.30,.44,1.30))]); rk(T3["head"],[(B[13],(-.15,0,0)),(30.9,(0,0,0)),(31.4,(.55,0,.3)),(B[14],(.4,0,.2)),(33.4,(.3,0,.2)),(34.0,(-.1,0,.5)),(B[15]-.06,(0,0,0))])
# ---------- 15: the rule ----------
ZG=8.3; YG=-KO*ZG-.28; PR=grp("PR",[curve("pl",[(0,0,0),(0,0,-ZG+.50)],.011,"wht"),lathe("bo",[(.003,-ZG+.10),(.085,-ZG+.32),(.085,-ZG+.42),(.02,-ZG+.52)],"gold2",n=24)],(WX+.35,YG,ZG)); sk(PR,[(B[15],(1,1,.55)),(36.2,(1,1,1))],"QUAD"); rk(PR,[(B[15],(.05,0,0)),(36.2,(-.035,0,0)),(36.6,(.02,0,0)),(37.0,(-.010,0,0)),(37.4,(0,0,0)),(38.5,(0,0,0))]); visible(PR,sp(15)); snd("metal_light",36.2,.5,pitch=.6)
box("prm",(WX+.35,YG+.25,ZG+.03),(.08,.9,.08),"pile",.01); visible(S.objects["prm"],sp(15))
OF=guy("OFF","fblack","fblack","hair2",smile=False,hat="flat",long=True); parent([lathe("rf",[(.07,1.455),(.18,1.47),(.19,1.50),(.08,1.535)],"wht",sy=.92)]+[lathe("ch",[(.150,1.34),(.16,1.33),(.150,1.32)],"gold2",sy=.9)],OF["root"]); put(OF,WX+1.25,-.75,PI/2+.15); visible(OF["root"],sp(15))
RL=grp("RUL",[box("rl",(0,0,0),(.05,1.55,.10),"slat",.006),boxes("tk",[(.027,-.72+.12*i,.02 if i%3 else .0,.006,.014,.05 if i%3 else .095,0) for i in range(13)],["dk"],0)],(WX+.48,-.60,1.05)); visible(RL,sp(15))
RL.location=(0,0,0); YR=-.055-KO*.95-.70; lk(RL,[(B[15],(WX+.95,YR,1.0)),(36.5,(WX+.95,YR,1.02)),(37.0,(WX+.45,YR,.95)),(B[16]-.06,(WX+.45,YR,.95))]); rk(RL,[(B[15],(-.5,0,0)),(36.5,(-.4,0,0)),(37.0,(0,0,0)),(38.5,(0,0,0))]); snd("wood_light",37.0,.9)
OF["root"].location=(WX+1.32,YR,0); rk(OF["root"],[(B[15],(0,0,PI/2)),(36.9,(-.10,0,PI/2)),(B[16]-.06,(-.08,0,PI/2))])
arm(OF,"R",[(B[15],(.12,.42,1.15)),(36.5,(.14,.42,1.15)),(37.0,(.16,.46,.98)),(38.5,(.16,.46,.98))]); arm(OF,"L",[(B[15],(-.16,.42,1.05)),(36.5,(-.14,.42,1.05)),(37.0,(-.16,.46,.98)),(37.5,(-.16,.46,.98)),(37.75,(-.20,.35,1.55)),(38.5,(-.20,.35,1.58))]); look(OF,[(B[15],.45,0),(36.3,.45,0),(36.8,-.35,0),(37.4,-.35,0),(37.7,.05,-.4),(37.95,-.15,-.4),(38.2,.08,-.4),(38.5,-.05,-.4)])
B2=guy("OWN","brwn2","brwn","hair",hat="cap",smile=False); put(B2,WX-1.05,-2.6,-1.0); visible(B2["root"],sp(15)); arm(B2,"R",[(B[15],(.08,.20,1.25)),(37.6,(.08,.2,1.25)),(38.0,(.10,.2,1.45)),(38.5,(.1,.2,1.45))]); arm(B2,"L",[(B[15],(-.08,.20,1.25)),(37.6,(-.08,.2,1.25)),(38.0,(-.10,.2,1.45)),(38.5,(-.1,.2,1.45))]); look(B2,[(B[15],.4,0),(36.6,.1,.0),(37.5,0,0),(38.1,-.25,.1),(38.5,-.1,.1)])
# ---------- 16: America ----------
X=UX; box("sw",(X,-1.9,-.05),(40,3.8,.1),"walk",0); box("cu",(X,-3.9,-.06),(40,.2,.16),"curb",.02); box("rd",(X,-9,-.16),(40,10,.1),"asph",0)
def usb(name,w,m,h,doorc):
    L=[]; 
    for i,z in enumerate((3.9,6.5)):
        for x in(-w*.3,0,w*.3): L+=[("leadw" if (i,x)!=(0,0) else "litw",(x,-.005,z,.85,.03,1.6)),("wht",(x,-.03,z,.85,.05,.06)),("sandst",(x,-.06,z-.90,1.15,.16,.13)),("sandst",(x,-.05,z+.93,1.15,.14,.24))]+[("wht",(x+s*.45,-.03,z,.06,.07,1.65)) for s in(-1,1)]
    for x in(-w*.3,0): L+=[("litw" if x else "leadw",(x,-.005,1.75,.95,.03,1.6)),("wht",(x,-.03,1.75,.95,.05,.06)),("sandst",(x,-.06,.85,1.2,.16,.13)),("sandst",(x,-.05,2.68,1.2,.14,.24))]+[("wht",(x+s*.50,-.03,1.75,.06,.07,1.65)) for s in(-1,1)]
    L+=[(doorc,(w*.3,-.02,1.65,.98,.08,2.2)),("sandst",(w*.3-.60,-.06,1.65,.2,.2,2.4)),("sandst",(w*.3+.60,-.06,1.65,.2,.2,2.4)),("sandst",(w*.3,-.10,2.95,1.6,.3,.28)),("roofU",(0,-.18,h+.10,w+.05,.60,.35)),("roofU",(0,-.30,h+.33,w+.1,.85,.12))]+[("sandst",(w*.3,-.25-.28*i,.48-.16*i,1.3,.30,.18+0*i)) for i in range(3)]
    P=[box("bd",(0,3.5,h/2),(w-.01,7,h),m,0)]; return finish_house(name,P,L,7)
UA=usb("ua",5.2,"brD",8.0,"pui"); UB=usb("ub",5.2,"brN",8.0,"blu"); UC=usb("uc",5.2,"brC",8.0,"car3")
for i,me in enumerate((UB,UC,UA,UB,UC)): inst("us",me,(X-10.4+5.2*i,0,0))
HYD=grp("HYD",[lathe("h1",[(.17,0),(.17,.06),(.12,.08),(.115,.52),(.16,.54),(.16,.59),(.13,.60),(.12,.70),(.06,.78),(.03,.80),(.03,.85),(.01,.86)],"hydy",n=28)]+[cyl("h2",(s*.13,0,.42),.055,.12,"hydy",rot=(0,PI/2,0),n=18) for s in(-1,1)]+[cyl("h3",(0,-.14,.40),.07,.12,"hydy",rot=(PI/2,0,0),n=18)],(X+1.35,-3.3,0))
inst("utr",T2,(X-2.9,-3.2,0),1,.85); closeset(sp(16))
rain("RAU",X-7,X+7,-5.2,-.9,1000,sp(16),h=10,seed=9,w=.0045,l=.26); WU=box("wu",(X,-1.9,.002),(40,3.7,.004),"wet",0); visible(WU,[])
UW=guy("USW","blu","jeanb","hair2"); walk(UW,B[16],39.45,(X-.95,-2.9),(X-.05,-2.55),stop=True,step="step_stone",vol=.6); rk(UW["root"],[(39.3,(0,0,UW["root"].rotation_euler[2])),(39.7,(0,0,-PI+.25)),(B[17],(0,0,-PI+.25))]); visible(UW["root"],sp(16))
def umbrella(n):
    v=[];f=[]; N=8; M_=7
    for i in range(M_+1):
        a=i/M_*1.20
        for j in range(N*4):
            th=2*PI*j/(N*4); pu=1-.07*abs(math.sin(N*th/2))*(i/M_); r=.78*math.sin(a)/math.sin(1.2)*pu; v.append((r*math.cos(th),r*math.sin(th),.50*(math.cos(a)-1)/(1-math.cos(1.2))-(.05*abs(math.sin(N*th/2))-.05)*(i/M_)*-1))
    for i in range(M_):
        for j in range(N*4): k=(j+1)%(N*4); f.append((i*N*4+j,i*N*4+k,(i+1)*N*4+k,(i+1)*N*4+j))
    c=mesh_("uc",v,f,"umb"); c.data.materials.append(M["umb2"])
    for p in c.data.polygons: p.material_index=((p.index%(N*4))//4)%2
    st=[cyl("us",(0,0,-.42),.011,.95,"rim",n=10),lathe("tp",[(.02,-.02),(.012,.05),(.003,.09)],"rim",n=10)]; v=[];f=[]; tube(v,f,crom([(0,0,-.88),(0,0,-.96),(.03,0,-1.01),(.07,0,-.97)],6),.017,10); st.append(mesh_("uh",v,f,"oak")); c.location=(0,0,.0); e=grp(n,[c]+st); return e,c
UE,UCN=umbrella("UMB"); sk(UCN,[(B[16],(.12,.12,1.55)),(39.55,(.12,.12,1.55)),(39.74,(1.10,1.10,.88)),(39.84,(.95,.95,1.06)),(39.94,(1,1,1))]); UE.parent=UW["root"]
lk(UE,[(B[16],(.27,.34,1.50)),(39.3,(.24,.36,1.72)),(39.55,(.30,.33,2.44)),(40.7,(.30,.33,2.46))]); rk(UE,[(B[16],(-.9,0,0)),(39.3,(-.35,0,0)),(39.6,(.06,0,0)),(40.1,(.03,.05,0)),(40.7,(.05,-.03,0))]); arm(UW,"R",[(B[16],(.27,.34,.98)),(39.3,(.24,.36,1.08)),(39.55,(.30,.33,1.60)),(40.7,(.30,.33,1.62))]); look(UW,[(B[16],-.05,0),(39.3,.35,.1),(39.9,.3,0),(40.4,.05,0),(40.7,.05,-.1)]); snd("cloth",39.58,1.2); snd("latch",39.72,.8)
# ---------- 17: the house is the umbrella ----------
T4=tourist("TO4"); put(T4,.30,-.66,-PI+.62); visible(T4["root"],sp(17)); arm(T4,"R",[(B[17],(.30,.30,1.1)),(41.3,(.30,.50,1.30)),(42.2,(.30,.50,1.32)),(42.8,(.34,.20,1.0)),(44,(.34,.2,1.0))]); look(T4,[(B[17],.1,0),(41.3,.15,.2),(41.9,.55,0),(42.6,.6,0),(43.1,.15,.2),(43.5,.12,.2)])
C3=sitcat("CAT3",(1.05,-.72,0),.45,1.45); visible(C3[0],sp(17)); rk(C3[1],[(B[17],(0,0,.3)),(41.6,(-.3,0,0)),(42.5,(-.6,0,-.2)),(43.1,(-.1,0,.25)),(44,(-.1,0,.2))]); rk(C3[2],[(B[17]+.35*i,(0,0,.12*(-1)**i)) for i in range(9)]); snd("creak",42.12,1.2,pitch=.6); snd("wood_heavy",42.46,.8,pitch=.5)
# ---------- light ----------
SUNNY=[(0,B[6]),(B[7],B[11])]; GREY=[(B[11],60)]
light("SUN","sun",(7,-9,8.5),(0,0,0),3.1,(1,.90,.74),SUNNY,angle=.05); light("SUN","sug",(5,-9,12),(0,0,0),1.7,(.85,.92,1),GREY,angle=.7)
daylight(((0,.62,1.0),(B[6],.14,.5),(B[7],.62,1.0),(B[11],.85,.66),(B[12],.66,.52),(B[15],.85,.60),(B[16],.68,.56)),sky=(.16,.42,.92))
nt=S.world.node_tree
for n_ in nt.nodes:
    if n_.type=="BACKGROUND" and n_.inputs[0].default_value[0]<.3:
        for t,c in((0,(.16,.42,.92,1)),(B[11],(.55,.64,.76,1)),(60,(.55,.64,.76,1))): n_.inputs[0].default_value=c; n_.inputs[0].keyframe_insert("default_value",frame=fr(t))
const(nt); light("AREA","warm",(.5,-3.2,1.2),(.5,0,1.4),14,(1,.72,.42),sp(17),size=1.5)
# ---------- camera ----------
sh=[
 (0,(14.2,-8.4,1.6),(0,-.2,6.3),(13.0,-7.9,1.6),(0,-.55,6.1)),
 (B[1],(SX+15.5,-4.4,2.1),(SX,-2.2,2.4),(SX+14.2,-.6,-.9),(SX,1.5,-.9)),
 (B[2],(BX+7.6,-5.3,1.9),(BX-.2,-.5,1.95),(BX+7.2,-3.6,2.5),(BX-.1,-.6,2.35)),
 (B[3],(6.9,-2.9,1.35),(0,-2.05,1.95),(6.0,-3.0,1.25),(0,-2.10,2.0)),
 (B[4],(.9,-4.6,1.5),(.1,-.3,2.2),(.9,-4.9,1.6),(.0,-1.1,8.2)),
 (B[5],(2.4,-4.9,7.9),(.0,HY+.25,8.95),(1.7,-4.4,8.3),(.0,HY+.08,8.95)),
 (B[6],(TX+.05,-2.9,2.75),(TX,1.6,2.3),(TX-.05,-2.5,2.55),(TX,1.6,2.25)),
 (B[7],(6.2,-8.6,1.6),(.3,-1.7,3.6),(5.6,-8.2,2.1),(.3,-1.7,4.4)),
 (B[8],(3.55,-4.0,1.05),(.75,-3.15,2.05),(3.05,-3.95,1.15),(.80,-3.2,2.05)),
 (B[9],(7.2,-3.3,5.0),(0,-1.45,5.35),(6.6,-3.1,6.9),(0,-1.50,7.1)),
 (B[10],(1.0,-9.0,2.35),(-.05,-2.9,1.95),(.5,-8.2,2.2),(-.05,-2.9,1.95)),
 (B[11],(WX+6.6,-6.6,1.7),(WX+.3,-.9,2.5),(WX+5.9,-7.2,1.9),(WX+.1,-.9,5.2)),
 (B[12],(.85,-4.75,.55),(.37,-3.15,.42),(.72,-4.45,.50),(.37,-3.15,.45)),
 (B[13],(6.6,-3.6,1.5),(.1,-1.75,1.95),(5.9,-2.9,1.45),(.1,-1.55,1.95)),
 (B[14],(6.0,-3.3,7.4),(0,-1.75,7.3),(6.0,-2.35,1.3),(0,-1.25,1.55)),
 (B[15],(WX+6.6,-4.2,1.5),(WX,-1.05,2.1),(WX+5.7,-3.7,1.45),(WX+.1,-1.0,1.2)),
 (B[16],(X+1.3,-8.2,1.5),(X-.1,-1.9,1.85),(X+.7,-7.2,1.5),(X-.05,-2.0,1.75)),
 (B[17],(5.0,-5.6,1.3),(.35,-.75,1.75),(10.4,-11.6,1.6),(-.1,-.85,3.5)),
]
shots(sh,END); cut_holds(CUT)
LP=lambda n,p:empty(n,p)
finish(END,{"AM":(LP("L0",(SX,-2.6,4.9)),(0,0,0)),"NH":(LP("L1",(WX+.1,-1.2,7.9)),(0,0,0)),"DR":(LP("L2",(-.9,-.5,2.15)),(0,0,0)),"RU":(LP("L3",(WX-.9,-1.0,3.5)),(0,0,0))},exposure=.0)
