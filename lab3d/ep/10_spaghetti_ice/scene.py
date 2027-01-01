"""10 Spaghetti that melts. One idea: a plate of spaghetti that behaves like ice cream, because it is. Shot list: storyboard.md. Figure helpers from ep 04."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import lib3d
from map3d import *
from mathutils import noise
visible=lib3d.visible=visible_j
END=41.4; R=random.Random(4)
CUT=[round(round(x*24)/24,4) for x in(2.85,5.72,7.6,9.66,11.25,13.55,16.6,19.85,22.85,24.42,25.62,26.75,28.45,30.1,33.02,34.42,37.2,39.42)]
B=[0]+CUT+[60]; sp=lambda i,j=None:[(B[i],B[(i if j is None else j)+1])]
def M2(n,c,r=.8,s=0,st=.4,d=.01,**k): m_(n,c,r,**k); s and bump(M[n],s,st,d); return M[n]
def vary(n,a,b,s,r=.9,bs=30):   # two colours mixed by noise
    m=m_(n,a,r); N=m.node_tree; b_=N.nodes["Principled BSDF"]; g=N.nodes.new("ShaderNodeNewGeometry"); t=N.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=s; t.inputs["Detail"].default_value=4
    q=N.nodes.new("ShaderNodeValToRGB"); q.color_ramp.elements[0].position=.38; q.color_ramp.elements[1].position=.62; q.color_ramp.elements[0].color=(*a,1); q.color_ramp.elements[1].color=(*b,1)
    N.links.new(g.outputs["Position"],t.inputs["Vector"]); N.links.new(t.outputs[0],q.inputs[0]); N.links.new(q.outputs[0],b_.inputs["Base Color"]); return m
vary("meadow",(.20,.40,.06),(.36,.50,.09),.35); vary("wheat",(.86,.58,.12),(.74,.46,.08),.5); vary("rockb",(.23,.17,.13),(.36,.27,.20),1.6); bump(M["rockb"],7,.9,.05); vary("redsand",(.80,.34,.10),(.90,.46,.17),.6); vary("snowg",(.84,.90,.97),(.76,.84,.94),.4)
M2("con1",(.045,.20,.09),.8,14,.6,.03); M2("con2",(.08,.28,.10),.8,14,.6,.03); M2("con3",(.13,.34,.09),.8,14,.6,.03); M2("mtn",(.28,.40,.56),.9); M2("hillf",(.16,.36,.20),.9)
M2("silv",(.86,.88,.92),.24,Metallic=.75,Emission_Color=(.75,.85,1,1),Emission_Strength=.10); M2("silvd",(.40,.43,.49),.45,Metallic=.6); M2("silvl",(.95,.96,.98),.2,Metallic=.5,Emission_Color=(.85,.92,1,1),Emission_Strength=.22)
M2("goldl",(1,.56,.06),.28,Metallic=.25,Coat_Weight=.6,Emission_Color=(1,.45,.03,1),Emission_Strength=.22); M2("creaml",(.95,.90,.78),.5); M2("cardb",(.93,.86,.70),.7); M2("inkd",(.05,.05,.10),.6)
M2("wht",(.90,.90,.87),.6); M2("redp",(.72,.07,.04),.5); M2("bluep",(.04,.16,.48),.5); M2("steel_",(.52,.55,.60),.35,Metallic=.7); M2("dk",(.03,.03,.035),.6); M2("table",(.50,.28,.13),.5); M2("skyscr",(.32,.46,.62),.5); M2("skyscr2",(.72,.62,.50),.6); M2("skyscr3",(.58,.30,.22),.7); M2("wing",(.80,.88,.95),.15,Emission_Color=(.8,.9,1,1),Emission_Strength=.3)
M2("sea",(.03,.24,.42),.12,2.2,.5,.12,Coat_Weight=.6); M2("seaN",(.05,.17,.28),.12,2.2,.5,.12,Coat_Weight=.6); M2("seaA",(.02,.42,.48),.12,3,.4,.06,Coat_Weight=.6); M2("cliff",(.90,.88,.80),.9,3,.8,.15); M2("backw",(.95,.80,.55),.9); M2("wallm",(.42,.24,.15),.95,18,.4); M2("wallk",(.30,.40,.52),.95); M2("mouth",(.16,.02,.02),.6); M2("tiler",(.62,.18,.07),.8); M2("plaster",(.92,.83,.64),.9); M2("plaster2",(.88,.66,.40),.9); M2("plaster3",(.80,.86,.80),.9)
M2("flamy",(1,.7,.25),.4,Emission_Color=(1,.5,.1,1),Emission_Strength=8); M2("hole",(.012,.010,.010),1); M2("wigm",(.86,.85,.82),.9); M2("kang",(.62,.33,.14),.9); M2("bubb",(.97,.97,.95),.6,Emission_Color=(1,1,1,1),Emission_Strength=.15); M2("groundc",(.93,.80,.56),.9); M2("riv",(.03,.36,.72),.10,Emission_Color=(.02,.30,.75,1),Emission_Strength=.45)
for n,c in dict(oliv=(.24,.30,.10),wine=(.42,.05,.08),blue=(.05,.15,.40),ochr=(.70,.40,.05),brwn=(.26,.13,.06),blck=(.03,.03,.04),teal=(.03,.34,.36),plum=(.36,.09,.28),apr=(.86,.82,.70),rust=(.58,.20,.06),leaft=(.10,.36,.14),awr=(.78,.08,.05),aww=(.92,.88,.78),pinkf=(.85,.32,.36),lred=(.80,.08,.06)).items(): fabric_(n,c)
M["plk"]=wood("plk",(.52,.33,.17),(.34,.20,.09),0); M["plv"]=wood("plv",(.40,.23,.11),(.24,.13,.06),2); M["dkw"]=wood("dkw",(.22,.11,.05),(.12,.055,.03),0); M["hullw"]=wood("hullw",(.50,.26,.11),(.34,.16,.07),0)
_seen=set()
def vis1(o,spans):
    o.hide_render=True; o.keyframe_insert("hide_render",frame=0)
    for a,b in spans: o.hide_render=False; o.keyframe_insert("hide_render",frame=fr(a)); o.hide_render=True; o.keyframe_insert("hide_render",frame=fr(b))
def closeset(spans):
    """everything built since the last call is only rendered in these spans (things with their own spans keep them)"""
    for o in list(S.objects):
        if o.name in _seen: continue
        _seen.add(o.name)
        if o in(co,tg) or(o.animation_data and o.animation_data.action and any(f.data_path=="hide_render" for f in fcurves(o))): continue
        vis1(o,spans)
closeset([(0,60)]) if 0 else [_seen.add(o.name) for o in S.objects]
def grp(name,objs,loc=(0,0,0),rz=0): e=empty(name,loc); parent(objs,e); e.rotation_euler[2]=rz; return e
def arm(g,k,L): X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def arms(g,L): arm(g,"L",[(t,(-x,y,z)) for t,(x,y,z) in L]); arm(g,"R",L)
def look(g,L): rk(g["head"],[(t,(p,0,y)) for t,p,y in L])
def fold(name,txt,w,m,depth=.05,loc=(0,0,0),rot=(PI/2,0,0)):
    o=text3d(name,txt,(0,0,0),1,m,depth,rot=(0,0,0)); bpy.context.view_layer.update(); s=w/o.dimensions.x; o.scale=(s,s,s); o.location=loc; o.rotation_euler=rot; o.data.extrude=depth/s; o.data.bevel_depth=.012; return o
def hf(name,fn,x0,x1,y0,y1,nx,ny,m,loc=(0,0,0)):
    v=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,fn(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny)) for j in range(ny+1) for i in range(nx+1)]; f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    o=mesh_(name,v,f,m); o.location=loc; return o
ss=lambda x:(lambda t:t*t*(3-2*t))(max(0,min(1,x)))
nz=lambda x,y,s=1.,k=0.:noise.noise(Vector((x*s+k,y*s,k)))
def toss(o,t0,t1,p,v,floor,bounce=.35,spin_=(0,0,0),fric=.6,step=2):
    p=list(p); v=list(v); w=list(spin_); r=[0,0,0]; f=fr(t0); dt=1/FPS/4; o.location=p; o.keyframe_insert("location",frame=f); o.rotation_euler=r; o.keyframe_insert("rotation_euler",frame=f)
    fl=floor if callable(floor) else (lambda x,y:floor)
    while f<fr(t1):
        for _ in range(step*4):
            v[2]-=9.81*dt
            for i in range(3): p[i]+=v[i]*dt; r[i]+=w[i]*dt
            z=fl(p[0],p[1])
            if p[2]<z:
                p[2]=z
                if v[2]<-.5: v[2]*=-bounce; v[0]*=fric+.2; v[1]*=fric+.2; w=[q*.6 for q in w]
                else: v[2]=0; k=max(0,1-3*dt); v[0]*=k; v[1]*=k; w=[q*k for q in w]
        f+=step; o.location=p; o.rotation_euler=r; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o)
def face(g,smile=True):
    eyes(g); v=[];f=[]; k=1 if smile else -1; tube(v,f,[(x*.036,.1125-.018*x*x,.046+.014*k*x*x) for x in[-1+i/5 for i in range(11)]],.0058,8); parent([mesh_("sm",v,f,"mouth"),ball("ns",(0,.114,.085),.019,"skin",(.8,1,1),12)],g["head"])
def hat(g,kind,m):
    if kind=="wide": H=[lathe("hw",[(.225,.158),(.228,.166),(.130,.168),(.124,.180),(.112,.255),(.095,.275),(.01,.278)],m,sy=1.04)]
    elif kind=="cap": H=[lathe("hc",[(.118,.125),(.124,.140),(.126,.175),(.100,.235),(.05,.262),(.01,.268)],m,sy=1.06)]
    elif kind=="scarf": H=[ball("sc",(0,-.022,.112),.128,m,(.98,1.0,1.1),20)]
    elif kind=="wool": H=[lathe("ha",[(.114,.115),(.118,.15),(.107,.215),(.06,.25),(.01,.262)],m,sy=1.05),ball("hb",(0,0,.285),.036,"wht")]
    elif kind=="sun": H=[lathe("hw",[(.270,.150),(.273,.158),(.130,.172),(.124,.184),(.108,.245),(.085,.262),(.01,.265)],m,sy=1.04)]
    elif kind=="wig": H=[ball("w0",(0,-.03,.12),.122,m,(1.02,1,1.08),20)]+[lathe("w1",[(.02,-.075),(.034,-.06),(.034,.05),(.02,.065)],m,(s*.112,-.01,.035+z),n=12,rot=(PI/2,0,0)) for s in(-1,1) for z in(0,.055)]+[ball("w2",(0,-.13,.02),.045,m,(.8,.8,1.6),12)]
    parent(H,g["head"])
def coat(g,m,top=.5): parent([lathe("ct",[(.270,top),(.273,top+.015),(.228,.75),(.184,.98),(.17,1.03)],m,sy=.88)],g["root"])
def skirt(g,m): parent([lathe("sr",[(.33,.05),(.335,.07),(.28,.45),(.195,.90),(.165,1.00)],m,sy=.9)],g["root"])
def guy(name,j,p,hr="hair",h=None,smile=True,c=None,s=None,ap=None,off=False):
    g=figure(name,j,p,hr); face(g,smile)
    if h: hat(g,*h)
    if c: coat(g,c)
    if s: skirt(g,s)
    if ap: parent([plate("ap",[[(-.13,.42),(.13,.42),(.12,1.0),(.09,1.28),(-.09,1.28),(-.12,1.0)]],.012,ap,(0,.262 if (c or s) else .16,0),.003,rot=(PI/2+(.13 if (c or s) else 0),0,0))],g["root"])
    return g
def put(g,t,x,y,rz,z=0): r=g["root"]; r.location=(x,y,z); r.rotation_euler=(0,0,rz)
def rtree(k):
    q=random.Random(k); o=[cyl("tr",(0,0,.9),.13,1.8,"bark",.08,n=8,bev=0)]
    for i in range(8): a=q.uniform(0,6.28); r=q.uniform(0,.7); o.append(ball("fo",(r*math.cos(a),r*math.sin(a),2.0+q.uniform(0,1.2)),q.uniform(.5,.75),"foli2" if i%2 else "con3",seg=12))
    return bake("rt%d"%k,grp("t",o))
RT=[rtree(k) for k in range(2)]
def kval(k,L,kind="SINE"): 
    for t,v in L: k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
# ========== materials of this story ==========
M2("nood",(.90,.56,.13),.38,Subsurface_Weight=.10,Coat_Weight=.25); M2("vanil",(.93,.68,.30),.5,26,.5,.02,Subsurface_Weight=.15); M2("vansm",(.94,.74,.38),.35,Coat_Weight=.4)
M2("sauce",(.52,.012,.006),.22,9,.5,.03,Coat_Weight=.8); M2("chse",(.97,.92,.78),.55); M2("wchoc",(.95,.88,.68),.4); M2("porc",(.93,.93,.92),.18,Coat_Weight=.8); M2("porcb",(.10,.28,.55),.25)
M2("straw",(.78,.03,.03),.28,Coat_Weight=.7); M2("seed",(.95,.75,.25),.5); M2("lfg",(.12,.40,.08),.6); M2("waf",(.80,.48,.18),.7); M2("wafd",(.55,.28,.08),.7)
M2("skyw",(.36,.66,.86),.95); M2("sunw",(.98,.72,.25),.95); M2("pinkw",(.95,.55,.55),.95); M2("mintw",(.50,.82,.70),.95); M2("lilw",(.62,.58,.86),.95); M2("icew",(.66,.85,.95),.3,12,.4,.02); M2("snowy",(.92,.96,1),.6,20,.5,.02)
M2("tabw",(.72,.50,.30),.5); M2("alu",(.60,.63,.68),.28,Metallic=.85); M2("aluh",(.05,.05,.06),.6); M2("tear",(.35,.70,1),.1,Emission_Color=(.3,.7,1,1),Emission_Strength=.5); M2("cherry",(.55,.0,.03),.15,Coat_Weight=1.0); M2("cream2",(.96,.91,.80),.5); M2("inkb",(.06,.07,.14),.6); M2("sign",(.95,.93,.86),.6); M2("curtm",(.95,.95,.93),.9); M2("freez",(.35,.62,.85),.35)
def checker(n,a,b,s):
    m=m_(n,a,.85); N=m.node_tree; g=N.nodes.new("ShaderNodeNewGeometry"); c=N.nodes.new("ShaderNodeTexChecker"); c.inputs["Scale"].default_value=s; c.inputs["Color1"].default_value=(*a,1); c.inputs["Color2"].default_value=(*b,1)
    ad=N.nodes.new("ShaderNodeVectorMath"); ad.operation="ADD"; ad.inputs[1].default_value=(.013,.017,.0113); N.links.new(g.outputs["Position"],ad.inputs[0]); N.links.new(ad.outputs[0],c.inputs["Vector"]); N.links.new(c.outputs[0],N.nodes["Principled BSDF"].inputs["Base Color"])
checker("chk",(.62,.03,.03),(.93,.91,.87),1.9); checker("chks",(.62,.03,.03),(.93,.91,.87),11)
# ========== the plate of spaghetti (plate radius 1.27) ==========
RH,HH=1.0,.80
dome=lambda x,y:HH*max(0,1-(x*x+y*y)/RH**2)**.85+.07
def pz(r): return .07 if r<.86 else .07+.17*ss((r-.86)/.42)   # height of the plate's upper side
def strands(n,seed,rh=RH):
    q=random.Random(seed); P=[]
    for i in range(n):
        a=q.uniform(0,2*PI); c=rh*.62*q.random()**.5; cx,cy=c*math.cos(a),c*math.sin(a); rr=q.uniform(.18,.46); a0=q.uniform(0,6.28); L=q.uniform(1.0,2.0)/rr*.55; d=q.choice((-1,1)); lay=q.uniform(.0,.085); k=q.uniform(0,99); L_=[]
        for j in range(22):
            b=a0+d*L*j/21; rj=rr*(1+.35*nz(j*.13,k,1)); x,y=cx+rj*math.cos(b),cy+rj*math.sin(b); r=math.hypot(x,y)
            if r>1.10: x,y=x/r*1.10,y/r*1.10; r=1.10
            L_.append((x,y,max(dome(x,y),pz(r)+.02)+lay+.02*nz(j*.3,k,1)))
        P.append(L_)
    return P
def noodles(name,P,r=.027,m="nood",keep=None):
    v=[];f=[]
    for L in P:
        if keep:
            run=[]; runs=[]
            for p in L:
                if keep(p): run.append(p)
                else: runs.append(run); run=[]
            runs.append(run)
        else: runs=[L]
        for q in runs:
            if len(q)>2: tube(v,f,q,r,7)
    return mesh_(name,v,f,m)
def disc(name,m,zf,rf,n=72,k=18):
    """grid in polar form: zf(x,y,t) height, rf(angle) radius"""
    v=[(0,0,zf(0,0,0))]+[((rf(a)*j/k)*math.cos(a),(rf(a)*j/k)*math.sin(a),zf(rf(a)*j/k*math.cos(a),rf(a)*j/k*math.sin(a),j/k)) for j in range(1,k+1) for a in[2*PI*i/n for i in range(n)]]
    f=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+(j-1)*n+i,1+j*n+i,1+j*n+(i+1)%n,1+(j-1)*n+(i+1)%n) for j in range(1,k) for i in range(n)]
    return mesh_(name,v,f,m)
lobe=lambda a,s=0:.62+.10*math.sin(5*a+1+s)+.07*math.sin(3*a+2*s)+.05*math.sin(9*a+s)
def saucez(x,y,t): return dome(x,y)+.085+.060*(1-t**5)+.022*nz(x,y,5,3)-(.10 if t>.97 else 0)
def mk_core(name="core",bite=None):
    o=disc(name,"vansm",lambda x,y,t:max(.07+HH*max(0,1-(x*x+y*y)/.93**2)**.62*1.0-.01,pz(math.hypot(x,y))-.004),lambda a:.97,*((150,44) if bite else (72,18)))
    if bite:
        c,br=Vector(bite[0]),bite[1]
        for q in o.data.vertices:
            d=q.co-c
            if d.length<br: d2=br*br-(q.co.x-c.x)**2-(q.co.y-c.y)**2; q.co.z=max(.08,c.z-math.sqrt(max(0,d2)))
    return o
def mk_sauce(name="sauce",s=0,n=72,k=18): return disc(name,"sauce",saucez,lambda a:lobe(a,s),n,k)
def bits(name,n,seed,r=.46,lift=.15):
    q=random.Random(seed); v=[];f=[]
    for i in range(n):
        a=q.uniform(0,6.28); rr=r*q.random()**.55; x,y=rr*math.cos(a),rr*math.sin(a); e=Euler((q.uniform(-.5,.5),q.uniform(-.5,.5),q.uniform(0,6.28))); b=len(v); l=q.uniform(.03,.06)
        v+=[tuple(Vector((x,y,dome(x,y)+lift+q.uniform(0,.03)))+e.to_matrix()@Vector((sx*l,sy*.010,sz*.007+.02*(sx*sx-.5)))) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
        f+=[tuple(b+k for k in t) for t in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    o=mesh_(name,v,f,"chse"); [setattr(p,"use_smooth",False) for p in o.data.polygons]; return o
def mk_plate(name="plate"):
    e=empty(name); parent([lathe("pl",[(.02,.0),(.62,.0),(.66,.02),(.90,.045),(1.27,.205),(1.285,.225),(1.265,.235),(.87,.07),(.02,.06)],"porc",n=72),curve("plr",[(1.215*math.cos(a),1.215*math.sin(a),.222) for a in[2*PI*i/72 for i in range(72)]],.014,"porcb",True)],e); return e
STR=strands(250,3)
def key(o,name,fn):
    if not o.data.shape_keys: o.shape_key_add(name="Basis",from_mix=False)
    k=o.shape_key_add(name=name,from_mix=False)
    for i,q in enumerate(o.data.vertices): k.data[i].co=fn(q.co)
    k.value=0; return k
def melted(p,k=1.0):
    r=math.hypot(p.x,p.y); a=math.atan2(p.y,p.x); w=1+.16*nz(math.cos(a),math.sin(a),1.7,5); g=1+k*(.36*w-.02); r2=min(r*g,1.20+.03*nz(a,0,3)); h=max(0,p.z-.07); z=pz(r2)+.012+h*(1-.84*k)*(1+.25*nz(p.x,p.y,2.5,8)); c=r2/r if r>1e-4 else 1; return Vector((p.x*c,p.y*c,z))
def melt(objs,L):
    for o in objs: kval(key(o,"m",melted),L)
def spread(o,L,lift=.0):
    """the sauce runs down from the top: L=[(t,u)], u = how far it has run (0..1)"""
    U=(.06,.36,.68,1.0); K=[key(o,"s%d"%i,(lambda u:lambda p:(lambda x,y:Vector((x,y,p.z-dome(p.x,p.y)+dome(x,y))))(p.x*u,p.y*u))(u)) for i,u in enumerate(U[:3])]
    def w(u): return [max(0,1-abs(u-c)/d) if u>=c or i else 1 for i,(c,d) in enumerate(((.06,.30),(.36,.32),(.68,.32)))]
    t0,t1=L[0][0],L[-1][0]
    for f in range(fr(t0),fr(t1)+1):
        t=(f-1)/FPS; i=next((j for j in range(len(L)-1) if t<=L[j+1][0]),len(L)-2); a,b=L[i],L[i+1]; u=a[1]+(b[1]-a[1])*ss((t-a[0])/(b[0]-a[0])); u=max(.06,u)
        for k,x in zip(K,w(u)): k.value=x; k.keyframe_insert("value",frame=f)
def fork_(name="fork"):
    e=empty(name); parent([cyl("t",(x,0,.17),.013,.34,"alu",r2=.019,n=10,bev=0) for x in(-.09,-.03,.03,.09)]+[box("h",(0,0,.38),(.22,.035,.13),"alu",.017),cyl("n",(0,0,.62),.030,.42,"alu",n=12),box("g",(0,0,1.25),(.10,.035,.95),"alu",.017,4)],e); return e
def spoon_(name="spoon"):
    e=empty(name); parent([ball("b",(0,0,0),.34,"alu",(.78,1.05,.28),28),cyl("n",(0,.55,.10),.032,.55,"alu",rot=(PI/2-.2,0,0),n=12),box("g",(0,1.28,.25),(.12,1.0,.04),"alu",.018,4,rot=(.2,0,0))],e); return e
def rotz(o,a): o.rotation_euler=(0,.3,a); return o
def straw(name="straw",s=1):
    e=empty(name); P=[lathe("sb",[(.01,-.30),(.09,-.26),(.20,-.08),(.255,.08),(.24,.20),(.15,.27),(.01,.27)],"straw",n=28)]; v=[];f=[]; q=random.Random(2)
    for i in range(46):
        z=-.22+.42*((i*.7549)%1); r=next(a[0]+(b[0]-a[0])*(z-a[1])/(b[1]-a[1]) for a,b in zip([(.01,-.30),(.09,-.26),(.20,-.08),(.255,.08),(.24,.20)],[(.09,-.26),(.20,-.08),(.255,.08),(.24,.20),(.15,.27)]) if a[1]<=z<=b[1]); a=i*2.4
        o=ball("sd",(r*math.cos(a),r*math.sin(a),z),.016,"seed",(1,1,1.4),8); P.append(o)
    b=bake("sbm",grp("x",P)); o=inst("sbi",b,(0,0,0)); o.parent=e
    lf=[rotz(ball("lf",(.13*math.cos(a),.13*math.sin(a),.285),.15,"lfg",(1,.36,.12),14),a) for a in[2*PI*i/6 for i in range(6)]]+[cyl("st",(0,0,.34),.018,.14,"lfg",n=8)]; l=grp("lv",lf); l.parent=e; e.scale=(s,)*3; return e,o,l
def cone_(name="cone",scoop="vanil"):
    """waffle cone, tip at the origin, 1.5 high, scoop on top"""
    P=[lathe("c",[(.02,0),(.46,1.5),(.50,1.5),(.50,1.56),(.44,1.56),(.02,.2)],"waf",n=40)]
    for s in(-1,1):
        for i in range(9): P.append(curve("cl",[((.025+.44*u)*1.02*math.cos(s*u*2.2+i*2*PI/9),(.025+.44*u)*1.02*math.sin(s*u*2.2+i*2*PI/9),1.5*u) for u in[j/14 for j in range(15)]],.011,"wafd"))
    if scoop: P+=[mk_scoop(scoop,(0,0,1.86))]
    return bake(name,grp("x",P))
def mk_scoop(m,loc,r=.56):
    o=ball("sc",(0,0,0),r,m,seg=56)
    for q in o.data.vertices:
        d=q.co.normalized(); w=ss((-.15-d.z)/.5); q.co=d*(r*(1+.035*nz(d.x+d.z*.4,d.y*2.5,3.2,2)+.10*ss(1-abs(d.z+.42)/.16)*(1+.8*nz(d.x,d.y,5,1)))); 
        if q.co.z<-.34: q.co.z=-.34
    o.location=loc; return o
# one baked plate for the sets where nothing moves on it
def full(name,sauce=True,cheese=True): return bake(name,grp("x",[mk_plate(),mk_core(),noodles("n",STR)]+([mk_sauce()] if sauce else [])+([bits("b",190,4)] if cheese else [])))
FOOD=full("FOOD"); CONE=cone_(); CONE0=cone_("CONE0",None)
def table(X,wall,cloth="chk",w=11,edge=-2.6,z=0): box("tb",(X,1.0,z-.06),(w,2*(1-edge),.12),cloth,.03,4); box("wl",(X,4.6,3),(18,.2,14),wall,0); box("ap",(X,edge-.0,z-1.2),(w,.06,2.3),cloth,.02)
def set_(i,j=None): closeset(sp(i,j))
# ========== 0 the plate melts ==========
def melting(X,T0,i,f0=True,keep=None,dur=2.35,amt=1.0):
    """plate + heap that sinks, puddle over the rim, drips"""
    pl=mk_plate("PL%d"%i); ob=[mk_core("co%d"%i),noodles("no%d"%i,STR),mk_sauce("sa%d"%i),bits("bi%d"%i,190,4)]; g=grp("G%d"%i,[pl]+ob,(X,0,.0))
    L=[(T0,0),(T0+.10*dur,.10),(T0+.35*dur,.48),(T0+.7*dur,.86*amt),(T0+dur,.99*amt)]; melt(ob,L)
    edge=lambda a:1.245+.035*math.sin(7*a)+.03*math.sin(4*a+1)
    pu=disc("pu%d"%i,"vansm",lambda x,y,t:pz(math.hypot(x,y))+.10*(1-t**6)+.004,edge); pu.parent=g; k=key(pu,"low",lambda p:Vector((p.x*.62,p.y*.62,.03))); kval(k,[(T0,1),(T0+.25*dur,.62),(T0+.55*dur,.1),(T0+.75*dur,0)])
    q=random.Random(5)
    for n_,(a,t,w) in enumerate(((-1.72,.10,1.25),(-1.20,.42,.9),(-2.25,.70,1.0),(-.72,.95,1.1),(-1.95,1.25,.8),(-1.42,1.10,1.0),(-2.75,1.3,.9),(-.25,1.5,.9))):
        t=T0+t*dur/2.35; c,s=math.cos(a),math.sin(a); rr=1.275
        d=lathe("dr",[(.055*w,0),(.050*w,-.10),(.045*w,-.2),(.050*w,-.235),(.01,-.245)],"vansm",(0,0,0),n=14); d.parent=g; d.location=(rr*c,rr*s,.245); sk(d,[(t,(1,1,.02)),(t+.28,(1,1,.95)),(t+.45,(1.25,1.25,1))],"SINE"); visible(d,[(max(t,B[i]),B[i+1])])
        cap=ball("dc",(rr*c*.985,rr*s*.985,.245),.075*w,"vansm",(1,1,.6),14); cap.parent=g; sk(cap,[(t-.12,.01),(t+.05,1)]); visible(cap,[(max(t-.12,B[i]),B[i+1])])
        p=puddle("pd%d_%d"%(i,n_),(0,0,.008),.30*w,t+.24,1.5,[(B[i],B[i+1])],.75); p.data.materials.clear(); p.data.materials.append(M["vansm"]); p.parent=g; p.location=((rr+.16)*c,(rr+.16)*s-.02,.008); t+.27<END-.3 and snd("drip",t+.27,.55,pitch=.8)
    return g
table(0,"skyw"); G0=melting(0,.04,0)
FK=fork_("FK"); FK.location=(.33,-.10,.30); rk(FK,[(0,(.10,.16,.3)),(.5,(.10,.24,.3)),(1.2,(.05,.52,.35)),(1.62,(.0,1.46,.2)),(1.72,(0,1.40,.2)),(1.82,(0,1.47,.2)),(2.8,(0,1.50,.2))]); lk(FK,[(0,(.33,-.10,.52)),(.5,(.34,-.12,.46)),(1.2,(.38,-.14,.34)),(1.62,(.45,-.16,.24)),(2.8,(.47,-.16,.22))]); snd("dishes",1.62,.7)
snd("squish",.25,.8,pitch=.7); snd("squish",.95,.9,pitch=.55)
set_(0)
# ========== 1 noodles, sauce, cheese ==========
X=50; table(X,"sunw"); T=[2.95,3.07,3.19,3.31]; pl=mk_plate("P1"); pl.location=(X,0,0)
co=mk_core("c1"); co.location=(X,0,0); sk(co,[(2.95,(.9,.9,.05)),(3.12,(1,1,.05)),(3.5,(1,1,1))])
for i,t in enumerate(T):
    o=noodles("n1%d"%i,STR[i::4]); o.location=(X,0,0); lk(o,[(t-.06,(X,0,2.6)),(t+.16,(X,0,.0))],"QUAD" if 0 else "LINEAR"); sk(o,[(t-.06,(.8,.8,1.5)),(t+.14,(.9,.9,1.3)),(t+.20,(1.04,1.04,.86)),(t+.32,(1,1,1))]); visible(o,[(max(B[1],t-.06),B[2])]); snd("squish",t+.16,.5,pitch=.8+.05*i)
TS=3.62; sa=mk_sauce("s1"); sa.location=(X,0,0); spread(sa,[(TS,.05),(4.30,1)]); visible(sa,[(TS,B[2])])
LD=empty("LD"); parent([lathe("ld",[(.01,-.24),(.22,-.20),(.34,-.02),(.36,.08),(.335,.08),(.31,-.01),(.20,-.16),(.01,-.20)],"alu",n=36),cyl("ls",(0,0,.0),.315,.02,"sauce",bev=0),cyl("lh",(.95,0,.30),.028,1.35,"alu",rot=(0,1.25,0),n=12)],LD)
lk(LD,[(3.36,(X+1.9,.1,2.2)),(3.60,(X+.36,.05,1.72)),(4.25,(X+.30,.05,1.72)),(4.50,(X+2.4,.1,2.5))]); rk(LD,[(3.36,(0,0,0)),(3.58,(0,-.85,0)),(4.2,(0,-1.15,0)),(4.5,(0,-.3,0))]); visible(LD,[(3.36,4.52)])
ST=lathe("st1",[(.085,-.95),(.06,-.5),(.07,0)],"sauce",(X+.02,.05,1.66),n=18); sk(ST,[(3.60,(1,1,.05)),(3.70,(1,1,1)),(4.12,(.8,.8,1)),(4.24,(.05,.05,1))]); visible(ST,[(3.60,4.25)]); snd("pour",3.62,.8,dur=.7,pitch=.8)
for i in range(6):
    t=4.40+.11*i; o=bits("b1%d"%i,34,20+i); lk(o,[(t,(X,0,1.9)),(t+.24,(X,0,0))],"LINEAR"); visible(o,[(t,B[2])]); snd("sprinkle",t+.24,.45) if i%2==0 else None
set_(1)
# ========== 2 none of it is pasta: the spoon takes a bite ==========
X=100; table(X,"sunw"); BC=Vector((.06,-.62,.50)); BR=.43; ins=lambda p:(Vector(p)-BC).length<BR; pl=mk_plate("P2"); pl.location=(X,0,0)
sa=mk_sauce("s2",0,180,56); sa.data.transform(Matrix.Translation((0,0,0)))
bm=bmesh.new(); bm.from_mesh(sa.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if ins(f.calc_center_median())],context="FACES"); bm.to_mesh(sa.data); bm.free()
pb=mk_sauce("s2b",0,180,56); bm=bmesh.new(); bm.from_mesh(pb.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if not ins(f.calc_center_median())],context="FACES"); bm.to_mesh(pb.data); bm.free()
H2=grp("H2",[mk_core("c2",(BC,BR*.97)),noodles("n2",STR,keep=lambda p:not ins(p)),sa,bits("b2",190,4,r=.42)],(X,0,0))
bt=ball("bl",(0,0,0),BR*.93,"vansm",(1,1,.98),40); 
for q in bt.data.vertices:
    w=q.co+BC; q.co.z=min(q.co.z,dome(w.x,w.y)-BC.z+.02); q.co.z*=.55 if q.co.z<0 else 1; q.co*=1+.03*nz(q.co.x,q.co.y,7,q.co.z*4)
nb=noodles("n2b",STR,keep=ins); [setattr(o,"location",-BC) for o in(nb,pb)]
BITE=grp("BITE",[bt,nb,pb]); SP=spoon_("SP2"); SP.scale=(1.6,1.6,1.6); H=empty("HS",(0,0,0)); SP.parent=H; BITE.parent=H; SP.location=(0,0,-.27); SP.rotation_euler=(.05,0,-1.95)
p0=Vector((X,0,0))+BC
T2=6.22; lk(H,[(T2,p0),(6.62,p0+Vector((-.02,-.30,.60))),(7.05,p0+Vector((-.05,-.55,.72))),(7.6,p0+Vector((-.06,-.62,.74)))]); rk(H,[(T2,(0,0,0)),(6.62,(-.05,0,.10)),(7.05,(.10,0,.25)),(7.6,(.16,.0,.45))])
lk(SP,[(5.72,(.9,-1.1,.75)),(5.90,(.55,-.75,.30)),(T2-.02,(0,0,-.27))]); snd("dishes",5.95,.6,pitch=1.1); snd("squish",6.10,1.0,pitch=.7); snd("squish",6.45,.6,pitch=1.1)
for i,t in enumerate((6.85,7.2)): o=ball("dp",(X+.08+.12*i,-1.30,1.02),.05,"vansm",(1,1,1.4),14); lk(o,[(t,(X+.05+.12*i,-1.18,.95)),(t+.34,(X+.05+.12*i,-1.20,.05))],"QUAD"); visible(o,[(t,t+.35)])
set_(2)
# ========== 3 noodles become a scoop of vanilla ==========
X=150; table(X,"mintw","tabw"); c=inst("c3",CONE0,(X,0,.35),0,1); RB=.50; Z3=.35+1.80
parent([curve("rg",[(.40*math.cos(a),.40*math.sin(a),0) for a in[2*PI*i/40 for i in range(40)]],.028,"alu",True),curve("rs",[(0,.40,0),(0,.62,-.2),(0,.62,-1.45)],.03,"alu"),cyl("rb",(0,.3,-1.47),.55,.05,"alu",n=40)],empty("RG",(X,0,1.52)))
v=[[(x*.62,y*.62,z) for x,y,z in L] for L in STR]; no=noodles("n3",STR,.034); no.location=(X,0,Z3)
def flat3(p): return Vector((p.x*.80,p.y*.80,(p.z-.07)*.95-.28+(-.25*ss((math.hypot(p.x,p.y)-.55)/.5))))
def ball3(p):
    r=math.hypot(p.x,p.y); a=math.atan2(p.y,p.x)+1.5*r; lay=p.z-max(dome(p.x,p.y),pz(r)); th=min(2.35,r/1.10*2.5); q=RB+min(.10,max(0,lay))*.6; return Vector((q*math.sin(th)*math.cos(a),q*math.sin(th)*math.sin(a),q*math.cos(th)+.02))
k=key(no,"ball",ball3)
bas=[flat3(q.co) for q in no.data.vertices]
for q,b in zip(no.data.shape_keys.key_blocks["Basis"].data,bas): q.co=b
for q,b in zip(no.data.vertices,bas): q.co=b
kval(k,[(7.75,0),(8.42,1)]); rk(no,[(7.6,(0,0,-.2)),(7.75,(0,0,-.1)),(8.5,(0,0,2.6)),(9.66,(0,0,2.8))]); visible(no,[(B[3],8.66)])
sc=mk_scoop("vanil",(X,0,Z3),.585); sk(sc,[(8.28,.70),(8.58,1.10),(8.72,1.0)]); rk(sc,[(8.28,(0,0,1.8)),(8.6,(0,0,2.7)),(9.66,(0,0,3.0))]); visible(sc,[(8.28,B[4])]); snd("squish",7.95,.6,pitch=1.1); snd("squish",8.5,1.0,pitch=.7)
for i,(a,t) in enumerate(((-2.0,8.95),(-1.2,9.15))): d=lathe("d3",[(.05,0),(.042,-.2),(.055,-.30),(.01,-.34)],"vanil",(X+.47*math.cos(a),.47*math.sin(a),Z3-.30),n=12); sk(d,[(t,(1,1,.02)),(t+.5,(1,1,1))]); visible(d,[(t,B[4])])
set_(3)
# ========== 4 strawberries become the sauce ==========
X=200; table(X,"mintw"); inst("P4",bake("P4m",grp("x",[mk_plate(),mk_core(),noodles("n",STR)])),(X,0,0)); TI=9.98; sa=mk_sauce("s4",s=2); sa.location=(X,0,0); spread(sa,[(TI,.06),(TI+.20,.62),(TI+.40,.72),(10.60,.74),(10.80,1.0)]); visible(sa,[(TI,B[5])])
for n_,(t,dx,dy,s) in enumerate(((TI,0,-.05,1.45),(10.60,-.10,-.10,1.2))):
    e,o,l=straw("sw%d"%n_,s); z=dome(0,0)+.16; lk(e,[(t-.32,(X+dx,dy,3.3)),(t,(X+dx,dy,z+.30*s)),(t+.10,(X+dx,dy,z+.05)),(t+.26,(X+dx,dy,z-.05))],"LINEAR"); rk(e,[(t-.32,(.3,.5,0)),(t,(0,.05,.5))]); sk(o,[(t,1),(t+.10,(1.7,1.7,.30)),(t+.26,(2.0,2.0,.05))]); visible(e,[(max(t-.32,B[4]),t+.27)])
    visible(l,[(max(t-.32,B[4]),t+.05)]); _,_,l2=straw("sx%d"%n_,s); pr=l2; pr.parent=None; pr.scale=(s,)*3; toss(pr,t+.05,B[5],(X+dx,dy,z+.25),((.9,-1.0)[n_],-1.5,2.6),.05,spin_=(5,4,2)); visible(pr,[(t+.05,B[5])])
    jet("js%d"%n_,(X+dx,dy,z+.1),(0,-.2,1.8),2.2,260,.026,t,t+.12,sp(4),life=.55,r0=.15,floor=.05,stretch=1.3,seed=n_,m="sauce"); snd("squish",t+.02,1.3-.2*n_,pitch=.75+.15*n_)
e,o,l=straw("sy",1.0); e.location=(X+1.05,-1.05,.24); e.rotation_euler=(1.5,0,.7); e,o,l=straw("sz",1.1); e.location=(X-1.45,-.95,.27); e.rotation_euler=(1.5,0,-.8)
set_(4)
# ========== 5 white chocolate on the grater ==========
X=250; table(X,"lilw"); inst("P5",full("P5m",cheese=False),(X,0,0))
GR=empty("GR",(X+.05,.15,1.75)); GR.rotation_euler=(.55,0,0); hol=[[(x+.045*math.cos(a),z+.030*math.sin(a)) for a in[2*PI*i/10 for i in range(10)]] for j in range(9) for x in[(-.42+.168*i+(.084 if j%2 else 0)) for i in range(6 if j%2==0 else 5)] for z in(-.60+.14*j,)]
parent([plate("gp",[[(-.56,-.72),(.56,-.72),(.56,.72),(-.56,.72)]]+hol,.03,"alu",(0,0,0),.004,rot=(PI/2,0,0))]+[cyl("gs",(s*.57,0,.06),.035,1.7,"alu",n=12) for s in(-1,1)]+[cyl("gt",(0,0,.92),.05,1.22,"aluh",rot=(0,PI/2,0),n=14)]+[ball("gb",(x,-.022,z),.035,"alu",(1.2,.5,.5),10) for h in hol for x,z in((sum(p[0] for p in h)/10,h[7][1]-.01),)],GR)
BA=empty("BA"); BA.parent=GR; parent([box("b0",(0,0,0),(.60,.15,.92),"wchoc",.015)]+[box("b1",(x,-.085,z),(.17,.05,.18),"wchoc",.02) for x in(-.195,0,.195) for z in(-.33,-.11,.11,.33)]+[box("bw",(0,0,.42),(.64,.21,.50),"goldl",.02)],BA); BA.rotation_euler=(-.35,0,0); hd=hand("h5","redp",1.3); hd.parent=BA; hd.scale=(2.6,)*3; hd.location=(.12,-.12,.48); hd.rotation_euler=(0,-.5,-.25)
L=[]; t=11.25; k_=0
while t<13.55: L.append((t,(0,-.13,.52 if k_%2==0 else -.12))); snd("sawing" if 0 else "saw",t+.02,.55,pitch=1.5) if k_%2==0 else None; k_+=1; t+=.19
lk(BA,L); jet("jc",(X+.0,-.05,1.45),(0,-.25,-.4),.30,420,.022,11.3,13.5,sp(5),life=.34,r0=.34,floor=.5,stretch=2.0,m="chse")
for i in range(8): t=11.45+.24*i; o=bits("b5%d"%i,34,40+i,r=.60,lift=.12); lk(o,[(t-.2,(X,0,.9)),(t,(X,0,0))],"LINEAR"); visible(o,[(t-.2,B[6])])
set_(5)
# ========== 6 map ==========
X=300; box("mt",(X,0,-.16),(30,24,.1),"walnut",0); U=flatmap("DE",(X,0,0),(10.2,50.6,1500),4.4,7.4); U.rise("DEU",13.86,.4,.13,"mapB"); H0=U.pt(8.47,49.49); TM=15.50
C6=inst("c6",CONE,(0,0,0),0,.34); lk(C6,[(TM-.26,(X+H0.x,H0.y,2.9)),(TM,(X+H0.x,H0.y,.15)),(TM+.07,(X+H0.x,H0.y,.20)),(TM+.14,(X+H0.x,H0.y,.15))],"LINEAR"); rk(C6,[(TM,(0,0,0)),(TM+.10,(0,.16,0)),(TM+.22,(0,-.08,0)),(TM+.34,(0,0,0))]); visible(C6,[(TM-.26,B[7])]); snd("wood",TM,1.5,pitch=.9); U.done(sp(6)); closeset(sp(6))
# ========== 7 the father's ice cream shop ==========
ICE=[("ic1",(.92,.70,.34)),("ic2",(.85,.25,.28)),("ic3",(.28,.13,.07)),("ic4",(.45,.72,.35)),("ic5",(.92,.60,.15))]
for n,c in ICE: M2(n,c,.5,26,.4,.02)
for n,c in dict(shA=(.86,.74,.52),shB=(.45,.70,.72),shC=(.88,.52,.46),shD=(.62,.72,.42),shE=(.80,.62,.80),awR=(.72,.05,.04),awB=(.05,.25,.55),awG=(.05,.42,.22),awO=(.90,.40,.05),awP=(.55,.15,.45)).items(): M2(n,c,.8)
def awning(w,m,n=9,loc=(0,0,0)):
    P=[]; k=w/n
    for i in range(n): x=-w/2+k*(i+.5); P+=[box("aw",(x,-.42,.0),(k,1.0,.04),m if i%2==0 else "wht",.005,2,rot=(.42,0,0)),cyl("as",(x,-.877,-.24),k/2,.035,m if i%2==0 else "wht",rot=(PI/2,0,0),n=20)]
    return grp("awn",P,loc)
def shop(wall,aw,big=True,w=3.0,giant=True):
    """ice cream shop, front at y=0, inside behind it"""
    h=3.1; P=[box("s1",(-w/2+.2,.10,h/2),(.4,.2,h),wall,.01),box("s2",(w/2-.2,.10,h/2),(.4,.2,h),wall,.01),box("s3",(0,.10,2.72),(w-.8,.2,.78),wall,.01),box("s4",(0,1.9,1.6),(w,.1,3.2),"cream2",0),box("sf",(0,1.0,-.03),(w,1.9,.06),"tabw",0),box("s5",(0,1.0,3.1),(w+.15,2.1,.12),"wht",.02)]+[box("s6",(s*(w/2-.05),1.0,1.55),(.1,1.9,3.1),"cream2",0) for s in(-1,1)]
    P+=[box("c1",(0,.05,.45),(w-.8,.55,.9),"wht",.02),box("c1b",(0,-.235,.45),(w-.95,.02,.55),aw,.01),box("c2",(0,.02,.93),(w-.72,.68,.06),"tabw",.015)]
    for i in range(5): x=-.86+.43*i; P+=[box("tu",(x,.14,1.0),(.37,.36,.10),"alu",.02),ball("ti",(x,.14,1.03),.17,ICE[i][0],(1,.95,.62),20)]
    aw_=awning(w,aw,loc=(0,0,2.40)); P.append(aw_); P.append(text3d("ei","EIS",(0,-.06,2.58),.44,aw,.03))
    if giant: q=inst("gp",FOOD,(0,.9,3.72),.3,.92,rx=.62); P+=[q,cyl("gpp",(0,1.0,3.4),.07,.6,"alu",n=12)]
    return P
X=350; box("fl",(X,0,-.06),(30,24,.12),"slab1",0); grp("SH7",shop("shB","awR",giant=False),(X,1.2,0)); box("nb",(X-4.0,1.5,2.2),(4.9,.3,4.6),"shA",0); box("nb",(X+4.0,1.5,2.2),(4.9,.3,4.6),"shC",0); box("nc",(X,1.55,4.6),(3.1,.3,2.9),"shB",0)
for s in(-1,1): boxes("nw",[(X+s*3.0,1.33,1.9,1.1,.05,1.5,0),(X+s*3.0,1.31,1.9,1.26,.04,1.66,1)],["glass","wht"],.005)
light("AREA","shl",(X,2.15,2.9),(X,2.1,1.0),45,(1,.92,.8),sp(7),size=.9); PA=guy("PA","wht","brwn","hair",("cap","wht"),ap="wht"); put(PA,0,X+.28,2.05,PI); parent([ball("mu",(s*.030,.118,.062),.030,"hair",(1.2,.5,.55),12) for s in(-1,1)],PA["head"])
CP=inst("cp",CONE,(0,0,0),0,.15); CP.parent=PA["root"]
pk=[(16.6,(.16,.34,1.12)),(17.95,(.16,.34,1.12)),(18.35,(.10,.52,1.28)),(18.75,(.10,.66,1.34)),(19.85,(.10,.66,1.32))]; arm(PA,"R",pk); lk(CP,[(t,(p[0]-.02,p[1]+.03,p[2]-.03)) for t,p in pk]); arm(PA,"L",[(16.6,(-.25,.32,1.05)),(19.8,(-.22,.34,1.06))]); look(PA,[(16.6,.10,.1),(18.1,.0,-.1),(19.8,0,.05)])
DA=guy("DA","yel","jean","hair2",ap="wht"); walk(DA,16.6,17.55,(X-1.75,-.35),(X-.50,-.15),arms=True,step="step_stone",vol=.8); DA["root"].scale=(.96,)*3
rr=DA["root"]; rr.rotation_euler[2]; rk(rr,[(17.55,(0,0,-PI/2+.16)),(17.95,(0,0,-PI-.25)),(19.8,(0,0,-PI-.15))])
for k_ in("hipL","hipR","knL","knR"): rk(DA[k_],[(17.68,(0,0,0)),(19.8,(0,0,0))])
arm(DA,"R",[(17.60,(.24,.05,.85)),(17.95,(.36,.20,1.62)),(18.15,(.48,.18,1.64)),(18.35,(.34,.20,1.66)),(18.55,(.48,.18,1.64)),(18.9,(.24,.12,.95)),(19.8,(.24,.12,.95))]); arm(DA,"L",[(17.60,(-.24,.05,.85)),(19.8,(-.26,.10,.90))]); look(DA,[(16.6,0,0),(18.9,0,0),(19.3,.0,.55),(19.8,0,.6)])
snd("cloth",17.95,.4)
set_(7)
# ========== 8 / 10 / 11 the noodle press ==========
def press(name,cup="alu",hand_=True):
    """cup at the origin (bottom with holes at z=0), long handles to +x; returns (root, upper handle, plunger)"""
    e=empty(name); P=[lathe("pc",[(.34,0),(.36,.02),(.36,.62),(.385,.64),(.385,.67),(.34,.67),(.33,.03),(.02,.03),(.02,.0)],cup,n=40),box("ph",(.92,0,.55),(1.2,.18,.10),cup,.04,4),box("pg",(1.38,0,.55),(.72,.23,.16),"aluh",.07,4),box("pj",(-.44,0,.66),(.14,.22,.22),cup,.03),cyl("pk",(-.46,0,.78),.05,.30,cup,rot=(PI/2,0,0),n=14)]
    P+=[cyl("hl",(r*math.cos(a),r*math.sin(a),-.002),.020,.012,"aluh",n=8,bev=0) for r,n in((.10,6),(.20,11),(.29,16)) for a in[2*PI*i/n for i in range(n)]]; parent(P,e)
    u=empty(name+"u",(-.46,0,.78)); parent([box("uh",(.95,0,.03),(1.95,.18,.10),cup,.04,4),box("ug",(1.84,0,.03),(.72,.23,.16),"aluh",.07,4)],u); u.parent=e
    pl=empty(name+"p",(0,0,0)); parent([cyl("pp",(0,0,0),.315,.05,cup,n=36),cyl("pr",(0,0,.30),.05,.6,cup,n=12)],pl); pl.parent=e; return e,u,pl
def squeeze(u,pl,L):
    """L=[(t,angle of the upper handle)], the plunger follows"""
    rk(u,[(t,(0,-a,0)) for t,a in L]); lk(pl,[(t,(0,0,.13+.46*math.sin(a)+.02)) for t,a in L])
def hands(e,u,sl):
    a=fist("fa",sl,1.0); a.scale=(2.3,)*3; a.parent=e; a.location=(1.30,-.02,.64); a.rotation_euler=(PI/2,.9,-.35); b=fist("fb",sl,1.0); b.scale=(2.3,)*3; b.parent=u; b.location=(1.74,-.04,.09); b.rotation_euler=(PI/2,-.5,-.35)
X=400; table(X,"skyw","tabw",z=0)
P8,U8,L8=press("P8"); P8.location=(X,0,1.35); squeeze(U8,L8,[(19.85,1.05),(20.9,1.05),(21.30,.55),(21.9,.34),(22.6,.10)]); hands(P8,U8,"yel")
sb=mk_scoop("vanil",(X,0,3.3),.30); lk(sb,[(20.10,(X,0,3.4)),(20.42,(X,0,1.78)),(20.9,(X,0,1.76)),(21.3,(X,0,1.56))]); sk(sb,[(20.42,1),(20.50,(1.03,1.03,.9)),(20.9,(1.03,1.03,.95)),(21.35,(1.03,1.03,.5))]); visible(sb,[(20.10,21.5)]); snd("squish",20.42,.9); snd("squish",21.25,1.0,pitch=.7)
def drop8(i,x,y,t,w):
    d=lathe("m8",[(.07*w,0),(.06*w,-.3),(.085*w,-.55),(.10*w,-.66),(.05*w,-.74),(.01,-.76)],"vansm",(X+x,y,1.35),n=14); sk(d,[(t,(1,1,.02)),(t+.45,(1,1,1.0))],"QUAD"); lk(d,[(t+.45,(X+x,y,1.35)),(t+.62,(X+x,y,.55))],"QUAD"); visible(d,[(t,t+.66)]); snd("drip",t+.60,.7,pitch=.6)
for i,(x,y,w) in enumerate(((.02,-.18,1.3),(-.18,-.05,1.0),(.20,-.10,1.1),(-.05,-.22,1.2),(.12,.0,1.0),(-.22,-.12,1.2),(.05,-.15,1.3))): drop8(i,x,y,21.35+.16*i,w)
pl=mk_plate("P8p"); pl.location=(X,0,0); pd=ball("pd8",(X,0,.07),.62,"vansm",(1,1,.16),40); sk(pd,[(21.9,(.05,.05,.2)),(22.3,(.75,.75,.7)),(22.85,(1.25,1.2,1))]); visible(pd,[(21.9,B[9])])
closeset([(B[8],B[9]),(B[10],B[12])]); 
for o in kids(P8)+[sb]: pass
vis=[(B[8],B[9])]; visible(P8,vis)
# ========== 9 ice cold ==========
X=450; box("z0",(X,.6,-.06),(9,7,.12),"snowy",0); light("POINT","pl9",(X-1.2,-1.6,2.6),(X,0,0),60,(.75,.88,1),sp(9)); box("z1",(X,2.3,1.6),(9,.2,5),"freez",.02)
for s in(-1,1): box("z2",(X+s*2.1,.5,1.3),(.2,5,4),"freez",.05)
box("z3",(X,2.0,1.15),(4.4,.9,.08),"alu",.01); q=random.Random(8)
for i in range(80): x=q.uniform(-1.9,1.9); y=q.uniform(-1.5,1.9); s=q.uniform(.22,.38); (abs(x)>.58 or y>.6 or y<-.66) and not(x>0 and abs(y)<.35) and box("ic",(X+x,y,s*.45),(s,s,s),"icew",.03,3,rot=(q.uniform(-.3,.3),q.uniform(-.3,.3),q.uniform(0,1.5)))
fm=M2("frst",(.60,.63,.68),.28,0,Metallic=.85); b_=fm.node_tree.nodes["Principled BSDF"]
TF=23.35
for nm,a,b in(("Base Color",(.60,.63,.68,1),(.86,.94,1.0,1)),("Metallic",.85,0.0),("Roughness",.28,.75)):
    for t,v in((TF,a),(24.05,b)): b_.inputs[nm].default_value=v; b_.inputs[nm].keyframe_insert("default_value",frame=1+t*FPS)
P9,U9,L9=press("P9","frst"); squeeze(U9,L9,[(22.85,.0),(24.4,.0)]); lk(P9,[(22.85,(X,0,2.6)),(23.12,(X,0,.03)),(23.20,(X,0,.07)),(23.27,(X,0,.03))],"LINEAR"); snd("ice",23.12,1.2); snd("metal_light",23.13,.6)
def frost(P,anim=True,n=340,sd=4):
    q=random.Random(sd); o_=[]
    for i in range(n):
        a=q.uniform(0,6.28); s=q.uniform(.5,1.25)
        if i<n*.72: z=.03+.60*q.random()**1.6; z=.66-z if i%3 else z; p=(.362*math.cos(a),.362*math.sin(a),z); sc=(.45,1,1); rz=a
        elif i<n*.86: p=(.372*math.cos(a),.372*math.sin(a),.67); sc=(1,1,.6); rz=a
        else: p=(q.uniform(.42,1.0),q.uniform(-.08,.08),.605); sc=(1,1,.5); rz=0
        o=ball("fz",p,.027*s,"snowy",sc,10); o.rotation_euler[2]=rz; o.parent=P; t=TF+.05+.6*q.random()
        if anim: sk(o,[(t,.01),(t+.22,1)]); visible(o,[(t,B[10])])
frost(P9)
for i in range(3): snd("ice",TF+.12+.22*i,.5,pitch=1.3+.1*i)
set_(9)
# ========== 10, 11 perfect strings ==========
X=400; P10,U10,L10=press("P10","snowf" if "snowf" in M else (m_("snowf",(.74,.87,.97),.55) and "snowf")); P10.location=(X,0,1.35); hands(P10,U10,"yel"); squeeze(U10,L10,[(24.42,.95),(24.58,.80),(25.6,.42),(26.75,.12)])
v=[];f=[]; q=random.Random(3)
for r_,n in((.06,4),(.14,8),(.22,13),(.29,16)):
    for i in range(n):
        a=2*PI*i/n+r_*9; k=q.uniform(0,9); tube(v,f,[((r_*(1-.25*u))*math.cos(a)+.05*u*nz(u*2,k),(r_*(1-.25*u))*math.sin(a)+.05*u*nz(u*2,k+5),-1.0*u) for u in[j/16 for j in range(17)]],.021,7)
SG=mesh_("sg",v,f,"nood"); SG.location=(X,0,1.35); TG=24.60; keys(SG,"scale",[(TG,(1,1,.02)),(TG+.38,(1,1,1.22)),(25.5,(1,1,.98)),(26.7,(1,1,.68))]); rk(SG,[(TG,(0,0,0)),(26.75,(0,0,.9))],"LINEAR"); visible(SG,[(TG,B[12])])
p10=mk_plate("P10p"); p10.location=(X,0,0); frost(P10,False); H10=noodles("h10",strands(150,9),.026); H10.location=(X,0,.0); TH=TG+.36
keys(H10,"scale",[(TH,(.30,.30,.10)),(25.0,(.45,.45,.25)),(25.6,(.68,.68,.55)),(26.7,(.90,.90,.90))]); keys(H10,"location",[(TH,(X,0,.055)),(25.6,(X,0,.03)),(26.7,(X,0,0))]); rk(H10,[(TH,(0,0,0)),(26.75,(0,0,1.5))],"LINEAR"); visible(H10,[(TH,B[12])])
c10=mk_core("cc10"); c10.location=(X,0,.0); keys(c10,"scale",[(TH,(.2,.2,.05)),(25.0,(.35,.35,.2)),(25.6,(.60,.60,.5)),(26.7,(.84,.84,.86))]); visible(c10,[(TH,B[12])])
snd("squish",TG+.08,1.0,pitch=.9); snd("squish",25.15,.6,pitch=1.1); snd("squish",25.75,.8,pitch=1.0); snd("squish",26.3,.6,pitch=1.15)
visible(P10,[(B[10],B[12])]); visible(p10,[(B[10],B[12])]); visible(pl,[(B[8],B[9])]); closeset(sp(10,11))
# ========== 12 the children ==========
def kid(name,j,hr,p="jean",s=.74):
    g=figure(name,j,p,hr); eyes(g); g["head"].scale=(1.22,)*3; g["root"].scale=(s,)*3
    for nm,k in(("sm",1),("sd",-1)): v=[];f=[]; tube(v,f,[(x*.036,.1125-.018*x*x,.046+.014*k*x*x-(0 if k>0 else .010)) for x in[-1+i/5 for i in range(11)]],.0052,8); o=mesh_(nm,v,f,"mouth"); o.parent=g["head"]; g[nm]=o
    w=ball("wa",(0,.103,.040),.032,"mouth",(1,.40,.85),16); w.parent=g["head"]; g["wail"]=w; n=ball("ns",(0,.114,.085),.017,"skin",(.8,1,1),12); n.parent=g["head"]; return g
def mood(g,happy,sad,wail): visible(g["sm"],happy); visible(g["sd"],sad); visible(g["wail"],wail)
def ktable(X,z=.62,y=.35): 
    box("kt",(X,y,z-.03),(2.9,.95,.06),"chks",.02); box("kc",(X,y-.47,z-.33),(2.9,.02,.58),"chks",.008); [box("kl",(X+s*1.3,y+u*.35,z/2-.04),(.07,.07,z-.08),"tabw",.01) for s in(-1,1) for u in(-1,1)]
def kroom(X,wall): box("kf",(X,1,-.05),(14,10,.1),"tabw",0); box("kw",(X,3.0,2),(14,.2,8),wall,0)
def longhair(g,m): parent([ball("lh",(0,-.055,.06),.118,m,(1.02,.85,1.35),20)],g["head"])
X=500; kroom(X,"mintw"); ktable(X); KS=[]
for i,(x,c,h_) in enumerate(((-.68,"awr","hair"),(.02,"blue","hair2"),(.70,"pinkf","hair2"))):
    g=kid("K%d"%i,c,h_); put(g,0,X+x,1.02,PI); i==2 and longhair(g,"hair2"); mood(g,[(0,27.95)],[(27.95,B[13])],[]); KS.append(g)
    t=26.75+.07*i; arms(g,[(t,(.30,.10,1.75)),(t+.22,(.34,.10,1.88)),(t+.44,(.30,.10,1.72)),(t+.66,(.34,.10,1.86)),(27.95,(.24,.34,1.10)),(28.4,(.24,.34,1.08))]); look(g,[(27.0,0,0),(27.85,.0,0),(28.1,.35,0),(28.4,.38,0)]); r=g["root"]; lk(r,[(t,(X+x,1.02,0)),(t+.22,(X+x,1.02,.06)),(t+.44,(X+x,1.02,0)),(t+.66,(X+x,1.02,.06)),(t+.88,(X+x,1.02,0))])
D2=guy("D2","yel","jean","hair2",ap="wht"); walk(D2,26.75,27.5,(X-2.3,-.22),(X-1.02,-.22),arms=False,step="step_wood",vol=.8); rk(D2["root"],[(27.5,(0,0,-PI/2)),(27.75,(0,0,-PI/2+.30)),(28.4,(0,0,-PI/2+.30))])
for k_ in("hipL","hipR","knL","knR"): rk(D2[k_],[(27.62,(0,0,0)),(28.4,(0,0,0))])
F2=inst("F2",FOOD,(0,0,0),.4,.21); D2i=[(26.75,X-2.3+.45,-.22,1.02),(27.5,X-1.02+.45,-.22,1.02),(27.78,X-.35,.10,.85),(27.92,X-.02,.28,.632)]; lk(F2,[(t,(x,y,z)) for t,x,y,z in D2i]); snd("china",27.92,1.1); snd("wood_light",27.92,.5)
arms(D2,[(26.75,(.20,.42,.98)),(27.5,(.20,.42,.98)),(27.78,(.18,.52,.90)),(27.95,(.14,.54,.86)),(28.2,(.24,.25,.95))]); look(D2,[(26.75,0,0),(28.4,.2,0)])
set_(12)
# ========== 13 some of them cry ==========
X=550; kroom(X,"mintw"); ktable(X); inst("F3",FOOD,(X,.22,.632),.4,.19)
for i,(x,c,h_) in enumerate(((-.27,"awr","hair"),(.29,"pinkf","hair2"))):
    g=kid("C%d"%i,c,h_); i==1 and longhair(g,"hair2"); put(g,0,X+x,.92,PI-(.12,-.12)[i]); t0=(28.66,28.80)[i]; mood(g,[],[(0,t0)],[(t0,60)])
    look(g,[(28.45,.25,0),(t0,.1,0),(t0+.2,-.28,0),(t0+.5,-.22,.12),(t0+.8,-.28,-.12),(t0+1.1,-.22,.1),(30.1,-.26,0)]); keys(g["wail"],"scale",[(t0+.14*k,(1,1,(.55,1.35)[k%2])) for k in range(11)])
    arms(g,[(28.45,(.24,.34,1.10)),(t0,(.24,.34,1.10)),(t0+.35,(.33,.24,1.42)),(t0+.6,(.35,.22,1.46)),(t0+.85,(.33,.24,1.42)),(30.1,(.35,.22,1.46))])
    for s in(-1,1): jet("tj%d%d"%(i,s),(X+x+s*.040,.92-.105,.74*1.55+.118),(s*.42,-.35,.62),.10,48,.0085,t0+.1,30.1,sp(13),life=.50,r0=.006,floor=.64,stretch=1.5,seed=i*3+s,m="tear")
snd("drip",28.95,.5,pitch=1.3); snd("drip",29.3,.5,pitch=1.4); snd("drip",29.65,.5,pitch=1.3)
set_(13)
# ========== 14 wanted ice cream, got spaghetti ==========
X=600; kroom(X,"pinkw"); ktable(X); g=kid("W","blue","hair2"); put(g,0,X,.92,PI); TP=31.30
mood(g,[(0,TP+.02)],[(TP+.02,60)],[]); look(g,[(30.1,-.30,.0),(30.6,-.36,.06),(31.2,-.34,-.05),(31.5,-.1,0),(31.72,.30,0),(31.95,.30,.0),(32.2,.24,.26),(32.45,.26,-.26),(32.7,.26,.20),(33.0,.34,-.05)]); arms(g,[(30.1,(.22,.34,1.08)),(30.5,(.16,.30,1.20)),(31.3,(.16,.30,1.20)),(31.6,(.28,.34,1.06)),(32.0,(.28,.34,1.05)),(32.25,(.33,.30,1.16)),(32.55,(.28,.34,1.04)),(33.0,(.30,.33,1.08))])
BU=empty("BU",(X+.07,1.15,1.70)); parent([ball("bu",(x,.05,z),r,"bubb",(1,.45,1),22) for x,z,r in((0,0,.27),(-.21,-.04,.19),(.21,-.03,.20),(-.12,.15,.19),(.13,.15,.18),(0,-.14,.20))]+[ball("bv",(.17,-.05,-.36),.055,"bubb",seg=14),ball("bw",(.115,-.10,-.455),.033,"bubb",seg=12)],BU); ci=inst("ci",CONE,(0,-.17,-.20),0,.185); ci.parent=BU
sk(BU,[(30.14,.02),(30.42,1.08),(30.52,1.0),(31.0,1.04),(TP-.06,1.1),(TP+.06,.01)]); rk(ci,[(30.3,(0,-.12,0)),(30.7,(0,.12,0)),(31.1,(0,-.10,0))]); visible(BU,[(30.14,TP+.06)]); snd("bubbles",TP,.6)
for i in range(9): a=2*PI*i/9; o=ball("bp",(0,0,0),.035,"bubb",seg=10); lk(o,[(TP,(X+.15*math.cos(a),1.0,1.72+.15*math.sin(a))),(TP+.28,(X+.52*math.cos(a),.95,1.72+.50*math.sin(a)))]); sk(o,[(TP,1),(TP+.28,.05)]); visible(o,[(TP,TP+.28)])
F4=inst("F4",FOOD,(X,.12,.632),.4,.21); lk(F4,[(31.52,(X+1.5,.12,.632)),(31.80,(X-.03,.12,.632)),(31.90,(X,.12,.632))]); visible(F4,[(31.50,B[15])]); snd("china",31.80,1.0); snd("wood_light",31.56,.4)
for s_t,t in((-1,32.02),(1,32.42)):   # two tears
    o=ball("t14",(0,0,0),.014,"tear",(1,1,1.5),12); lk(o,[(t,(X+s_t*.036,.92-.105,.74*1.55+.10)),(t+.22,(X+s_t*.040,.92-.115,.74*1.55+.045)),(t+.52,(X+s_t*.046,.92-.14,.66))],"QUAD"); sk(o,[(t,.2),(t+.15,1)]); visible(o,[(t,t+.53)])
set_(14)
# ========== 15 never patented ==========
X=650; box("d1",(X,.4,-.06),(7,4,.12),"walnut",.02); box("d2",(X,3.2,2),(12,.2,9),"lilw",0); PP=empty("PP",(X,0,.045)); TW=33.62
v=[];f=[]; W_,H_=.86,1.14; n=12
pg=hf("pg",lambda x,y:.02*math.sin(4*y)*(1 if y>-.3 else .6),-W_/2,W_/2,-H_/2,H_/2,8,16,"sign"); pg.parent=PP; PT=[fold("pt","PATENT",.60,"awR",.004,(0,.34,.035),(0,0,0))]+[box("pl",(0,.18-.10*i,.030),(.62 if i<4 else .4,.018,.004),"inkd",0) for i in range(5)]+[box("pu",(-.18,-.44,.030),(.30,.010,.004),"inkd",0),box("px",(-.02,0,.0),(.001,.001,.001),"inkd",0)]; parent(PT,PP)
lk(PP,[(33.02,(X,0,.045)),(TW,(X,0,.045)),(TW+.18,(X+.03,.05,.22)),(TW+.42,(X+.25,.1,.95)),(34.42,(X+1.3,.3,2.5))]); rk(PP,[(TW,(0,0,0)),(TW+.18,(.35,-.1,.05)),(TW+.42,(.75,-.35,.25)),(34.42,(.9,-1.3,.8))]); snd("paper",TW+.05,1.0); snd("paper",TW+.38,.7)
PE=empty("PE",(X+.72,-.1,.045)); parent([cyl("pe",(0,0,0),.035,.75,"awB",rot=(PI/2,0,0),n=14),cyl("pn",(0,.43,0),.035,.12,"alu",r2=.005,rot=(-PI/2,0,0),n=14)],PE); PE.rotation_euler[2]=.25; lk(PE,[(TW,(X+.72,-.1,.045)),(TW+.5,(X+.95,.05,.045))]); rk(PE,[(TW,(0,0,.25)),(TW+.5,(0,0,-.5))]); snd("wood_light",TW+.3,.4)
q_=inst("fp",FOOD,(X-.85,.55,0),.3,.34)
set_(15)
# ========== 16 shops all over Germany ==========
X=700; box("gr",(X,20,-.08),(80,90,.1),"meadg" if "meadg" in M else (m_("meadg",(.30,.48,.14),.9) and "meadg"),0); box("rd",(X,20,-.04),(3.4,80,.08),"slab3",0); [box("rl",(X+s*1.75,20,.01),(.35,80,.06),"slab1",.01) for s in(-1,1)]
SM=[bake("SM%d"%i,grp("x",shop(w_,a_))) for i,(w_,a_) in enumerate((("shB","awR"),("shA","awB"),("shC","awG"),("shD","awO"),("shE","awP")))]
n=0
for j in range(7):
    for s in(-1,1):
        t=34.48+.155*(n-2) if n>1 else B[16]; y=.2+3.9*j; o=inst("shp%d"%n,SM[(n*2+j)%5],(X+s*2.75,y,0),-s*(PI/2-.55),1.0); n>1 and keys(o,"scale",[(t,(1,1,.01)),(t+.17,(1,1,1.14)),(t+.27,(1,1,.95)),(t+.34,(1,1,1))]); visible(o,[(t,B[17])]); 1<n<12 and snd("wood_heavy" if n<4 else "wood",t+.16,(1.5 if n<5 else 1.1)-.03*n,pitch=.9+.04*(n%5)); n+=1
for i in range(12): inst("tr",RT[i%2],(X+(-1)**i*(7.0+(i%3)),3+3.2*i,0),i,1.15)
set_(16)
# ========== 17 looks like dinner, it's dessert ==========
X=750; table(X,"sunw","chk"); f7=inst("F7",FOOD,(X,0,0),.1,1.0)
kn=empty("KN",(X+1.62,-.1,.04)); parent([box("ka",(0,-.45,0),(.09,.75,.04),"alu",.02),box("kb",(0,.35,0),(.13,.95,.025),"alu",.012)],kn); f8=fork_("F8"); f8.rotation_euler=(-PI/2,0,PI); f8.location=(X-1.62,.72,.04)
cyl("cs",(X-1.5,1.9,.12),.20,.24,"brass",.12,n=28); cyl("cd",(X-1.5,1.9,.75),.09,1.1,"wht",n=20); fl=lathe("fl",[(.01,0),(.055,.06),(.04,.15),(.002,.28)],"flamy",(X-1.5,1.9,1.32),n=12); sk(fl,[(37.2+.13*i,(1,1,(.85,1.2,.95,1.3)[i%4])) for i in range(18)])
TD=38.56
for i,(x,a,t) in enumerate(((.34,.42,TD),(.60,.62,TD+.14))):   # two wafer fans
    w=empty("wf%d"%i); parent([plate("wp",[[(0,-.30)]+[(.44*math.sin(u),.52*math.cos(u)+.0) for u in[-.75+1.5*k/12 for k in range(13)]]],.05,"waf",(0,0,0),.008,rot=(PI/2,0,0))]+[curve("wl",[(0,-.035,-.26),(.42*math.sin(u),-.035,.50*math.cos(u))],.010,"wafd") for u in(-.6,-.3,0,.3,.6)],w); w.rotation_euler=(-.15,a,-.15); z=dome(x,.25)+.34; lk(w,[(t-.24,(X+x+.3,.25,2.7)),(t,(X+x,.25,z-.05)),(t+.08,(X+x,.25,z))],"LINEAR"); visible(w,[(t-.24,B[18])]); snd("squish",t,.8,pitch=1.2)
ch=empty("CH"); parent([ball("cb",(0,0,0),.15,"cherry",seg=24),curve("cs2",crom([(0,0,.13),(.03,0,.30),(.12,0,.46)],6),.014,"lfg")],ch); tc=TD+.30; lk(ch,[(tc-.24,(X-.05,-.08,2.9)),(tc,(X-.05,-.08,dome(0,0)+.30)),(tc+.07,(X-.05,-.08,dome(0,0)+.36)),(tc+.14,(X-.05,-.08,dome(0,0)+.31))],"LINEAR"); visible(ch,[(tc-.24,B[18])]); snd("squish",tc,1.0)
set_(17)
# ========== 18 still fools people ==========
X=0; T18=B[18]; table(0,"skyw"); G8=melting(0,40.0,18,dur=1.9)
for o in list(G8.children): pass
MN=guy("MN","oliv","jean","hair",smile=True); r=MN["root"]; r.scale=(4.1,)*3; r.location=(0,2.15,-4.05); r.rotation_euler=(0,0,PI)
s_=4.1; W2=lambda x,y,z:(-(x)/s_,-(y-2.15)/s_,(z+4.05)/s_)   # world -> the man's own space
F9=fork_("F9"); F9.scale=(1.15,)*3; hp=[(T18,(-.95,-.05,1.42)),(39.62,(-.85,-.10,1.30)),(39.72,(-.85,-.10,1.28)),(40.10,(-.72,.10,2.02)),(40.45,(-.70,.12,2.06)),(41.4,(-.70,.12,2.02))]
arm(MN,"R",[(t,W2(x,y,z)) for t,(x,y,z) in hp]); arm(MN,"L",[(T18,W2(1.35,-.05,.35)),(40.3,W2(1.35,-.05,.35)),(40.62,W2(1.15,.35,1.9)),(41.4,W2(1.15,.35,1.95))])
fl_=[(T18,(-.30,-.15,.62)),(39.62,(-.12,-.15,.62)),(39.72,(-.12,-.15,.64)),(40.10,(.02,.02,1.55)),(40.45,(.03,.02,1.58)),(41.4,(.03,.02,1.55))]; lk(F9,fl_)
F9.rotation_mode="QUATERNION"
for (t,h_),(_,p_) in zip(hp,fl_): F9.rotation_quaternion=(Vector(h_)-Vector(p_)).to_track_quat("Z","Y"); F9.keyframe_insert("rotation_quaternion",frame=1+t*FPS)
nf=noodles("n9",[[((.13+.05*nz(u*3,k_))*math.cos(k_+u*9),.13*math.sin(k_+u*9),-.16+.32*((k_*.618)%1)+.05*math.sin(u*5+k_)) for u in[j/22 for j in range(23)]] for k_ in range(13)]+[[(.10*math.cos(k_*1.3)+.03*nz(u*2,k_),.06*math.sin(k_*1.3),-.05-.55*u*(1+.3*((k_*.37)%1))) for u in[j/22 for j in range(23)]] for k_ in range(8)],.028)
lk(nf,[(39.72,(-.12,-.15,.74)),(40.10,(.02,.02,1.66)),(40.45,(.03,.02,1.64)),(40.72,(.03,.02,1.30)),(40.92,(.03,0,.45))]); sk(nf,[(39.72,.8),(40.1,1),(40.38,(1,1,1.1)),(40.72,(.75,.75,1.9)),(40.92,(1.3,1.3,.4))]); visible(nf,[(39.70,40.93)]); snd("squish",39.72,.7,pitch=.9); snd("squish",40.92,1.0,pitch=.6)
look(MN,[(T18,.22,0),(39.7,.25,0),(40.15,.02,0),(40.5,.05,0),(40.92,.34,0),(41.4,.30,.05)])
E2=[o for o in kids(MN["head"]) if o.name.startswith(("ey","ep"))]; [sk(o,[(40.45,1),(40.62,1.45)]) for o in E2]; sm_=[o for o in kids(MN["head"]) if o.name.startswith("sm")][0]; visible(sm_,[(B[18],40.5)]); oo=ball("oo",(0,.108,.040),.024,"mouth",(1,.4,1.1),14); oo.parent=MN["head"]; visible(oo,[(40.5,60)])
set_(18)
E4=[((.15,-3.9,2.10),(0,-.02,.34),(.0,-3.35,1.95),(0,-.06,.26))]
sh=[(0,*E4[0]),
 (B[1],(50.3,-3.7,2.5),(50,0,.42),(49.9,-3.2,2.15),(50,0,.42)),
 (B[2],(100.5,-3.5,2.3),(100.05,-.3,.55),(100.15,-3.6,2.3),(100.05,-.5,.80)),
 (B[3],(150.4,-3.9,2.9),(150,0,1.65),(149.9,-3.2,2.6),(150,0,1.72)),
 (B[4],(200.4,-3.9,2.6),(200,0,.45),(200.0,-3.3,2.2),(200,-.05,.40)),
 (B[5],(251.4,-3.9,2.7),(250.05,0,.95),(250.6,-3.6,2.3),(250.05,0,.90)),
 (B[6],(300,-3.9,6.2),(300,-.15,0),(300+H0.x+.05,H0.y-2.6,2.6),(300+H0.x,H0.y+.05,.22)),
 (B[7],(350.9,-4.4,1.75),(349.9,1.2,1.15),(350.25,-3.3,1.65),(349.98,1.2,1.20)),
 (B[8],(400.8,-4.4,2.5),(400.30,0,1.20),(400.35,-3.9,1.9),(400.27,0,1.05)),
 (B[9],(450.6,-2.7,1.9),(450.12,0,.42),(450.3,-2.1,1.5),(450.08,0,.34)),
 (B[10],(400.4,-4.3,2.1),(400.25,0,1.12),(400.15,-3.8,1.75),(400.2,0,1.0)),
 (B[11],(399.1,-2.75,1.45),(400,0,.72),(399.6,-2.55,1.55),(400,0,.62)),
 (B[12],(500.5,-2.55,1.55),(499.95,.55,.80),(500.05,-1.95,1.45),(500,.5,.76)),
 (B[13],(550.1,-1.10,1.25),(550.0,.5,.80),(549.95,-.92,1.18),(550,.5,.86)),
 (B[14],(600.3,-1.80,1.45),(600,.5,1.06),(600.03,-1.48,1.38),(600,.5,1.04)),
 (B[15],(650.25,-1.9,1.5),(650,.1,.30),(649.95,-1.75,1.55),(650,.1,.42)),
 (B[16],(700.2,-6.9,2.3),(700,4,1.9),(700.3,-6.6,5.0),(700,5,1.0)),
 (B[17],(750.5,-3.9,2.8),(750,0,.45),(750.0,-3.5,2.3),(750,0,.50)),
 (B[18],(.25,-4.7,2.5),(0,.6,1.38),(.0,-4.2,2.25),(0,.6,1.30)),
]
daylight(((0,.44,1.0),)); light("SUN","SUN",(-4,-6,9),(0,0,0),3.9,(1,.93,.82),[(0,60)],angle=.14)
S.cycles.transparent_max_bounces=32; shots(sh,END); cut_holds(CUT)
LP=lambda n,p:empty(n,p)
finish(END,{"YR":(LP("L0",(300+.05,.62,.35)),(0,0,0)),"MA":(LP("L1",(300+H0.x+.62,H0.y-.02,.28)),(0,0,0)),"PR":(LP("L2",(400.0,-.3,2.55)),(0,0,0))},exposure=-.12)
