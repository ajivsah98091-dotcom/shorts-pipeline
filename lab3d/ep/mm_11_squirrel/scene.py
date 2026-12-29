"""mythical_Minds 11: whose fingers are on the squirrel's back? x=0 the causeway (beach y<-4.8, sea y>0, top of the stones z=.50), x=100 a garden wall of today. She has NO stripes until 28.6 s."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from vanar3d import *
import lib3d,myth3d,nature3d,parts,squirrel3d,vanar3d
visible=lib3d.visible=myth3d.visible=nature3d.visible=parts.visible=squirrel3d.visible=vanar3d.visible=visible_j
END=36.25; q=random.Random(11); W=100.0; Z=.50; ONLY=os.environ.get("ONLY","")
c=[0,3.68,4.60,5.98,7.68,9.30,10.58,11.86,13.46,14.58,15.56,16.86,18.56,19.96,20.58,21.76,23.18,24.46,26.46,27.28,28.46,29.68,31.10,32.98]; c=[(fr(x)-1)/FPS for x in c]; CUTS_=c[1:]   # every cut exactly on a picture
HK,HK2,SE,MT,GI,WA,SA,SH,PI_,LA,HA,TE,GR,TH,FL,CA,RA,DA,CH,HE,ST,TO,PA,RU=c
TOD=[(HK,SE),(TO,PA),(RU,END+1)]; DAY=[(SE,FL)]; GOLD=[(FL,TO)]; DUSK=[(PA,RU)]; OLD=[(SE,TO),(PA,RU)]
ss=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
def kf(o,t,**k):
    for p,v in k.items(): setattr(o,p,v); o.keyframe_insert(p,frame=1+t*FPS)
def ar(name,loc,tgt,e,col,spans,sx=1.2,sy=1.2): return light("AREA",name,loc,tgt,e,col,spans,shape="RECTANGLE",size=sx,size_y=sy)
# ================= sea (one sheet, repeats every 4 s) and beach, from mm_01 =================
W4=PI/2; fade=lambda y:max(.06,min(1,(y+.6)/5))*max(.0,1-y/120)
def pw(x,y,t): return fade(y)*(.14*math.sin(.55*x+W4*t)+.10*math.sin(.8*y-.25*x+W4*t+1)+.05*math.sin(1.7*x+1.1*y+2*W4*t)+.028*math.sin(3.1*x-2.2*y+2*W4*t))
ocean("ocean",(.004,.095,.13))
def sheet(name,x0,x1,n,m,y0,y1,p=1.7):
    X=[x0+(x1-x0)*i/n for i in range(n+1)]; Y=[y0+(y1-y0)*(j/m)**p for j in range(m+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]
    xm=(x0+x1)/2; P=lambda t:[(xm+(x-xm)*(1+max(0,y-12)*.045),y,pw(x,y,t)) for y in Y for x in X]; me=bpy.data.meshes.new(name); me.from_pydata(P(0),[],f); o=link(bpy.data.objects.new(name,me),"ocean"); smooth(o); o.shape_key_add(name="b")
    for i in range(1,16):
        k=o.shape_key_add(name="w%d"%i); [setattr(d,"co",a) for d,a in zip(k.data,P(i*.25))]
        for v,t in((0,(i-1)*.25),(1,i*.25),(0,(i+1)*.25)): k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
        k.value=0; k.keyframe_insert("value",frame=1+4*FPS); k.keyframe_insert("value",frame=1)
    for fc in fcurves(o.data.shape_keys):
        for kp in fc.keyframe_points: kp.interpolation="LINEAR"
        fc.modifiers.new("CYCLES")
    return o
visible(sheet("SEA",-24,24,150,130,-1.4,1300,2.6),OLD)
rockmat("isle",(.20,.20,.10),(.2,.17,.13),(.075,.13,.035),.1,.6,.75); m_("grain",(1.0,.66,.26),.6,Emission_Color=(1,.55,.16,1),Emission_Strength=.25)
bump(m_("bsand",(.62,.40,.17),.95),60,.45,.006); m_("wsand",(.36,.23,.11),.22); bump(M["wsand"],40,.2,.004); m_("foam",(.93,.96,.97),.6,Emission_Color=(1,1,1,1),Emission_Strength=.15); bump(m_("gsand",(1.0,.50,.10),.7,Emission_Color=(1,.42,.06,1),Emission_Strength=.14),420,.7,.0016)
hb=lambda x,y,N: max(-1.6,-.105*y+.05*N.noise((x*.35,y*.35,3))+.018*N.noise((x*1.7,y*1.7,5))+.006*N.noise((x*7,y*7,8)))
bz=lambda x,y: hb(x,y,noise)
visible(terrain("BEACH",0,-7.5,60,17,330,hb,"bsand"),OLD); visible(terrain("WET",0,-.15,60,1.9,260,lambda x,y,N:hb(x,y,N)+.006-.02*max(0,abs(y+.15)-.75)/.2,"wsand"),OLD)
def foamline(x0,x1,seed,ph):
    n=int((x1-x0)*9); v=[];f=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n; y=.10*noise.noise((x*.8,seed,0))+.05*noise.noise((x*3,seed,1)); w=max(.002,.002+.034*noise.noise((x*1.6,seed,4))); v+=[(x,y-w,0),(x,y+w,0)]
        if i: f.append((2*i-2,2*i,2*i+1,2*i-1))
    o=mesh_("fo",v,f,"foam"); so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.012
    for i in range(17): t=i*.25; y=-.05+.32*math.sin(W4*t+ph); o.location=(0,y,-.105*y+.035); o.keyframe_insert("location",frame=1+t*FPS)
    for fc in fcurves(o): fc.modifiers.new("CYCLES")
    return o
[visible(foamline(-22,22,a,b),OLD) for a,b in((1.3,0),(7.7,2.2))]
for i in range(40):
    x=q.choice([q.uniform(-9,-2.1),q.uniform(2.1,9)]); y=q.uniform(-7,-.7)
    if math.hypot(x-3,y+3.1)<1.1 or math.hypot(x-2.75,y+.18)<.9: continue
    visible(ball("sh",(x,y,bz(x,y)+.01),q.uniform(.012,.035),q.choice(["cream","peb0","peb1"]),(1.3,1,.6),10),OLD)
visible(lanka("LK",0,185,1.0),OLD)
def palm(x,y,s,lean,spans,z=None,gm="foli2"):
    z=bz(x,y) if z is None else z; P=[(x+lean*s*(k/8)**1.7,y,z+5.2*s*k/8) for k in range(9)]; o=[curve("pt",P,.11*s,"bark")]; top=Vector(P[-1])
    for i in range(13):
        a=i*2.4; L_=2.5*s; v=[];f=[]; n=26
        for k in range(n):
            t=k/n; p=top+Vector((math.cos(a),math.sin(a),0))*L_*t+Vector((0,0,.8*s*math.sin(t*2.6)-1.6*s*t*t)); sd=Vector((-math.sin(a),math.cos(a),0)); fw=Vector((math.cos(a),math.sin(a),0))*.045*s
            for sg in(-1,1): b=len(v); w=.62*s*math.sin(PI*min(1,t+.12))**.7; e=p+sd*sg*w+Vector((math.cos(a),math.sin(a),-.55))*w*.5; v+=[tuple(p-fw),tuple(p+fw),tuple(e)]; f.append((b,b+1,b+2))
        o.append(mesh_("pl",v,f,gm))
    [visible(w,spans) for w in o]
palm(-4.6,-3.6,1.0,1.5,OLD); palm(-6.0,-2.2,1.2,1.1,OLD); palm(5.2,-3.0,1.1,-1.5,OLD); palm(7.4,-4.4,1.2,-1.0,OLD)
# ================= the causeway: stones that fit together, with cracks =================
rockmat("cst",(.46,.40,.33),(.20,.165,.135),None,3.4,.012); rockmat("cst2",(.40,.34,.275),(.17,.14,.12),None,4.2,.012); rockmat("cst3",(.52,.45,.36),(.25,.20,.16),None,3.0,.012); rockmat("sidr",(.36,.31,.26),(.13,.115,.10),None,2.2,.05); m_("deepd",(.012,.010,.010),1)
def clip(P,n,d):
    """keep the part of the polygon with n.x*p.x+n.y*p.y <= d"""
    o=[]
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)]; da=n[0]*a[0]+n[1]*a[1]-d; db=n[0]*b[0]+n[1]*b[1]-d
        if da<=0: o.append(a)
        if da*db<0: u=da/(da-db); o.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u))
    return o
def paveway(name,x0,x1,y0,y1,dx,dy,gap,seed,mats=("cst","cst2","cst3"),z=Z,deep=.30):
    r=random.Random(seed); nx=int(round((x1-x0)/dx)); ny=int(round((y1-y0)/dy)); G={}
    for j in range(-1,ny+1):
        for i in range(-1,nx+1): G[i,j]=(x0+(i+.5+(.5 if j%2 else 0)*.8+r.uniform(-.27,.27))*dx,y0+(j+.5+r.uniform(-.27,.27))*dy)
    v=[];f=[];mi=[]; CE=[]
    for j in range(ny):
        for i in range(nx):
            p=G[i,j]; P=[(p[0]-dx*1.6,p[1]-dy*1.6),(p[0]+dx*1.6,p[1]-dy*1.6),(p[0]+dx*1.6,p[1]+dy*1.6),(p[0]-dx*1.6,p[1]+dy*1.6)]
            for a in range(-2,3):
                for b in range(-2,3):
                    o=G.get((i+a,j+b))
                    if o is None or (a,b)==(0,0): continue
                    n=(o[0]-p[0],o[1]-p[1]); l=math.hypot(*n); n=(n[0]/l,n[1]/l); P=clip(P,n,n[0]*(p[0]+o[0])/2+n[1]*(p[1]+o[1])/2-gap*r.uniform(.42,.62))
            if len(P)<3: continue
            # rounder corners
            for _ in range(2): P=[x for k in range(len(P)) for x in((P[k][0]*.80+P[(k+1)%len(P)][0]*.20,P[k][1]*.80+P[(k+1)%len(P)][1]*.20),(P[k][0]*.20+P[(k+1)%len(P)][0]*.80,P[k][1]*.20+P[(k+1)%len(P)][1]*.80))]
            cx=sum(a for a,_ in P)/len(P); cy=sum(b for _,b in P)/len(P); h=r.uniform(-.014,.016); tx,ty=r.uniform(-.05,.05),r.uniform(-.05,.05); k0=len(v); n=len(P); m=r.randrange(len(mats)); S_=[(1.0,-deep),(1.0,-.045),(.985,-.020),(.955,-.007),(.90,-.001),(.70,.004),(.40,.007)]
            for s,dz in S_:
                for a,b in P: X=cx+(a-cx)*s; Y=cy+(b-cy)*s; v.append((X,Y,z+h+dz+tx*(X-cx)+ty*(Y-cy)+(.010*noise.noise(Vector((X*6,Y*6,seed))) if dz>-.03 else 0)))
            v.append((cx,cy,z+h+.008))
            for l in range(len(S_)-1): f+=[(k0+l*n+k,k0+l*n+(k+1)%n,k0+(l+1)*n+(k+1)%n,k0+(l+1)*n+k) for k in range(n)]; mi+=[m]*n
            t=k0+len(S_)*n; f+=[(k0+(len(S_)-1)*n+k,k0+(len(S_)-1)*n+(k+1)%n,t) for k in range(n)]; mi+=[m]*n; CE.append((cx,cy))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me)); [me.materials.append(M[m]) for m in mats]; [setattr(p,"material_index",k) for p,k in zip(me.polygons,mi)]; smooth(o); return o,CE
B1,CE=paveway("B1",-1.75,1.75,-5.2,15,.62,.56,.045,3); visible(B1,OLD)
B2,_=paveway("B2",-1.9,1.9,15.5,60,1.0,1.1,.10,5,deep=.6); visible(B2,[(RA,CH),(PA,RU)])
UB=box("ub",(0,5,Z-.42),(3.3,20.2,.30),"deepd",0); visible(UB,OLD); visible(box("ub2",(0,120,Z-.35),(3.6,125,.55),"cst2",.1),[(RA,CH),(PA,RU)])
# golden sand in every crack (from the moment Ram looks down)
fl=terrain("FILL",0,5,3.5,20.3,360,lambda x,y,N:Z-.034+.009*N.noise((x*9,y*9,1))+.006*N.noise((x*23,y*23,4)),"gsand"); visible(fl,[(RA,TO),(PA,RU)])
from mathutils.bvhtree import BVHTree
def bvh(objs):
    v=[];f=[]
    for o in objs: b=len(v); v+=[p.co.copy() for p in o.data.vertices]; f+=[tuple(b+i for i in p.vertices) for p in o.data.polygons]
    return BVHTree.FromPolygons(v,f)
_bb=bvh([B1]); gz=lambda x,y:max([h[0].z for h in(_bb.ray_cast(Vector((x+dx,y+dy,3)),Vector((0,0,-1))) for dx,dy in((0,0),(.025,.05),(-.025,.05),(.025,-.05),(-.025,-.05))) if h[0]] or [Z])+.001
RK=[rockmesh(s,"sidr",False) for s in range(31,39)]
for i in range(150):
    s=-1 if i%2 else 1; y=-4.0+i*.40 if i<100 else 36+(i-100)*.7; o=inst("sr",RK[i%8],(s*(1.95+q.uniform(-.12,.25)),y+q.uniform(-.2,.2),(Z-.32 if y>0 else max(Z-.38,bz(s*2,y)-.05))+q.uniform(-.10,.08)),q.uniform(0,6),1,q.uniform(-.3,.3)); k=q.uniform(.32,.55); o.scale=(k,k*1.1,k*.9); visible(o,OLD if y<15.3 else [(RA,CH),(PA,RU)])
for x,y,s in((-3.0,1.6,.8),(8.3,3.4,1.0),(-4.4,4.8,1.3),(9.5,9.5,1.4),(-6.5,1.0,1.1),(6.2,1.2,1.0),(3.0,-1.5,.38),(-3.1,-1.9,.42)): o=inst("br",RK[int(abs(x)*7)%8],(x,y,bz(x,min(y,1))+.1*s),x,s); visible(o,OLD)
# ================= today: a mossy garden wall in the morning =================
rockmat("wst",(.47,.42,.35),(.22,.19,.155),(.070,.125,.025),5.0,.012,.26); rockmat("wst2",(.41,.36,.30),(.18,.155,.13),(.060,.11,.022),6.0,.012,.20); m_("foliT",(.050,.115,.020),.6,Subsurface_Weight=.1); m_("foliU",(.115,.19,.032),.6,Subsurface_Weight=.1); m_("bokeh",(1,.85,.5),.5,Emission_Color=(1,.72,.32,1),Emission_Strength=2.2)
TW=[]
for k in range(4):   # the wall runs along y
    o,_=paveway("TW%d"%k,W-.25,W+.25,-1.3+k*1.15,-1.3+(k+1)*1.15-.01,.26,.29,.012,20+k,("wst","wst2"),1.0,.12); TW.append(o)
TW.append(box("wb",(W,1.0,.44),(.46,4.8,.92),"wst2",.02)); TW.append(box("wf",(W,1.0,.945),(.47,4.76,.09),"wst2",.004))
L_=[]
for j in range(4):
    y=-1.4+(.2 if j%2 else 0)
    while y<3.3: w=q.uniform(.30,.46); L_+=[(W+s*.235,y+w/2,.12+j*.235,.05,w-.012,.223,q.randrange(2)) for s in(-1,1)]; y+=w
TW.append(boxes("wl",L_,["wst","wst2"],.014)); [visible(o,TOD) for o in TW]
gr=[]
for _ in range(900):
    y=q.uniform(-1.2,3.2); s=q.choice((-1,1)); x=W+s*q.uniform(.19,.245)
    if noise.noise(Vector((x*3,y*2.2,0)))>-.05: gr.append((x,y,.985,q.uniform(.012,.040),q.uniform(0,6),q.uniform(0,6)))
bump(m_("gtod",(.075,.13,.028),.95),30,.8,.02); m_("bladeT",(.13,.24,.045),.6,Subsurface_Weight=.1)
visible(blades("TG",gr,"bladeT",w=.0022,sway=.10),TOD)
visible(terrain("TGR",W,8,40,34,120,lambda x,y,N:.18*N.noise((x*.3,y*.3,2))-.05,"gtod"),TOD)
def bush(x,y,z,r,m,seed,n=900):
    r_=random.Random(seed); v=[];f=[]
    for _ in range(n):
        d=Vector((r_.gauss(0,1),r_.gauss(0,1),r_.gauss(0,1))).normalized(); p=Vector((x,y,z))+Vector((d.x,d.y,d.z*.85))*r*r_.uniform(.72,1.05); a=Vector((r_.gauss(0,1),r_.gauss(0,1),r_.gauss(0,1))).normalized(); b=d.cross(a).normalized(); s=r*r_.uniform(.05,.10); k=len(v); v+=[tuple(p-b*s*.45),tuple(p+a*s),tuple(p+b*s*.45),tuple(p-a*s)]; f.append((k,k+1,k+2,k+3))
    return [mesh_("bu",v,f,m),ball("bc",(x,y,z),r*.80,m,(1,1,.85),14)]
for i in range(38):
    x=W+q.uniform(-8,8); y=q.uniform(5.5,13) if i<26 else -q.uniform(4.5,9); r=q.uniform(.8,1.9); [visible(o,TOD) for o in bush(x,y,r*.6,r,q.choice(["foliT","foliU"]),i)]
for x,y,s,sd in((W-3.6,9,1.0,1),(W+3.9,10.5,1.2,2),(W-6.0,13,1.3,3),(W+7.0,8,1.0,4)):
    o=[curve("tk",crom([(x,y,0),(x+.15*s,y,1.6*s),(x-.05*s,y+.1,3.2*s)]),.16*s,"bark")]; r_=random.Random(sd)
    for i in range(9): a=i*2.4; o+=bush(x+1.15*s*math.cos(a)*r_.uniform(.4,1),y+1.1*s*math.sin(a)*r_.uniform(.4,1),(3.3+r_.uniform(-.3,1.1))*s,r_.uniform(.7,1.0)*s,"foliT" if i%2 else "foliU",sd*20+i,520)
    [visible(w,TOD) for w in o]
[visible(o,TOD) for o in shikhara(W+1.3,17,0,1.6,7.2,"dstone")]
for i in range(26): o=ball("bk",(W+q.uniform(-3,3),q.uniform(4.6,8)*(1 if i<16 else -.8),q.uniform(.9,2.6)),q.uniform(.010,.022),"bokeh",seg=10); o.visible_shadow=False; o.visible_diffuse=False; visible(o,TOD)
for i in range(7): o=ball("fw",(W+q.choice((-1,1))*q.uniform(.17,.24),q.uniform(.05,2.6),1.012+.006*i),.010,"marig",(1,1,.55),10); visible(o,TOD)
# ================= the squirrel =================
Q=squirrel("SQ",1.0,1); R=Q["root"]
def at(t,x,y,z,rz=0,rx=0,ry=0): kf(R,t,location=(x,y,z),rotation_euler=(rx,ry,rz))
def base(t): relax(Q,t); kf(Q["body"],t,location=(0,0,0)); ears(Q,[(t,1)]); lids(Q,[(t,0)])
def V_(k,L): val(Q,k,L)
eps=1/FPS
def step_(k,L):   # value that jumps at a cut
    o=[]
    for t,v in L:
        if o: o.append((t-eps,o[-1][1]))
        o.append((t,v))
    val(Q,k,o)
DOWN=[.42,.34,.22,.10,-.02,-.16,-.26,-.30,-.24]   # tail hangs over an edge and lifts its tip
FLAT=[.05,.10,.08,.0,-.05,-.08,-.10,-.10,-.08]
def tailside(t0,t1,A,z,ax=.035,az=.05,sp=4.0):
    for f in range(fr(t0),fr(t1)+1,2):
        t=(f-1)/FPS
        for i in range(9): o=Q["t%d"%i]; o.rotation_euler=(A[i]+ax*math.sin(sp*t-i*.5),0,z[i]+az*math.sin(sp*.6*t-i*.5)); o.keyframe_insert("rotation_euler",frame=f)
SIDE=[.62,.42,.30,.18,.02,-.14,-.22,-.26,-.22]
# ---- 0.0 hook: from behind on the wall, three fingers of light lie down in the three stripes
_bw=bvh(TW[:4]); wz=lambda x,y:max([h[0].z for h in(_bw.ray_cast(Vector((x+dx,y+dy,3)),Vector((0,0,-1))) for dx,dy in((0,0),(.025,.05),(-.025,.05),(.025,-.05),(-.025,-.05))) if h[0]])+.001
HX,HY=W,.10; HZ=wz(HX,HY); TZ=wz(W,.55); at(HK,HX,HY,HZ); base(HK)
for t,a,h,b in((0,.50,.05,0),(1.0,.50,.02,.0),(1.9,.42,.12,0),(3.1,.42,.10,0),(3.62,.44,.10,-.10)): situp(Q,t,a,h,.9,b)
tailside(HK,HK2,[.30,.16,.05,-.05,-.12,-.10,-.06,0,.05],SIDE); ears(Q,[(0,1),(1.0,1),(1.25,.2),(1.6,.9),(2.6,.9),(3.6,1)])
# ---- 3.7 whose? she turns her head to us
at(HK2,HX,HY,HZ,.0); base(HK2); situp(Q,HK2,.44,.10,.9,.35); situp(Q,4.05,.46,.06,.9,1.25); situp(Q,SE-.05,.46,.10,.9,1.32); tailside(HK2,SE-.04,[.30,.16,.05,-.05,-.12,-.10,-.06,0,.05],SIDE); lids(Q,[(HK2,0),(4.18,0),(4.25,1),(4.36,0)]); ears(Q,[(HK2,1),(4.0,.6),(4.3,1.1)])
# ---- 4.6 the sea, the bridge, she sees it over her shoulder
SQ2=(.135,-3.42,gz(.135,-3.42)); at(SE,*SQ2,.25); base(SE); situp(Q,SE,.62,.05,1.1); situp(Q,5.2,.74,.10,1.1); situp(Q,MT-.05,.74,.14,1.1,.12); tailwave(Q,SE,MT-.04,[-.10,-.12,-.18,-.25,-.10,.20,.40,.40,.30],.05,.10,6); ears(Q,[(SE,.4),(4.9,1.1),(5.9,1.1)])
# ---- 7.7 between the giants: she comes up out of a crack
PX_,PY=.05,-1.62
cr=min(CE,key=lambda p:math.hypot(p[0]-PX_,p[1]-PY)); at(GI,cr[0]+.02,cr[1]-.30,Z-.16); base(GI); kf(R,GI+.10,location=(cr[0]+.02,cr[1]-.30,Z-.16)); kf(R,8.02,location=(cr[0]+.01,cr[1]-.29,Z-.045)); kf(R,8.32,location=(cr[0]+.01,cr[1]-.29,Z-.045)); cz=gz(cr[0],cr[1]-.18); kf(R,8.56,location=(cr[0],cr[1]-.18,cz)); kf(R,WA-.05,location=(cr[0],cr[1]-.18,cz))
[kf(R,t,rotation_euler=(rx,0,PI-.35)) for t,rx in((GI,.9),(8.32,.7),(8.56,.0),(WA-.05,0))]; sr(Q,"head",[(GI,(-.5,0,0)),(8.02,(-.45,0,.5)),(8.2,(-.45,0,-.5)),(8.36,(-.3,0,0)),(8.6,(.05,0,.1)),(8.95,(.30,0,.0)),(WA-.05,(.34,0,-.12))]); tailwave(Q,GI,WA-.04,az=.12,sp=8); lids(Q,[(GI,0),(8.72,0),(8.78,1),(8.88,0)]); ears(Q,[(GI,-.6),(8.3,-.3),(8.7,1.1),(9.2,1)])
# ---- 9.3 into the water
wx,wy=2.80,.78; WZ=.004; WB=-.040
at(WA,wx-.34,wy-.18,.16); base(WA)
cz=gz(cr[0],cr[1]-.18)
for f in range(fr(WA),fr(9.78)+1): t=(f-1)/FPS; u=(t-WA)/.48; x=wx-.34+.34*u; y=wy-.18+.18*u; R.location=(x,y,.16*(1-u)+WB*u+.10*4*u*(1-u)); R.rotation_euler=(.75*math.cos(PI*u),0,-PI/2+.62); [R.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
for k,a,b in(("fl1",1.2,.8),("fr1",1.3,.9),("fl2",-.5,-.2),("fr2",-.5,-.2),("hl1",-1.0,.3),("hr1",-1.1,.3),("hl2",.4,0),("hr2",.4,0)): sr(Q,k,[(WA,(a,0,0)),(9.70,(b,0,0)),(9.92,(0,0,0))])
kf(R,9.86,location=(wx,wy,WB-.025),rotation_euler=(-.1,0,-PI/2+.62)); kf(R,10.10,location=(wx,wy,WB+.008),rotation_euler=(0,0,-PI/2+.62)); kf(R,SA-.05,location=(wx,wy,WB+.008)); tailwave(Q,WA,10.04,[.0]*9,.08,.05,9); shake(Q,10.08,SA-.05,.42)
# ---- 10.6 rolls in the sand
rx_,ry_=3.0,-3.1; rz_=bz(rx_,ry_)
base(SA); 
for f in range(fr(SA),fr(SH-.05)+1):
    t=(f-1)/FPS; u=ss((t-SA+.10)/1.40); a=2*PI*1.25*u-.4; x=rx_-.085+.17*u; z=rz_+.046-.046*math.cos(a)+.004; R.location=(x-.046*math.sin(-a)*-1,ry_,z); R.rotation_euler=(0,a,.30); [R.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
    for k,o in(("fl",0),("fr",1),("hl",2),("hr",3)): Q[k+"1"].rotation_euler=(.9*math.sin(t*22+o*1.7),0,0); Q[k+"1"].keyframe_insert("rotation_euler",frame=f)
tailwave(Q,SA,SH-.04,[.05,.20,.35,.45,.5,.5,.4,.3,.2],.10,.12,14); lids(Q,[(SA,.55),(SH-.05,.55)])
# ---- 11.9 runs onto the bridge and shakes it all off
sx,sy=cr[0],cr[1]-.18+.56
sy=-1.05; base(SH); gallop(Q,SH,12.42,[(sx-.30,sy-.26,gz(sx-.30,sy-.26)),(sx-.14,sy-.09,gz(sx-.14,sy-.09)),(sx,sy,gz(sx,sy))],.26,.045,0,"step_stone",.35,True); kf(R,12.46,rotation_euler=(0,0,-.95)); kf(R,PI_-.05,rotation_euler=(0,0,-.95)); shake(Q,12.50,PI_-.05,.46,8)
# ---- 13.5 a pinch of sand falls into the dark crack; only paws and nose are seen
at(PI_,-.020,-1.045,Z+.012,.0); base(PI_); sr(Q,"head",[(PI_,(-.55,0,0)),(14.0,(-.72,0,.06)),(LA-.05,(-.66,0,-.05))]); tailwave(Q,PI_,LA-.04); ears(Q,[(PI_,1),(14.2,.6)])
# ---- 16.9 looks up at them, ears down
G0=gz(.02,-1.02); at(TE,.02,-1.02,G0,0); base(TE); situp(Q,TE,.30,.55,.9); situp(Q,17.5,.34,.62,.9,.10); situp(Q,18.0,.22,.50,.7,-.06); situp(Q,GR-.05,.14,.10,.6,0); ears(Q,[(TE,.8),(17.4,.2),(17.9,-1),(18.5,-1)]); lids(Q,[(TE,0),(17.55,0),(17.61,1),(17.72,.05),(18.0,.25),(18.5,.35)]); tailwave(Q,TE,GR-.04,[-.2,-.15,-.05,.05,.12,.15,.15,.1,.05],.02,.04,3)
# ---- 18.6 a hand from above
at(GR,.02,-1.02,G0,0); base(GR); ears(Q,[(GR,-1),(19.05,-1),(19.3,.3)]); lids(Q,[(GR,.3),(18.85,0)]); sr(Q,"head",[(GR,(0,0,0)),(18.85,(.45,0,.1)),(19.1,(.2,0,0)),(19.4,(-.55,0,.25)),(TH-.05,(-.75,0,.35))])
kf(R,19.16,location=(.02,-1.02,G0)); kf(R,TH-.05,location=(.03,-1.02,Z+.50)); sr(Q,"body",[(GR,(0,0,0)),(19.16,(0,0,0)),(19.5,(.55,0,0)),(TH-.05,(.72,.0,.12))]); tailwave(Q,GR,19.2); tailwave(Q,19.25,TH-.04,[.75,.35,.20,.05,-.05,-.1,-.1,-.1,-.1],.05,.10,12)
for f in range(fr(19.2),fr(TH-.05)+1):
    t=(f-1)/FPS; a=min(1,(t-19.2)*4)
    for i,k in enumerate(("fl","fr","hl","hr")): Q[k+"1"].rotation_euler=(a*(-.5+.7*math.sin(t*26+i*1.6)),0,0); Q[k+"2"].rotation_euler=(a*.4*math.sin(t*26+i*1.6+1),0,0); [Q[k+j].keyframe_insert("rotation_euler",frame=f) for j in "12"]
# ---- 20.0 thrown
base(TH); TV=(.0,1.2); 
def flight(t0,t1,p0,v,g,sp,rx0=0,ry0=0,rz0=0):
    for f in range(fr(t0),fr(t1)+1): t=(f-1)/FPS-t0; R.location=(p0[0]+v[0]*t,p0[1]+v[1]*t,p0[2]+v[2]*t-.5*g*t*t); R.rotation_euler=(rx0+sp[0]*t,ry0+sp[1]*t,rz0+sp[2]*t); [R.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
SPREAD=[("fl1",1.5,.6),("fr1",1.3,-.6),("hl1",-1.1,.5),("hr1",-1.2,-.5),("fl2",-.3,0),("fr2",-.4,0),("hl2",.4,0),("hr2",.4,0)]
for k,a,b in SPREAD: sr(Q,k,[(TH,(a,0,b)),(FL-.05,(a*.8,0,b))])
ears(Q,[(TH,-.8)]); tailwave(Q,TH,FL-.04,[.05]*9,.12,.12,14)
# ---- 20.6 slow motion above the sea
base(FL); FX,FY,FZ=4.4,5.2,1.55
for f in range(fr(FL),fr(CA-.05)+1):
    t=(f-1)/FPS; u=(t-FL)/(CA-FL); R.location=(FX-.95+.95*u,FY-.25+.25*u,FZ+.52+.36*u-1.02*u*u); R.rotation_euler=(.5-1.0*u+.25*math.sin(5*u),1.5*u-.5,-1.15-.9*u); [R.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
    for i,(k,a,b) in enumerate(SPREAD[:4]): Q[k].rotation_euler=(a*.9+.35*math.sin(t*9+i*1.8),0,b); Q[k].keyframe_insert("rotation_euler",frame=f)
tailwave(Q,FL,CA-.04,[.02]*9,.16,.16,8); ears(Q,[(FL,-1),(21.7,-.6)]); lids(Q,[(FL,0),(21.2,0),(21.55,1)])
# ---- 21.8 the palm
PAL=(FX,FY,1.30)   # middle of the palm
base(CA); PZ=.013
kf(R,CA,location=(FX,FY-.010,PAL[2]+.23),rotation_euler=(.10,.10,-.06)); kf(R,21.98,location=(FX,FY-.010,PAL[2]+PZ),rotation_euler=(0,0,0)); kf(R,22.16,location=(FX,FY-.010,PAL[2]+PZ-.045)); kf(R,22.44,location=(FX,FY-.010,PAL[2]+PZ+.004)); kf(R,22.7,location=(FX,FY-.010,PAL[2]+PZ)); kf(R,RA-.05,location=(FX,FY-.010,PAL[2]+PZ))
for k,a,b in SPREAD: sr(Q,k,[(CA,(a*.6,0,b*.6)),(22.0,(a*.25,0,b*.4)),(22.2,(0,0,b*.2)),(RA-.05,(0,0,b*.1))])
sr(Q,"head",[(CA,(-.2,0,0)),(22.05,(-.45,0,0)),(22.35,(-.35,0,0)),(22.65,(.05,0,.55)),(22.95,(.30,0,.30)),(RA-.05,(.34,0,.25))]); lids(Q,[(CA,1),(22.36,1),(22.50,.55),(22.62,.0),(22.98,0),(23.04,1),(23.13,0)]); ears(Q,[(CA,-1),(22.3,-.8),(22.7,1)]); tailwave(Q,CA,RA-.04,[-.15,-.2,-.25,-.2,-.05,.2,.35,.3,.2],.05,.08,5)
# ---- 23.2 Ram, from behind; she sits on his left hand
RP=(.25,3.6,Z); HP=(RP[0]-.62,RP[1]+.50,RP[2]+1.36)
at(RA,HP[0],HP[1],HP[2]+.034,-.5); base(RA); situp(Q,RA,.5,.45,1.1,-.5); situp(Q,DA-.05,.62,.55,1.1,-.6); tailwave(Q,RA,DA-.04,sp=4)
# ---- 27.3 two hands
for t0,t1 in((HE,ST-.05),(ST,TO-.05)): pass
at(HE,FX,FY-.010,PAL[2]+PZ); base(HE); sr(Q,"head",[(HE,(.42,0,.35)),(27.9,(.30,0,.10)),(ST-.05,(.02,0,.05))]); tailwave(Q,HE,ST-.04,[-.05,-.08,-.12,-.12,-.05,.12,.25,.25,.2],.03,.06,4); ears(Q,[(HE,1),(28.0,.8),(28.4,.1)]); lids(Q,[(HE,0),(27.7,0),(27.76,1),(27.86,0),(28.4,.1)])
at(ST,FX,FY-.010,PAL[2]+PZ); base(ST); sr(Q,"head",[(ST,(.02,0,.05)),(28.9,(.12,0,.12)),(29.3,(.22,0,.20)),(TO-.05,(.24,0,.22))]); lids(Q,[(ST,.15),(28.75,.55),(29.05,1),(TO-.05,1)]); ears(Q,[(ST,.1),(28.8,-.7),(29.4,-.5)]); sr(Q,"body",[(ST,(0,0,0)),(28.7,(-.05,0,0)),(29.2,(.035,0,0)),(TO-.05,(.02,0,0))]); tailwave(Q,ST,TO-.04,[.10,.04,.0,-.05,-.08,-.05,.05,.12,.15],.03,.08,4)
# ---- 29.7 today: the same back, the same place
at(TO,W,.55,TZ,0); base(TO); sr(Q,"head",[(TO,(.24,0,.22)),(30.2,(.05,0,.10)),(30.5,(.10,0,-.55)),(PA-.05,(.12,0,-.60))]); lids(Q,[(TO,1),(29.95,1),(30.12,0),(30.7,0),(30.76,1),(30.86,0)]); ears(Q,[(TO,-.5),(30.1,1),(30.6,.7),(30.8,1.1)]); tailwave(Q,TO,PA-.04,[.10,.04,.0,-.05,-.08,-.05,.05,.12,.15],.04,.10,5)
# ---- 31.1 far away on the finished bridge, she stands on the last stone in front
at(PA,.27,-3.25,gz(.27,-3.25),.12); base(PA); situp(Q,PA,.5,.1,1.0); situp(Q,RU-.05,.62,.12,1.0,-.10); tailwave(Q,PA,RU-.04,[-.10,-.12,-.18,-.25,-.10,.20,.40,.40,.30],.05,.10,4)
# ---- 33.0 runs along the wall, stops where the film began: last picture = first picture
base(RU); gallop(Q,RU,34.45,[(HX+.03,-.95,wz(HX+.03,-.95)),(HX-.03,-.45,wz(HX-.03,-.45)),(HX,HY,HZ)],.30,.040,0,"step_stone",.30,True); kf(R,34.55,location=(HX,HY,HZ),rotation_euler=(0,0,0)); situp(Q,34.55,.0,0,.0); situp(Q,34.95,.50,.05,.9); situp(Q,END+.1,.50,.05,.9); ears(Q,[(RU,-.4),(34.4,-.2),(34.8,1),(END,1)])
for f in range(fr(RU),fr(34.5)):   # a low, calm tail, so that the stripes stay in sight
    t=(f-1)/FPS; e=min(1,(34.5-t)*3)
    for i in range(9): o=Q["t%d"%i]; o.rotation_euler=(TAILREST[i]*.3+.07*e*math.sin(2*PI*t/.30-i*.5),0,.05*e*math.sin(2*PI*t/.60-i*.45)); o.keyframe_insert("rotation_euler",frame=f)
for f in range(fr(34.5),fr(END)+2,2):
    t=(f-1)/FPS; u=ss((t-34.5)/.8); T0=[.30,.16,.05,-.05,-.12,-.10,-.06,0,.05]; tt=t-END
    for i in range(9): o=Q["t%d"%i]; o.rotation_euler=(TAILREST[i]*.3*(1-u)+u*(T0[i]+.035*math.sin(4.0*tt-i*.5)),0,u*(SIDE[i]+.05*math.sin(2.4*tt-i*.5))); o.keyframe_insert("rotation_euler",frame=f)
# stripes, glow, water, sand
V_("W",[(0,-.12),(SE-eps,-.12),(SE,.09),(28.62,.066),(29.42,-.088),(TO-eps,-.10),(TO,-.12),(PA-eps,-.12),(PA,-.12),(END,-.12)])
V_("GL",[(0,0),(.55,0),(1.15,1.5),(2.6,1.7),(3.4,.30),(HK2-eps,.30),(HK2,.35),(4.2,.10),(SE-eps,.1),(SE,0),(ST,0),(28.6,1.6),(29.4,2.2),(TO-eps,1.3),(TO,.55),(30.3,0),(34.5,0),(35.15,1.15),(35.7,.5),(END-.04,0)])
V_("WET",[(0,0),(WA,0),(9.74,0),(9.80,1),(SA,1),(11.4,.75),(SH-eps,.7),(SH,.25),(13.3,.1),(PI_,0)])
V_("SAND",[(0,0),(SA,0),(10.75,.25),(11.5,1),(12.5,1),(13.3,.35),(PI_,.35),(GR,.30),(CA,.15),(RA,0)])
SQK=[o for o in kids(R) if o.type!="EMPTY"]
g1=grains(Q,520,2); visible(g1,[(10.95,13.0)]); g2=grains(Q,130,5); visible(g2,[(10.8,RA)])
# ================= hands =================
def ghostmat():
    m=bpy.data.materials.new("ghost"); m.use_nodes=True; N,L=nodes(m); N.remove(N["Principled BSDF"]); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); t=N.new("ShaderNodeBsdfTransparent"); e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=(1,.66,.26,1); lw=N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.42; p=N.new("ShaderNodeMath"); p.operation="POWER"; p.inputs[1].default_value=1.7; L(lw.outputs["Facing"],p.inputs[0]); v=N.new("ShaderNodeValue"); v.name="A"; mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; L(p.outputs[0],mu.inputs[0]); L(v.outputs[0],mu.inputs[1]); ad=N.new("ShaderNodeMath"); ad.operation="ADD"; L(mu.outputs[0],ad.inputs[0]); a2=N.new("ShaderNodeMath"); a2.operation="MULTIPLY"; a2.inputs[1].default_value=.42; L(v.outputs[0],a2.inputs[0]); L(a2.outputs[0],ad.inputs[1]); tcg=N.new("ShaderNodeTexCoord"); tcg.name="TC"; ln=N.new("ShaderNodeVectorMath"); ln.operation="LENGTH"; L(tcg.outputs["Object"],ln.inputs[0]); mrg=N.new("ShaderNodeMapRange"); mrg.interpolation_type="SMOOTHSTEP"; mrg.inputs["From Min"].default_value=.030; mrg.inputs["From Max"].default_value=.105; mrg.inputs["To Min"].default_value=1; mrg.inputs["To Max"].default_value=0; L(ln.outputs["Value"],mrg.inputs["Value"]); fd=N.new("ShaderNodeMath"); fd.operation="MULTIPLY"; fd.use_clamp=True; L(ad.outputs[0],fd.inputs[0]); L(mrg.outputs[0],fd.inputs[1]); mx=N.new("ShaderNodeMixShader"); L(fd.outputs[0],mx.inputs[0]); L(t.outputs[0],mx.inputs[1]); L(e.outputs[0],mx.inputs[2]); e.inputs[1].default_value=1.5; L(mx.outputs[0],out.inputs[0]); M["ghost"]=m; return m
ghostmat()
def tips(h): bpy.context.view_layer.update(); return [h["f%d"%i][2].matrix_world@Vector((0,h["f%d"%i][2].children[0].location.y if 0 else .017,-.010)) for i in(1,2,3)]
def stroke(h,t0,t1,p0,p1,rot,extra=()):
    """the three middle fingertips go from p0 to p1; extra = [(t, offset)] before and after"""
    r=h["root"]; S.frame_set(fr(t0)); r.location=(0,0,0); r.rotation_euler=rot; T=tips(h); o=sum(T,Vector())/3
    for t,p in[(t0,p0),(t1,p1)]: kf(r,t,location=Vector(p)-o,rotation_euler=rot)
    for t,d in extra: kf(r,t,location=Vector(p0 if t<t0 else p1)-o+Vector(d),rotation_euler=rot)
GH=empty("GH"); GHm=[sculpt("gf",[tb([(k*SX,.004-.006*abs(k),0),(k*SX,-.022,.004),(k*SX*1.02,-.048,.013),(k*SX*1.06,-.085,.034),(k*SX*1.1,-.13,.066)],[.0062,.0074,.0078,.0084,.0088],None,8,20),el((k*SX,.004-.006*abs(k),0),.0062)],"ghost",.0013,4) for k in(-1,0,1)]; parent(GHm,GH); GHe=empty("GHT"); GHe.parent=GH
for o in GHm: o.visible_shadow=False; visible(o,[(.12,HK2)])
def backpt(y,a,pz): # point on the back of the sitting squirrel (own space y along the back) -> world
    p=Vector((0,-.046,.020)); R_=Euler((a,0,0)).to_matrix(); return Vector((HX,HY,HZ))+(p-R_@p)+R_@Vector((0,y,pz))
for t,y,a,dz in((.12,.060,.50,.075),(.62,.040,.50,.0),(1.15,.040,.49,.0),(2.75,-.055,.42,.0),(3.35,-.085,.42,.035)): kf(GH,t,location=backpt(y,a,.0905+dz),rotation_euler=(a-.02,0,0))
nt=M["ghost"].node_tree; nt.nodes["TC"].object=GHe
for t,v in((.12,0),(.50,1),(2.75,1),(3.35,0)): nt.nodes["A"].outputs[0].default_value=v; nt.nodes["A"].outputs[0].keyframe_insert("default_value",frame=1+t*FPS)
# Ram's hands, near
HL=hand("HL","skinB",1.16,True,True); showhand(HL,[(20.95,RA),(HE,TO)]); bend(HL,[(20.9,.20),(21.96,.10),(22.2,.26),(22.6,.20),(CA+.0,.10)] and [(20.9,.16),(CA,.10),(22.0,.10),(22.22,.24),(22.6,.18),(TO,.18)],.7)
hl=HL["root"]; pr=(.0,0,.0); off=Vector((0,.030,0))
def palmat(t,x,y,z): kf(hl,t,location=(x,y-.035,z-.020),rotation_euler=(.03,0,0))
for t,x,y,z in((20.95,FX+.34,FY-.02,PAL[2]-.62),(21.55,FX+.05,FY,PAL[2]-.12),(CA-.05,FX,FY,PAL[2]-.02),(CA,FX,FY,PAL[2]),(21.98,FX,FY,PAL[2]),(22.16,FX,FY,PAL[2]-.045),(22.44,FX,FY,PAL[2]+.004),(22.7,FX,FY,PAL[2]),(RA-.05,FX,FY,PAL[2]),(HE,FX,FY,PAL[2]),(TO-.05,FX,FY,PAL[2])): palmat(t,x,y,z)
HR=hand("HR","skinB",1.08,False,True); showhand(HR,[(HE,TO)]); bend(HR,[(HE,.62),(TO,.62)],1.5,(.30,.26,.30,1.35))
SB=(FX,FY-.010,PAL[2]+PZ); top=lambda y,z=.0885:(SB[0],SB[1]+y,SB[2]+z)
stroke(HR,28.60,29.45,top(.050,.0925),top(-.082,.082),(.16,PI,0),[(HE,(.02,-.10,.30)),(28.0,(.0,-.04,.14)),(ST-.05,(0,.0,.020)),(ST,(0,0,.018)),(TO-.05,(0,-.07,.05))])
# a vanara takes her
VH=hand("VH","vf1",1.18,False,False); [bpy.data.objects.remove(o) for o in list(kids(VH["root"])) if o.name.startswith("arm")]
furmat_("vhm"); fa=sculpt("vfa",[tb([(0,-.055,-.002),(0,-.10,0),(0,-.17,0),(0,-.32,0),(0,-.52,.01),(0,-.80,.02)],[.024,.031,.038,.052,.062,.075]),el((.0,.006,-.012),.031,(1.05,1.35,.50))],"vhm",.007,10); lc_=lambda p,u:tuple(a+(b-a)*u for a,b in zip((.145,.077,.043),(.300,.165,.092))); paint(fa,lc_); fur(fa,7000,.030,lc_,lambda p:(0,1,-.1),"vhm",r=.0010,lift=.32,seed=4,jit=.28); fa.parent=VH["root"]; VH["all"]=[o for o in kids(VH["root"]) if o.type!="EMPTY"]; showhand(VH,[(GR,TH)])
bend(VH,[(GR,.18),(19.0,.22),(19.18,.86),(TH,.92)],1.35); vh=VH["root"]
for t,x,y,z in((GR,.10,-1.16,Z+.62),(19.02,.030,-1.050,Z+.205),(19.18,.026,-1.036,Z+.172),(TH-.05,.036,-1.066,Z+.660)): kf(vh,t,location=(x,y,z),rotation_euler=(-PI*.62,.0,.10))
# she hangs by the skin of her neck: the scruff stays between his fingers
OF=None
for f in range(fr(19.18),fr(TH-.05)+1):
    S.frame_set(f); bpy.context.view_layer.update(); a=(VH["f1"][2].matrix_world.translation+VH["f2"][2].matrix_world.translation+VH["f0"][2].matrix_world.translation)/3; b=Q["body"].matrix_world@Vector((0,.030,.066))
    if OF is None: OF=a-b
    k_=max(0,1-(f-fr(19.18))/5); R.location=R.location+(a-b-OF*k_); R.keyframe_insert("location",frame=f)
# ================= vanaras =================
VA=[vanara2("VA%d"%i,i,1.0,.84+.03*(i==0)) for i in range(3)]; VC=[vanara2("VC%d"%i,(0,2,0,2,0)[i],.55 if i<2 else .42,.84) for i in range(5)]
def leg0(g,t): [kf(g["leg"+k],t,rotation_euler=(0,0,0)) for k in "LR"]
rockmat("hill",(.42,.33,.24),(.22,.16,.11),(.12,.27,.05),2.6,.05,.62)
def hill(name,s,seed):
    """a small mountain with trees on it"""
    e=empty(name); r_=random.Random(seed); o=terrain(name+"t",0,0,2.2,2.2,60,lambda x,y,N:max(-.42,(1-min(1,math.hypot(x,y)/1.0)**1.5)*(.95+.55*N.noise((x*1.6+seed,y*1.6,2)))*1.15-.05+.16*N.noise((x*4,y*4,seed))*(1-min(1,math.hypot(x,y))))-.10*0,"hill"); b=ball(name+"u",(0,0,-.10),1.0,"hill",(1.02,1.02,.42),28); L=[o,b]
    for i in range(11):
        a=i*2.4; d=.18+.62*r_.random(); x,y=d*math.cos(a),d*math.sin(a); z=max(0,(1-d**1.5)*1.02); L+=[cyl("tk",(x,y,z+.08),.018,.24,"bark",n=8,bev=0)]+[ball("tc",(x,y,z+.27+.07*k),.105-.022*k,"foliT" if i%2 else "foliU",(1,1,.95),12) for k in range(3)]
    for p in list(o.data.vertices):
        if math.hypot(p.co.x,p.co.y)>1.03: p.co.z=-.12; k=1.0/math.hypot(p.co.x,p.co.y); p.co.x*=k; p.co.y*=k
    parent(L,e); e.scale=(s,)*3; return e
def carry(g,o,z=2.18,w=.30): armsv(g,[(t,(-w,.06,1.93),(w,.06,1.93)) for t in(0,)]); o.parent=g["root"]; o.location=(0,.06,z)
# 4.6 behind her: they work
for g in VC:   # thin fur far away: lighter skin below it
    for o in kids(g["root"]):
        if o.type=="MESH" and "col" in o.data.attributes:
            a=o.data.attributes["col"]; b=np.empty(len(a.data)*4,dtype=np.float32); a.data.foreach_get("color",b); b=b.reshape(-1,4); b[:,:3]*=1.75; a.data.foreach_set("color",b.ravel())
CR=[(VC[0],(-.75,1.2),(-.70,2.9),.0),(VC[1],(.72,3.4),(.70,5.1),1.4),(VC[2],(-.55,6.4),(-.5,8.1),2.2),(VC[3],(.85,7.9),(.8,6.4),.6),(VC[4],(-.1,10.4),(-.1,11.2),1.0)]
for i,(g,a,b,ph) in enumerate(CR):
    strut(g,SE,MT-.04,a,b,Z,1.05,ph); visible(g["root"],[(SE,MT),(CH,HE)] if i<2 else [(SE,MT)])
    if i!=3: h=hill("HC%d"%i,(.50,.42,.55,0,.46)[i],i+3); carry(g,h,2.13); visible(h,[(SE,MT)])
for i in range(7): o=inst("lo",RK[i],(-1.1+.36*i,12.6+.4*(i%3),Z+.12),i,.30); visible(o,[(SE,MT)])
# 6.0 a mountain comes over the camera
strut(VA[0],MT,GI-.04,(.10,2.9),(.02,.75),Z,1.15,.4,"thud",1.0,None,.05,.05,.55); h0=hill("H0",.76,8); carry(VA[0],h0,2.29); visible(h0,[(MT,GI)]); face(VA[0],[(MT,.25,.45,-.8),(7.0,.35,.6,-1),(GI-.05,.3,.5,-.8)]); strut(VA[1],MT,GI-.04,(-1.15,6.2),(-1.05,4.3),Z,1.1,1.5); h1=hill("H1",.62,5); carry(VA[1],h1,2.20); visible(h1,[(MT,GI)]); strut(VA[2],MT,GI-.04,(1.15,8.0),(1.10,6.2),Z,1.1,2.6); h2=hill("H2",.60,4); carry(VA[2],h2,2.20); visible(h2,[(MT,GI)])
# 7.7 feet go past her
strut(VA[1],GI,WA-.04,(-.42,-.35),(-.30,-2.55),Z,1.05,2.2,"thud",1.0,None,.05,.04,.5); strut(VA[2],GI,WA-.04,(.55,-2.9),(.42,-.7),Z,1.05,.3,"thud",.8,None,.05,.04,.6)
# 14.6 they laugh, seen from her place
CAMV=(.02,-1.02)
for i,(x,y,rz,lean) in enumerate(((.0,.16,PI,-.24),(-.56,-.02,PI+.42,-.27),(.58,.0,PI-.42,-.27))):
    g=VA[i]; putv(g,LA,x,y,Z,rz,lean); leg0(g,LA); armsv(g,[(LA,(-.26,.16,1.05) if i!=1 else (-.24,.30,1.16),(.26,.16,1.05) if i!=2 else (.20,.34,1.20)),(HA-.05,(-.25,.17,1.03),(.25,.20,1.05))]); laugh(g,LA,HA-.05,i,1.0,(-.34,0,0)); gaze(g,[(LA,0,-.30),(HA-.05,0,-.28)])
# 15.6 "out of the way, little one"
g=VA[1]; putv(g,HA,.05,-.12,Z,PI+.10,-.30); kf(g["root"],HA,location=(.05,-.10,Z),rotation_euler=(-.24,0,PI+.10)); kf(g["root"],15.95,location=(.05,-.16,Z-.06),rotation_euler=(-.42,0,PI+.10)); kf(g["root"],TE-.05,location=(.05,-.16,Z-.05),rotation_euler=(-.40,0,PI+.10)); leg0(g,HA); keys(g["torso"],"location",[(HA,(0,0,0))])
keys(g["head"],"rotation_euler",[(HA,(-.05,0,0)),(15.85,(-.20,.10,.05)),(16.25,(-.12,-.08,-.05)),(TE-.05,(-.16,.10,.06))]); face(g,[(HA,.1,.25,-.5),(15.66,.65,.25,-.8),(15.86,.12,.25,-.9),(15.94,.85,.25,-1),(16.06,.15,.3,-1),(16.18,.95,.25,-1),(16.32,.35,.3,-1),(16.48,.9,.22,-1),(16.66,.15,.35,-1),(TE-.05,.05,.4,-1)]); gaze(g,[(HA,0,-.45)])
armsv(g,[(HA,(-.25,.18,1.0),(.30,.38,1.20)),(15.85,(-.25,.18,1.0),(.16,.55,1.12)),(16.1,(-.25,.18,1.0),(.40,.50,1.18)),(16.35,(-.25,.18,1.0),(.18,.55,1.12)),(16.6,(-.25,.18,1.0),(.40,.48,1.16)),(TE-.05,(-.25,.18,1.0),(.34,.42,1.12))])
for i,x,y,rz in((0,.92,.42,PI-.55),(2,-.86,.45,PI+.5)): g=VA[i]; putv(g,HA,x,y,Z,rz,-.10); laugh(g,HA,TE-.05,i,.9,(.0,0,0),4.2); armsv(g,[(HA,(-.20,.22,1.02),(.20,.22,1.02))])
# 16.9 over the shoulder of the one who asks: he fills the edge of the picture
g=VA[1]; putv(g,TE,.40,.06,Z,PI-.35,-.12); leg0(g,TE); keys(g["head"],"rotation_euler",[(TE,(-.35,0,.1)),(17.6,(-.30,.08,.1)),(GR-.05,(-.38,-.05,.1))]); armsv(g,[(TE,(-.27,.10,.95),(.27,.10,.95))]); g=VA[0]; putv(g,TE,-.62,.12,Z,PI+.5,-.1); armsv(g,[(TE,(-.27,.10,.95),(.27,.10,.95))])
# 20.0 the throw: his whole body
g=VA[1]; putv(g,TH,-.55,1.1,Z,-PI/2+.35); kf(g["root"],TH,rotation_euler=(.18,0,-PI/2+.35)); kf(g["root"],20.22,rotation_euler=(-.22,0,-PI/2+.30)); kf(g["root"],FL-.05,rotation_euler=(-.26,0,-PI/2+.30)); leg0(g,TH); kf(g["legR"],TH,rotation_euler=(-.25,0,0)); kf(g["legL"],TH,rotation_euler=(.30,0,0)); face(g,[(TH,.6,.2,-1),(20.2,1,.4,-1),(FL-.05,.9,.4,-.8)]); keys(g["head"],"rotation_euler",[(TH,(.1,0,-.2)),(20.2,(.12,0,0))]); keys(g["torso"],"location",[(TH,(0,0,0))])
armsv(g,[(TH,(-.34,.30,1.30),(.42,-.40,1.75)),(20.10,(-.36,.10,1.15),(.36,.10,2.05)),(20.24,(-.36,-.10,1.05),(.20,.55,1.80)),(20.44,(-.34,-.10,1.0),(.05,.55,1.25)),(FL-.05,(-.34,-.1,1.0),(.05,.52,1.2))])
S.frame_set(fr(20.17)); bpy.context.view_layer.update(); hp_=g["waR"].matrix_world@Vector((0,0,-.08)); 
for f in range(fr(TH),fr(20.17)+1): S.frame_set(f); p=g["waR"].matrix_world@Vector((0,0,-.09)); R.location=p+Vector((-.02,-.02,-.05)); R.rotation_euler=(.5,0,-1.1); [R.keyframe_insert(k,frame=f) for k in("location","rotation_euler")]
flight(20.21,FL-.02,tuple(hp_+Vector((.12,0,.02))),(5.2,1.1,2.6),5,(6,5,2),.5,0,-1.1)
for g in(VA[0],VA[2]): pass
putv(VA[2],TH,-1.25,2.1,Z,-PI/2+.2); laugh(VA[2],TH,FL-.05,0,.9); armsv(VA[2],[(TH,(-.22,.2,1.0),(.22,.2,1.0))]); putv(VA[0],TH,.62,4.2,Z,PI); armsv(VA[0],[(TH,(-.27,.1,.95),(.27,.1,.95))])
# 26.5 all quiet: the laugh is gone, eyes go down to the cracks
for i,(x,y,rz) in enumerate(((.0,-.06,PI),(-.46,.16,PI+.24),(.48,.20,PI-.24))):
    g=VA[i]; putv(g,CH,x,y,Z,rz); leg0(g,CH); keys(g["torso"],"location",[(CH,(0,0,0))]); face(g,[(CH,.35,.05,.9),(26.62,.18,.05,1),(26.85,.0,.42,.8),(HE-.05,0,.50,.9)]); gaze(g,[(CH,0,.0),(26.6,0,-.05),(26.8,0,-.50),(HE-.05,0,-.52)]); keys(g["head"],"rotation_euler",[(CH,(.04,0,0)),(26.62,(.02,0,0)),(26.95+.04*i,(-.30,0,.05*(i-1))),(HE-.05,(-.34,0,.05*(i-1)))])
    armsv(g,[(CH,(-.27,.08,.92),(.27,.08,.92)),(26.7,(-.27,.08,.92),(.27,.08,.92)),(HE-.05,(-.27,.08,.92),(.10,.16,1.62) if i==1 else (.27,.08,.92))])
for i,(g,a,b,ph) in enumerate(CR[:2]): putv(g,CH,(-1.25,1.25)[i],1.35,Z,PI+(-.3,.3)[i]); keys(g["head"],"rotation_euler",[(CH,(0,0,0)),(27.0,(-.35,0,0))]); armsv(g,[(CH,(-.27,.08,.92),(.27,.08,.92))])
spv={0:[(MT,GI),(LA,GR),(TH,FL),(CH,HE)],1:[(MT,GI),(GI,WA),(LA,GR),(TH,FL),(CH,HE)],2:[(MT,GI),(GI,WA),(LA,TE),(TH,FL),(CH,HE)]}
def showv(g,spans):   # keeps the hills on their own spans
    for o in kids(g["root"]):
        if not any(o.name.startswith(h) or (o.parent and any(p.name in HN for p in parents(o))) for h in()): pass
    for o in list(kids(g["root"])):
        if not any(p.name in HN for p in parents(o)+[o]): visible_only(o,spans)
def parents(o): L=[]; 
def parents(o):
    L=[]
    while o.parent: o=o.parent; L.append(o)
    return L
HN={"H0","H1","H2","HC0","HC1","HC2","HC4"}
def visible_only(o,spans):
    ch=list(o.children)
    J=[]
    for a,b in sorted(spans):
        if J and a<=J[-1][1]+.01: J[-1][1]=max(b,J[-1][1])
        else: J.append([a,b])
    o.hide_render=True; o.keyframe_insert("hide_render",frame=0)
    for a,b in J: o.hide_render=False; o.keyframe_insert("hide_render",frame=fr(a)); o.hide_render=True; o.keyframe_insert("hide_render",frame=fr(b))
for i,sp in spv.items(): showv(VA[i],sp)
# 23.2 and 31.1 Ram from behind
RM=ram2("RM"); r_=RM["root"]; visible(r_,[(RA,DA),(PA,RU)]); [visible(o,[(PA,RU)]) for o in kids(RM["elL"])]; r_.location=RP; kf(r_,RA,location=RP,rotation_euler=(0,0,.10)); kf(r_,PA,location=(.0,1.6,Z),rotation_euler=(0,0,0))
arms(RM,[(RA,(-.62,.46,1.30),(.33,.08,.86)),(DA-.05,(-.62,.46,1.30),(.33,.10,.86)),(PA,(-.33,.08,.86),(.33,.08,.86)),(RU-.05,(-.33,.08,.86),(.33,.08,.86))],b=1.04*.9); keys(RM["head"],"rotation_euler",[(RA,(-.05,0,.25)),(23.9,(-.14,0,.62)),(DA-.05,(-.16,0,.64)),(PA,(0,0,0))])
HS=hand("HS","skinB",1.05,True,True); a_=[o for o in HS["all"] if o.name.startswith("arm")][0]; HS["all"].remove(a_); bpy.data.objects.remove(a_); a2=lathe("arm",[(.031,.0),(.0345,-.06),(.0375,-.12),(.042,-.20),(.045,-.27),(.040,-.30)],"skinB",(0,-.205,0),n=40,rot=(-PI/2,0,0)); a2.parent=HS["root"]; HS["all"].append(a2); showhand(HS,[(RA,DA)]); bend(HS,[(RA,.16)],.7)
S.frame_set(fr(RA)); bpy.context.view_layer.update(); eb=RM["elL"].matrix_world.translation.copy(); d=(Vector(HP)-eb).normalized(); h=HS["root"]; kf(h,RA,location=Vector(HP)-d*.02-Vector((0,0,.020)),rotation_euler=(math.asin(d.z)*.6,0,math.atan2(d.y,d.x)-PI/2)); kf(R,RA,location=(HP[0],HP[1],HP[2]+.020)); kf(R,DA-.05,location=(HP[0],HP[1],HP[2]+.022))
# 31.1 the finished bridge: everybody looks towards Lanka
for i in range(16):
    s=-1 if i%2 else 1; g_=VC[i%5]
CP=[]
def clone(g,name):
    m={}; out=None
    for o in kids(g["root"]):
        if any(p.name in HN for p in parents(o)+[o]): continue
        n=o.copy(); n.animation_data_clear(); C.objects.link(n); m[o]=n; n.hide_render=False
    for o,n in m.items(): n.parent=m.get(o.parent)
    return m[g["root"]]
for g in VC: S.frame_set(fr(CH)); 
for i in range(22):
    s=-1 if i%2 else 1; y=3.4+1.15*(i//2)+.4*(i%2); r=clone(VC[(0,1)[i%2]] ,"cl"); r.location=(s*(1.15-.12*((i//2)%3)),y,Z); r.rotation_euler=(0,0,q.uniform(-.25,.25)); visible(r,[(PA,RU)])
# ================= water, dust, sand in the air =================
m_("ripple",(.35,.62,.72),.10,Emission_Color=(.5,.8,.9,1),Emission_Strength=.12); m_("drop",(.80,.93,1),.08,Emission_Color=(.6,.85,1,1),Emission_Strength=.35)
S1=[(WA,SA)]; jet("sp1",(wx,wy,WZ),(0,0,1.35),.75,4200,.0017,9.76,9.90,S1,life=.55,r0=.05,floor=-.1,stretch=1.8,seed=3,m="drop"); jet("sp2",(wx,wy,WZ),(0,0,.7),1.0,2600,.0016,9.78,9.98,S1,life=.40,r0=.07,floor=-.1,stretch=1.5,seed=8,m="drop"); jet("sp3",(wx,wy,WZ+.05),(0,0,.25),1.15,3000,.0013,10.10,SA,S1,life=.32,r0=.035,floor=-.1,stretch=1.6,seed=5,m="drop")
for i,t in enumerate((9.78,9.92,10.12,10.30)): o=curve("rg",[(math.cos(a),math.sin(a),0) for a in[k*2*PI/70 for k in range(70)]],.009,"ripple",True); o.location=(wx,wy,WZ); keys(o,"scale",[(t,(.05,.05,.10)),(t+.6,(.42,.42,.02))],kind="QUAD"); visible(o,[(t,min(SA,t+.6))])
pu=plate("pu",[[(.55*math.cos(a)*(1+.12*math.sin(3*a)),.40*math.sin(a)*(1+.1*math.cos(2*a))) for a in[k*2*PI/50 for k in range(50)]]],.012,"pud",(wx,wy,WB+.030),.004); visible(pu,[])
S2=[(SA,SH)]
for i,t in enumerate((10.62,10.84,11.06,11.30,11.52)): jet("sd%d"%i,(rx_-.14+.07*i,ry_,rz_+.02),(.25,-.1,.65),.55,1500,.0014,t,t+.16,S2,life=.55,r0=.045,floor=-9,stretch=1.0,seed=i,g=6,m="grain")
S3=[(SH,PI_)]; jet("sk1",(sx,sy,Z+.07),(0,0,.30),1.05,7500,.0014,12.52,13.40,S3,life=.50,r0=.040,floor=Z,stretch=1.0,seed=2,g=5,m="grain"); jet("sk2",(sx,sy,Z+.07),(0,0,.15),.55,4200,.0019,12.55,13.35,S3,life=.42,r0=.045,floor=Z,stretch=1.0,seed=9,g=6,m="grain")
# macro: the crack with falling grains
KX,KY=0,-.94
near=sorted(CE,key=lambda p:math.hypot(p[0]-KX,p[1]-KY))[:2]; KP=((near[0][0]+near[1][0])/2,(near[0][1]+near[1][1])/2); kd=Vector((near[1][0]-near[0][0],near[1][1]-near[0][1],0)).normalized(); kt=Vector((-kd.y,kd.x,0))
jet("ck",(KP[0],KP[1],Z+.075),(0,0,-.02),.035,3200,.00048,PI_-.4,14.40,[(PI_,LA)],life=.62,r0=.010,floor=Z-.26,stretch=1.1,seed=4,g=.95,m="grain"); heap=ball("hp",(KP[0],KP[1],Z-.10),.05,"gsand",(1,1,.5),24); keys(heap,"scale",[(PI_,(.35,.35,.2)),(14.5,(.9,.9,1.0))]); visible(heap,[(PI_,LA)])
at(PI_,KP[0]-kd.x*.02-.0,KP[1]-.150,gz(KP[0]-kd.x*.02,KP[1]-.150),0); 
for t in(6.35,7.2): jet("du%d"%int(t*10),(.05,.9,Z+.02),(0,0,.25),.9,1500,.0022,t,t+.12,[(MT,GI)],life=.7,r0=.2,floor=Z,stretch=1.0,seed=int(t*10),g=1.5,m="gsand")
# paw prints in the golden sand, only for those who look closely
for i in range(9):
    p=CE[(i*7)%len(CE)]
_sp=[];_sf=[]
for _ in range(2600):   # glitter in the sand
    x,y=q.uniform(-1.6,1.6),q.uniform(-2.4,3.5); h=fl.ray_cast(Vector((x-fl.location.x,y-fl.location.y,3)),Vector((0,0,-1))); p=Vector((x,y,(h[1].z if h[0] else Z-.03)+.0012)); r=q.uniform(.0007,.0017); b=len(_sp); _sp+=[tuple(p+Vector(d)*r) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1))]; _sf+=[(b,b+2,b+4),(b+2,b+1,b+4),(b+1,b+3,b+4),(b+3,b,b+4)]
m_("glit",(1,.8,.4),.3,Emission_Color=(1,.72,.25,1),Emission_Strength=5); visible(mesh_("GLT",_sp,_sf,"glit"),[(DA,CH)])
# ================= light and sky =================
light("SUN","tod",(-3.2,3.4,2.5),(0,0,0),4.2,(1,.80,.52),TOD,angle=.03); light("SUN","tod2",(2,-5,4),(0,0,0),1.7,(1,.93,.84),TOD,angle=.15)
light("SUN","day",(-5,-4.5,6.0),(0,0,0),3.9,(1,.91,.78),DAY,angle=.03); light("SUN","dayr",(4,8,4.5),(0,0,0),1.3,(1,.86,.66),DAY,angle=.1)
light("SUN","gold",(-4.2,7.5,3.0),(0,0,0),4.4,(1,.66,.34),GOLD,angle=.03); light("SUN","goldf",(2.5,-6,4.5),(0,0,0),1.5,(.95,.88,1),GOLD,angle=.3)
light("SUN","dusk",(-1.5,9,1.9),(0,0,0),3.4,(1,.52,.22),DUSK,angle=.03); light("SUN","dusk2",(2,-6,5),(0,0,0),1.0,(.62,.66,1),DUSK,angle=.3)
ar("fh",(FX+.9,FY-1.3,PAL[2]+.9),(FX,FY,PAL[2]+.05),16,(1,.92,.80),[(CA,RA),(HE,TO)],.8,.8); ar("fr",(-.7,-1.9,Z+1.5),(0,-1,Z),10,(1,.93,.82),[(PI_,LA),(TE,TH)],.8,.8); ar("fth",(1.2,-1.0,2.3),(-.4,1.1,1.5),70,(1,.93,.82),[(TH,FL)],1.5,1.5); ar("fca",(FX+.8,FY+1.1,PAL[2]+.8),(FX,FY,PAL[2]+.05),11,(1,.90,.74),[(FL,RA),(HE,TO)],.8,.8); ar("ffl",(FX-.6,FY-1.5,FZ+.9),(FX-.5,FY,FZ+.4),26,(1,.88,.72),[(FL,CA)],1,1); ar("fmt",(.2,-1.0,Z+.4),(.05,1.6,1.9),42,(1,.90,.76),[(MT,GI)],1.2,1.2); ar("fgi",(cr[0]-.6,cr[1]-1.0,Z+.7),(cr[0],cr[1]-.2,Z+.08),7,(1,.92,.82),[(GI,WA)],.6,.6); ar("fwa",(wx+.7,wy-1.0,1.0),(wx,wy,0),12,(1,.94,.86),[(WA,SA)],.8,.8); ar("fw",(0,-1.5,Z+.35),(0,0,1.8),22,(1,.92,.80),[(LA,TE),(CH,HE)],1.2,.8); ar("ft",(W+.3,-1.0,1.9),(W,.15,1.05),9,(1,.95,.88),TOD,.7,.7)
m_("sund",(1,.7,.35),.5,Emission_Color=(1,.60,.22,1),Emission_Strength=2.6)
for x,y,z,r,sp in((-138,620,58,34,[(RA,DA)]),(20,620,52,30,[(PA,RU)])): o=ball("SUND",(x,y,z),r,"sund",seg=48); o.visible_shadow=False; o.visible_diffuse=False; visible(o,sp)
sky([(0,(1.0,.84,.60),(.42,.62,.88),.95),(SE,(.80,.89,.98),(.13,.38,.80),1.0),(FL,(1.0,.72,.42),(.22,.42,.78),.95),(TO,(1.0,.84,.60),(.42,.62,.88),.95),(PA,(1.0,.44,.20),(.10,.12,.38),.80),(RU,(1.0,.84,.60),(.42,.62,.88),.95)])
def gull(x,y,z,t0,t1,dx,spans,s=1.0):
    e=empty("gu"); Wg=[]
    for k in(-1,1): w=empty("gw",(k*.03,0,0)); parent([plate("wp",[[(0,-.05),(k*.22,-.03),(k*.48,.05),(k*.30,.06),(0,.06)][::k]],.012,"signw",(0,0,0),.003)],w); Wg.append((k,w))
    parent([ball("gb",(0,0,0),.055,"signw",(.8,2.3,.8),16)]+[w for _,w in Wg],e); e.scale=(s,)*3; keys(e,"location",[(t0,(x,y,z)),(t1,(x+dx,y,z+.4))],kind="LINEAR"); e.rotation_euler[2]=-PI/2 if dx>0 else PI/2
    for f in range(fr(t0),fr(t1)+1,2):
        for k,w in Wg: w.rotation_euler[1]=-k*.55*math.sin(f*.55+x); w.keyframe_insert("rotation_euler",index=1,frame=f)
    visible(e,spans)
gull(-3,24,8,SE,MT,4,[(SE,MT)],1.8); gull(6,20,5,FL,CA,-4,[(FL,CA)],1.4)
# ================= sounds =================
for a in((.95,"cloth",.30,dict(pitch=1.4)),(4.05,"cloth",.25,dict(pitch=1.6)),(5.0,"stone",.7,dict(pitch=.6)),(5.55,"stone",.6,dict(pitch=.5)),(5.3,"seagull",.25,{}),(8.0,"stone",.35,dict(pitch=1.5)),(8.5,"cloth",.35,dict(pitch=1.7)),(9.76,"splash",1.1,dict(pitch=1.25)),(10.1,"spray",.7,{}),(10.12,"drips",.6,dict(dur=.42)),(10.62,"sprinkle",.7,dict(dur=.4,pitch=.8)),(10.95,"step_gravel",.6,dict(pitch=1.3)),(11.25,"sprinkle",.7,dict(dur=.45,pitch=.85)),(11.35,"step_gravel",.5,dict(pitch=1.4)),(12.52,"cloth",.5,dict(pitch=1.5)),(12.55,"sprinkle",1.0,dict(dur=.8)),(12.95,"cloth",.45,dict(pitch=1.6)),(13.5,"sprinkle",.8,dict(dur=.95,pitch=1.2)),(15.9,"cloth",.5,dict(pitch=.8)),(16.35,"cloth",.4,dict(pitch=.8)),(19.02,"cloth",.7,dict(pitch=.9)),(19.18,"fist",.5,dict(pitch=1.2)),(19.4,"cloth",.5,dict(pitch=1.3)),(20.18,"wings",.6,dict(pitch=.8)),(20.2,"cloth",1.0,dict(pitch=.7)),(20.7,"wind",.7,dict(dur=1.0)),(21.97,"fist",.75,dict(pitch=.9)),(22.0,"cloth",.6,dict(pitch=1.0)),(23.3,"cloth",.5,dict(pitch=.7)),(23.9,"wave",.5,{}),(24.9,"wave",.4,dict(pitch=.9)),(26.6,"wave",.5,dict(pitch=.85)),(26.95,"cloth",.3,{}),(27.9,"cloth",.35,dict(pitch=1.0)),(28.62,"cloth",.40,dict(pitch=1.5)),(29.0,"cloth",.35,dict(pitch=1.6)),(31.4,"wave",.6,{}),(32.3,"seagull",.3,{}),(34.9,"cloth",.25,dict(pitch=1.6)),(30.35,"bird",.4,{}),(2.4,"bird",.35,{}),(33.6,"bird",.35,dict(pitch=1.1))): snd(a[1],a[0],a[2],**a[3])
# ================= camera =================
cam.clip_start=.01; cam.clip_end=3000; fo=empty("fo"); cam.dof.focus_object=fo
def film(L,end):
    shots([(t,a,ta,b,tb) for t,a,ta,b,tb,*_ in L],end)
    for i,(t,a,ta,b,tb,f0,f1,st) in enumerate(L):
        t1=L[i+1][0] if i<len(L)-1 else end+eps
        for tt,p in((t,f0),(t1-eps,f1)): fo.location=p; fo.keyframe_insert("location",frame=fr(tt))
        cam.dof.aperture_fstop=st; cam.dof.keyframe_insert("aperture_fstop",frame=fr(t))
    const(cam.data)   # only the aperture; const(cam) would freeze the camera moves
sb=(HX,HY,HZ+.075); hd=(HX,HY+.06,HZ+.13); FQ=(FX,FY,PAL[2]+.09)
S0=((HX+.050,HY-.372,HZ+.262),(HX+.006,HY+.012,HZ+.062))
def hw(g,t,o=(0,.06,.07)): S.frame_set(fr(t)); bpy.context.view_layer.update(); return g["head"].matrix_world@Vector(o)
av=lambda L:tuple(sum((Vector(x) for x in L),Vector())/len(L))
LH0=av([hw(g,LA+.1) for g in VA[:3]]); LH1=av([hw(g,HA-.15) for g in VA[:3]]); HH0=tuple(hw(VA[1],HA)+Vector((.05,0,-.13))); HH1=tuple(hw(VA[1],TE-.1)+Vector((.05,0,-.12))); CH0=tuple(hw(VA[0],CH)+Vector((0,0,-.08))); CH1=tuple(hw(VA[0],HE-.1)+Vector((0,0,-.07)))
film([
 (HK,  *S0,                                              (HX+.028,HY-.322,HZ+.278),(HX+.002,HY+.006,HZ+.060),            sb,sb,6),
 (HK2, (HX-.255,HY-.135,HZ+.150),(HX-.004,HY+.030,HZ+.105),(HX-.235,HY-.105,HZ+.142),(HX-.006,HY+.034,HZ+.110),            hd,hd,8),
 (SE,  (.08,-4.02,Z+.15),(-.02,2.0,Z+.42),                (.06,-3.94,Z+.17),(-.04,2.0,Z+.55),                              (.17,-3.3,.6),(.1,-2.8,.6),32),
 (MT,  (.24,-1.35,Z+.16),(.05,1.6,1.66),                 (.20,-1.15,Z+.13),(.02,.80,1.92),                                (.1,1.6,1.6),(.05,.6,1.6),16),
 (GI,  (cr[0]-.15,cr[1]-.68,Z+.085),(cr[0]-.01,cr[1]-.2,Z+.080),(cr[0]-.08,cr[1]-.47,Z+.100),(cr[0]-.005,cr[1]-.18,Z+.078),  (cr[0],cr[1]-.25,Z+.06),(cr[0],cr[1]-.20,Z+.08),10),
 (WA,  (wx+.30,wy-.72,WZ+.34),(wx-.12,wy,WZ+.10),(wx+.17,wy-.48,WZ+.22),(wx,wy,WZ+.035),      (wx-.2,wy-.1,.15),(wx,wy,.1),11),
 (SA,  (rx_-.05,ry_-.46,rz_+.20),(rx_-.05,ry_,rz_+.035),(rx_+.04,ry_-.38,rz_+.17),(rx_+.05,ry_,rz_+.035),                 (rx_,ry_,rz_+.05),(rx_,ry_,rz_+.05),10),
 (SH,  (sx+.20,sy-.60,Z+.17),(sx-.10,sy-.04,Z+.065),     (sx+.13,sy-.44,Z+.135),(sx,sy,Z+.070),                           (sx-.1,sy-.1,Z+.06),(sx,sy,Z+.07),10),
 (PI_, (KP[0]+.12,KP[1]+.215,Z+.20),(KP[0]-.01,KP[1]-.030,Z+.030),(KP[0]+.09,KP[1]+.165,Z+.175),(KP[0]-.005,KP[1]-.015,Z+.012),(KP[0],KP[1],Z+.02),(KP[0],KP[1],Z+.01),13),
 (LA,  (.02,-1.22,Z+.22),LH0,                  (.03,-1.12,Z+.26),LH1,                                 LH0,LH1,14),
 (HA,  (-.02,-1.38,Z+.56),HH0,               (.02,-1.30,Z+.60),HH1,                              HH0,HH1,10),
 (TE,  (-.09,-.60,Z+.33),(.02,-1.02,Z+.045),             (-.05,-.68,Z+.22),(.02,-1.02,Z+.062),                            (.02,-1.0,Z+.1),(.02,-1.0,Z+.1),10),
 (GR,  (-.22,-.44,Z+.17),(.03,-1.02,Z+.035),              (-.21,-.44,Z+.44),(.035,-1.04,Z+.50),                            (.02,-1.0,Z+.1),(.02,-1.0,Z+.5),11),
 (TH,  (.50,-1.75,.95),(-.20,1.1,1.62),                 (.80,-1.70,.98),(.62,1.1,1.95),                                (0,1.1,1.8),(.8,1.2,2.0),18),
 (FL,  (FX-.70,FY-.98,FZ+.36),(FX-.85,FY-.2,FZ+.52),     (FX+.10,FY-.78,FZ+.10),(FX-.02,FY,FZ-.05),                       (FX-.9,FY-.2,FZ+.5),(FX,FY,FZ),12),
 (CA,  (FX+.40,FY+.46,PAL[2]+.23),(FX,FY+.01,PAL[2]+.080),(FX+.27,FY+.40,PAL[2]+.17),(FX,FY+.02,PAL[2]+.092),              FQ,(FX,FY+.05,PAL[2]+.11),10),
 (RA,  (RP[0]+.75,RP[1]-2.9,Z+1.42),(RP[0]-.12,RP[1]+.2,Z+1.38),(RP[0]+.50,RP[1]-2.45,Z+1.42),(RP[0]-.16,RP[1]+.2,Z+1.42), (RP[0]-.1,RP[1],1.9),(RP[0]-.3,RP[1]+.2,1.9),22),
 (DA,  (.26,-2.10,Z+.80),(.08,-1.2,Z+.06),               (.08,-1.45,Z+.20),(-.03,-.20,Z+.02),                              (.1,-1.3,Z),(0,-.85,Z),9),
 (CH,  (.0,-1.46,1.58),CH0,                     (.0,-1.32,1.52),CH1,                                    (0,-.1,1.7),(0,-.1,1.7),12),
 (HE,  (FX+.36,FY+.34,PAL[2]+.17),(FX,FY+.0,PAL[2]+.115),(FX+.30,FY+.33,PAL[2]+.17),(FX,FY+.01,PAL[2]+.10),               FQ,FQ,10),
 (ST,  (FX+.205,FY+.225,PAL[2]+.305),(FX,FY+.002,PAL[2]+.095),(FX+.170,FY+.200,PAL[2]+.300),(FX,FY-.006,PAL[2]+.095),      (FX,FY+.01,PAL[2]+.12),(FX,FY,PAL[2]+.12),12),
 (TO,  (W+.205,.775,TZ+.269),(W,.552,TZ+.059),               (W+.245,.850,TZ+.150),(W,.575,TZ+.072),                              (W,.56,1.09),(W,.60,1.10),10),
 (PA,  (.16,-3.98,Z+.21),(-.02,6,1.35),                    (.12,-3.86,Z+.30),(-.02,6,1.60),                                   (.2,-3.3,.6),(.1,-2.4,.9),22),
 (RU,  (HX+.10,-1.42,HZ+.17),(HX,-.55,HZ+.05),           *S0,                                                             (HX,-.9,HZ+.06),sb,9),
],END)
# the camera follows her flight
for f in range(fr(FL),fr(CA)):
    S.frame_set(f); p=R.matrix_world@Vector((0,0,.05)); u=(f-fr(FL))/(fr(CA)-fr(FL)); tg.location=p+Vector((.04,0,-.02-.06*u)); tg.keyframe_insert("location",frame=f); fo.location=p; fo.keyframe_insert("location",frame=f)
for f in range(fr(GR),fr(TH)):   # and when she is lifted
    S.frame_set(f); u=ss((f-fr(19.1))/14); p=Q["body"].matrix_world@Vector((0,.01,.05)); tg.location=Vector((.03,-1.02,Z+.045)).lerp(p,u); tg.keyframe_insert("location",frame=f); fo.location=p; fo.keyframe_insert("location",frame=f)
# the last shot arrives early and rests on the first picture
O0=(Vector((HX+.10,-1.40,HZ+.19)),Vector((HX,-.80,HZ+.06)))
for f in range(fr(RU),fr(34.75)+1):
    S.frame_set(f); u=ss((f-fr(RU))/(fr(34.75)-fr(RU))); d=Vector((0,(R.location.y+.95)*(1-u),0)) if u<1 else Vector()
    for o,a,b in((co,O0[0],S0[0]),(tg,O0[1],S0[1])): L0=a+Vector((0,R.location.y+.95,0)); L1=Vector(b)+Vector((0,R.location.y-HY,0)); o.location=L0.lerp(L1,u); o.keyframe_insert("location",frame=f)
for o in(co,tg):
    for fc in fcurves(o):
        for k in fc.keyframe_points:
            if fr(RU)-.5<k.co.x<fr(34.75)-.5: k.interpolation="LINEAR"
fo.location=sb; fo.keyframe_insert("location",frame=fr(34.6))
HZL=[(0,(.62,.74,.90)),(FL,(1.0,.74,.50)),(TO,(.62,.74,.90)),(PA,(.92,.42,.30)),(RU,(.62,.74,.90))]
def haze(m,k):
    if m not in M: return
    n0=set(M[m].node_tree.nodes.keys()); depth(M[m],(.62,.74,.90),k); e=next(n for n in M[m].node_tree.nodes if n.name not in n0 and n.type=="EMISSION"); s=e.inputs[0]
    for t,c_ in HZL: s.default_value=(*c_,1); s.keyframe_insert("default_value",frame=fr(t) if t else 1)
    const(M[m].node_tree)
for m,k in(("isle",.0042),("goldc",.0036),("winl",.0030),("cst",.006),("cst2",.006),("cst3",.006),("foliT",.016),("foliU",.016),("gtod",.016)): haze(m,k)
for o in SQK:
    if o in kids(g1)+kids(g2): continue
    visible_only(o,[(HK,MT),(GI,LA),(TE,DA),(HE,END+1)])
cut_holds(CUTS_); S.render.resolution_x,S.render.resolution_y=720,1280; S.cycles.sample_clamp_direct=6
finish(END,{"SQ":(R,(0,0,.18)),"SE":(empty("lbS",(0,14,6.6)),(0,0,0))},exposure=.02)
