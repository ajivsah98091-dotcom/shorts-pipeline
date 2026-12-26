"""mythical_Minds 1: the one stone that sank. Everything above water stands on ONE shore: beach y<0, sea y>0, Lanka at y=170.
x=0 the bridge of floating stones, x=-14 the place where the vanaras write, x=60 the lonely evening beach; x=400 under water."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
from nature3d import *
from myth3d import *
END=48.0; EX=60; WX=-14; U=400; q=random.Random(4)
c1,c2,c3,c4,c5,c5b,c6,c7,c8,c9,c10,c11,c12,c12b,c13,c14,c14b,c15,c16,c17,c18,c19,c20,c21=0,2.30,4.80,6.22,9.10,10.45,12.05,14.08,17.12,19.32,20.20,22.55,23.72,25.62,26.18,27.82,28.52,29.42,31.27,32.0,35.15,37.32,40.45,43.1
CUTS_=[2.30,4.80,6.22,9.10,10.45,12.05,14.08,17.12,19.32,20.20,22.55,23.72,25.62,26.18,27.82,28.52,29.42,31.27,32.0,35.15,37.32,40.45,43.1]
UNDER=[(c2,c3),(c14b,c15),(c20,c21)]; DAY=[(c4,c10)]; HOOK=[(0,c2)]; EVE=[(c3,c4),(c10,c14b),(c15,c19)]; DUSK=[(c19,c20),(c21,49)]; TOP=[(0,c2),(c3,c14b),(c15,c20),(c21,49)]   # joined: visible() must never get two spans that touch each other
# ---------- the sea: one sheet that repeats every 4 s ----------
W4=math.pi/2
def fade(y): return max(.06,min(1,(y+.6)/5))*max(.0,1-y/120)
def pw(x,y,t): return fade(y)*(.14*math.sin(.55*x+W4*t)+.10*math.sin(.8*y-.25*x+W4*t+1)+.05*math.sin(1.7*x+1.1*y+2*W4*t)+.028*math.sin(3.1*x-2.2*y+2*W4*t))
ocean("ocean",(.004,.085,.12)); wm=M["ocean"]
def sheet(name,x0,x1,n,m,y0,y1,p=1.7):
    X=[x0+(x1-x0)*i/n for i in range(n+1)]; Y=[y0+(y1-y0)*(j/m)**p for j in range(m+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)]
    xm=(x0+x1)/2; P=lambda t:[(xm+(x-xm)*(1+max(0,y-12)*.045),y,pw(x,y,t)) for y in Y for x in X]; me=bpy.data.meshes.new(name); me.from_pydata(P(0),[],f); o=link(bpy.data.objects.new(name,me),"ocean"); smooth(o); o.shape_key_add(name="b")
    for i in range(1,16):
        k=o.shape_key_add(name="w%d"%i); [setattr(d,"co",c) for d,c in zip(k.data,P(i*.25))]
        for v,t in((0,(i-1)*.25),(1,i*.25),(0,(i+1)*.25)): k.value=v; k.keyframe_insert("value",frame=1+t*FPS)
        k.value=0; k.keyframe_insert("value",frame=1+4*FPS); k.keyframe_insert("value",frame=1)
    for fc in fcurves(o.data.shape_keys):
        for kp in fc.keyframe_points: kp.interpolation="LINEAR"
        fc.modifiers.new("CYCLES")
    return o
S1_=sheet("SEA",-30,16,150,130,-1.2,1300,2.6); S2_=sheet("SEAE",EX-24,EX+24,130,110,-1.2,1300,2.6); visible(S1_,HOOK+DAY+DUSK); visible(S2_,EVE)
def ride(o,x,y,dz=0,tilt=1.0,yaw=0,t0=0):
    """float on the sea for ever: 4 s cycle"""
    for i in range(17):
        t=i*.25; z=pw(x,y,t); o.location=(x,y,z+dz); o.rotation_euler=(tilt*.9*math.atan2(pw(x,y+.5,t)-pw(x,y-.5,t),1),-tilt*.9*math.atan2(pw(x+.5,y,t)-pw(x-.5,y,t),1),yaw+.03*math.sin(W4*t+x)); [o.keyframe_insert(p,frame=1+t*FPS) for p in("location","rotation_euler")]
    for fc in fcurves(o): fc.modifiers.new("CYCLES")
# ---------- beach ----------
rockmat("isle",(.17,.22,.09),(.2,.17,.13),(.06,.18,.03),.1,.6,.75); bump(m_("bsand",(.40,.265,.135),.95),60,.45,.006); m_("wsand",(.27,.18,.10),.22); bump(M["wsand"],40,.2,.004); m_("foam",(.93,.96,.97),.6,Emission_Color=(1,1,1,1),Emission_Strength=.15)
hb=lambda x,y,N: max(-1.6,-.105*y+.05*N.noise((x*.35,y*.35,3))+.018*N.noise((x*1.7,y*1.7,5)))
bz=lambda x,y: hb(x,y,noise)
be=terrain("BEACH",18,-6.5,110,17,330,hb,"bsand"); visible(be,TOP)
wet=terrain("WET",18,-.15,110,1.9,300,lambda x,y,N:hb(x,y,N)+.006-.02*max(0,abs(y+.15)-.75)/.2,"wsand"); visible(wet,TOP)
def foamline(x0,x1,seed,ph):
    n=int((x1-x0)*9); v=[];f=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n; y=.10*noise.noise((x*.8,seed,0))+.05*noise.noise((x*3,seed,1)); w=max(.002,.002+.034*noise.noise((x*1.6,seed,4))); v+=[(x,y-w,0),(x,y+w,0)]
        if i: f.append((2*i-2,2*i,2*i+1,2*i-1))
    me=bpy.data.meshes.new("fo"); me.from_pydata(v,[],f); o=link(bpy.data.objects.new("fo",me),"foam"); so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.012
    for i in range(17): t=i*.25; y=-.05+.32*math.sin(W4*t+ph); o.location=(0,y,-.105*y+.035); o.keyframe_insert("location",frame=1+t*FPS)
    for fc in fcurves(o): fc.modifiers.new("CYCLES")
    return o
visible(foamline(-26,14,1.3,0),HOOK+DAY+DUSK); visible(foamline(-26,14,7.7,2.2),HOOK+DAY+DUSK); visible(foamline(EX-16,EX+16,3.1,.5),EVE); visible(foamline(EX-16,EX+16,9.2,2.8),EVE)
for i in range(34):
    x=q.choice([q.uniform(-24,10),q.uniform(EX-10,EX+10)]); y=q.uniform(-7,-.7); o=ball("sh",(x,y,bz(x,y)+.01),q.uniform(.015,.04),q.choice(["cream","peb0","peb1"]),(1.3,1,.6),10); visible(o,TOP)
def bigrock(x,y,z,s,seed,spans,ry=0): e,_=rock("br",s,seed,False); e.location=(x,y,z); e.rotation_euler=(0,ry,q.uniform(0,6)); visible(e,spans); return e
for x,y,s,sd in((-19,-1.5,1.3,2),(-20.5,.8,1.8,5),(-7.4,-2.9,.55,6),(-22,4,2.4,7),(5.4,1.2,1.7,9),(6.9,-1.3,1.2,10),(4.6,-3.2,.45,12)): bigrock(x,y,bz(x,min(y,1))+.12*s,s,sd,HOOK+DAY+DUSK)
for x,y,s,sd in((EX-8.5,1.0,1.7,3),(EX-7.2,-1.3,.7,14),(EX+4.9,.3,1.35,8),(EX+6.3,2.4,2.1,11),(EX+5.4,-1.6,.5,15)): bigrock(x,y,bz(x,min(y,1))+.12*s,s,sd,EVE)
def palm(x,y,s,lean,spans):
    z=bz(x,y); P=[(x+lean*s*(k/8)**1.7,y,z+5.2*s*k/8) for k in range(9)]; o=[curve("pt",P,.11*s,"bark")]; top=Vector(P[-1])
    for i in range(13):
        a=i*2.4; L_=2.5*s; v=[];f=[]; n=26
        for k in range(n):
            t=k/n; c=top+Vector((math.cos(a),math.sin(a),0))*L_*t+Vector((0,0,.8*s*math.sin(t*2.6)-1.6*s*t*t)); sd=Vector((-math.sin(a),math.cos(a),0)); fw=Vector((math.cos(a),math.sin(a),0))*.045*s
            for sg in(-1,1): b=len(v); w=.62*s*math.sin(math.pi*min(1,t+.12))**.7; e=c+sd*sg*w+Vector((math.cos(a),math.sin(a),-.55))*w*.5; v+=[tuple(c-fw),tuple(c+fw),tuple(e)]; f.append((b,b+1,b+2))
        me=bpy.data.meshes.new("pl"); me.from_pydata(v,[],f); o.append(link(bpy.data.objects.new("pl",me),"foli2"))
    o+=[ball("cn",tuple(top+Vector((.14*math.cos(a),.14*math.sin(a),-.12))),.11*s,"bark",seg=12) for a in(0,2,4)]; [visible(w,spans) for w in o]
palm(-19.6,-1.6,1.0,1.6,DAY); palm(-21.2,-3.4,1.25,1.2,DAY); palm(4.9,-2.4,1.05,-1.5,DAY+HOOK+DUSK); palm(EX+5.0,-1.4,1.05,-1.7,EVE); palm(EX-7.6,-2.5,1.15,1.4,EVE)
LK=lanka("LK",0,185,1.0); visible(LK,HOOK+DAY+DUSK); LKE=lanka("LKE",EX+88,380,1.15); visible(LKE,EVE)
# ---------- the bridge of floating stones ----------
BR=[]; y=2.6; i=0
while y<92:
    for sx in(-1,1):
        s=q.uniform(.62,.80)*(1+y*.006); x=sx*(.86+.004*y)+q.uniform(-.12,.12); yy=y+q.uniform(-.18,.18)+(.5 if sx>0 else 0); e,nm=rock("B%d"%i,s,1+i%6); ride(e,x,yy,.13,1.0,q.uniform(-.13,.13)); visible(e,DAY+DUSK); g=glowname(e,nm,[(max(c19+.25,min(39.9,c19+.35+yy*.055)),c20),(c21,49)]); BR.append((e,x,yy,s)); i+=1
    y+=1.72+y*.012
# loose floating stones around the hook, big names
HS=[]
for x,yy,s,yaw,sd in((-.50,1.75,.50,.10,1),(1.02,3.5,.70,-.16,2),(-1.7,4.9,.85,.2,3),(.25,6.6,.8,.05,4),(2.6,7.4,.9,-.25,5),(-3.2,9.4,1.0,.22,6),(-.6,11.5,.95,0,1),(2.0,13.5,1.0,-.1,2),(-2.0,17,1.1,.1,3),(1.0,20,1.1,0,4),(4.6,14,1.1,-.2,5),(-5.4,17,1.2,.2,6),(3.2,25,1.2,0,1),(-1.0,29,1.2,0,2)): e,nm=rock("H",s,sd); ride(e,x,yy,.12*s/.6,1.1,yaw); visible(e,HOOK)
# ---------- water effects ----------
m_("drop",(.80,.93,1),.08,Emission_Color=(.6,.85,1,1),Emission_Strength=.35)
def rings(x,y,t0,spans,n=4,r1=1.5,z=.05):
    for i in range(n):
        t=t0+i*.22; o=curve("rg",[(math.cos(a)*(1+.03*math.sin(3*a)),math.sin(a),0) for a in[k*2*math.pi/72 for k in range(72)]],.011,"foam",True); o.location=(x,y,z); keys(o,"scale",[(t,(.05,.05,1)),(t+1.3,(r1,r1,.3))],kind="QUAD"); visible(o,[(max(a,t),min(b,t+1.25)) for a,b in spans if t<b])
def splash(name,x,y,t,spans,k=1.0,z=.03):
    jet(name+"a",(x,y,z),(0,0,3.6*k),1.25*k,2600,.014*k,t,t+.16,spans,life=.95,r0=.10*k,floor=-.1,stretch=1.9,seed=3,m="drop"); jet(name+"b",(x,y,z),(0,0,1.7*k),2.0*k,1800,.010*k,t+.03,t+.28,spans,life=.6,r0=.16*k,floor=-.1,stretch=1.6,seed=8,m="drop"); rings(x,y,t+.08,spans,4,1.3*k)
# ========== 0.0 hook: a stone flies in and is gone ==========
P1,_=rock("P1",.21,21,False); visible(P1,[(0,1.18)])
for f in range(fr(0),fr(1.2)+1): t=(f-1)/FPS; u=t/1.05; P1.location=(.40-.13*u,-.85+3.35*u,.98+1.35*u-2.36*u*u); P1.rotation_euler=(5*u,3*u,2*u); [P1.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
splash("SPH",.27,2.5,1.03,HOOK,1.15); snd("cloth",.05,.35,pitch=.7); snd("splash_big",1.03,1.6,pitch=.85); snd("bubbles",1.6,.8,pitch=.8); snd("wave",.35,.5); snd("bubbles_run",1.75,.7,dur=.5,pitch=.8)
# ========== under water (x=U) ==========
for a,b,ar in(("sandU",(.50,.41,.26),(.33,.27,.17)),("reefU",(.30,.25,.22),(.12,.11,.12)),("stoneU",(.62,.47,.31),(.29,.20,.13)),("floatU",(.40,.36,.31),(.18,.16,.14))): rockmat(a,b,ar,(.10,.22,.10) if a=="reefU" else None,2.8,.03)
m_("kelpU",(.10,.27,.06),.5); m_("corA",(.80,.22,.13),.6); m_("corB",(.75,.42,.10),.6); m_("fishA",(1.0,.45,.04),.3); m_("fishB",(.75,.82,.90),.3)
gr=terrain("GU",U,8,40,34,170,lambda x,y,N:.12*N.noise((x*.35,y*.35,1))+.05*N.noise((x*.9,y*.9,2))+.02*math.sin((y+.35*N.noise((x*.7,y*.7,5)))*9+x*.8)-.10*max(0,1-math.hypot(x-U,y)),"sandU"); visible(gr,UNDER)
for x,y_,s,sd in((-3.2,3.4,1.1,3),(3.4,4.2,1.4,4),(-5,8,2.2,5),(5.4,10,2.6,6),(.8,12,1.7,7),(-1.9,6.6,.7,8),(2.0,1.6,.32,9),(-1.7,1.1,.26,10)): e,_=rock("ru",s,sd,False,"reefU"); e.location=(U+x,y_,.16*s); e.rotation_euler[2]=x; visible(e,UNDER)
def coral(x,y,s,m,seed):
    r=random.Random(seed); e=[]
    def br(p,d,l,w,k):
        a=p+d*l; e.append(curve("cr",[tuple(p),tuple((p+a)/2+Vector((r.uniform(-.1,.1)*l,0,0))),tuple(a)],w,m))
        if k: [br(a,(d+Vector((r.uniform(-.8,.8),r.uniform(-.6,.6),r.uniform(0,.4)))).normalized(),l*.74,w*.74,k-1) for _ in range(3)]
    br(Vector((U+x,y,-.05)),Vector((0,0,1)),.20*s,.028*s,3); [visible(o,UNDER) for o in e]
for a in((-1.35,.3,.9,"corA",1),(1.55,.6,1.1,"corB",2),(-2.4,2.2,1.5,"corB",3),(2.6,2.4,1.3,"corA",4)): coral(*a)
kb=blades("KU",[(U+x,y_,-.06,q.uniform(.3,.95)*(1.5 if y_>2 else .6),q.uniform(0,6.3),q.uniform(0,6.3)) for x,y_ in[(q.uniform(-7,7),q.uniform(.2,10)) for _ in range(4200)] if (abs(x)>1.3 or y_>2.6) and math.sin(x*1.3+1)*math.cos(y_*1.1)>.05],"kelpU",w=.018); visible(kb,UNDER)
surface(6.4,UNDER,U); rays([(U+q.uniform(-3.4,3.4),q.uniform(1.6,6),q.uniform(.12,.34)) for _ in range(13)],UNDER,6.3)
for k,(x,y_,s) in enumerate(((-1.5,2.2,.9),(1.4,3.0,1.0),(-.2,4.6,1.1),(2.9,5.2,1.1),(-3.0,5.0,1.1),(.9,7.2,1.2),(-1.9,8.2,1.2))):
    e,_=rock("fu",s,1+k%6,True,"floatU"); [bpy.data.objects.remove(c) for c in list(e.children) if c.name.startswith("fun")]; visible(e,UNDER)
    for i in range(17): t=i*.25; e.location=(U+x,y_,6.30+.09*math.sin(W4*t+k)); e.rotation_euler=(.06*math.sin(W4*t+k),.05*math.cos(W4*t+k),k); [e.keyframe_insert(p,frame=1+t*FPS) for p in("location","rotation_euler")]
    for fc in fcurves(e): fc.modifiers.new("CYCLES")
SU,_=rock("SU",.40,21,False,"stoneU"); visible(SU,UNDER)
for f in range(fr(c2),fr(c3)): t=(f-1)/FPS; w=math.sin(math.pi/2*min(1,(t-c2)/(c3-c2))); SU.location=(U+.25-.27*w,0,5.35-3.6*w); SU.rotation_euler=(1.2-1.6*w,.3+.9*w,.6*w); [SU.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
keys(SU,"location",[(c14b,(U+.1,0,2.35)),(29.12,(U,0,.20)),(29.24,(U,0,.24)),(29.36,(U,0,.19)),(c15,(U,0,.19)),(c20,(U,0,.19)),(c21,(U,0,.19))],kind="LINEAR"); keys(SU,"rotation_euler",[(c14b,(.6,.4,.2)),(29.12,(.10,-.06,.5)),(29.36,(.05,.10,.55)),(c21,(.05,.10,.55))],kind="LINEAR")
def trail(name,t0,t1,z0,z1,n,seed):   # air bubbles leave the stone and rise
    r=random.Random(seed)
    for i in range(n):
        t=t0+(t1-t0)*i/n; z=z0+(z1-z0)*i/n; x=U+r.uniform(-.22,.22); y_=r.uniform(-.25,.15); o=ball("bu",(x,y_,z),r.uniform(.012,.042),"bubble",seg=12); keys(o,"location",[(t,(x,y_,z)),(t+1.6,(x+r.uniform(-.25,.25),y_,z+2.0+r.random()))],kind="LINEAR"); visible(o,[(max(a,t),min(b,t+1.55)) for a,b in UNDER if a<t+1.5 and t<b])
trail("a",c2,c3,5.9,1.8,70,1); trail("b",c14b,29.15,2.5,.3,34,2); trail("c",40.6,42.6,.5,.45,9,3)
jet("DU",(U,-.05,.10),(0,0,.6),1.25,7000,.008,29.10,29.30,UNDER,life=2.0,r0=.5,floor=-.3,stretch=1.0,seed=3,g=.9,m="sandU")
def fish(s,path,m,spans):
    e=empty("fi"); tl=empty("tl",(-.17,0,0)); parent([plate("ft",[[(0,0),(-.15,.11),(-.10,0),(-.15,-.11)]],.014,m,(0,0,0),.003,rot=(math.pi/2,0,0))],tl); parent([ball("fb",(0,0,0),.13,m,(1.5,.42,.85),28),tl,plate("fd",[[(-.08,0),(-.02,.08),(.07,.02),(.08,0)]],.012,m,(0,0,.095),.003,rot=(math.pi/2,0,0))]+[ball("fe",(.115,sg*.043,.03),.017,"ink",seg=10) for sg in(-1,1)],e); e.scale=(s,)*3
    keys(e,"location",[(t,p) for t,p,_ in path],kind="BEZIER"); keys(e,"rotation_euler",[(t,(0,0,a)) for t,_,a in path])
    for f in range(fr(path[0][0]),fr(path[-1][0])+3,3): tl.rotation_euler[2]=.5*math.sin(f*1.1); tl.keyframe_insert("rotation_euler",index=2,frame=f)
    visible(e,spans)
fish(.75,[(c20,(U+1.5,.6,.95),3.0),(41.6,(U+.45,.25,.62),3.3),(42.3,(U+.30,.18,.58),3.5),(c21,(U+.26,.16,.60),3.6)],"fishA",[(c20,c21)])
for i in range(16): x=q.uniform(-1,2); y_=q.uniform(3.4,6); z=q.uniform(2.4,3.8); fish(.5,[(c2,(U+x+1.3,y_,z),3.1),(c3,(U+x-1.2,y_,z+.2),3.1)],"fishB",[(c2,c3)])
snd("bubbles_run",c2,.9,dur=2.4,pitch=.65,**{"in":.05,"out":.05}); snd("bubbles",2.6,.8,pitch=.7); snd("bubbles",3.5,.7,pitch=.6); snd("swim",4.2,.3,pitch=.9)
snd("wave",6.95,.6); snd("seagull",7.55,.35); snd("wave",8.35,.55,pitch=.85); snd("bubbles_run",c14b,.5,dur=.7,pitch=.6,**{"in":.03,"out":.05}); snd("thud",29.12,1.4,pitch=.45); snd("stone",29.13,1.0,pitch=.5); snd("sprinkle",29.2,.4,pitch=.5,dur=.22)
snd("bubbles",40.9,.5,pitch=.8); snd("swim",41.4,.3,pitch=1.3); snd("bubbles",42.2,.45,pitch=.9)
# ========== Ram and Hanuman ==========
RM=ram("RAM"); r_=RM["root"]
arms=lambda g,t,s=(.05,0,0),e=(.18,0,0):[(limb(g,"sh"+k,[(t,(s[0],(-1 if k=="L" else 1)*-.10+s[1],s[2]))]),limb(g,"el"+k,[(t,e)])) for k in("L","R")]
def still(g,t):
    for k in("L","R"): limb(g,"hip"+k,[(t,(0,0,0))]); limb(g,"kn"+k,[(t,(0,0,0))])
visible(r_,[(c3,c4),(c7,c8),(c10,c11),(c12,c13),(c15,c16),(c17,c19)])
# 4.8 he threw it: from behind, against the low sun, the arm still in front of him
SX=EX; zr=bz(SX,-1.0); put(RM,c3,SX-.25,-1.0,zr,.10); arms(RM,c3); still(RM,c3); limb(RM,"shR",[(c3,(1.45,-.15,0)),(5.6,(1.25,-.12,0)),(c4-.06,(.9,-.1,0))]); limb(RM,"elR",[(c3,(.10,0,0)),(c4-.06,(.25,0,0))]); limb(RM,"head",[(c3,(.10,0,0)),(c4-.06,(.16,0,0))]); rings(SX+.1,3.2,4.55,[(c3,c4)],5,1.6); snd("wave",5.0,.6,pitch=.9); snd("seagull",5.75,.3)
# 14.1 he watches them build
pr=bigrock(1.15,-2.9,.20,.72,17,[(c7,c8)]); put(RM,c7,1.12,-2.95,.585,.16); arms(RM,c7); still(RM,c7); limb(RM,"shL",[(c7,(.35,.30,0))]); limb(RM,"elL",[(c7,(1.5,0,0))]); limb(RM,"head",[(c7,(0,0,.10)),(15.2,(0,0,-.05)),(16.3,(.10,0,.06)),(17.0,(.12,0,.10))])
# 20.2 the lonely walk
walk(RM,c10,c11,(EX-1.7,-1.35),(EX+1.3,-1.35),bz(EX,-1.35)+.02,step="step_gravel",vol=.7,seen=(c10,c11-.05)); limb(RM,"head",[(c10,(0,0,0)),(21.0,(0,0,.9)),(21.6,(0,0,.9)),(21.9,(.1,0,0)),(22.5,(.12,0,0))])
# 23.7 left, right, nobody
put(RM,c12,EX-.05,-.95,bz(EX,-.95),0); arms(RM,c12); still(RM,c12); limb(RM,"elR",[(c12,(1.35,0,0))]); limb(RM,"head",[(c12,(0,0,0)),(23.95,(0,0,.95)),(24.55,(0,0,1.0)),(24.95,(0,0,-.95)),(25.5,(0,0,-1.0)),(c12b,(0,0,-.2)),(26.1,(.15,0,0))])
snd("cloth",23.9,.45,pitch=.9); snd("cloth",24.85,.45); snd("seagull",25.75,.4,pitch=1.1); snd("wave",24.4,.5); snd("wave",25.6,.5,pitch=.9)
# 29.4 his shadow, and a second one with a tail
put(RM,c15,EX-.62,-4.3,bz(EX,-4.3),0); arms(RM,c15); still(RM,c15); limb(RM,"head",[(c15,(.2,0,0)),(30.4,(.2,0,0)),(30.75,(0,0,-.7)),(c16-.05,(0,0,-1.0))])
HN=hanuman("HAN"); h_=HN["root"]; visible(h_,[(c15,c19)]); hy=-7.05; hz=bz(EX,hy); put(HN,c15,EX+3.6,hy,hz,.95); keys(h_,"location",[(c15,(EX+3.6,hy,hz)),(29.65,(EX+3.5,hy,hz)),(30.6,(EX+.34,hy,hz)),(c16-.05,(EX+.30,hy,hz))])
still(HN,c15); limb(HN,"shL",[(c15,(.1,.28,0))]); limb(HN,"elL",[(c15,(.5,0,0))]); limb(HN,"shR",[(c15,(.35,-.42,0))]); limb(HN,"elR",[(c15,(2.35,0,0))])
snd("step_gravel",30.05,.7,pitch=.8); snd("step_gravel",30.38,.8,pitch=.75); snd("thud",30.62,1.0,pitch=.6); snd("cloth",30.75,.5)
def tailswing(g,t0,t1,sp=1.3,a=.16):
    for f in range(fr(t0),fr(t1)+1,4): t=(f-1)/FPS; g["tail"].rotation_euler=(.05*math.sin(t*2),0,a*math.sin(t*sp*2)); g["tail"].keyframe_insert("rotation_euler",frame=f)
tailswing(HN,c15,c19)
# 31.3 Hanuman in front of the sun
put(HN,c16,EX,-5.0,bz(EX,-5.0),.42); still(HN,c16); limb(HN,"head",[(c16,(0,0,0)),(31.9,(.05,0,-.15))]); snd("wind",c16,.5,dur=.72); snd("cloth",31.5,.6,pitch=.7)
# 32.0 the question: face to face
zz=bz(EX,-1.9); put(RM,c17,EX-.92,-1.9,zz,-math.pi/2+.15); still(RM,c17); arms(RM,c17); put(HN,c17,EX+.82,-1.9,zz,math.pi/2-.15); still(HN,c17)
limb(RM,"head",[(c17,(0,0,0)),(33.0,(0,0,.75)),(34.2,(0,0,.75)),(34.6,(.06,0,0)),(35.1,(.08,0,0))]); limb(RM,"shL",[(c17,(.1,.1,0)),(32.9,(.1,.1,0)),(33.3,(1.25,.75,0)),(34.2,(1.25,.75,0)),(34.6,(.65,.10,0)),(35.1,(.70,.1,0))]); limb(RM,"elL",[(c17,(.2,0,0)),(33.3,(.12,0,0)),(34.2,(.12,0,0)),(34.6,(1.1,0,0)),(35.1,(1.1,0,0))]); snd("cloth",33.1,.6); snd("wave",32.4,.5); snd("wave",34.0,.5,pitch=.85); snd("cloth",34.45,.5)
EB=[]
for i,(x,yy) in enumerate(((-3.3,8.5),(-2.1,10),(-.8,9),(.5,10.5),(1.6,9.2),(2.9,10.4),(-4.6,11),(4.2,11.6),(-1.6,13.5),(1.0,14.5),(3.3,15),(-3.6,16))): e,nm=rock("E",.62,1+i%6); ride(e,EX+x,yy,.12,1.0,q.uniform(-.2,.2)); visible(e,[(c17,c19)])
# 35.2 folded hands
put(RM,c18,EX-.84,-1.9,zz,-math.pi/2+.1); still(RM,c18); arms(RM,c18); limb(RM,"head",[(c18,(.22,0,0)),(37.2,(.26,0,0))])
put(HN,c18,EX+.62,-1.9,zz-.42,math.pi/2-.05); keys(h_,"location",[(c18,(EX+.62,-1.9,zz)),(35.75,(EX+.62,-1.9,zz-.40)),(37.2,(EX+.62,-1.9,zz-.40))]); limb(HN,"hipL",[(c18,(0,0,0)),(35.75,(1.50,0,0)),(37.2,(1.50,0,0))]); limb(HN,"knL",[(c18,(0,0,0)),(35.75,(-1.52,0,0)),(37.2,(-1.52,0,0))]); limb(HN,"hipR",[(c18,(0,0,0)),(35.75,(-.12,0,0)),(37.2,(-.12,0,0))]); limb(HN,"knR",[(c18,(0,0,0)),(35.75,(-1.42,0,0)),(37.2,(-1.42,0,0))])
for k,s in(("L",-1),("R",1)): limb(HN,"sh"+k,[(c18,(.3,-s*.1,0)),(35.95,(.92,s*.02,-s*-.52)),(37.2,(.92,s*.02,-s*-.52))]); limb(HN,"el"+k,[(c18,(.4,0,0)),(35.95,(1.62,0,0)),(37.2,(1.62,0,0))])
limb(HN,"head",[(c18,(0,0,0)),(36.0,(.34,0,0)),(36.9,(.10,0,0)),(37.2,(.06,0,0))]); [visible(o,[(c15,c18)]) for o in kids(HN["gada"])]
G2=empty("G2",(EX+1.62,-1.75,zz+.62)); G2.rotation_euler=(.05,.12,0); parent([cyl("gh",(0,0,.0),.022,1.1,"goldm",n=20),lathe("gd",[(.03,-.62),(.05,-.60),(.115,-.55),(.174,-.45),(.180,-.36),(.15,-.27),(.08,-.20),(.03,-.18)],"goldm",n=36),ball("gp",(0,0,.57),.037,"goldm",seg=16)],G2); visible(G2,[(c18,c19)])
snd("step_gravel",35.55,.8,pitch=.75); snd("thud_soft",35.75,.8,pitch=.7); snd("cloth",35.85,.6); snd("fist",36.0,.35,pitch=1.3); snd("wave",36.6,.5)
# ========== the vanaras: 9.1 the workshop, 10.45 one name ==========
def sit(g,t,x,y,z,rz):
    put(g,t,x,y,z-.52,rz)
    for k,s in(("L",-1),("R",1)): limb(g,"hip"+k,[(t,(1.55,-s*.42,0))]); limb(g,"kn"+k,[(t,(-1.95,0,0))])
VA=[vanara("VA%d"%i,"fur" if i%2 else "fur2",.86 if i<4 else .8) for i in range(6)]; WS=[(c5,c5b)]
wz=lambda x,y:bz(x,y)
for g,x,y_,rz,sd in((VA[0],WX-.62,-2.9,-.62,2),(VA[1],WX+.95,-2.2,.55,4),(VA[2],WX-1.75,-1.35,-.9,5)):
    sit(g,c5,x,y_,wz(x,y_),rz); fx,fy=x-.62*math.sin(rz),y_+.62*math.cos(rz); e,nm=rock("WR",.42,sd); e.location=(fx,fy,wz(fx,fy)+.17); e.rotation_euler=(0,0,rz+math.pi*0); visible(e,WS); visible(g["root"],WS)
    limb(g,"shR",[(c5+i*.17,(1.02+.14*(i%2),-.1,.1*(i%3-1))) for i in range(9)]); limb(g,"elR",[(c5+i*.17,(.55+.12*((i+1)%2),0,0)) for i in range(9)]); limb(g,"shL",[(c5,(.8,.1,0))]); limb(g,"elL",[(c5,(.7,0,0))]); limb(g,"head",[(c5,(-.25,0,0)),(10.4,(-.18,0,.1))])
    b=lathe("bowl",[(.03,0),(.10,.02),(.13,.07),(.12,.075),(.09,.03),(.01,.025)],"goldm",(x+.42*math.cos(rz),y_+.42*math.sin(rz),wz(x,y_)+.01)); bb=cyl("bp",(b.location.x,b.location.y,b.location.z+.052),.108,.012,"sindoor",bev=0); visible(b,WS); visible(bb,WS)
for g,(a,b),t0,sd in((VA[3],((WX+2.6,-.95),(WX-.4,-.75)),c5,6),(VA[4],((WX-3.4,-1.0),(WX-.9,-.55)),c5-.0,3)):
    walk(g,t0,c5b,a,b,wz(WX,-.85),arms=False,step="step_gravel" if sd==6 else None,vol=.5,seen=(c5,c5b)); visible(g["root"],WS)
    for k,s in(("L",-1),("R",1)): limb(g,"sh"+k,[(c5,(2.75,-s*.10,0))]); limb(g,"el"+k,[(c5,(.35,0,0))])
    e,nm=rock("CR",.46,sd); e.parent=g["root"]; e.location=(0,.10,2.18); e.rotation_euler=(0,0,math.pi/2 if sd==6 else -math.pi/2); visible(e,WS)
for i,(x,y_,s,sd) in enumerate(((WX+2.2,-3.1,.42,7),(WX+2.0,-2.5,.36,8),(WX+2.55,-2.6,.4,9),(WX+2.3,-2.75,.36,10),(WX-2.7,-2.6,.45,12))): e,_=rock("pi",s,sd,False); e.location=(x,y_,wz(x,y_)+(.55 if i==3 else .16)); e.rotation_euler=(0,0,i); visible(e,WS)
snd("stone",9.25,.45,pitch=.8); snd("pen",9.5,.4,dur=.4); snd("stone",9.95,.4,pitch=.9)
CX=WX+3.0; CZ=wz(CX,-1.6)+.36; SW,NW=rock("SW",.55,1); SW.location=(CX,-1.6,CZ); visible(SW,[(c5b,c6)])
nmm=mat("nameW",(.95,.20,.02),.55); M["nameW"]=nmm; N_,L_=nodes(nmm); out=next(n for n in N_ if n.type=="OUTPUT_MATERIAL"); src=out.inputs[0].links[0].from_socket; tc=N_.new("ShaderNodeTexCoord"); sp=N_.new("ShaderNodeSeparateXYZ"); L_(tc.outputs["Object"],sp.inputs[0]); lt=N_.new("ShaderNodeMath"); lt.operation="LESS_THAN"; L_(sp.outputs[0],lt.inputs[0]); tr=N_.new("ShaderNodeBsdfTransparent"); mx=N_.new("ShaderNodeMixShader"); L_(lt.outputs[0],mx.inputs[0]); L_(tr.outputs[0],mx.inputs[1]); L_(src,mx.inputs[2]); L_(mx.outputs[0],out.inputs[0])
for t,v in((c5b,-.72),(10.6,-.66),(11.75,.80),(12.1,.80)): lt.inputs[1].default_value=v; lt.inputs[1].keyframe_insert("default_value",frame=1+t*FPS)
linear_nodes(nmm.node_tree); me=NW.data.copy(); me.materials.clear(); me.materials.append(nmm); NW.data=me
HF_=hand("HF","fur",1.15,bangle=False); hf=HF_["root"]; showhand(HF_,[(c5b,c6)]); bend(HF_,[(c5b,.58),(c6,.58)],1.3,(.85,1.0,1.15,1.2))
brsh=empty("BRS"); parent([cyl("bh",(0,0,.13),.0075,.20,"bowm",r2=.005,n=16),lathe("bt",[(.001,0),(.008,.012),(.011,.030),(.008,.045)],"sindoor",n=16),cyl("bf",(0,0,.045),.0095,.018,"goldm",n=16)],brsh); visible(brsh,[(c5b,c6)])
n0=Vector((0,-math.cos(LEAN),math.sin(LEAN)))
for i in range(0,41):
    t=c5b+(c6-c5b)*i/40; u=max(0,min(1,(t-10.6)/1.15)); X=(-.66+1.42*u)*.55; Zu=(.17*math.sin(u*19)+.05)*.55; p=Vector((CX,-1.6,CZ))+n0*(.56*.55)+Vector((X,math.sin(LEAN)*Zu*1,math.cos(LEAN)*Zu))-Vector((0,0,.011)); lift=.10*max(0,(t-11.85)/.2); p+=n0*lift
    dd=Vector((.62+.05*math.sin(u*19),-.74,.16)).normalized(); brsh.location=p; brsh.rotation_euler=dd.to_track_quat('Z','Y').to_euler(); hf.location=p+dd*.115+Vector((.052,.0,.012)); hf.rotation_euler=(.10+.04*math.sin(u*19),-2.35,1.02); [o.keyframe_insert(k,frame=1+t*FPS) for o in(brsh,hf) for k in("location","rotation_euler")]
b=lathe("bowl",[(.03,0),(.12,.02),(.155,.085),(.145,.09),(.11,.035),(.01,.03)],"goldm",(CX+.42,-2.12,wz(CX,-2.1)+.01)); bb=cyl("bp",(CX+.42,-2.12,wz(CX,-2.1)+.066),.132,.012,"sindoor",bev=0); visible(b,[(c5b,c6)]); visible(bb,[(c5b,c6)])
for t in(10.62,10.95,11.30,11.6): snd("pen",t,.55,dur=.28,pitch=.8)
snd("wave",11.1,.4)
# 12.05 into the water, down, and up again
FX,FY=WX+4.2,2.1; FL,_=rock("FL",.62,2); visible(FL,[(c6,c7)])
for f in range(fr(c6),fr(c7)+2):
    t=(f-1)/FPS; a=t-c6; w=pw(FX,FY,t)
    if a<.42: z=1.75-1.65*(a/.42)**2; rx=-.5*(1-a/.42)
    else: b=a-.42; z=w+.13-.95*math.exp(-2.6*b)*math.sin(7.2*b+.02)*(1 if b<.45 else .55); rx=.22*math.exp(-1.6*b)*math.sin(8*b)
    FL.location=(FX,FY,z); FL.rotation_euler=(rx,.10*math.sin(a*4),.04); [FL.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
splash("SPF",FX,FY,c6+.40,[(c6,c7)],1.2); snd("splash_big",c6+.40,1.15,pitch=.75); snd("bubbles",12.95,.8,pitch=.8); snd("splash",13.1,.6,pitch=.8); snd("wave",13.4,.5); snd("drips",13.3,.4,dur=.7)
# 14.1 they build: vanaras run over the stones, two carry new ones
def run(g,t0,t1,k0,k1,side,hop=.16):
    """from floating stone to floating stone"""
    Q=[b for b in BR if (b[1]>0)==(side>0)]
    for f in range(fr(t0),fr(t1)+1):
        t=(f-1)/FPS; u=k0+(k1-k0)*(t-t0)/(t1-t0); i=int(min(len(Q)-2,max(0,math.floor(u)))); w=u-i; a,b=Q[i],Q[i+1]; za=pw(a[1],a[2],t)+.13+a[3]*.44; zb=pw(b[1],b[2],t)+.13+b[3]*.44; x=a[1]+(b[1]-a[1])*w; y_=a[2]+(b[2]-a[2])*w; pose(g,f,math.pi*u*1.0+.5,1.15,True); r=g["root"]; r.location=(x,y_,za+(zb-za)*w+hop*4*w*(1-w)*.8-.02); r.rotation_euler=(-.12,0,math.atan2(b[2]-a[2],b[1]-a[1])-math.pi/2 if k1>k0 else math.pi/2+math.atan2(b[2]-a[2],b[1]-a[1])); r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f)
VB=[vanara("VB%d"%i,"fur" if i%2 else "fur2",.84) for i in range(5)]
run(VB[0],c7,c8,2.0,7.6,1); run(VB[1],c7,c8,6.2,11.4,-1); run(VB[2],c7,c8,9.5,14,1); [visible(g["root"],[(c7,c8)]) for g in VB[:3]]
e,_=rock("cb",.42,4); e.parent=VB[0]["root"]; e.location=(0,.1,2.12); visible(e,[(c7,c8)])
for k,s in(("L",-1),("R",1)):
    for f in range(fr(c7),fr(c8)+1,12): VB[0]["sh"+k].rotation_euler=(2.75,-s*.1,0); VB[0]["el"+k].rotation_euler=(.35,0,0); [VB[0][n+k].keyframe_insert("rotation_euler",frame=f) for n in("sh","el")]
for t in(14.3,14.85,15.4,15.95,16.5): snd("stone",t,.35,pitch=1.1)
snd("splash",15.1,.35,pitch=.9); snd("seagull",16.2,.3); snd("wave",14.6,.5); snd("wave",16.7,.5,pitch=.9)
# 17.1 his name carries them: close, feet land on the stone
run(VB[3],c8-.2,c9,-.0,3.4,-1,.22); visible(VB[3]["root"],[(c8,c9)]); 
for t in(17.45,18.1,18.75): snd("stone",t,.8,pitch=.9); snd("splash",t+.05,.4,pitch=1.1)
snd("wave",17.9,.5)
# ========== hands ==========
HA=hand("HA","skinR",1.0); ha=HA["root"]; HP=[(c9,c10),(c11,c12),(c13,c14),(c21,49)]; showhand(HA,HP)
def hp(t,loc,rot): ha.location=loc; ha.rotation_euler=rot; [ha.keyframe_insert(p,frame=1+t*FPS) for p in("location","rotation_euler")]
# 19.3 and from my hand?
hp(c9,(-2.55,-1.7,1.02),(.35,.10,.15)); hp(20.15,(-2.55,-1.62,1.10),(.42,.06,.10)); bend(HA,[(c9,.55),(19.75,.12),(20.15,.10)]); snd("cloth",19.4,.5); snd("wave",19.7,.4)
# 22.6 he takes a stone from the wet sand
px,py=EX+.35,-.62; pz=bz(px,py); PK,_=rock("PK",.062,21,False); visible(PK,[(c11,c12),(c13,c14),(c21,46.95)]); PK.location=(px,py,pz+.030); PK.rotation_euler=(0,0,.3); [PK.keyframe_insert(p,frame=1+t*FPS) for t in(c11,23.12) for p in("location","rotation_euler")]
grip=(-math.pi*.98,0,.35)
hp(c11,(px+.05,py-.14,pz+.36),(-math.pi*.90,0,.35)); hp(23.02,(px+.028,py-.045,pz+.098),grip); hp(23.14,(px+.028,py-.045,pz+.098),grip); hp(c12-.05,(px+.03,py-.07,pz+.36),(-math.pi*.92,.1,.30)); bend(HA,[(c11,.16),(22.95,.24),(23.12,.62),(c12-.05,.64)],1.25)
PK.location=(px+.002,py-.025,pz+.292); PK.rotation_euler=(.15,.1,.3); [PK.keyframe_insert(p,frame=1+(c12-.05)*FPS) for p in("location","rotation_euler")]
snd("step_gravel",23.08,.8,pitch=1.2); snd("sprinkle",23.2,.4,dur=.45); snd("wave",22.7,.4)
# 26.2 he lets go
def hold_drop(t0,tf,te,x,y,z,sway,spin=1.0):
    """hand from above holds the stone, opens at tf, the stone falls out of the picture"""
    hp(t0,(x+.03,y-.07,z),(-math.pi*.95,0,.30)); hp(tf-.1,(x+.03,y-.07,z+sway),(-math.pi*.95,0,.30)); hp(te,(x+.03,y-.07,z+sway+.02),(-math.pi*.93,0,.30))
    for t,d in((t0,0),(tf-.1,sway)): PK.location=(x+.002,y-.025,z-.068+d); PK.rotation_euler=(.1,.1,.3); [PK.keyframe_insert(p,frame=1+t*FPS) for p in("location","rotation_euler")]
hold_drop(c13,27.12,c14-.05,EX+.1,.75,1.02,.02); bend(HA,[(c13,.62),(27.02,.62),(27.24,.14),(c14-.05,.08)],1.25)
for i in range(1,17): t=27.12+i/24; a=i/24; PK.location=(EX+.102,.725,1.02+.02-.068-4.6*a*a-.1*a); PK.rotation_euler=(.1+2*a,.1+a,.3); [PK.keyframe_insert(p,frame=1+t*FPS) for p in("location","rotation_euler")]
snd("cloth",26.3,.3); snd("stone",27.12,.35,pitch=1.4); snd("wave",26.6,.5)
splash("SPE",EX+.1,2.0,c14+.06,[(c14,c14b)],1.0); P2,_=rock("P2",.17,21,False); visible(P2,[(c14,c14+.10)]); keys(P2,"location",[(c14,(EX+.1,2.0,.42)),(c14+.09,(EX+.1,2.0,-.05))],kind="LINEAR"); snd("splash_big",c14+.06,1.8,pitch=.9)
# 37.3 every stone with his name begins to shine
for i in range(9): snd("chain" if False else "glass_light",37.7+i*.25,.22,pitch=.8+.05*i)
snd("wave",38.2,.6); snd("wave",39.6,.6,pitch=.9)
# 43.1 the last picture: it was not heavy. It only left his hand
hold_drop(c21,46.45,47.95,-.10,1.35,1.12,.03); bend(HA,[(c21,.62),(45.3,.60),(46.2,.50),(46.75,.12),(47.95,.05)],1.25)
keys(ha,"location",[(43.6,(-.07,1.28,1.12)),(44.3,(-.07,1.28,1.20)),(45.0,(-.07,1.28,1.13))]); 
for t,z in((43.6,1.052),(44.3,1.132),(45.0,1.062)): PK.location=(-.098,1.325,z); PK.keyframe_insert("location",frame=1+t*FPS)
for i in range(1,13): t=46.45+i/24; a=i/24; PK.location=(-.098,1.325,1.12+.03-.068-1.7*a*a-.12*a); PK.rotation_euler=(.1+a,.1+a*.6,.3); [PK.keyframe_insert(p,frame=1+t*FPS) for p in("location","rotation_euler")]
snd("cloth",43.7,.25); snd("wave",44.4,.5); snd("wave",45.9,.45,pitch=.85); snd("stone",46.4,.3,pitch=1.4); snd("splash",47.05,1.0,pitch=.8); snd("bubbles",47.35,.6,pitch=.7)
# ---------- small life ----------
def gull(x,y,z,t0,t1,dx,spans,s=1.0):
    e=empty("gu"); W=[]
    for k in(-1,1): w=empty("gw",(k*.03,0,0)); parent([plate("wp",[[(0,-.05),(k*.22,-.03),(k*.48,.05),(k*.30,.06),(0,.06)][::k]],.012,"signw",(0,0,0),.003)],w); W.append((k,w))
    parent([ball("gb",(0,0,0),.055,"signw",(.8,2.3,.8),16)]+[w for _,w in W],e); e.scale=(s,)*3; keys(e,"location",[(t0,(x,y,z)),(t1,(x+dx,y,z+.4))],kind="LINEAR"); e.rotation_euler[2]=-math.pi/2 if dx>0 else math.pi/2
    for f in range(fr(t0),fr(t1)+1,2):
        for k,w in W: w.rotation_euler[1]=-k*.55*math.sin(f*.55+x); w.keyframe_insert("rotation_euler",index=1,frame=f)
    visible(e,spans)
gull(-3.5,22,6.5,c1,c2,2.5,HOOK,1.6); gull(3,30,9,c4,c5,-7,[(c4,c5)],2); gull(-3,16,5.6,c7,c8,4,[(c7,c8)],1.6); gull(-1.5,14,5.4,c7,c8,5,[(c7,c8)],1.4); gull(EX+3,14,4.2,c12b,c13,-2.0,[(c12b,c13)],1.5); gull(EX-4,18,6,c3,c4,3,[(c3,c4)],1.5); gull(EX-3,20,6.2,c17,c18,5,[(c17,c18)],1.5)
# far away, by the fire, nobody looks
fx,fy=EX-3.35,-.95; m_("flame",(1,.45,.08),.5,Emission_Color=(1,.26,.02,1),Emission_Strength=2.6)
for i in range(4): f_=lathe("fl",[(.01,0),(.09,.08),(.07,.22),(.02,.40),(.002,.48)],"flame",(fx+.08*math.cos(i*1.6),fy+.08*math.sin(i*1.6),bz(fx,fy)+.05),n=14); [(setattr(f_,"scale",(1,1,.7+.4*q.random())),f_.keyframe_insert("scale",frame=fr(c10)+k*3)) for k in range(22)]; visible(f_,[(c10,c11)])
for i in range(5): o=cyl("lg",(fx+.12*math.cos(i*1.25),fy+.12*math.sin(i*1.25),bz(fx,fy)+.05),.03,.42,"bark",rot=(1.3,0,i*1.25+1.57)); visible(o,[(c10,c11)])
for i,(dx,dy,rz) in enumerate(((-.75,.25,-1.7),(.45,.75,2.6),(-.35,.9,3.4))): g=VA[5] if i==0 else VB[4] if i==1 else vanara("VC","fur",.8); sit(g,c10,fx+dx,fy+dy,bz(fx,fy),rz); arms(g,c10,(.7,0,0),(.8,0,0)); visible(g["root"],[(c10,c11)])
snd("fire",c10,.25,dur=2.3)
# only for those who look closely: a tail behind the rock
bigrock(EX+3.05,-1.3,.30,.62,31,[(c12b,c13)]); tt=tail([(EX+3.0,-.8,.3),(EX+2.86,-.8,.80),(EX+2.72,-.8,1.15),(EX+2.86,-.8,1.42),(EX+3.08,-.8,1.36),(EX+3.06,-.8,1.20)],.042,"skinH","TT"); visible(tt,[(c12b,c13)])
# ---------- light ----------
light("SUN","hook",(-7,-3.2,4.2),(0,0,0),4.6,(1,.74,.44),HOOK,angle=.03); light("SUN","hook2",(5,8,6),(0,0,0),1.2,(.7,.8,1),HOOK,angle=.2)
light("SUN","day",(-5,-6,7.5),(0,0,0),3.7,(1,.92,.80),DAY,angle=.03)
BACK=[(c3,c4),(c10,c14b),(c16,c19)]; light("SUN","eve",(-.6,11,3.3),(0,0,0),3.0,(1,.50,.20),BACK,angle=.03); light("SUN","evf",(-4,-8,6),(0,0,0),.55,(.55,.62,1),BACK,angle=.4)
light("SUN","shad",(-.9,-9,4.15),(0,0,0),5.0,(1,.60,.28),[(c15,c16)],angle=.02)
light("SUN","dusk",(-6,-3.0,3.0),(0,0,0),2.6,(1,.50,.26),DUSK,angle=.05); light("SUN","dusk2",(4,9,5),(0,0,0),1.0,(.45,.55,1),DUSK,angle=.2)
light("SUN","us",(-2.2,-2.6,8),(0,0,0),2.7,(.9,1,.94),UNDER,angle=.04); light("AREA","uf",(U-2.4,-3.2,2.6),(U,0,1.0),95,(1,.93,.82),UNDER,shape="DISK",size=2)
light("AREA","hl",(EX-.9,-.6,1.5),(EX+.1,.75,1.0),9,(1,.85,.72),[(c13,c14)],shape="DISK",size=.8); light("AREA","hl2",(-1.1,.2,1.7),(-.1,1.35,1.1),13,(1,.88,.76),[(c21,49)],shape="DISK",size=.8); light("AREA","hl3",(px-.8,py-.9,pz+.9),(px,py,pz),6,(1,.85,.72),[(c11,c12)],shape="DISK",size=.6)
m_("sund",(1,.6,.25),.5,Emission_Color=(1,.46,.12,1),Emission_Strength=1.9)
def disc(x,y,z,r,spans): o=ball("SUND",(x,y,z),r,"sund",seg=48); o.visible_shadow=False; o.visible_diffuse=False; visible(o,spans)
disc(EX+20,620,44,30,[(c3,c4)]); disc(EX+30,620,48,30,[(c10,c11)]); disc(EX-20,620,62,30,[(c12,c13)]); disc(EX-42,620,195,128,[(c16,c17)]); disc(EX-8,620,56,34,[(c17,c18)]); disc(EX-4,620,60,34,[(c18,c19)])
sky([(0,(1,.70,.42),(.13,.34,.70),1.0),(c2,(.010,.16,.27),(.35,.86,.92),.55),(c3,(1.0,.46,.16),(.13,.15,.40),.85),(c4,(.78,.87,.98),(.13,.37,.78),1.0),(c10,(1.0,.46,.16),(.13,.15,.40),.85),(c14b,(.010,.16,.27),(.35,.86,.92),.55),(c15,(1.0,.50,.20),(.16,.20,.46),.75),(c16,(1.0,.42,.13),(.16,.12,.34),.9),(c19,(1.0,.40,.20),(.05,.08,.28),.62),(c20,(.010,.16,.27),(.35,.86,.92),.55),(c21,(1.0,.40,.20),(.05,.08,.28),.62)])
for k in("sandU","reefU","stoneU","floatU","kelpU","corA","corB","fishA","fishB"): depth(M[k],(.012,.20,.32),.070,1.25 if k in("sandU","reefU","stoneU") else .5)
# ---------- camera ----------
za=bz(EX,-6)
shots([
 (c1,  (-.02,-1.75,.66),(.06,3.2,.42),          (.04,-1.35,.58),(.08,3.2,.32)),
 (c2,  (U+.25,-3.1,3.9),(U+.12,.2,4.9),         (U-.05,-2.35,1.75),(U,.1,1.75)),
 (c3,  (EX+.55,-5.4,1.0),(EX-.05,1,1.25),       (EX+.35,-4.6,1.1),(EX-.05,1,1.30)),
 (c4,  (0,96,9.5),(0,185,17),                    (-.4,14,3.2),(0,185,9.5)),
 (c5,  (WX-.45,-6.7,1.55),(WX+.05,-1.5,.72),    (WX+.15,-5.9,1.5),(WX+.05,-1.5,.78)),
 (c5b, (CX+.12,-3.35,CZ+.55),(CX+.03,-1.6,CZ+.04),(CX+.02,-3.05,CZ+.45),(CX+.02,-1.6,CZ+.05)),
 (c6,  (FX+.25,-1.25,1.05),(FX,2.1,.30),        (FX+.05,-.75,.85),(FX,2.1,.18)),
 (c7,  (2.1,-6.6,2.35),(.35,2.5,1.25),          (1.55,-5.6,2.45),(.10,4.5,1.30)),
 (c8,  (-1.75,-.55,1.05),(-.72,3.4,.80),         (-1.45,-.15,.95),(-.80,3.9,.80)),
 (c9,  (-2.75,-2.28,1.42),(-2.52,-1.5,1.08),    (-2.68,-2.18,1.40),(-2.52,-1.5,1.12)),
 (c10, (EX-2.0,-6.2,1.15),(EX-1.9,0,1.05),      (EX+.5,-5.6,1.15),(EX+.75,0,1.05)),
 (c11, (px-.10,py-.74,pz+.42),(px+.01,py,pz+.10),   (px-.05,py-.70,pz+.46),(px+.02,py,pz+.22)),
 (c12, (EX+.10,-3.35,1.62),(EX-.03,0,1.50),     (EX-.02,-2.95,1.62),(EX-.03,0,1.52)),
 (c12b,(EX+.9,-10.2,2.2),(EX+.9,2,1.2),         (EX+.9,-9.8,2.2),(EX+.9,2,1.2)),
 (c13, (EX-.10,.10,1.08),(EX+.09,.75,.95),      (EX-.06,.15,1.05),(EX+.09,.75,.92)),
 (c14, (EX-.1,-.35,.75),(EX+.1,2.0,.30),        (EX-.05,-.10,.70),(EX+.1,2.0,.34)),
 (c14b,(U+.75,-2.35,.80),(U,0,.95),             (U+.45,-2.0,.62),(U,0,.36)),
 (c15, (EX+.10,-6.75,3.1),(EX-.02,-2.7,.45),    (EX+.14,-6.6,3.15),(EX+.04,-2.7,.45)),
 (c16, (EX+.55,-9.3,bz(EX,-9.3)+.42),(EX,-5,1.85), (EX+.42,-8.9,bz(EX,-8.9)+.46),(EX,-5,1.90)),
 (c17, (EX+.15,-6.1,1.40),(EX-.02,0,1.22),      (EX-.08,-5.6,1.40),(EX-.02,0,1.25)),
 (c18, (EX-.10,-6.0,1.25),(EX-.06,-1.9,1.10),   (EX+.16,-4.6,1.10),(EX+.20,-1.9,.98)),
 (c19, (0,-1.6,1.9),(0,14,1.1),                  (0,8.5,2.5),(0,60,5.0)),
 (c20, (U+.9,-2.5,1.05),(U,0,.55),              (U+.35,-1.75,.62),(U,0,.36)),
 (c21, (-.42,.68,1.19),(-.08,1.4,1.06),         (-.26,.76,1.14),(-.06,1.4,1.05)),
],END)
cut_holds(CUTS_); S.render.resolution_x,S.render.resolution_y=720,1280
S.cycles.sample_clamp_direct=6
finish(END,{"LK":(LK,(-20,0,44)),"SEA":(LK,(-8,-60,-6))},exposure=.02)
