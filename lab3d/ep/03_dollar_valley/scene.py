"""03 The dollar is named after a valley. One idea: a green note turns into the valley it is named after, and at the end the valley folds back into the note.
Sets: hook (x 0), rail track USA to sea (RX), Bohemian valley (VX), mine inside (IX), mine mouth (OX), mint (NX), coin (CX), market (KX), ship (SX), desk USA (DX), Canada (AX), Australia (UX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import lib3d
from mathutils import noise
visible=lib3d.visible=visible_j
END=42.4; R=random.Random(3)
CUT=[round(round(x*24)/24,4) for x in(3.08,5.58,7.25,8.42,12.92,14.5,16.5,19.0,21.12,23.48,25.55,27.72,29.42,31.6,34.5,36.04,38.33,39.22,40.12)]
B=[0]+CUT+[60]; sp=lambda i,j=None:[(B[i],B[(i if j is None else j)+1])]
RX,VX,IX,OX,NX,CX,KX,SX,DX,AX,UX=300,700,1000,1100,1200,1300,1400,1600,1900,2000,2200
# ---------- materials ----------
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
def notemat(n):
    m=mat(n,(1,1,1),.75); M[n]=m; N=m.node_tree; b=N.nodes["Principled BSDF"]; t=N.nodes.new("ShaderNodeTexImage"); im=bpy.data.images.get("note.png") or bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),"note.png"))
    if not im.packed_file: im.pack()
    t.image=im; x=N.nodes.new("ShaderNodeMix"); x.data_type="RGBA"; q=[i for i in x.inputs if i.enabled]; q[0].default_value=0; q[2].default_value=(.17,.40,.07,1); N.links.new(t.outputs[0],q[1]); N.links.new(next(o for o in x.outputs if o.enabled),b.inputs["Base Color"]); return m,q[0]
_,GREENV=notemat("noteH"); notemat("noteF")
# ---------- small helpers ----------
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
def tile(name,ch,w=.62,h=None,m="cardb",mi="inkd",d=.06): h=h or w*1.25; t=text3d(name+"t",ch,(0,0,0),h*.86,mi,.008); t.location=(0,-d/2-.004,-h*.31); return grp(name,[box(name+"b",(0,0,0),(w,d,h),m,.012),t])
def bnk(name,w,m="noteF"):
    """flat note, centre at the origin, picture side +z"""
    h=w*800/1440; n=12; v=[(-w/2+w*i/n,-h/2+h*j/6,0) for j in range(7) for i in range(n+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(6) for i in range(n)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); u=me.uv_layers.new(name="UV")
    for p in me.polygons:
        for li,vi in zip(p.loop_indices,p.vertices): x,y,_=v[vi]; u.data[li].uv=(x/w+.5,y/h+.5)
    o=link(bpy.data.objects.new(name,me),m); smooth(o); return o
def rail(name,x,y0,y1,z=0,bed=True):
    boxes(name,[(x+s*.62,(y0+y1)/2,z+.20,.09,y1-y0,.12,0) for s in(-1,1)]+[(x,y0+.35+i*.7,z+.10,1.9,.26,.12,1) for i in range(int((y1-y0)/.7))]+([(x,(y0+y1)/2,z+.02,2.5,y1-y0,.06,2)] if bed else []),["steel_","plv","slab1"],0)
def wagon(name):
    e=empty(name); w=[]; P=[box("wb",(0,0,.62),(2.75,1.3,.16),"redp",.03),box("wb2",(0,0,.50),(1.3,1.2,.12),"dkw",.01),box("wf",(0,-.66,.62),(2.8,.05,.09),"goldl",.01)]
    for y in(-.42,.42):
        h=empty(name+"w",(0,y,.40)); q=[]
        for s in(-1,1): q+=[cyl("wh",(s*.62,0,0),.17,.10,"steel_",rot=(0,PI/2,0),n=20),*[box("wk",(s*.68,0,0),(.02,.05,.30),"redp",.004,rot=(a,0,0)) for a in(0,PI/3,2*PI/3)]]
        q.append(cyl("wa",(0,0,0),.04,1.3,"dkw",rot=(0,PI/2,0),n=10)); parent(q,h); w.append(h); P.append(h)
    parent(P,e); return e,w
def roll(e,w,L,kind="LINEAR",ax=1):
    keys(e,"location",L,kind)
    for h in w: keys(h,"rotation_euler",[(t,(-p[ax]/.17,0,0)) for t,p in L],kind)
# ========== 0 HOOK + 18 LOOP: the note that turns into a valley ==========
NW,ND=3.0,3.0*800/1440; fdx=lambda y:.10*math.sin(3.6*y+.4)
def vz(x,y):
    s=ss((abs(x-fdx(y)*.6)-.16)/1.12); return .90*s*(.80+.34*nz(x,y,1.5,4.))+.075*s*nz(x,y,4.,9.)
nx_,ny_=96,54; v0=[(-NW/2+NW*i/nx_,ND*j/ny_,0) for j in range(ny_+1) for i in range(nx_+1)]
me=bpy.data.meshes.new("NOTE"); me.from_pydata(v0,[],[(j*(nx_+1)+i,j*(nx_+1)+i+1,(j+1)*(nx_+1)+i+1,(j+1)*(nx_+1)+i) for j in range(ny_) for i in range(nx_)]); uvl=me.uv_layers.new(name="UV")
for p in me.polygons:
    for li,vi in zip(p.loop_indices,p.vertices): uvl.data[li].uv=(v0[vi][0]/NW+.5,v0[vi][1]/ND)
NOTE=link(bpy.data.objects.new("NOTE",me),"noteH"); smooth(NOTE); so=NOTE.modifiers.new("s","SOLIDIFY"); so.thickness=.02; so.offset=-1
NOTE.shape_key_add(name="b"); kv=NOTE.shape_key_add(name="val"); kw=NOTE.shape_key_add(name="wav"); kf=NOTE.shape_key_add(name="fold")
XC=.93
for i,(x,y,_) in enumerate(v0): kv.data[i].co=(x*XC,y,vz(x*XC,y)); kw.data[i].co=(x,y,.13*math.sin(2.6*x+.5)+.05*math.sin(5*y)); kf.data[i].co=(x*.90,y,.36*abs(x)**1.15)
def kval(k,L,kind="SINE"): 
    for t,v in L: k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
HK=empty("HK",(0,0,.0)); NOTE.parent=HK
T1=40.12
rk(HK,[(0,(1.32,0,-.05)),(.14,(1.36,0,.03)),(.34,(1.26,0,0)),(1.02,(-.03,0,0)),(1.16,(.05,0,0)),(1.30,(0,0,0)),(T1,(0,0,0)),(41.46,(0,0,0)),(42.10,(1.30,0,.0)),(42.4,(1.32,0,-.05))])
lk(HK,[(0,(0,0,.42)),(.34,(0,0,.46)),(1.0,(0,0,.10)),(1.12,(0,0,.14)),(1.25,(0,0,.10)),(T1,(0,0,.10)),(41.46,(0,0,.10)),(42.10,(0,0,.42)),(42.4,(0,0,.42))])
kval(kw,[(0,1),(.2,.2),(.42,.9),(.8,.3),(1.02,0),(T1,0),(41.5,0),(42.0,.4),(42.4,1)]); kval(kf,[(0,0),(.42,0),(1.02,1),(1.75,0),(T1,0),(40.95,0),(41.3,.7),(41.72,0)]); kval(kv,[(0,0),(.90,0),(1.70,1.06),(1.86,1),(T1,1),(40.95,1),(41.42,0)])
for t,v in((0,0),(.95,0),(1.8,.80),(T1,.80),(40.95,.80),(41.42,0)): GREENV.default_value=v; GREENV.keyframe_insert("default_value",frame=1+t*FPS)
H2=empty("H2",(0,0,.10))   # everything that grows on the valley
PPL=((-.70,.20),(.66,.26),(-1.02,.42),(1.0,.46),(-.62,.62),(.70,.72)); q=random.Random(5); G=[]; n=0
while n<92:
    x,y=q.uniform(-1.34,1.34),q.uniform(.10,ND-.06)
    if abs(x-fdx(y)*.6)<.42 or min(math.hypot(x-a,(y-b-.03)*.8) for a,b in PPL)<.17 or min([9]+[math.hypot(x-a,y-b) for a,b in G])<.105: continue
    G.append((x,y)); o=inst("ht",(CN+[RT[0]])[n%4],(x,y,vz(x,y)-.01),q.random()*6,.001); o.parent=H2; z=q.uniform(.085,.125); t=1.25+.95*(abs(x)/1.4)*.5+q.uniform(0,.5); sk(o,[(t,.001),(t+.18,z*1.25),(t+.28,z*.94),(t+.36,z),(T1,z),(40.90+q.uniform(0,.2),z),(41.28,.001)]); visible(o,[(t+.02,B[1]),(T1,41.27)]); n+=1
    if n%9==0: snd("leaves",t+.1,.35,pitch=1.2)
VIL=[(-.30,.62,.10,.5),(.34,.50,.10,-.4),(-.34,1.02,.095,.2),(.30,.92,.095,-.2),(.36,1.28,.09,-.3),(-.33,.26,.11,.6),(.33,.16,.11,-.5)]
for i,(x,y,s,rz) in enumerate(VIL): o=inst("hh",HU[i%4],(x,y,vz(x,y)-.01),rz,.001); o.parent=H2; t=1.75+.10*i; sk(o,[(t,.001),(t+.16,s*1.3),(t+.26,s*.93),(t+.34,s),(T1,s),(40.92+.02*i,s),(41.22,.001)]); snd("wood_light",t+.14,.45,pitch=1.1+.06*i)
o=inst("hc",CHU,(-.36,1.36,vz(-.36,1.36)-.01),.1,.001); o.parent=H2; sk(o,[(2.05,.001),(2.25,.098),(2.36,.072),(2.46,.078),(T1,.078),(40.92,.078),(41.22,.001)]); snd("bell",2.32,.5,pitch=1.4)
v=[];f=[]; N_=40
for i in range(N_+1): y=ND*(1-i/N_)-.0; w=.052+.02*math.sin(i*.5); x=fdx(y)*.6; v+=[(x-w,y-ND,.030+vz(x,y)),(x+w,y-ND,.030+vz(x,y))]
f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(N_)]; RIV=mesh_("riv",v,f,"riv"); RIV.location=(0,ND,.0); RIV.parent=H2; sk(RIV,[(1.72,(1,.001,1)),(2.62,(1,1,1)),(T1,(1,1,1)),(40.95,(1,1,1)),(41.24,(.001,1,1))]); visible(RIV,[(1.72,B[1]),(T1,41.26)])
snd("paper",.05,1.0,pitch=.7); snd("cloth",.45,.9,pitch=.8); snd("paper",.98,1.3,pitch=.55); snd("ground",1.25,1.1,pitch=.6); snd("stream",1.95,.7,dur=1.1); snd("bird",2.6,.6)
# little people on the slopes at the end
PP=[]
for i,(x,y,j,h) in enumerate(((*PPL[0],"lred",("wool","blue")),(*PPL[1],"blue",("sun","ochr")),(*PPL[2],"leaft",("cap","wine")),(*PPL[3],"ochr",("scarf","teal")),(*PPL[4],"plum",("wool","ochr")),(*PPL[5],"teal",("cap","awr")))):
    g=guy("PP%d"%i,j,"jean","hair2" if i%2 else "hair",h); r=g["root"]; r.parent=H2; r.location=(x,y,vz(x,y)+.005); r.rotation_euler[2]=PI+(.3 if x<0 else -.3); z=.25; sk(r,[(T1,z),(40.86,z),(41.12,.001)]); visible(r,[(T1,41.14)])
    b=bnk("PB%d"%i,.62); b.parent=g["root"]; b.location=(0,.20,1.90); b.rotation_euler=(-PI/2+PI,0,PI); visible(b,[(T1,41.14)])
    ph=i*.13; arms(g,[(T1,(.22,.16,1.80))]+[(T1+.1+ph+.2*k,(.20,.18,1.84-.10*(k%2))) for k in range(5)]); lk(b,[(T1,(0,.20,1.86))]+[(T1+.1+ph+.2*k,(0,.20,1.92-.10*(k%2))) for k in range(5)]); look(g,[(T1,-.1,0)])
snd("crowd",40.12,.6,dur=1.1); snd("paper",40.98,1.0,pitch=.7); snd("wood_light",41.12,.4); snd("cloth",41.55,.9,pitch=.8); snd("paper",42.05,.9,pitch=.7)
box("gt",(0,5,-.05),(60,60,.1),"groundc",0); HILL=lathe("hb",[(9,0),(7.5,.6),(4,1.5),(.1,1.9)],"meadow",(-6,17,-.02),n=40); lathe("hb",[(11,0),(9,.7),(5,1.6),(.1,2.1)],"con3",(7,20,-.02),n=40)
for i,(x,y,z,s) in enumerate(((-2.6,14,5.6,1),(3.4,17,7.0,1.2))): parent([ball("cl",(x+a*s,y,z+b*s),r*s,"bubb",(1.2,.8,.8),16) for a,b,r in((-.8,0,.5),(0,.2,.75),(.85,0,.55))],empty("CL"))
q=random.Random(12)
HC=[]
for i,(x,y,z,s_) in enumerate(((-1.05,-1.35,.02,.62),(-.55,-1.62,.02,.5),(.95,-1.30,.02,.66),(1.22,-1.75,.02,.5),(.45,-1.70,.02,.45),(-1.30,-.75,.02,.5),(1.40,-.60,.02,.5),(-1.22,-1.30,.075,.55))): HC.append((x,y,z,s_,i))
closeset(sp(0)+sp(19))
# ========== 1-3 THE RAIL BACK: America, then the sea ==========
YS=64; YT0=15*(4.90-3.08)/2.5
box("ga",(RX,-20+(YS+20)/2,-.05),(240,YS+20,.1),"wheat",0); box("gs",(RX,YS+300,-2.05),(900,600,.1),"sea",0); rail("RL",RX,-12,YS)
# the green note over the track
GY=YT0+.7
boxes("gf",[(RX+s*2.45,GY,2.15,.22,.22,4.3,0) for s in(-1,1)]+[(RX,GY,4.35,5.4,.26,.24,0)],["redp"],.02)
GN=empty("GN",(RX,GY,4.22)); o=bnk("gn",4.5); o.parent=GN; o.location=(0,0,-1.27); o.rotation_euler=(PI/2,0,0); o.data.materials[0].use_backface_culling=False
rk(GN,[(3.08,(.03,0,0)),(3.7,(-.05,0,0)),(4.3,(.04,0,0)),(4.70,(0,0,0)),(4.98,(1.62,0,0)),(5.3,(1.46,0,0)),(5.7,(1.56,0,0)),(6.3,(1.5,0,0))])
snd("cloth",4.68,1.4,pitch=.6); snd("paper",4.74,1.0,pitch=.5)
WG,WW=wagon("WG"); WL=fold("wl","DOLLAR",2.62,"goldl",.13,(0,-.05,.71)); WL.parent=WG
_Y=[(3.08,0.),(5.58,15.),(7.25,31.),(8.42,46.)]
def YT(t):
    for (a,p),(b,q_) in zip(_Y,_Y[1:]):
        if t<=b or b==8.42: return p+(q_-p)*(max(t,3.08)-a)/(b-a)
roll(WG,WW,[(3.08+.1*i,(RX,YT(3.08+.1*i),.0)) for i in range(54)]); sk(WL,[(3.08,(WL.scale[0],WL.scale[1]*.9,WL.scale[2]))]+[(3.2+.22*i,(WL.scale[0],WL.scale[1]*(1.04 if i%2 else .97),WL.scale[2])) for i in range(23)])
snd("machine",3.10,.8,dur=2.4,pitch=1.2); snd("metal_light",3.5,.4); snd("metal_light",4.0,.4); snd("metal_light",4.45,.4); snd("machine",5.62,.8,dur=1.6,pitch=1.35); snd("machine",7.28,.7,dur=1.1,pitch=1.5)
# America: barn, windpump, water tower, towers with windows, flag
def barn(x,y): 
    P=[(-2.2,0),(2.2,0),(2.2,2.6),(1.3,4.1),(0,4.8),(-1.3,4.1),(-2.2,2.6)]; plate("bn",[P],5,"redp",(x,y+2.5,0),.01,rot=(PI/2,0,0))
    boxes("bt",[(x,y-.06,1.25,2.0,.08,2.5,1),(x-1.05,y-.12,1.25,.12,.08,2.6,0),(x+1.05,y-.12,1.25,.12,.08,2.6,0),(x,y-.12,2.55,2.2,.08,.12,0),(x,y-.12,1.25,.10,.08,2.5,0),(x,y-.08,3.5,.8,.08,.8,0),(x,y-.10,3.5,.6,.08,.6,1)],["wht","dkw"],0)
    for a,b in((P[2],P[3]),(P[3],P[4]),(P[4],P[5]),(P[5],P[6])): L=math.dist(a,b)+.12; box("br",(x+(a[0]+b[0])/2*1.02,y+2.5,(a[1]+b[1])/2+.06),(L,5.5,.12),"slab2",0,rot=(0,-math.atan2(b[1]-a[1],b[0]-a[0]),0))
barn(RX+5.4,20); barn(RX-7.5,33)
def pump(x,y,h=6):
    for a in range(4): curve("pl",[(x+.9*math.cos(a*PI/2+.8),y+.9*math.sin(a*PI/2+.8),0),(x,y,h)],.05,"steel_")
    for z in(1.6,3.2,4.6): r=.9*(1-z/h); curve("pr",[(x+r*math.cos(a*PI/2+.8),y+r*math.sin(a*PI/2+.8),z) for a in range(4)],.03,"steel_",True)
    e=empty("PW",(x,y-.25,h)); parent([box("pb",(.62*math.cos(a),0,.62*math.sin(a)),(.9,.03,.26),"wht",.004,rot=(.35,-a,0)) for a in[i*PI/5 for i in range(10)]]+[cyl("pc",(0,0,0),.12,.12,"redp",rot=(PI/2,0,0),n=16)],e); keys(e,"rotation_euler",[(3,(0,0,0)),(9,(0,14,0))],"LINEAR"); box("pt",(x,y+.7,h),(.05,1.0,.5),"redp",.01)
pump(RX-4.2,17.5); pump(RX+6.8,40,7)
lathe("wt",[(1.3,6.0),(1.6,6.4),(1.6,8.2),(1.2,8.9),(.05,9.4)],"skyscr",(RX-5.2,44,0),n=24); [curve("wtl",[(RX-5.2+1.5*math.cos(a),44+1.5*math.sin(a),0),(RX-5.2+1.1*math.cos(a),44+1.1*math.sin(a),6.2)],.09,"steel_") for a in(.8,2.4,3.9,5.5)]
q=random.Random(8); L=[]; W_=[]
for i in range(26):
    s=-1 if i%2 else 1; x=RX+s*q.uniform(7,24); y=q.uniform(50,61); w=q.uniform(2.6,4.2); h=q.uniform(7,19)*(1.1 if abs(x-RX)<14 else .8); L.append((x,y,h/2,w,w,h,i%3))
    if i%4==0: L.append((x,y,h+.8,w*.6,w*.6,1.8,i%3)); L.append((x,y,h+3,.14,.14,3,1))
    for zz in range(int(h/1.1)-1): 
        for a in range(3): W_.append((x+(a-1)*w*.3,y-w/2-.02,1.2+zz*1.1,w*.19,.05,.62,0)); W_.append((x-s*(w/2+.02),y+(a-1)*w*.3,1.2+zz*1.1,.05,w*.19,.62,0))
boxes("sk",L,["skyscr","skyscr2","skyscr3"],.03); boxes("skw",W_,["wing"],0)
cyl("fp",(RX+3.6,32,4.5),.07,9,"wht",n=12); ball("fpb",(RX+3.6,32,9.05),.16,"goldl")
def flagmesh(name,w,h,kind):
    nx,ny=(26,13) if kind=='us' else (84,56); v=[];f=[];mi=[]
    for j in range(ny+1):
        for i in range(nx+1):
            wt=.5*(1-abs(2*j/ny-1)); u=i/nx if kind=='us' else (wt*i/28 if i<=28 else wt+(1-wt)*(i-28)/(nx-28)); v.append((w*u,0,h*j/ny))
    for j in range(ny):
        for i in range(nx):
            f.append((j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i)); u=(i+.5)/nx; t=(j+.5)/ny
            if kind=="us": m=2 if u<.42 and t>.46 else (0 if j%2==0 else 1)
            elif kind=="cz": m=2 if i<28 else (1 if t>.5 else 0)
            mi.append(m)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me)); [me.materials.append(M[m]) for m in("redp","wht","bluep")]
    for p,m in zip(me.polygons,mi): p.material_index=m
    if kind=="us": d=boxes(name+"st",[(w*(.05+.085*a),-.02,h*(.55+.11*b),.10*h/2,.03,.10*h/2,0) for a in range(5) for b in range(4)],["wht"],0); d.parent=o
    w_=o.modifiers.new("w","WAVE"); w_.use_x=True; w_.use_y=False; w_.use_normal=False; w_.height=.10*h; w_.width=w*.35; w_.narrowness=3/w; w_.speed=.05*w; w_.time_offset=-200; o.rotation_euler=(0,0,0); return o
def flagon(name,x,y,z,w,h,kind):   # the wave runs in the cloth's own z, so the flag is built lying and turned up
    o=flagmesh(name,w,h,kind); o.modifiers.clear(); o.location=(x,y,z); o.shape_key_add(name="b"); ks=[o.shape_key_add(name="w%d"%k) for k in range(2)]
    for i,p in enumerate(o.data.vertices): u=p.co.x/w; [setattr(k.data[i],"co",(p.co.x*.97,.16*h*u*(math.sin if a==0 else math.cos)(u*7),p.co.z-.06*h*u*u)) for a,k in enumerate(ks)]
    for a,k in enumerate(ks): kval(k,[(3+.14*i,(math.sin if a==0 else math.cos)(-i*.9)) for i in range(75 if kind=="cz" else 48)])
    return o
flagon("FU",RX+3.6,32,6.0,4.4,2.7,"us")
for i in range(46):
    s=-1 if i%2 else 1; y=2+i*.95
    if abs(y-GY)<1.2 or 19<y<26 and s>0 or 32<y<39 and s<0: continue
    inst("at",RT[i%2],(RX+s*(3.3+(i*7%5)*1.5),y,0),i,.5+.12*(i%3))
boxes("fnc",[(RX+s*2.3,-6+i*1.6,.40,.09,.09,.80,0) for s in(-1,1) for i in range(38) if abs(-6+i*1.6-GY)>1]+[(RX+s*2.3,y0,z,.05,ln,.08,0) for s in(-1,1) for z in(.35,.65) for y0,ln in((2,17),(33,40))],["wht"],0)
closeset(sp(1,2))
# 3 the sea: a wooden bridge, an old ship, green hills far away
Y3=YT(7.25)
box("gs",(RX,300,-3.05),(900,900,.1),"sea",0); rail("RB",RX,Y3-14,Y3+70,0,False)
boxes("brg",[(RX+s*1.05,Y3+28,-.10,.24,84,.24,0) for s in(-1,1)]+[(RX+s*1.15,Y3-12+i*3,-1.7,.26,.26,3.2,1) for s in(-1,1) for i in range(28)]+[(RX,Y3-12+i*3,-.9,2.6,.16,.16,1) for i in range(28)],["plk","plv"],0)
def ship(name,L=11,W=3.4,low=True,flag="ochr"):
    e=empty(name); v=[];f=[]; n=22; m=9
    for i in range(n+1):
        u=i/n; X=(u-.5)*L; w=W/2*max(.02,math.sin(PI*min(1,.10+u*.98))**.55); zt=1.9+1.2*(2*u-1)**2; zk=-.6
        for j in range(-m,m+1): a=abs(j)/m*PI/2; v.append((X,math.copysign(1,j)*w*math.sin(a)**.7 if j else 0,zk+(zt-zk)*(1-math.cos(a))))
    k=2*m+1
    for i in range(n):
        for j in range(k-1): b=i*k+j; f.append((b,b+1,b+k+1,b+k))
    P=[mesh_("hu",v,f,"hullw"),box("dk",(0,0,1.70),(L*.86,W*.72,.08),"plk",0)]
    for h,r in((.42,.05),(1.0,.07)):
        Q=[]
        for i in range(n+1): u=i/n; w=W/2*max(.02,math.sin(PI*min(1,.10+u*.98))**.55); zt=1.9+1.2*(2*u-1)**2; Q.append(((u-.5)*L,-w-.02,zt*h))
        P.append(curve("st",Q,r,"goldl" if h>.9 else "dkw"))
    for X,h in((-.30*L,6.2),(.02*L,7.8),(.30*L,6.2)):
        P.append(cyl("ma",(X,0,1.5+h/2),.12,h,"dkw",.07,n=14))
        for z,wy,hh in((.42,3.3,2.0),(.80,2.5,1.6))[0 if low else 1:]:
            zz=1.5+h*z; wy*=L/11; P.append(cyl("ya",(X,-.10,zz+hh/2),.05,wy,"dkw",rot=(0,PI/2,0),n=10)); g=10; vv=[];ff=[]
            for j in range(g+1):
                for i in range(g+1): a,b=i/g,j/g; vv.append((X+(a-.5)*wy*(.92+.08*(1-b)),-.14-.55*math.sin(PI*a)**.6*math.sin(PI*(.12+.88*(1-b)))**.8,zz+hh/2-hh*(1-b)))
            for j in range(g):
                for i in range(g): b=j*(g+1)+i; ff.append((b,b+1,b+g+2,b+g+1))
            P.append(mesh_("sl",vv,ff,"creaml"))
        P.append(box("pn",(X+.42,0,1.5+h+.05),(.8,.03,.26),flag,0))
    P.append(curve("bs",[(L/2-.4,0,2.8),(L/2+1.8,0,3.9)],.08,"dkw")); parent(P,e); return e
def foam(e,L,z=.0):
    q=random.Random(1); o=[ball("fm",((q.uniform(-.5,.5))*L,-q.uniform(1.3,1.9),z+q.uniform(-.05,.05)),q.uniform(.10,.24),"wht",(1.6,1,.5),10) for _ in range(26)]; parent(o,e)
SG=ship("SG"); foam(SG,10,.1); SG.scale=(1.0,)*3; keys(SG,"location",[(7.2,(RX-7.0,Y3+20,-3.0)),(8.5,(RX-5.4,Y3+25,-3.0))],"LINEAR"); rk(SG,[(7.2,(.04,.03,.25)),(7.7,(-.04,-.03,.25)),(8.4,(.04,.03,.25))])
for i,(x,y,r,h,m) in enumerate(((-26,170,30,13,"hillf"),(20,185,36,17,"con3"),(-2,215,50,22,"mtn"),(60,200,40,14,"hillf"),(-70,200,44,15,"con3"))): lathe("fh",[(r,0),(r*.75,h*.35),(r*.4,h*.8),(.1,h)],m,(RX+x,y+Y3-40,-3),n=40)
snd("wave",7.35,.8); snd("seagull",7.7,.6)
for i in range(3):
    e=empty("GU%d"%i); parent([ball("gb",(0,0,0),.12,"wht",(1,2,.9),12)],e); 
    for s in(-1,1): h=empty("gw",(0,0,0)); parent([box("w",(s*.35,0,0),(.7,.20,.02),"wht",.005)],h); h.parent=e; rk(h,[(7.2+.11*k,(0,.5*s*(1 if k%2 else -1),0)) for k in range(12)])
    lk(e,[(7.2,(RX+3.8+i*1.2,Y3+16+i*3,5.2+.8*i)),(8.5,(RX+1.0+i*1.4,Y3+27+i*3,6.4+.8*i))],"LINEAR")
for k in(WG,): visible(k,sp(1,3))
closeset(sp(3))
# ========== 4 + 8 THE VALLEY ==========
def hz(x,y):
    c=1.6*math.sin(y*.09); d=abs(x-c); a=ss((d-6.0)/15)*(9+3.0*nz(x,y,.09,2)); b=ss((y-34)/24)*(12+3*nz(x,y,.08,5)); return max(a,b)+.55*nz(x,y,.25,1)*ss((max(d-6,(y-32)))/5)-.02
hf("VT",hz,-46,46,-26,74,92,100,"meadow",(VX,0,0)); 
for i,(x,y,r,h,m) in enumerate(((-34,100,34,26,"hillf"),(24,108,40,30,"mtn"),(-4,135,54,36,"mtn"),(70,110,40,24,"hillf"),(-80,110,40,24,"mtn"))): lathe("vh",[(r,0),(r*.7,h*.38),(r*.35,h*.8),(.1,h)],m,(VX+x,y,-2),n=40)
q=random.Random(11); k=0
VHS=[(-3.6,9,.5),(3.4,12,-.4),(-4.4,14.5,.3),(5.6,16.5,-.5),(-3.4,20,.3),(4.2,21.5,-.3),(-6.6,18,.6),(7.4,11.5,-.7),(-7.2,11,.8),(-1.6,28,.1),(3.4,28.5,-.2),(-6,25,.4),(7.4,25.5,-.4)]
while k<330:
    x,y=q.uniform(-34,34),q.uniform(-14,60); z=hz(x,y)
    if z<1.1 or min(math.hypot(x-a,y-b) for a,b,_ in VHS)<3 or(33<y<45 and abs(x)<13): continue
    if y<2 and abs(x)<9: continue
    inst("vt",CN[k%3] if k%6 else RT[k%2],(VX+x,y,z-.1),q.random()*6,q.uniform(.75,1.35)); k+=1
for i,(x,y,rz) in enumerate(VHS): inst("vhs",HU[i%4],(VX+x,y,max(0,hz(x,y))-.05),rz,1.0)
vis1(inst("vch",CHU,(VX+1.4,33.0,max(0,hz(1.4,33))-.1),0,1.05),sp(4)); vis1(inst("vch2",CHU,(VX-9.6,24.0,hz(-9.6,24)-.1),.3,.8),sp(8))
rail("VR",VX-.9,-26,17)
v=[];f=[]
for i in range(61): y=-26+i; x=2.3+1.3*math.sin(y*.16)+.02*y; w=.75+.12*math.sin(i); v+=[(VX+x-w,y,.05),(VX+x+w,y,.05)]
mesh_("vriv",v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(60)],"riv")
WG2,WW2=wagon("WGB"); wl2=fold("wl2","DOLLAR",2.62,"goldl",.13,(0,-.05,.71)); wl2.parent=WG2
def yv(t): u=min(1,(t-8.42)/2.7); return -15+20.5*(1-(1-u)**2.1)
roll(WG2,WW2,[(8.42+.1*i,(VX-.9,yv(8.42+.1*i),0)) for i in range(29)]); rk(WG2,[(10.9,(0,0,0)),(11.12,(.07,0,0)),(11.35,(-.03,0,0)),(11.55,(0,0,0))]); visible(WG2,sp(4))
snd("machine",8.45,.8,dur=2.2,pitch=1.2); snd("brake",10.3,.5,dur=.8); snd("metal",11.1,.7)
FC=empty("FC",(VX+.45,7.4,0)); fcz=flagon("FZ",0,-.05,3.55,3.0,1.95,"cz"); fcz.parent=FC; parent([cyl("fzp",(0,0,2.8),.07,5.6,"wht",n=12),ball("fzb",(0,0,5.62),.15,"goldl")],FC); lk(FC,[(8,(VX+.45,7.4,-7.5)),(11.12,(VX+.45,7.4,-7.5)),(11.5,(VX+.45,7.4,.25)),(11.66,(VX+.45,7.4,-.08)),(11.8,(VX+.45,7.4,0))]); visible(FC,[(11.12,B[5])]); snd("wood_heavy",11.5,1.0); snd("cloth",11.75,.7)
for i,(x,y,j,h,sk_) in enumerate(((-3.6,5.6,"lred",("scarf","ochr"),"brwn"),(-2.75,7.0,"blue",("cap","wine"),None),(1.2,5.2,"ochr",("wide","brwn"),None),(-4.4,7.4,"leaft",("wide","wine"),None))):
    g=guy("VG%d"%i,j,"brwn","hair",h,s=sk_); z=max(0,hz(x,y)); a=PI+(.5 if x<0 else -.5)*0+math.atan2(-1.6-x,14)*0; visible(g["root"],sp(4)); q0=[]
    walk(g,8.42,10.3,(VX+x*1.9,y+3.2),(VX+x,y),z=z); keys(g["root"],"rotation_euler",[(10.3,tuple(g["root"].rotation_euler)),(10.55,(0,0,PI))]); arms(g,[(10.3,(.26,.1,.9)),(10.7+.05*i,(.34,.10,1.88))]+[(10.88+.05*i+.18*k,(.30 if k%2 else .40,.10,1.80 if k%2 else 1.90)) for k in range(11)])
    for k in("hipL","hipR","knL","knR"): keys(g[k],"rotation_euler",[(10.3,tuple(g[k].rotation_euler)),(10.5,(0,0,0))])
    for k in range(3): t=11.15+.08*i+.42*k; lk(g["root"],[(t,(VX+x,y,z)),(t+.14,(VX+x,y,z+.16)),(t+.28,(VX+x,y,z))])
# the name on the hillside
NAME="JOACHIMSTHAL"; o=text3d("nmw",NAME,(0,0,0),1,"creaml",.1); bpy.context.view_layer.update(); 
def widths(s,sz):
    r=[]; 
    for i in range(1,len(s)+1): o.data.body=s[:i]; bpy.context.view_layer.update(); r.append(o.dimensions.x*sz)
    return r
WD=widths(NAME,1); K_=17.6/WD[-1]; bpy.data.objects.remove(o); q=random.Random(1)
for i,ch in enumerate(NAME):
    x0=(WD[i-1] if i else 0); xc=((x0+WD[i])/2-WD[-1]/2)*K_; l=text3d("NL%d"%i,ch,(0,0,0),K_,"creaml" if i<8 else "goldl",.22); y=40.0; z=3.7+.020*xc*xc; l.location=(VX+xc,y,z); t=19.12+(1.20*i/11 if i<8 else 1.0+.055*(i-7)); t=19.10+.115*i; lk(l,[(19.0,(VX+xc,y,z-7)),(t,(VX+xc,y,z-7)),(t+.24,(VX+xc,y,z+.8)),(t+.36,(VX+xc,y,z-.15)),(t+.46,(VX+xc,y,z))]); visible(l,[(t,B[9])]); boxes("NP%d"%i,[(VX+xc+s*.35,y+.35,z-1.2,.14,.14,3.6,0) for s in(-1,1)],["plv"],0); vis1(S.objects["NP%d"%i],[(t+.36,B[9])])
    if i%2==0: snd("wood_heavy",t+.24,.8,pitch=.75+.03*i)
closeset(sp(4)+sp(8))
# ========== 5 IN THE MINE ==========
def rockw(x,z): return 1.35+.55*nz(x,z,.9,3)+.22*nz(x,z,2.6,7)-.35*ss((abs(x)-1.3)/1.2)*2.2
nx,ny=64,64; v=[(IX-3+6*i/nx,rockw(-3+6*i/nx,-.2+4.4*j/ny),-.2+4.4*j/ny) for j in range(ny+1) for i in range(nx+1)]; mesh_("RW",v,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],"rockb")
hf("RF",lambda x,y:.06*nz(x,y,2,1),-4,4,-5,3,30,30,"rockb",(IX,0,0)); hf("RC",lambda x,y:3.35+.3*nz(x,y,1,1),-4,4,-5,3,30,30,"rockb",(IX,0,0))
boxes("tm",[(IX+s*1.35,.35,1.55,.24,.24,3.1,0) for s in(-1,1)]+[(IX,.35,3.05,3.3,.28,.26,0)],["plv"],.02)
def nug(k):
    q=random.Random(k); v=[]; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1)
    for p in bm.verts: p.co*=q.uniform(.72,1.15)
    me=bpy.data.meshes.new("nug%d"%k); bm.to_mesh(me); bm.free(); me.materials.append(M["silvl" if k%3==0 else "silv"]); return me
NG=[nug(k) for k in range(6)]; RK=[]
for k in range(4): m=nug(20+k); m.materials.clear(); m.materials.append(M["rockb"]); RK.append(m)
VC=(.28,1.38); q=random.Random(4); TH=13.60
for i in range(95): a=q.uniform(0,6.28); r=math.sqrt(q.random()); x=VC[0]+.66*r*math.cos(a); z=VC[1]-.05+.40*r*math.sin(a)+.28*(r*math.cos(a)); s=q.uniform(.07,.13); vis1(inst("ng",NG[i%6],(IX+x,rockw(x,z)-.05,z),q.random()*6,s,q.random()*6),[(TH,B[6])])
for i in range(64):   # the rock in front of it breaks off
    a=q.uniform(0,6.28); r=math.sqrt(q.random()); x=VC[0]+.88*r*math.cos(a); z=VC[1]+.68*r*math.sin(a)+.28*r*math.cos(a); s=q.uniform(.15,.24); o=inst("rk",RK[i%4],(IX+x,rockw(x,z)-.17,z),q.random()*6,s); p=tuple(o.location); lk(o,[(12.9,p),(TH,p)]); toss(o,TH+.012*(i%5),14.45,p,(q.uniform(-1.1,1.1),q.uniform(-2.4,-.7),q.uniform(-.2,1.8)),s*.6,.25,(q.uniform(-7,7),q.uniform(-7,7),0))
for i in range(18): o=inst("ns",NG[i%6],(IX+VC[0],1,VC[1]),0,q.uniform(.035,.06)); toss(o,TH+.05,14.45,(IX+VC[0]+q.uniform(-.4,.4),.9,VC[1]+q.uniform(-.2,.3)),(q.uniform(-1.2,1.2),q.uniform(-2.2,-.8),q.uniform(.6,2.6)),.04,.4,(9,5,0)); visible(o,[(TH+.05,B[6])])
light("POINT","vein",(IX+VC[0],.55,VC[1]+.1),(0,0,0),0,(.75,.88,1),sp(5),shadow_soft_size=.3); _l=S.objects["vein"].data; [(_l.__setattr__("energy",e),_l.keyframe_insert("energy",frame=1+t*FPS)) for t,e in((12.9,0),(TH,0),(TH+.12,70),(TH+.3,42),(14.5,46))]
MI=guy("MI","rust","brwn","hair",("cap","ochr"),c=None); put(MI,0,IX-.72,.30,-.78); parent([box("lm",(0,.13,.20),(.05,.05,.05),"flamy",.01)],MI["head"])
PK=empty("PK"); parent([cyl("ph",(0,0,.05),.018,.95,"plk",n=12),curve("pc",crom([(0,-.36,.38),(0,-.18,.50),(0,0,.53),(0,.18,.50),(0,.36,.38)],6),.030,"steel_")],PK); PK.parent=MI["root"]
PKL=[(12.92,(.10,.18,1.78),-.75),(13.30,(.10,.10,1.86),-1.0),(TH,(.16,.52,1.20),1.05),(TH+.10,(.16,.50,1.22),.98),(14.0,(.14,.38,1.10),.7),(14.5,(.14,.38,1.10),.7)]
lk(PK,[(t,p) for t,p,a in PKL]); rk(PK,[(t,(-a,0,0)) for t,p,a in PKL])
def grip(p,a,d): return (p[0],p[1]-d*math.sin(-(-a))*1.0,p[2]-d*math.cos(a))
arm(MI,"R",[(t,(p[0]+.02,p[1]-.10*math.sin(a),p[2]-.10*math.cos(a))) for t,p,a in PKL]); arm(MI,"L",[(t,(p[0]-.02,p[1]-.36*math.sin(a),p[2]-.36*math.cos(a))) for t,p,a in PKL])
limb(MI,"hipL",[(12.92,(.25,0,0)),(14.5,(.25,0,0))]); limb(MI,"hipR",[(12.92,(-.25,0,0)),(14.5,(-.25,0,0))]); look(MI,[(12.92,.15,0),(TH,-.12,0),(13.95,-.12,0),(14.15,.0,.9),(14.44,.0,1.0)])
snd("cloth",13.36,.5); snd("hammer",TH,1.3,pitch=.8); snd("stone",TH+.05,1.2,pitch=.7); snd("stone",TH+.35,.8); snd("coins",TH+.4,.7,pitch=.8)
parent([cyl("lb",(0,0,.05),.09,.05,"iron"),cyl("lt",(0,0,.32),.09,.05,"iron"),lathe("lf",[(.02,.09),(.045,.13),(.02,.22),(.004,.27)],"flamy",n=12),*[cyl("lr",(.075*math.cos(a),.075*math.sin(a),.18),.008,.26,"iron",n=6) for a in(0,1.57,3.14,4.71)]],empty("LAN",(IX+1.02,.15,2.45)))
light("POINT","lanl",(IX+1.0,-.05,2.55),(0,0,0),60,(1,.62,.28),sp(5),shadow_soft_size=.12); light("AREA","mik",(IX-1.8,-3.0,3.0),(IX,1,1.3),105,(1,.80,.58),sp(5),shape="DISK",size=1.2); light("AREA","mif",(IX+2.2,-2.4,1.6),(IX,1,1.2),30,(.55,.70,1),sp(5),shape="DISK",size=1.5)
closeset(sp(5))
# ========== 6 + 16 THE MINE MOUTH ==========
FLO=lambda x,y:.0
def slope(x,z): return 2.6+.45*z*.55+.6*nz(x,z,.45,8)+.2*nz(x,z,1.7,2)
def mouthwall(n,m_mat,spans):
    nx,ny=80,56; v=[];f=[]; ID=lambda i,j:j*(nx+1)+i
    for j in range(ny+1):
        for i in range(nx+1): x=-9+18*i/nx; z=-.2+9*j/ny; v.append((OX+x,slope(x,z),z))
    for j in range(ny):
        for i in range(nx):
            x=-9+18*(i+.5)/nx; z=-.2+9*(j+.5)/ny
            if abs(x)<1.12 and z<2.35: continue
            f.append((ID(i,j),ID(i+1,j),ID(i+1,j+1),ID(i,j+1)))
    o=mesh_(n,v,f,m_mat); visible(o,spans)
mouthwall("MWA","rockb",sp(6)); mouthwall("MWB","rockb",sp(16)); box("hol",(OX,5.4,1.2),(3.2,.2,3.4),"hole",0); boxes("holw",[(OX+s*1.3,4.0,1.2,.1,3,2.8,0) for s in(-1,1)]+[(OX,4,2.55,2.7,3,.1,0)],["hole"],0)
boxes("por",[(OX+s*1.22,2.35,1.28,.34,.5,2.56,0) for s in(-1,1)]+[(OX,2.35,2.72,3.2,.56,.36,0)],["plv"],.03)
hf("MG",lambda x,y:.03*nz(x,y,1,1)-.03,-10,10,-12,5,40,40,"meadow",(OX,0,0)); hf("MP",lambda x,y:.02+.02*nz(x,y,2,4),-1.5,1.5,-12,4.5,20,40,"earth",(OX,0,0)); rail("MR",OX,-12,4.5,-.06,False)
for i in range(26): q=random.Random(i); s=-1 if i%2 else 1; inst("mt",CN[i%3],(OX+s*q.uniform(2.6,8),q.uniform(3.6,5.6)+1.2,q.uniform(3.4,7.0)),i,q.uniform(.6,1.0))
inst("mt",CN[0],(OX-3.4,1.2,0),1,.9); inst("mt",CN[1],(OX+3.3,1.5,0),1,.95); inst("mt",CN[2],(OX+4.4,-.4,0),1,.7)
q=random.Random(21)   # the flood of silver
for i in range(230):
    t=14.50+1.55*(i/230)**1.15-.25; s=q.uniform(.10,.20); o=inst("fl",NG[i%6],(0,0,0),0,s); p=(OX+q.uniform(-.85,.85),3.0,q.uniform(.4,1.9)); vv=(q.uniform(-1.7,1.7),q.uniform(-9.5,-5.0),q.uniform(.2,3.0)); t0=t
    # already under way at the cut
    if t0<14.5:
        k=14.5-t0; p=(p[0]+vv[0]*k,p[1]+vv[1]*k,max(s,p[2]+vv[2]*k-4.9*k*k)); vv=(vv[0],vv[1],vv[2]-9.81*k); t0=14.5
    toss(o,t0,16.5,p,vv,lambda x,y,s=s,i=i:s*.7+max(0,.62-.10*abs(y+.5))*((i%7)/7)*ss((2.4-abs(x-OX))/1.6)*(1 if i>70 else .2),.35,(q.uniform(-14,14),q.uniform(-8,8),0),.75); visible(o,[(t0,B[7])])
MR=guy("MRN","rust","brwn","hair",("cap","ochr"),smile=False); walk(MR,14.5,16.5,(OX+.35,.9),(OX+.10,-3.6),arms=False); pr=MR["root"]
arms(MR,[(14.4+.18*k,(.30+.10*(k%2),.10,1.92-.12*(k%2))) for k in range(13)]); look(MR,[(14.4,-.1,0),(14.9,-.1,.5),(15.4,-.1,-.4),(16.44,-.1,0)])
for f_ in range(fr(14.5),fr(16.5)+1): MR["root"].rotation_euler=(-.10,0,PI); MR["root"].keyframe_insert("rotation_euler",frame=f_)
[snd("step_gravel",14.62+.21*k,.6) for k in range(9)]
snd("coins_hit",14.52,1.2,pitch=.7); snd("coins",14.75,1.4,pitch=.6); snd("stone",15.0,1.0,pitch=.8); snd("coin_bag",15.3,1.3,pitch=.6); snd("coins",15.65,1.3,pitch=.7); snd("coins_hit",16.05,1.0,pitch=.6)
visible(MR["root"],sp(6))
# 16 today: iron gate, grass on the track, one last nugget
def leafy(n): 
    q=random.Random(5); v=[];f=[]
    for _ in range(n):
        s=q.choice((-1,1)); x,y=OX+q.uniform(-3.6,3.6),q.uniform(-6,2.0); h=q.uniform(.12,.42)*(1.0 if abs(x-OX)>.7 else .7); a=q.uniform(0,6.28); w=.022; b=len(v); d=(math.cos(a)*w,math.sin(a)*w); l=q.uniform(-.1,.1); v+=[(x-d[0],y-d[1],0),(x+d[0],y+d[1],0),(x+l,y+l,h)]; f.append((b,b+1,b+2))
    return mesh_("gr",v,f,"blade")
visible(leafy(1500),sp(16))
GT=empty("GT",(OX-1.02,2.02,.05)); parent([boxes("gt",[(.17+.21*i,0,1.16,.045,.045,2.3,0) for i in range(9)]+[(1.0,0,z,1.95,.05,.08,0) for z in(.2,1.2,2.2)],["steel_"],.006),box("gl",(1.80,-.05,1.2),(.18,.08,.22),"goldl",.02)],GT); rk(GT,[(36.0,(0,0,-1.25)),(36.75,(0,0,-.02)),(36.85,(0,0,-.06)),(36.98,(0,0,0)),(38.3,(0,0,0))]); visible(GT,sp(16)); snd("creak",36.1,.9,dur=.6,pitch=.8); snd("gate",36.75,1.2); snd("wind_soft",36.1,.5,dur=2.1)
LN=inst("LN",NG[0],(0,0,0),0,.085); lk(LN,[(36.04,(OX+.55,1.2,.62)),(36.80,(OX+.55,1.2,.62))]); LN.location=(OX+.55,1.2,.62)
def tub(x,y,rz,m="rust_"):
    e=empty("TUB",(x,y,0)); P=[plate("t1",[[(-.62,0),(.62,0),(.80,.80),(-.80,.80)]],1.5,m,(0,0,.42),.02,rot=(PI/2,0,0)),box("t2",(0,0,1.19),(1.45,1.38,.06),"hole",0),boxes("t3",[(0,s*.76,1.22,1.72,.08,.10,0) for s in(-1,1)]+[(s*.82,0,1.22,.08,1.6,.10,0) for s in(-1,1)],[m],.01)]
    for a in(-.42,.42):
        for s in(-1,1): P.append(cyl("tw",(s*.62,a,.22),.20,.10,"iron",rot=(0,PI/2,0),n=20))
    parent(P,e); e.rotation_euler[2]=rz; return e
M2("rust_",(.40,.17,.07),.85,40,.4); TB=tub(OX-.05,.35,0); visible(TB,sp(16)); grass=[]
for i in range(60): q=random.Random(i); a=(OX+q.uniform(-.6,.6),.35+q.uniform(-.55,.55)); grass.append(curve("tg",[(a[0],a[1],1.18),(a[0]+q.uniform(-.06,.06),a[1],1.32+q.uniform(0,.18))],.012,"blade"))
[visible(o,sp(16)) for o in grass]; fl_=[ball("tf",(OX+.5*math.cos(i*2.4),.35+.45*math.sin(i*1.7),1.42+.05*(i%3)),.055,"petalr" if 0 else ("redp" if i%2 else "ochr"),seg=10) for i in range(9)]; [visible(o,sp(16)) for o in fl_]
LN.location=(OX+.35,-.42,1.30); lk(LN,[(36.04,(OX+.35,-.42,1.31)),(37.02,(OX+.35,-.42,1.31))]); toss(LN,37.02,38.28,(OX+.35,-.42,1.31),(.15,-1.15,.7),.09,.42,(-6,3,0)); visible(LN,sp(16)); snd("metal_light",37.05,.4); snd("coin",37.58,.9,pitch=.7); snd("coin",37.85,.5,pitch=.8)
BD=empty("BD"); parent([ball("bb",(0,0,0),.075,"blue",(.9,1.4,1),14),ball("bh",(0,.085,.07),.052,"blue",seg=12),lathe("bk",[(.014,0),(.002,.045)],"goldl",(0,.13,.07),n=8,rot=(-PI/2,0,0)),box("bt",(0,-.14,.01),(.05,.13,.015),"blue",.004),*[ball("be",(s*.03,.115,.09),.010,"ink",seg=8) for s in(-1,1)]],BD); BD.scale=(1.7,)*3; BD.rotation_euler=(0,0,PI-.6); lk(BD,[(36.04,(OX-.62,-.38,1.36)),(36.9,(OX-.62,-.38,1.36)),(37.0,(OX-.62,-.38,1.44)),(37.1,(OX-.62,-.38,1.36)),(37.86,(OX-.62,-.38,1.36)),(38.25,(OX-1.9,-1.4,2.6))]); rk(BD,[(36.04,(0,0,PI-.6)),(36.4,(0,0,PI+.5)),(37.1,(0,0,PI+.9)),(37.8,(0,0,PI-.5))]); visible(BD,sp(16)); snd("bird",36.35,.7); snd("wings",37.88,.7)
closeset(sp(6)+sp(16))
# ========== 7 THE MINT: a big coin is struck, lifted, too heavy ==========
def coinmesh(name,r=.30,t=.05,letters=False,mark="hill"):
    P=[lathe("c",[(.96*r,-t/2),(r,-t/2+.12*t),(r,t/2-.12*t),(.97*r,t/2),(.93*r,t/2),(.92*r,t/2-.10*t)],"silv",n=72),lathe("cr",[(.70*r,t/2-.02*t),(.71*r,t/2+.05*t),(.735*r,t/2+.05*t),(.745*r,t/2-.02*t)],"silvl",n=64)] 
    if not letters: P+=[ball("cd",(.835*r*math.cos(a),.835*r*math.sin(a),t/2-.05*t),.030*r,"silvl",(1,1,.6),10) for a in[i*2*PI/36 for i in range(36)]]
    if mark=="hill":   # two hills, a sun and two crossed hammers: invented
        P+=[plate("m1",[[(-.60*r,-.22*r),(-.28*r,.16*r),(0,-.14*r),(.28*r,.16*r),(.60*r,-.22*r),(.45*r,-.44*r),(0,-.60*r),(-.45*r,-.44*r)]],.24*t,"silvd",(0,0,t/2),.004),cyl("sn",(0,.34*r,t/2),.13*r,.22*t,"silvl",n=24,bev=.002)]
        P+=[box("rh",(.17*r*math.cos(a),.34*r+.0+.17*r*math.sin(a)+.0,t/2),(.10*r,.022*r,.16*t),"silvl",0,rot=(0,0,a)) for a in[i*PI/6 for i in range(12)]]
        for s in(-1,1): P+=[box("hh",(0,-.32*r,t/2+.12*t),(.46*r,.045*r,.12*t),"silvl",.002,rot=(0,0,s*.8)),box("hd",(s*.15*r,-.32*r+.155*r,t/2+.13*t),(.07*r,.19*r,.16*t),"silvl",.003,rot=(0,0,s*.8))]
    e=grp(name,P); return bake(name,e)
CO=coinmesh("CO"); BL=bake("BLK",grp("b",[lathe("c",[(.96*.30,-.025),(.30,-.019),(.30,.019),(.96*.30,.025)],"silvd",n=64)]))
box("nw",(NX,3.0,3.2),(12,.2,7.4),"wallm",0); box("nf",(NX,0,-.05),(12,9,.1),"plv",0); boxes("nb",[(NX-2.6+1.3*i,2.85,2.2,.16,.14,4.6,0) for i in range(5)]+[(NX,2.85,3.3,6,.15,.2,0)],["dkw"],.01)
box("nt",(NX,0,.93),(2.3,1.0,.14),"plk",.02); boxes("ntl",[(NX+s*1.0,y,.43,.14,.14,.86,0) for s in(-1,1) for y in(-.38,.38)],["plv"],.01)
box("ntp",(NX,-.40,.44),(2.0,.05,.80),"plk",.01); cyl("ns",(NX,.06,1.05),.36,.12,"iron",.40,n=40); THT=1.115
KA=16.98; NC=inst("NC",CO,(NX,.06,THT+.025)); NB=inst("NB",BL,(NX,.06,THT+.025)); visible(NB,[(16.5,KA)]); visible(NC,[(KA,B[8])])
MM=guy("MM","apr","brwn","hair2",("cap","wine"),ap="brwn"); put(MM,0,NX,.92,PI)
HMM=empty("HMM"); parent([cyl("hh",(0,0,-.05),.022,.62,"plk",n=12),cyl("hd",(0,.0,.28),.095,.30,"iron",rot=(PI/2,0,0),n=24)],HMM); HMM.parent=MM["root"]
HL=[(16.5,(.12,.30,1.86),.5),(16.68,(.12,.24,1.92),.7),(KA,(.06,.50,1.30),-1.42),(KA+.08,(.06,.50,1.38),-1.30),(17.22,(.40,.28,1.24),-.6),(17.42,(.62,.16,.98),0.),(19,(.62,.16,.98),0)]
lk(HMM,[(t,p) for t,p,a in HL]); rk(HMM,[(t,(a,0,0)) for t,p,a in HL]); visible(HMM,[(16.5,17.42)])
lk(NC,[(KA,(NX,.06,THT+.025)),(KA+.06,(NX,.06,THT+.07)),(KA+.12,(NX,.06,THT+.025)),(17.42,(NX,.06,THT+.025)),(17.78,(NX,.10,1.60)),(17.95,(NX,.10,1.55)),(18.12,(NX,.08,1.62)),(18.24,(NX,.06,1.60))]); lk(NC,[(18.24,(NX,.06,1.60)),(18.44,(NX,-.16,1.30)),(18.52,(NX,-.16,1.345)),(18.60,(NX,-.16,1.30)),(18.94,(NX,-.16,1.30))]); rk(NC,[(17.42,(0,0,0)),(17.78,(1.25,.04,0)),(17.95,(1.22,-.05,0)),(18.12,(1.25,.05,0)),(18.24,(1.25,0,0)),(18.44,(1.33,.03,0)),(18.52,(1.28,-.03,0)),(18.62,(1.30,0,0)),(18.94,(1.30,0,0))])
box("wdg",(NX,.03,1.02),(.24,.16,.10),"dkw",.01); vis1(S.objects["wdg"],[(18.40,B[8])]) if 0 else visible(S.objects["wdg"],[(-2,-1)])
arm(MM,"R",[(t,(p[0]+.02,p[1]-.16*math.sin(-a),p[2]-.16*math.cos(a))) for t,p,a in HL[:5]]+[(17.44,(.31,.82,1.18)),(17.78,(.31,.82,1.60)),(17.95,(.31,.82,1.55)),(18.12,(.31,.84,1.62)),(18.24,(.31,.86,1.60)),(18.36,(.34,.70,1.40)),(18.62,(.34,.52,1.25)),(18.94,(.34,.52,1.25))])
arm(MM,"L",[(16.5,(-.20,.62,1.12)),(17.2,(-.20,.62,1.12)),(17.44,(-.31,.82,1.18)),(17.78,(-.31,.82,1.60)),(17.95,(-.31,.82,1.55)),(18.12,(-.31,.84,1.62)),(18.24,(-.31,.86,1.60)),(18.36,(-.34,.70,1.40)),(18.62,(-.34,.52,1.25)),(18.94,(-.34,.52,1.25))])
look(MM,[(16.5,.25,0),(KA,.35,0),(17.5,.35,0),(17.8,-.05,.0),(17.95,-.02,.12),(18.12,-.02,-.12),(18.44,.35,0),(18.94,.25,0)]); lk(MM["root"],[(16.5,(NX,.92,0)),(18.3,(NX,.92,0)),(18.44,(NX,.92,.06)),(18.56,(NX,.92,0))])
q=random.Random(6)
for i in range(22): a=q.uniform(0,6.28); o=ball("spk",(0,0,0),.012,"flamy",seg=6); toss(o,KA,KA+.5,(NX+.30*math.cos(a),.06+.25*math.sin(a),THT+.05),(2.0*math.cos(a),1.8*math.sin(a),q.uniform(.8,2.6)),.9,.2,step=1); visible(o,[(KA,KA+.42)])
for i in range(16):
    x,y,k=((-.78,-.10,i) if i<6 else (.80,-.05,i-6) if i<12 else (.74,.30,i-12)); o=inst("st",CO,(NX+x+.012*(i%3),y+.01*(i%2),1.02+.046*k),i,.62); z=o.location[2]; lk(o,[(18.40,tuple(o.location)),(18.44,tuple(o.location)),(18.52,(o.location[0],y,z+.03+.006*k)),(18.62,(o.location[0],y,z))])
snd("cloth",16.62,.4); snd("metal_heavy",KA,1.5,pitch=.8); snd("clang",KA+.02,.6); snd("wood",17.42,.4); snd("metal_plate",17.46,.5); snd("breath",17.6,.6,pitch=.8); snd("metal_plate_heavy",18.44,1.4,pitch=.7); snd("wood_heavy",18.45,1.2,pitch=.6); snd("coins_hit",18.53,.6)
light("AREA","nk",(NX-1.8,-2.6,3.2),(NX,.2,1.2),135,(1,.82,.60),sp(7),shape="DISK",size=1.0); light("AREA","nf",(NX+2.2,-2.6,2.0),(NX,.2,1.2),50,(.7,.82,1),sp(7),shape="DISK",size=1.8); light("POINT","nfi",(NX-1.9,2.2,1.4),(0,0,0),70,(1,.45,.15),sp(7),shadow_soft_size=.3)
closeset(sp(7))
for x,y,z,s_,i in HC: o=inst('hco',CO,(x,y,z),i*1.3,s_,.0 if i!=7 else .16); vis1(o,sp(0)+sp(19)); _seen.add(o.name)
# ========== 9 THE COIN WITH THE LONG NAME ==========
CR_=.78; CB=inst("CB",coinmesh("COL",.78,.11,True),(0,0,0)); CE=empty("CE",(CX,0,1.86)); CB.parent=CE; CB.rotation_euler=(PI/2,0,0)
LONG="JOACHIMSTHALER"
for i,ch in enumerate(LONG):
    a=math.radians(214-248*i/13); r=.785*CR_+.012; l=text3d("CL%d"%i,ch,(0,0,0),.245,"inkd" if i<12 else "redp",.022,rot=(PI/2,0,0)); e=empty("CLe%d"%i,(r*math.cos(a)*1.045,-.052,r*math.sin(a)*1.045)); l.parent=e; l.location=(0,-.01,-.089); l.rotation_euler=(PI/2,0,0); e.rotation_euler=(0,PI/2-a,0); e.parent=CE
    t=21.30+.135*i; t=t if i<12 else 21.30+.135*12+.12+.09*(i-12); sk(e,[(21.12,.001),(t,.001),(t+.12,1.35),(t+.2,.95),(t+.26,1)]); visible(e,[(t,B[10])]); snd("metal_light",t+.1,.45,pitch=1.0+.03*i)
rk(CE,[(21.12,(0,0,-.75)),(21.55,(0,0,.10)),(22.2,(0,0,-.10)),(22.9,(0,0,.08)),(23.42,(0,0,0))]); lk(CE,[(21.12,(CX,0,2.1)),(21.34,(CX,0,1.80)),(21.44,(CX,0,1.90)),(21.54,(CX,0,1.80)),(23.4,(CX,0,1.80))]); snd("metal_plate",21.34,1.0,pitch=.7)
box("ct",(CX,.3,.95),(6,1.9,.14),"table",.02); boxes("ctf",[(CX+k*.7,-.50,.42,.66,.08,.92,0) for k in range(-4,5)],["dkw"],.02); box("ctb",(CX,-.40,.42),(6,.05,.94),"plv",0); box("cwl",(CX,2.2,2),(9,.1,6),"wallk",0); box("cfl",(CX,0,-.10),(12,9,.1),"plv",0)
box("cst",(CX,0,1.045),(.5,.24,.06),"dkw",.01)
for i in range(30): k=(i%10); x,y=((-1.12,.42),(1.12,.42),(-.95,-.25) if 0 else (1.45,.05))[i//10]; inst("cs",CO,(CX+x+.01*(i%3),y,1.045+.05*k*.9),i,.82)
for i in range(9): inst("cl",CO,(CX+(-1.0+.25*i),-.42+.10*(i%3),1.04),i,.42)
light("AREA","ck",(CX-1.6,-2.8,3.6),(CX,0,1.8),120,(1,.90,.76),sp(9),shape="DISK",size=1.2); light("AREA","cf",(CX+2.2,-2.6,1.8),(CX,0,1.7),55,(.7,.82,1),sp(9),shape="DISK",size=2.0)
closeset(sp(9))
# ========== 10 + 11 THE MARKET ==========
ZW=1.97; TW=.150; X0=KX-14*TW/2+TW/2-.12
paving("KP",KX-8,KX+8,-5,20,.8,.7,["slab0","slab1","slab2"],.08)
for i,(x,y,k) in enumerate(((-7.5,8,0),(-4.4,8.6,1),(-1.2,8.8,2),(2.0,8.6,3),(5.2,8.2,1))): inst("kh",HU[k],(KX+x,y,0),0,1.25)
inst("kc",CHU,(KX+.9,15,0),0,1.1)
def stall(x,y,m1="awr",m2="aww",w=2.6):
    boxes("sf",[(x+s*w/2,y+t*.55,1.25,.09,.09,2.5,0) for s in(-1,1) for t in(-1,1)]+[(x,y,.86,w+.1,1.2,.08,0),(x,y-.56,.45,w,.05,.8,1)],["plv","plk"],.01); n=8
    for i in range(n): box("aw",(x-w/2+w*(i+.5)/n,y-.12,2.62),(w/n,1.6,.04),m1 if i%2 else m2,0,rot=(.30,0,0)); plate("as",[[(-w/n/2,0),(w/n/2,0),(w/n/2,-.12),(0,-.20),(-w/n/2,-.12)]],.03,m1 if i%2 else m2,(x-w/2+w*(i+.5)/n,y-.89,2.39),.003,rot=(PI/2,0,0))
stall(KX-.15,2.0,w=3.0); stall(KX-4.6,3.6,"bluep","aww"); stall(KX+4.6,3.4,"leaft","aww")
for i in range(44): q=random.Random(i); a,b=i%11,i//11; ball("fr",(KX-1.35+a*.24+q.uniform(-.02,.02),1.62+b*.21,.985),.085,("redp","ochr","leaft")[(a//4)%3],seg=14)
MC=guy("MC","leaft","brwn","hair",("wide","brwn"),ap="apr"); put(MC,0,KX-.35,2.95,PI); arm(MC,"R",[(23.48,(.2,.42,1.02)),(24.2,(.2,.42,1.02)),(24.5,(.17,.14,1.66)),(25.5,(.17,.16,1.66))]); arm(MC,"L",[(23.48,(-.2,.42,1.02)),(25.5,(-.2,.42,1.02))]); look(MC,[(23.48,.1,-.3),(24.1,.1,.2),(24.55,.1,.45),(25.0,.15,-.35),(25.5,.1,.2)])
BX_=KX+1.10; BU=guy("BU","blue","brwn","hair2",("wide","wine"),c="blue"); put(BU,0,BX_+.12,.55,PI/2)
BU["mo"]=ball("mo",(0,.108,.045),.030,"mouth",(.9,.45,1.1),14); BU["mo"].parent=BU["head"]; sk(BU["mo"],[(23.48,.5)]+[(23.6+.1*k,(1.25 if k%2 else .45)) for k in range(14)]+[(25.1,.5)]); arm(BU,"R",[(23.48,(.25,.2,1.0)),(23.8,(.26,.36,1.28)),(24.2,(.30,.30,1.12)),(24.6,(.26,.36,1.30)),(25.0,(.30,.30,1.12)),(25.5,(.25,.2,1.0))]); arm(BU,"L",[(23.48,(-.25,.2,1.0)),(23.9,(-.28,.34,1.15)),(24.4,(-.26,.36,1.30)),(24.9,(-.28,.30,1.10)),(25.5,(-.25,.2,1.0))]); look(BU,[(23.48,0,0),(23.9,-.12,0),(24.9,-.2,0),(25.3,.1,0)])
XM=BX_-.06; STEP=.092; TIL=[]; HWAY=empty("LEFT",(X0-.075,0,0)); 
for i,ch in enumerate(LONG):
    tl=tile("LT%d"%i,ch,.144,.21,"cardb" if i<8 else "cardb","inkd" if i<8 else "inkd",.02); xf=X0+TW*i; t0=23.62+STEP*i; t1=23.62+STEP*13+.12
    # the tile starts at the mouth and is pushed to the left by the ones behind it
    L_=[(t0,(XM,.42,1.58))]+[(23.62+STEP*j,(XM-(XM-(X0+TW*13))-TW*(j-i)+TW*0,.42,ZW+.05*math.sin((X0+TW*13-TW*(j-i)-KX)*3))) for j in range(i+1,14)]+[(t1,(xf,.42,ZW))]
    if i==13: L_=[(t0,(XM,.42,1.58)),(t1,(xf,.42,ZW))]
    lk(tl,L_,"LINEAR"); sk(tl,[(t0,.2),(t0+.09,1)]); visible(tl,[(t0,B[11])]); TIL.append(tl); snd("card",t0+.02,.55,pitch=.9+.02*i)
for i,(x,y,j,p,h,s) in enumerate(((1.75,.95,"plum","wine",("scarf","ochr"),"plum"),(2.25,.35,"ochr","brwn",("cap","teal"),None),(2.75,1.0,"teal","blck",("wide","blck"),None))):
    g=guy("KQ%d"%i,j,p,"hair",h,False,c=None if s else j,s=s); put(g,0,KX+x-.10,y+.25,PI/2+.5); arms(g,[(23.48,(.10,.24,1.12)),(25.5,(.10,.24,1.12))]); look(g,[(23.48,0,0),(24.0+.2*i,-.15,.3),(24.6+.15*i,.1,-.2),(25.2,-.25,0)]); rk(g["hipL"],[(23.5+.2*k,(.22 if k%2 else .05,0,0)) for k in range(11)])
for i in range(4): snd("step_stone",24.0+.4*i,.3)
q=random.Random(3)
for i in range(6): g=guy("KW%d"%i,("wine","teal","ochr","blue","leaft","plum")[i],"brwn","hair",(("scarf","cap","wide")[i%3],("ochr","wine","brwn","awr")[i%4]),s="brwn" if i%3==0 else None); a=KX+(-5 if i%2 else 5); b=KX+(5 if i%2 else -5); y=5.2+.5*i; walk(g,23.4,27.8,(a+.7*i,y),(a+(b-a)*.45+.7*i,y))
closeset([]) if 0 else None
# 11 the same tiles on a string, big scissors
SG_=.0; TS=25.55; C1=26.18; WS=.216; XA=KX-7*WS; ZC=2.30; YC=.30
def tiles2():
    A=empty("HA",(XA-.20,YC,ZC+.23)); Bq=empty("HB",(XA+14*WS+.20,YC,ZC+.23))
    for i,ch in enumerate(LONG):
        tl=tile("T2%d"%i,ch,.204,.31,"cardb","inkd",.03); x=XA+WS*(i+.5); s_=.05*math.sin(PI*(i+.5)/14); P=[tl,box("pg",(0,-.02,.17),(.03,.05,.07),"redp",.006)]; P[1].parent=tl; h=A if i<8 else Bq; tl.parent=h; tl.location=(x-h.location[0],0,-.23-s_); rk(tl,[(25.55,(.0,.05*(-1)**i,0)),(25.85,(0,-.05*(-1)**i,0)),(C1,(0,.02*(-1)**i,0))]); T2.append(tl)
    for h,a,b in((A,XA-.20,XA+8*WS),(Bq,XA+8*WS,XA+14*WS+.20)): c=curve("str",[(a+(b-a)*k/12-h.location[0],.02,-.03-.05*math.sin(PI*((a+(b-a)*k/12)-XA)/(14*WS)) if XA<a+(b-a)*k/12<XA+14*WS else -.0) for k in range(13)],.010,"dkw"); c.parent=h
    return A,Bq
T2=[]; HA_,HB_=tiles2(); [visible(h,sp(11)) for h in(HA_,HB_)]
rk(HA_,[(25.55,(0,0,0)),(C1,(0,0,0))]); keys(HA_,"rotation_euler",[(C1,(0,0,0)),(C1+.10,(0,.16,0)),(C1+.42,(0,1.42,0)),(C1+.60,(0,1.72,0)),(C1+.80,(0,1.50,0)),(27.6,(0,1.58,0))],"QUAD")
rk(HB_,[(25.55,(0,0,0)),(C1,(0,0,0)),(C1+.16,(0,-.17,0)),(C1+.34,(0,.10,0)),(C1+.54,(0,-.06,0)),(26.85,(0,0,0)),(27.6,(0,0,0))])
for i in range(8,14): t=27.02+.045*(i-8); x,_,z=T2[i].location; lk(T2[i],[(25.55,(x,0,z)),(t,(x,0,z)),(t+.12,(x,-.12,z+.07)),(t+.26,(x,0,z))]); snd("card",t+.12,.5,pitch=1+.04*(i-8))
[boxes("po",[(XA-.20 if s<0 else XA+14*WS+.20,YC+.05,1.20,.10,.10,2.42,0)],["plv"],.01) for s in(-1,1)]; [visible(o,sp(11)) for o in S.objects if o.name.startswith("po") and o.name not in _seen and o.type=="MESH" and len(o.data.vertices)==8]
SC=empty("SC"); bl=[]
for s in(-1,1):
    e=empty("SCB"); parent([plate("sb",[[(-.035,0),(.045,0),(.030,.55),(0,.74),(-.03,.5)]] if s>0 else [[(-.045,0),(.035,0),(.03,.5),(0,.74),(-.030,.55)]],.022,"steel_",(0,0,s*.013),.004),curve("sh",crom([(0,0,0),(s*.05,-.18,0),(s*.12,-.34,0)],6),.026,"redp"),curve("sr",[(s*.17+.115*math.cos(a),-.46+.14*math.sin(a),0) for a in[k*2*PI/28 for k in range(28)]],.030,"redp",True)],e); e.parent=SC; bl.append((s,e))
parent([cyl("sp",(0,0,.02),.030,.06,"goldl",n=16)],SC); XS=XA+8*WS
SC.rotation_euler=(PI/2,0,0)
lk(SC,[(25.55,(XS,YC-.16,1.10)),(25.80,(XS,YC-.16,1.58)),(26.04,(XS,YC-.16,1.80)),(C1,(XS,YC-.16,1.88)),(26.34,(XS-.1,YC-.3,1.80)),(26.80,(XS-2.3,YC-1.8,1.45))])
for s,e in bl: rk(e,[(25.55,(0,0,s*.12)),(25.80,(0,0,-s*.52)),(26.04,(0,0,-s*.52)),(C1,(0,0,s*.03)),(26.40,(0,0,-s*.10)),(26.8,(0,0,s*.02))])
visible(SC,[(25.55,26.80)]); snd("scissors",25.72,.6,pitch=.8); snd("scissors",C1-.04,1.5,pitch=.7); snd("cards_fan",C1+.40,.9); snd("wood_light",C1+.58,.7); snd("cloth",26.6,.3)
BO=guy("BO","leaft","brwn","hair",("wide","brwn"),ap="apr"); put(BO,0,KX+.72,1.25,PI); visible(BO["root"],sp(11)); arms(BO,[(25.55,(.16,.40,1.15)),(26.2,(.16,.40,1.15)),(26.5,(.30,.18,1.80)),(26.9,(.34,.16,1.72)),(27.1,(.16,.36,1.25)),(27.2,(.05,.38,1.25)),(27.3,(.16,.36,1.25)),(27.4,(.05,.38,1.25)),(27.6,(.14,.36,1.25))]); look(BO,[(25.55,.15,.4),(26.15,.2,.3),(26.4,.0,.5),(27.0,.1,0),(27.6,.1,0)]); snd("fist",27.2,.5,pitch=1.6); snd("fist",27.4,.5,pitch=1.6)
for o_ in(MC,BU): visible(o_["root"],sp(10))
for i in range(3): visible(S.objects["KQ%d"%i],sp(10))
closeset(sp(10,11))
# ========== 12 + 13 THE SHIP CARRIES THE WORD NORTH, THEN TO ENGLAND ==========
SH=ship("SH",9.0,3.2,False,"awr"); foam(SH,8.6,.05)
def bob(spans):
    for a,b in spans:
        L=[(a+i*.35,(SX+(-.55+1.1*(a+i*.35-a)/(b-a)),0,-.62+.09*math.sin(2.6*(a+i*.35)))) for i in range(int((b-a-.06)/.35)+1)]; lk(SH,L+[(b-.06,(SX+.52,0,-.62))]); rk(SH,[(t,(.035*math.sin(2.2*t),.028*math.cos(2.0*t),0)) for t,_ in L])
bob([sp(12)[0],sp(13)[0]])
box("SEAN",(SX,60,-1.0),(400,200,.1),"seaN",0); visible(S.objects["SEAN"],sp(12)); box("SEAE",(SX,60,-1.0),(400,200,.1),"sea",0); visible(S.objects["SEAE"],sp(13))
q=random.Random(2)
WAV=[]
for i in range(60): x,y=q.uniform(-7,7),q.uniform(-4.5,16); o=ball("wv",(SX+x,y,-.93),q.uniform(.10,.24),"wht",(2.2,.35,.16),10); lk(o,[(27.7,(SX+x+1.4,y,-.95)),(31.6,(SX+x-1.4,y,-.93))],"LINEAR")
SW=.80; HT=1.02; YH=-1.86; ZH=1.02
def slot(n,i): return (i-(n-1)/2)*SW
def st_(name,ch,L,spans,gold=False):
    tl=tile(name,ch,.75,HT,"cardb","inkd" if not gold else "redp",.09); tl.parent=SH; lk(tl,[(t,(x,YH+(dy),z)) for t,x,dy,z in L]); visible(tl,spans); return tl
box("rk1",(0,0,0),(5.0,.10,.12),"dkw",.01).parent=SH; S.objects["rk1"].location=(0,-1.80,.44); box("rk2",(0,-1.74,1.02),(4.95,.06,1.2),"hullw",.01).parent=SH; box("rk3",(0,0,0),(5.0,.10,.12),"dkw",.01).parent=SH; S.objects["rk3"].location=(0,-1.80,1.60)
a12=sp(12); D0=28.56; e12=B[13]-.07
T=st_("s1","T",[(27.72,slot(6,0),0,ZH),(D0,slot(6,0),0,ZH),(D0+.14,slot(6,0),-.4,ZH+.35),(D0+.55,slot(6,0)-.3,-.9,-1.2)],[(27.72,D0+.56)]); rk(T,[(D0,(0,0,0)),(D0+.55,(1.4,.8,0))])
T=st_("s2","H",[(27.72,slot(6,1),0,ZH),(D0+.08,slot(6,1),0,ZH),(D0+.22,slot(6,1),-.4,ZH+.35),(D0+.63,slot(6,1)-.1,-.9,-1.2)],[(27.72,D0+.64)]); rk(T,[(D0+.08,(0,0,0)),(D0+.63,(1.6,-.7,0))])
st_("s3","D",[(28.62,slot(5,0),-.25,4.6),(28.70,slot(5,0),-.25,4.4),(29.02,slot(5,0),0,ZH-.05),(29.10,slot(5,0),0,ZH+.07),(29.18,slot(5,0),0,ZH),(e12,slot(5,0),0,ZH)],[(28.62,B[13])],True)
for k,ch in enumerate("ALER"): st_("s4%d"%k,ch,[(27.72,slot(6,k+2),0,ZH),(28.72,slot(6,k+2),0,ZH),(28.98,slot(5,k+1),0,ZH),(e12,slot(5,k+1),0,ZH)],a12)
snd("splash",D0+.52,.9); snd("splash",D0+.62,.7,pitch=.9); snd("wood",29.02,1.2,pitch=.8); snd("wave",27.85,.6); snd("cloth",27.9,.5,pitch=.7)
a13=sp(13); E0=30.02; e13=B[14]-.07
st_("d1","D",[(29.42,slot(5,0),0,ZH),(E0+.2,slot(5,0),0,ZH),(E0+.44,slot(6,0),0,ZH),(e13,slot(6,0),0,ZH)],a13,True)
T=st_("d2","A",[(29.42,slot(5,1),0,ZH),(E0,slot(5,1),0,ZH),(E0+.14,slot(5,1),-.4,ZH+.35),(E0+.55,slot(5,1)-.3,-.9,-1.2)],[(29.42,E0+.56)]); rk(T,[(E0,(0,0,0)),(E0+.55,(1.4,.8,0))])
st_("d3","O",[(30.0,slot(6,1),-.25,4.8),(30.14,slot(6,1),-.25,4.6),(30.46,slot(6,1),0,ZH-.05),(30.54,slot(6,1),0,ZH+.07),(30.62,slot(6,1),0,ZH),(e13,slot(6,1),0,ZH)],[(30.0,B[14])],True)
st_("d4","L",[(29.42,slot(5,2),0,ZH),(E0+.2,slot(5,2),0,ZH),(E0+.44,slot(6,2),0,ZH),(e13,slot(6,2),0,ZH)],a13)
T=st_("d5","E",[(29.42,slot(5,3),0,ZH),(30.36,slot(5,3),0,ZH),(30.50,slot(5,3)+.1,-.4,ZH+.35),(30.90,slot(5,3)+.4,-.9,-1.2)],[(29.42,30.92)]); rk(T,[(30.36,(0,0,0)),(30.90,(1.4,-.8,0))])
st_("d6","L",[(30.3,slot(6,3),-.25,4.8),(30.42,slot(6,3),-.25,4.6),(30.72,slot(6,3),0,ZH-.05),(30.80,slot(6,3),0,ZH+.07),(30.88,slot(6,3),0,ZH),(e13,slot(6,3),0,ZH)],[(30.3,B[14])],True)
T=st_("d8","A",[(30.42,slot(6,4),-.25,4.8),(30.54,slot(6,4),-.25,4.6),(30.86,slot(6,4),0,ZH-.05),(30.94,slot(6,4),0,ZH+.07),(31.02,slot(6,4),0,ZH),(e13,slot(6,4),0,ZH)],[(30.42,B[14])],True)
st_("d7","R",[(29.42,slot(5,4),0,ZH),(E0+.2,slot(5,4),0,ZH),(E0+.44,slot(6,5),0,ZH),(e13,slot(6,5),0,ZH)],a13)
snd("wood",30.46,1.1,pitch=.85); snd("splash",E0+.52,.8); snd("wood",30.72,1.0,pitch=.95); snd("wood",30.86,1.1,pitch=.75); snd("splash",30.88,.6); snd("seagull",29.7,.6); snd("wave",31.0,.5)
SA=guy("SA","blue","brwn","hair",("cap","awr")); SA["root"].parent=SH; SA["root"].location=(-2.9,-.5,1.95); SA["root"].rotation_euler[2]=PI-.4; arm(SA,"R",[(27.72+.24*k,(.36,.10,1.86-.16*(k%2))) for k in range(17)]); arm(SA,"L",[(27.7,(-.2,.3,1.0)),(31.6,(-.2,.3,1.0))])
# north: snowy mountains, red huts, snow
for i,(x,y,r,h) in enumerate(((-13,42,13,15),(5,48,16,20),(21,44,12,13),(-29,46,14,14),(36,50,15,17))): lathe("nm",[(r,0),(r*.6,h*.42)],"mtn",(SX+x,y,-1),n=11); lathe("nms",[(r*.62,h*.40),(r*.28,h*.76),(.05,h)],"snowg",(SX+x,y,-1),n=11)
hf("NS",lambda x,y:-1.2+ss((y-22)/5)*(1.6+.6*nz(x,y,.3)),-30,30,20,40,50,20,"snowg",(SX,0,0))
RH=hus(7,"redp","snowg",timber=False)
for i,x in enumerate((-8.6,-5.3,5.9,9.3,-13)): inst("rh",RH,(SX+x,26+(i%2),.35),0,1.05)
for i in range(24): q=random.Random(i); x=q.uniform(-20,20); inst("nt",CN[i%3],(SX+x,q.uniform(30,36),.4),i,q.uniform(.9,1.5))
v=[];f=[]; q=random.Random(1)
for i in range(420):
    x,y,z=SX+q.uniform(-7,7),q.uniform(-7,16),q.uniform(-1,10); s=q.uniform(.02,.045); b=len(v); v+=[(x+s,y,z),(x-s,y,z),(x,y+s,z),(x,y-s,z),(x,y,z+s),(x,y,z-s)]; f+=[tuple(b+k for k in t) for t in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
o=mesh_("snw",v,f,"flake"); lk(o,[(27.7,(0,0,0)),(29.5,(-.9,0,-2.2))],"LINEAR")
for o in list(S.objects):
    if o.name not in _seen and o.name.split(".")[0] in("nm","nms","NS","rh","nt","snw"): vis1(o,sp(12))
def cl(x,y): return -1.1+ss((y-24-1.6*nz(x,0,.16,3)-.7*nz(x,0,.6,1))/.9)*(7.5+1.8*nz(x,y,.08,2))
hf("CLF",cl,-45,45,20,29,180,40,"cliff",(SX,0,0)); hf("CLG",lambda x,y:cl(x,y)+.10-3*(y<25.4+1.6*nz(x,0,.16,3)+.7*nz(x,0,.6,1)),-45,45,24.6,70,180,60,"meadow",(SX,0,0))
lathe("lh",[(1.0,0),(.95,.1),(.7,5),(.95,5.1),(.95,5.3)],"wht",(SX-6.2,29,6.6),n=24); lathe("lh2",[(.91,1.4),(.93,1.42),(.84,2.6),(.82,2.6)],"redp",(SX-6.2,29,6.6),n=24); lathe("lh2",[(.80,3.4),(.82,3.42),(.76,4.4),(.74,4.4)],"redp",(SX-6.2,29,6.6),n=24); cyl("lh3",(SX-6.2,29,12.3),.5,.9,"flamy",n=16); lathe("lh4",[(.75,12.75),(.05,13.6)],"redp",(SX-6.2,29,0),n=20)
for i in range(16): inst("et",RT[i%2],(SX-14+i*2.1+(i%3)*.5,31+(i%4),7.0),i,.8)
for i,x in enumerate((2.2,5.8,9.5)): inst("eh",HU[i],(SX+x,30,6.7),0,1.0)
for o in list(S.objects):
    if o.name not in _seen and o.name.split(".")[0] in("CLF","CLG","lh","lh2","lh3","lh4","et","eh"): vis1(o,sp(13))
closeset(sp(12,13))
# ========== 14 + 15 AMERICA CHOOSES ITS OWN MONEY ==========
box("dw",(DX,3.2,3.2),(12,.2,7),"skyscr2",0); box("dfl",(DX,0,-.05),(12,9,.1),"floorU" if 0 else "plv",0); boxes("dwn",[(DX,3.08,.5,12,.06,1.0,0),(DX,3.05,1.02,12,.12,.08,0)],["wht"],0)
for x in(-1.75,1.75): boxes("dwi",[(DX+x,3.05,2.3,1.0,.05,1.9,0)],["skyb"] if "skyb" in M else ["wing"],0); boxes("dwf",[(DX+x+a,3.0,2.3,.07,.1,2.0,0) for a in(-.52,0,.52)]+[(DX+x,2.99,2.3+b,1.12,.1,.07,0) for b in(-.98,-.33,.33,.98)],["wht"],0)
# a flag with a ring of stars
FB=empty("FB",(DX,3.0,2.62)); parent([boxes("fs",[(0,0,.42-.14*k,1.3 if 1 else 0,.03,.14,k%2) for k in range(7)]+[(-.35,-.012,.21,.60,.03,.56,2)],["redp","wht","bluep"],0)]+[ball("fst",(-.35+.19*math.cos(a),-.04,.21+.19*math.sin(a)),.028,"wht",seg=8) for a in[k*2*PI/13 for k in range(13)]],FB)
box("dt",(DX,.05,.93),(2.7,1.15,.12),"table",.02); boxes("dtl",[(DX+s*1.2,y,.44,.12,.12,.88,0) for s in(-1,1) for y in(-.35,.45)],["dkw"],.01); boxes("dtp",[(DX+k*.82,-.42,.45,.78,.05,.80,0) for k in(-1,0,1)]+[(DX,-.38,.45,2.4,.04,.86,1)],["us","dkw"],.015)
def pcoin(name,ch,r,m,mt):
    c=grp(name,[lathe("pc",[(.95*r,-.03),(r,-.024),(r,.024),(.95*r,.03)],m,n=56),lathe("pr",[(.86*r,.028),(.87*r,.040),(.93*r,.040),(.94*r,.028)],m,n=56)]); 
    if ch: t=text3d(name+"t",ch,(0,-.40*r if ch=="£" else 0,.028),1.15*r,mt,.012,rot=(0,0,0)); t.parent=c
    return c
PO=pcoin("PO","£",.30,"goldl","dkw"); lk(PO,[(31.6,(DX,-.18,1.27)),(33.36,(DX,-.18,1.27)),(33.62,(DX+.62,-.22,1.27)),(33.86,(DX+1.30,-.28,1.27)),(34.12,(DX+1.62,-.36,.70)),(34.3,(DX+1.7,-.4,.05))]); rk(PO,[(31.6,(1.32,0,-.35)),(31.95,(1.32,0,.12)),(32.6,(1.32,0,-.08)),(33.36,(1.32,0,0)),(33.86,(1.32,2.2,0)),(34.3,(1.32,3.6,0))])
G1=guy("G1","blue","aww","hair",("wig","wigm"),c="blue"); G2=guy("G2","wine","aww","hair",("wig","wigm"),c="wine"); put(G1,0,DX-.48,1.05,PI-.12); put(G2,0,DX+.72,1.10,PI+.15)
for g,m in((G1,"aww"),(G2,"aww")): parent([box("jb",(0,.128,1.40),(.09,.03,.16),m,.012),*[ball("bt",(0,.135-.0,1.28-.09*k),.013,"goldl",seg=8) for k in range(3)]],g["root"])
arm(G1,"L",[(31.6,(-.24,.60,1.12)),(33.0,(-.24,.60,1.12)),(34.4,(-.24,.60,1.12))]); arm(G1,"R",[(31.6,(.24,.60,1.12)),(31.9,(.24,.34,1.35)),(32.3,(.26,.38,1.25)),(32.7,(.24,.34,1.38)),(33.0,(.24,.60,1.12)),(34.4,(.24,.60,1.12))])
# the hand that pushes the pound away comes from G1's left, world +x: figure looks to -y, so its "L" hand is on world +x
arm(G1,"L",[(31.6,(-.24,.60,1.12)),(33.05,(-.24,.60,1.12)),(33.30,(-.12,1.0,1.30)),(33.40,(-.20,1.0,1.28)),(33.64,(-.62,.86,1.26)),(33.95,(-.55,.70,1.20)),(34.4,(-.24,.60,1.12))])
arm(G2,"R",[(31.6,(.22,.45,1.12)),(33.4,(.22,.45,1.12)),(33.6,(.26,.20,1.55)),(34.4,(.26,.20,1.55))]); arm(G2,"L",[(31.6,(-.24,.45,1.12)),(34.4,(-.24,.45,1.12))])
look(G1,[(31.6,.15,.3),(32.2,.05,-.2),(32.9,.2,0),(33.5,.2,.3),(33.95,.15,.7),(34.4,.1,.5)]); look(G2,[(31.6,.1,-.4),(32.4,.15,-.1),(33.3,.2,-.3),(33.8,.2,.5),(34.4,.2,.6)])
snd("wood_light",31.95,.4); snd("cloth",32.3,.4); snd("coin",33.38,.7,pitch=.7); snd("coin_stack",33.6,.8,pitch=.7); snd("coin",34.33,1.2,pitch=.6); snd("coin",34.42,.5,pitch=.7)
for h,a in(("PO",sp(14)),): visible(PO,a)
# 15 the new coin gets the word
NCN=pcoin("NCN",None,.56,"silvl","inkd"); NCN.location=(DX,-.10,1.565); rk(NCN,[(34.5,(1.36,0,-.5)),(34.78,(1.36,0,0)),(35.05,(1.36,0,0)),(35.12,(1.48,0,0)),(35.24,(1.33,0,0)),(35.4,(1.36,0,0)),(35.98,(1.36,0,.10))]); visible(NCN,sp(15)); box("nst",(DX,-.06,1.03),(.40,.22,.09),"dkw",.01); visible(S.objects["nst"],[(-2,-1)])
WR=grp("WR",[box("wrb",(0,0,0),(1.30,.05,.34),"cardb",.015),fold("wrt","DOLLAR",1.14,"redp",.02,(0,-.035,-.095))]); lk(WR,[(34.5,(DX-.05,-.55,2.35)),(34.72,(DX,-.50,1.95)),(34.95,(DX,-.44,1.62)),(35.06,(DX,-.215,1.53)),(35.98,(DX,-.215,1.53))]); rk(WR,[(34.5,(.3,.35,0)),(34.8,(.1,-.10,0)),(35.06,(-.20,.0,0)),(35.98,(-.20,0,.10))]); visible(WR,sp(15)); snd("wood",35.06,1.4,pitch=.8); snd("metal_plate",35.08,.8); snd("fist",35.45,.5,pitch=1.6); snd("fist",35.65,.5,pitch=1.6); snd("cloth",34.6,.5)
HNDS=[]
for s in(-1,1):
    h=hand("WH%d"%s,"blue" if s<0 else "wine",1.3); h.scale=(s,1,1); HNDS.append(h); P0=[(34.5,(-.05,-.55,2.35)),(34.72,(0,-.50,1.95)),(34.95,(0,-.44,1.62)),(35.06,(0,-.215,1.53))]; lk(h,[(t,(DX+x+s*.60,y+.0,z+.02)) for t,(x,y,z) in P0]+[(35.18,(DX+s*.62,-.24,1.55)),(35.50,(DX+s*1.5,-.6,2.1)),(35.9,(DX+s*2.2,-.7,2.4))]); rk(h,[(34.5,(0,-s*.45,s*.1)),(35.9,(0,-s*.45,s*.1))]); visible(h,[(34.5,35.86)])
G3=guy("G3","blue","aww","hair",("wig","wigm"),c="blue"); G4=guy("G4","wine","aww","hair",("wig","wigm"),c="wine"); put(G3,0,DX-.98,.82,PI-.3); put(G4,0,DX+.98,.82,PI+.3)
for g in(G3,G4):
    parent([box("jb",(0,.128,1.40),(.09,.03,.16),"aww",.012)],g["root"]); visible(g["root"],sp(15)); L=[(34.5,(.16,.34,1.2)),(35.1,(.16,.34,1.2))]
    for k in range(5): L+=[(35.25+.2*k-.1,(.16,.34,1.30)),(35.25+.2*k-.0,(.05,.36,1.30))]
    arms(g,L[:9]); look(g,[(34.5,.1,0),(35.1,.2,0),(35.5,-.05,0),(35.95,.1,0)])
for g in(G1,G2): visible(g["root"],sp(14))
boxes("ink_",[(DX-1.0,.25,1.02,.30,.22,.05,0),(DX-1.0,.25,1.06,.26,.18,.03,1)],["dkw","aww"],.005); lathe("inkw",[(.05,0),(.07,.02),(.07,.08),(.03,.10),(.03,.12)],"dk",(DX+.95,.28,.99),n=20); curve("qu",[(DX+.95,.28,1.08),(DX+1.05,.30,1.45)],.012,"wht"); ball("qf",(DX+1.05,.30,1.45),.05,"wht",(.5,.5,2.6),10).rotation_euler=(0,.26,0)
light("AREA","dk",(DX-1.9,-2.9,3.5),(DX,.3,1.4),160,(1,.90,.74),sp(14,15),shape="DISK",size=1.2); light("AREA","df",(DX+2.3,-2.6,2.0),(DX,.3,1.3),65,(.7,.83,1),sp(14,15),shape="DISK",size=2.0); light("AREA","db",(DX,1.2,4.3),(DX,2.9,1.8),60,(1,.95,.85),sp(14,15),shape="DISK",size=1.5)
closeset(sp(14,15))
# ========== 17 CANADA, 18 AUSTRALIA ==========
def bubble(name,x,y,z,t,spans,s=1):
    e=empty(name,(x,y,z)); a=[(.42*math.cos(k*2*PI/40),.33*math.sin(k*2*PI/40)) for k in range(40)]; parent([plate("bb",[a],.04,"bubb",(0,0,0),.006,rot=(PI/2,0,0)),plate("bt",[[(-.14,-.20),(.12,-.22),(-.20,-.52)]],.04,"bubb",(0,0,0),.004,rot=(PI/2,0,0)),text3d("bd","$",(0,-.04,-.17),.48,"inkd",.015)],e); sk(e,[(t,.001),(t+.12,1.2*s),(t+.2,.94*s),(t+.27,s)]); visible(e,[(t,spans[0][1])]); return e
def stand_(x,y,m1,m2,w=1.7):
    boxes("sf",[(x+s*w/2,y+t*.35,1.2,.07,.07,2.4,0) for s in(-1,1) for t in(-1,1)]+[(x,y,.98,w+.2,.8,.08,0),(x,y-.36,.48,w,.05,.95,1)],["plv","plk"],.01); n=7
    for i in range(n): box("aw",(x-w/2+w*(i+.5)/n,y-.05,2.45),(w/n,1.2,.04),m1 if i%2 else m2,0,rot=(.28,0,0))
a17,a18=sp(17),sp(18)
hf("CG",lambda x,y:.15*nz(x,y,.4)+ss((y-9)/8)*2,-24,24,-8,26,60,50,"snowg",(AX,0,0)); 
for i,(x,y,r,h) in enumerate(((-9,40,13,15),(8,46,16,20),(24,42,12,12),(-26,44,14,13))): lathe("nm",[(r,0),(r*.6,h*.42)],"mtn",(AX+x,y,0),n=11); lathe("nms",[(r*.62,h*.40),(r*.28,h*.76),(.05,h)],"snowg",(AX+x,y,0),n=11)
for i in range(44): q=random.Random(i); x=q.uniform(-13,13); y=q.uniform(5,20); inst("ct",CN[i%3],(AX+x,y,ss((y-9)/8)*2-.05),i,q.uniform(1.0,1.8))
LODGE=box("lg",(AX+3.8,8,1.4),(4,3,2.8),"plk",.03); [box("lgr",(AX+3.8,8+s*.95,3.35),(4.6,2.5,.16),"snowg",.05,rot=(-s*.65,0,0)) for s in(-1,1)]; boxes("lgw",[(AX+2.9,6.47,1.5,.9,.05,.9,0),(AX+4.7,6.47,1.2,.9,.05,1.9,1)],["flamy","redp"],.01)
stand_(AX-.55,1.7,"lred","aww"); MP_=[lathe("mug",[(.055,0),(.06,.01),(.06,.12),(.05,.12),(.05,.03)],"lred",(AX-.75+.16*i,1.45,1.02),n=20) for i in range(4)]
C1_=guy("C1","leaft","jean","hair2",("wool","lred"),ap="aww"); put(C1_,0,AX-.60,2.35,PI); C2_=guy("C2","lred","jean","hair",("wool","blue")); put(C2_,0,AX+.55,.95,.95)
arm(C2_,"L",[(38.33,(-.10,.42,1.15)),(38.62,(-.06,.52,1.28)),(39.16,(-.06,.52,1.28))]); arm(C2_,"R",[(38.33,(.24,.1,.95)),(39.2,(.24,.1,.95))]); b=bnk("cbn",.34); b.parent=C2_["root"]; lk(b,[(38.33,(-.06,.60,1.18)),(38.62,(-.02,.72,1.33)),(39.16,(-.02,.72,1.33))]); b.rotation_euler=(-PI/2,0,PI+.95); b.rotation_euler=(PI/2,0,-.95)
arm(C1_,"R",[(38.33,(.2,.45,1.12)),(38.6,(.2,.45,1.12)),(38.85,(-.20,.62,1.32)),(39.16,(-.20,.62,1.32))]); arm(C1_,"L",[(38.33,(-.2,.45,1.12)),(39.2,(-.2,.45,1.12))]); look(C1_,[(38.33,0,.3),(39.1,0,.35)]); look(C2_,[(38.33,0,0),(38.7,-.1,0),(39.1,.05,0)])
bubble("B1",AX+.84,.8,2.40,38.52,a17,.86)
for i in range(3): inst("cs",ball("sf",(0,-90,0),1,"snow",seg=12).data,(AX+1.55,2.6,.35+.52*i),0,(.45,.33,.23)[i])
lathe("cn",[(.03,0),(.004,.2)],"tO",(AX+1.55,2.38,1.42),n=10,rot=(PI/2,0,0)); [ball("ce",(AX+1.55+s*.08,2.40,1.50),.025,"ink",seg=8) for s in(-1,1)]
v=[];f=[]; q=random.Random(9)
for i in range(330):
    x,y,z=AX+q.uniform(-4,4),q.uniform(-3,10),q.uniform(0,7); s=q.uniform(.014,.034); b=len(v); v+=[(x+s,y,z),(x-s,y,z),(x,y+s,z),(x,y-s,z),(x,y,z+s),(x,y,z-s)]; f+=[tuple(b+k for k in t) for t in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
o=mesh_("sn2",v,f,"flake"); lk(o,[(38.3,(0,0,0)),(39.3,(.2,0,-1.1))],"LINEAR"); snd("paper_money",38.6,1.0); snd("step_snow",38.4,.5); snd("china",38.95,.6)
closeset(a17)
hf("UG",lambda x,y:.05*nz(x,y,.6)-ss((y-7)/6)*.9,-26,26,-8,16,60,40,"redsand",(UX,0,0)); box("us_",(UX,120,-.42),(500,222,.1),"seaA",0)
lathe("ul",[(16,0),(15,2.6),(12.5,3.9),(6,4.3),(.1,4.4)],"redsand",(UX-13,72,-.4),n=30); lathe("ul",[(10,0),(9,2.0),(7,2.8),(.1,3.0)],"redsand",(UX+16,80,-.4),n=30)
stand_(UX+.55,1.7,"teal","aww"); [cyl("ic",(UX+.25+.2*i,1.42,1.10),.045,.15,"table",.05,n=14) for i in range(4)]; [ball("ics",(UX+.25+.2*i,1.42,1.21),.065,("pinkf","aww","ochr","teal")[i],seg=14) for i in range(4)]
U1=guy("U1","aww","teal","hair2",("sun","ochr"),ap="teal"); put(U1,0,UX+.60,2.35,PI); U2=guy("U2","ochr","blue","hair",("sun","aww")); put(U2,0,UX-.55,.95,-.95)
arm(U2,"R",[(39.22,(.10,.42,1.15)),(39.45,(.06,.52,1.28)),(40.05,(.06,.52,1.28))]); arm(U2,"L",[(39.22,(-.24,.1,.95)),(40.05,(-.24,.1,.95))]); b=bnk("ubn",.34); b.parent=U2["root"]; lk(b,[(39.22,(.06,.60,1.18)),(39.45,(.02,.72,1.33)),(40.05,(.02,.72,1.33))]); b.rotation_euler=(PI/2,0,.95)
arm(U1,"L",[(39.22,(-.2,.45,1.12)),(39.45,(-.2,.45,1.12)),(39.7,(.20,.62,1.32)),(40.05,(.20,.62,1.32))]); arm(U1,"R",[(39.22,(.2,.45,1.12)),(40.05,(.2,.45,1.12))]); look(U1,[(39.22,0,-.3),(40.0,0,-.35)]); look(U2,[(39.22,0,0),(39.6,-.1,0),(40.05,.05,0)])
bubble("B2",UX-.84,.8,2.40,39.36,a18,.86)
KG=empty("KG"); parent([ball("k1",(0,0,.75),.30,"kang",(.8,1,1.35),18),ball("k2",(0,.16,1.30),.17,"kang",(.8,.9,1.2),16),ball("k3",(0,.28,1.62),.13,"kang",(.85,1.3,.9),16),*[ball("ke",(s*.07,.16,1.85),.05,"kang",(.6,.5,2.4),12) for s in(-1,1)],*[ball("kl",(s*.20,.02,.42),.16,"kang",(.7,1.2,1.3),14) for s in(-1,1)],*[box("kf",(s*.20,.20,.06),(.12,.52,.10),"kang",.04) for s in(-1,1)],curve("kt",crom([(0,-.22,.55),(0,-.55,.25),(0,-.95,.10),(0,-1.25,.14)],6),.075,"kang"),*[curve("ka",[(s*.15,.24,1.22),(s*.13,.42,1.08)],.035,"kang") for s in(-1,1)],*[ball("ky",(s*.075,.38,1.66),.018,"ink",seg=8) for s in(-1,1)],ball("kn",(0,.46,1.60),.03,"ink",seg=8)],KG)
KG.scale=(1.05,)*3; KG.rotation_euler=(0,0,PI/2+.25); LL=[]
for i in range(4): t=39.12+.30*i; x=UX-.55-.55*i; LL+=[(t,(x,4.4,0)),(t+.15,(x-.28,4.4,.60))]
lk(KG,[p for p in LL if p[0]<40.08]); [snd("thud_soft",39.42+.30*i,.6) for i in range(3)]
for x,m in((2.35,"lred"),(2.85,"teal")): plate("sb",[[(.24*math.sin(PI*k/20)**.7*(1 if s>0 else -1),(-1+2*(k/20))*1.05) for s,rg in((1,range(0,21)),(-1,range(19,0,-1))) for k in rg]],.06,m,(UX+x,3.4,1.0),.02,rot=(PI/2-.12,0,0))
for i,(x,y) in enumerate(((3.6,4.2),(5.2,6.5))):
    c=[(UX+x,y,0),(UX+x+.15,y,1.4),(UX+x+.5,y,2.9)]; curve("pt",crom(c,8),.11,"bark"); [ball("pl",(UX+x+.5+.75*math.cos(a),y+.75*math.sin(a),2.95),.5,"foli2",(1.6*abs(math.cos(a))+.35,1.6*abs(math.sin(a))+.35,.16),12) for a in[k*PI/3 for k in range(6)]]
snd("paper_money",39.5,1.0); snd("wave",39.3,.6)
closeset(a18)
# ---------- light ----------
OUT=sp(0,4)+sp(6)+sp(8)+sp(10,13)+sp(16,19)
light("SUN","sun",(-5,-7,8.5),(0,0,0),4.3,(1,.91,.76),OUT,angle=.03)
daylight(((0,.62,1.05),(B[5],.10,.3),(B[6],.62,1.05),(B[7],.22,.5),(B[8],.62,1.05),(B[9],.28,.6),(B[10],.62,1.05),(B[14],.28,.7),(B[16],.50,.9),(B[17],.62,1.05)))
# ---------- camera ----------
V=lambda x0,a:(x0+a[0],a[1],a[2])
sh=[
 (0,(.10,-4.45,2.60),(0,.55,1.12),(-.10,-3.75,2.70),(0,.62,.86)),
 (B[1],(RX+.35,-6.6,2.7),(RX,2,1.75),(RX+.15,YT(5.58)-6.6,2.9),(RX,YT(5.58)+2,1.8)),
 (B[2],(RX-1.9,YT(5.58)-7.2,3.5),(RX+.15,YT(5.58)+2,2.0),(RX-1.2,YT(7.25)-7.4,3.4),(RX+.1,YT(7.25)+2,2.0)),
 (B[3],(RX+1.7,Y3-7.4,3.6),(RX-.35,Y3+2,1.9),(RX+1.3,YT(8.42)-7.2,3.4),(RX-.35,YT(8.42)+2,1.9)),
 (B[4],(VX-2.4,-24,7.4),(VX+.2,4,1.9),(VX+.2,-2.2,2.9),(VX+.1,7.4,2.9)),
 (B[5],(IX-.55,-3.4,1.75),(IX-.02,.9,1.42),(IX-.10,-2.6,1.6),(IX+.08,.9,1.38)),
 (B[6],(OX+.5,-7.6,1.7),(OX,1.5,1.35),(OX+.2,-8.6,1.9),(OX,1.5,1.35)),
 (B[7],(NX+.28,-2.45,1.95),(NX,.4,1.36),(NX+.05,-2.15,1.80),(NX,.3,1.32)),
 (B[8],(VX-1.6,3.5,11.5),(VX,38,3.6),(VX+.6,8.5,10.6),(VX,38,3.8)),
 (B[9],(CX-.35,-3.5,1.95),(CX,0,1.62),(CX+.15,-3.05,1.90),(CX,0,1.62)),
 (B[10],(KX+.35,-4.3,1.75),(KX+.10,1,1.62),(KX+.10,-3.95,1.72),(KX+.06,1,1.62)),
 (B[11],(KX-.05,-5.15,1.85),(KX,.3,1.78),(KX+.70,-2.75,1.88),(KX+.80,.3,1.86)),
 (B[12],(SX-.5,-11.8,2.5),(SX,0,2.05),(SX+.3,-11.0,2.3),(SX+.05,0,1.95)),
 (B[13],(SX+.4,-11.8,2.5),(SX,0,2.05),(SX+.15,-11.2,2.3),(SX+.05,0,1.90)),
 (B[14],(DX+.25,-3.3,2.05),(DX+.05,.5,1.36),(DX+.10,-2.9,1.95),(DX+.15,.5,1.32)),
 (B[15],(DX-.20,-3.6,1.95),(DX,0,1.50),(DX+.08,-3.25,1.85),(DX,0,1.50)),
 (B[16],(OX+1.3,-5.0,1.8),(OX,1.2,1.15),(OX+.6,-4.1,1.45),(OX+.05,.9,.95)),
 (B[17],(AX+.4,-3.6,1.7),(AX+.05,1.5,1.45),(AX+.1,-3.2,1.65),(AX+.02,1.5,1.45)),
 (B[18],(UX-.4,-3.6,1.7),(UX-.05,1.5,1.45),(UX-.1,-3.2,1.65),(UX-.02,1.5,1.45)),
 (B[19],(-.10,-3.0,2.55),(0,.55,.62),(.10,-4.45,2.60),(0,.55,1.12)),
]
shots(sh,END)
for o_ in(co,tg):
    for fc in fcurves(o_):   # behind the wagon the camera runs evenly
        for k in fc.keyframe_points:
            if any(abs(k.co.x-fr(B[i]))<.5 for i in(1,2,3)): k.interpolation="LINEAR"
def hold(t0,t1,ca,ta,i):   # stay on the first picture until t0, then move
    for o_,p,p0 in((co,ca,sh[i][1]),(tg,ta,sh[i][2])):
        o_.location=p; o_.keyframe_insert("location",frame=fr(t0))
        for fc in fcurves(o_):
            for k in fc.keyframe_points:
                if abs(k.co.x-fr(B[i]))<.5: k.interpolation="LINEAR"
                if abs(k.co.x-fr(t0))<.5: k.interpolation="SINE"; k.easing="EASE_IN_OUT"
hold(26.22,0,(KX+.02,-4.95,1.85),(KX+.02,.3,1.78),11)
cut_holds(CUT)
LA=lambda n,p,par=None:(lambda e:(setattr(e,"parent",par) if par else None,e)[1])(empty(n,p))
finish(END,{"YR":(LA("LYR",(-1.1,0,2.0),WG),(0,0,0)),"BO":(LA("LBO",(VX-4,14,7.5)),(0,0,0)),"CZ":(LA("LCZ",(VX-2.4,7,5.2)),(0,0,0)),"CA":(LA("LCA",(AX-1.2,1.5,2.95)),(0,0,0)),"AU":(LA("LAU",(UX+.15,1.5,2.95)),(0,0,0))},exposure=.05)
