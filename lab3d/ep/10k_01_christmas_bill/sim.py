"""Physics of the falling presents, run ONCE; result = motion.npz (committed), so every machine renders the same movement.
House: x -2.2..2.2, y -1.5..1.5, room z 0..2.6, attic floor 2.72, ridge 4.9."""
import bpy,random,math,numpy as np
from mathutils import Vector,Euler
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=24; C=S.collection
END=12.8; N=int(END*24)+1; S.frame_start=1; S.frame_end=N
fr=lambda t:int(round(t*24))+1
bpy.ops.rigidbody.world_add(); W=S.rigidbody_world; W.substeps_per_frame=14; W.solver_iterations=20; W.point_cache.frame_start=1; W.point_cache.frame_end=N
W.collection=bpy.data.collections.new("rb"); 
def bx(name,loc,dim,rot=(0,0,0)):
    x,y,z=[d/2 for d in dim]; v=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=bpy.data.objects.new(name,me); C.objects.link(o); W.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; return o
def groups(o,g):
    o.rigid_body.collision_collections=[i in g for i in range(20)]
def wall(name,loc,dim,g,rot=(0,0,0),gone=None):
    o=bx(name,loc,dim,rot); r=o.rigid_body; r.type="PASSIVE"; r.collision_shape="BOX"; r.friction=.7; r.restitution=.05; r.use_margin=True; r.collision_margin=.005; groups(o,g)
    if gone:
        r.kinematic=True; o.keyframe_insert("location",frame=fr(gone)-1); o.location=(loc[0],loc[1],loc[2]+300); o.keyframe_insert("location",frame=fr(gone))
        for l in o.animation_data.action.layers:
            for s in l.strips:
                for cb in s.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points: k.interpolation="CONSTANT"
    return o
# groups: 0 room boxes, 1 attic + fountain boxes
wall("ground",(0,0,-.5),(60,60,1),(0,1))
for s in(-1,1): wall("side",(s*2.7,0,1.36),(1.0,3.3,2.72),(0,1)); wall("sideup",(s*2.7,0,5),(1.0,3.3,5),(0,))
wall("back",(0,2.0,2.4),(4.6,1.0,4.8),(0,)); wall("back2",(0,1.6,1.36),(4.6,.2,2.72),(1,)); wall("pane",(0,-1.95,3),(4.6,.9,6),(0,)); wall("attic",(0,0,2.66),(4.5,3.1,.12),(1,))
BURST=9.25; a=math.atan2(2.18,2.35)
for s in(-1,1): wall("roof",(s*1.25,0,4.15),(3.4,3.4,.4),(1,),(0,s*a,0),BURST)
wall("apane",(0,-2.0,3.7),(4.6,1,2.3),(1,),gone=BURST); wall("aback",(0,2.0,3.7),(4.6,1,2.3),(1,),gone=BURST)
# the tree: narrow stack of boxes
for z,w in((.35,1.05),(.95,.75),(1.55,.40)): wall("tree",(-.85,.55,z),(w,w,.6),(0,))
wall("guard",(0,-4.2,.9),(14,.6,1.8),(1,))   # keeps the ground in front free for the number
B=[]
def present(t,loc,sz,v,g,rot=None):
    i=len(B); o=bx("p%03d"%i,(0,0,0),(1,1,1)); o.scale=sz; r=o.rigid_body; r.type="ACTIVE"; r.collision_shape="BOX"; r.mass=max(.3,sz[0]*sz[1]*sz[2]*20); r.friction=.55; r.restitution=.12; r.use_margin=True; r.collision_margin=.004; r.linear_damping=.04; r.angular_damping=.15; groups(o,(g,))
    rot=rot or (random.uniform(-.25,.25),random.uniform(-.25,.25),random.uniform(-3,3)); f=fr(t); o.rotation_euler=rot
    p=Vector(loc); d=Vector(v)/24
    if f>4:   # comes in on a straight line with its own speed (a sudden jump would give it a wild speed), then physics takes over
        r.kinematic=True; r.keyframe_insert("kinematic",frame=1)
        for ff in(1,f): o.location=p-d*(f-ff); o.keyframe_insert("location",frame=ff)
        for fc in [fc for l in o.animation_data.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]:
            if fc.data_path=="location":
                for k in fc.keyframe_points: k.interpolation="LINEAR"
        r.kinematic=False; r.keyframe_insert("kinematic",frame=f)
    else: o.location=p; r.kinematic=False; r.keyframe_insert("kinematic",frame=1)
    B.append((o,f-1 if f>4 else 1,sz,g)); return o
def size(lo,hi):
    a=random.uniform(lo,hi); return (a*random.uniform(.85,1.2),a*random.uniform(.85,1.15),a*random.uniform(.6,1.0))
# one Christmas: four presents
for loc,sz,rz in(((-.42,-.55,.75),(.50,.46,.38),.25),((.28,-.30,1.15),(.40,.40,.46),-.35),((-1.10,-.62,1.35),(.44,.40,.30),-.2),((-.32,-.60,1.62),(.30,.28,.24),.6)): present(0,loc,sz,(0,0,0),0,(.06,-.05,rz))
# every year: the room
n=44
for i in range(n):
    u=(i+.5)/n; t=2.95+3.05*(u**.62); present(t,(random.uniform(-1.75,1.75),random.uniform(-1.05,1.05),3.25),size(.36,.60),(0,0,-2.5),0)
n=57
for i in range(n):
    t=6.02+1.45*(i+.5)/n; q=i%6; present(t,(-1.7+.68*q+random.uniform(-.1,.1),(-.95,.0,.95)[(i*2+i//6)%3]+random.uniform(-.1,.1),3.4+.35*(i%2)),size(.50,.76),(0,0,-6),0)
# the attic
A=[]
n=40
for i in range(n):
    t=7.68+1.30*(i+.5)/n; q=(-1,1,0)[i%3]; o=present(t,(q*.42,(-.95,-.3,.4,1.0)[i%4],4.0-abs(q)*.25),size(.38,.60),(q*2.2,0,-3.5),1); A.append(o)
# the fountain through the roof
n=112
for i in range(n):
    t=9.24+1.95*(i+.5)/n; q=(-1.3,.65,-.65,1.3,0)[i%5]; w=random.uniform; k=1-.28*(i/n)
    present(t,(q+w(-.08,.08),(-.75,.0,.75)[(i//5)%3]+w(-.12,.12),2.75),size(.42,.68),(q*.9+w(-1.1,1.1),w(-1.1,.9),w(6.6,9.8)*k),1)
# bake, frame by frame; the attic boxes get their kick when the roof opens
P=np.zeros((N,len(B),3),np.float32); Q=np.zeros((N,len(B),4),np.float32); fb=fr(BURST)
for f in range(1,N+1):
    S.frame_set(f); dg=bpy.context.evaluated_depsgraph_get()
    for j,(o,_,_,_) in enumerate(B): m=o.evaluated_get(dg).matrix_world; P[f-1,j]=m.translation; q=m.to_quaternion(); Q[f-1,j]=(q.w,q.x,q.y,q.z)
for j in range(len(B)):
    for f in range(1,N):
        if np.dot(Q[f,j],Q[f-1,j])<0: Q[f,j]*=-1
np.savez_compressed("motion.npz",P=P,Q=Q,start=np.array([b[1] for b in B]),size=np.array([b[2] for b in B],np.float32),group=np.array([b[3] for b in B]))
print("boxes",len(B)); 
for t in(1,2.8,6,7.5,9.2,10.4,12.6):
    f=fr(t)-1; g=np.array([b[3] for b in B]); al=np.array([b[1]<=f for b in B]); 
    for h in(0,1):
        z=P[f][(g==h)&al]; 
        if len(z): print(t,h,len(z),"top",z[:,2].max().round(2),"x",z[:,0].min().round(1),z[:,0].max().round(1),"y",z[:,1].min().round(1),z[:,1].max().round(1),"minz",z[:,2].min().round(2))
print("speed frame3",P[4,0]-P[3,0],P[0,0],P[12,0])
