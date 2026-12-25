"""acting for the MPFB game_engine rig: one pose per frame from simple numbers. People face -Y in their own space."""
import bpy,math
from mathutils import Vector,Quaternion
from walk import Body,X,Y,Z
def ez(a,b,t0,t1,t):
    k=max(0,min(1,(t-t0)/(t1-t0))); k=k*k*(3-2*k); return a+(b-a)*k
def tr(t,*keys):
    """soft track: tr(t,(0,1),(1.2,5)) -> value"""
    if t<=keys[0][0]: return keys[0][1]
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if t<=b: return ez(x,y,a,b,t)
    return keys[-1][1]
class Actor(Body):
    def __init__(s,rig,ground=.05): super().__init__(rig); s.g=ground; s.ik={}
    def fist(s,side,g,f=1):
        sg=1 if side=="l" else -1
        for fi in("index","middle","ring","pinky"):
            for j in(1,2,3): s.rot(f"{fi}_0{j}_{side}",f,(Y,sg*g*(.75 if j==1 else 1)))
        s.rot("thumb_02_"+side,f,(Z,-sg*g*.3))
    def pose(s,f,x,y,face=0,z=None,drop=.02,hip=0,sway=0,feet=((.08,0,0),(-.08,0,0)),bend=(0,0,0),twist=0,side=0,neck=0,head=(0,0,0),armL=None,armR=None,spread=3):
        """hip: metres forward; feet: (forward,up,toes down in degrees) left,right; bend: spine 1,2,3; head: pitch,yaw,roll; arm: (down,forward,elbow,inward)"""
        r=s.r; r.location=(x,y,s.g if z is None else z); r.rotation_euler=(0,0,math.radians(face)); r.keyframe_insert("location",frame=f); r.keyframe_insert("rotation_euler",frame=f)
        pb=r.pose.bones["pelvis"]; pb.location=s.b["pelvis"].matrix_local.to_3x3().inverted()@Vector((sway,-hip,-drop)); pb.keyframe_insert("location",frame=f); s.rot("pelvis",f,(Z,0))
        for sd,(fy,fz,p) in zip("lr",feet): s.legs(sd,f,fy-hip,fz,p,drop,-spread)
        for n,b,k in zip(("spine_01","spine_02","spine_03"),bend,(.3,.35,.35)): s.rot(n,f,(X,b),(Y,side*k),(Z,twist*k))
        s.rot("neck_01",f,(X,neck),(Z,head[1]*.35)); s.rot("head",f,(X,head[0]),(Y,head[2]),(Z,head[1]*.65))
        for sd,a in(("l",armL),("r",armR)):
            sg=1 if sd=="l" else -1; d,fw,el,inn=a or(41,-2,-14,0); s.rot("upperarm_"+sd,f,(Y,sg*d),(X,-fw)); s.rot("lowerarm_"+sd,f,(Z,-sg*inn),(X,el))
    def grip(s,side,target):
        """hand follows an empty (keep the arm bent in pose())"""
        c=s.r.pose.bones["lowerarm_"+side].constraints.new("IK"); c.target=target; c.chain_count=2; c.iterations=60; s.ik[side]=c; return c
    def hold(s,side,f,v): c=s.ik[side]; c.influence=v; c.keyframe_insert("influence",frame=f)
    def run(s,f,t,x,y,face,speed=3.7,phase=0,armR=None,look=0,T=.62):
        c=t/T+phase; st=.34; feet=[]; bob=.045*math.cos(4*math.pi*(c-.17)); sp=speed*T
        for off in(0,.5):
            u=(c+off)%1
            if u<st: k=u/st; feet.append((.36-sp*st*k,.02*(1-k)+.10*max(0,(k-.6)/.4)**1.5,-6+46*max(0,(k-.45)/.55)))
            else:
                k=(u-st)/(1-st); a=.36-sp*st; e=k*k*(3-2*k); feet.append((a+(.36-a)*e,.10+.40*math.sin(math.pi*min(1,k**.8))-.08*k,40-52*k))
        w=math.sin(2*math.pi*(c+.08)); L=(38,34*w+4,-88,18); R=armR(w) if armR else(38,-34*w+4,-88,18)
        s.pose(f,x,y,face,drop=.075-bob,hip=.03,feet=feet,bend=(7,7,5),twist=-14*w,neck=-6,head=(-7,look,0),armL=L,armR=R)
def cutkeys(ids,cuts):
    """no smear over a cut: the last picture before a cut keeps its value"""
    for o in ids:
        ad=getattr(o,"animation_data",None)
        if not ad or not ad.action: continue
        for l in ad.action.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points:
                            k.interpolation="CONSTANT" if round(k.co.x) in cuts else "LINEAR"
