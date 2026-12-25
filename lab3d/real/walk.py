"""a walk without sliding feet for the MPFB game_engine rig (people face -Y and walk towards -Y in their own space)"""
import bpy,math
from mathutils import Quaternion,Vector,Matrix
X,Y,Z=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))
class Body:
    def __init__(s,rig):
        s.r=rig; s.b=rig.data.bones; s.k=rig.scale[0]
        for p in rig.pose.bones: p.rotation_mode="QUATERNION"
        h=lambda n:s.b[n].head_local.copy()
        s.hip,s.knee,s.ank=h("thigh_l"),h("calf_l"),h("foot_l"); s.L1=(Vector((0,s.knee.y-s.hip.y,s.knee.z-s.hip.z))).length; s.L2=(Vector((0,s.ank.y-s.knee.y,s.ank.z-s.knee.z))).length
        a=lambda v:math.atan2(v.y,-v.z)      # angle about X of a downward vector
        s.a1=a(s.knee-s.hip); s.a2=a(s.ank-s.knee)
        for sd in "lr":      # which way the palm looks, measured on the hand itself
            d=lambda n:(s.b[n].tail_local-s.b[n].head_local).normalized()
            a=d("middle_01_"+sd); p=d("middle_03_"+sd)-a; p=(p-a*p.dot(a)).normalized(); s.__dict__["curlax_"+sd]=a.cross(p).normalized(); s.__dict__["arm_"+sd]=(s.b["hand_"+sd].head_local-s.b["lowerarm_"+sd].head_local).normalized()
            if s.__dict__.get("say",1): print("PALM",sd,[round(q,2) for q in p],"finger",[round(q,2) for q in a])
    def curl(s,side,g,f=1):
        ax=s.__dict__["curlax_"+side]
        for fi in("index","middle","ring","pinky"):
            for j in(1,2,3): s.rot(f"{fi}_0{j}_{side}",f,(ax,g*(.8 if j==1 else 1)))
        s.rot("thumb_02_"+side,f,(ax,g*.35)); s.rot("thumb_03_"+side,f,(ax,g*.4))
    def tw(s,side): return (s.__dict__["arm_"+side],(1 if side=="l" else -1))
    def rot(s,n,f,*ops):
        """ops = (axis, degrees) in armature space, applied one after another; keyed at frame f"""
        q=Quaternion()
        for ax,d in ops: q=Quaternion(ax,math.radians(d)) @ q
        B=s.b[n].matrix_local.to_quaternion(); p=s.r.pose.bones[n]; q=B.inverted() @ q @ B
        if p.rotation_quaternion.dot(q)<0: q=-q
        p.rotation_quaternion=q; p.keyframe_insert("rotation_quaternion",frame=f)
    def legs(s,side,f,fy,fz,pitch,drop,spread):
        """ankle at fy (metres in front of the hip) and fz (above its rest height)"""
        H=s.hip.z-drop; t=Vector((0,-fy,s.ank.z+fz-H)); d=min(t.length,(s.L1+s.L2)*.9985); base=math.atan2(t.y,-t.z)
        c1=math.acos(max(-1,min(1,(s.L1**2+d*d-s.L2**2)/(2*s.L1*d)))); ck=math.acos(max(-1,min(1,(s.L1**2+s.L2**2-d*d)/(2*s.L1*s.L2))))
        th=base-c1; sh=th+(math.pi-ck)      # thigh forward (towards -Y = negative), shin back
        sg=1 if side=="l" else -1; A=math.degrees(th-s.a1); K=math.degrees(sh-s.a2)-A
        s.rot("thigh_"+side,f,(X,A),(Y,sg*spread)); s.rot("calf_"+side,f,(X,K)); s.rot("foot_"+side,f,(X,-(A+K)+pitch))
def walk(rig,frames,speed=1.25,phase=0.0,fps=24,arms="swing",lean=3,step=.66,y0=0,x0=0,face=0,spread=4,stoop=0,amp=1.0):
    """face: 0 = towards -Y, 180 = towards +Y"""
    o=Body(rig); T=2*step/speed; st=.62; sgn=-1 if face==0 else 1; rig.rotation_euler=(0,0,math.radians(face)); half=st*2*step/2
    for f in range(1,frames+1):
        t=(f-1)/fps; c=t/T+phase; dist=speed*t; bob=.018*math.cos(4*math.pi*(c-.06)); rig.location=(x0,y0+sgn*dist,0)
        drop=.035-bob*.6; pb=rig.pose.bones["pelvis"]; pb.location=o.b["pelvis"].matrix_local.to_3x3().inverted() @ Vector((.016*math.sin(2*math.pi*(c+.05)),0,-drop)); pb.keyframe_insert("location",frame=f); rig.keyframe_insert("location",frame=f)
        for side,off in(("l",0),("r",.5)):
            u=(c+off)%1
            if u<st:
                k=u/st; fy=half-2*half*k; fz=0; pitch=(16*(1-k/.14) if k<.14 else 0) if k<.62 else -34*((k-.62)/.38)**1.6      # + = toes up
                if k>.62: fz=.085*((k-.62)/.38)**1.6
                if k<.14: fz=.012*(1-k/.14)
            else:
                k=(u-st)/(1-st); e=k*k*(3-2*k); fy=-half+2*half*e; fz=.085*(1-k)**1.5+.075*math.sin(math.pi*min(1,k*1.05))**1.2*(1-.4*k)+.012*k; pitch=-34+ (34+16)*min(1,k*1.35)
            o.legs(side,f,fy-0.0,fz,-pitch,drop,-spread)
        w=math.sin(2*math.pi*(c-.02)); 
        o.rot("pelvis",f,(Z,5*w*amp),(Y,1.6*math.sin(2*math.pi*c))); o.rot("spine_01",f,(X,lean*.5+stoop*.3),(Z,-5*w*amp)); o.rot("spine_02",f,(X,lean*.5+stoop*.3),(Z,-3.5*w*amp)); o.rot("spine_03",f,(X,stoop*.4),(Z,-2.5*w*amp))
        o.rot("neck_01",f,(X,-stoop*.45-lean*.4)); o.rot("head",f,(X,-stoop*.4-lean*.4),(Z,3*w))
        for side,sg in(("l",1),("r",-1)):
            s_=w*sg
            if arms=="swing": o.rot("upperarm_"+side,f,(Y,sg*46),(X,(20*s_-2)*amp)); o.rot("lowerarm_"+side,f,(o.tw(side)[0],35*sg),(X,-(16+11*max(0,-s_)))); o.rot("hand_"+side,f,(o.tw(side)[0],35*sg))
            elif arms=="push": o.rot("clavicle_"+side,f,(Z,-sg*4)); o.rot("upperarm_"+side,f,(Y,sg*44),(X,-28+1.2*w)); o.rot("lowerarm_"+side,f,(X,-38-1.2*w)); o.rot("hand_"+side,f,(X,10))
            elif arms=="carry": o.rot("upperarm_"+side,f,(Y,sg*46),(X,-22+2*w)); o.rot("lowerarm_"+side,f,(Z,-sg*22),(X,-78))
            if f==1: o.curl(side,72 if arms=="push" else 24)
    for fc in [fc for l in rig.animation_data.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]:
        for k in fc.keyframe_points: k.interpolation="LINEAR"
def stand(rig,frames,x0,y0,face,seed=0,look=0,arms="rest",fps=24):
    import random; r=random.Random(seed); o=Body(rig); rig.location=(x0,y0,0); rig.rotation_euler=(0,0,math.radians(face)); p=r.random()*6; sw=r.uniform(.8,1.3)
    for f in range(1,frames+1,3):
        t=(f-1)/fps; w=math.sin(t*sw+p); pb=rig.pose.bones["pelvis"]; pb.location=o.b["pelvis"].matrix_local.to_3x3().inverted() @ Vector((.02*w,0,-.012)); pb.keyframe_insert("location",frame=f)
        for side in "lr": o.legs(side,f,.03*(1 if side=="l" else -1),0,0,.012,-4)
        o.rot("spine_01",f,(Y,-1.2*w)); o.rot("spine_03",f,(X,1.2*math.sin(t*1.7+p)+4)); o.rot("head",f,(X,3),(Z,look+7*math.sin(t*.55+p))); o.rot("neck_01",f,(Z,look*.5))
        for side,sg in(("l",1),("r",-1)):
            if arms=="carry": o.rot("upperarm_"+side,f,(Y,sg*46),(X,-18+w)); o.rot("lowerarm_"+side,f,(Z,-sg*24),(X,-80))
            else: o.rot("upperarm_"+side,f,(Y,sg*(46+w)),(X,-3+2*w)); o.rot("lowerarm_"+side,f,(o.tw(side)[0],35*sg),(X,-14)); o.rot("hand_"+side,f,(o.tw(side)[0],35*sg))
            if f==1: o.curl(side,22)
