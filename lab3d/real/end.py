"""10KF 11, 40.90 to 46.30 s: the thief walks away with the only thing worth stealing."""
import re
s=open("/home/user/real/thief.py").read()
# same street, same thief, same people: only his part, the money and the camera are new
s=s.replace("CUT=[0,2.5,4.05,4.75,5.70]","CUT=[0,2.62]").replace("(14,24,40)","(15.5,24,40)")
a=s.index("runfr=[]"); b=s.index("# ---------- the money: 48 bundles"); c=s.index("# a heap that was already full"); d=s.index("# loose notes: out of the case"); e=s.index("# notes sticking out"); g=s.index("# ---------- people in the street"); h=s.index("SH=[("); k=s.index("for f in range(1,N+1):",h)
act_='''smile=th.data.shape_keys.key_blocks.get("mouth_corner_puller"); o=walk.walk(tr_,N,speed=1.18,x0=-2.05,y0=5.6,face=180,phase=.1,stoop=0) ; V_=1.18
for sd,g_ in(("l",40),("r",72)): T.fist(sd,g_)
for f in range(1,N+1):
    t=(f-1)/FPS
    if shot(f)==0:      # he looks round at the money, then straight ahead, and smiles
        T.rot("neck_01",f,(act.X,2),(act.Z,.35*tr(t,(0,20),(.55,52),(1.3,50),(1.9,0)))); T.rot("head",f,(act.X,tr(t,(0,2),(.6,12),(1.4,12),(1.9,-2))),(act.Z,.65*tr(t,(0,20),(.55,52),(1.3,50),(1.9,0)))); smile.value=.4
    else: T.rot("neck_01",f,(act.X,2)); T.rot("head",f,(act.X,-2),(act.Z,tr(t-CUT[1],(0,14),(.9,0),(1.5,-6)))); smile.value=tr(t-CUT[1],(.5,.15),(1.6,1.0))
    smile.keyframe_insert("value",frame=f); d_=1.18*t
    if shot(f)==0: loc,fc=(DX+.72,DY+1.05+d_,.03),180
    else: loc,fc=(-2.0,7.9+1.18*(t-CUT[1]),.03),180
    tr_.location=loc; tr_.rotation_euler=(0,0,math.radians(fc)); tr_.keyframe_insert("location",frame=f); tr_.keyframe_insert("rotation_euler",frame=f); lidk(f,2.2)
    a_=7*math.sin(2*math.pi*(1.18*t/1.32+.1)); T.rot("upperarm_r",f,(act.Y,-41),(act.X,-a_)); T.rot("lowerarm_r",f,(T.tw("r")[0],-16),(act.X,-12)); T.hold("l",f,0); T.hold("r",f,0)
    for e_ in(eL,eR): e_.location=(0,0,0); e_.keyframe_insert("location",frame=f)
bpy.context.view_layer.update()
for f in range(1,N+1):      # the case hangs in his right hand
    S.frame_set(f); m=tr_.matrix_world@tr_.pose.bones["hand_r"].matrix; p=m@Vector((0,.07,0)); sw=math.sin(f*.23)*5; fc=180; q=Quaternion((0,0,1),math.radians(90+fc-3))@Quaternion((1,0,0),math.radians(-90+sw)); key(case,f,p-(q@Vector((0,-SY/2-.05,0))),q)
r=random.Random(12); f0=F(CUT[1])
for i in range(170):
    a=r.random()*6.28; q=abs(r.gauss(0,.40)); o=bpy.data.objects.new("bun2",bme); C.objects.link(o); o.location=(DX+q*math.cos(a)*1.15,DY-.05+q*math.sin(a),.068-.09*((DX+q*math.cos(a)*1.1)/3.6)**2+max(0,.24*(1-q/.42))*r.random()); o.rotation_euler=(r.gauss(0,.20),r.gauss(0,.20),r.random()*6.3)
'''
loose=s[d:e].replace("if i<70: t0=CUT[1]+.30+r.random()*1.15; x0,y0,z0=DX+r.uniform(-.27,.27),DY+r.uniform(-.17,.17),1.0; vx,vy,vz=r.gauss(.25,.55),r.gauss(-.05,.45),r.uniform(-.9,.5); lo=False","if i<30: t0=r.uniform(0,4.6); x0,y0,z0=DX+r.uniform(-1.2,.2),DY+r.uniform(-1.0,2.5),r.uniform(.25,1.5); vx,vy,vz=r.gauss(.7,.4),r.uniform(-.2,1.0),r.uniform(0,.8); lo=False").replace("elif i<125","elif i<146").replace("show=1 if i<96 else F(CUT[3])","show=1").replace("t0=CUT[3]-.3","t0=.4")
sh='''SH=[(30,2.6,(-2.95,-.62,.34),(-2.05,3.0,.86),(-2.82,-1.10,.55),(-1.95,3.6,1.0)),
 (52,2.2,(-1.62,12.1,1.40),(-2.0,7.9,1.28),(-1.72,14.0,1.40),(-2.0,11.1,1.34))]
'''
people=s[g:h].replace("y0=17.2","y0=12.5").replace("(-.72,10.6,0,1.18,.3)","(-.62,9.8,0,1.12,.3)").replace("(-3.0,13.5,0,1.12,.0)","(-3.15,8.9,0,1.05,.0)").replace("(-.15,-3.4,180,1.2,.2)","(-1.05,-4.6,180,1.15,.2)")
wall_="""
QQ=Mesh(); QQ.box("pl1",-9,9,-10.4,-10,0,12)
for q_ in range(6):
    for z_ in(1.0,4.7,8.1): x_=-6.2+2.4*q_; QQ.box("stone",x_-.75,x_+.75,-10.02,-9.9,z_-.15,z_+2.2); QQ.box("glass",x_-.58,x_+.58,-9.92,-9.88,z_,z_+2.0)
QQ.done(.01)
"""
exec(s[:a]+wall_+act_+loose+people+sh+s[k:])
