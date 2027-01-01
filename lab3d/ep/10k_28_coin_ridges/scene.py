"""TEST of Sculta props in the real pipeline (2027-01-01, not for posting): why coins have ridges. Sets: shop counter (x 0), silver stack (x ST), thief's bench (x BN, close-up copy x BK, ridged coin x BR), counter with the coin of today (x TD)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
from sculta3d import *
from mathutils import Matrix
PI=math.pi; END=20.35; CS="coin_set"
C1,C2,C3,C4,C5=3.38,5.54,9.02,11.69,13.70; ST,BN,BK,BR,TD=60,120,180,240,300
m_("silv",(.86,.87,.90),.24,Metallic=1); m_("silvf",(.95,.95,.96),.5,Metallic=1); m_("old",(.80,.78,.74),.33,Metallic=1); m_("oldf",(.93,.90,.84),.5,Metallic=1)
m_("nic",(.62,.62,.63),.3,Metallic=1); m_("nicf",(.85,.85,.86),.5,Metallic=1); m_("cop",(.78,.36,.20),.38,Metallic=1); m_("ste",(.42,.45,.50),.25,Metallic=1); m_("brz",(.55,.33,.12),.35,Metallic=1)
def big(n,a,b,ax):   # the coin is a giant here, so the wood grain must be bigger than in a room
    M[n]=wood(n,a,b,ax); [setattr(x.inputs["Scale"],"default_value",[v*.16 for v in x.inputs["Scale"].default_value]) for x in M[n].node_tree.nodes if x.type=="MAPPING"]
big("ctr",(.50,.27,.12),(.30,.15,.06),0); big("blk",(.56,.33,.16),(.38,.20,.09),0); big("wal",(.13,.26,.27),(.08,.18,.20),2); big("dkt",(.24,.12,.06),(.13,.06,.03),0)
ss=lambda t,a,b:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
def coin(body,m,e): return props(CS,body,m,e)+props(CS,["one","stars"],m+"f" if m!="nic" else "nicf",e)
# ---------- places ----------
def counter(x):
    box("ctr",(x,1.2,-.3),(16,9,.6),"ctr",.08)
    for i in range(11): box("pl",(x-7.5+1.5*i,5.6,4.5),(1.46,.2,12),"wal",.03)
    for z in(2.55,4.95): box("sh",(x+.2,5.0,z),(9.5,1.1,.16),"blk",.04)
    for i,(px,pz,r,h,m) in enumerate([(-3.4,2.63,.42,1.1,"brz"),(-2.3,2.63,.3,.7,"pot"),(2.6,2.63,.5,.9,"pot"),(3.7,2.63,.34,1.3,"brz"),(-3.0,5.03,.5,.8,"pot"),(-1.2,5.03,.35,1.1,"brz"),(1.4,5.03,.45,.9,"brz"),(3.2,5.03,.4,1.2,"pot")]): cyl("jar",(x+px,4.95,pz+h/2),r,h,m,r*.72)
    for sx in(-3.1,3.3):
        for k in range(4+(sx>0)*3): prop(CS,"smooth_coin","brz",loc=(x+sx+.05*(k%2),2.9,.12+.24*k))
    area("k",(x-5,-5,6),(x,0,1),(3,3),700,(1,.90,.76)); area("r",(x+5,-2,3.5),(x,0,1.2),(1.2,5),330,(.75,.9,1)); area("t",(x,1,7.5),(x,0,0),(4,3),330,(1,.95,.88)); area("e",(x-4.5,-8,1.5),(x,0,1.2),(.5,5),130,(1,1,1)); area("w",(x+1,.5,7),(x,5.5,3),(5,1),300,(1,.80,.55))
def bench(x):
    box("blk",(x-1.6,0,.75),(5.1,3.4,1.5),"blk",.07); box("tab",(x,0,-.1),(30,16,.2),"dkt",.02)
    for i in range(20): box("pl",(x-9,-9+1.5*i,5),(.2,1.46,14),"walnut",.03)
    cyl("dish",(x+2.15,0,.05),1.15,.08,"brz",n=64); bpy.ops.mesh.primitive_torus_add(major_radius=1.15,minor_radius=.07,major_segments=64,location=(x+2.15,0,.16)); o=bpy.context.object; o.data.materials.append(M["brz"]); smooth(o)
    q=random.Random(3)
    for i in range(9):
        o=prop(CS,"sliver1" if i%2 else "sliver2","old"); o.data.transform(Matrix.Translation(-sum((Vector(c) for c in o.bound_box),Vector())/8)); r=q.uniform(.1,.55); a=q.uniform(0,6.3); o.location=(x+2.15+r*math.cos(a),r*math.sin(a),.20+.035*i); o.rotation_euler=(q.uniform(-.14,.14),q.uniform(-.14,.14),q.uniform(0,6.3))
    for i,(a,b) in enumerate([(-3.2,.9),(-2.6,-1.1)]):
        for k in range(3+2*i): prop(CS,"smooth_coin","old",loc=(x+a+.04*(k%2),b,1.62+.24*k))
    area("k",(x+5,-5,6.5),(x,0,1.4),(2.5,2.5),760,(1,.80,.56)); area("f",(x+6,5,4),(x,0,1.4),(1.5,4),340,(.62,.8,1)); area("t",(x-3,2,7),(x,0,1.4),(3,3),340,(1,.86,.7))
world((.55,.65,.75),.35)
counter(0); counter(ST); counter(TD); bench(BN); bench(BK); bench(BR)
# ---------- 1 the trap snaps out of a smooth coin ----------
SNAP=.55; A=empty("A",(0,0,1.2)); coin(["smooth_coin"],"silv",A); ring=prop(CS,"ridge_ring","silv",A,smooth=20); snd("lever",SNAP+.06,1.5)
back=lambda u:1+2.9*(u-1)**3+1.9*(u-1)**2
def f1(t):
    u=back(min(1,(t-SNAP)/.22)) if t>SNAP else 0; s=.90+.10*u; ring.scale=(s,s,.5+.5*min(1,u))
    A.rotation_quaternion=(Matrix.Rotation(math.radians(44)+math.radians(20)*ss(t,0,C1),4,"Z")@Matrix.Rotation(PI/2,4,"X")).to_quaternion()
act([A,ring],0,C1,f1)
# ---------- 2 silver coins fall on a stack ----------
for i in range(5):
    e=empty("s",(ST,0,0)); coin(["smooth_coin"],"silv",e); T=C1+.18+.33*i; z=.12+.24*i; dx,dy=.07*math.cos(i*2.4),.07*math.sin(i*2.4)
    if i: snd("metal_light",T,1.0,pitch=.8)
    def f2(t,e=e,T=T,z=z,dx=dx,dy=dy,i=i):
        h=max(0,(T-t)) if i else 0; w=.10*math.exp(-9*(t-T))*abs(math.sin(22*(t-T))) if t>T and i else 0
        e.location=(ST+dx,dy,z+18*h*h+.25*w); e.rotation_quaternion=(Matrix.Rotation(i*.9+h*2,4,"Z")@Matrix.Rotation(w+.5*min(h,.5),4,"X")).to_quaternion()
    act([e],C1,C2-.06,f2)
# ---------- 3, 4, 5 the bench ----------
def knife(x):
    K=empty("K",(x+.96,0,4)); K.scale=(1.55,1,1); a=props(CS,["blade","edge"],"ste",K)+[prop(CS,"handle","walnut",K,smooth=60),prop(CS,"ferrule","brz",K,smooth=60)]
    for o in a[2:]: o.scale=(.68,1.05,1.05)
    return K
def kz(t,hits):
    c=min(hits,key=lambda c:abs(t-c+(.2 if t>c else 0))); up,dn=4.1,1.66
    if c-.34<t<=c: return up+(dn-up)*((t-c+.34)/.34)**2
    if t>c: return dn+(up-dn)*ss(t,c+.13,c+.55)
    return up+.12*math.sin((t-c)*5)
REST=.475
def fall(o,t,c,turn,undo):
    d=t-c; r=Matrix()
    if d>0:
        u=min(d,REST); ca,sa=math.cos(turn),math.sin(turn); p=Vector((1.06*ca,1.06*sa,0)); z=-max(0,-.35*u+5.25*u*u)
        r=Matrix.Translation(p+Vector((ca,sa,0))*2.2*u+Vector((0,0,z)))@Matrix.Rotation(u/REST*2*PI*.98,4,Vector((-sa,ca,0)))@Matrix.Translation(-p)
    o.matrix_basis=Matrix.Rotation(undo,4,"Z")@r
def chopsound(c): snd("wood_heavy",c,1.7); snd("metal_light",c+REST,1.0)
H1,H2=6.35,7.75; K=knife(BN); B=empty("B",(BN-.02,0,1.62)); coin(["smooth_cut"],"old",B); s1=prop(CS,"sliver1","old",B); s2=prop(CS,"sliver2","old",B); chopsound(H1); chopsound(H2)
def f3(t):
    z=-math.radians(40)*ss(t,6.85,7.25); K.location.z=kz(t,(H1,H2)); K.rotation_quaternion=Matrix.Rotation(PI/2,4,"Z").to_quaternion(); B.rotation_quaternion=Matrix.Rotation(z,4,"Z").to_quaternion(); fall(s1,t,H1,0,-z); fall(s2,t,H2,math.radians(40),0)
act([K,B,s1,s2],C2,C3-.06,f3)
B2=empty("B2",(BK-.02,0,1.62)); coin(["smooth_cut"],"old",B2)   # the clipped coin turns its whole side away: it still looks like a coin
def f4(t): B2.rotation_quaternion=Matrix.Rotation(math.radians(-50)+math.radians(-120)*ss(t,C3-.3,C4),4,"Z").to_quaternion()
act([B2],C3,C4-.06,f4); snd("coin",C3+.25,.8)
H3=12.25; K3=knife(BR); G=empty("G",(BR-.02,0,1.62)); coin(["ridged_cut"],"old",G); s3=prop(CS,"ridged_sliver","old",G,smooth=20); chopsound(H3)
def f5(t):
    z=-math.radians(34)*ss(t,12.65,13.25); K3.location.z=kz(t,(H3,)); K3.rotation_quaternion=Matrix.Rotation(PI/2,4,"Z").to_quaternion(); G.rotation_quaternion=Matrix.Rotation(z,4,"Z").to_quaternion(); fall(s3,t,H3,0,-z)
act([K3,G,s3],C4,C5-.06,f5)
# ---------- 6 the coin of today opens, and the trap snaps shut ----------
SP,JN=15.75,18.60; D=empty("D",(TD,0,1.2)); L=[empty("L%d"%i) for i in range(3)]; parent(L,D)
coin(["body_top","ridge_top"],"nic",L[0]); prop(CS,"core","cop",L[1],smooth=20); props(CS,["body_bot","ridge_bot"],"nic",L[2]); snd("metal",SP+.03,.9); snd("metal_ring",JN,1.1)
def f6(t):
    u=ss(t,SP,SP+.45)*(1-ss(t,JN-.16,JN)); L[0].location.z=.55*u; L[2].location.z=-.55*u
    D.rotation_quaternion=(Matrix.Rotation(math.radians(20)+math.radians(18)*ss(t,C5,SP)+math.radians(14)*ss(t,SP,JN-.3)+math.radians(12)*ss(t,JN,END),4,"Z")@Matrix.Rotation(PI/2,4,"X")).to_quaternion()
act([D]+L,C5,END,f6)
# ---------- camera ----------
cam.lens=41; cam.dof.aperture_fstop=.35
shots([(0,(0,-6.6,2.2),(0,0,1.0),(-.25,-5.1,1.9),(-.1,0,1.02)),
 (C1,(ST+2.2,-6.2,3.4),(ST,0,.75),(ST+1.3,-5.0,2.9),(ST,0,.75)),
 (C2,(BN+6.0,-4.7,4.7),(BN+.75,.05,1.15),(BN+5.3,-3.9,4.2),(BN+.75,.05,1.15)),
 (C3,(BK+4.2,-3.9,3.9),(BK+.2,-.1,1.35),(BK+3.5,-3.3,3.5),(BK+.1,-.1,1.4)),
 (C4,(BR+5.5,-4.1,4.3),(BR+.7,0,1.2),(BR+3.7,-3.2,2.9),(BR+.62,-.3,1.45)),
 (C5,(TD,-6.5,2.2),(TD,0,1.0),(TD+.2,-7.0,2.5),(TD,0,1.05)),
 (JN-.12,(TD+.1,-6.6,2.3),(TD,0,1.05),(TD-.25,-5.1,1.9),(TD-.1,0,1.05))],END)
finish(END,{"CUT":(G,(.98,0,.9)),"COP":(L[1],(0,1.2,0)),"NIC":(L[0],(0,1.2,.1))})
