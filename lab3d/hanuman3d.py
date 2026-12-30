"""hanuman3d (2026-12-30, mm_04_hanuman_pearls): Hanuman from behind with real fur and hands that grip, big furry hands for close pictures, pearls with physics, whole courts of men for nearly no memory.
from hanuman3d import *   (brings vanar3d, squirrel3d, myth3d, parts of mm_10)
hanu(name) = hanuman2 with fur; g["hR"], g["hL"] = hands for grip(h,[(t,0..1)]); use arms(g,..), rk(g["head"],..)     bighand(name,right,s) root h["root"], the hand shows fingers +y, palm +z
pearl(r) half(r) -> object / empty with a hollow shell, opening to +z     psim(objs,R,P0,V0,rel,t1,..) pearls that fall, bounce and push each other; returns the moments of the first hits
man(i,kind) -> (body mesh, head mesh): kinds stand, bow, fold; putman(name,meshes,loc,rz) -> (body, head) objects, the head turns"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from vanar3d import *
import myth3d,parts,squirrel3d
HA,HB=(.66,.30,.085),(.30,.10,.028)
_ac=lambda p,u:_l(HB,HA,u)
_l=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
furmat_("hfur"); bump(m_("hskin",(.30,.115,.050),.55,Subsurface_Weight=.10),60,.35,.003); m_("hnail",(.16,.07,.035),.30)
def _matof(o): return o.data.materials[0] if o.type in("MESH","META") and o.data.materials else None
def bighand(name,right=True,s=1.0,skin="hskin",furry=True,arm=True,n=2600,bangle=True):
    h=myth3d.hand(name,skin,1.0,left=right,bangle=bangle); e=h["root"]
    for o in h["all"]:
        if o.name.startswith("nail"): o.data.materials[0]=M["hnail" if furry else "nailm"]
    if furry:
        pr=sculpt(name+"px",[el((0,.012,0),.046,(1,1.25,.42)),el((0,-.045,0),.034,(1,1.4,.62)),el((0,-.10,0),.025,(1,1.8,1)),tb([(0,-.12,0),(0,-.19,0),(0,-.26,0)],[.0245,.0305,.0345])],"hfur",.004,3); pr.parent=e; paint(pr,_ac); fur(pr,int(n*2.2),.022,_ac,lambda p:(p.x*.3,1,-.25),"hfur",r=.00055,lift=.24,seed=3,jit=.20,skip=lambda p:(p.z>-.004 and p.y>-.10) or p.y>.050 or -.135<p.y<-.088); pr.hide_render=True; h["proxy"]=pr
        for o in h["all"]:
            if o.name.startswith("arm"):
                o.data.materials[0]=M["hfur"]; o.modifiers.clear(); paint(o,_ac)
                fur(o,int(n*13),.032,_ac,lambda p:(p.x*.4,p.y*.4,1),"hfur",r=.00075,lift=.26,seed=5,jit=.24,skip=lambda p:p.z<-.60)
    if not arm:
        for o in list(h["all"]):
            if o.name.startswith(("arm","bg")): h["all"].remove(o); [bpy.data.objects.remove(k) for k in reversed(kids(o))]
    e.scale=(s,)*3; return h
def hvis(h,spans):
    """visible for a big hand; the helper for the fur stays hidden"""
    visible(h["root"],spans)
    if "proxy" in h: p=h["proxy"]; p.animation_data_clear(); p.hide_render=True
def orient(o,fing,palm,t=None):
    """turns a hand so that the fingers look to fing and the palm to palm (world directions)"""
    y=Vector(fing).normalized(); z=Vector(palm); z=(z-y*z.dot(y)).normalized(); x=y.cross(z); o.rotation_mode="QUATERNION"; q=Matrix((x,y,z)).transposed().to_quaternion()
    if "lq" in o and q.dot(Quaternion(o["lq"]))<0: q.negate()
    o["lq"]=tuple(q); o.rotation_quaternion=q
    if t is not None: o.keyframe_insert("rotation_quaternion",frame=1+t*FPS)
from mathutils import Quaternion,noise,Euler
def hkeys(o,L):
    """[(t,(x,y,z),fingers,palm)]"""
    for t,p,f,m in L: o.location=p; o.keyframe_insert("location",frame=1+t*FPS); orient(o,f,m,t)
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.interpolation="SINE"; k.easing="EASE_IN_OUT"
def grip(h,L,thumb=.8,each=(1,1,1,1)): myth3d.bend(h,L,thumb,each)
def hanu(name="HN",tail_=None,dens=1.0,hands=True):
    g=hanuman2(name,("flat","flat"),dust=False,crown="low",tail_=tail_); e=g["root"]
    for k,s in(("L",-1),("R",1)):
        for o in list(g["wa"+k].children): bpy.data.objects.remove(o)
        h=bighand(name+"h"+k,s>0,1.10,arm=False,n=900); r=h["root"]; r.parent=g["wa"+k]; r.location=(0,0,-.088*1.10); r.rotation_euler=Matrix(((0,0,-s),(s,0,0),(0,-1,0))).to_euler(); g["h"+k]=h   # columns: x=(0,s,0) y=(0,0,-1) z=(-s,0,0)
    H=g["head"]
    for o in list(H.children):
        if _matof(o)==M["maneH"] and o.name.startswith("tb"): bpy.data.objects.remove(o)
    bc=lambda p,u:_l(_ac(p,u),(.86,.56,.27),.55*max(0,min(1,(p.y-.03)/.09))*max(0,1-abs(p.x)/.20))
    for o in list(kids(e)):
        if _matof(o)!=M["furH"]: continue
        b=o.name.split(".")[0]; o.data.materials[0]=M["hfur"]
        if o==g["torso"]: paint(o,bc); g["fur"]=fur(o,int(30000*dens),lambda p:.040-.014*max(0,min(1,p.y/.1)),bc,lambda p:(p.x*.6,-.12,-1),"hfur",r=.00105,lift=.26,seed=1,jit=.26)
        elif b in("ua","fa"): paint(o,_ac); fur(o,int((7000 if b=="ua" else 6000)*dens),.032,_ac,lambda p:(0,-.15,-1),"hfur",r=.0010,lift=.26,seed=7,jit=.24)
        elif b=="lg": paint(o,_ac); fur(o,int(5000*dens),.028,_ac,lambda p:(0,-.15,-1),"hfur",r=.0010,lift=.28,seed=11,jit=.26,skip=lambda p:p.z<-.41)
        elif b=="hd" and o.parent==H:
            mc=lambda p,u:_l((.13,.042,.012),(.42,.17,.045),u); paint(o,mc); fur(o,int(13000*dens),lambda p:(.062+.075*max(0,noise.noise(Vector((p.x*32,p.y*32,p.z*9))))) if p.y<.02 and p.z<.13 else .05 if p.y<.05 else .022,mc,lambda p:(p.x*1.3,-.55,-1),"hfur",r=.0012,lift=.42,seed=15,jit=.50,curl=1.2)
        else: paint(o,_ac)
    if tail_ is not False:
        t=g["tail"]; fur(t,int(9000*dens),.030,_ac,lambda p:(0,0,-1),"hfur",r=.0010,lift=.42,seed=21,jit=.30)
    return g
# ---------- pearls ----------
m_("pearl",(.90,.86,.80),.16,Coat_Weight=1.0,Sheen_Weight=.4,Emission_Color=(1,.88,.76,1),Emission_Strength=.10); m_("pearlP",(.90,.79,.74),.16,Coat_Weight=1.0,Sheen_Weight=.4,Emission_Color=(1,.80,.72,1),Emission_Strength=.10)
m_("nacre",(.50,.36,.29),.28,Coat_Weight=.6,Emission_Color=(1,.38,.06,1),Emission_Strength=0)
_P={}
def _pm(r,m,seg=28):
    k=(round(r,4),m)
    if k not in _P: o=ball("pm",(0,0,0),r,m,seg=seg); _P[k]=o.data; bpy.data.objects.remove(o)
    return _P[k]
def pearl(r=.016,m=None,name="prl"): return inst(name,_pm(r,m or "pearl"),(0,0,0))
def half(r=.03,m="pearl",name="hlf",seed=1,inner="nacre"):
    """one half of a broken hollow pearl, the opening looks to +z, broken edge"""
    k=("h",round(r,4),m,seed,inner)
    if k not in _P:
        q=random.Random(seed); n=44; ph=[q.uniform(0,6.3) for _ in range(3)]; ed=[.10*math.sin(3*a+ph[0])+.07*math.sin(7*a+ph[1])+.05*math.sin(13*a+ph[2]) for a in[2*PI*i/n for i in range(n)]]; v=[];f=[];mi=[]; J=12
        for rr,sgn in((r,1),(r*.86,-1)):
            for j in range(J+1):
                for i in range(n):
                    a=2*PI*i/n; th=(PI/2+ed[i]*.8)*j/J; v.append((rr*math.sin(th)*math.cos(a),rr*math.sin(th)*math.sin(a),-rr*math.cos(th)))
        o_=(J+1)*n
        for j in range(J):
            for i in range(n): i2=(i+1)%n; f.append((j*n+i,(j+1)*n+i,(j+1)*n+i2,j*n+i2)); mi.append(0); f.append((o_+j*n+i,o_+j*n+i2,o_+(j+1)*n+i2,o_+(j+1)*n+i)); mi.append(1)
        for i in range(n): i2=(i+1)%n; f.append((J*n+i,o_+J*n+i,o_+J*n+i2,J*n+i2)); mi.append(0)
        me=bpy.data.meshes.new("half"); me.from_pydata(v,[],f); me.update(); me.materials.append(M[m]); me.materials.append(M[inner])
        for p,x in zip(me.polygons,mi): p.material_index=x; p.use_smooth=True
        _P[k]=me
    return inst(name,_P[k],(0,0,0))
def psim(objs,R,P0,V0,rel,t1,floor=0,G=9.81,e=.50,roll=.8,walls=None,sub=6,seed=1,path=None,fixed=()):
    """physics of balls. P0,V0 at the moment of release rel[i]; before it the ball follows path(i,t) (or rests at P0). Keys on every picture. Returns [(second, i, speed)] of the hits on the floor"""
    n=len(objs); t0=min(rel); P=[Vector(p) for p in P0]; V=[Vector(v) for v in V0]; q=random.Random(seed); hits=[]; dt=1/FPS/sub
    f0=int(math.floor(t0*FPS)); f1=int(math.ceil(t1*FPS)); K_=[[] for _ in objs]
    for f in range(f0,f1+1):
        t=f/FPS
        for i in range(n): K_[i].append((f+1,tuple(path(i,t)) if path and t<rel[i] else tuple(P[i])))
        for s in range(sub):
            ts=t+s*dt; L=[i for i in range(n) if ts>=rel[i]]
            for i in L:
                V[i].z-=G*dt; P[i]+=V[i]*dt; z=floor+R[i]
                if P[i].z<z:
                    P[i].z=z
                    if V[i].z<-.35: hits.append((ts,i,-V[i].z)); V[i].z*=-e*q.uniform(.85,1.1); V[i].x+=q.uniform(-.05,.05); V[i].y+=q.uniform(-.05,.05); V[i].x*=.86; V[i].y*=.86
                    else: V[i].z=0; k=max(0,1-roll*dt); V[i].x*=k; V[i].y*=k
                if walls:
                    x0,x1,y0,y1=walls
                    if P[i].x<x0: P[i].x=x0; V[i].x=abs(V[i].x)*.5
                    if P[i].x>x1: P[i].x=x1; V[i].x=-abs(V[i].x)*.5
                    if P[i].y<y0: P[i].y=y0; V[i].y=abs(V[i].y)*.5
                    if P[i].y>y1: P[i].y=y1; V[i].y=-abs(V[i].y)*.5
            for fp,fr_,ft in fixed:   # things that lie there: (place, radius, from second)
                if ts>=ft:
                    for i in L:
                        d=P[i]-Vector(fp); m=R[i]+fr_
                        if 1e-6<d.length<m: u=d.normalized(); P[i]=Vector(fp)+u*m; w=V[i].dot(u); V[i]-=u*w*1.4 if w<0 else Vector((0,0,0))
            for a in range(len(L)):
                i=L[a]
                for b in range(a+1,len(L)):
                    j=L[b]; d=P[i]-P[j]; m=R[i]+R[j]
                    if abs(d.x)<m and abs(d.y)<m and abs(d.z)<m:
                        l=d.length
                        if 1e-6<l<m: u=d/l; P[i]+=u*(m-l)*.5; P[j]-=u*(m-l)*.5; w=(V[i]-V[j]).dot(u); (V.__setitem__(i,V[i]-u*w*.75),V.__setitem__(j,V[j]+u*w*.75)) if w<0 else 0
    for o,L in zip(objs,K_):
        for f,p in L: o.location=p; o.keyframe_insert("location",frame=f)
        lin(o,"location")
    return hits
def hitsound(hits,names=("glass_light","dice"),gap=.085,vol=.7,seen=None,pitch=1.25,most=14):
    """the sound of pearls on stone, not more than the ear can follow"""
    last=-9; c=0
    for t,i,v in sorted(hits):
        if t-last<gap or c>=most or(seen and not seen[0]<=t<seen[1]-.03) or v<.5: continue
        snd(names[c%len(names)],t,round(min(vol,vol*(.35+v*.28)),2),pitch=round(pitch+.12*((i*7)%5-2)/2,2)); last=t; c+=1; gap*=1.10
def fly(o,t0,p0,v,G,floor,r,rest,t1=None,spin_=(9,5,3),n2=1):
    """a half pearl: flies, bounces n2 times, lies down turned to rest (euler). Returns the moments of the hits"""
    o.rotation_mode="QUATERNION"; p=Vector(p0); v=Vector(v); t=t0; H=[]; R0=o.rotation_quaternion.copy(); q1=Euler(rest).to_quaternion(); segs=[]
    for b in range(n2+1): z=floor+r; T=(v.z+math.sqrt(max(0,v.z*v.z+2*G*(p.z-z))))/G; segs.append((t,p.copy(),v.copy(),T)); p=p+v*T+Vector((0,0,-G/2*T*T)); t+=T; H.append(t); v=Vector((v.x*.55,v.y*.55,abs(v.z-G*T)*.36))
    TT=H[-1]-t0
    for a,(ts,ps,vs,T) in enumerate(segs):
        m=max(2,int(T*FPS))
        for k in range(m+(a==len(segs)-1)):
            u=k/m; tt=u*T; x=(ts+tt-t0)/TT; o.location=ps+vs*tt+Vector((0,0,-G/2*tt*tt)); w=(1-x)**1.5; o.rotation_quaternion=Euler((spin_[0]*w,spin_[1]*w,spin_[2]*w)).to_quaternion()@q1; o.keyframe_insert("location",frame=1+(ts+tt)*FPS); o.keyframe_insert("rotation_quaternion",frame=1+(ts+tt)*FPS)
    lin(o); return H
# ---------- the court ----------
_M={}
ARM={"stand":((-.10,.24,1.05),(.12,.25,1.10)),"fold":((-.022,.27,1.30),(.022,.27,1.30)),"side":((-.27,.06,.84),(.27,.06,.84)),"chin":((-.10,.20,1.06),(.04,.17,1.44))}
def man(i,kind="stand",laugh=False):
    if (i,kind,laugh) not in _M:
        g=courtier("mn",i,laugh); a,b=ARM[kind]; A_,B_=ik("L",a),ik("R",b)
        for k,x in(("L",A_),("R",B_)): g["sh"+k].rotation_euler=x[0]; g["el"+k].rotation_euler=(x[1],0,0)
        H=g["head"]; H.parent=None; H.location=(0,0,0); hm=bake("mnH",H); bm_=bake("mnB",g["root"]); _M[i,kind,laugh]=(bm_,hm)
    return _M[i,kind,laugh]
def putman(name,m,loc,rz,s=1.0):
    b=inst(name+"b",m[0],loc,rz,s); h=inst(name+"h",m[1],(0,0,1.55)); h.parent=b; return b,h
