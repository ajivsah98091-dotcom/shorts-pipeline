"""04 German chocolate cake was never German. One idea: the cake throws the German flag out, and at the end one lost letter brings the flag back (loop). Shot list: storyboard.md. Helpers partly from ep 03."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import lib3d
from map3d import *
from mathutils import noise
visible=lib3d.visible=visible_j
END=41.8; R=random.Random(4)
CUT=[round(round(x*24)/24,4) for x in(3.25,4.62,6.12,8.25,11.1,12.7,14.42,16.0,18.08,21.2,23.55,24.72,26.42,28.75,30.32,32.42,34.7,37.95,39.5,40.3)]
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
def conifer(k):
    q=random.Random(k); m="con%d"%(k%3+1); return bake("cn%d"%k,grp("cn",[cyl("t",(0,0,.35),.10,.7,"bark",n=8,bev=0)]+[lathe("c",[(.95-.24*i,.55+.72*i),(.90-.24*i,.62+.72*i),(.10,1.75+.72*i)],m,n=11) for i in range(3)]+[lathe("c",[(.30,2.7),(.02,3.6)],m,n=9)]))
CN=[conifer(k) for k in range(3)]
def rtree(k):
    q=random.Random(k); o=[cyl("tr",(0,0,.9),.13,1.8,"bark",.08,n=8,bev=0)]
    for i in range(8): a=q.uniform(0,6.28); r=q.uniform(0,.7); o.append(ball("fo",(r*math.cos(a),r*math.sin(a),2.0+q.uniform(0,1.2)),q.uniform(.5,.75),"foli2" if i%2 else "con3",seg=12))
    return bake("rt%d"%k,grp("t",o))
RT=[rtree(k) for k in range(2)]
def hus(k,wall,roof="tiler",w=2.6,d=3.4,ev=2.3,ri=3.9,timber=True):
    o=[plate("hf",[[(-w/2,0),(w/2,0),(w/2,ev),(0,ri),(-w/2,ev)]],d,wall,(0,d/2,0),.004,rot=(PI/2,0,0))]; a=math.atan2(ri-ev,w/2); l=math.hypot(w/2,ri-ev)+.35
    for s in(-1,1): o.append(box("hr",(s*(w/4+.08),d/2,(ev+ri)/2+.03),(l,d+.4,.14),roof,.02,rot=(0,s*a,0)))
    L=[(x,-.02,z,.55,.05,.7,0) for x,z in((-.72,1.45),(.72,1.45),(0,2.75))]+[(0,-.02,.62,.62,.06,1.24,1)]
    L+=[(x+s*.32,-.035,z,.07,.06,.82,2) for x,z in((-.72,1.45),(.72,1.45),(0,2.75)) for s in(-1,1)]+[(x,-.035,z+s*.40,.72,.06,.07,2) for x,z in((-.72,1.45),(.72,1.45),(0,2.75)) for s in(-1,1)]+[(0,-.03,ev-.02,w,.06,.10,2)]
    L+=[(s*w/2,y,1.4,.05,.6,.75,0) for s in(-1,1) for y in(1.0,2.4)]
    o+=[boxes("hd",L,["glass","redp" if k%2 else "door","dkw" if timber else "wht"],0),box("ch",(.6,d*.6,ri-.1),(.35,.35,.9),"slab3",.01),box("hrg",(0,d/2,ri+.06),(.24,d+.44,.24),roof,.02,rot=(0,PI/4,0))]; return bake("hus%d"%k,grp("h",o))
HU=[hus(0,"plaster"),hus(1,"plaster2",w=3.0,ri=4.2),hus(2,"plaster3",ev=2.7,ri=4.4),hus(3,"plaster",d=4.2,w=2.9)]
CHU=bake("chu",grp("c",[box("n",(0,3.2,1.6),(3,5,3.2),"plaster",.02),*[box("r",(s*.85,3.2,3.85),(2.25,5.3,.14),"tiler",.02,rot=(0,s*.72,0)) for s in(-1,1)],plate("g",[[(-1.5,0),(1.5,0),(0,1.35)]],.2,"plaster",(0,.8,3.2),.004,rot=(PI/2,0,0)),box("tw",(0,.0,3.4),(1.7,1.7,6.8),"plaster",.03),lathe("sp",[(1.3,6.8),(1.25,6.95),(.55,8.6),(.05,11.2)],"con1",n=8),boxes("w",[(0,-.87,5.4,.5,.05,1.0,0),(0,-.87,3.4,.5,.05,.9,0),(0,-.87,.8,.9,.05,1.6,1)],["glass","dkw"],0),cyl("ck",(0,-.88,4.4),.36,.05,"wht",rot=(PI/2,0,0),n=20)]))
def kval(k,L,kind="SINE"): 
    for t,v in L: k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
def flag(name,kind,w,h,loc,t0,t1,par=None,amp=.13):
    """cloth from x=0 to w, waves from t0 to t1"""
    nx,ny=(39,26) if kind=="us" else (24,9); v=[(w*i/nx,0,h*j/ny) for j in range(ny+1) for i in range(nx+1)]; f=[];mi=[]
    for j in range(ny):
        for i in range(nx):
            f.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i))
            if kind=="us": c=i<16 and j>=12; mi.append((1 if (i%3==1 and (j-12)%3==1) else 2) if c else (0 if (j//2)%2==0 else 1))
            else: mi.append(j//3)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me)); [me.materials.append(M[m]) for m in(("redp","wht","bluep") if kind=="us" else ("degold","dered","deblack"))]
    for p,m in zip(me.polygons,mi): p.material_index=m; p.use_smooth=True
    o.location=loc; o.parent=par; o.shape_key_add(name="b"); ks=[o.shape_key_add(name="w%d"%k) for k in range(2)]
    for i,(x,y,z) in enumerate(v): u=x/w; [setattr(k.data[i],"co",(x*.96,amp*w*u**.6*(math.sin if a==0 else math.cos)(u*6),z-.05*h*u*u)) for a,k in enumerate(ks)]
    for a,k in enumerate(ks): kval(k,[(t0+.12*i,(math.sin if a==0 else math.cos)(-i*.9)) for i in range(int((t1-t0)/.12)+2)])
    so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.008*w/.3; return o
M2("degold",(1.0,.58,.02),.55); M2("dered",(.78,.03,.02),.55); M2("deblack",(.02,.02,.022),.55)
# ---------- cake materials ----------
vary("spng",(.20,.085,.032),(.13,.05,.018),9,.95); bump(M["spng"],38,1,.018); vary("fill",(.80,.50,.19),(.66,.36,.11),7,.45); bump(M["fill"],26,.8,.02); M2("flk",(.97,.92,.78),.7); M2("flk2",(.95,.80,.52),.7); M2("pec",(.40,.17,.055),.42,22,.5,.01); M2("choc",(.050,.018,.009),.24,Coat_Weight=.6); M2("chocl",(.060,.021,.010),.22,Coat_Weight=.8)
M2("china_",(.93,.93,.90),.18,Coat_Weight=.8); M2("wallb",(.38,.66,.80),.9); M2("tilew",(.90,.91,.88),.25,Coat_Weight=.4); M2("cocos",(.24,.12,.055),.95,30,1,.02); M2("cocow",(.97,.96,.92),.5); M2("cbox",(.66,.43,.22),.85); M2("cboxi",(.42,.25,.12),.9); M2("mint",(.42,.74,.62),.5); M2("pinkw",(.93,.62,.58),.9); M2("copper",(.80,.32,.14),.25,Metallic=.8); M2("brickr",(.55,.20,.12),.9); M2("brickd",(.44,.15,.09),.9); M2("mortar",(.72,.66,.58),.95)
M2("parch",(.80,.60,.36),.8); M2("teal_",(.03,.36,.38),.4,Coat_Weight=.5); M2("tealw",(.05,.33,.36),.9); M2("peach",(.95,.66,.42),.9); M2("foil",(.93,.80,.42),.3,Metallic=.5); M2("sugar",(.97,.97,.96),.6,Emission_Color=(1,1,1,1),Emission_Strength=.2); M2("smoke",(.80,.80,.80),1); M2("sandt",(.90,.62,.34),.95); M2("mesa",(.74,.28,.12),.95,2,.8,.2); M2("cact",(.10,.36,.12),.7); M2("lwhite",(.97,.95,.88),.4); M2("roadc",(.16,.165,.18),.9,60,.3); M2("yline",(1,.66,.05),.7); M2("inkp",(.10,.09,.10),.8)
M["tabw"]=wood("tabw",(.80,.55,.30),(.64,.40,.19),0); M["plkd"]=wood("plkd",(.40,.23,.12),(.27,.14,.07),2)
# ---------- cake ----------
def strips(L,rnd,l=.075,w=.013):
    """curled coconut flakes: L=[(x,y,z)]"""
    v=[];f=[]
    for x,y,z in L:
        a=rnd.uniform(0,6.28); c=rnd.uniform(.5,1.6); tl=rnd.uniform(-.5,.5); q=l*rnd.uniform(.6,1.2); d=Vector((math.cos(a),math.sin(a),0)); n=Vector((-d.y,d.x,tl)).normalized(); b=len(v)
        for i in range(5):
            u=i/4-.5; p=Vector((x,y,z))+d*q*u+Vector((0,0,q*c*(.25-u*u)*.6+q*u*tl)); v+=[tuple(p-n*w/2),tuple(p+n*w/2)]
            if i: k=b+2*i; f.append((k-2,k-1,k+1,k))
    return v,f
def flakes(name,L,rnd,m="flk",**k): v,f=strips(L,rnd,**k); return mesh_(name,v,f,m)
def pecan():
    e=empty("pc"); P=[ball("p",(0,s*.021,0),.034,"pec",(1.55,.72,.62),14) for s in(-1,1)]+[ball("p",(x,s*.030,.010),.016,"pec",(.8,1.1,.8),8) for x in(-.028,0,.028) for s in(-1,1)]; parent(P,e); return bake("PEC",e)
PEC=pecan()
def disc(name,r,h,m,seed,amp=.018,dome=0,n=72):
    pr=[(r*.55,0),(r-.012,.0),(r+.006,h*.25),(r+.008,h*.7),(r-.012,h),(r*.85,h+dome*.4),(r*.5,h+dome),(.01,h+dome)]; v=[];f=[]
    for k,(q,z) in enumerate(pr):
        for i in range(n):
            a=2*PI*i/n; g=amp*(noise.noise(Vector((3.4*math.cos(a)+seed,3.4*math.sin(a),z*22)))+.7*noise.noise(Vector((11*math.cos(a),11*math.sin(a)+seed,z*40)))); q2=q+g*(1.6 if 2<=k<=4 else 0); v.append((q2*math.cos(a),q2*math.sin(a),z+(.5*g if k>3 else 0)))
    for k in range(len(pr)-1):
        for i in range(n): j=(i+1)%n; f.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    f+=[tuple(range(n))[::-1],tuple((len(pr)-1)*n+i for i in range(n))]; return mesh_(name,v,f,m)
def spg(k):
    e=empty("s"); parent([disc("s",.485,.150,"spng",k*7+1,.010)],e); return bake("SPG%d"%k,e)
def fil(k):
    q=random.Random(k); e=empty("f"); L=[]
    for i in range(150): a=q.uniform(0,6.28); L.append(((.515+q.uniform(-.008,.012))*math.cos(a),(.515+q.uniform(-.008,.012))*math.sin(a),q.uniform(.004,.05)))
    P=[disc("f",.500,.055,"fill",k*5+3,.030),flakes("ff",L,q,"flk2",l=.05)]
    for i in range(14): a=q.uniform(0,6.28); P.append(ball("n",(.512*math.cos(a),.512*math.sin(a),q.uniform(.012,.045)),.020,"pec",(1,1,.8),8))
    parent(P,e); return bake("FIL%d"%k,e)
def ros():
    P=[]; v=[];f=[]; tube(v,f,[(.050*(1-i/44)*math.cos(i*.42),.050*(1-i/44)*math.sin(i*.42),.014+.075*i/44) for i in range(45)],.022,8,.008); P=[mesh_("r",v,f,"choc"),cyl("rb",(0,0,.012),.052,.024,"choc",n=20)]; e=empty("r"); parent(P,e); return bake("ROS",e)
ROS=ros()
def topp(full=True):
    q=random.Random(9); e=empty("t"); L=[]
    for i in range(420): r=.40*math.sqrt(q.random()); a=q.uniform(0,6.28); L.append((r*math.cos(a),r*math.sin(a),.075+.02*(1-(r/.42)**2)+q.uniform(0,.014)))
    P=[disc("t",.500,.065,"fill",2,.030,.022)]
    for i in range(16): a=q.uniform(0,6.28); P.append(ball("n",(.51*math.cos(a),.51*math.sin(a),q.uniform(.012,.05)),.020,"pec",(1,1,.8),8))
    if full:
        P.append(flakes("tf",L,q))
        for i in range(10): a=2*PI*i/10+.15; x,y=.415*math.cos(a),.415*math.sin(a); P+=[inst("rr",ROS,(x,y,.062)),inst("pp",PEC,(x,y,.150),a+PI/2,1.12,.12)]
    parent(P,e); return bake("TOP%d"%full,e)
SPG=[spg(k) for k in range(3)]; FIL=[fil(k) for k in range(2)]; TOP=topp(); TOPB=topp(False)
LAY=[(SPG[0],0),(FIL[0],.148),(SPG[1],.200),(FIL[1],.348),(SPG[2],.400),(TOP,.548)]; CH=.66
def cake(name,loc,s=1.0,rz=0,top=True):
    e=empty(name,loc); e.scale=(s,)*3; q=empty(name+"q"); q.parent=e; q.rotation_euler[2]=rz; P=[inst(name+"p%d"%i,me,(0,0,z)) for i,(me,z) in enumerate(LAY if top is True else LAY[:5]+[(top,.548)])]; parent(P,q); return e,q,P
def squash(q,L,s=1.0): sk(q,[(t,(s*(1+(1-z)*.55),s*(1+(1-z)*.55),s*z)) for t,z in L])
def stand(name,loc,s=1.0,m="china_"): 
    o=lathe(name,[(.27,0),(.28,.012),(.22,.035),(.075,.06),(.055,.12),(.055,.19),(.12,.235),(.58,.250),(.625,.262),(.632,.285),(.612,.290),(.58,.278),(.02,.278)],m,loc,n=64); o.scale=(s,)*3; return o   # the cake stands at .278
def pick(name,kind="de",t0=0,t1=4,w=.32,h=.19,L=.35):
    """flag on a stick, the point of the stick is the origin"""
    e=empty(name); parent([cyl(name+"st",(0,0,L/2),.009,L,"pine",n=10,bev=0),ball(name+"b",(0,0,L),.017,"goldl",seg=10)],e); flag(name+"f",kind,w,h,(.008,0,L-h-.012),t0,t1,e); return e
def burst(t,p,n,v,floor,spans,seed,m="flk",up=1.6,l=.075,w=.016,s=1.0):
    q=random.Random(seed)
    for i in range(n):
        o=flakes("bu",[(0,0,0)],q,m,l=l,w=w); a=q.uniform(0,6.28); r=q.uniform(.2,1)*v; o.scale=(s,)*3; toss(o,t,min(spans[0][1]+.1,t+1.5),(p[0]+.1*math.cos(a),p[1]+.1*math.sin(a),p[2]),(r*math.cos(a),r*math.sin(a),up*q.uniform(.6,1.3)),floor,.15,(q.uniform(-14,14),q.uniform(-14,14),q.uniform(-9,9)),.3,2); visible(o,[(max(t,spans[0][0]),spans[0][1])])
# ---------- letters ----------
_gl={}
def glyph(ch,h,m,depth):
    k=(ch,h,m,depth)
    if k in _gl: return _gl[k]
    if ch=="’":   # a round apostrophe like a small 9: the straight one of the font looks like the letter I when it stands alone
        P=[(.5*math.cos(a),.5*math.sin(a)) for a in[PI*1.42-i*PI*1.42/26 for i in range(27)]]; bz=lambda A,B_,D,n:[((1-t)**2*A[0]+2*t*(1-t)*B_[0]+t*t*D[0],(1-t)**2*A[1]+2*t*(1-t)*B_[1]+t*t*D[1]) for t in[i/n for i in range(1,n+1)]]
        P+=bz((.5,0),(.46,-.86),(-.36,-1.22),12)+bz((-.36,-1.22),(-.02,-.86),P[0],6)[:-1]; q=h*.45/1.72
        o=plate("ap",[[(x*q,y*q) for x,y in P]],depth*1.15,m,(0,0,0),.02*h); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
        for v in me.vertices: x,y,z=v.co; v.co=(x,-z,y+h*1.03-.5*q)
        _gl[k]=(me,q*.98); return _gl[k]
    def raw(c):
        o=text3d("g",c,(0,0,0),1,m,depth/h/1.4,rot=(0,0,0)); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return me
    H=raw("H"); y0=min(v.co.y for v in H.vertices); s=h/(max(v.co.y for v in H.vertices)-y0); me=raw(ch); xs=[v.co.x for v in me.vertices]; c=(min(xs)+max(xs))/2
    for v in me.vertices: x,y,z=v.co; v.co=((x-c)*s,-z*s,(y-y0)*s)
    _gl[k]=(me,(max(xs)-min(xs))*s); return _gl[k]
def word(name,txt,h,m,depth,x=0,gap=.10,space=.45):
    txt=txt.replace("'","’")
    """upright letters, facing the camera, baseline at z 0: list of (object, x of the middle); x = middle of the word"""
    W=[(None,h*space) if c==" " else glyph(c,h,m,depth) for c in txt]; g=h*gap; tot=sum(w for _,w in W)+g*(len(W)-1); p=x-tot/2; o=[]
    for c,(me,w) in zip(txt,W):
        if me: q=inst(name+c,me,(p+w/2,0,0)); o.append(q)
        p+=w+g
    return o
def kitchen(x0,wall="wallb",ty=1.25,low=True,y=2.1):
    """a table top at z 0 with a tiled wall behind, for close pictures"""
    box("kt",(x0,ty/2-1.6,-.06),(9,ty+3.2,.12),"tabw",.02); box("kw",(x0,y+.1,2.5),(12,.2,9),wall,0); L=[]
    for j in range(5):
        for i in range(-13,14): L.append((x0+i*.42+(.21 if j%2 else 0),y-.01,-.75+j*.42,.41,.03,.41,0))
    boxes("ktl",L,["tilew"],.008); box("ks",(x0,y-.05,1.18),(12,.14,.06),"china_",.01)
_seen.update(o.name for o in S.objects)
# ========== 0 HOOK: the cake throws the flag out ==========
kitchen(0); stand("st0",(0,0,0)); C0,Q0,P0=cake("C0",(0,0,.278)); ZT=.278+.63
T1,T2=.96,2.12   # the two throws
squash(Q0,[(0,1),(.10,1),(.16,.93),(.24,1.03),(.34,1),(.52,1),(.80,.80),(T1-.05,.78),(T1+.06,1.17),(T1+.20,.95),(T1+.30,1.02),(1.42,1),(1.48,.92),(1.58,1.03),(1.68,1),(1.76,1),(2.0,.76),(T2-.05,.75),(T2+.06,1.20),(T2+.20,.94),(T2+.32,1.0),(3.2,1)])
rk(Q0,[(0,(0,0,0)),(2.45,(0,0,0)),(2.58,(0,0,.34)),(2.76,(0,0,-.34)),(2.92,(0,0,.28)),(3.06,(0,0,-.2)),(3.19,(0,0,0))])
def fly(o,x,t0,tp,tt,z,v,sp_,lean=0,frm=.16,end=None):
    """falls into the cake at tp, is thrown at tt"""
    lk(o,[(t0,(x,-.05,z+frm)),(tp,(x,-.05,z-.07))],"LINEAR"); zs=[(tp+.08,-.10),(tp+.2,-.06),(tt-.40,-.07),(tt-.12,-.20),(tt-.02,-.21)]
    for t,d in zs: o.location=(x,-.05,z+d); o.keyframe_insert("location",frame=1+t*FPS)
    rk(o,[(t0,(0,lean,-.12)),(tp,(0,lean,-.12)),(tp+.08,(0,lean+.10,-.12)),(tp+.18,(0,lean-.05,-.12)),(tp+.3,(0,lean,-.12)),(tt-.02,(0,lean,-.12))])
    p=[x,-.05,z-.21]; n=0
    for f in range(fr(tt),fr(tt+1.0)):
        u=(f-fr(tt))/FPS; o.location=(p[0]+v[0]*u,p[1]+v[1]*u,p[2]+v[2]*u-4.9*u*u); o.rotation_euler=(sp_[0]*u,lean+sp_[1]*u,-.12+sp_[2]*u); o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
F1=pick("F1"); fly(F1,.02,0,.11,T1,ZT,(2.3,-.5,3.3),(2,7,3)); visible(F1,[(0,2.0)]); F2=pick("F2"); fly(F2,-.02,1.22,1.44,T2,ZT,(-2.3,-.5,3.3),(2,-7,-3),0,1.2); visible(F2,[(1.22,3.1)])
snd("squish",.11,.9); snd("squish",.62,.7,pitch=.8); snd("cloth",T1,1.2,pitch=1.2); snd("squish",T1,1.3,pitch=.7); snd("squish",1.44,.9); snd("squish",1.85,.7,pitch=.8); snd("squish",T2,1.4,pitch=.65); snd("cloth",T2,1.2,pitch=1.1); snd("china",2.58,.35); snd("china",2.78,.35); snd("china",2.94,.3); snd("wood_light",1.85,.35,pitch=1.4)
burst(T1,(0,-.1,ZT),16,1.1,.004,sp(0),1); burst(T2,(0,-.1,ZT),20,1.2,.004,sp(0),2)
def props(x0,s=1):
    q=random.Random(int(x0)+3)
    for x,y in((-.86*s,-.62),(.92*s,-.50)):
        parent([lathe("co",[(.01,-.17),(.10,-.145),(.155,-.08),(.17,0),(.165,.004),(.145,.004),(.13,-.06),(.08,-.115),(.01,-.135)],"cocos",n=30),lathe("ci",[(.146,.005),(.128,-.058),(.079,-.112),(.01,-.132)],"cocow",n=30)],grp("cg",[],(x0+x,y,.165),.4)); 
    for x,y in((-.52,-.88),(-.33,-.72),(-.18,-1.0),(.10,-.80),(.30,-1.02),(.46,-.78)): inst("pe",PEC,(x0+x+q.uniform(-.04,.04),y,.022),q.uniform(0,6),1.25)
props(0)
for x,r,m in((-1.35,.20,"cocow"),(-1.85,.16,"degold"),(1.45,.2,"chocl")): lathe("jr",[(r,0),(r+.01,.02),(r+.01,.52),(r*.8,.58)],m,(x,1.55,0)); lathe("jl",[(r*.86,.58),(r*.9,.60),(r*.9,.70),(r*.3,.73)],"pine",(x,1.55,0))
closeset(sp(0))
# ========== 1 coconut and pecans ==========
X=20; kitchen(X); stand("st1",(X,0,0)); C1,Q1,P1=cake("C1",(X,0,.278),top=TOPB); TC=3.48
squash(Q1,[(3.25,1),(TC,1),(TC+.07,.86),(TC+.17,1.05),(TC+.28,1),(4.62,1)])
q=random.Random(6); L=[]
for i in range(420): r=.36*math.sqrt(q.random()); a=q.uniform(0,6.28); L.append((r*math.cos(a),r*math.sin(a),.012+.03*(1-(r/.42)**2)+q.uniform(0,.014)))
o=flakes("sn",L,q); o.parent=Q1; o.location=(0,0,.548+.07); sk(o,[(TC+.02,(.15,.15,.2)),(TC+.22,(1.05,1.05,1.3)),(TC+.34,(1,1,1))]); visible(o,[(TC+.02,B[2])])
for s in(-1,1):   # two halves, closed until they hit
    e=empty("hc"); parent([lathe("co",[(.01,-.27),(.16,-.23),(.25,-.13),(.275,0),(.265,.004),(.235,.004),(.21,-.10),(.13,-.185),(.01,-.215)],"cocos",n=36),lathe("ci",[(.236,.005),(.208,-.098),(.128,-.183),(.01,-.212)],"cocow",n=36)],e)
    f0=fr(3.25)
    for f in range(f0,fr(4.62)+1):
        t=(f-1)/FPS
        if t<TC: e.location=(X+s*.002,-.02,ZT+.25+3.6*(TC-t)); e.rotation_euler=(0,-s*PI/2,0)
        else: u=t-TC; zz=ZT+.25+1.9*u-4.9*u*u; e.location=(X+s*(.02+1.55*u),-.02-.9*u,zz); e.rotation_euler=(-1.0*u,-s*(PI/2-2.6*u),s*1.5*u)
        e.keyframe_insert("location",frame=f); e.keyframe_insert("rotation_euler",frame=f)
    visible(e,sp(1))
burst(TC,(X,-.05,ZT+.12),34,1.5,.004,sp(1),3,up=2.4)
for i in range(10):
    a=-PI/2+.31+2*PI*((i*3)%10)/10; t=3.74+.078*i; x,y=X+.40*math.cos(a),.40*math.sin(a); o=inst("pn",PEC,(x,y,0),a+PI/2,1.7); z=ZT+.03; lk(o,[(t-.26,(x,y,z+1.5)),(t,(x,y,z)),(t+.05,(x,y,z+.035)),(t+.11,(x,y,z))],"LINEAR"); rk(o,[(t-.26,(2,1,a)),(t,(0,0,a+PI/2))],"LINEAR"); visible(o,[(t-.26,B[2])]); snd("wood_light",t,.5,pitch=1.5+.05*(i%4))
snd("wood_heavy",TC,1.1,pitch=1.3); snd("twig",TC+.01,1.2,pitch=.6); snd("sprinkle",TC+.1,.7)
props(X); closeset(sp(1))
# ========== 2 soft chocolate layers ==========
X=40; kitchen(X); stand("st2",(X,0,0)); C2,Q2,P2=cake("C2",(X,0,.278)); TL=[4.70,4.86,5.02,5.20,5.38,5.62]
for i,(o,(me,z)) in enumerate(zip(P2,LAY)):
    t=TL[i]; lk(o,[(t-.30,(0,0,z+1.9)),(t,(0,0,z))],"QUAD"); 
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.easing="EASE_IN"
    L=[(4.62,1),(t,1)]
    for u in TL[i:]: k=1/(1+.5*(TL.index(u)-i)); L+=[(u+.05,1-.30*k),(u+.13,1+.08*k)]
    L=sorted({round(a,3):b for a,b in L}.items()); L+=[(5.86,.98),(5.98,1)]; sk(o,[(a,(1+(1-b)*.35,1+(1-b)*.35,b)) for a,b in L]); visible(o,[(max(4.62,t-.30),B[3])]); snd("squish" if i%2 else "thud_soft",t,1.0 if i<5 else 1.3,pitch=.9+.05*i)
squash(Q2,[(4.62,1),(5.62,1),(5.70,.86),(5.80,1.06),(5.90,.98),(6.0,1)]); rk(Q2,[(4.62,(0,0,.0)),(6.05,(0,0,.5))])
burst(5.62,(X,-.1,ZT),18,1.1,.004,sp(2),5); props(X); closeset(sp(2))
# ========== 3 the empty box ==========
X=100
def wallroom(x0,wall,y=1.6,floor="floorU",tz=None):
    box("rw",(x0,y+.1,3),(12,.2,8),wall,0); box("rf",(x0,-1,-.05),(12,8,.1),floor,0)
    if tz: boxes("rt",[(x0+i*.30+(.15 if j%2 else 0),y-.01,.10+j*.30,.292,.03,.292,0) for j in range(int(tz/.3)) for i in range(-9,10)],["tilew"],.006); box("rs",(x0,y-.04,tz),(12,.12,.05),"china_",.01)
def window(x,y,z,w,h,col="skyw",m="wht"):
    boxes("wi",[(x,y,z,w,.04,h,1),(x-w/2,y-.03,z,.07,.08,h-.071,0),(x+w/2,y-.03,z,.07,.08,h-.071,0),(x,y-.03,z+h/2,w+.12,.09,.07,0),(x,y-.05,z-h/2,w+.2,.14,.07,0),(x,y-.03,z,.04,.05,h-.08,0),(x,y-.03,z,w-.08,.044,.04,0)],[m,col],0)
M2("skyw",(.55,.80,1),.4,Emission_Color=(.45,.72,1,1),Emission_Strength=.6)
def counter(x0,top="tabw",front="mint",z=.92,y=(.0,.62)):
    box("ct",(x0,sum(y)/2,z-.03),(9,y[1]-y[0]+.1,.06),top,.015); box("cf",(x0,y[0]+.06,(z-.06)/2),(9,.05,z-.06),front,0); boxes("cd",[(x0+(i+.5)*.62,y[0]+.02,(z-.1)/2,.56,.04,z-.2,0) for i in range(-7,7)],[front],.012); [ball("ck",(x0+(i+.5)*.62+(.2 if i%2 else -.2),y[0]-.01,z-.25),.022,"goldl",seg=10) for i in range(-4,4)]
wallroom(X,"wallb",1.6,tz=1.5); counter(X,front="wht"); window(X-1.02,1.56,2.25,.8,1.0)
for i,(m,h) in enumerate((("cocow",.22),("degold",.17),("pinkw",.24),("teal_",.19))): cyl("ja",(X+.70+i*.24,1.45,2.0+h/2),.085,h,m); cyl("jl",(X+.70+i*.24,1.45,2.01+h),.075,.03,"pine")
box("sh",(X+1.1,1.45,1.98),(1.3,.26,.04),"tabw",.008)
BK=guy("BK","pinkw","jean","hair2",("scarf","dered"),ap="wht"); put(BK,0,X,.92,PI); CB=empty("CB"); CB.parent=BK["root"]; w=.46; d=.40; h=.40; T_=.014
parent([box("b",(0,0,-h/2),(w,d,T_),"cbox",.003)]+[box("b",(s*w/2,0,0),(T_,d,h),"cbox",.003) for s in(-1,1)]+[box("b",(0,s*d/2,0),(w,T_,h),"cbox",.003) for s in(-1,1)]+[box("bi",(s*(w/2-.010),0,0),(.004,d-.03,h-.02),"cboxi",0) for s in(-1,1)]+[box("bi",(0,s*(d/2-.010),0),(w-.03,.004,h-.02),"cboxi",0) for s in(-1,1)],CB)
FL=[]
for ax,s in(("x",-1),("x",1),("y",-1),("y",1)):
    e=empty("fl",((s*w/2,0,h/2) if ax=="x" else (0,s*d/2,h/2))); o=box("f",(s*.09,0,0) if ax=="x" else (0,s*.09,0),(.18,d-.02,T_) if ax=="x" else (w-.02,.18,T_),"cbox",.003); o.parent=e; e.parent=CB; FL.append((e,ax,s))
    a0=-.5; e.rotation_mode="XYZ"; i=1 if ax=="x" else 0; g=(s if ax=="x" else -s)
    keys(e,"rotation_euler",[(6.12,g*.9),(6.40,g*.9),(6.62,g*-.35),(6.80,g*-.15),(6.95,g*-.45),(7.10,g*-.1),(7.25,g*-.45),(7.45,g*.5),(7.70,g*.75),(8.2,g*.75)],"SINE",i)
for s,rx in((1,0),(-1,PI)):   # the flag is on both long sides: the one behind hangs upside down, so it is right after the turn
    e=empty("fe",(0,s*(d/2+.010),0)); boxes("bf",[(0,0,z,.27,.006,.055,k) for k,z in enumerate((.055,0,-.055))],["deblack","dered","degold"],0).parent=e; e.rotation_euler=(rx,0,0); e.parent=CB
bx=[(6.12,(0,.46,1.15),0),(6.26,(0,.46,1.17),0),(6.56,(0,.48,1.30),PI),(6.70,(0,.48,1.18),PI),(6.82,(0,.48,1.30),PI),(6.94,(0,.48,1.18),PI),(7.06,(0,.48,1.30),PI),(7.18,(0,.48,1.18),PI),(7.32,(0,.48,1.25),PI),(7.62,(0,.50,1.17),PI*.5-.05),(7.95,(0,.52,1.18),PI*.5+.05),(8.18,(0,.52,1.17),PI*.5)]
lk(CB,[(t,p) for t,p,_ in bx]); rk(CB,[(t,(-a,0,0)) for t,_,a in bx]); hold2(BK,[(t,(p[0],p[1]+.02,p[2])) for t,p,_ in bx],w/2+.055)
look(BK,[(6.12,-.25,0),(6.5,-.25,0),(6.62,-.30,0),(7.3,-.30,0),(7.5,-.05,.0),(7.68,.0,.28),(7.86,.0,-.28),(8.04,.0,.22),(8.18,0,0)])
snd("plastic",6.32,.5,pitch=.6); snd("cloth",6.45,.8)
for t in(6.70,6.94,7.18): snd("card",t,1.0,pitch=.6)
snd("card_slide",7.5,.8,pitch=.7); snd("fist",7.64,.6)
C3,_,_=cake("C3",(X-.62,.30,.92+.278*.36),.36); stand("st3",(X-.62,.30,.92),.36)
closeset(sp(3))
# ========== 4+5 GERMAN: GER falls, MAN stays ==========
X=200; box("sf",(X,1,-.05),(30,14,.1),"cardb",0); box("sw",(X,3.4,4),(30,.2,12),"tealw",0)
HL=.80; WM=word("wm","MAN",HL,"chocl",.34,X); WG_=word("wg","GER",HL,"chocl",.34,X); Y0=-.1
for i,o in enumerate(WM):
    o.location.y=Y0; p=tuple(o.location); t=8.40+.07*i; lk(o,[(8.25,(p[0],p[1],p[2]+1.25-.2*i)),(t,p),(t+.06,(p[0],p[1],.05)),(t+.12,p)],"LINEAR"); snd("wood_heavy",t,.9,pitch=.9+.06*i)
for i,o in enumerate(WG_):
    p=(o.location.x,Y0,HL+.02); t=8.72+.08*i; j=(9.28,9.52,10.06)[i]
    lk(o,[(8.25,(p[0],p[1],p[2]+2.4)),(t-.28,(p[0],p[1],p[2]+2.4)),(t,p),(t+.06,(p[0],p[1],p[2]+.05)),(t+.12,p),(j,p)]+([(j+.12,(p[0],p[1],p[2]+.26)),(j+.36,(p[0],p[1],p[2]+.24)),(j+.46,p)] if i==1 else [(j+.08,(p[0],p[1],p[2]+.11)),(j+.18,p)]),"LINEAR"); snd("wood_heavy",t,.9,pitch=1.0+.06*i); snd("wood",j+(.46 if i==1 else .18),.7)
    t=10.36; vx,vz,g3=((-3.6,5.6,(1.5,-4,-2)),(.15,8.6,(-5,.5,1)),(3.6,5.9,(1.5,4,2)))[i]; snd("wood",t+.04*i,1.0,pitch=.9+.1*i)
    for f in range(fr(t),fr(11.083)+1): u=(f-fr(t))/FPS; o.location=(p[0]+vx*u,Y0-1.0*u,p[2]+vz*u-4.9*u*u); o.rotation_euler=tuple(a*u for a in g3); o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o); visible(o,sp(4))
def tophat(g,m="blck"): e=empty("TH",(0,-.01,.17)); parent([lathe("h1",[(.185,.0),(.19,.012),(.122,.018),(.118,.05),(.122,.24),(.02,.246)],m,sy=1.08),lathe("h2",[(.1215,.03),(.1225,.065)],"dered",sy=1.08)],e); e.parent=g["head"]; return e
def sam(n): g=guy(n,"brwn","blck","hair"); coat(g,"brwn",.62); parent([box("sh",(0,.112,1.30),(.10,.03,.24),"wht",.01),box("bw",(0,.128,1.42),(.13,.03,.05),"dered",.012),ball("b1",(-.045,.13,1.12),.014,"goldl",seg=8),ball("b1",(.045,.13,1.12),.014,"goldl",seg=8)],g["root"]); parent([ball("sb",(s*.088,.012,.055),.030,"hair",(.5,1.1,1.6),12) for s in(-1,1)],g["head"]); return g
SA=sam("SA"); HA=tophat(SA); r=SA["root"]; r.rotation_euler=(0,0,PI); SZ=1.62; r.scale=(SZ,)*3; up=.0
lk(r,[(8.25,(X,.72,-1.75)),(9.50,(X,.72,-1.75)),(9.64,(X,.72,-1.24)),(9.88,(X,.72,-1.26)),(10.0,(X,.72,-1.75)),(10.36,(X,.72,-1.75)),(10.56,(X,.72,-.40)),(10.70,(X,.72,-.58)),(10.84,(X,.72,-.52)),(12.7,(X,.72,-.52))]); visible(r,[(9.48,B[6])])
hh=(.13,.14,1.90)
arms(SA,[(8.25,(.42,.25,1.55)),(10.34,(.42,.25,1.55)),(10.56,(.42,.25,1.66)),(10.95,(.40,.30,1.50)),(11.0,(.40,.32,1.45))]); 
arm(SA,"L",[(11.10,(-.36,.44,.92)),(12.66,(-.36,.44,.92))]); arm(SA,"R",[(11.10,(.36,.44,.92)),(11.28,(.17,.10,1.80)),(11.40,(.17,.10,1.80)),(11.62,(.36,.16,1.88)),(11.80,(.34,.16,1.86)),(12.05,(.36,.16,1.88)),(12.34,(.17,.10,1.80)),(12.45,(.17,.10,1.80)),(12.64,(.34,.42,.98))])
lk(HA,[(8.25,(0,-.01,.17)),(11.40,(0,-.01,.17)),(11.62,(.22,.05,.30)),(11.80,(.20,.05,.28)),(12.05,(.22,.05,.30)),(12.34,(0,-.01,.17))]); rk(HA,[(11.40,(0,0,0)),(11.62,(-.2,.45,0)),(12.05,(-.2,.45,0)),(12.34,(0,0,0))])
look(SA,[(10.3,0,0),(11.4,0,0),(11.64,-.30,0),(11.95,-.26,.1),(12.2,0,0),(12.6,0,-.1)])
snd("cloth",10.42,.9); snd("wood",10.60,.7); snd("cloth",11.30,.5); snd("cloth",11.52,.6); snd("cloth",12.30,.5)
for x,y,s in((-1.9,1.7,.62),(-2.5,1.5,.5),(2.0,1.6,.6),(1.95,1.62,.45),(2.6,1.9,.55)): box("cr",(X+x,y,s/2+(.62 if s==.45 else 0)),(s,s,s),"plkd",.02); boxes("cs",[(X+x,y-s/2-.01,s*.12+(.62 if s==.45 else 0),s,.03,s*.13,0),(X+x,y-s/2-.01,s*.88+(.62 if s==.45 else 0),s,.03,s*.13,0)],["tabw"],.004)
closeset(sp(4,5))
# ========== 6 the kettle, 1852 ==========
X=300; box("wf",(X,0,-.05),(14,10,.1),"floorG",0); L=[]; q=random.Random(2)
for j in range(34):
    for i in range(-11,12): L.append((X+i*.42+(.21 if j%2 else 0),2.3,.09+j*.18,.40,.12,.165,q.randrange(2)))
boxes("wb",L,["brickr","brickd"],.006); box("wm",(X,2.36,3),(12,.12,6.4),"mortar",0); window(X+.95,2.22,2.45,.95,1.25,m="dkw"); box("bm",(X,2.1,3.75),(12,.25,.28),"dkw",.02)
KZ=.42
def kettle(x0,z,s=1.0,fire=True):
    e=grp("KT",[lathe("k1",[(.02,0),(.30,.03),(.46,.17),(.52,.36),(.50,.50),(.55,.53),(.565,.56),(.545,.57),(.49,.545),(.50,.37),(.44,.20),(.30,.06),(.02,.04)],"copper",n=64)]+[curve("kh",[(sx*.55,-.10,.47),(sx*.66,-.09,.50),(sx*.68,0,.50),(sx*.66,.09,.50),(sx*.55,.10,.47)],.018,"iron") for sx in(-1,1)],(x0,0,z)); e.scale=(s,)*3; return e
def swirl(name,loc,r,t0,t1,turns,m="chocl"):
    """liquid chocolate with a spiral that turns"""
    n=90;k=26; v=[(0,0,0)];f=[]
    for j in range(1,k+1):
        for i in range(n): a=2*PI*i/n; q_=j/k; v.append((r*q_*math.cos(a),r*q_*math.sin(a),.020*math.sin(3*a+q_*13)*q_**.6*(1-q_**6)-.05*(1-q_)**2))
    f=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+(j-1)*n+i,1+j*n+i,1+j*n+(i+1)%n,1+(j-1)*n+(i+1)%n) for j in range(1,k) for i in range(n)]; o=mesh_(name,v,f,m); o.location=loc; keys(o,"rotation_euler",[(t0,(0,0,0)),(t1,(0,0,-turns*2*PI))],"LINEAR"); return o
box("hs",(X,.25,KZ/2),(1.7,1.0,KZ),"slab1",.03); boxes("hb",[(X,-.27,KZ-.06,1.72,.05,.10,1),(X,-.262,.17,.66,.02,.26,0)],["hole" if "hole" in M else "blck","slab3"],.004)
for i,(x,s) in enumerate(((-.2,1),(0,1.35),(.18,.9))):
    o=lathe("fl",[(.02,0),(.075,.05),(.06,.12),(.02,.20),(.002,.25)],"flamy",(X+x,-.30,.05),n=12,sy=.3); sk(o,[(12.6+.11*k,(s,s,s*(.75+.4*((k*7+i*3)%5)/4))) for k in range(17)])
kettle(X,KZ); LQ=swirl("lq",(X,0,KZ+.47),.50,12.6,14.5,1.35); LQ.location.y=0
S6=sam("S6"); H6=tophat(S6); put(S6,0,X,.98,PI,z=.12); box("stp",(X,1.0,.06),(1.0,.6,.12),"tabw",.01)
PD=empty("PD"); parent([cyl("pd",(0,0,.36),.017,.86,"pine",n=12),box("pb",(0,0,-.10),(.15,.025,.24),"pine",.01)],PD); PD.parent=S6["root"]
L=[];K_=[]
for i in range(16): t=12.66+.12*i; a=t*4.4; L.append((t,(.21+.08*math.cos(a),.60+.09*math.sin(a),1.36))); K_.append((t,(.24*math.cos(a),.98+.0+.22*math.sin(a),.72)))
arm(S6,"R",L)
for (t,h_),(_,b_) in zip(L,K_):   # the paddle joins hand and chocolate
    d_=Vector(h_)-Vector(b_); PD.location=b_; PD.rotation_mode="QUATERNION"; PD.rotation_quaternion=d_.to_track_quat("Z","Y"); PD.keyframe_insert("location",frame=1+t*FPS); PD.keyframe_insert("rotation_quaternion",frame=1+t*FPS)
SC=empty("SC"); parent([lathe("sc",[(.01,-.03),(.07,-.02),(.10,.03),(.105,.07),(.098,.07),(.085,.03),(.05,.0),(.01,-.01)],"tin_" if "tin_" in M else "steel_",n=28),ball("sg",(0,0,.045),.086,"sugar",(1,1,.55),18)],SC); SC.parent=S6["root"]
lp=[(12.7,(-.36,.60,1.42),0),(12.95,(-.34,.72,1.50),0),(13.20,(-.34,.80,1.42),1.25),(14.0,(-.34,.80,1.44),1.55),(14.4,(-.34,.80,1.42),1.6)]
arm(S6,"L",[(t,(p[0]-.09,p[1]-.06,p[2]-.01)) for t,p,_ in lp]); lk(SC,[(t,p) for t,p,_ in lp]); rk(SC,[(t,(0,a,0)) for t,_,a in lp])
jet("su",(X+.25,.98-.80,1.52),(-.12,-.05,-.15),.12,900,.0085,13.15,14.3,sp(6),life=.42,r0=.045,floor=KZ+.46,stretch=1.2,m="sugar")
look(S6,[(12.7,-.42,0),(13.2,-.42,.15),(14.4,-.42,.1)])
snd("stream",12.7,.5,dur=1.7,pitch=.7); snd("fire_near",12.7,.5,dur=1.7); snd("sprinkle",13.2,1.0,pitch=.9); snd("sprinkle",13.75,.9); snd("wood_light",12.95,.5,pitch=.8); snd("wood_light",13.62,.4,pitch=.8)
for x,y in((-1.35,1.2),(-1.75,.7)): lathe("sk",[(.02,0),(.27,.03),(.31,.22),(.27,.50),(.14,.60),(.17,.68),(.02,.66)],"apr",(X+x,y,0),n=24)
box("tb",(X+1.45,1.0,.78),(.95,.7,.06),"tabw",.01); [box("tl",(X+1.45+a*.4,1.0+b*.28,.38),(.07,.07,.76),"tabw",.004) for a in(-1,1) for b in(-1,1)]
for i in range(5): box("br",(X+1.3+.03*(i%2),.95,.84+.055*i),(.42,.22,.05),"chocl",.01)
closeset(sp(6))
# ========== 7 the mould ==========
X=350; box("t7",(X,.4,-.06),(8,4.4,.12),"tabw",.02); box("w7",(X,3.4,1.5),(12,.2,9),"tealw",0)
BW,BD,BH=.62,.98,.10
def bar(name,m="chocl",w=BW,d=BD,h=BH,nx=3,ny=5):
    e=empty(name); L=[(0,0,h*.28,w,d,h*.56,0)]; cx,cy=w/nx,d/ny; P=[boxes(name+"b",L,[m],.012)]
    v=[];f=[]
    for i in range(nx):
        for j in range(ny):
            x,y=(-w/2+cx*(i+.5)),(-d/2+cy*(j+.5)); a,b=cx*.46,cy*.46; c,g=cx*.36,cy*.36; k=len(v); v+=[(x-a,y-b,h*.55),(x+a,y-b,h*.55),(x+a,y+b,h*.55),(x-a,y+b,h*.55),(x-c,y-g,h),(x+c,y-g,h),(x+c,y+g,h),(x-c,y+g,h)]; f+=[tuple(k+q_ for q_ in F_) for F_ in((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))]
    me=bpy.data.meshes.new(name+"s"); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name+"s",me),m); b_=o.modifiers.new("b","BEVEL"); b_.width=.006; b_.segments=2; P.append(o); parent(P,e); return e
MO=empty("MO",(X,0,0)); parent([box("m0",(0,0,.012),(BW+.14,BD+.14,.024),"steel_",.006)]+[box("m1",(s*(BW/2+.045),0,.08),(.05,BD+.038,.16),"steel_",.01) for s in(-1,1)]+[box("m2",(0,s*(BD/2+.045),.08),(BW+.14,.05,.16),"steel_",.01) for s in(-1,1)],MO)
o=box("lv",(X,0,.02),(BW,BD,.02),"chocl",.004); keys(o,"scale",[(14.5,(.35,.25,1)),(14.72,(1,.75,1.6)),(14.9,(1,1,3)),(15.25,(1,1,6.2))],"SINE"); keys(o,"location",[(14.5,(X,.1,.03)),(14.9,(X,0,.05)),(15.25,(X,0,.075))]); visible(o,[(14.42,15.42)])
ST=lathe("st7",[(.050,-1.0),(.036,-.6),(.030,0)],"chocl",(X,.12,1.05),n=20); keys(ST,"scale",[(14.42,(1,1,.98)),(15.10,(.9,.9,.98)),(15.22,(.3,.3,.98))]); visible(ST,[(14.42,15.23)]); lk(ST,[(14.42,(X-.12,.12,1.05)),(14.75,(X+.12,.05,1.05)),(15.1,(X-.05,.15,1.05))])
LD=empty("LD"); parent([lathe("ld",[(.01,-.10),(.10,-.085),(.155,-.02),(.165,.05),(.155,.05),(.14,-.015),(.09,-.07),(.01,-.085)],"copper",n=32),cyl("lc",(0,0,.02),.148,.01,"chocl",bev=0),cyl("lh",(.55,0,.12),.014,.85,"iron",rot=(0,1.33,0),n=12)],LD); lk(LD,[(14.42,(X+.02,.12,1.08)),(14.75,(X+.26,.05,1.08)),(15.1,(X+.09,.15,1.08)),(15.30,(X+.35,.15,1.3)),(15.62,(X+1.6,.15,1.9))]); rk(LD,[(14.42,(0,-.75,0)),(15.1,(0,-1.0,0)),(15.25,(0,-.1,0))])
B7=bar("B7"); lk(B7,[(15.38,(X,0,.03)),(15.42,(X,0,.03)),(15.62,(X,-.10,.92)),(15.74,(X,-.12,.86)),(15.94,(X,-.13,.88))]); rk(B7,[(15.42,(0,0,0)),(15.62,(1.02,0,.10)),(15.94,(.98,0,-.06))]); visible(B7,[(15.38,B[8])])
snd("pour",14.42,1.0,dur=.8,pitch=.7); snd("squish",14.9,.5,pitch=.7); snd("metal_light",15.40,.9); snd("wood_light",15.46,.9); snd("metal",15.28,.4)
closeset(sp(7))
# ========== 8 the company ==========
X=400; box("fg",(X,4,-.05),(60,40,.1),"groundc",0); L=[]; q=random.Random(5); fy=3.0
boxes("fc",[(X,fy+2.5,2.6,8.4,5,5.2,0),(X,fy-.03,5.25,8.7,.2,.22,1),(X,fy-.03,2.75,8.5,.12,.12,1),(X,fy-.02,.15,8.5,.12,.3,1)],["brickr","tilew"],0)
for z in range(28): L+=[(X-4.2+.30+i*.60+(.3 if z%2 else 0),fy-.012,.10+z*.185,.58,.03,.165,q.randrange(2)) for i in range(14)]
boxes("fb",L,["brickr","brickd"],0)
for x in(-3.2,-1.9,1.9,3.2):
    for z in(1.45,3.95): window(X+x,fy-.06,z,.85,1.35)
window(X,fy-.06,3.95,.95,1.35); boxes("fd",[(X,fy-.05,1.15,1.7,.08,2.3,1),(X,fy-.09,2.36,2.0,.12,.14,0)],["tilew","deblack"],0); [parent([box("dl",(s*.42,0,1.13),(.84,.05,2.24),"teal_",.01)],grp("dg",[],(X+s*.86,fy-.12,0),0)) for s in()]
for s in(-1,1): e=empty("dr",(X+s*.86,fy-.10,0)); parent([box("dl",(-s*.42,0,1.13),(.84,.05,2.24),"teal_",.01),box("dx",(-s*.42,-.03,1.13),(.84,.03,.10),"dkw",0)],e); rk(e,[(16.0,(0,0,s*1.0)),(16.25,(0,0,s*1.9)),(17,(0,0,s*1.95))])
def chimney(x,y,h): lathe("ch",[(.55,0),(.40,h-.4),(.48,h-.35),(.48,h),(.3,h)],"brickd",(x,y,5),n=28)
chimney(X+2.6,fy+1.6,3.6)
for i in range(9):
    o=ball("puf",(X+2.6,fy+1.6,8.7),.42,"smoke",(1.1,1,.9),14); t0=15.6+.32*i-1.6
    ks=[(max(16.0,t0),0)] ; f0=fr(max(16.0,t0)); 
    for f in range(f0,fr(18.08),3): u=(f-1)/FPS-t0; o.location=(X+2.6+.55*u,fy+1.6,8.6+1.0*u); s=.55+.45*u; o.scale=(s,)*3; o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
    visible(o,[(max(16.0,t0),B[9])])
cyl("fp",(X-1.62,fy-.9,1.95),.04,3.9,"wht",n=12); ball("fpb",(X-1.62,fy-.9,3.94),.09,"goldl"); flag("USF","us",1.35,.85,(X-1.59,fy-.9,2.98),16.0,18.1)
W8=guy("W8","aww","jean","hair",("cap","brwn"),ap="wht"); CT=empty("CT"); parent([box("c0",(0,0,.42),(1.05,1.25,.08),"tabw",.01),box("c1",(-.28,-.2,.68),(.46,.52,.44),"plkd",.015),box("c2",(.26,-.2,.68),(.46,.52,.44),"plkd",.015),box("c3",(0,.30,.68),(.60,.42,.44),"plkd",.015),box("c4",(0,-.15,1.09),(.50,.48,.38),"plkd",.015),*[box("cs",(x,-.47,z),(.46,.03,.06),"tabw",.003) for x in(-.28,.26) for z in(.52,.84)],*[box("cs",(0,-.40,z),(.50,.03,.06),"tabw",.003) for z in(.96,1.22)]],CT)
for s in(-1,1):
    CT_=empty("wh",(s*.56,-.15,.30)); parent([curve("ri",[(0,.29*math.cos(a),.29*math.sin(a)) for a in[2*PI*i/28 for i in range(28)]],.028,"dkw",True)]+[box("sp",(0,0,0),(.025,.03,.56),"dkw",0,rot=(a,0,0)) for a in(0,PI/3,2*PI/3)],CT_); CT_.parent=CT; keys(CT_,"rotation_euler",[(16.0,(0,0,0)),(18.1,(9.2,0,0))],"LINEAR")
box("ch",(0,.98,.92),(.9,.05,.05),"pine",.01).parent=CT; [box("ch2",(s*.42,.75,.70),(.05,.60,.05),"pine",.01,rot=(.75,0,0)) for s in()]
for s in(-1,1): curve("ch3",[(s*.42,.55,.46),(s*.42,.98,.92)],.022,"pine").parent=CT
walk(W8,16.0,18.06,(X+.1,3.25),(X+.1,.55),arms=False,step="step_stone",vol=.8); arms(W8,[(16.0,(.25,.38,.98)),(18.0,(.25,.38,.98))])
lk(CT,[(16.0,(X+.1,3.25-1.38,0)),(18.02,(X+.1,.60-1.38,0))],"LINEAR")
snd("wood_heavy",16.02,.7); snd("machine",16.05,.5,dur=2.0,pitch=.6); snd("wood",16.6,.5); snd("wood",17.3,.5)
for x,y,k in((-3.9,1.2,0),(4.4,1.6,1)): inst("tr",RT[k],(X+x,y,0),0,1.1)
closeset(sp(8))
# ========== 9 the name ==========
X=500; box("t9",(X,.4,-.06),(8,5,.12),"tabw",.02); box("w9",(X,3.6,1.5),(12,.2,9),"mint",0)
WW_,WD=1.34,.74; B9=bar("B9",w=1.18,d=.60,h=.10,nx=5,ny=3); B9.location=(X,0,.012)
box("pp",(X,0,.006),(WW_,WD,.008),"parch",.002)
Z9=.125
for s,t in((-1,18.22),(1,18.55)):   # the paper folds over from the back and from the front
    e=empty("fo",(X,s*WD/2,.012)); e.rotation_euler=(0,0,0); o=box("fp",(0,s*.36,0),(WW_,.72,.006),"parch",.002); o.parent=e; h_=Z9+(.006 if s>0 else 0)
    f0,f1=fr(t),fr(t+.32); rk(e,[(18.08,(s*.25,0,0)),(t,(s*.25,0,0)),(t+.30,(s*(PI-.0),0,0))]); lk(e,[(18.08,(X,s*WD/2,.012)),(t,(X,s*WD/2,.012)),(t+.30,(X,s*(WD/2-.005),h_))]); snd("paper",t+.12,1.1,pitch=.9)
o=box("sd",(X,0,.062),(WW_-.02,WD-.02,.115),"parch",.012); visible(o,[(18.86,B[10])])
o=box("bd",(X,0,Z9+.012),(WW_+.004,.60,.004),"creaml",0); lk(o,[(18.9,(X,-1.3,Z9+.012)),(18.96,(X,-1.3,Z9+.012)),(19.18,(X,0,Z9+.012))]); visible(o,[(18.94,B[10])]); snd("paper",19.05,.8)
for i,y in enumerate((-.275,.275)): o=box("bl",(0,y,.003),(WW_+.004,.035,.003),"dered",0); o.parent=[x for x in S.objects if x.name.startswith("bd")][-1]; visible(o,[(18.94,B[10])])
def flat(name,txt,h,m,x,y,z,t,gap=.10):
    for o in word(name,txt,h,m,.004,0,gap): p=o.location.x; o.location=(X+x+p,y,z); o.rotation_euler=(-PI/2,0,0); visible(o,[(t,B[10])])
flat("n1","GERMAN'S",.168,"dered",0,-.005,Z9+.018,19.56); flat("n2","SWEET CHOCOLATE",.080,"choc",0,-.185,Z9+.018,20.26,.12)
def stamp(name,w,d,y,t,t_in,t_out):
    e=empty(name); parent([box("s1",(0,0,.05),(w,d,.10),"dkw",.012),box("s2",(0,0,.008),(w-.03,d-.03,.016),"dered",.004),lathe("s3",[(.07,.10),(.05,.16),(.04,.26),(.075,.33),(.06,.40),(.01,.42)],"tabw",n=24)],e); hd=hand(name+"h","brwn"); hd.parent=e; hd.location=(.0,0,.36); hd.rotation_euler=(0,-.25,.5)
    z=Z9+.02; L=[(t_in,(X+1.6,y-.5,1.3)),(t-.16,(X,y-.02,.62)),(t,(X,y,z)),(t+.10,(X,y,z)),(t+.30,(X+.08,y-.02,.68)),(t_out,(X+1.7,y-.6,1.4))]; lk(e,L); visible(e,[(t_in,t_out)]); snd("wood_heavy",t,1.5,pitch=.9); snd("cloth",t_in+.08,.4)
stamp("S1",1.20,.27,.08,19.50,19.12,19.98); stamp("S2",1.16,.15,-.14,20.20,19.86,20.72)
for x,y,r in((-.95,.75,.4),(.98,.85,-.3)): b=bar("bx",w=.6,d=.34,h=.08,nx=4,ny=2); b.location=(X+x,y,.0); b.rotation_euler=(0,0,r)
closeset(sp(9))
# ========== 10+11 Dallas ==========
X=600; wallroom(X,"pinkw",1.7,"tilew",1.35); counter(X,"china_","mint"); window(X+.62,1.66,2.25,.9,1.05)
for s in(-1,1): parent([lathe("cu",[(.13,-.55),(.10,-.1),(.05,.45)],"degold",(k*.11,0,0),n=14,sy=.35) for k in(-1,0,1)],grp("cug",[],(X+.62+s*.48,1.56,2.28)))
box("fr",(X-1.12,1.32,1.02),(.80,.66,2.04),"mint",.09,6); box("fr2",(X-1.12,.985,1.45),(.76,.02,.02),"steel_",.004); cyl("frh",(X-.82,.96,1.12),.018,.34,"steel_"); cyl("frh",(X-.82,.96,1.66),.018,.20,"steel_")
cyl("ck",(X-.18,1.62,2.45),.19,.05,"wht",rot=(PI/2,0,0)); [box("ckh",(X-.18+dx,1.585,2.45+dz),(w_,.012,h_),"deblack",0) for dx,dz,w_,h_ in((0,.055,.016,.13),(.04,0,.10,.016))]
HW=guy("HW","dered","jean","hair2",ap="wht",s="dered"); put(HW,0,X,.95,PI); parent([ball("bn",(0,-.12,.17),.062,"hair2",seg=16),lathe("bnd",[(.1155,.165),(.1165,.180),(.1125,.195)],"wht",sy=1.03,n=40)],HW["head"])
BO=grp("BO",[lathe("bo",[(.09,0),(.095,.012),(.16,.05),(.225,.14),(.245,.215),(.255,.22),(.25,.23),(.23,.215),(.205,.13),(.14,.05),(.02,.035)],"cocow",n=56),lathe("bo2",[(.206,.098),(.226,.135)],"teal_",n=56)],(X-.03,.27,.92)); BA=swirl("ba",(X-.03,.27,.92+.150),.212,21.1,23.6,2.0,"fill")
SPN=empty("SPN"); parent([cyl("sp",(0,0,.16),.012,.38,"pine",n=10),ball("sp2",(0,0,-.05),.038,"pine",(1,.4,1.5),14)],SPN); SPN.parent=HW["root"]; L=[];K_=[]
for i in range(22): t=21.15+.115*i; a=t*5.2; L.append((t,(.17+.06*math.cos(a),.50+.06*math.sin(a),1.36))); K_.append((t,(.05+.10*math.cos(a),.68+.10*math.sin(a),1.08)))
ARMR=L
for (t,h_),(_,b_) in zip(L,K_): d_=Vector(h_)-Vector(b_); SPN.location=b_; SPN.rotation_mode="QUATERNION"; SPN.rotation_quaternion=d_.to_track_quat("Z","Y"); SPN.keyframe_insert("location",frame=1+t*FPS); SPN.keyframe_insert("rotation_quaternion",frame=1+t*FPS)
BB=empty("BB"); parent([box("bb",(0,0,.055),(.17,.030,.18),"parch",.004),box("bb2",(0,0,.055),(.174,.034,.08),"dered",.004),box("bb3",(0,0,-.085),(.155,.022,.12),"chocl",.004)],BB); BB.parent=HW["root"]
bp=[(21.2,(-.14,.60,1.34)),(21.55,(-.10,.64,1.30)),(21.68,(-.10,.64,1.35)),(22.1,(-.10,.64,1.31)),(22.2,(-.10,.64,1.36)),(22.72,(-.10,.64,1.31)),(22.82,(-.10,.64,1.36)),(23.3,(-.10,.64,1.31)),(23.49,(-.10,.64,1.35))]
lk(BB,bp); rk(BB,[(t,(.12,.35+.12*(i%2),0)) for i,(t,_) in enumerate(bp)])
for i,t0 in enumerate((21.58,22.12,22.74,23.24)):
    o=box("cc",(0,0,0),(.066,.056,.026),"chocl",.006); x0,z0=X+.10,1.30
    lk(o,[(t0,(x0,.31,z0)),(t0+.22,(x0-.03,.29,1.085)),(t0+.34,(x0-.05,.28,1.055)),(min(t0+.95,23.49),(x0-.12,.22,1.03))],"LINEAR"); rk(o,[(t0,(0,0,0)),(t0+.22,(1.4,.8,0))]); visible(o,[(t0,min(t0+.95,B[11]))]); snd("squish",t0+.22,.9,pitch=1.2); snd("twig",t0,.5,pitch=1.3)
snd("wood_light",21.45,.4); snd("wood_light",22.45,.4); snd("wood_light",23.05,.4)
[visible(o,sp(10)) for o in(BO,BA,SPN,BB)]
C11=empty("C11"); e,q11,_=cake("C11c",(0,0,.278*.44),.44); e.parent=C11; o=stand("st11",(0,0,0),.44); o.parent=C11; C11.parent=HW["root"]
kp=[(23.55,(0,.44,1.22)),(23.70,(0,.48,1.22)),(23.98,(0,.62,.92)),(24.72,(0,.62,.92))]; lk(C11,kp); visible(C11,sp(11)); squash(q11,[(23.55,1),(23.98,1),(24.06,.86),(24.16,1.06),(24.28,.98),(24.38,1)])
H11=[(t,(p[0],p[1]-.0,p[2]+.13)) for t,p in kp[:3]]; X_=[(t,ik("R",(.30,p[1]-.06,p[2]))) for t,p in H11]+[(24.12,ik("R",(.31,.55,1.06))),(24.34,ik("R",(.10,.36,1.40))),(24.42,ik("R",(.06,.36,1.40))),(24.52,ik("R",(.12,.36,1.40))),(24.60,ik("R",(.06,.36,1.40)))]
Y_=[(t,ik("L",(-.30,p[1]-.06,p[2]))) for t,p in H11]+[(24.12,ik("L",(-.31,.55,1.06))),(24.34,ik("L",(-.10,.36,1.40))),(24.42,ik("L",(-.06,.36,1.40))),(24.52,ik("L",(-.12,.36,1.40))),(24.60,ik("L",(-.06,.36,1.40)))]
RA=[(t,ik("R",p)) for t,p in ARMR if t<23.5]+X_; LA_=[(t,ik("L",(p[0]-.02,p[1]-.02,p[2]+.10))) for t,p in bp]+Y_
for k,Q_ in(("R",RA),("L",LA_)): N_=near(Q_); limb(HW,"sh"+k,[(t,a) for t,a,e in N_]); limb(HW,"el"+k,[(t,(e,0,0)) for t,a,e in N_])
look(HW,[(21.2,-.40,0),(22.2,-.40,.12),(23.0,-.40,-.05),(23.49,-.40,0),(23.55,-.15,0),(23.98,-.38,0),(24.2,-.38,0),(24.4,-.02,.1),(24.68,.02,-.08)])
snd("china",23.98,1.4,pitch=.8); snd("squish",24.02,.7); snd("cloth",24.3,.4)
closeset(sp(10,11))
# ========== 12 the press ==========
X=700; box("pf",(X,0,-.05),(14,12,.1),"slab1",0); box("pw",(X,4.2,3),(16,.2,9),"tealw",0)
def pagemat():
    m=mat("page",(1,1,1),.8); M["page"]=m; N=m.node_tree; t=N.nodes.new("ShaderNodeTexImage"); im=bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"page.png")); im.pack(); t.image=im; N.links.new(t.outputs[0],N.nodes["Principled BSDF"].inputs["Base Color"])
pagemat(); PW,PL=1.24,1.62
def page(name,bend=0):
    n=14; v=[(-PW/2+PW*i/4,PL/2-PL*j/n,bend*math.sin(PI*j/n)) for j in range(n+1) for i in range(5)]; f=[(j*5+i,(j+1)*5+i,(j+1)*5+i+1,j*5+i+1) for j in range(n) for i in range(4)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); u=me.uv_layers.new(name="UV")
    for p in me.polygons:
        for li,vi in zip(p.loop_indices,p.vertices): i,j=vi%5,vi//5; u.data[li].uv=(i/4,1-j/n)
    o=link(bpy.data.objects.new(name,me),"page"); smooth(o); return o
A_=.62; RY,RZ=1.55,2.02   # the ramp starts under the rollers, slopes down to the camera
for z,r,d in((RZ+.42,.40,1),(RZ-.44,.40,-1),(RZ+1.16,.32,-1)):
    e=empty("ro",(X,RY,z)); parent([cyl("rl",(0,0,0),r,1.55,"steel_",rot=(0,PI/2,0),n=48),*[box("rb",(0,(r+.002)*math.cos(a),(r+.002)*math.sin(a)),(1.5,.05,.02),"inkp",.004,rot=(a-PI/2,0,0)) for a in[k*PI/3 for k in range(6)]]],e); keys(e,"rotation_euler",[(24.6,(0,0,0)),(26.5,(d*15,0,0))],"LINEAR")
for s in(-1,1): box("ps",(X+s*.92,RY,1.75),(.26,1.5,3.5),"redp",.05); [cyl("pc",(X+s*1.07,RY,z),.13,.06,"goldl",rot=(0,PI/2,0),n=24) for z in(RZ+.42,RZ-.44,RZ+1.16)]
box("pt",(X,RY,3.55),(2.1,1.5,.18),"redp",.05)
ry=lambda u:(RY-.15-u*math.cos(A_),RZ-.06-u*math.sin(A_)); a0,a1=ry(.15),ry(2.45); box("rmp",(X,(a0[0]+a1[0])/2,(a0[1]+a1[1])/2-.05),(1.36,2.35,.05),"steel_",.01,rot=(A_,0,0)); [box("rl",(X+s*.72,(a0[0]+a1[0])/2,(a0[1]+a1[1])/2+.0),(.06,2.35,.14),"redp",.01,rot=(A_,0,0)) for s in(-1,1)]
PZ=.30; PY=-1.35; box("pb",(X,PY,.14),(1.5,1.9,.28),"plkd",.02)
for i in range(9): o=page("pp"); o.location=(X+R.uniform(-.02,.02),PY+R.uniform(-.02,.02),PZ+.012*i); o.rotation_euler=(0,0,R.uniform(-.03,.03))
for i in range(6):
    t0=23.98+.45*i; o=page("pg",.02); L=[]; zt=PZ+.12+.014*i
    for f in range(fr(max(24.72,t0)),fr(min(26.42,t0+1.1))+1):
        u=(f-1)/FPS-t0; s=u*3.6
        if s<1.95: y,z=ry(.4+s); a=A_-.03; z+=.055
        else: k=min(1,(s-1.95)/1.25); y0,z0=ry(2.35); z0+=.025; y=y0+(PY-y0)*(1-(1-k)**1.6); z=z0+.03+(zt-z0-.03)*k**1.7+.10*math.sin(PI*k); a=(A_-.03)*(1-k)**1.2
        o.location=(X+.02*math.sin(i*2.1),y,z); o.rotation_euler=(a,0,.02*math.sin(i*3)); o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o); visible(o,[(max(24.72,t0+.02),B[13])]); snd("page",t0+.55,.8) if t0+.55>24.72 else 0; snd("paper",t0+.88,.9,pitch=.8) if 24.72<t0+.88<26.4 else 0
snd("machine",24.72,1.0,dur=1.65,pitch=.9)
for x in(-1.9,2.0): [box("st",(X+x,1.5,.10+.13*k),(1.1,.8,.12),"parch",.01) for k in range(6)]
closeset(sp(12))
# ========== 13 the map ==========
X=800; box("mt",(X,0,-.16),(30,24,.1),"walnut",0); U=flatmap("US",(X,0,0),(-96.5,38.2,4900),4.2,7.6,states=True); TS=26.46
ks=[k for k in U.o if k in map3d_U and k not in("TX","AK","HI")] if "map3d_U" in globals() else [k for k in U.o if k in __import__("map3d")._U and k not in("TX","AK","HI")]
U.rise("TX",TS,.3,.20,"mapA"); tx=U.c["TX"]; ks.sort(key=lambda k:math.dist(U.c[k],tx)); PAL=["mapB","mapC","mapD"]
MC=bake("MC",(lambda c:(c[0]))(cake("mc",(0,0,0),1.0)))
for i,k in enumerate(ks):
    t=TS+.30+1.35*(math.dist(U.c[k],tx)/2.0)**.9; U.rise(k,t,.24,.07,"mapB",False)
    if i%4==0: snd("wood_light",t+.05,.45,pitch=1.0+.02*i)
q=0
for k in["TX","KS","CO","GA","TN","IL","CA","NV","FL","VA","MN","MT","OR","NY","AZ","SD"]:
    if k not in U.o: continue
    d=math.dist(U.c[k],tx); t=TS+.16+(.30+1.35*(d/2.0)**.9-.0 if k!="TX" else 0); s=.44 if k=="TX" else .27; o=inst("mk",MC,(U.c[k][0],U.c[k][1],.045+(.20 if k=="TX" else .07)),R.random()*6,s); o.parent=U.root_; sk(o,[(t,.001),(t+.14,s*1.25),(t+.22,s*.92),(t+.28,s)]); visible(o,[(t,B[14])]); snd("squish",t+.1,.5 if k!="TX" else 1,pitch=1.3)
snd("wood_heavy",TS+.08,1.2); U.done(sp(13)); closeset(sp(13))
# ========== 14+15 the truck ==========
X=900; V_=6.5; T0=28.75
def bob(t): return .012*math.sin(t*17)+.008*math.sin(t*29+1)+(0 if t<30.62 else .17*math.exp(-3.2*(t-30.62))*abs(math.sin((t-30.62)*9)))
def pit(t): return .004*math.sin(t*13)+(0 if t<30.62 else .055*math.exp(-3*(t-30.62))*math.sin((t-30.62)*12))
def truck(name,x0,letters=True):
    e=empty(name); P=[box("t1",(1.0,0,.72),(3.9,1.5,.12),"tabw",.02),box("t2",(.2,0,.58),(5.0,.7,.16),"deblack",.01),boxes("t3",[(1.0,y,.80,3.9,.05,.10,0) for y in(-.76,.76)],["teal_"],.01)]
    pr=[(-2.95,.50),(-.98,.50),(-.98,1.98),(-1.10,2.06),(-1.78,2.06),(-2.02,1.42),(-2.82,1.32),(-2.97,1.15)]
    P.append(plate("cab",[pr],1.46,"teal_",(0,0,0),.05,rot=(PI/2,0,0))); P.append(plate("cw",[[(-1.12,1.42),(-1.12,1.92),(-1.72,1.92),(-1.90,1.42)]],1.52,"glass",(0,0,0),.01,rot=(PI/2,0,0)))
    P+=[box("bm",(-3.02,0,.58),(.10,1.6,.16),"steel_",.03),box("tb",(2.98,0,.60),(.08,1.5,.14),"steel_",.02),box("hd",(-1.55,-.752,1.10),(.16,.02,.03),"steel_",.005),boxes("st",[(-1.95,y,.92,1.9,.015,.07,0) for y in(-.755,.755)],["lwhite"],0)]
    for y in(-.52,.52): P+=[cyl("hl",(-2.99,y,.98),.13,.06,"lampf",rot=(0,PI/2,0),n=24),box("rl",(3.02,y*1.2,.72),(.03,.14,.10),"lampr",.01)]
    W=[]
    for x in(-2.15,1.85):
        for y in(-.68,.68):
            w=empty("w",(x,y,.40)); parent([cyl("ty",(0,0,0),.40,.24,"tyre",rot=(PI/2,0,0),bev=.04),cyl("ri",(0,(-.121 if y<0 else .121),0),.22,.03,"rim",rot=(PI/2,0,0),n=32)]+[box("lu",(.12*math.cos(a),(-.14 if y<0 else .14),.12*math.sin(a)),(.05,.02,.05),"deblack",.005) for a in[k*2*PI/5 for k in range(5)]],w); W.append(w)
        P.append(plate("ar",[[(.52*math.cos(a),.52*math.sin(a)) for a in[PI*i/16 for i in range(17)]]],1.54,"deblack",(x,0,.42),.01,rot=(PI/2,0,0)))
    parent(P,e); return e,W
TK,TW=truck("TK",X); LW=word("tl","GERMAN'S",.58,"lwhite",.17,1.10,.08)
S_me,_=glyph("S",.58,"dered",.17); A_me,_=glyph("’",.58,"dered",.17); LW[6].data=A_me; LW[7].data=S_me
for i,o in enumerate(LW): o.location.y=-.45; o.location.z=.79
wd=[(o.location.x,o.location.z) for o in LW]
for o in LW[:6]: o.parent=TK
for f in range(fr(T0),fr(32.5)+1):
    t=(f-1)/FPS; TK.location=(X,0,bob(t)); TK.rotation_euler=(0,pit(t),0); TK.keyframe_insert("location",frame=f); TK.keyframe_insert("rotation_euler",frame=f)
    for i,o in enumerate(LW[:6]): o.location.z=.79+(0 if t<30.62 else .22*math.exp(-4*(t-30.62-.02*i))*abs(math.sin(max(0,t-30.62-.02*i)*10))); o.rotation_euler=(0,.03*math.sin(t*11+i)*(1 if t<30.62 else 1.5),0); o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
for w in TW: w.parent=TK; keys(w,"rotation_euler",[(T0,(0,0,0)),(32.6,(0,-V_/.40*(32.6-T0),0))],"LINEAR")
ST_={}
for i,tf in((6,31.20),(7,31.14)):   # the apostrophe and the S: ride, hop, slide to the end, fall off
    o=LW[i]; x0,z0=wd[i]; p=None
    for f in range(fr(T0),fr(32.42)+1):
        t=(f-1)/FPS; hop=0 if t<30.62 else .42*math.exp(-3*(t-30.62))*abs(math.sin((t-30.62)*7)); sl=max(0,min(1,(t-30.66)/(tf-30.66)))
        if t<=tf: x=X+x0+(.55 if i==6 else .30)*sl**1.5; z=z0+bob(t)-pit(t)*x0+hop; a=.03*math.sin(t*11+i)+.55*sl**2; y=-.45; p=[x,y,z]; v=[.75+.35*(i==6),-1.0,1.5]; r=[0,a,0]; g=[-1.5,3.5+i*.3,1.0]
        else:
            for _ in range(4):
                h=1/FPS/4; v[2]-=9.81*h; p=[a_+b_*h for a_,b_ in zip(p,v)]; r=[a_+b_*h for a_,b_ in zip(r,g)]
                if p[2]<.10 and v[2]<0: v[2]*=-.45; v[0]=min(V_*.75,v[0]+2.2); p[2]=.10; snd("wood",t,1.0 if i==7 else .7,pitch=1.1 if i==7 else 1.5) if (i,"b") not in ST_ else 0; ST_[(i,"b")]=1
            y=p[1]
        o.location=p; o.rotation_euler=r; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o)
WE=empty("WE",(X,0,0)); keys(WE,"location",[(T0,(X-12,0,0)),(33.0,(X-12+V_*(33.0-T0),0,0))],"LINEAR"); _pre={o.name for o in S.objects}
q=random.Random(21); rng=lambda a,b,s_:[a+i*s_ for i in range(int((b-a)/s_)+1)]
boxes("ds",[(x,-1.55,.006,1.3,.12,.012,0) for x in rng(-26,34,2.6)],["yline"],0)
boxes("fn",[(x,3.6,.55,.12,.12,1.1,0) for x in rng(-26,34,1.6)]+[(4,3.6,z,62,.05,.10,0) for z in(.50,.90)],["wht"],0)
for x in rng(-24,32,7): cyl("tp",(x,5.0,3),.09,6,"bark",n=10,bev=0); box("tc",(x,5.0,5.5),(.12,1.6,.10),"bark",0)
for x in rng(-26,34,2.1): 
    if q.random()<.75: inst("tr",RT[q.randrange(2)],(x+q.uniform(-.8,.8),q.uniform(6.5,17),0),q.random()*6,q.uniform(.9,1.5))
for i in range(130): x,y=q.uniform(-26,34),q.choice((q.uniform(2.5,3.4),q.uniform(-4.0,-2.6))); mesh_("gr",[(a*.05,0,0) for a in(-1,1)]+[(.06,.02,.32),(-.10,0,0),(-.02,.03,.02),(-.16,0,.26)],[(0,1,2),(3,4,5)],"blade").location=(x,y,0)
def barn(x,y):
    Pn=[(-2.2,0),(2.2,0),(2.2,2.6),(1.3,4.1),(0,4.8),(-1.3,4.1),(-2.2,2.6)]; plate("bn",[Pn],5,"redp",(x,y+2.5,0),.01,rot=(PI/2,0,0)); boxes("bt",[(x,y-.06,1.25,2.0,.08,2.5,1),(x-1.05,y-.12,1.25,.12,.08,2.6,0),(x+1.05,y-.12,1.25,.12,.08,2.6,0),(x,y-.12,2.55,2.2,.08,.12,0),(x,y-.08,3.5,.8,.08,.8,0)],["wht","dkw"],0)
    for a,b in((Pn[2],Pn[3]),(Pn[3],Pn[4]),(Pn[4],Pn[5]),(Pn[5],Pn[6])): L_=math.dist(a,b)+.12; box("br",(x+(a[0]+b[0])/2*1.02,y+2.5,(a[1]+b[1])/2+.06),(L_,5.5,.12),"slab2",0,rot=(0,-math.atan2(b[1]-a[1],b[0]-a[0]),0))
barn(1,11); barn(-13,13); lathe("ph",[(.30,.002),(.34,.012),(.38,.004)],"deblack",(12+1.85-V_*(30.62-T0),-.68,0),n=30,sy=.8); cyl("ph2",(12+1.85-V_*(30.62-T0),-.68,.004),.33,.006,"earth",n=30,bev=0)
for o in list(S.objects):
    if o.name not in _pre and o.parent is None: o.parent=WE
box("rd",(X,-.4,-.05),(140,4.6,.10),"roadc",0); box("g1",(X,60,-.06),(300,116,.09),"meadow",0); box("g2",(X,-13,-.06),(300,20.8,.09),"meadow",0); boxes("ed",[(X,1.75,.004,140,.10,.012,0),(X,-2.5,.004,140,.10,.012,0)],["wht"],0)
for x,y,r in((-22,60,16),(8,70,22),(34,62,15)): lathe("hl",[(r,0),(r*.8,2.2),(r*.45,4.6),(.1,5.8)],"hillf",(X+x,y,-.1),n=40)
snd("truck",T0,1.0,dur=1.5); snd("truck",30.36,.9,dur=1.7); snd("metal_heavy",30.62,1.4,pitch=.7); snd("wood_heavy",30.66,.8); snd("wood",30.86,.8); snd("wood_light",29.1,.4); snd("wood_light",29.7,.4); snd("wood_light",30.1,.4); snd("creak",30.78,.8)
closeset(sp(14,15))
# ========== 16 on the road ==========
X=950; box("rd",(X,30,-.05),(4.8,84,.10),"roadc",0); [box("gg",(X+s*32.4,30,-.06),(60,84,.09),"meadow",0) for s in(-1,1)]; boxes("yl",[(X+.95,-6+i*3.0,.004,.12,1.7,.012,0) for i in range(24)],["yline"],0); boxes("we",[(X+s*2.2,30,.004,.10,84,.012,0) for s in(-1,1)],["wht"],0)
def lowz(me,n): m2=me.copy(); m2.name=n; z0=min(v.co.z for v in m2.vertices); [setattr(v.co,"z",v.co.z-z0) for v in m2.vertices]; return m2
SL=lowz(glyph("S",.62,"dered",.15)[0],"SL"); AL=lowz(glyph("’",1.0,"dered",.15)[0],"AL"); TA,TS_=32.62,33.80
AP=inst("AP",AL,(X-.27,.05,0)); lk(AP,[(32.42,(X-.27+.75,.05,1.55)),(TA,(X-.27,.05,0))],"QUAD"); 
kz=[(TA,0),(TA+.13,.20),(TA+.26,0),(TA+.33,.06),(TA+.40,0)]; [ (setattr(AP,"location",(X-.27,.05,z)),AP.keyframe_insert("location",frame=1+t*FPS)) for t,z in kz]; rk(AP,[(32.42,(1.2,-2.4,.4)),(TA,(0,-.35,0)),(TA+.13,(0,.25,.2)),(TA+.26,(0,-.12,.3)),(TA+.40,(0,.06,.3)),(TA+.52,(0,0,.3))])
SR=inst("SR",SL,(X+.28,.0,0)); [(setattr(SR,"location",p),SR.keyframe_insert("location",frame=1+t*FPS)) for t,p in((33.42,(X-.45,.35,2.6)),(33.6,(X-.12,.18,1.85)),(TS_,(X+.18,0,0)),(TS_+.12,(X+.22,0,.16)),(TS_+.24,(X+.24,0,0)),(34.6,(X+.24,0,0)))]; rk(SR,[(33.42,(0,-3.6,0)),(TS_,(0,.30,0)),(TS_+.14,(0,-.22,0)),(TS_+.27,(0,.17,0)),(TS_+.40,(0,-.10,0)),(TS_+.54,(0,.05,0)),(TS_+.66,(0,0,0))]); lin(SR,"location"); visible(SR,[(33.42,B[17])])
T16,W16=truck("T16",X); [setattr(w,"parent",T16) for w in W16]
for o in word("t16","GERMAN",.70,"lwhite",.17,.7,.08): o.location.y=-.45; o.location.z=.79; o.parent=T16
T16.rotation_euler=(0,0,-PI/2); lk(T16,[(32.42,(X-.15,6.5,0)),(34.62,(X-.15,26,0))],"LINEAR"); [keys(w,"rotation_euler",[(32.4,(0,0,0)),(34.8,(0,-44,0))],"LINEAR") for w in W16]
for y in range(4,60,4):
    for s in(-1,1): inst("tr",RT[(y//4)%2],(X+s*(4.6+.9*((y*7)%5)/2),y+s,0),y,1.0+.1*(y%3))
q=random.Random(3)
for i in range(120): s=q.choice((-1,1)); mesh_("gr",[(a*.05,0,0) for a in(-1,1)]+[(.06,.02,.32),(-.10,0,0),(-.02,.03,.02),(-.16,0,.26)],[(0,1,2),(3,4,5)],"blade").location=(X+s*q.uniform(2.45,4),q.uniform(-.5,16),0)
lathe("hl",[(26,0),(20,3),(11,6.5),(.1,8.5)],"hillf",(X-4,96,-.1),n=40)
for t,z in((TS_,0),(TS_+.17,.36),(TS_+.34,0),(TS_+.42,.10),(TS_+.50,0)): AP.location=(X-.27,.05,z); AP.keyframe_insert("location",frame=1+t*FPS)
rk(AP,[(TS_,(0,0,.3)),(TS_+.17,(0,-.12,0)),(TS_+.34,(0,.10,.0)),(TS_+.50,(0,0,0))]); snd("wood_light",TS_+.34,.6,pitch=1.5); snd("wood",TA,1.2,pitch=1.5); snd("wood_light",TA+.26,.7,pitch=1.5); snd("truck",32.42,.45,dur=1.8); snd("wood_heavy",TS_,1.5,pitch=1.2); snd("wood",TS_+.24,.7); snd("wood_light",TS_+.42,.4); snd("bird",33.2,.5)
closeset(sp(16))
# ========== 17 the sign ==========
X=1000; kitchen(X,"tealw"); stand("st17",(X,0,0)); C17,Q17,_=cake("C17",(X,0,.278),.92); TD,TE,TF=35.92,36.06,36.46
squash(Q17,[(34.7,1),(TE+.34,1),(TE+.40,.95),(TE+.5,1),(TF,1),(TF+.06,.88),(TF+.17,1.05),(TF+.28,1),(37.95,1)]); rk(Q17,[(34.7,(0,0,-.2)),(37.9,(0,0,.25))])
SG=empty("SG",(X,.62,1.42)); parent([box("sb",(0,.05,.36),(1.72,.07,1.02),"plkd",.03),box("sb2",(0,.075,.36),(1.80,.05,1.10),"degold",.03)]+[curve("cn",[(s*.7,.06,.88),(s*.7,.06,3)],.012,"iron") for s in(-1,1)],SG)
W1=word("a","GERMAN'S",.27,"lwhite",.06,0,.09); W2=word("b","CHOCOLATE",.215,"lwhite",.06,0,.09)+word("c","CAKE",.215,"lwhite",.06,0,.12); w1=(max(o.location.x for o in W1[:6])+0)
W1[6].data=glyph("’",.27,"dered",.06)[0]; W1[7].data=glyph("S",.27,"dered",.06)[0]
for i,o in enumerate(W1): o.location.z=.52; o.location.y=-.02; o.parent=SG
for i,o in enumerate(W2): o.location.z=.205 if i<9 else -.10; o.location.y=-.02; o.parent=SG
dz=lambda t:0 if t>=35.5 else 1.0*math.exp(-9*(t-34.708))*math.cos((t-34.708)*13)
for f in range(fr(34.7),fr(35.5)+1): t=(f-1)/FPS; SG.location=(X,.62,1.42+dz(t)); SG.rotation_euler=(.10*dz(t),0,0); SG.keyframe_insert("location",frame=f); SG.keyframe_insert("rotation_euler",frame=f)
sh_=(W1[7].location.x-W1[5].location.x)/2
for i,o in enumerate(W1[:6]): p=tuple(o.location); t=36.30+.03*(5-i); lk(o,[(t,p),(t+.22,(p[0]+sh_+.02,p[1],p[2])),(t+.30,(p[0]+sh_,p[1],p[2]))]); rk(o,[(35.9+.02*i,(0,0,0)),(35.98,(0,.06,0)),(36.08,(0,-.05,0)),(36.2,(0,0,0))]); snd("wood_light",t+.22,.35,pitch=1.2)
for o,t0,xv,fl_ in((W1[6],TD,.35,0),(W1[7],TE,.42,0)):
    p=[X+o.location.x,.60,1.42+.52]; o.parent=None; v=[xv,-1.9,.35]; r=[0,0,0]; g=[-3,3.2,.6]
    for f in range(fr(34.7),fr(37.95)):
        t=(f-1)/FPS
        if t<t0: a=0 if t<35.5 else .10*math.sin((t-35.5)*30)*(t-35.5)/.5; r=[0,a,0]
        else:
            for _ in range(4):
                h=1/FPS/4; v[2]-=9.81*h; p=[a_+b_*h for a_,b_ in zip(p,v)]; r=[a_+b_*h for a_,b_ in zip(r,g)]
                if p[2]<.04 and v[2]<0:
                    if v[2]<-.8: snd("wood",t,.8,pitch=1.5)
                    v=[v[0]*.45,v[1]*.35,-v[2]*.25]; p[2]=.04; g=[0,g[1]*.2,g[2]*.4]; r=[-PI/2,r[1]*.6,r[2]]
                    if abs(v[2])<.35: v=[0,0,0]; g=[0,0,0]
        o.location=(p[0],p[1],p[2]+dz(t)); o.rotation_euler=r; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o)
F17=pick("F17","de",36.0,38); z=.278+.63*.92; lk(F17,[(36.2,(X-.02,-.05,z+1.5)),(TF,(X-.02,-.05,z-.07)),(TF+.08,(X-.02,-.05,z-.11)),(TF+.18,(X-.02,-.05,z-.06)),(TF+.28,(X-.02,-.05,z-.07))],"LINEAR"); F17.rotation_euler=(0,0,-.12); visible(F17,[(36.2,B[18])])
snd("latch",TD,.8); snd("latch",TE,.9,pitch=.8); snd("chain",34.82,.9); snd("squish",TF+.02,1.3); snd("cloth",TF+.1,.6)
for x,r,m in((-1.25,.20,"cocow"),(1.35,.2,"chocl")): lathe("jr",[(r,0),(r+.01,.02),(r+.01,.52),(r*.8,.58)],m,(X+x,1.35,0)); lathe("jl",[(r*.86,.58),(r*.9,.60),(r*.9,.70),(r*.3,.73)],"pine",(X+x,1.35,0))
closeset(sp(17))
# ========== 18 Texas ==========
X=1100; box("gt",(X,40,-.05),(300,120,.1),"sandt",0); TH=38.60
for x,y,w_,h_ in((-9,34,9,6),(7,42,12,8),(20,38,8,5),(-24,44,12,9)): lathe("ms",[(w_*.62,0),(w_*.50,h_*.45),(w_*.44,h_*.5),(w_*.42,h_*.96),(w_*.38,h_),(.1,h_*1.01)],"mesa",(X+x,y,-.1),n=26,sy=.7)
def cactus(x,y,s):
    P=[lathe("c",[(.20,0),(.22,.3),(.22,1.7),(.17,1.95),(.02,2.05)],"cact",n=14)]
    for a,z,l in((1,.75,.8),(-1,1.05,.55)): v=[];f=[]; tube(v,f,crom([(0,0,z),(a*.42,0,z+.02),(a*.52,0,z+.22),(a*.52,0,z+l)],5),.13,12,.11); P+=[mesh_("ca",v,f,"cact"),ball("ct",(a*.52,0,z+l),.112,"cact",seg=12)]
    grp("cac",P,(X+x,y,0)).scale=(s,)*3
cactus(-1.9,3.2,1.0); cactus(2.5,5.0,1.25); cactus(-4.4,8,1.2); cactus(4.6,11,1.3)
def pump(x,y,h=6):
    for a in range(4): curve("pl",[(x+.9*math.cos(a*PI/2+.8),y+.9*math.sin(a*PI/2+.8),0),(x,y,h)],.05,"steel_")
    for z in(1.6,3.2,4.6): r=.9*(1-z/h); curve("pr",[(x+r*math.cos(a*PI/2+.8),y+r*math.sin(a*PI/2+.8),z) for a in range(4)],.03,"steel_",True)
    e=empty("PW",(x,y-.25,h)); parent([box("pb",(.62*math.cos(a),0,.62*math.sin(a)),(.9,.03,.26),"wht",.004,rot=(.35,-a,0)) for a in[i*PI/5 for i in range(10)]]+[cyl("pc",(0,0,0),.12,.12,"redp",rot=(PI/2,0,0),n=16)],e); keys(e,"rotation_euler",[(37,(0,0,0)),(41,(0,9,0))],"LINEAR"); box("pt",(x,y+.7,h),(.05,1.0,.5),"redp",.01)
pump(X-3.0,13,6.4)
BL=1.0; PV=empty("PV",(X,0,.40)); a_=math.asin(.36/BL)
parent([box("sw",(0,0,.0),(2.35,.62,.07),"redp",.02),box("sw2",(0,0,.038),(2.2,.10,.01),"wht",0)],PV); plate("tr",[[(-.30,0),(.30,0),(0,.37)]],.55,"tabw",(X,0,0),.01,rot=(PI/2,0,0))
rk(PV,[(37.95,(0,-a_,0)),(TH,(0,-a_,0)),(TH+.09,(0,a_,0)),(TH+.17,(0,a_*.90,0)),(TH+.24,(0,a_,0))])
C18,Q18,_=cake("C18",(0,0,0),.80); P0_=(X-BL*.80*math.cos(a_)-.0,0,.40-BL*.80*math.sin(a_)+.05)
for f in range(fr(37.95),fr(39.5)):
    t=(f-1)/FPS
    if t<=TH+.02: p=P0_; r=(0,-a_,0)
    else: u=t-TH-.02; p=(P0_[0]+1.15*u,-.25*u,P0_[2]+7.2*u-4.9*u*u*.8); r=(0,-a_+2.0*u,1.2*u)
    C18.location=p; C18.rotation_euler=r; C18.keyframe_insert("location",frame=f); C18.keyframe_insert("rotation_euler",frame=f)
squash(Q18,[(37.95,1),(38.15,1.02),(38.4,.97),(TH,1),(TH+.05,.72),(TH+.2,1.22),(TH+.5,1.0),(39.5,1)])
SS=inst("SS",lowz(glyph("S",.80,"dered",.22)[0],"S8"),(0,0,0)); xe=X+BL*.80*math.cos(a_); zu,zd=.40+BL*.80*math.sin(a_)+.04,.40-BL*.80*math.sin(a_)+.045
lk(SS,[(37.95,(xe,0,zu+3.6)),(38.10,(xe,0,zu+3.3))],"LINEAR"); [(setattr(SS,"location",p),SS.keyframe_insert("location",frame=1+t*FPS)) for t,p in((38.35,(xe,0,zu+1.75)),(TH,(xe,0,zu)),(TH+.09,(xe,0,zd)),(TH+.20,(xe,0,zd+.10)),(TH+.31,(xe,0,zd)))]; lin(SS,"location"); rk(SS,[(37.95,(0,1.2,0)),(TH,(0,-a_,0)),(TH+.09,(0,a_,0)),(TH+.2,(0,a_-.2,0)),(TH+.31,(0,a_,0))])
burst(TH+.10,(X-.75,-.1,.9),22,1.4,.004,sp(18),8,up=3.0)
snd("wood_heavy",TH,1.6,pitch=.7); snd("wood",TH+.1,.9); snd("squish",TH+.06,1.0,pitch=.8); snd("creak",38.05,.5); snd("cloth",TH+.2,.6,pitch=.8)
closeset(sp(18))
# ========== 19 the ocean ==========
X=1200; N_=70; v=[(-14+28*i/N_,-7+60*(j/N_)**1.7,0) for j in range(N_+1) for i in range(N_+1)]; f=[(j*(N_+1)+i,j*(N_+1)+i+1,(j+1)*(N_+1)+i+1,(j+1)*(N_+1)+i) for j in range(N_) for i in range(N_)]
o=mesh_("sea",v,f,"sea"); o.location=(X,0,0); o.shape_key_add(name="b"); K2=[o.shape_key_add(name="s%d"%k) for k in range(2)]
for i,(x,y,_) in enumerate(v):
    for a,k in enumerate(K2): k.data[i].co=(x,y,.16*(math.sin if a==0 else math.cos)(1.5*x+.5*y)+.05*(math.sin if a==0 else math.cos)(3.1*x-1.3*y))
for a,k in enumerate(K2): kval(k,[(39.45+.1*i,(math.cos if a==0 else math.sin)(i*.75)*(1 if a==0 else 1)) for i in range(10)])
C19,Q19,_=cake("C19",(X,0,1.9),1.0); lk(C19,[(39.5,(X-.72,0,1.55)),(39.88,(X+.02,0,2.02)),(40.20,(X+.72,0,1.75))]); rk(C19,[(39.5,(.10,-.35,0)),(40.22,(.10,.40,1.2))]); squash(Q19,[(39.5,1.06),(40.22,1.0)])
def cloud(x,y,z,s,v_): e=grp("CLD",[ball("cl",(a*s,0,b*s),r*s,"bubb",(1.2,.8,.8),16) for a,b,r in((-.8,0,.5),(0,.2,.75),(.85,0,.55))],(x,y,z)); lk(e,[(39.5,(x,y,z)),(40.3,(x-v_,y,z))],"LINEAR")
cloud(X-1.2,5,4.4,.7,2.2); cloud(X+3.0,8,5.4,1.0,2.0); cloud(X+1.9,4,1.5,.45,2.6); cloud(X-3.4,12,4.0,1.2,1.4); cloud(X+6,14,6.5,1.3,1.4)
BT=grp("BT",[lathe("bh",[(.10,-.05),(.34,.08),(.42,.32),(.40,.34),(.02,.30)],"redp",n=30,sy=.45),box("bc",(-.05,0,.45),(.34,.24,.26),"wht",.02),cyl("bf",(-.02,0,.68),.06,.24,"deblack")],(X-.5,2.6,.05)); BT.scale=(1.5,)*3; lk(BT,[(39.5,(X+.9,3.0,.05)),(40.22,(X-.4,3.0,.10))],"LINEAR"); rk(BT,[(39.5,(0,.08,0)),(39.9,(0,-.08,0)),(40.22,(0,.06,0))])
q=random.Random(4)
for i in range(14):
    o=flakes("tr",[(0,0,0)],q,l=.09,w=.02); t=39.5+.05*i; u=(t-39.5)/.76; p=(X-.95+1.9*u,q.uniform(-.2,.2),1.75+.3*math.sin(PI*u)); lk(o,[(t,p),(40.22,(p[0]-1.0,p[1],p[2]-.6-.3*q.random()))],"LINEAR"); rk(o,[(t,(0,0,0)),(40.22,(6,5,3))]); visible(o,[(t,B[20])])
snd("cloth",39.55,.7,pitch=.7); snd("wings",39.75,.4); snd("seagull",39.95,.4)
closeset(sp(19))
# ========== 20 Germany ==========
X=1300; box("gg",(X,30,-.06),(200,120,.1),"meadow",0); R7=paving("pv",X-5,X+5,-3.2,17,.62,.42,["slab0","slab1","slab2","slab3"]); TG=40.70
for i,(x,y,rz) in enumerate(((-2.7,3.4,.30),(2.8,3.6,-.32),(-4.9,6.4,.4),(5.2,6.6,-.45),(-1.7,8.6,.1),(-7,11,.5),(7.2,11,-.5),(3.0,9.6,-.15))): inst("hu",HU[i%4],(X+x,y,0),rz,1.0)
inst("ch",CHU,(X+.55,11.5,0),-.1,1.15); q=random.Random(9)
for i in range(60): x=q.uniform(-24,24); y=q.uniform(16,34); inst("cn",CN[i%3],(X+x,y,.16*(y-16)**.95),q.random()*6,q.uniform(1.0,1.7))
box("slp",(X,34,1.4),(120,38,.1),"con3",0,rot=(.155,0,0)); [lathe("mt",[(r,0),(r*.6,r*.42),(r*.25,r*.75),(.05,r*.92)],"mtn",(X+x,70,-.1),n=9) for x,r in((-22,18),(4,24),(27,17))]
stand("st20",(X,0,.34)); lathe("tb",[(.02,0),(.44,0),(.40,.05),(.12,.09),(.10,.28),(.74,.30),(.76,.34),(.02,.34)],"tabw",(X,0,0),n=56)
C20,Q20,_=cake("C20",(X,0,.34+.278)); lk(C20,[(40.3,(X-.62,0,.618+2.05)),(TG,(X,0,.618)),(41.8,(X,0,.618))],"QUAD")
for fc in fcurves(C20):
    for k in fc.keyframe_points: k.easing="EASE_IN" if fc.array_index==2 else "EASE_IN_OUT"
rk(C20,[(40.3,(0,-.45,0)),(TG,(0,0,0))]); TZ=41.16; squash(Q20,[(40.3,1.1),(TG,1.04),(TG+.06,.74),(TG+.17,1.10),(TG+.28,.96),(TG+.38,1),(TZ,1),(TZ+.05,.90),(TZ+.15,1.04),(TZ+.24,1),(41.8,1)])
F20=pick("F20","de",40.8,42); z=.618+.63; lk(F20,[(40.92,(X+.02,-.05,z+1.6)),(TZ,(X+.02,-.05,z-.07)),(TZ+.07,(X+.02,-.05,z-.11)),(TZ+.17,(X+.02,-.05,z-.06)),(TZ+.26,(X+.02,-.05,z-.07))],"LINEAR"); F20.rotation_euler=(0,0,-.12); visible(F20,[(40.92,42)])
for i,(x,y,j,h_,hr) in enumerate(((-1.28,1.6,"leaft",("wide","con1"),"hair2"),(3.4,1.9,"dered",None,"hair"),(-.95,2.6,"blue",("cap","ochr"),"hair"),(1.12,2.8,"ochr",None,"hair2"))):
    g=guy("G%d"%i,j,"jean" if i%2 else "brwn",hr,h_,s="blue" if i in(1,3) else None); put(g,0,X+x,y,PI+(.35 if x<0 else -.35)*-1); t=TG+.05*i
    arms(g,[(40.3,(.30,.18,1.0)),(t+.05,(.30,.18,1.0)),(t+.26,(.34,.10,1.88)),(41.4+.03*i,(.30,.10,1.86)),(41.75,(.36,.10,1.90))]); r=g["root"]; p=tuple(r.location); lk(r,[(40.3,p),(t+.12,p),(t+.28,(p[0],p[1],.16)),(t+.44,p),(41.22+.04*i,p),(41.38+.04*i,(p[0],p[1],.13)),(41.54+.04*i,p)])
burst(TG+.03,(X,-.1,.618+.6),22,1.4,.004,sp(20),9,up=1.8)
snd("squish",TG+.02,1.6,pitch=.65); snd("china",TG+.03,1.2,pitch=.7); snd("squish",TZ+.02,1.1); snd("crowd",TG+.15,.6,dur=.9); snd("cloth",TZ+.1,.5)
closeset(sp(20))
# ---------- light ----------
light("SUN","sun",(-5,-7,8.5),(0,0,0),4.3,(1,.91,.76),sp(0,5)+sp(7,20),angle=.03); light("SUN","sun6",(-5,-7,8.5),(0,0,0),2.4,(1,.84,.64),sp(6),angle=.05)
light("AREA","k6",(301.9,-2.4,3.6),(300,.4,1.2),120,(1,.80,.55),sp(6),shape="DISK",size=1.2); light("POINT","f6",(300,-.75,.35),(0,0,0),13,(1,.45,.12),sp(6),shadow_soft_size=.2)
daylight(((0,.62,1.05),(B[6],.50,.8),(B[7],.62,1.05)))
# ---------- camera ----------
sh=[
 (0,(.22,-2.62,1.52),(0,0,.70),(-.12,-2.42,1.44),(0,0,.72)),
 (B[1],(20.10,-2.05,2.15),(20,0,.80),(19.95,-1.75,1.95),(20,0,.80)),
 (B[2],(39.7,-2.65,1.20),(40,0,.68),(40.05,-2.35,1.10),(40,0,.62)),
 (B[3],(100.12,-1.62,1.62),(99.97,.4,1.27),(100.0,-1.38,1.58),(100,.4,1.27)),
 (B[4],(200.35,-5.0,1.35),(200,0,.98),(199.95,-4.75,1.45),(200,0,.98)),
 (B[5],(200.45,-4.65,1.75),(200,.2,1.0),(200.05,-4.4,1.72),(200,.2,1.0)),
 (B[6],(300.30,-2.55,1.95),(300.02,.4,1.17),(300.0,-2.2,1.88),(300.02,.4,1.17)),
 (B[7],(350.25,-1.95,1.75),(350,.0,.34),(349.95,-1.95,1.55),(350,0,.52)),
 (B[8],(400.4,-4.3,1.8),(400,1.5,1.72),(400.1,-3.9,1.7),(400,1.2,1.42)),
 (B[9],(500.12,-1.95,2.35),(500,.02,.16),(499.97,-1.70,2.12),(500,0,.14)),
 (B[10],(600.25,-1.50,1.78),(600,.45,1.33),(600.05,-1.25,1.72),(600,.45,1.31)),
 (B[11],(599.8,-1.55,1.62),(600,.4,1.24),(600.02,-1.10,1.50),(600,.4,1.20)),
 (B[12],(700.25,-4.0,3.3),(700,-.1,1.05),(700.0,-3.4,3.1),(700,-.5,.80)),
 (B[13],(799.9,-2.7,3.1),(799.85,-.50,0),(800,-3.8,4.9),(800,-.15,0)),
 (B[14],(901.5,-9.9,1.95),(900.85,0,1.62),(901.4,-9.0,1.85),(901.05,0,1.52)),
 (B[15],(902.6,-5.7,1.45),(902.25,0,1.10),(903.7,-5.4,1.35),(903.5,0,.98)),
 (B[16],(950.25,-2.65,.68),(949.97,0,.50),(950.0,-2.35,.56),(949.97,0,.46)),
 (B[17],(1000.2,-3.30,1.50),(1000,0,1.0),(999.95,-3.05,1.42),(1000,0,1.0)),
 (B[18],(1100.3,-4.7,1.35),(1099.95,0,.98),(1100.1,-4.9,1.4),(1100,0,1.22)),
 (B[19],(1200.0,-3.4,2.2),(1200,0,1.80),(1200.1,-3.2,2.1),(1200,0,1.85)),
 (B[20],(1300.30,-3.2,1.75),(1300,0,1.02),(1300.15,-2.75,1.78),(1300,0,.95)),
]
shots(sh,END); cut_holds(CUT)
LP=lambda n,p,par=None:(lambda e:(setattr(e,"parent",par) if par else None,e)[1])(empty(n,p))
finish(END,{"BX":(LP("L1",(100.0,.1,1.86)),(0,0,0)),"SG":(LP("L2",(200.95,.3,2.62)),(0,0,0)),"YR":(LP("L3",(299.62,1.4,2.28)),(0,0,0)),"DA":(LP("L4",(599.55,1.4,2.02)),(0,0,0)),"TX":(LP("L5",(799.85,-1.0,.5)),(0,0,0)),"T2":(LP("L6",(1099.3,2,2.7)),(0,0,0))},exposure=.05)
