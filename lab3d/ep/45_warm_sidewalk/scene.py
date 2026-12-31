"""45 The warm sidewalk (Reykjavik). One idea: one piece of bare stone in deep snow; the orange water of the living rooms runs below it. Shot list: storyboard.md. Helpers partly from ep 04 and 37."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from lib3d import *
import lib3d
from map3d import *
from mathutils import noise
visible=lib3d.visible=visible_j
END=42.9; R=random.Random(45)
CUT=[round(round(x*24)/24,4) for x in(3.5,5.33,7.7,9.7,10.7,12.2,14.2,16.7,19.96,21.2,22.92,24.7,25.96,28.0,30.33,34.2,35.7,37.04,40.38)]
B=[0]+CUT+[60]; sp=lambda i,j=None:[(B[i],B[(i if j is None else j)+1])]
def M2(n,c,r=.8,s=0,st=.4,d=.01,**k): m_(n,c,r,**k); s and bump(M[n],s,st,d); return M[n]
# ---------- materials ----------
M2("snw",(.80,.86,.94),.8,16,.30,.012,Subsurface_Weight=.12); M2("flk",(.95,.97,1),.6,Emission_Color=(.85,.93,1,1),Emission_Strength=.55)
for i,c in enumerate([(.170,.172,.185),(.205,.205,.215),(.150,.155,.170),(.235,.230,.235)]): M2("bas%d"%i,c,.62,40,.35,.004)
M2("kerb",(.36,.36,.37),.8,40,.3); M2("drop",(.55,.75,.9),.03,Coat_Weight=1.0); M2("wet",(.055,.058,.068),.42)
for n,c in dict(redc=(.62,.055,.035),bluec=(.035,.20,.44),greenc=(.05,.33,.22),yelc=(.88,.52,.06),whtc=(.82,.82,.78),tealc=(.03,.34,.38)).items(): M2(n,c,.42)
M2("wht",(.88,.88,.85),.5); M2("roofd",(.10,.11,.13),.7); M2("dk",(.03,.03,.035),.6); M2("mouth",(.16,.02,.02),.6); M2("rockA",(.12,.105,.10),.95,6,1,.06); M2("rockB",(.20,.13,.10),.95,6,1,.06); M2("rockC",(.30,.12,.06),.95,6,1,.06); M2("magma",(1,.25,.02),.6,Emission_Color=(1,.13,.006,1),Emission_Strength=.8)
M2("sandb",(.40,.27,.15),.95,40,.6,.01); M2("earthb",(.17,.10,.06),.95,12,1,.03); M2("brickr",(.50,.16,.09),.9); M2("brickd",(.36,.11,.07),.9); M2("brickt",(.60,.38,.22),.9); M2("mortar",(.60,.55,.48),.95)
M2("hot",(1,.10,.01),.3,Emission_Color=(1,.09,.005,1),Emission_Strength=1.6); M2("warm",(1,.42,.05),.3,Emission_Color=(1,.33,.02,1),Emission_Strength=1.2); M2("steelp",(.46,.48,.52),.35,Metallic=.8); M2("copper",(.80,.32,.14),.25,Metallic=.8)
M2("wallr",(.93,.66,.34),.9); M2("wallr2",(.80,.42,.20),.9); M2("wallr3",(.42,.56,.52),.9); M2("tilew",(.80,.82,.82),.3,Coat_Weight=.4); M2("tileb",(.30,.46,.52),.3,Coat_Weight=.4); M2("skyw",(.6,.75,.95),.5,Emission_Color=(.55,.72,1,1),Emission_Strength=.9); M2("lit",(1,.62,.25),.8,Emission_Color=(1,.50,.16,1),Emission_Strength=1.5)
M2("catm",(.78,.30,.05),.8,30,.3,.004); M2("cats",(.42,.13,.02),.8); M2("smoke",(.86,.88,.92),1); M2("sole",(.05,.045,.04),.8); M2("bootl",(.42,.20,.07),.5,60,.2,.002); M2("lace",(.88,.74,.35),.7); M2("gey",(.85,.93,1),.2,Emission_Color=(.8,.92,1,1),Emission_Strength=.6); M2("inkp",(.06,.07,.10),.7); M2("bagw",(.90,.88,.80),.8); M2("shov",(.85,.13,.03),.35,Coat_Weight=.6)
for n,c in dict(oran=(.92,.30,.03),yelw=(.95,.62,.05),knit=(.62,.07,.05),jeanb=(.06,.11,.24),sofa=(.05,.32,.34),cush=(.95,.58,.10),rugw=(.86,.76,.60),plaid=(.55,.30,.55),brwn=(.28,.15,.08),teal2=(.03,.36,.38)).items(): fabric_(n,c)
def steam_mat(name,amt):
    """soft wisps on flat cards that look at the camera: round falloff x noise, no two alike"""
    m=m_(name,(1,1,1),1); N=m.node_tree; b=N.nodes["Principled BSDF"]; K=N.links.new; b.inputs["Emission Color"].default_value=(.95,.97,1,1); b.inputs["Emission Strength"].default_value=.5
    def nd(op,a,b_=None,cl=False):
        q=N.nodes.new("ShaderNodeMath"); q.operation=op; q.use_clamp=cl
        for i,x in enumerate((a,b_)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: K(x,q.inputs[i])
        return q.outputs[0]
    tc=N.nodes.new("ShaderNodeTexCoord"); le=N.nodes.new("ShaderNodeVectorMath"); le.operation="LENGTH"; K(tc.outputs["Object"],le.inputs[0]); fall=nd("POWER",nd("SUBTRACT",1,le.outputs["Value"],True),1.3)
    oi=N.nodes.new("ShaderNodeObjectInfo"); ad=N.nodes.new("ShaderNodeVectorMath"); ad.operation="ADD"; cb=N.nodes.new("ShaderNodeCombineXYZ"); K(nd("MULTIPLY",oi.outputs["Random"],50),cb.inputs[2]); K(tc.outputs["Object"],ad.inputs[0]); K(cb.outputs[0],ad.inputs[1]); t=N.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=1.7; t.inputs["Detail"].default_value=4; t.inputs["Distortion"].default_value=.8; K(ad.outputs[0],t.inputs["Vector"])
    K(nd("MULTIPLY",nd("MULTIPLY",nd("MULTIPLY",nd("SUBTRACT",t.outputs[0],.36,True),3.2,True),fall),amt,True),b.inputs["Alpha"])
steam_mat("steam",.30); steam_mat("steamT",.85)
def card(name,m="steam"):
    o=mesh_(name,[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],m); c=o.constraints.new("TRACK_TO"); c.target=co; c.track_axis="TRACK_Z"; c.up_axis="UP_Y"; o.visible_shadow=False; return o
# ---------- small helpers ----------
_seen={o.name for o in S.objects}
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
def grp(name,objs,loc=(0,0,0),rz=0): e=empty(name,loc); parent(objs,e); e.rotation_euler[2]=rz; return e
def arm(g,k,L): X=near([(t,ik(k,p)) for t,p in L]); limb(g,"sh"+k,[(t,a) for t,a,e in X]); limb(g,"el"+k,[(t,(e,0,0)) for t,a,e in X])
def arms(g,L): arm(g,"L",[(t,(-x,y,z)) for t,(x,y,z) in L]); arm(g,"R",L)
def look(g,L): rk(g["head"],[(t,(p,0,y)) for t,p,y in L])
def hf(name,fn,x0,x1,y0,y1,nx,ny,m,loc=(0,0,0)):
    v=[(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,fn(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny)) for j in range(ny+1) for i in range(nx+1)]; f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    o=mesh_(name,v,f,m); o.location=loc; return o
ss=lambda x:(lambda t:t*t*(3-2*t))(max(0,min(1,x)))
nz=lambda x,y,s=1.,k=0.:noise.noise(Vector((x*s+k,y*s,k)))
def face(g,smile=True):
    eyes(g); v=[];f=[]; k=1 if smile else -1; tube(v,f,[(x*.036,.1125-.018*x*x,.046+.014*k*x*x) for x in[-1+i/5 for i in range(11)]],.0058,8); parent([mesh_("sm",v,f,"mouth"),ball("ns",(0,.114,.085),.019,"skin",(.8,1,1),12)],g["head"])
def boots(g):
    """winter boots over the simple shoes of the figure"""
    for k in("L","R"):
        P=[box("so",(0,.045,-.449),(.112,.275,.036),"sole",.016,4),ball("tc",(0,.115,-.408),.062,"bootl",(.96,1.12,.72),20),box("bf",(0,.045,-.410),(.116,.22,.075),"bootl",.034,4),lathe("bs",[(.070,-.42),(.074,-.36),(.071,-.27),(.076,-.225)],"bootl",(0,0,0),28),lathe("bc",[(.080,-.235),(.086,-.225),(.084,-.195),(.074,-.19)],"rugw",(0,0,0),28)]
        P+=[box("lc",(0,.092-.018*i,-.372+.022*i),(.080,.012,.010),"lace",.004,2,rot=(.5,0,0)) for i in range(4)]+[boxes("tr",[(s*.052,-.07+.038*i,-.460,.014,.020,.012,0) for i in range(7) for s in(-1,1)],["sole"],0)]
        parent(P,g["kn"+k])
SOLE=.86-.40-.467   # height of the sole over the root of a figure
def guy(name,j,p,hr="hair",wool=None,smile=True,boot=True,scarf=None):
    g=figure(name,j,p,hr,shoe="bootl" if boot else "boot"); face(g,smile)
    if wool: parent([lathe("ha",[(.114,.136),(.121,.139),(.122,.178),(.113,.181),(.110,.215),(.065,.255),(.01,.268)],wool,sy=1.05),ball("hb",(0,0,.290),.040,"wht")],g["head"])
    if scarf: parent([lathe("sf",[(.09,1.44),(.112,1.46),(.112,1.51),(.085,1.535)],scarf,sy=.9),box("sf2",(.05,.135,1.34),(.07,.03,.24),scarf,.012)],g["root"])
    parent([lathe("hem",[(.196,.70),(.204,.715),(.200,.85),(.186,1.0),(.172,1.06)],j,sy=.78)],g["root"])
    if boot: boots(g)
    return g
def put(g,x,y,rz,z=0): r=g["root"]; r.location=(x,y,z); r.rotation_euler=(0,0,rz)
def kval(k,L,at="default_value",kind="LINEAR"):
    for t,v in L: setattr(k,at,v); k.keyframe_insert(at,frame=1+t*FPS)
def snowball(o,t0,L): pass
# ---------- snow in the air ----------
def crystal(r,m="flk",th=.10):
    """six-armed snow crystal, flat in xy"""
    L=[]; v=[];f=[]
    def bar(a,b,w):
        a,b=Vector((*a,0)),Vector((*b,0)); d=(b-a).normalized(); n=Vector((-d.y,d.x,0))*w/2; h=Vector((0,0,r*th/2)); k=len(v); v.extend(tuple(p) for p in(a-n-h,b-n*.7-h,b+n*.7-h,a+n-h,a-n+h,b-n*.7+h,b+n*.7+h,a+n+h)); f.extend(tuple(k+i for i in q) for q in((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)))
    for i in range(6):
        a=i*PI/3; c=lambda q,da=0:(q*math.cos(a+da),q*math.sin(a+da)); bar((0,0),c(r),r*.13)
        for q,l in((.42,.30),(.68,.24)):
            for s in(-1,1): p=c(r*q); bar(p,(p[0]+l*r*math.cos(a+s*PI/3),p[1]+l*r*math.sin(a+s*PI/3)),r*.10)
        p,q_=c(r*.24),c(r*.24,PI/3); bar(p,q_,r*.10)
    me=bpy.data.meshes.new("cry"); me.from_pydata(v,[],f); me.materials.append(M[m]); return me
CRY=crystal(1.0); _ico=None
def snowfall(name,x0,x1,y0,y1,h,n,r,spans,v=1.5,z0=0,wind=.25,seed=1,cam_=None,near=.75):
    """flakes that fall evenly through a box; they go through the ground and are hidden by it"""
    global _ico
    if _ico is None:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1); o=bpy.context.object; _ico=([tuple(q.co) for q in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); bpy.data.objects.remove(o)
    q=random.Random(seed); a,b=spans[0][0],spans[-1][1]; b=min(b,END+.1); H=h+v*(b-a); vv=[];ff=[]
    for i in range(int(n*H/h)):
        z=q.uniform(0,H); x,y=q.uniform(x0,x1)-wind*z/v*1.0,q.uniform(y0,y1); s=r*q.uniform(.55,1.25)
        if cam_ and any((Vector((x+wind*u,y,z0+z-v*u))-Vector(cam_[0]).lerp(Vector(cam_[1]),w_)).length<near for u in[(b-a)*j/14 for j in range(15)] for w_ in(min(1,u/(b-a)*1.0),min(1,u/(b-a)*1.45))): continue
        k=len(vv); vv+=[(x+s*p[0],y+s*p[1],z+s*p[2]) for p in _ico[0]]; ff+=[tuple(k+j for j in t) for t in _ico[1]]
    o=mesh_(name,vv,ff,"flk"); o.visible_shadow=False; lk(o,[(a,(0,0,z0)),(b,(wind*(b-a),0,z0-v*(b-a)))],"LINEAR"); visible(o,spans); return o
def hero(x,y,r,t,spans,z=0,fall=.55,rest=.10,melt=.34,drift=.10,seed=0,drop=False,high=1.4):
    """one big crystal: falls, touches the stone at t, is gone; leaves a wet spot that dries"""
    q=random.Random(seed+int(t*100)); o=inst("he",CRY,(x,y,z)); a=q.uniform(0,6)
    lk(o,[(t-fall,(x-drift,y+.02,z+high)),(t,(x,y,z+r*.06))],"LINEAR"); rk(o,[(t-fall,(q.uniform(-.9,.9),q.uniform(-.9,.9),a)),(t-.04,(q.uniform(-.3,.3),q.uniform(-.3,.3),a+.8)),(t+.02,(0,0,a+.85)),(t+rest+melt,(0,0,a+.95))])
    sk(o,[(t-fall,r),(t+rest,r),(t+rest+melt*.6,(r*.62,r*.62,r*.8)),(t+rest+melt,(.0005,.0005,.0005))]); visible(o,[(max(spans[0][0],t-fall),min(spans[-1][1],t+rest+melt+.04))])
    n=22; w=plate("wt",[[((1+.16*math.sin(3*u+a)+.09*math.sin(5*u))*math.cos(u),(1+.16*math.sin(3*u+a))*math.sin(u)) for u in[2*PI*i/n for i in range(n)]]],.004,"wet",(x,y,z+.0006),.001); sk(w,[(t+rest*.5,(.001,.001,.3)),(t+rest+melt,(r*.80,r*.80,.3)),(t+rest+melt+.5,(r*.7,r*.7,.3)),(t+rest+melt+1.1,(.001,.001,.3))]); visible(w,[(max(spans[0][0],t),min(spans[-1][1],t+rest+melt+1.1))])
def puffs(name,L,spans,s0=.10,s1=.34,rise=.9,life=1.5,seed=2,drift=.12,m="steam"):
    s0*=1.9; s1*=1.9
    """soft steam: L = places (x,y,z); each place sends one puff after the other"""
    q=random.Random(seed); a,b=spans[0][0],min(spans[-1][1],END+.1)
    for i,(x,y,z) in enumerate(L):
        ph=q.uniform(0,life); k=int(math.floor(ph/life))
        for c in range(2):
            o=card(name,m); f=fr(a)
            while f<=fr(b):
                u=(((f-1)/FPS-a+ph+c*life/2)%life)/life; o.location=(x+drift*u+.03*math.sin(6*u+i),y,z+rise*u); g=(s0+(s1-s0)*u)*min(1,u*7)*min(1,(1-u)*3.2)+.001; o.scale=(g,)*3; o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f); f+=2
            lin(o); visible(o,spans)
def burst(t,p,n,v,floor,spans,seed,up=2.0,r=.035):
    q=random.Random(seed)
    for i in range(n):
        o=ball("bu",(0,0,0),r*q.uniform(.4,1.3),"snw",(1,1,.85),8); a=q.uniform(0,6.28); w=q.uniform(.2,1)*v; vz=up*q.uniform(.5,1.25); x0,y0=p[0]+.12*math.cos(a),p[1]+.12*math.sin(a)
        for f in range(fr(t),min(fr(spans[0][1])+1,fr(t+1.3)),2): u=(f-fr(t))/FPS; z=p[2]+vz*u-4.9*u*u; o.location=(x0+w*math.cos(a)*u,y0+w*math.sin(a)*u,max(floor-.05,z)); o.keyframe_insert("location",frame=f)
        lin(o); visible(o,[(max(t,spans[0][0]),spans[0][1])])
# ---------- pipes with running water ----------
CH=(1,.085,.006); CW=(1,.36,.03); CC=(1,.60,.12)
def flowmat(name,L,fill,spans,ca=CH,cb=None,u0=0,u1=1,v=1.1,per=.42,st=1.25):
    """fill=[(second,metres that are full)]; colour goes from ca to cb between u0 and u1 metres"""
    m=mat(name,(.4,.4,.4),.32); M[name]=m; N=m.node_tree; b=N.nodes["Principled BSDF"]; K=N.links.new
    def nd(op,a,b_=None):
        q=N.nodes.new("ShaderNodeMath"); q.operation=op
        for s,x in zip(q.inputs,(a,b_)):
            if x is None: continue
            if isinstance(x,(int,float)): s.default_value=x
            else: K(x,s)
        return q.outputs[0]
    uv=N.nodes.new("ShaderNodeUVMap"); uv.uv_map="UV"; sx=N.nodes.new("ShaderNodeSeparateXYZ"); K(uv.outputs[0],sx.inputs[0]); u=sx.outputs[0]
    vf=N.nodes.new("ShaderNodeValue"); kval(vf.outputs[0],fill); vt=N.nodes.new("ShaderNodeValue"); a,e=spans[0][0],min(spans[-1][1],END+.1); kval(vt.outputs[0],[(a,0),(e,v*(e-a))])
    for q in(vf,vt):
        pass
    for fc in [fc for l in N.animation_data.action.layers for s_ in l.strips for cb_ in s_.channelbags for fc in cb_.fcurves]:
        for k in fc.keyframe_points: k.interpolation="LINEAR"
    full=nd("LESS_THAN",u,vf.outputs[0]); fx=nd("FRACT",nd("DIVIDE",nd("SUBTRACT",u,vt.outputs[0]),per)); w=nd("POWER",nd("SUBTRACT",1,nd("ABSOLUTE",nd("SUBTRACT",nd("MULTIPLY",fx,2),1))),2.5)
    mr=N.nodes.new("ShaderNodeMapRange"); K(u,mr.inputs[0]); mr.inputs[1].default_value=u0; mr.inputs[2].default_value=max(u1,u0+.001)
    def mix(f,A,B_):
        q=N.nodes.new("ShaderNodeMix"); q.data_type="RGBA"
        for s,x in((q.inputs[0],f),(q.inputs[6],A),(q.inputs[7],B_)):
            if isinstance(x,tuple): s.default_value=(*x,1)
            else: K(x,s)
        return q.outputs[2]
    c=mix(mr.outputs[0],ca,cb or ca); c2=mix(nd("MULTIPLY",w,.55),c,(1,.80,.42)); K(mix(full,(.34,.36,.40),c2),b.inputs["Base Color"]); K(c2,b.inputs["Emission Color"]); K(nd("MULTIPLY",full,nd("ADD",st*.62,nd("MULTIPLY",w,st*.95))),b.inputs["Emission Strength"]); return m
def flowpipe(name,P,r,fill,spans,smooth_=8,n=14,scale=1,par=None,**k):
    """a pipe along P; fill in parts of its length (0..1)"""
    Q=[Vector(p) for p in(crom(P,smooth_) if smooth_ else P)]; D=[0]
    for a,b in zip(Q,Q[1:]): D.append(D[-1]+(b-a).length)
    L=D[-1]; flowmat(name,L,[(t,u*L*1.02-.01) for t,u in fill],spans,**{a:(b*L if a in("u0","u1") else b) for a,b in k.items()}); v=[];f=[]; tube(v,f,Q,r,n); o=mesh_(name,v,f[:-2],name); me=o.data; uv=me.uv_layers.new(name="UV")
    for p in me.polygons:
        for li,vi in zip(p.loop_indices,p.vertices): uv.data[li].uv=(D[vi//n],(vi%n)/n)
    if par: o.parent=par
    return o
def rounded(P,r=.06):
    """right-angled way with round corners"""
    o=[Vector(P[0])]
    for a,b,c in zip(P,P[1:],P[2:]):
        a,b,c=Vector(a),Vector(b),Vector(c); q=min(r,(a-b).length*.49,(c-b).length*.49); p0=b+(a-b).normalized()*q; p1=b+(c-b).normalized()*q
        for i in range(7): t=i/6; o.append((1-t)**2*p0+2*t*(1-t)*b+t*t*p1)
    return [tuple(p) for p in o+[Vector(P[-1])]]
# ---------- cat ----------
def cat(name,loc,rz=0,m="brwn",s=1.0):
    """asleep, rolled up; the head breathes with the body"""
    e=empty(name,loc); hd=grp(name+"h",[ball("h",(0,0,0),.072,m,(1.05,.95,.92),18),ball("mz",(0,-.058,-.022),.030,"rugw",(1.2,.8,.8),12),ball("no",(0,-.082,-.012),.008,"mouth",seg=8)]+[lathe("er",[(.028,0),(.016,.028),(.002,.050)],m,(q*.042,0,.052),n=4,rot=(0,q*.25,0)) for q in(-1,1)]+[box("ey",(q*.028,-.066,.010),(.026,.006,.005),"dk",.002,2) for q in(-1,1)],(-.15,-.09,.075))
    v=[];f=[]; tube(v,f,crom([(.20,.05,.05),(.27,-.04,.045),(.20,-.15,.04),(.04,-.185,.04),(-.06,-.18,.05)],8),.030,12,.020); bd=ball("b",(0,0,.095),.17,m,(1.25,.80,.62),24)
    parent([bd,hd,mesh_("tl",v,f,m),ball("pw",(-.06,-.13,.03),.030,"rugw",(1.4,.9,.8),12)]+[ball("st",(x,-.01,.186-.10*abs(x)),.030,"cats",(.45,2.9,.45),12) for x in(-.06,.02,.10)],e); e.scale=(s,)*3; e.rotation_euler[2]=rz; return e,bd,hd
def breathe(c,a,b):
    keys(c[1],"scale",[(a+.45*i,(1,1,1.0+.07*(i%2))) for i in range(int((b-a)/.45)+2)]); z=c[2].location.z; lk(c[2],[(a+.45*i,(-.15,-.09,z+.006*(i%2))) for i in range(int((b-a)/.45)+2)])
# ---------- houses of Reykjavik: painted corrugated iron ----------
def corr(name,x0,x1,z0,z1,m,rot=(0,0,0),loc=(0,0,0),pit=.115,a=.016,gab=None):
    """wall with ribs in the plane y=0; gab=(ridge height): the upper edge is a gable"""
    n=int((x1-x0)/pit*6); v=[];f=[]
    for i in range(n+1): x=x0+(x1-x0)*i/n; y=a*math.cos(2*PI*(x-x0)/pit); h=z1 if gab is None else z1+(gab-z1)*(1-abs(2*(x-x0)/(x1-x0)-1)); v+=[(x,y,z0),(x,y,h)]
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; o=mesh_(name,v,f,m); o.location=loc; o.rotation_euler=rot; return o
def win(x,z,w=.8,h=1.0,lit=False,y=0,bars=True):
    P=[boxes("wi",[(x-w/2,y-.05,z,.09,.10,h+.09,0),(x+w/2,y-.05,z,.09,.10,h+.09,0),(x,y-.05,z+h/2,w-.09,.10,.09,0),(x,y-.07,z-h/2,w+.20,.16,.08,0)]+([(x,y-.035,z,.045,.05,h-.09,0),(x,y-.035,z+h*.18,w-.09,.046,.04,0)] if bars else []),["wht"],0),box("sws",(x,y-.09,z-h/2+.075),(w+.16,.13,.07),"snw",.030,4)]
    if lit is not None: P.append(box("gl",(x,y-.012,z),(w,.02,h),"lit" if lit else "glass",0))
    return P
def house(k,w,d,ev,ri,m,wins,door=None,lit=()):
    """front looks to -y, gable in front"""
    P=[corr("hf",-w/2,w/2,.25,ev,m,gab=ri),box("hb",(0,.08,.13),(w+.06,.12,.30),"kerb",.01)]
    for s in(-1,1): P.append(corr("hs",0,d,.25,ev,m,(0,0,PI/2),(s*w/2,0,0)))
    a=math.atan2(ri-ev,w/2); l=math.hypot(w/2,ri-ev)+.28
    for s in(-1,1): P+=[box("ro",(s*(w/4+.10),d/2,(ev+ri)/2+.04-.06),(l,d+.5,.09),"roofd",.01,rot=(0,s*a,0)),box("rs",(s*(w/4+.09),d/2,(ev+ri)/2+.13-.06),(l-.06,d+.44,.13),"snw",.055,4,rot=(0,s*a,0)),box("fa",(s*(w/4+.10),-.27,(ev+ri)/2-.07),(l,.05,.17),"wht",.01,rot=(0,s*a,0)),box("cb",(s*w/2,-.02,ev/2+.13),(.12,.08,ev-.25),"wht",.01)]
    P.append(box("ch",(w*.2,d*.6,ri+.05),(.4,.4,1.0),"kerb",.02)); P.append(box("chs",(w*.2,d*.6,ri+.59),(.46,.46,.13),"snw",.05,4))
    for i,(x,z) in enumerate(wins): P+=win(x,z,lit=i in lit)
    if door is not None: P+=[box("dr",(door,-.05,1.27),(.95,.08,2.05),"dk" if m=="yelc" else "yelc",.02),box("df",(door,-.03,1.30),(1.13,.08,2.20),"wht",.02),box("ds",(door,-.35,.16),(1.3,.7,.2),"kerb",.02)]
    return grp("H%d"%k,P)
def road_snow(fn,*a,**k): return hf("sn",fn,*a,m="snw",**k)
# ================= A: the path =================
PW=.75   # half width of the path
def bank(x,y,g=1.0):
    d=abs(x)-PW-.045; return -.03 if d<0 else (.42*ss(d/.17)**.8+.10*ss((d-.1)/1.6)+.07*nz(x,y,.9,3)+.030*nz(x,y,3.1,7)*ss(d/.2)+.012*nz(x,y,9,2))*g
def path_set(tag,ry0=-5,ry1=8.6,skip=None,mats=("bas0","bas1","bas2","bas3")):
    L=[]; q=random.Random(8); n=int((ry1-ry0)/.5)
    for j in range(n):
        y=ry0+.5*(j+.5)
        if skip and skip[0]<y<skip[1]: continue
        for s in(-1,1): L.append((s*.375,y,-.03+q.uniform(-.002,.002),.742,.492,.06,q.randrange(4)))
    P=[boxes(tag+"p",L,list(mats),.007),boxes(tag+"k",[(s*(PW+.045),ry0+.5+j*1.0,-.03,.085,.992,.10,0) for j in range(int(ry1-ry0)) for s in(-1,1)],["kerb"],.012)]; return P
HY=5.6; WX,WZ,WW,WH=.62,2.02,1.62,1.50   # the house with the warm window at the end of the path
def warm_house(spans):
    P=[]; w,ev,ri=5.4,4.0,6.1; d=4
    for x0,x1,z0,z1 in((-w/2,WX-WW/2,.25,ev),(WX+WW/2,w/2,.25,ev),(WX-WW/2,WX+WW/2,.25,WZ-WH/2),(WX-WW/2,WX+WW/2,WZ+WH/2,ev)): P.append(corr("wf",x0,x1,z0,z1,"redc"))
    P.append(corr("wg",-w/2,w/2,ev,ev+.001,"redc",gab=ri)); a=math.atan2(ri-ev,w/2); l=math.hypot(w/2,ri-ev)+.28
    for s in(-1,1): P+=[box("ro",(s*(w/4+.10),d/2,(ev+ri)/2-.02),(l,d+.5,.09),"roofd",.01,rot=(0,s*a,0)),box("rs",(s*(w/4+.09),d/2,(ev+ri)/2+.08),(l-.06,d+.44,.15),"snw",.06,4,rot=(0,s*a,0)),box("fa",(s*(w/4+.10),-.27,(ev+ri)/2-.06),(l,.05,.18),"wht",.01,rot=(0,s*a,0)),box("cb",(s*w/2,-.02,ev/2+.13),(.13,.08,ev-.25),"wht",.01),corr("hs",0,d,.25,ev,"redc",(0,0,PI/2),(s*w/2,0,0))]
    P+=win(WX,WZ,WW,WH,None,bars=False)+[box("mu",(WX,-.035,WZ),(.05,.05,WH-.09),"wht",0),box("mu",(WX,-.035,WZ+WH*.27),(WW-.09,.046,.045),"wht",0)]
    P+=win(0,4.75,.8,.85,True)+[box("hb",(0,.08,.13),(w+.06,.12,.30),"kerb",.01)]+win(-1.9,2.02,.8,1.1,True)
    # the room behind the glass
    P+=[box("rb",(WX,1.9,WZ),(3.0,.05,2.6),"wallr",0),box("rl",(WX-1.45,1,WZ),(.05,1.9,2.6),"wallr",0),box("rr",(WX+1.45,1,WZ),(.05,1.9,2.6),"wallr",0),box("rt",(WX,1,WZ+1.25),(3.0,1.9,.05),"wht",0),box("rf",(WX,1,WZ-1.25),(3.0,1.9,.05),"oak",0),box("pic",(WX+.5,1.86,WZ+.35),(.55,.04,.42),"sofa",.01),box("pic2",(WX+.5,1.835,WZ+.35),(.42,.02,.29),"cush",0),box("si",(WX,.16,WZ-WH/2+.045),(WW,.26,.10),"wht",.01)]
    P+=[cyl("ls",(WX-.62,1.35,WZ-.4),.014,1.6,"brass"),lathe("lh",[(.20,.40),(.13,.66)],"shade",(WX-.62,1.35,WZ),n=30)]
    e=grp("WH",P,(0,HY,0)); return e
def street(spans):
    """everything of the street behind the path"""
    warm_house(spans)
    for k,(w,d,ev,ri,m,wins,door,lit,x,y,rz) in enumerate(((4.4,5,3.3,5.2,"bluec",[(-1.1,1.75),(1.1,1.75),(0,3.6)],None,(1,),-4.6,1.6,.95),(4.2,5,3.4,5.3,"yelc",[(-1.1,1.75),(1.1,1.75),(0,3.7)],None,(0,2),4.75,1.7,-1.0),(4.6,5,3.6,5.8,"greenc",[(-1.2,1.75),(1.2,1.75),(0,3.9)],None,(1,),-5.6,7.2,.15),(4.6,5,3.6,5.7,"whtc",[(-1.2,1.75),(1.2,1.75),(0,3.9)],None,(2,),5.8,7.4,-.15))): h=house(k,w,d,ev,ri,m,wins,door,lit); h.location=(x,y,0); h.rotation_euler[2]=rz
    for x,y,r,h in((-14,60,22,13),(12,66,26,17),(34,70,20,11)): lathe("mt",[(r,0),(r*.62,h*.45),(r*.28,h*.85),(.2,h)],"snw",(x,y,-.2),n=11)
    L=light("AREA","winl",(WX,HY+.9,WZ+1.1),(WX,HY+1,WZ-1),26,(1,.66,.32),spans,shape="RECTANGLE",size=2.2,size_y=1.2); light("POINT","winp",(WX-.62,HY+1.3,WZ+.5),(0,0,0),9,(1,.55,.22),spans,shadow_soft_size=.15)
    c=cyl("lp",(-1.35,4.6,1.7),.045,3.4,"dk",.032); box("lpa",(-1.12,4.6,3.36),(.55,.05,.05),"dk",.01); lathe("lph",[(.16,-.10),(.10,.02),(.02,.05)],"dk",(-.88,4.6,3.36),n=24); ball("lpb",(-.88,4.6,3.27),.085,"lit",(1,1,.6),14); box("lps",(-1.12,4.6,3.41),(.50,.07,.06),"snw",.025,4)
SA=sp(0,1)+sp(3,4)+sp(12,13)+sp(18,19)
n0=len(S.objects)
street(SA)
rowA=path_set("A",-5,5.2,(-1.25,.75)); 
bn=[]
for s in(-1,1): bn.append(hf("bank",bank,s*PW if s>0 else -8,8 if s>0 else -PW,-5,5.45,150,130,"snw") if 0 else hf("bank",lambda x,y:bank(x,y),*( (PW-.01,3.2) if s>0 else (-3.2,-PW+.01) ),-4.5,5.5,64,210,"snw"))
hf("far",lambda x,y:.42+.07*nz(x,y,.9,3)+.10-(1.4 if abs(x)<2.9 and y<5.4 else 0),-14,14,-5,16,110,90,"snw")
hf("far2",lambda x,y:.25+.5*nz(x,y,.08,3),-60,60,15.5,90,40,40,"snw")
box("gr",(0,3,-.34),(40,24,.3),"earthb",0) if 0 else None
# loose slabs of the middle part (they open in shot 13)
ROW=[-1.0,-.5,0,.5]; SLB=[]; q=random.Random(11)
for j,y in enumerate(ROW):
    for s in(-1,1): e=empty("hinge",(s*(PW+.002),y,0)); b=box("slab",(-s*.377,0,-.03),(.742,.492,.06),"bas%d"%q.randrange(4),.007); b.parent=e; SLB.append((e,s,j))
closeset(SA)
# --- shot 0: fast motion, the snow beside the path rises
for o in bn: sk(o,[(0,(1,1,.10)),(.10,(1,1,.16)),(1.0,(1,1,.55)),(2.2,(1,1,.90)),(3.2,(1,1,1)),(3.42,(1,1,1))],"LINEAR"); place(o,B[1]); o.scale=(1,1,1); o.keyframe_insert("scale",frame=fr(B[1]))
snowfall("s0",-1.5,1.5,-1.0,4.5,3.2,1000,.016,sp(0),v=2.6,wind=.5,seed=1)
for i in range(34):
    t=.12+.095*i; hero(R.uniform(-.62,.62),R.uniform(-1.05,.95),R.uniform(.045,.075),t,sp(0),fall=.42,rest=.05,melt=.24,seed=i,high=1.5)
def lump(x,y,r,t,spans,seed,melt=.95):
    """a snowball: lands at t, spreads, sinks to nothing, leaves water that dries, steam"""
    v=[];q=Vector((seed,0,0)); o=ball("lump",(0,0,0),1,"snw",seg=40)
    for p in o.data.vertices: k=1+.10*noise.noise(p.co*2.2+q)+.05*noise.noise(p.co*6+q); p.co=p.co*k
    lk(o,[(t-.36,(x-.12,y,2.2)),(t,(x,y,r*.80)),(t+.08,(x,y,r*.55)),(t+melt,(x,y,-.012))],"LINEAR"); sk(o,[(t-.36,r),(t,r),(t+.08,(r*1.22,r*1.22,r*.62)),(t+melt*.55,(r*1.25,r*1.2,r*.30)),(t+melt*.86,(r*.75,r*.7,r*.09)),(t+melt,(r*.02,r*.02,r*.01))]); rk(o,[(t-.36,(1,.4,0)),(t,(0,0,0))]); visible(o,[(max(t-.36,spans[0][0]),t+melt+.04)])
    n=40; w=plate("wt",[[((1+.14*math.sin(3*u+seed)+.08*math.sin(5*u))*math.cos(u),(1+.14*math.sin(3*u+seed))*math.sin(u)) for u in[2*PI*i/n for i in range(n)]]],.004,"wet",(x,y,.0008),.001); sk(w,[(t+.1,(r*.9,r*.9,.3)),(t+melt*.8,(r*1.45,r*1.4,.3)),(t+melt+.35,(r*1.1,r*1.0,.3)),(t+melt+1.0,(.001,.001,.3))]); visible(w,[(t+.1,min(spans[0][1],t+melt+1.0))])
    burst(t,(x,y,.05),16,1.3,0,[(t,min(t+.8,spans[0][1]))],seed,up=1.5,r=.022); snd("step_snow",t+.02,1.5,pitch=.75); snd("thud_soft",t+.01,1.5)
lump(.03,-.12,.27,.62,sp(0),1,1.05); lump(-.30,.50,.19,2.05,sp(0),4,.95); snd("steam",.95,.35)
puffs("pf0",[(R.uniform(-.55,.55),R.uniform(-.8,2.2),.02) for _ in range(9)],sp(0),.06,.24,.7,1.3,5)
# --- shot 1: shovel and salt
SV=empty("SV",(1.02,.10,.06)); parent([cyl("sh",(0,0,.86),.017,1.05,"pine",n=16),cyl("sg",(0,0,1.40),.020,.26,"dk",rot=(0,PI/2,0),n=16),hf("sb",lambda x,y:.05*(abs(x)/.2)**2,-.20,.20,0,.40,14,10,"shov"),box("se",(0,-.012,.40),(.40,.03,.03),"steelp",.006)],SV); bl=[o for o in SV.children if o.name.startswith("sb")][0]; bl.rotation_euler=(PI/2,0,0); bl.modifiers.new("s","SOLIDIFY").thickness=.012
TV=3.86; SV.rotation_euler=(0,0,0); rk(SV,[(3.5,(.10,-.10,.25)),(TV-.22,(.12,-.10,.25)),(TV,(-.50,-.06,.25)),(TV+.16,(-1.36,0,.25)),(TV+.24,(-1.26,0,.25)),(TV+.32,(-1.36,0,.25)),(5.27,(-1.38,0,.25))]); lk(SV,[(3.5,(.98,.55,.30)),(TV+.16,(.98,.60,.50)),(4.6,(.98,.6,.44)),(5.27,(.98,.6,.36))]); snd("step_snow",TV+.15,1.4,pitch=.8); snd("wood",TV-.02,.5); burst(TV+.15,(1.0,1.6,.48),26,1.3,.3,sp(1),21,1.7,.03)
SB=empty("SB",(-1.12,.25,.27)); sb=puff if 0 else None
bg=box("bg",(0,0,.27),(.40,.22,.54),"bagw",.07,6); bg.modifiers.new("d","CAST").factor=.22; tx=text3d("tx","SALT",(0,-.118,.23),.135,"inkp",.004); tp=box("tp",(0,0,.555),(.33,.05,.08),"bagw",.02); bs=box("bs",(0,-.112,.14),(.30,.012,.03),"shov",.003); parent([bg,tx,tp,bs],SB); TB=4.72
rk(SB,[(3.5,(.02,.02,.18)),(TB-.22,(.04,.02,.18)),(TB,(-.55,0,.18)),(TB+.14,(-1.50,0,.18)),(TB+.22,(-1.38,0,.18)),(TB+.30,(-1.48,0,.18)),(5.27,(-1.48,0,.18))]); lk(SB,[(3.5,(-1.00,.70,.46)),(TB+.14,(-1.00,.86,.62)),(5.27,(-1.00,.86,.50))]); snd("thud_soft",TB+.14,1.4,pitch=.8); snd("step_snow",TB+.16,1.1,pitch=.7); burst(TB+.14,(-1.0,1.15,.50),26,1.3,.3,sp(1),22,1.7,.03)
for e in(SV,SB): visible(e,sp(1))
snowfall("s1",-1.6,1.6,-1.0,4.5,3.2,900,.016,sp(1),v=1.9,wind=.3,seed=2)
for i in range(16): hero(R.uniform(-.6,.6),R.uniform(-.9,1.0),R.uniform(.045,.07),3.55+.11*i,sp(1),fall=.5,rest=.05,melt=.25,seed=60+i,high=1.4)
puffs("pf1",[(R.uniform(-.55,.55),R.uniform(-.8,2.2),.02) for _ in range(8)],sp(1),.06,.24,.7,1.3,6)
# --- shot 3: the person asks the question
YOU=guy("YOU","oran","jeanb","hair2","yelw",scarf="teal2"); r=YOU["root"]; T3=8.55
walk(YOU,7.7,T3,(.10,3.1),(.02,1.55),z=0,stop=True,step="step_stone",vol=.8)
look(YOU,[(7.7,0,0),(8.45,-.05,0),(8.72,-.52,.0),(9.2,-.52,.18),(9.62,-.50,-.18)]); rk(YOU["hipL"],[(8.80,(0,0,0)),(9.02,(.62,0,0)),(9.34,(.62,0,0)),(9.52,(0,0,0))]); rk(YOU["knL"],[(8.80,(0,0,0)),(9.02,(-.75,0,0)),(9.34,(-.70,0,0)),(9.52,(0,0,0))])
for k,s in(("L",-1),("R",1)): limb(YOU,"sh"+k,[(8.62,(-.1,-s*.10,0)),(8.95,(.35,-s*.55,0)),(9.62,(.35,-s*.6,0))]); limb(YOU,"el"+k,[(8.62,(.35,0,0)),(8.95,(1.2,0,0)),(9.62,(1.25,0,0))])
snd("step_stone",9.50,.8); snowfall("s3",-2.6,2.6,-1.6,5.2,4.2,1300,.015,sp(3),v=1.6,wind=.35,seed=3); puffs("pf3",[(R.uniform(-.55,.55),R.uniform(-1.4,3.2),.02) for _ in range(12)],sp(3),.08,.32,.95,1.7,7)
for i in range(14): hero(R.uniform(-.6,.6),R.uniform(-1.4,1.0),R.uniform(.035,.055),7.75+.13*i,sp(3),fall=.6,rest=.05,melt=.25,seed=90+i,high=1.4)
# --- shot 4: to the window; the man and his cup
MAN=guy("MAN","knit","jeanb","hair",boot=False); r=MAN["root"]; put(MAN,WX+.20,HY+.62,PI,WZ-1.30)
CUP=grp("CUP",[lathe("cu",[(.036,0),(.042,.01),(.042,.10),(.036,.10),(.034,.02)],"wht",n=24),curve("ch",[(.042,0,.03),(.075,0,.04),(.075,0,.075),(.042,0,.085)],.007,"wht")]); CUP.parent=MAN["root"]
def cup(L):
    arm(MAN,"R",[(t,(p[0]+.03,p[1]-.02,p[2])) for t,p in L]); lk(CUP,[(t,(p[0]-.01,p[1]+.035,p[2]-.03)) for t,p in L])
cup([(9.7,(.16,.30,1.22)),(10.1,(.16,.30,1.22)),(10.62,(.07,.24,1.50)),(40.38,(.16,.30,1.20)),(42.9,(.16,.30,1.22))]); look(MAN,[(9.7,-.1,.2),(10.6,.05,0),(40.38,-.18,.1),(41.4,-.25,.12),(42.9,-.22,.05)])
arm(MAN,"L",[(9.7,(-.26,.05,.92)),(10.6,(-.26,.05,.92)),(40.38,(-.26,.05,.95)),(41.25,(-.26,.05,.95)),(41.60,(-.38,.24,1.62)),(41.82,(-.52,.24,1.60)),(42.04,(-.34,.24,1.64)),(42.26,(-.52,.24,1.60)),(42.48,(-.34,.24,1.64)),(42.9,(-.48,.24,1.61))])
CA=cat("CATW",(WX-.40,HY+.13,WZ-WH/2+.10),0,"catm",.95); breathe(CA,9.7,10.7); SM=sp(4)+sp(19)
for e in(MAN["root"],CA[0]): visible(e,SM+sp(18))
snowfall("s4",-1.6,2.4,.6,5.2,4.2,900,.014,sp(4),v=1.6,wind=.35,seed=4,cam_=((.25,-.6,1.7),(.60,3.35,2.0)))
# --- shot 12, 13: the boots, then the slabs open
Y12=1.25; r=YOU["root"]
def stand2(t,x,y,rz):
    pos(YOU,t,x,y,0,rz); neutral(YOU,t)
stand2(B[12],.0,Y12,PI)
for t0 in(24.98,25.36): 
    for k,d in(("L",0),("R",.18)): rk(YOU["hip"+k],[(t0+d-.02,(0,0,0)),(t0+d+.08,(.20,0,0)),(t0+d+.17,(0,0,0))]); rk(YOU["kn"+k],[(t0+d-.02,(0,0,0)),(t0+d+.08,(-.42,0,0)),(t0+d+.17,(0,0,0))]); snd("step_stone",t0+d+.17,1.0)
look(YOU,[(25.96,0,0),(26.3,0,0),(26.55,-.50,0),(27.95,-.50,0)]); 
for k,s in(("L",-1),("R",1)): limb(YOU,"sh"+k,[(26.25,(0,-s*.10,0)),(26.52,(.25,-s*1.05,0)),(27.2,(.2,-s*.85,0)),(27.9,(.2,-s*.9,0))]); limb(YOU,"el"+k,[(26.25,(0,0,0)),(26.52,(.9,0,0)),(27.9,(.8,0,0))])
snowfall("s12",-1.4,1.4,.2,4.5,3.0,800,.013,sp(12),v=1.5,wind=.3,seed=12,cam_=((.42,-.1,.34),(.22,-.02,.26))); snowfall("s13",-1.8,1.8,-1.1,4.5,4.0,900,.013,sp(13),v=1.5,wind=.3,seed=13)
for i in range(12): hero(R.uniform(-.55,.55),R.uniform(.45,1.05),R.uniform(.030,.045),24.75+.10*i,sp(12),fall=.6,rest=.06,melt=.25,seed=120+i,high=1.0)
puffs("pf12",[(R.uniform(-.6,.6),R.uniform(.9,2.4),.02) for _ in range(6)],sp(12),.05,.20,.6,1.3,8)
PIT=[box("p0",(0,-.25,-.27),(1.60,2.02,.10),"sandb",0)]; 
for i in range(9): PIT.append(ball("pg",(R.uniform(-.7,.7),R.uniform(-1.1,.6),-.222),R.uniform(.015,.03),"peb%d"%(i%3),(1.2,1,.6),10))
SP=[]; ny=11; dy=1.80/ny; x_=.60
for i in range(ny+1): y=.62-dy*i; a=(x_ if i%2 else -x_); SP+=[(a,y,-.165),(-a,y,-.165)]
TPP=26.24; PIT.append(flowpipe("serp",rounded(SP,dy*.5),.030,[(25.96,.05),(TPP,.10),(27.55,1.0)],sp(13),0,ca=CW,v=1.5,per=.55,st=1.0)); [visible(o,sp(13)) for o in PIT]
for x in(-.42,0,.42): visible(box("cl",(x,-.25,-.200),(.035,1.95,.012),"steelp",.004),sp(13))
for e,s,j in SLB:
    t=26.02+.17*(3-j)+(.05 if s>0 else 0); f=[(25.96,0),(t,0),(t+.26,s*1.75),(t+.40,s*2.66),(t+.47,s*2.58),(t+.54,s*2.66)]; rk(e,[(k,(0,v,0)) for k,v in f]); lk(e,[(25.96,(s*(PW+.002),ROW[j],0)),(t+.12,(s*(PW+.002),ROW[j],.02)),(t+.40,(s*(PW+.03),ROW[j],.10))]); snd("stone",t+.02,.6,pitch=1.1); snd("stone",t+.40,1.4,pitch=.7+.05*j)
    e.location=(s*(PW+.002),ROW[j],0); e.keyframe_insert("location",frame=fr(B[14])); e.rotation_euler=(0,0,0); e.keyframe_insert("rotation_euler",frame=fr(B[14]))
light("AREA","pitl",(0,-1.8,1.6),(0,0,-.2),26,(1,.80,.55),sp(13),shape="DISK",size=.8)
puffs("pf13",[(R.uniform(-.5,.5),R.uniform(-1.0,.6),-.1) for _ in range(9)],sp(13),.07,.26,.9,1.2,9)
snd("stream",26.3,.55,dur=1.65)
# --- shot 18, 19: home again
T18=39.42; [setattr(YOU[a+k],"rotation_euler",(0,-q_*.10,0) if a=="sh" else (.35,0,0)) for k,q_ in(("L",-1),("R",1)) for a in("sh","el")]; walk(YOU,37.04,T18,(.0,4.75),(-.18,1.9),stop=False,step="step_stone",vol=1.0); stand(YOU,T18+.10,-.18,1.9,PI,0)
for k in("L","R"): neutral(YOU,T18+.10)
rk(YOU["hipR"],[(39.62,(0,0,0)),(39.76,(.35,0,0)),(39.90,(0,0,0))]); rk(YOU["knR"],[(39.62,(0,0,0)),(39.76,(-.6,0,0)),(39.90,(0,0,0))]); snd("step_stone",39.90,.9)
look(YOU,[(37.04,0,0),(39.4,0,0),(40.38,0,0)]); snowfall("s18",-1.5,1.5,-.4,5.2,3.4,1700,.015,sp(18),v=2.1,wind=.6,seed=18,cam_=((.50,2.30,.42),(.32,.20,.36))); snowfall("s19",-1.8,2.2,.0,5.2,4.4,1500,.015,sp(19),v=1.6,wind=.4,seed=19,cam_=((.30,.75,.36),(.45,-1.55,1.0)))
for i in range(26): hero(R.uniform(-.6,.6),2.3-.63*.12*i+R.uniform(.75,2.0),R.uniform(.035,.055),37.1+.12*i,sp(18),fall=.6,rest=.05,melt=.25,seed=200+i,high=1.2)
for i in range(22): hero(R.uniform(-.6,.65),R.uniform(.3,1.7),R.uniform(.035,.055),40.45+.115*i,sp(19),fall=.6,rest=.05,melt=.25,seed=240+i,high=1.2)
puffs("pf18",[(R.uniform(-.6,.6),R.uniform(3.0,4.6),.02) for _ in range(5)],sp(18),.05,.22,.7,1.4,10); puffs("pf19",[(R.uniform(-.6,.6),R.uniform(2.5,4.4),.02) for _ in range(7)],sp(19),.05,.22,.7,1.4,11)
breathe(CA,40.4,42.9); limb(YOU,"shL",[(41.2,(0,.10,0)),(41.55,(.1,2.45,0)),(41.8,(.1,2.75,0)),(42.05,(.1,2.40,0)),(42.3,(.1,2.75,0)),(42.55,(.1,2.40,0)),(42.9,(.1,2.7,0))]) if 0 else None
visible(YOU["root"],sp(3)+sp(12,13)+sp(18,19)); look(YOU,[(40.38,0,0),(42.0,0,0),(42.9,0,0)])
closeset(SA)
# ================= macro: crystals on the stone =================
X=50; boxes("mc",[(X-.30,.18,-.03,.59,.79,.06,0),(X+.305,.18,-.03,.60,.79,.06,1),(X-.30,.985,-.03,.59,.80,.06,2),(X+.305,.985,-.03,.60,.80,.06,3),(X-.30,-.63,-.03,.59,.80,.06,1),(X+.305,-.63,-.03,.60,.80,.06,0)],["bas1","bas3","bas0","bas2"],.012); box("mcb",(X,.2,-.06),(3,3,.04),"dk",0)
hf("mcs",lambda x,y:.10+.16*ss((y-1.35)/.3)+.03*nz(x,y,6,1),X-2,X+2,1.32,3.2,60,30,"snw")
def bigfl(x,y,r,t,mt,seed): hero(X+x,y,r,t,sp(2),fall=.62,rest=mt-t,melt=.42,seed=seed,high=1.0,drift=.12); snd("steam",mt+.05,.4)
bigfl(-.02,.16,.115,5.92,6.70,1); bigfl(-.24,.42,.075,5.50,5.95,2); bigfl(.10,.30,.06,5.42,5.72,9); bigfl(.25,.46,.085,6.22,6.62,3); bigfl(.20,-.05,.070,6.62,6.95,4); bigfl(-.22,.02,.075,7.02,7.28,5); bigfl(.06,.62,.08,6.90,7.18,6); bigfl(-.34,.70,.07,6.45,6.8,7); bigfl(.36,.80,.07,7.1,7.35,8)
snowfall("sm",X-1.4,X+1.4,.9,2.8,1.6,220,.012,sp(2),v=1.1,wind=.15,seed=22); puffs("pfm",[(X+x,y,.01) for x,y in((-.05,.2),(.2,.4),(-.25,.5),(.1,.0),(.3,.8),(-.3,.05))],sp(2),.03,.12,.42,1.1,12)
closeset(sp(2))
# ================= living room (shots 5, 8, 9) =================
X=100; BY=2.4; box("fl",(X,.4,-.05),(7,5,.1),"floorG",0); boxes("fp",[(X-3.4+.2*i,.4,.002,.012,5,.004,0) for i in range(34)],["oak"],0)
w_,h_,z_=1.7,1.25,1.72
for x0,x1,z0,z1 in((-3,-w_/2,0,3.2),(w_/2,3,0,3.2),(-w_/2,w_/2,0,z_-h_/2),(-w_/2,w_/2,z_+h_/2,3.2)): box("bw",(X+(x0+x1)/2,BY+.08,(z0+z1)/2),(x1-x0,.16,z1-z0),"wallr",0)
for s in(-1,1): box("sw",(X+s*2.45,.4,1.6),(.1,4.2,3.2),"wallr",0)
boxes("wf",[(X-w_/2,BY-.01,z_,.09,.12,h_+.09,0),(X+w_/2,BY-.01,z_,.09,.12,h_+.09,0),(X,BY-.01,z_+h_/2,w_-.09,.12,.09,0),(X,BY+.0,z_,.05,.07,h_-.09,0),(X,BY-.10,z_-h_/2-.01,w_+.24,.34,.06,0)],["wht"],.004)
box("ou",(X,BY+3.6,2.5),(9,.1,7),"skyw",0); hf("os",lambda x,y:.98+.10*nz(x,y,2,2)+.05*(y-BY),X-3,X+3,BY+.2,BY+3.4,40,24,"snw"); hh=house(20,3.4,2,2.7,4.4,"bluec",[(-.8,1.6),(.8,1.6)],None,(1,)); hh.location=(X+.9,BY+2.6,.2); hh.scale=(.8,)*3
snowfall("s5",X-1.6,X+1.6,BY+.4,BY+2.2,2.6,600,.017,sp(5)+sp(8,9),v=1.3,wind=.2,seed=5,z0=.9)
RX=[X-.57+.114*i for i in range(11)]; RZ0,RZ1=.24,.90; RY_=BY-.20
def rad_mat():
    m=mat("radm",(.9,.9,.88),.35); M["radm"]=m; N=m.node_tree; b=N.nodes["Principled BSDF"]; g=N.nodes.new("ShaderNodeNewGeometry"); s=N.nodes.new("ShaderNodeSeparateXYZ"); N.links.new(g.outputs["Position"],s.inputs[0]); mr=N.nodes.new("ShaderNodeMapRange"); N.links.new(s.outputs[0],mr.inputs[0]); mr.inputs[1].default_value=X-.6; mr.inputs[2].default_value=X+.6
    rp=N.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color=(1,.52,.14,1); rp.color_ramp.elements[1].color=(1,.06,.005,1); N.links.new(mr.outputs[0],rp.inputs[0]); N.links.new(rp.outputs[0],b.inputs["Base Color"]); N.links.new(rp.outputs[0],b.inputs["Emission Color"]); q=N.nodes.new("ShaderNodeMath"); q.operation="MULTIPLY_ADD"; N.links.new(mr.outputs[0],q.inputs[0]); q.inputs[1].default_value=.75; q.inputs[2].default_value=.14; N.links.new(q.outputs[0],b.inputs["Emission Strength"])
rad_mat(); RP=[]
for x in RX: RP+=[box("rt",(x,RY_,(RZ0+RZ1)/2),(.078,.13,RZ1-RZ0),"radm",.036,5)]
for z in(RZ0+.05,RZ1-.05): RP.append(cyl("rh",(X,RY_,z),.034,1.24,"radm",rot=(0,PI/2,0)))
for x in(-.5,.5): RP.append(box("rf",(X+x,RY_,.12),(.05,.10,.24),"wht",.01))
flowpipe("inp",rounded([(X+1.05,RY_,-.05),(X+1.05,RY_,RZ1-.05),(X+.60,RY_,RZ1-.05)],.07),.028,[(10.7,1),(19,1)],sp(5)+sp(8,9),0,ca=CH,v=1.0); flowpipe("oup",rounded([(X-.60,RY_,RZ0+.05),(X-1.05,RY_,RZ0+.05),(X-1.05,RY_,-.05)],.07) if 0 else rounded([(X-.60,RY_,RZ0+.05),(X-.92,RY_,RZ0+.05),(X-.92,RY_-.10,RZ0+.05),(X-.92,RY_-.10,-.05)],.05),.028,[(10.7,1),(19,1)],sp(5)+sp(8,9),0,ca=CC,v=.7)
for x,z in((X+.68,RZ1-.05),(X-.68,RZ0+.05)): cyl("vl",(x,RY_,z),.045,.07,"brass",rot=(0,PI/2,0)); 
cyl("vk",(X+.68,RY_-.07,RZ1-.05),.032,.08,"wht",rot=(PI/2,0,0))
# the round thermometer on the pipe that goes out
GA=empty("GA",(X-.92,RY_-.17,.50)); parent([cyl("g0",(0,0,0),.165,.05,"brass",rot=(PI/2,0,0),n=64,bev=.01),cyl("g1",(0,-.018,0),.148,.03,"wht",rot=(PI/2,0,0),n=64,bev=0)],GA)
def arc(a0,a1,r0,r1,n=20): return [(r1*math.cos(a0+(a1-a0)*i/n),r1*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]+[(r0*math.cos(a1+(a0-a1)*i/n),r0*math.sin(a1+(a0-a1)*i/n)) for i in range(n+1)]
for a0,a1,m in((PI*1.2,PI*.80,"bluec"),(PI*.80,PI*.40,"warm"),(PI*.40,-PI*.2,"redc")): plate("ga",[arc(a0,a1,.095,.130)],.006,m,(0,-.036,0),.001,rot=(PI/2,0,0)).parent=GA
for i in range(13): a=PI*1.2-i*PI*1.4/12; box("tk",(.112*math.cos(a),-.040,.112*math.sin(a)),(.042,.003,.006),"inkp",0,rot=(0,-a,0)).parent=GA
ND=empty("ND",(0,-.046,0)); parent([box("nd",(.050,0,0),(.125,.006,.012),"inkp",.002),cyl("nc",(0,0,0),.018,.012,"inkp",rot=(PI/2,0,0),n=20)],ND); ND.parent=GA
aH,aW=PI*.02,PI*.62; rk(ND,[(10.7,(0,-aW,0)),(16.7,(0,-aH,0)),(18.10,(0,-aH-.05,0)),(18.28,(0,-aH,0)),(18.70,(0,-aW-.16,0)),(18.84,(0,-aW+.08,0)),(18.96,(0,-aW,0)),(22,(0,-aW,0))]); visible(GA,sp(8,9)); snd("click",18.70,.9)
SOF=grp("SOF",[box("s0",(0,0,.26),(.95,1.9,.28),"sofa",.08,5),box("s1",(-.40,0,.62),(.24,1.9,.62),"sofa",.10,5),box("s2",(0,-.88,.48),(.95,.20,.38),"sofa",.08,5),box("s2",(0,.88,.48),(.95,.20,.38),"sofa",.08,5),box("c1",(-.14,.45,.60),(.18,.44,.42),"cush",.08,5,rot=(0,-.3,.1)),box("c2",(-.14,-.30,.60),(.18,.42,.40),"plaid",.08,5,rot=(0,-.3,-.2))],(X-1.72,.55,0)); box("rug",(X-.05,.55,.012),(1.9,1.7,.024),"rugw",.012); box("rug2",(X-.05,.55,.020),(1.55,1.35,.020),"knit",.01); box("rug3",(X-.05,.55,.024),(1.35,1.15,.020),"rugw",.01)
cyl("lb",(X+1.75,1.75,.02),.16,.04,"brass"); cyl("ls",(X+1.75,1.75,.85),.014,1.66,"brass"); lathe("lh",[(.25,1.55),(.16,1.92)],"shade",(X+1.75,1.75,0),n=36); light("POINT","lpl",(X+1.75,1.75,1.66),(0,0,0),24,(1,.60,.28),sp(5)+sp(8,9),shadow_soft_size=.12); 
box("pi0",(X-1.62,BY-.03,1.9),(.62,.05,.80),"oak",.01); box("pi1",(X-1.62,BY-.06,1.9),(.50,.02,.68),"wht",0); lathe("pi2",[(.17,0),(.02,.26)],"tealc",(X-1.66,BY-.075,1.72),n=3,sy=.1); cyl("pi3",(X-1.52,BY-.08,2.08),.07,.01,"cush",rot=(PI/2,0,0),n=30)
C5=cat("CAT5",(X+.38,BY-.13,z_-h_/2+.02),0,"catm",.95); breathe(C5,10.7,12.2); breathe(C5,16.7,21.2)
lathe("pt",[(.06,0),(.085,.13),(.09,.14),(.02,.12)],"pot",(X-.55,BY-.12,z_-h_/2+.02),n=24); [mesh_("lf",[(0,0,0),(.022*math.cos(a+1.57)+.05*math.cos(a),.022*math.sin(a+1.57)+.05*math.sin(a),.12),(.12*math.cos(a),.12*math.sin(a),.20),(-.022*math.cos(a+1.57)+.05*math.cos(a),-.022*math.sin(a+1.57)+.05*math.sin(a),.12)],[(0,1,2,3)],"leaf").__setattr__("location",(X-.55,BY-.12,z_-h_/2+.14)) for a in[i*.7 for i in range(9)]]
MB=guy("MB","knit","jeanb","hair",boot=False); put(MB,X-.16,1.60,.0) 
L=[];
for i in range(18): t=10.7+.10*i; s=.022*(1 if i%2 else -1); L.append((t,s))
arm(MB,"R",[(t,(.050,.44+s,1.04)) for t,s in L if t<12.18]); arm(MB,"L",[(t,(-.030,.44-s,1.05)) for t,s in L if t<12.18]); look(MB,[(10.7,-.30,-.1),(11.3,-.25,-.45),(12.1,-.30,-.40)]); snd("cloth",10.85,.35); snd("cloth",11.25,.35); snd("cloth",11.65,.3)
# shot 9: he stands beside the pipe, touches it, shivers and says no
def sho(t): return .012*math.sin(t*46) if 20.36<t<21.2 else 0
r=MB["root"]; pos(MB,B[9],X-1.36,1.32,0,-.62+PI*1.0); 
for f in range(fr(B[9]),fr(21.2)+1): t=(f-1)/FPS; r.location=(X-.34+sho(t),1.42,0); r.rotation_euler=(0,0,PI-.10); r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f)
arms(MB,[(19.96,(.05,.26,1.22)),(20.30,(-.10,.23,1.24)),(21.15,(-.11,.23,1.24))])
look(MB,[(19.96,-.12,0),(20.30,-.10,0),(20.42,-.10,.42),(20.60,-.10,-.42),(20.78,-.10,.42),(20.96,-.10,-.38),(21.14,-.10,.1)]); snd("cloth",20.10,.5); snd("cloth",20.42,.4); snd("cloth",20.78,.4); snd("breath",20.5,.5)
light("AREA","rk",(X-1.5,-2.4,2.8),(X,1.6,1.0),70,(1,.82,.60),sp(5)+sp(8,9),shape="DISK",size=1.6); light("AREA","rw",(X,BY-.05,2.3),(X,0,.8),16,(.65,.80,1),sp(5)+sp(8,9),shape="RECTANGLE",size=1.5,size_y=.6); light("POINT","rg",(X+.2,BY-.55,.55),(0,0,0),5,(1,.25,.05),sp(5)+sp(8,9),shadow_soft_size=.3)
for o in kids(MB["root"]): visible(o,sp(5)+sp(9)) if not o.name.startswith("sm") else None
for o in kids(MB["head"]):
    if o.name.startswith("sm"): visible(o,sp(5))
v=[];f=[]; tube(v,f,[(x*.032,.1125-.018*x*x,.052-.013*x*x) for x in[-1+i/5 for i in range(11)]],.0058,8); o=mesh_("sad",v,f,"mouth"); o.parent=MB["head"]; visible(o,sp(9))
closesetB=closeset(sp(5)+sp(8,9))
# ================= out of the ground (shot 6) =================
X=200; HB=6.4
def layer(z1,z0,m,seed):
    v=[];f=[];n=60
    for i in range(n+1): x=-5+10*i/n; v+=[(X+x,0,z1+.14*nz(x,z1,.7,seed)+.05*nz(x,z1,2.3,seed)),(X+x,0,z0-.4),(X+x,3,z1+.1)]
    for i in range(n): a=3*i; f+=[(a+1,a+4,a+3,a),(a,a+3,a+5,a+2)]
    return mesh_("ly",v,f,m)
layer(0,-.5,"earthb",1).location.z=-.16; [layer(z,z0,m,k).__setattr__("location",(0,-.004*(k),0)) for k,(z,z0,m) in enumerate(((-.45,-1.9,"rockA"),(-1.9,-3.5,"rockB"),(-3.4,-5.0,"rockC")),1)]
for i in range(70): x=R.uniform(-2.4,2.4); z=R.uniform(-4.7,-.5); (abs(x)>.35) and ball("rk",(X+x,-.03,z),R.uniform(.05,.17),R.choice(["rockA","rockB","rockC","peb2"]),(1.3,.35,.8),9)
hf("sg",lambda x,y:.10+.12*nz(x,y,1.1,4)+.10*ss((abs(x-X)-.4)/.6)-.45*(1-ss((y+.12)/.22)),X-6,X+6,-.12,7,70,150,"snw")
v=[(X-3+6*i/60,-.05,-4.85+.22*math.sin(i*.33)+.10*math.sin(i*.9)) for i in range(61)]; mesh_("mg",v+[(x,y,-8) for x,y,z in v],[(i+61,i+62,i+1,i) for i in range(60)],"magma")
for i in range(46): 
    o=ball("bb",(0,0,0),R.uniform(.03,.085),"warm",seg=10); x=X+R.uniform(-1.6,1.6); t0=12.2+R.uniform(-.6,1.1); lk(o,[(t0,(x,-.10,-5.3)),(t0+.9,(x+(X-x)*.75,-.10,-4.35))]); visible(o,[(max(12.2,t0),min(13.6,t0+.9))])
WP=flowpipe("well",[(X,-.07,-4.7+.2*i) for i in range(26)],.13,[(12.2,.02),(12.42,.05),(13.34,1.0),(14.2,1.0)],sp(6),0,24,ca=CH,v=4.2,per=.9,st=1.3)
for z in(-4.0,-2.6,-1.2,.35): cyl("wr",(X,-.07,z),.165,.10,"steelp",n=40)
cyl("wh",(X,-.07,.30),.24,.10,"redc",n=40); [cyl("wb",(X+.20*math.cos(a),-.07+.20*math.sin(a),.37),.022,.06,"steelp",n=6,bev=0) for a in[i*PI/4 for i in range(8)]]; cyl("wt",(X,-.07,.50),.16,.30,"steelp",.13,n=40)
TW_=13.38; jet("gey",(X,-.07,.66),(0,0,7.6),1.0,1500,.032,TW_,15,sp(6),life=1.25,r0=.08,floor=.1,stretch=1.7,m="gey")
for i in range(16):
    o=card("sc","steamT"); t=TW_+.045*i; a=i*2.4; lk(o,[(t,(X,-.07,.8)),(t+.9,(X+.75*math.cos(a)*(.3+i/16),.4*math.sin(a),2.2+1.4*(i%5)/5))],"LINEAR"); sk(o,[(t,.05),(t+.3,.42),(t+.9,.85)]); visible(o,[(t,14.2)])
for x,y,r,h in((-7,26,9,5.0),(6,30,12,7)): lathe("mt",[(r,0),(r*.6,h*.45),(r*.25,h*.88),(.1,h)],"snw",(X+x,y,-.3),n=10)
hf("sg2",lambda x,y:.1+.3*nz(x,y,.2,4),X-30,X+30,6.8,40,30,20,"snw"); snowfall("s6",X-2,X+2,.5,5,5,600,.02,sp(6),v=1.6,wind=.4,seed=6)
snd("bubbles",12.25,.9,pitch=.7); snd("river",12.45,.8,dur=1.0,pitch=.8); snd("spray",TW_,1.5,pitch=.7); snd("steam_run",TW_+.05,1.0,dur=.75)
light("AREA","mgl",(X,-1.6,-4.6),(X,0,-3.6),45,(1,.32,.06),sp(6),shape="DISK",size=1.6)
closeset(sp(6))
# ================= the house cut open (shots 7, 11) =================
X=300; S7=sp(7)+sp(11); HW_=1.55   # half width of the house, floors at z .0 and 1.55 m (a doll's house: 1:1.7)
FZ=[0,1.62]; CZ=3.24
box("dw",(X,1.25,CZ/2),(2*HW_,.08,CZ),"wallr",0); [box("dr",(X+(-.775 if c==0 else .775),1.20,FZ[k]+.81),(1.55,.02,1.62),m,0) for c,k,m in((0,0,"wallr"),(1,0,"wallr3"),(0,1,"wallr2"),(1,1,"tileb"))]
boxes("ds",[(X,.62,FZ[k]-.04,2*HW_,1.30,.10,0) for k in(0,1)]+[(X,.62,CZ,2*HW_,1.30,.10,0)]+[(X,.62,CZ/2,.07,1.27,CZ-.1,0)]+[(X+s*(HW_+.07),.62,CZ/2-.02,.12,1.36,CZ+.16,1) for s in(-1,1)],["wht","redc"],0)
for s in(-1,1): a=math.atan2(1.35,HW_+.2); l=math.hypot(1.35,HW_+.2)+.16; box("dro",(X+s*(HW_+.2)/2,.60,CZ+.05+.675),(l,1.55,.09),"roofd",.01,rot=(0,s*a,0)); box("drs",(X+s*(HW_+.2)/2,.60,CZ+.17+.675),(l,1.5,.17),"snw",.07,4,rot=(0,s*a,0))
plate("dga",[[(-HW_,0),(HW_,0),(0,1.24)]],.06,"wallr",(X,1.1,CZ+.04),.002,rot=(PI/2,0,0)); 
hf("gs",lambda x,y:-.02+(.26*ss((abs(x-X)-HW_-.12)/.2)+.05*nz(x,y,1.3,2) if abs(x-X)>HW_+.12 else -.2)*(1 if not X+2.55<x<X+4.6 else 0)-(.05 if X+2.55<x<X+4.6 else 0),X-4,X+6.5,.0,5,210,40,"snw")
v=[(X-4+10.5*i/210,.0) for i in range(211)]; 
fz=lambda x:-.02+(.26*ss((abs(x-X)-HW_-.12)/.2)+.05*nz(x,0,1.3,2) if abs(x-X)>HW_+.12 else -.2); mesh_("gsf",[(x,.0,(fz(x) if not X+2.55<x<X+4.6 else -.07)) for x,_ in v]+[(x,.0,-.12) for x,_ in v],[(i+211,i+212,i+1,i) for i in range(210)],"snw")
box("ge",(X+1.2,2.5,-1.92),(11,5,3.6),"earthb",0); 
for i in range(120): x=R.uniform(-3.4,5.4); z=R.uniform(-1.9,-.2); (x<1.0 or z<-1.15) and ball("pb",(X+x,.0,z),R.uniform(.02,.06),"peb%d"%R.randrange(3),(1.2,.5,.8),9)
box("fo",(X,.60,-.24),(2*HW_+.3,1.24,.30),"kerb",.01)
# rooms: a sofa, a bed, a table, a bath
def sofa(x,z,m,s=.62): P=[box("q",(0,0,.24),(1.3,.6,.26),m,.07,4),box("q",(0,.24,.52),(1.3,.18,.50),m,.07,4)]+[box("q",(a*.62,0,.40),(.16,.6,.34),m,.06,4) for a in(-1,1)]; grp("so",P,(x,.80,z)).scale=(s,)*3
sofa(X-.95,FZ[0],"sofa"); P=[box("b",(0,0,.20),(1.5,.8,.20),"oak",.02),box("b",(0,0,.36),(1.44,.76,.18),"white",.06,4),box("b",(.15,-.02,.44),(1.0,.80,.12),"cush",.05,4),box("b",(-.56,0,.50),(.30,.52,.12),"white",.05,4),box("b",(-.76,0,.42),(.07,.84,.62),"oak",.02)]; grp("bed",P,(X-.95,.72,FZ[1])).scale=(.66,)*3
P=[box("t",(0,0,.74),(1.0,.6,.05),"oak",.01)]+[box("t",(a*.42,b*.22,.36),(.06,.06,.72),"oak",.005) for a in(-1,1) for b in(-1,1)]+[lathe("t",[(.12,.77),(.18,.84),(.02,.80)],"cush",(0,0,0),n=24)]+[box("st",(a*.78,0,.44),(.34,.36,.05),"redc",.01) for a in(-1,1)]+[box("st",(a*.93,0,.68),(.05,.36,.50),"redc",.01) for a in(-1,1)]+[box("st",(a*.78+c*.14,b*.14,.21),(.04,.04,.42),"redc",0) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; grp("tab",P,(X+.98,.72,FZ[0])).scale=(.60,)*3
P=[box("ba",(0,0,.32),(1.4,.62,.55),"wht",.16,6),box("bi",(0,0,.585),(1.16,.40,.03),"water",.01),cyl("bt",(.55,.2,.75),.02,.35,"steelp"),*[ball("fo",(-.4+.16*i,-.05+.08*(i%2),.62),.09,"flk",seg=10) for i in range(6)]]; grp("bath",P,(X+.98,.72,FZ[1])).scale=(.62,)*3
for x,z in((-.95,1.10),(.98,1.10),(-.95,2.72),(.98,2.72)): boxes("pw",[(X+x,1.17,z,.52,.04,.42,0),(X+x,1.15,z,.44,.02,.34,1)],["wht","skyw"],0)
# radiators light up one after the other; the pipe runs in front of the walls
RT_=[(-.42,FZ[0],14.86),(-.42,FZ[1],15.14),(.42,FZ[1],15.50),(.42,FZ[0],15.86)]
def rlit(name,t,c0=(.75,.76,.75),c1=CH,st=1.3):
    m=mat(name,c0,.35); M[name]=m; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value=(*c1,1); kval(b.inputs["Base Color"],[(t-.02,(*c0,1)),(t+.16,(*c1,1))]); kval(b.inputs["Emission Strength"],[(t-.02,0),(t+.10,st*1.5),(t+.35,st)]); return m
for i,(x,z,t) in enumerate(RT_):
    rlit("rl%d"%i,t,c1=[CH,(1,.13,.01),(1,.20,.015),(1,.30,.02)][i]); boxes("ra",[(x_,0,.27,.050,.075,.36,0) for x_ in[-.20+.066*k for k in range(7)]]+[(0,0,.12,.46,.05,.05,0),(0,0,.42,.46,.05,.05,0)],["rl%d"%i],.016).location=(X+x,.20,z); snd("click",t,.8,pitch=.8+.1*i)
FY=.10; Pp=rounded([(X-2.2,FY-.07,-1.75),(X-1.40,FY-.07,-1.75),(X-1.40,FY,-.10),(X-1.40,FY,.12),(X-.62,FY,.12),(X-.13,FY,.12),(X-.13,FY,FZ[1]+.12),(X+.13,FY,FZ[1]+.12),(X+.70,FY,FZ[1]+.12),(X+.70,FY,FZ[1]-.35),(X+.13,FY,FZ[1]-.35),(X+.13,FY,.12),(X+1.38,FY,.12),(X+1.38,FY,-.12),(X+1.38,FY-.07,-.50)],.07)
flowpipe("hp",Pp,.040,[(14.2,.10),(16.05,1.0),(24.8,1.0)],S7,0,16,ca=CH,cb=CW,u0=.45,u1=.95,v=1.6,per=.6,st=1.15)
PS=[(X+1.38,FY-.07,-.50),(X+1.38,FY-.07,-1.02),(X+2.35,FY-.07,-1.02),(X+2.35,FY-.07,-.27)]; n=11
for i in range(n): a=X+2.68+.155*i; PS+=[(a,FY-.07,-.27 if i%2==0 else -.47),(a,FY-.07,-.47 if i%2==0 else -.27)]
flowpipe("rp",rounded(PS,.07),.036,[(22.92,.03),(24.55,.80),(24.8,.9)],sp(11),0,16,ca=CW,v=2.0,per=.6,st=1.15); 
hf("gp",lambda x,y:0,X-3,X-2.9,3,3.1,1,1,"snw"); boxes("pv",[(X+2.60+.5*i+.25,.0+.26*j+.13,-.05,.492,.252,.07,(i+j)%4) for i in range(4) for j in range(18)],["bas0","bas1","bas2","bas3"],.006); box("pvs",(X+3.6,2.2,-.12),(2.05,4.5,.06),"sandb",0)
snowfall("s7",X-3,X+6,.9,4,5,900,.016,sp(7)+[(22.92,24.7)],v=1.2,wind=.2,seed=7) if 0 else [snowfall("s7",X-3,X+3,1.7,4,5.4,500,.018,sp(7),v=1.4,wind=.2,seed=7),snowfall("s11",X+1.7,X+5.5,.12,3,3.4,800,.014,sp(11),v=1.4,wind=.2,seed=11)]
for x,y,m,k in((-4.2,6.5,"yelc",30),(4.6,6.8,"bluec",31)): h=house(k,3.6,3,2.8,4.6,m,[(-.9,1.6),(.9,1.6),(0,3.1)],None,(0,)); h.location=(X+x,y,.1)
hf("gb",lambda x,y:.22+.06*nz(x,y,1,2),X-20,X+20,4.9,30,50,30,"snw"); lathe("mt",[(16,0),(9,5),(3,9),(.1,10)],"snw",(X-6,50,-.3),n=10)
WK=guy("WK","teal2","jeanb","hair","knit"); put(WK,X+3.75,.75,PI-.5,-.0); 
WK["root"].rotation_euler[2]=PI*.5; walk(WK,22.92,24.75,(X+4.9,.85),(X+3.5,.85),z=-.015,step="step_stone",vol=.5,seen=(23.7,24.7)); visible(WK["root"],sp(11)); puffs("pf11",[(X+2.8+.35*i,.5+.2*(i%3),0) for i in range(6)],sp(11),.05,.2,.6,1.2,14)
snd("river",14.25,.6,dur=1.9,pitch=1.1); snd("stream",22.95,.9,dur=1.7,pitch=.9)
light("AREA","dhl",(X-1.2,-3.4,3.4),(X,.6,1.4),95,(1,.86,.66),sp(7),shape="DISK",size=1.4); [light("POINT","dp",(X+x,.45,z+1.2),(0,0,0),5,(1,.62,.32),S7,shadow_soft_size=.1) for x,z in((-.8,0),(.8,0),(-.8,1.62),(.8,1.62))]; light("AREA","ugl",(X+2.6,-2.6,-.2),(X+2.6,0,-.7),34,(1,.70,.42),sp(11),shape="DISK",size=1.6)
closeset(S7)
# ================= the drain (shot 10) =================
X=400; boxes("dt",[(X-2+.25*i+.125,-1.25+.25*j+.125,-.02,.244,.244,.04,(i*7+j*3)%5==0) for i in range(16) for j in range(12) if not(abs(-2+.25*i+.125)<.2 and abs(-1.25+.25*j+.125)<.2)],["tilew","tileb"],.005); boxes("dt2",[(X-2+.25*i+.125,1.80,.125+.25*j,.244,.04,.244,(i+j)%6==0) for i in range(16) for j in range(12)],["tilew","tileb"],.005); box("dg",(X,.3,-.36),(4,3.2,.6),"dk",0) if 0 else box("dg",(X,1.83,1.5),(5,.02,3.4),"mortar",0)
plate("df",[[(-.25,-.25),(.25,-.25),(.25,.25),(-.25,.25)],[(.185*math.cos(a),.185*math.sin(a)) for a in[-2*PI*i/40 for i in range(40)]]],.04,"tilew",(X,0,-.02),.003); lathe("dr0",[(.185,.0),(.19,-.05),(.15,-.10),(.12,-.45),(.02,-.46)],"steelp",(X,0,0),n=48); lathe("dr1",[(.182,.004),(.215,.010),(.215,.018),(.182,.016)],"steelp",(X,0,0),n=48) if 0 else plate("dr1",[[(.215*math.cos(a),.215*math.sin(a)) for a in[2*PI*i/48 for i in range(48)]],[(.18*math.cos(a),.18*math.sin(a)) for a in[-2*PI*i/48 for i in range(48)]]],.014,"steelp",(X,0,.006),.003); box("dbk",(X,0,-.6),(4,4,.1),"dk",0)
flowpipe("dp",rounded([(X+.0,1.72,1.25),(X,1.72,.92),(X,.10,.92),(X,.10,.78)],.10),.055,[(21.2,1),(23,1)],sp(10),0,20,ca=CW,v=1.1); cyl("dpn",(X,.10,.79),.070,.07,"brass"); [box("dpc",(X,y,1.02),(.05,.04,.16),"steelp",.01) for y in(.6,1.4)]
TL=21.98; jet("dj1",(X,.10,.76),(0,-.18,-1.1),.10,1500,.020,20,TL-.02,[(21.2,TL+.02)],life=.36,r0=.030,floor=-.14,stretch=2.4,m="warm"); snd("water_pour",21.2,1.0,dur=TL-21.22)
jet("dj2",(X,.10,.76),(0,-.18,-1.1),.10,1000,.017,TL-.05,22.45,[(TL,22.9)],life=.33,r0=.030,floor=.06,stretch=2.4,m="warm"); jet("dj3",(X,.02,.07),(0,-.1,1.0),1.4,900,.009,TL+.02,22.55,[(TL,22.9)],life=.36,r0=.10,floor=.005,stretch=1.2,m="warm"); snd("splash",TL+.10,1.0); snd("spray",TL+.2,.6)
LID=empty("LID",(X,0,.03)); parent([cyl("ld",(0,0,0),.235,.035,"shov",n=56,bev=.01),cyl("ld2",(0,0,.030),.05,.05,"dk",n=30)],LID); HD=hand("HD","knit",1.4); HD.parent=LID; HD.location=(.0,0,.055); HD.rotation_euler=(0,-.42,-.55)
lk(LID,[(21.2,(X+1.5,-.7,1.2)),(21.60,(X+1.1,-.5,.80)),(21.80,(X+.10,-.06,.42)),(TL,(X,0,.03)),(TL+.10,(X,0,.03)),(22.9,(X,0,.03))]); visible(LID,sp(10)); snd("metal_plate_heavy",TL,1.6,pitch=.9)
light("AREA","dl",(X-1.4,-1.5,2.4),(X,0,.1),60,(1,.92,.80),sp(10),shape="DISK",size=.9); light("AREA","dl2",(X+1.6,-.8,1.6),(X,0,.2),14,(.7,.85,1),sp(10),shape="DISK",size=1.2)
closeset(sp(10))
# ================= where the pipes end (shot 14) =================
X=500; EX=.15
gz=lambda x,y:-.04 if x<X+EX else (.50*ss((x-X-EX)/.16)**.7+.05*nz(x,y,1.2,5)+.02*nz(x,y,4,5))
hf("b14",gz,X-3.4,X+3.6,-4.2,1.3,150,130,"snw"); hf("b14b",lambda x,y:.30*ss((y-1.2)/.2)+.25*ss((x-X-EX)/.4)+.06*nz(x,y,1.1,5),X-8,X+8,1.2,6.5,90,40,"snw"); boxes("p14",[(X-3.5+.5*i+.25,-4.1+.5*j+.25,-.03,.492,.492,.06,(i*3+j)%4) for i in range(8) for j in range(11)],["bas0","bas1","bas2","bas3"],.007); box("p14k",(X,1.32,-.02),(7,.09,.12),"kerb",.01); box("p14g",(X+2,.2,-.2),(8,3.2,.3),"earthb",0) if 0 else None
hf("ff14",lambda x,y:gz(x,-1.2)+.0*(y),X-3.4,X+3.6,-3.4,-1.2,150,10,"snw") if 0 else None
for i,(m,x) in enumerate((("greenc",-2.95),("redc",2.1),("bluec",6.6),("yelc",-7.0))): h=house(40+i,4.2,3,3.3,5.2,m,[(-1.05,1.8),(1.05,1.8),(0,3.6)],None,(0,2) if i%2 else (1,)); h.location=(X+x,4.4,.15)
WL=guy("WL","teal2","jeanb","hair2","knit",smile=True); r=WL["root"]; TS=29.18; walk(WL,28.0,28.92,(X-1.05,.15),(X+.02,.15),stop=False,step="step_stone",vol=1.0)
L=[(28.92,X+.02,0),(29.06,X+.24,.50),(TS-.04,X+.36,.50),(TS+.12,X+.46,.06),(TS+.20,X+.47,.10),(TS+.30,X+.47,.06),(30.3,X+.47,.05)]
for t,x,z in L: r.location=(x,.15,z); r.keyframe_insert("location",frame=1+t*FPS)
rk(WL["hipR"],[(28.92,(0,0,0)),(29.02,(1.0,0,0)),(TS+.1,(0,0,0))]); rk(WL["knR"],[(28.92,(0,0,0)),(29.02,(-1.1,0,0)),(TS+.1,(0,0,0))]); rk(WL["hipL"],[(28.92,(0,0,0)),(TS+.1,(0,0,0))]); rk(WL["knL"],[(28.92,(0,0,0)),(TS+.1,(0,0,0))])
for k,s in(("L",-1),("R",1)): limb(WL,"sh"+k,[(28.92,(0,-s*.1,0)),(TS+.02,(.1,-s*.3,0)),(TS+.16,(.2,-s*2.1,0)),(TS+.5,(.2,-s*1.75,0)),(29.95,(.3,-s*.9,0)),(30.28,(.3,-s*.95,0))]); limb(WL,"el"+k,[(28.92,(.3,0,0)),(TS+.16,(.3,0,0)),(29.95,(.9,0,0))])
look(WL,[(28.0,0,0),(TS,0,0),(TS+.2,.18,0),(29.55,-.45,0),(29.75,-.45,0),(29.95,-.05,1.0),(30.3,-.05,1.1)]); burst(TS+.10,(X+.50,.10,.45),60,1.7,.45,sp(14),31,2.6,.045); snd("step_snow",TS+.10,1.7,pitch=.6); snd("thud",TS+.10,1.0); snd("step_snow",29.04,.9)
visible(WL["root"],sp(14)); snowfall("s14",X-2.6,X+2.6,-.6,4.2,4,1300,.015,sp(14),v=1.6,wind=.35,seed=14); puffs("pf14",[(X-1.6+.22*i,-.7+.25*(i%6),.02) for i in range(8)],sp(14),.06,.24,.8,1.4,15)
for i in range(14): hero(X+R.uniform(-1.3,-.05),R.uniform(-.9,.8),R.uniform(.035,.05),28.06+.14*i,sp(14),fall=.6,rest=.05,melt=.25,seed=300+i,high=1.2)
closeset(sp(14))
# ================= map (shot 15) =================
X=600; box("mt",(X,0,-.16),(30,24,.1),"walnut",0); import map3d; GL=json.load(open(map3d.MD+"/great_lakes_states.json")); map3d._C["CAN"]=GL.pop("CAN"); map3d._U.update(GL); U=flatmap("US",(X,0,0),(-94.5,39.6,4700),4.6,7.4,states=True); TM=31.20
US_=[k for k in U.o if k in map3d._U and k not in("MI","AK","HI")]; U.colour(US_,30.40,"mapB",gap=.011,h=.05); U.rise("MI",TM,.34,.17,"mapA"); snd("wood_heavy",TM+.10,1.1,pitch=1.1); PN=U.pin(-86.11,42.79,33.00,.62,z=.17); U.done(sp(15)); H0=U.pt(-86.11,42.79)
closeset(sp(15))
# ================= downtown (shot 16) =================
X=700; FY_=3.0
def shop(x,w,h,m,md,aw,seed):
    q=random.Random(seed); box("sb",(X+x,FY_+1.5,h/2),(w-.02,3,h),"mortar",0); L=[]; nz_=int(h/.16)
    for j in range(nz_):
        for i in range(int(w/.42)+2):
            a=-w/2+i*.42-(.21 if j%2 else 0); b=min(a+.40,w/2-.01); a=max(a,-w/2+.01)
            if b-a>.05: L.append((X+x+(a+b)/2,FY_-.01,.08+j*.16,b-a,.05,.145,q.randrange(2)))
    boxes("sbr",L,[m,md],0); boxes("sc",[(X+x,FY_-.12,h+.02,w+.04,.40,.18,0),(X+x,FY_-.08,h-.22,w,.24,.10,0),(X+x,FY_-.07,3.02,w-.04,.20,.22,0)],["wht"],.01); box("scs",(X+x,FY_-.10,h+.17),(w+.06,.42,.14),"snw",.05,4)
    for i in range(3): xx=x+(i-1)*w/3.2; boxes("sw",[(X+xx,FY_-.05,4.15,.72,.08,1.25,0),(X+xx,FY_-.09,4.15,.58,.04,1.11,1),(X+xx,FY_-.11,4.15,.6,.03,.05,0),(X+xx,FY_-.12,3.48,.86,.16,.08,0)],["wht","lit" if (i+seed)%3==0 else "glass"],0)
    boxes("sf",[(X+x-.42,FY_-.06,1.45,w-1.25,.10,1.75,0),(X+x-.42,FY_-.12,1.45,w-1.45,.03,1.55,1),(X+x-.42,FY_-.07,.36,w-1.25,.12,.42,2),(X+x+w/2-.42,FY_-.06,1.20,.72,.10,2.25,2),(X+x+w/2-.42,FY_-.12,1.45,.50,.03,1.30,1)],["wht","lit",aw],.004)
    n=9; v=[];f=[]
    for i in range(n): a=X+x-w/2+.1+(w-.2)*i/n; b=X+x-w/2+.1+(w-.2)*(i+1)/n; e=boxes("aw",[((a+b)/2,0,0,b-a,1.0,.03,i%2)],[aw,"wht"],0); e.location=(0,FY_-.55,2.55); e.rotation_euler=(.55,0,0); e=boxes("aw2",[((a+b)/2,0,0,b-a,.02,.18,i%2)],[aw,"wht"],0); e.location=(0,FY_-.98,2.22)
shop(-3.5,3.3,5.7,"brickt","brickr","bluec",1); shop(0,3.5,6.3,"brickr","brickd","greenc",2); shop(3.5,3.3,5.5,"brickd","brickr","redc",3)
boxes("w16",[(X-5+.62*i+.31,.95+.62*j+.31,-.03,.61,.61,.06,(i+2*j)%2) for i in range(17) for j in range(4)],["conc0","conc1"],.008); box("k16",(X,.88,-.03),(12,.14,.14),"curb",.02); box("r16",(X,-3.0,-.12),(14,7.6,.1),"asph",0)
cyl("l16",(X-1.25,1.15,1.6),.05,3.2,"dk",.035); lathe("l16h",[(.05,0),(.15,.10),(.17,.38),(.05,.48),(.02,.56)],"lit",(X-1.25,1.15,3.2),n=8); lathe("l16t",[(.21,.38),(.05,.52),(.02,.60)],"dk",(X-1.25,1.15,3.2),n=8)
def sheet(name,x0,x1,y0,y1,z,t0,d,a=.05,delay=lambda x:0,k=1,fl=0):
    """a sheet of snow that melts away: it sinks through the ground, so holes open and grow"""
    m=8
    for i in range(m):
        xa,xb=x0+(x1-x0)*i/m,x0+(x1-x0)*(i+1)/m; o=hf(name,lambda x,y:z+a*nz(x,y,2.1,k)+a*.6*nz(x,y,5.3,k),xa,xb,y0,y1,int((xb-xa)/.045),int((y1-y0)/.045),"snw"); t=t0+delay((xa+xb)/2); move(o,t,d,dz=-(z-fl+a*1.25),over=False)
T16=34.34; sheet("m16",X-2.6,X+2.6,.98,2.96,.075,T16,.95,.045,lambda x:.06*abs(x-X+1.2)); sheet("r16s",X-3.6,X+3.6,-4,.80,-.03,T16-.02,.80,.045,lambda x:.06*abs(x-X+1.2),2,-.07)
puffs("pf16",[(X-1.2+.3*i,-.4+.45*(i%5),.02) for i in range(9)],sp(16),.08,.34,1.0,1.2,16); SH=guy("SH","redc" if 0 else "knit","jeanb","hair2","yelw"); walk(SH,34.2,35.72,(X+1.5,1.75),(X-.35,1.75),step="step_stone",vol=.8); visible(SH["root"],sp(16)); BAG=grp("BAG",[box("bg",(0,0,-.19),(.24,.13,.28),"brickt",.01),curve("bh",[(-.06,0,-.05),(-.05,0,.03),(.05,0,.03),(.06,0,-.05)],.007,"wht")],(0,.0,-.30)); BAG.parent=SH["elR"]; visible(BAG,sp(16)); snowfall("s16",X-2.6,X+2.6,-1.2,2.8,4.4,900,.017,sp(16),v=1.5,wind=.3,seed=16); snd("steam",34.45,.7); snd("drips",34.5,.7,dur=1.1)
closeset(sp(16))
# ================= the power plant (shot 17) =================
X=800; box("ge",(X+1,2.5,-2.02),(16,5,3.8),"earthb",0); [ball("pb",(X+R.uniform(-3.5,5.5),.0,R.uniform(-1.8,-.25)),R.uniform(.02,.07),"peb%d"%R.randrange(3),(1.2,.5,.8),9) for _ in range(110)]
sx0=X+1.05
hf("gs",lambda x,y:-.12+(.31+.05*nz(x,y,1.3,2))*(1-ss((x-sx0+.25)/.25)*(1-ss((y-2.35)/.2))),X-6,X+7,.0,5,180,40,"snw"); mesh_("gsf",[(X-6+13*i/180,.0,-.12+(.31+.05*nz(X-6+13*i/180,0,1.3,2))*(1-ss((X-6+13*i/180-sx0+.25)/.25))) for i in range(181)]+[(X-6+13*i/180,0,-.16) for i in range(181)],[(i+181,i+182,i+1,i) for i in range(180)],"snw")
L=[];q=random.Random(5); pw,ph=1.9,2.0; px=X-.72
for j in range(int(ph/.12)): 
    for i in range(int(pw/.30)+2): a=max(-pw/2,-pw/2+i*.30-(.15 if j%2 else 0)); b=min(pw/2,-pw/2+i*.30-(.15 if j%2 else 0)+.285); (b-a>.04) and L.append((px+(a+b)/2,.69,.12+j*.12,b-a,.05,.108,q.randrange(2)))
box("pb0",(px,1.6,ph/2+.05),(pw-.02,1.8,ph),"mortar",0); boxes("pbr",L,["brickr","brickd"],0); boxes("pbt",[(px,.66,ph+.10,pw+.12,.20,.14,0)],["wht"],.01); box("pbs",(px,1.6,ph+.22),(pw+.12,2.0,.14),"snw",.05,4); [boxes("pwi",[(px+x,.65,1.22,.34,.05,.95,0),(px+x,.62,1.22,.26,.03,.87,1),(px+x,.605,1.22,.28,.02,.03,0),(px+x,.605,1.45,.28,.02,.03,0),(px+x,.605,.99,.28,.02,.03,0)],["wht","lit"],0) for x in(-.62,0,.62)]
for x,h in((-.42,4.1),(.30,3.7)):
    lathe("cs",[(.24,ph-.1),(.17,h-.25),(.205,h-.2),(.205,h),(.13,h),(.12,h-.4)],"brickr",(px+x,1.5,0),n=40); lathe("cs2",[(.183,h-.62),(.180,h-.46)],"wht",(px+x,1.5,0),n=40)
    puffs("pfc",[(px+x,1.5,h-.05)]*3,sp(17),.14,.50,1.3,1.4,int(h*10),.7,m="steamT")
TX=35.30; Ph=rounded([(px+.55,.03,.55),(px+.55,.03,-.62),(X+1.0,.03,-.62),(X+1.0,.03,-.26)]+[p for i in range(12) for p in((X+1.18+.16*i,.03,-.26 if i%2==0 else -.46),(X+1.18+.16*i,.03,-.46 if i%2==0 else -.26))],.07); flowpipe("tp",Ph,.050,[(35.7,.42),(36.30,1),(37.1,1)],sp(17),0,16,ca=CW,v=2.0,per=.6,st=1.15); cyl("tpv",(px+.55,.03,.55),.10,.12,"steelp"); box("tpb",(px+.55,.36,.55),(.12,.66,.12),"steelp",.02)
boxes("pv",[(X+1.12+.4*i+.2,.0+.4*j+.2,-.04,.392,.392,.08,(i+j)%2) for i in range(9) for j in range(6)],["conc0","conc1"],.006); sheet("m17",X+1.0,X+4.4,.0,2.4,.07,35.62,.5,.04,lambda x:.10*(x-X-1.0),3)
def mini(x,y,w,h,m,aw): boxes("mh",[(X+x,y+.6,h/2,w,1.2,h,0),(X+x,y-.03,h+.02,w+.06,.14,.10,1),(X+x,y-.02,.42,w-.2,.06,.55,2),(X+x-w/4,y-.02,1.35,.26,.06,.42,2),(X+x+w/4,y-.02,1.35,.26,.06,.42,2)],[m,"wht","lit"],0); box("ma",(X+x,y-.17,.80),(w-.12,.34,.03),aw,0,rot=(.5,0,0)); box("ms",(X+x,y+.6,h+.12),(w+.04,1.24,.12),"snw",.05,4)
mini(1.75,2.3,1.1,1.9,"brickt","bluec"); mini(2.95,2.3,1.1,2.2,"brickd","greenc"); mini(4.15,2.3,1.1,1.8,"brickr","redc")
hf("gb",lambda x,y:.18+.06*nz(x,y,1,2),X-20,X+20,4.9,30,50,30,"snw"); [lathe("tr",[(.42,.25),(.34,.45),(.03,1.5)],"foli",(X+x,y,.1),n=9).__setattr__("scale",(s,)*3) for x,y,s in((-3.0,3.6,1.3),(-2.6,4.4,1.7),(5.2,4.2,1.5),(5.8,3.6,1.2),(.55,4.6,1.4))]
snowfall("s17",X-3,X+5,.8,4,5.4,900,.016,sp(17),v=1.5,wind=.25,seed=17); snd("machine",35.95,.7,dur=1.05,pitch=.7); snd("stream",35.7,.7,dur=1.3); snd("steam",36.5,.6)
light("AREA","ugl2",(X+.8,-2.8,-.1),(X+.8,0,-.6),36,(1,.72,.45),sp(17),shape="DISK",size=1.6)
closeset(sp(17))
# ---------- light ----------
OUT=sp(0,4)+sp(6,7)+sp(11,60-41) if 0 else [(0,B[5]),(B[6],B[8]),(B[11],60)]
light("SUN","sun",(-5,-6,7.5),(0,0,0),2.5,(1,.90,.76),OUT,angle=.10)
daylight(((0,.50,.92),(B[5],.16,.9),(B[6],.50,.92),(B[8],.16,.9),(B[11],.50,.92)),sky=(.50,.66,.88))
# ---------- camera ----------
sh=[
 (0,(.55,-2.55,1.75),(.0,.10,.32),(.25,-2.20,1.62),(0,.15,.30)),
 (B[1],(.10,-3.20,1.62),(-.03,.55,.55),(-.15,-2.95,1.55),(-.03,.55,.53)),
 (B[2],(50.22,-.62,.52),(50.0,.22,.05),(50.08,-.50,.44),(50.0,.24,.04)),
 (B[3],(-.95,-2.9,1.75),(.05,1.3,.95),(-.55,-2.3,1.55),(.05,1.4,.85)),
 (B[4],(.25,-.6,1.70),(WX,HY,WZ-.05),(WX-.02,3.35,2.0),(WX,HY,WZ)),
 (B[5],(100.75,-1.75,1.62),(99.98,1.9,1.05),(100.45,-1.25,1.55),(99.98,1.9,1.05)),
 (B[6],(200.7,-4.0,-3.6),(200,0,-3.9),(200.4,-5.6,1.7),(200,0,1.25)),
 (B[7],(299.4,-5.9,1.9),(300,.4,1.45),(299.8,-5.2,1.75),(300,.4,1.45)),
 (B[8],(100.75,.45,.98),(100.35,2.2,.62),(99.18,.75,.72),(99.18,2.2,.52)),
 (B[9],(99.05,-.75,1.45),(99.42,1.6,1.12),(99.15,-.45,1.42),(99.46,1.6,1.14)),
 (B[10],(400.55,-1.45,1.22),(400,.05,.28),(400.38,-1.22,1.02),(400,.05,.24)),
 (B[11],(301.1,-3.1,-.05),(301.2,.2,-.30),(303.35,-2.9,.35),(303.5,.3,-.02)),
 (B[12],(.42,-.10,.34),(.02,1.25,.16),(.22,-.02,.26),(0,1.25,.15)),
 (B[13],(.45,-2.55,1.95),(0,.05,.12),(.15,-2.25,2.30),(0,-.05,.02)),
 (B[14],(499.75,-3.35,1.15),(500.02,.3,.72),(500.05,-2.95,1.05),(500.22,.3,.70)),
 (B[15],(600.0,-3.6,5.6),(600.0,-.10,0),(600+H0.x-.05,H0.y-1.45,1.75),(600+H0.x,H0.y+.02,.10)),
 (B[16],(700.75,-3.6,1.75),(699.9,2.4,1.35),(700.3,-3.1,1.65),(699.9,2.4,1.25)),
 (B[17],(801.7,-4.9,1.0),(801.75,.4,.45),(799.5,-5.9,1.5),(799.75,.4,1.25)),
 (B[18],(.50,2.30,.42),(.02,4.4,.38),(.32,.20,.36),(-.12,1.9,.30)),
 (B[19],(.30,.75,.36),(-.14,1.9,.18),(.45,-1.55,1.00),(.27,3.2,.86)),
]
S.cycles.transparent_max_bounces=48; shots(sh,END); cut_holds(CUT)
LP=lambda n,p,par=None:(lambda e:(setattr(e,"parent",par) if par else None,e)[1])(empty(n,p))
finish(END,{"RV":(LP("L0",(0,1.8,1.9)),(0,0,0)),"TC":(LP("L1",(99.10,2.0,.80)),(0,0,0)),"HM":(LP("L2",(600+H0.x,H0.y+.30,.40)),(0,0,0)),"PP":(LP("L3",(799.3,.6,2.5)),(0,0,0))},exposure=.0)
