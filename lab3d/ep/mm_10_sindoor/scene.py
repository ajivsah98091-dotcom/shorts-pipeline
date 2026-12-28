"""mythical_Minds 10: the statue inside the statue. x=0 temple, x=-8 bangles, x=60 Sita's room, x=75 the pinch and the flame, x=120 store room with the pot, x=200 court of Ayodhya, x=240 folded hands, x=280 embrace."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit3d import *
from parts import *
import lib3d,myth3d,nature3d,parts
visible=lib3d.visible=myth3d.visible=nature3d.visible=parts.visible=visible_j
END=47.6; q=random.Random(5); PI=math.pi; ONLY=os.environ.get("ONLY","")   # ONLY=T,R,P,D,E builds some sets only (tests)
HK,K2,RA,LA,PL,BA,AY,PN,AS,FL,TH,PO,LI,DN,CO,LF,ONE,ASK,FO,AM,SI,FE,EM,BK,PR=c=[0,2.66,4.36,5.90,8.80,10.51,11.98,13.82,15.36,17.27,19.33,22.23,23.33,26.16,27.81,29.31,30.13,31.37,33.41,35.40,37.25,38.25,39.59,41.78,43.93]; CUTS_=c[1:]
on=lambda k:not ONLY or k in ONLY
ss=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
def kf(o,t,**k):
    for p,v in k.items(): setattr(o,p,v); o.keyframe_insert(p,frame=1+t*FPS)
def lamp_(name,loc,e,col,spans,r=.05,L=None):
    o=light("POINT",name,loc,(loc[0],loc[1],loc[2]-1),e,col,spans,shadow_soft_size=r)
    if L:
        for t,v in L: o.data.energy=v; o.data.keyframe_insert("energy",frame=1+t*FPS)
    return o
def ar(name,loc,tgt,e,col,spans,sx=1.2,sy=1.2): return light("AREA",name,loc,tgt,e,col,spans,shape="RECTANGLE",size=sx,size_y=sy)
bump(m_("wallT",(.16,.105,.075),.85),14,.6,.02); bump(m_("wallT2",(.115,.075,.055),.85),14,.6,.02); bump(m_("floorT",(.13,.095,.075),.38),18,.25,.006); bump(m_("floorT2",(.17,.12,.09),.38),18,.25,.006); m_("brass",(.85,.52,.16),.28,Metallic=1.0); bump(m_("brassd",(.62,.36,.11),.36,Metallic=.95),26,.4,.004)
def pile(name,r,h,m="sind",n=60,seed=1):
    """heap of powder"""
    rows=[]
    for j in range(24):
        t=j/23; rows.append([((r*t)*math.cos(a)*(1+.05*math.sin(3*a+seed)),(r*t)*math.sin(a)*(1+.05*math.cos(2*a)),h*(1-t**1.35)+.030*r*noise.noise(Vector((5*t*math.cos(a)+seed,5*t*math.sin(a),0)))*3*(1-t**4)-.02*t**8) for a in[2*PI*i/n for i in range(n+1)]])
    return strip_mesh(name,rows,m,0)
def column_(x,y,h,r,m,z=0):
    L_=[(r*1.55,0),(r*1.55,.10),(r*1.35,.12),(r*1.42,.20),(r*1.15,.26),(r,.34)]+[(r*(1-.10*i/22)*(1+(.04 if i%2 else 0)),.34+(h-1.0)*i/22) for i in range(23)]+[(r*1.15,h-.62),(r,h-.56),(r*1.35,h-.38),(r*1.7,h-.22),(r*1.75,h)]
    return [lathe("col",L_,m,(x,y,z),n=28),lathe("cg",[(r*.97,h-.72),(r*1.10,h-.70),(r*1.10,h-.66),(r*.97,h-.64)],"goldm",(x,y,z),n=28),lathe("cg",[(r*1.05,.30),(r*1.16,.32),(r*1.16,.36),(r*1.02,.38)],"goldm",(x,y,z),n=28)]
def garl(p,r,sag,n=26,m="marig",s=.045):
    a,b=Vector(p),Vector(r); return [ball("mg",tuple(a+(b-a)*(i/n)+Vector((0,0,-sag*4*(i/n)*(1-i/n)))),s,m if i%5 else "petal",seg=8) for i in range(n+1)]
def arch(x,y,w,h0,rise,W,H,m,th=.34,cusps=7,z=0,rim=True):
    P=[]
    for i in range(121): u=-1+i/60; a=abs(u); P.append((w*u,h0+rise*(1-a**2.2)**.62+(.10 if a<.02 else 0)-.08*abs(math.sin(PI*cusps*(u+1)/2))**.8*(1 if a<.97 else 0)))
    o=plate("arch",[[(-W,z),(-w,z)]+P+[(w,z),(W,z),(W,H),(-W,H)]],th,m,(x,y,0),.012,rot=(PI/2,0,0)); return [o]+([curve("ar",[(x-w,y-th/2-.01,z)]+[(x+a,y-th/2-.01,b) for a,b in P]+[(x+w,y-th/2-.01,z)],.026,"goldm")] if rim else [])
def dustcloud(name,loc,t,spans,k=1.0,n=2600,r0=.25,life=1.6,m="sind",up=.6,d=.18,floor=0): jet(name,loc,(0,0,up*k),1.05*k,n,.0050,t,t+d,spans,life=life,r0=r0,floor=floor,stretch=1.0,seed=int(t*10),g=1.5,m=m); jet(name+"b",loc,(0,0,.9*k),1.5*k,n//2,.0075,t,t+.10,spans,life=.7,r0=r0,floor=floor,stretch=1.0,seed=int(t*10)+3,g=6,m=m)
# ================================================ T: the temple ================================================
if on("T"):
    TS=[(HK,LA),(PL,BA),(BK,END+1)]; T=[]; SZ=.685; ST0=[(HK,LA),(BK,END+1)]
    L_=[(i*.62-3.1+(.31 if j%2 else 0),j*.62-3.4,-.03,.612,.612,.06,(i*3+j)%2) for i in range(12) for j in range(8)]; T.append(boxes("fl",L_,["floorT","floorT2"],.008)); T.append(box("ub",(0,-1,-.10),(9,7,.06),"wallT2",0))
    L_=[]; 
    for j in range(14):
        x=-3.2-(.35 if j%2 else 0)
        while x<3.4: w=q.uniform(.55,.95); L_.append((x+w/2,.62+q.uniform(-.015,.015),.18+j*.36,w-.012,.30,.348,q.randrange(2))); x+=w
    T.append(boxes("wa",L_,["wallT","wallT2"],.014))
    T+=[box("p1",(0,.02,.055),(2.10,1.10,.11),"wallT",.015),box("p2",(0,.04,.27),(1.86,.92,.34),"wallT2",.012),box("p3",(0,.03,.475),(1.98,1.02,.05),"wallT",.012)]+[ball("pb",(-.86+.172*i,-.425,.27),.040,"wallT",(1,.5,1),14) for i in range(11)]
    T+=column_(-1.32,-.02,3.5,.15,"wallT")+column_(1.32,-.02,3.5,.15,"wallT")
    T+=garl((-1.25,-.22,3.12),(0,-.22,3.38),.22)+garl((0,-.22,3.38),(1.25,-.22,3.12),.22)
    for s in(-1,1): T+=garl((s*1.13,-.24,3.10),(s*1.16,-.24,1.9),0,16)
    be=empty("be",(.86,-.75,3.55)); parent([cyl("ch",(0,0,-.15),.008,.36,"brassd",n=8,bev=0),lathe("bl",[(.012,-.30),(.05,-.315),(.085,-.36),(.10,-.44),(.115,-.50),(.150,-.545),(.150,-.56),(.128,-.555),(.09,-.46),(.01,-.36)],"brass",n=40),cyl("cl",(0,0,-.50),.008,.16,"brassd",n=8,bev=0),ball("cb",(0,0,-.585),.028,"brassd")],be); T.append(be)
    for f in range(1,int(END*FPS)+2,3): t=(f-1)/FPS; be.rotation_euler=(.05*math.sin(2.4*t),.04*math.sin(2.4*t+1),0); be.keyframe_insert("rotation_euler",frame=f)
    for x,y,z,s in((-.86,-.30,.50,1.25),(-.62,-.40,.50,1.1),(.62,-.40,.50,1.1),(.86,-.30,.50,1.25),(-1.05,-.85,0,1.5),(1.08,-.80,0,1.5),(-1.35,-1.25,0,1.4),(1.42,-1.20,0,1.4),(-.62,-.92,0,1.3)): T.append(diya2((x,y,z),s))
    for i in range(46): x=q.uniform(-1.6,1.6); y=q.uniform(-1.7,-.55); T.append(ball("pe",(x,y,.008),q.uniform(.016,.026),q.choice(["marig","dred","petal"]),(1.2,.8,.28),8))
    [visible(o,TS) for o in T]
    STAT=statue(vox=.0060); STAT.location=(0,0,SZ); visible(STAT,ST0)
    ar("Tk",(-1.9,-2.5,3.0),(0,0,1.6),140,(1,.74,.46),TS,.9,.9); ar("Tt",(.3,-1.0,4.4),(0,-.1,1.4),120,(1,.82,.62),TS,.7,.7); ar("Tb",(2.3,-1.6,1.9),(0,0,1.5),44,(.55,.66,1),TS,.8,1.4)
    lamp_("d1",(-.80,-.52,.78),5,(1,.50,.16),TS,.06); lamp_("d2",(.80,-.52,.78),5,(1,.50,.16),TS,.06); lamp_("d3",(-1.1,-1.0,.30),6,(1,.48,.15),TS,.06); lamp_("d4",(1.15,-.95,.30),6,(1,.48,.15),TS,.06)
    # ---- the sindoor shell: closed, a seam of light, open, down
    SEED=[(0,-.2,1.66),(-.10,-.25,1.28),(.13,-.25,1.20),(0,-.25,.98),(-.15,-.2,.70),(.16,-.2,.66),(-.14,-.2,.25),(.15,-.2,.22),(-.40,-.18,1.76),(-.38,-.18,1.20),(.36,-.05,1.24),(.36,-.05,.95),(.55,.05,1.35),(.42,.05,1.85),(.05,-.05,2.02),(-.37,-.2,.80),(.45,.0,.75)]
    SH=shell("SH",SEED); head=min(SH,key=lambda a:(a[1]-Vector(SEED[0])).length)
    fy=shell.front; shell.whole.location=(0,0,SZ); visible(shell.whole,[(PL,BA)])
    # silver tilak, no eyes: a statue under thick sindoor has lost its face
    y=fy(0,1.68)-.006; A=[tb([(-.030,y-.004,1.735),(-.030,y-.004,1.690),(-.016,y-.010,1.655),(.016,y-.010,1.655),(.030,y-.004,1.690),(.030,y-.004,1.735)],.0085,.0085,5,10),tb([(0,y-.006,1.728),(0,y-.010,1.672)],.0085,.0070,3,10)]
    for o,m in zip(A,("silver","dred")): o.data.materials.append(M[m]); smooth(o); o.location=Vector(o.location)-head[1]; o.parent=head[0]
    r_=random.Random(9); G_=8.2
    order={0:.98,1:.42,2:.50,3:.62,4:.74,5:.80,6:.92,7:.96,8:1.02,9:.86,10:.70,11:.84,12:.98,13:1.06,14:1.12,15:.94,16:.98}
    for i,(e,cc) in enumerate(SH):
        k=min(range(len(SEED)),key=lambda j:(Vector(SEED[j])-cc).length) if len(SH)!=len(SEED) else i; e.location=cc+Vector((0,0,SZ)); R0=e.location.copy(); t0=order[k]; e.rotation_mode="QUATERNION"; ax=Vector((1,0,0)); out=Vector((cc.x*1.1+r_.uniform(-.12,.12),-.62-r_.uniform(0,.35),0)); vz=r_.uniform(.1,.5); up_=r_.random()<.62; fin=(Euler((-PI/2+r_.uniform(-.12,.12) if up_ else PI/2+r_.uniform(-.1,.1),r_.uniform(-.1,.1),0)).to_quaternion()); fin=Euler((0,0,r_.uniform(-.8,.8))).to_quaternion()@fin; zf=.055+.03*r_.random()
        y_end=-.72-r_.uniform(0,.42); D=(vz+math.sqrt(vz*vz+2*G_*(R0.z-zf)))/G_; x_=(1 if cc.x+r_.uniform(-.1,.1)>0 else -1)*(.48+abs(cc.x)*.9+r_.uniform(0,.35)); vx,vy=(x_-R0.x)/D,(y_end-R0.y)/D
        kf(e,0,location=R0,rotation_quaternion=(1,0,0,0)); kf(e,.16,location=R0,rotation_quaternion=(1,0,0,0)); d_=Vector((cc.x*.05,-.022,.0)); kf(e,t0,location=R0+d_,rotation_quaternion=Euler((r_.uniform(.02,.06),r_.uniform(-.04,.04),0)).to_quaternion())
        n_=max(4,int(D*FPS))
        for a in range(1,n_+1): u=a/n_; tt=u*D; kf(e,t0+tt,location=(R0.x+d_.x+vx*tt,R0.y+d_.y+vy*tt,R0.z+vz*tt-G_/2*tt*tt),rotation_quaternion=Euler((.05,0,0)).to_quaternion().slerp(fin,ss(u*1.02)))
        L0=e.location.copy(); kf(e,t0+D+.09,location=L0+Vector((vx*.05,vy*.05,.05)),rotation_quaternion=fin@Euler((.06,.05,0)).to_quaternion()); kf(e,t0+D+.19,location=L0+Vector((vx*.07,vy*.07,0)),rotation_quaternion=fin); lay=(e.location.copy(),fin.copy())
        kf(e,PL-.5,location=lay[0],rotation_quaternion=lay[1]); kf(e,BK,location=lay[0],rotation_quaternion=lay[1]); visible(e,ST0)
        for fc in fcurves(e):
            for kp in fc.keyframe_points: kp.interpolation="LINEAR"
    lamp_("crack",(0,-.02,SZ+1.15),0,(1,.72,.30),[(HK,K2)],.10,[(0,0),(.12,0),(.40,70),(1.0,60),(2.4,8)]); lamp_("crack2",(0,-.10,SZ+.45),0,(1,.72,.30),[(HK,K2)],.10,[(0,0),(.12,0),(.45,40),(1.1,30),(2.0,0)])
    lamp_("glory",(0,-1.2,2.7),0,(1,.82,.55),[(HK,RA)],.35,[(1.0,0),(2.2,42),(RA-.1,30)])
    for x,y,z,t,n in((0,-.35,1.9,.50,1500),(.1,-.4,1.3,.75,1500),(0,-.75,.12,1.16,3000),(-.35,-.95,.10,1.42,2600),(.35,-.95,.10,1.55,2600),(0,-1.1,.10,1.80,2600)): dustcloud("dc%d"%int(t*100),(x,y,z),t,[(HK,RA)],1.0,n)
    snd("ice",.16,.9,pitch=.55); snd("stone",.42,.8,pitch=.7); snd("rocks" if False else "stone",1.16,1.3,pitch=.55); snd("thud",1.20,1.2,pitch=.6); snd("stone",1.40,1.1,pitch=.75); snd("stone",1.58,1.2,pitch=.6); snd("thud_soft",1.75,.9,pitch=.7); snd("stone",1.92,.8,pitch=.9); snd("bell",2.70,.45,pitch=.8)
    # ---- the hero piece with its layers
    NL=17; CK=empty("CK",(.02,-1.85,0)); CL=[]; jg=random.Random(21); an=sorted([2*PI*k/15+jg.uniform(-.13,.13) for k in range(15)]); rd=[jg.uniform(.80,1.12) for _ in an]; oc=[]
    for k in range(15):   # broken edge: straight facets with small chips
        a0,a1=an[k],an[(k+1)%15]+(2*PI if k==14 else 0); p0=(.35*rd[k]*math.cos(a0),.25*rd[k]*math.sin(a0)); k1=(k+1)%15; p1=(.35*rd[k1]*math.cos(a1),.25*rd[k1]*math.sin(a1)); oc+=[(p0[0]+(p1[0]-p0[0])*u+jg.uniform(-.007,.007),p0[1]+(p1[1]-p0[1])*u+jg.uniform(-.007,.007)) for u in(0,.25,.5,.75)]
    TH_L=[.0105+.0075*jg.random() for _ in range(NL)]
    for i in range(NL):
        n_=f"ly{i}"; col=[(.62,.052,.002),(.26,.012,.004),(.78,.115,.004),(.40,.022,.003),(.70,.075,.002),(.20,.010,.004)][(i*5)%6]; m=bump(m_(n_,col,.75),38,.5,.006); B=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"); B.inputs["Emission Color"].default_value=(1,.33,.025,1)
        tg_=PR+.25+i*.165
        for t,v in((0,0),(PR,0),(tg_,0),(tg_+.16,1.0),(tg_+.7,.34),(END,.34)): B.inputs["Emission Strength"].default_value=v; B.inputs["Emission Strength"].keyframe_insert("default_value",frame=1+t*FPS)
        r2=random.Random(i); sc=r2.uniform(.955,1.0)-.006*i; th=TH_L[i]; z=.006+sum(TH_L[:i])+th/2; P=[]; sx,sy=r2.uniform(-.006,.006)+.0022*i,r2.uniform(-.006,.006)
        for k,(x,y) in enumerate(oc): w=1+.060*noise.noise(Vector((x*11,y*11,i*.8)))+r2.uniform(-.010,.010); P.append((x*sc*w+sx,y*sc*w+sy))
        o=plate("ly",[P],th*.97,n_,(0,0,z),.0022); o.parent=CK; CL.append((o,z))
    top=strip_mesh("ct",[[(x*r*.86+.0022*NL,y*r*.86,CL[-1][1]+.008+.022*(1-r*r)+.016*noise.noise(Vector((x*r*8,y*r*8,3)))) for x,y in oc+[oc[0]]] for r in[j/10 for j in range(11)]],"sindS",0); top.parent=CK
    kf(CK,RA,rotation_euler=(.42,.10,.25),location=(.02,-1.85,.62)); kf(CK,RA+.20,rotation_euler=(.20,-.10,.12),location=(.02,-1.85,.04)); kf(CK,RA+.34,rotation_euler=(-.05,.05,.08),location=(.02,-1.85,.05)); kf(CK,RA+.48,rotation_euler=(.06,.085,.06),location=(.02,-1.85,.026)); kf(CK,LA-.1,rotation_euler=(.06,.085,.05),location=(.02,-1.85,.026)); kf(CK,BK,rotation_euler=(.06,.085,.05),location=(.02,-1.85,.026)); visible(CK,[(RA,LA),(BK,END+1)])
    snd("stone",RA+.20,1.3,pitch=.6); snd("thud",RA+.21,.8,pitch=.7); [visible(o,[(RA+.40,LA),(BK,END+1)]) for o in[bigchip for bigchip in[ball('cp',(.26,-1.90,.018),.030,'sindD',(1.3,.9,.7),7),ball('cp',(-.40,-2.02,.012),.022,'sindS',(1.2,1,.6),7),ball('cp',(.44,-2.10,.010),.018,'lay2',(1.3,.8,.6),7),ball('cp',(-.30,-2.16,.009),.014,'sindD',(1,1.3,.7),6)]]]; snd("stone",RA+.36,.6,pitch=.8); dustcloud("dcR",(.02,-1.92,.05),RA+.20,[(RA,LA)],.7,2200,.30)
    # twelve layers settle one on the other (own place x=-16, same floor)
    CK2=empty("CK2",(-16,0,0)); 
    for i,(o,z) in enumerate(CL):
        o2=o.copy(); o2.animation_data_clear(); C.objects.link(o2); o2.parent=CK2; t=LA+.10+i*.122; keys(o2,"location",[(LA,(0,0,z+.55)),(t,(0,0,z+.55)),(t+.13,(0,0,z)),(PL,(0,0,z))],"QUAD"); visible(o2,[(t+.02,PL)]); snd("sprinkle" if i%2 else "sand" if False else "thud_soft",t+.13,.35+.03*i,pitch=.9-.02*i)
    t2=top.copy(); t2.animation_data_clear(); C.objects.link(t2); t2.parent=CK2; visible(t2,[(LA+.10+16*.122+.13,PL)]); [visible(o,[(LA,PL)]) for o in[boxes("fl2",[(-16+i*.62-1.9,j*.62-1.2,-.03,.612,.612,.06,(i+j)%2) for i in range(7) for j in range(6)],["floorT","floorT2"],.008),box("bk2",(-16,2.2,1.4),(6,.2,3),"wallT2",.02),diya2((-16.72,.62,0),1.7),diya2((-15.36,.80,0),1.7),diya2((-15.05,.35,0),1.4)]]
    dustcloud("dcL",(-16,-.05,.30),LA+.10+16*.122+.13,[(LA,PL)],.6,1800,.30); snd("stone",LA+2.18,1.0,pitch=.6)
    SPL=[(LA,PL)]; ar("Lk",(-17.3,-1.3,1.7),(-16,0,.2),60,(1,.80,.56),SPL,.7,.7); ar("Lr",(-14.7,.9,1.2),(-16,0,.2),34,(1,.60,.30),SPL,.5,.9); lamp_("Ll",(-16.7,.5,.28),2.5,(1,.5,.16),SPL,.05)
    # ---- a hand offers sindoor at the feet
    TH_=empty("TH_",(.40,-.30,.505)); parent([lathe("th",[(.004,.0),(.19,.0),(.215,.022),(.222,.022),(.198,-.010),(.004,-.012)],"brass",n=56)],TH_); pl=pile("pl",.135,.105,"sindS"); pl.parent=TH_; pl.location=(0,0,.004); visible(TH_,[(PL,BA)])
    H1=lib3d.hand("H1","sariM",1.0); [o.data.materials.__setitem__(0,M["skinF"]) for o in kids(H1) if o.type=="MESH" and o.data.materials[0]==M["skin"]]; H1.rotation_euler=(0,-.55,-.55); B1=[lathe("bg",[(.036,-.006),(.043,0),(.036,.006)],"dred" if i%2 else "goldm",(.150+.019*i,0,.052),rot=(0,PI/2,0),n=28) for i in range(4)]; parent(B1,H1); H1.scale=(.95,)*3; visible(H1,[(PL,BA)])
    fx,fz=.155,.80; fyy=shell.front(.15,.12)-.012
    keys(H1,"location",[(PL,(.40,-.31,.60)),(PL+.18,(.40,-.31,.60)),(PL+.62,(.19,fyy-.06,.86)),(PL+.78,(.16,fyy-.005,.84)),(PL+1.35,(.155,fyy-.010,.70)),(BA-.06,(.22,fyy-.08,.72))]); snd("cloth",PL+.25,.35); snd("sprinkle",PL+.80,.5,pitch=.8)
    sm=[ball("sm",(.155+.004*math.sin(i),fyy+.010,.84-.018*i),.026,"lay2",(1.1,.35,1),12) for i in range(8)]; [visible(o,[(PL+.80+.065*i,BA)]) for i,o in enumerate(sm)]
    jet("ps",(.17,fyy-.03,.80),(0,-.05,-.2),.14,500,.004,PL+.78,PL+1.35,[(PL,BA)],life=.5,r0=.03,floor=.50,stretch=1.0,g=4,m="sind")
    # ---- the last picture: two hands put a small lamp in front of the layers
    D2=diya2((0,0,0),1.15); visible(D2,[(PR,END+1)]); keys(D2,"location",[(BK,(.40,-2.70,.34)),(PR,(.40,-2.70,.34)),(45.35,(.40,-2.68,.30)),(46.45,(.15,-2.36,.0)),(END,(.15,-2.36,.0))])
    H2=lib3d.hand("H2","sariC",1.0); [o.data.materials.__setitem__(0,M["skinF"]) for o in kids(H2) if o.type=="MESH" and o.data.materials[0]==M["skin"]]; H2.rotation_euler=(0,-.10,-.75); H2.scale=(.85,)*3; visible(H2,[(PR,END+1)]); keys(H2,"location",[(BK,(.49,-2.72,.40)),(PR,(.49,-2.72,.40)),(45.35,(.49,-2.70,.36)),(46.45,(.24,-2.38,.06)),(46.75,(.27,-2.41,.07)),(END,(.62,-2.75,.24))]); lamp_("dl",(.15,-2.38,.17),0,(1,.5,.16),[(PR,END+1)],.04,[(BK,0),(45.6,0),(46.4,2.2),(END,2.6)]); snd("china",46.45,.5,pitch=.8)
    lamp_("Lgl",(.02,-2.2,.35),0,(1,.45,.12),[(PR,END+1)],.12,[(BK,0),(PR+.3,0),(PR+3.2,5),(END,5)])
    # bangles: x=-8
    SB=[(BA,AY)]; X=-8; B=[box("ta",(X,0,-.03),(3,3,.06),"bowm",.01),box("bk",(X,1.6,1),(5,.1,3),"wallT2",.02)]; cl=[]
    for j in range(20): cl.append([(X-1.1+2.2*i/40,-.9+1.9*j/19,.034+.012*math.sin(i*.55+j*.35)*math.cos(j*.5)+.010*math.sin(i*.2)) for i in range(41)])
    B.append(strip_mesh("cl",cl,"cream",.006)); B+=[strip_mesh("cb",[[(X-1.1+2.2*i/40,y,.041+.012*math.sin(i*.55+k*.35)*math.cos(k*.5)+.010*math.sin(i*.2)) for i in range(41)] for y in(-.90+k*.1,-.84+k*.1)],"goldp",.004) for k in(0,)]
    kx=[lathe("kb",[(.004,.0),(.115,.0),(.150,.030),(.158,.085),(.150,.120),(.140,.122),(.142,.085),(.134,.040),(.004,.030)],"goldm",(X+.17,.12,.05),n=60),lathe("kr",[(.156,.075),(.164,.085),(.156,.095)],"dred",(X+.17,.12,.05),n=60)]; p2=pile("kp",.138,.075,"sind",seed=4); p2.location=(X+.17,.12,.135); B+=kx+[p2]
    li=lathe("lid",[(.158,.0),(.166,.010),(.150,.045),(.100,.080),(.040,.098),(.018,.110),(.026,.128),(.012,.148),(.002,.150)],"goldm",(0,0,0),n=60); li.location=(X+.16,.52,.13); li.rotation_euler=(-.9,.5,0); B.append(li)
    m_("bgl",(.62,.012,.020),.10,Coat_Weight=1.0); m_("bglG",(.02,.33,.10),.10,Coat_Weight=1.0)
    for i,(x,y,t,m) in enumerate(((-.17,-.12,.06,"bgl"),(-.12,-.05,.22,"goldm"),(-.20,.01,.36,"bgl"),(-.10,-.14,.50,"bglG"),(-.16,-.05,.64,"bgl"))):
        o=curve("bgA",[(.115*math.cos(a),.115*math.sin(a),0) for a in[k*2*PI/48 for k in range(48)]],.0105,m,True); z=.062+.021*i; t+=BA
        keys(o,"location",[(BA,(X+x,y,.80)),(t,(X+x,y,.62)),(t+.20,(X+x*.96,y,z+.05)),(t+.30,(X+x*.96,y,z+.055)),(t+.42,(X+x*.96,y,z))],"QUAD"); keys(o,"rotation_euler",[(BA,(.9,.4,0)),(t,(.9,.4,i)),(t+.20,(.30,-.2,i+.6)),(t+.30,(-.16,.12,i+.8)),(t+.42,(.03,.02*(i%2),i+.9))]); visible(o,[(t-.02,AY)]); snd("metal_ring" if m=="goldm" else "glass_light",t+.20,.75,pitch=1.15+.1*i)
    [visible(o,SB) for o in B]; ar("Bk",(X-1.3,-1.2,1.9),(X,0,.1),34,(1,.84,.62),SB,.8,.8); ar("Br",(X+1.4,1.0,1.3),(X,0,.1),22,(1,.62,.35),SB,.5,1.0)
# ================================================ R: Sita's room ================================================
if on("R"):
    X=60; next(n for n in M['winl'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=.9; RS=[(AY,PN),(AS,FL)]; R_=[]; bump(m_("rwall",(.72,.42,.25),.85),24,.2); bump(m_("rwall2",(.60,.33,.19),.85),24,.2); bump(m_("rt1",(.62,.42,.27),.30),25,.08); bump(m_("rt2",(.50,.29,.18),.30),25,.08); skygrad("skyM",(1,.42,.13),(.98,.70,.42),1.05,0,22)
    R_.append(boxes("rf",[(X+i*.6-4.2,j*.6-3.6,-.03,.592,.592,.06,(i+j)%2) for i in range(15) for j in range(12)],["rt1","rt2"],.006)); R_+=arch(X+.25,2.55,1.15,1.75,.95,5.5,5.0,"rwall",.42,z=0); R_.append(box("sill",(X+.25,2.45,.42),(2.32,.55,.84),"rwall2",.03)); R_+=column_(X-1.12,2.18,4.4,.13,"rwall2")+column_(X+1.62,2.18,4.4,.13,"rwall2")
    sk=box("sky",(X,60,14),(160,.1,60),"skyM",0); sk.visible_shadow=False; R_.append(sk); m_("far1",(.45,.20,.10),.9,Emission_Color=(.80,.27,.09,1),Emission_Strength=.42); m_("far2",(.6,.30,.18),.9,Emission_Color=(1,.40,.15,1),Emission_Strength=.62)
    for a,b,r,h in((-9,34,3.0,15),(1.5,30,3.6,18),(9,36,3.2,16),(-3,42,2.4,13),(15,40,2.6,14),(5.5,44,2.2,12)): R_+=shikhara(X+a,b,-3,r,h,"far1" if b<37 else "far2")
    R_.append(boxes("town",[(X-22+i*2.6,q.uniform(26,46),-1.5,2.4,2.4,q.uniform(4,7.5),i%2) for i in range(18)],["far1","far2"],.05))
    for s in(-1,1):   # curtains that move in the wind
        cu=[]
        for j in range(18): cu.append([(X+.25+s*(1.18-.42*i/16*(1-.55*math.sin(PI*min(1,(17-j)/17*.9)))),2.28+.045*math.sin(i*1.35+j*.25),3.05-2.55*j/17) for i in range(17)])
        o=strip_mesh("cu",cu,"saffron",.006); o.shape_key_add(name="b"); k=o.shape_key_add(name="w")
        for d,v in zip(k.data,o.data.vertices): w=max(0,(3.05-v.co.z)/2.55); d.co=v.co+Vector((-s*.16*w*w,-.22*w*w,.02*w))
        for i in range(10): t=AY+i*.7; k.value=.5+.5*math.sin(i*1.9); k.keyframe_insert("value",frame=1+t*FPS)
        R_.append(o)
    tz=.80; R_+=[box("tt",(X+.62,1.62,tz-.03),(1.10,.62,.06),"bowm",.02),box("tg",(X+.62,1.62,tz-.075),(1.02,.54,.03),"goldm",.008)]+[lathe("tl",[(.05,0),(.055,.05),(.03,.09),(.055,.25),(.03,.42),(.05,.55),(.05,.74)],"bowm",(X+.62+a,1.62+b,0),n=20) for a in(-.46,.46) for b in(-.22,.22)]
    bx=[lathe("kb",[(.004,0),(.060,0),(.078,.018),(.080,.050),(.074,.052),(.070,.02),(.004,.016)],"goldm",(X+.42,1.52,tz),n=40)]; p3=pile("p3",.070,.036,"sind",30,2); p3.location=(X+.42,1.52,tz+.034); R_+=bx+[p3,diya2((X+.86,1.62,tz),1.3)]
    mi=[lathe("mr",[(.004,0),(.15,.0),(.165,.012),(.172,.0),(.165,-.012)],"goldm",(X+.63,1.80,tz+.30),rot=(PI/2+.12,0,-.1),n=48),lathe("mf",[(.004,.006),(.142,.006)],"silver",(X+.63,1.797,tz+.30),rot=(PI/2+.12,0,-.1),n=48),cyl("ms",(X+.63,1.81,tz+.08),.014,.16,"goldm",n=16),lathe("mb",[(.07,0),(.07,.012),(.02,.03)],"goldm",(X+.63,1.81,tz),n=30)]; R_+=mi
    SI_=lady("SITA","sariR","goldp","blouseG"); e=SI_["root"]; e.location=(X+.18,1.02,0); keys(e,"rotation_euler",[(AY,(0,0,-.55)),(PN,(0,0,-.50)),(AS,(0,0,-.50)),(AS+.95,(0,0,-.50)),(FL-.35,(0,0,.34)),(FL,(0,0,.36))]); R_.append(e)
    pt=curve("pt",[(0,.092*1.0*math.cos(a)*1.06-.020,.125+.119*1.09*math.sin(a)) for a in[.75+i*.08 for i in range(15)]],.0052,"sindR" if "sindR" in M else "dred"); pt.parent=SI_["head"]
    up=ik("R",(.06,.15,1.70)); dn=ik("R",(.16,.42,1.00)); mid=ik("R",(.13,.30,1.32)); L0=ik("L",(-.10,.40,1.02))
    keys(SI_["shR"],"rotation_euler",[(AY,dn[0]),(AY+.35,dn[0]),(AY+.8,mid[0]),(AY+1.25,up[0]),(PN,up[0]),(AS,up[0]),(AS+.5,up[0]),(AS+1.2,mid[0]),(FL,mid[0])]); keys(SI_["elR"],"rotation_euler",[(AY,(dn[1],0,0)),(AY+.35,(dn[1],0,0)),(AY+.8,(mid[1],0,0)),(AY+1.25,(up[1],0,0)),(PN,(up[1],0,0)),(AS,(up[1],0,0)),(AS+.5,(up[1],0,0)),(AS+1.2,(mid[1],0,0)),(FL,(mid[1],0,0))]); limb(SI_,"shL",[(AY,L0[0])]); limb(SI_,"elL",[(AY,(L0[1],0,0))]); rk(SI_["head"],[(AY,(.03,0,0)),(AY+1.2,(-.14,0,-.05)),(PN,(-.14,0,-.05)),(AS,(-.10,0,0)),(AS+1.0,(-.05,0,0)),(FL-.2,(-.02,0,.45))])
    snd("bracelet" if False else "coins",AY+.55,.25,pitch=1.6); snd("cloth",AY+.7,.3)
    [visible(o,RS) for o in R_]
    ar("Rw",(X+1.2,4.6,3.6),(X,1.0,1.0),330,(1,.74,.46),RS,2.0,2.0); ar("Rf",(X-2.4,-2.6,2.8),(X+.2,1.1,1.1),105,(1,.86,.72),RS,1.6,1.6); ar("Rs",(X+2.9,-.6,2.2),(X+.2,1.1,1.2),50,(1,.70,.45),RS,1,1.6)
    HR=hanuman2("HR",("flat","flat"),crown="low",tail_=[(0,-.13,.98),(.10,-.30,.92),(.30,-.42,1.00),(.46,-.44,1.22),(.44,-.40,1.46),(.34,-.36,1.55),(.27,-.36,1.48)]); r=HR["root"]; visible(r,[(AS,FL)]); r.scale=(1.0,)*3; kf(r,AS,location=(X-.84,-.80,0),rotation_euler=(0,0,-.45)); kf(r,FL-.05,location=(X-.80,-.72,0),rotation_euler=(.03,0,-.45)); arms(HR,[(AS,(-.30,.18,.92),(.30,.20,.92)),(AS+.8,(-.30,.18,.92),(.28,.34,1.02)),(AS+1.2,(-.30,.18,.92),(.22,.46,1.18)),(FL,(-.30,.18,.92),(.22,.46,1.16))]); rk(HR["head"],[(AS,(0,0,0)),(AS+.55,(0,.0,0)),(AS+1.0,(.10,.30,0)),(FL,(.12,.32,0))]); snd("step_stone",AS+.08,.35)
# ================================================ F: the pinch and the flame (x=75) ================================================
if on("F"):
    X=75; FS=[(PN,AS),(FL,TH)]; F_=[box("t",(X,0,-.03),(3,1.6,.06),"bowm",.02),box("tg",(X,-.78,-.03),(3,.03,.05),"goldm",.004)]; skygrad("bkF",(.75,.24,.07),(.34,.075,.035),.55,-.4,2.0); sk=box("bk",(X,3.2,.8),(9,.1,6),"bkF",0); sk.visible_shadow=False; visible(sk,[(PN,AS)]); skygrad("bkG",(.20,.035,.018),(.035,.008,.010),.8,-.3,1.5); sk2=box("bk2",(X,3.1,.8),(9,.1,6),"bkG",0); sk2.visible_shadow=False; visible(sk2,[(FL,TH)])
    F_+=[lathe("kb",[(.004,.0),(.150,.0),(.196,.045),(.205,.125),(.196,.170),(.184,.172),(.186,.125),(.175,.055),(.004,.040)],"goldm",(X-.05,0,0),n=64),lathe("kr",[(.203,.115),(.214,.128),(.203,.141)],"dred",(X-.05,0,0),n=64)]+[ball("kg",(X-.05+.207*math.cos(a),.207*math.sin(a),.085),.012,"tG" if i%2 else "dred",seg=10) for i,a in enumerate([k*PI/10 for k in range(20)])]; p4=pile("p4",.180,.075,"sind",64,3); p4.location=(X-.05,0,.150); F_.append(p4)
    dy=empty("dy",(X-.62,.10,0)); parent([lathe("db",[(.06,0),(.11,.024),(.144,.070),(.132,.072),(.09,.036),(.004,.028)],"clay",n=44),cyl("oil",(0,0,.054),.112,.008,"goldc",bev=0)],dy); big=flame(2.0); big.location=(0,-.01,.056); big.parent=dy; F_.append(dy)
    for k in range(0,int((TH-PN)*FPS)+8,2): t=PN+k/FPS; v=1.0+2.0*ss((t-(FL+1.02))/.42)+(.30*math.sin((t-FL-1.4)*9)*math.exp(-3*(t-FL-1.4)) if t>FL+1.4 else 0); big.scale=(.72+.34*v,.72+.34*v,v*(1+.05*math.sin(k*1.3))); big.rotation_euler=(.03*math.sin(k*.7),.05*math.sin(k*.9),0); big.keyframe_insert("scale",frame=1+t*FPS); big.keyframe_insert("rotation_euler",frame=1+t*FPS)
    HP=lib3d.hand("HP","sariR",1.2); [o.data.materials.__setitem__(0,M["skinF"]) for o in kids(HP) if o.type=="MESH" and o.data.materials[0]==M["skin"]]; parent([lathe("bg",[(.038,-.007),(.046,0),(.038,.007)],"goldm" if i%2 else "bgl" if "bgl" in M else "dred",(.225+.021*i,0,.055),rot=(0,PI/2,0),n=30) for i in range(7)],HP); parent([ball("nl",(.0045,y*.7,.0165),.0085,"sariR",(.6,.9,1),10) for y in(-.036,-.012,.012,.036)],HP); HP.rotation_euler=(0,-.50,.28); HP.scale=(1.25,)*3; F_.append(HP)
    keys(HP,"location",[(PN,(X+.02,-.02,.36)),(PN+.42,(X-.03,-.01,.222)),(PN+.62,(X-.03,-.01,.215)),(PN+1.05,(X-.02,-.02,.40)),(AS,(X-.02,-.02,.43)),(FL,(X-.32,.06,.62)),(FL+.45,(X-.60,.08,.56)),(FL+1.0,(X-.60,.08,.56)),(TH,(X-.30,.02,.86))])
    pc=ball("pc",(0,-.008,-.006),.021,"sind",(1.1,1.2,.8),14); pc.parent=HP; visible(pc,[(PN+.50,AS),(FL,FL+.72)]); F2=[x for x in F_]
    jet("pd",(X-.02,-.03,.37),(0,0,-.1),.10,700,.0036,PN+.75,PN+1.5,[(PN,AS)],life=.45,r0=.02,floor=.17,stretch=1.2,g=5,m="sind"); jet("pe",(X-.60,.07,.53),(0,0,-.1),.07,900,.0040,FL+.62,FL+1.05,[(FL,TH)],life=.42,r0=.018,floor=.10,stretch=1.2,g=6,m="sind"); m_("spark",(1,.6,.2),.5,Emission_Color=(1,.36,.05,1),Emission_Strength=2.4); jet("sp",(X-.62,.10,.30),(0,0,1.0),.55,420,.0045,FL+1.02,FL+1.7,[(FL,TH)],life=.8,r0=.03,floor=0,stretch=1.6,g=-.4,m="spark")
    snd("sprinkle",PN+.80,.6); snd("coins",PN+.12,.2,pitch=1.7); snd("sprinkle",FL+.66,.5); snd("match",FL+1.05,.9,pitch=.7); snd("fire_near",FL+1.2,.6,dur=.8)
    [visible(o,FS) for o in F_ if o is not HP]; [visible(o,FS) for o in kids(HP) if o is not pc]; visible(pc,[(PN+.50,AS),(FL,FL+.72)])
    ar("Fk",(X-1.5,-1.4,1.7),(X-.1,0,.2),42,(1,.80,.56),[(PN,AS)],.9,.9); ar("Fr",(X+1.6,1.6,1.5),(X,0,.2),40,(1,.66,.36),[(PN,AS)],.8,1.2); ar("Fk2",(X-1.5,-1.4,1.7),(X-.5,0,.2),16,(1,.78,.55),[(FL,TH)],.9,.9); ar("Fr2",(X+.6,1.3,1.3),(X-.5,0,.3),22,(1,.55,.28),[(FL,TH)],.7,1.0); lamp_("Fl",(X-.62,.06,.36),1.5,(1,.5,.15),FS,.05,[(PN,1.2),(FL+1.0,1.6),(FL+1.45,11),(TH,12)])
# ================================================ P: store room with the big pot ================================================
QA=[(0,-.13,.98),(.02,-.34,.86),(.10,-.50,.80),(.24,-.56,.86),(.34,-.56,1.02),(.36,-.55,1.22),(.30,-.54,1.38),(.20,-.54,1.44),(.12,-.54,1.38),(.10,-.54,1.29)]
QB=[(0,-.13,.98),(.14,-.36,.88),(.40,-.52,.86),(.60,-.55,1.04),(.60,-.55,1.32),(.70,-.55,1.56),(.76,-.55,1.80),(.62,-.55,2.02),(.42,-.55,2.00),(.33,-.55,1.82)]
if on("P"):
    X=120; PS=[(TH,CO)]; P_=[]; bump(m_("pw1",(.030,.115,.150),.88),20,.35,.01); bump(m_("pw2",(.022,.090,.120),.88),20,.35,.01); bump(m_("pf1_",(.13,.15,.17),.42),20,.2,.005); bump(m_("pf2_",(.10,.12,.14),.42),20,.2,.005); skygrad("skyP",(1,.30,.05),(1,.62,.26),1.25,.6,3.2)
    P_.append(box('ub',(X,-.6,-.10),(10,9,.06),'pf2_',0)); P_.append(boxes("f",[(X+i*.7-4.2,j*.7-4.2,-.03,.69,.69,.06,(i*2+j)%2) for i in range(13) for j in range(11)],["pf1_","pf2_"],.008)); P_+=arch(X,2.9,.95,1.75,.95,6,6,"pw1",.5,z=0); P_.append(box("si",(X,2.95,.45),(1.95,.4,.9),"pw2",.03)); sk=box("sky",(X,6,2.5),(9,.1,9),"skyP",0); sk.visible_shadow=False; P_.append(sk)
    P_+=column_(X-1.55,2.45,4.6,.17,"pw2")+column_(X+1.55,2.45,4.6,.17,"pw2")
    potp=[(.004,.0),(.12,.0),(.15,.02),(.27,.10),(.335,.22),(.325,.34),(.25,.43),(.215,.46),(.222,.49),(.265,.515),(.262,.530),(.215,.525),(.195,.47),(.004,.46)]
    def bigpot(name): e=empty(name); parent([lathe("pp",potp,"brassd",n=72),lathe("pr",[(.334,.215),(.347,.225),(.347,.250),(.333,.262)],"brass",n=72),lathe("pn",[(.226,.455),(.238,.462),(.232,.480)],"brass",n=72)]+[ball("pg",(.342*math.cos(a),.342*math.sin(a),.180),.018,"brass",seg=10) for a in[k*PI/14 for k in range(28)]],e); h=pile("ph",.205,.12,"sind",48,5); h.location=(0,0,.49); h.parent=e; return e,h
    for x,y,s in((-2.05,1.9,.95),(-2.6,1.2,1.1),(2.2,1.85,1.0),(2.75,1.1,1.15),(-2.45,2.3,.7)): e,h=bigpot("bp"); e.location=(X+x,y,0); e.scale=(s,)*3; P_.append(e)
    # tiny box on a stool, in its own light
    P_+=[cyl("st",(X-.92,.75,.62),.21,.05,"bowm"),lathe("sl",[(.10,0),(.11,.03),(.04,.09),(.07,.30),(.04,.50),(.10,.60)],"bowm",(X-.92,.75,0),n=24),lathe("kb",[(.004,0),(.060,0),(.078,.018),(.080,.050),(.074,.052),(.070,.02),(.004,.016)],"goldm",(X-.92,.75,.645),n=40)]; p5=pile("p5",.070,.036,"sind",30,2); p5.location=(X-.92,.75,.679); P_.append(p5)
    [visible(o,PS) for o in P_]
    ar("Pw",(X+.2,4.3,3.6),(X,.0,1.3),330,(1,.62,.32),PS,1.6,1.8); ar("Pk",(X-2.6,-2.8,3.0),(X,0,1.3),120,(1,.84,.66),PS,1.3,1.3); ar("Pc",(X+2.8,-2.0,2.2),(X,0,1.2),70,(.40,.62,1),PS,1.3,1.8)
    s1=light("SPOT","s1",(X-.92,.35,3.6),(X-.92,.75,.6),0,(1,.80,.50),[(TH,LI)],spot_size=.42,spot_blend=.6,shadow_soft_size=.05); [ (setattr(s1.data,"energy",v),s1.data.keyframe_insert("energy",frame=1+t*FPS)) for t,v in((TH,0),(20.5,0),(20.8,150),(21.9,150),(PO,30))]
    BP,BH=bigpot("BP"); BP.rotation_mode="XYZ"; BP.scale=(1.06,)*3
    HA=hanuman2("HA",("flat","flat"),crown="low"); r=HA["root"]; r.location=(X,0,0); morphtail(HA,QA,QB,[(TH,0),(TH+.18,0),(TH+1.0,1),(LI-.02,1),(LI,0),(CO,0)]); visible(r,PS)
    K_=1.10; [setattr(HA["sh"+k],"scale",(K_,)*3) for k in("L","R")]
    HX,HY,HZ=.315,.20,2.085
    arms(HA,[(TH,(-.32,.05,.80),(.32,.05,.80)),(TH+.35,(-.32,.05,.80),(.30,.20,.95)),(TH+.95,(-.32,.05,.80),(.10,.34,1.52)),(21.7,(-.32,.05,.80),(.10,.34,1.52)),(PO,(-.32,.05,.80),(.42,.30,1.0)),(PO+.6,(-.30,.25,.95),(.62,.42,.86)),(LI-.05,(-.28,.30,1.0),(.62,.42,.86)),(LI,(-.335,.34,1.52),(.335,.34,1.52)),(LI+.22,(-.33,.34,1.62),(.33,.34,1.62)),(24.20,(-HX,HY+.02,HZ-.02),(HX,HY+.02,HZ-.02)),(24.55,(-HX,HY,HZ),(HX,HY,HZ)),(25.95,(-HX,HY-.03,HZ-.01),(HX,HY-.03,HZ-.01)),(DN-.05,(-HX,HY-.03,HZ-.01),(HX,HY-.03,HZ-.01)),(DN,(-.42,.0,.74),(.42,.0,.74)),(CO,(-.40,.05,.76),(.40,.05,.76))],k=K_)
    rk(HA["head"],[(TH,(0,0,0)),(TH+.5,(.05,.0,0)),(TH+1.0,(.10,.24,0)),(20.5,(.10,.26,0)),(20.85,(.06,.05,.50)),(21.85,(.06,.05,.50)),(PO,(.05,0,-.35)),(PO+.5,(.12,0,-.60)),(LI-.05,(.12,0,-.60)),(LI,(-.05,0,0)),(24.4,(-.18,0,0)),(25.2,(-.10,0,0)),(DN-.05,(.12,0,0)),(DN,(.0,0,0)),(CO,(-.05,0,0))])
    # the pot: beside him, then over his head
    PX=(X+.98,.72,0); lk(BP,[(TH,PX),(LI-.05,PX),(LI,(X,.36,1.40)),(LI+.22,(X,.36,1.50)),(24.20,(X,.24,2.02)),(24.55,(X,.22,2.04)),(24.95,(X,.24,2.10)),(25.25,(X,.28,2.20)),(DN-.05,(X,.29,2.22))]); rk(BP,[(TH,(0,0,0)),(LI-.05,(0,0,0)),(LI,(0,0,0)),(24.50,(0,0,0)),(24.62,(-.06,0,0)),(24.98,(1.25,0,0)),(25.25,(1.95,0,0)),(DN-.05,(2.10,0,0))]); visible(BP,[(TH,DN)]); visible(BH,[(TH,24.95)])
    POUR=[(LI,CO)]; t0=24.80; lip=(X,-.05,2.30)
    jet("j1",lip,(0,-.05,-1.7),.36,24000,.0078,t0,25.95,[(LI,DN)],life=.34,r0=.11,floor=1.98,stretch=2.2,seed=1,m="sind"); jet("j2",(X,-.03,2.00),(0,-.10,.30),1.25,30000,.0074,t0+.10,26.05,[(LI,DN)],life=1.05,r0=.16,floor=.0,stretch=1.4,seed=2,m="sind"); jet("j3",(X,-.12,1.52),(0,-.30,-.2),.85,24000,.0070,t0+.22,26.05,[(LI,DN)],life=.9,r0=.30,floor=.0,stretch=1.5,seed=3,m="sind"); jet("j4",(X,-.1,1.6),(0,-.1,.5),1.6,15000,.0044,t0+.15,26.05,[(LI,DN)],life=1.9,r0=.35,floor=.0,stretch=1.0,seed=4,g=1.1,m="sind")
    core=lathe("core",[(.004,.0),(.170,.01),(.155,.05),(.132,.12),(.120,.20),(.130,.28),(.150,.34),(.004,.35)],"sind",(X,-.05,1.96),n=40,sy=.75); visible(core,[(t0+.06,25.85)]); rk(core,[(t0,(0,0,0)),(26,(0,0,5))],"LINEAR"); sk_=[(t0,(.3,.3,1)),(t0+.15,(1,1,1)),(25.6,(1,1,1)),(25.85,(.1,.1,1))]; keys(core,"scale",sk_)
    fp=pile("fp",.75,.10,"sind",80,7); fp.location=(X,-.05,.0); visible(fp,[(25.0,CO)]); keys(fp,"scale",[(24.98,(.02,.02,.02)),(25.3,(.45,.45,.4)),(26.1,(1,.9,1)),(CO,(1.05,.95,1))]); jet("j5",(X,-.05,.06),(0,0,.5),1.4,5000,.0075,25.05,26.4,[(LI,CO)],life=1.3,r0=.5,floor=0,stretch=1,seed=6,g=2.0,m="sind"); jet("j6",(X,-.05,1.0),(0,0,.25),.55,2600,.0050,DN-1.2,CO,[(DN,CO)],life=2.2,r0=.75,floor=0,stretch=1,seed=8,g=.35,m="lay2")
    snd("cloth",TH+.25,.35,pitch=.7); snd("breath",TH+.55,.3,pitch=.7); snd("metal_plate",PO+.55,.5,pitch=.45); snd("metal_heavy",LI+.10,.6,pitch=.6); snd("pour",t0,1.4,dur=1.3,pitch=.75); snd("sprinkle",24.95,1.2,pitch=.6); snd("ground",25.05,1.0,pitch=.8); snd("thud_soft",25.35,.7,pitch=.6); snd("sprinkle",25.6,.8,pitch=.7); snd("sprinkle",26.5,.4,pitch=.9)
    # colour comes down the body
    THR_=[(0,9),(LI,9),(24.84,2.75),(25.30,1.95),(DN-.04,1.30),(DN,1.55),(27.25,-.55),(30,-.55)]
else: THR_=[(0,9),(LI,9),(DN,-.55)]
# ================================================ D: the court ================================================
if on("D"):
    X=200; DS=[(CO,EM)]; D_=[]; bump(m_("mb1",(.80,.76,.70),.16),12,.05); bump(m_("mb2",(.10,.16,.34),.18),12,.05); bump(m_("cw1",(.035,.075,.215),.8),22,.2); bump(m_("cw2",(.78,.66,.50),.7),22,.2); skygrad("sunw",(1,.34,.05),(1,.66,.24),1.55,1.0,5.4)
    D_.append(boxes("f",[(X+i*.8-4.0,j*.8-4.0,-.03,.794,.794,.06,1 if abs(i-5)==2 else 0) for i in range(11) for j in range(21)],["mb1","mb2"],.004))
    for y in(0,2.9,5.8,8.7): D_+=column_(X-2.45,y,5.0,.20,"cw2")+column_(X+2.45,y,5.0,.20,"cw2")
    for i in range(3):
        for s in(-1,1): D_+=garl((X+s*2.3,2.9*i,4.1),(X+s*2.3,2.9*(i+1),4.1),.45,20)
    for s in(-1,1): D_.append(box("w",(X+s*4.0,4.5,3),(.2,18,6.2),"cw1",.02)); D_+=[strip_mesh("bn",[[(X+s*(2.42-.02*math.sin(j)),y-.30+.6*i/8,4.05-1.9*j/10+(-.16*abs(i-4)/4+.16 if j==10 else 0)*-1) for i in range(9)] for j in range(11)],"dred" if k%2 else "saffron",.006) for k,y in enumerate((1.45,4.35,7.25))]
    D_+=[box("cei",(X,4.5,5.75),(8.4,19,.2),"cw1",0)]+[box("cb",(X,y,5.45),(8.2,.42,.45),"cw2",.04) for y in(0,2.9,5.8,8.7)]+arch(X,-5.0,1.35,2.3,1.5,6,7.5,"cw1",.4); skd=box("skd",(X,-9,3),(14,.1,12),"skyM" if "skyM" in M else "sunw",0); skd.visible_shadow=False; D_.append(skd)
    D_+=arch(X,12.7,2.0,2.2,1.9,6,7.5,"cw1",.4); D_.append(cyl("sun",(X,13.6,3.05),2.6,.05,"sunw",rot=(PI/2,0,0),n=80)); D_[-1].visible_shadow=False
    D_+=[box("s%d"%k,(X,10.9+.18*k,.09+.18*k),(4.2-.5*k,3.4-.36*k,.18),"mb1" if k%2 else "mb2",.012) for k in range(4)]; TZ=.72
    D_.append(strip_mesh("cp",[[(X-.62+1.24*i/6,y,z+.012) for i in range(7)] for y,z in((8.4,0),(9.18,0),(9.19,.18),(9.54,.18),(9.55,.36),(9.90,.36),(9.91,.54),(10.26,.54),(10.27,.72),(11.6,.72))],"sariR",.008))
    # throne
    D_+=[box("t1",(X,11.35,TZ+.20),(1.55,1.0,.40),"goldc",.05,4),lathe("cu",[(.62,0),(.70,.05),(.70,.12),(.60,.18),(.004,.19)],"sariR",(X,11.33,TZ+.40),sy=.70),lathe("cr",[(.705,.075),(.715,.085),(.705,.095)],"goldm",(X,11.33,TZ+.40),sy=.70)]+[lathe("tp",[(.06,0),(.07,.05),(.04,.10),(.06,.30),(.045,.55),(.08,.62),(.05,.70),(.02,.80)],"goldm",(X+s*.76,11.35+d,TZ),n=24) for s in(-1,1) for d in(-.42,.42)]+[box("arm",(X+s*.76,11.35,TZ+.62),(.12,.90,.09),"goldm",.03) for s in(-1,1)]
    # Ram on the throne, front to the hall (-y); face always against the light or turned away
    RK=muscles("RK","skinB",.95,"goldm",("flat","flat")); e=RK["root"]; Q=[el((0,-.01,.88),.215,(1.08,.92,.55))]; Q[0].data.materials.append(M["pita"]); smooth(Q[0])
    for s in(-1,1): Q+=[rope("th",[(s*.08,.0,.90),(s*.17,.24,.93),(s*.19,.46,.90)],.115,.095,"pita"),rope("sh",[(s*.19,.46,.90),(s*.18,.50,.70),(s*.16,.47,.46)],.090,.055,"pita")]
    LG_=[]; 
    for s in(-1,1): lg=empty("lgR",(s*.16,.47,.50)); parent(leg("skinB",s,"goldm",.92),lg); Q.append(lg)
    RC=[ball("hr",(0,-.022,.085),.121,"jata",(1.02,1.02,1.08))]+[rope("lk",[(x,-.10,.06),(x*1.25,-.150,-.06),(x*1.35,-.145,-.18),(x*1.15,-.150,-.29-.2*abs(x))],.023,.010,"jata") for x in(-.082,-.055,-.028,0,.028,.055,.082)]+[lathe("cr",[(.114,.095),(.133,.100),(.138,.120),(.130,.145),(.126,.185),(.142,.200),(.132,.220),(.106,.275),(.112,.290),(.092,.315),(.060,.375),(.066,.390),(.040,.430),(.024,.455),(.032,.470),(.008,.520)],"goldm",sy=1.03,n=56)]+[ball("gm",(.139*math.cos(a),.143*math.sin(a),.120),.012,"dred" if i%2 else "tG",seg=10) for i,a in enumerate([k*PI/10 for k in range(20)])]+[*ramface()]+[ball("er",(s*.106,.0,.060),.022,"skinB",(.5,1,1.3),12) for s in(-1,1)]+[lathe("ek",[(.010,-.03),(.024,-.016),(.012,0)],"goldm",(s*.114,0,.030),n=16) for s in(-1,1)]
    parent(RC,RK["head"]); RK["head"].location=(0,0,1.655)
    Q+=[strip_mesh("shw",[[((-.30+.60*i/20)*(1+.10*w),-.175+.10*abs(i/10-1)**2.2-.020*math.sin(i*1.25+w*3)*(.3+w)-.10*math.sin(min(1,w*1.15)*PI*.55),1.47-.86*w-.10*math.sin(PI*i/20)*(1-w)) for i in range(21)] for w in[j/18 for j in range(19)]],"saffron",.007),strip_mesh("shb",[[((-.30+.60*i/20)*(1+.10*w),-.180+.10*abs(i/10-1)**2.2-.020*math.sin(i*1.25+w*3)*(.3+w)-.10*math.sin(min(1,w*1.15)*PI*.55)-.004,1.47-.86*w) for i in range(21)] for w in(.93,.96,1.0)],"goldm",.005),lathe("nk",[(.088,1.49),(.126,1.478),(.138,1.455),(.110,1.44)],"goldm",sy=.86,n=44)]+[ball("gl",(.20*math.sin(a),.150-.02*abs(math.sin(a)),1.46-.30*math.cos(a)),.028,"marig" if i%3 else "petal",seg=10) for i,a in enumerate([-1.5+3.0*k/20 for k in range(21)])]
    parent(Q,e); RW=empty("RW",(X,11.42,TZ+.60-.72)); RW.rotation_euler=(0,0,PI); e.parent=RW; e.location=(0,0,-.03)
    arms(RK,[(CO,(-.22,.40,1.06),(.22,.40,1.06)),(ASK+.10,(-.22,.40,1.06),(.22,.40,1.06)),(ASK+.70,(-.22,.40,1.06),(.42,.60,1.56)),(FO-.05,(-.22,.40,1.06),(.44,.60,1.50)),(FO,(-.22,.40,1.06),(.22,.40,1.06))],b=.95); rk(RK["head"],[(CO,(-.02,0,0)),(ONE,(-.04,0,0)),(ONE+1.1,(-.14,0,0)),(ASK,(-.14,0,0)),(FO,(-.12,0,0)),(SI,(-.12,0,0))]); visible(RW,[(CO,ASK),(FO,SI)])
    hs=myth3d.hand("ASKH","skinB",1.35,left=False); bend(hs,[(ASK,.42),(ASK+.50,.42),(ASK+1.05,.08),(FO,.14)],.6); ha=empty("ha"); hs["root"].parent=ha; ha.rotation_mode="XYZ"
    keys(ha,"location",[(ASK,(X+.62,9.30,.98)),(ASK+.35,(X+.58,9.24,1.06)),(ASK+1.05,(X+.50,8.92,1.20)),(FO,(X+.49,8.90,1.20))]); keys(ha,"rotation_euler",[(ASK,(.25,-.9,2.62)),(ASK+.40,(.25,-.9,2.62)),(ASK+1.05,(.20,.05,2.58)),(FO,(.22,.08,2.56))]); sl=lathe("slv",[(.056,-.30),(.075,-.32),(.100,-.44),(.125,-.70),(.150,-1.2)],"saffron",n=36); sl.rotation_euler=(-PI/2,0,0); sl.parent=hs["root"]; visible(ha,[(ASK,FO)])
    # big standing lamps: their flames are small, then they grow
    FLM=[]
    for y in(1.0,3.0,5.0,7.0,8.7):
        for s in(-1,1):
            x=X+s*1.92; D_.append(lathe("lp",[(.20,0),(.21,.03),(.10,.08),(.05,.14),(.045,.40),(.075,.46),(.04,.52),(.04,.95),(.07,1.0),(.05,1.05),(.16,1.12),(.19,1.17),(.18,1.18),(.004,1.13)],"brass",(x,y,0),n=28)); f=empty("fe",(x,y,1.14)); fl=flame(1.7); fl.parent=f; FLM.append((f,y)); D_.append(f); d=(abs(y-7)*.10); 
            for k in range(0,int((EM-CO)*FPS),4): t=CO+k/FPS; b=1+1.9*ss((t-(35.95+d))/.35); f.scale=(b**.6,b**.6,b*(1+.12*math.sin(k*1.7+y+s))); f.keyframe_insert("scale",frame=1+t*FPS)
    for k in range(4):
        for s_ in(-1,1):
            for j in range(3):
                y=9.32+.36*k*.5+.0; x=X+s_*(.86+.34*j); y=[8.98,9.28,9.46,9.64][k]; z=[0,.18,.36,.54][k]; D_.append(lathe("db",[(.03,0),(.055,.012),(.072,.035),(.066,.036),(.045,.018),(.004,.014)],"clay",(x,y,z),n=24)); f=flame(1.0); f.location=(x,y,z+.026); D_.append(f)
                for h_ in range(0,int((EM-CO)*FPS),4): t=CO+h_/FPS; b=1+2.6*ss((t-(35.80+.10*k+.05*j))/.35); f.scale=(1.1*b**.6,1.1*b**.6,b*(1+.10*math.sin(h_*1.9+j+k*2+s_))); f.keyframe_insert("scale",frame=1+t*FPS)
    glow=lamp_("glow",(X,6.5,3.2),30,(1,.60,.24),DS,.5,[(CO,14),(35.9,14),(36.6,120),(SI-.05,125),(SI,30),(EM,30)])
    # the men of the court
    CT_=[]
    for i in range(12):
        s=-1 if i%2 else 1; y=1.1+1.12*(i//2)+(.35 if s>0 else 0); x=X+s*(1.12+.10*((i//2)%2)); g=courtier("CO%d"%i,i); e=g["root"]; rz=PI/2 if s>0 else -PI/2; e.location=(x,y,0); CT_.append((g,s,x,y,rz)); visible(e,[(CO,FO)]); ph=q.uniform(0,6)
        A_=ik("L",(-.10,.24,1.05)); B_=ik("R",(.12,.25,1.10)); limb(g,"shL",[(CO,A_[0])]); limb(g,"elL",[(CO,(A_[1],0,0))]); limb(g,"shR",[(CO,B_[0])]); limb(g,"elR",[(CO,(B_[1],0,0))])
        for k in range(0,int((FO-CO)*FPS)+1,2):
            t=CO+k/FPS; am=ss((t-(28.95+.05*(i%4)))/.25)*(1-.55*ss((t-ASK)/1.2)); w=2*PI*(4.2+.35*(i%3)); kf(e,t,location=(x,y,.030*am*abs(math.sin(w*t*.5+ph))),rotation_euler=(.12*am+.085*am*math.sin(w*t*.5+ph),.03*am*math.sin(w*t*.25+ph),rz)); kf(g["head"],t,rotation_euler=(.24*am+.13*am*math.sin(w*t*.5+ph+1),.08*math.sin(ph)*am,(-.45 if s>0 else .45)*(1-am*.6)*(1 if y>3 else -1)*-1))
        kf(e,AM,location=(x,y,0),rotation_euler=(0,0,rz)); kf(g["head"],AM,rotation_euler=(0,0,-.5*s if y<6 else .3*s))
    # the same men, quiet
    for i in range(6):
        g=courtier("CQ%d"%i,i,False); e=g["root"]; x=X-1.25+.02*(i%2); y=2.0+.86*i; e.location=(x,y,0); e.rotation_euler=(0,0,-PI/2+.15); visible(e,[(SI,FE)]); A_=ik("R",(.02,.20,1.28)); limb(g,"shR",[(SI,ik("R",(.20,.12,.85))[0]),(SI+.10+.06*i,ik("R",(.20,.12,.85))[0]),(SI+.50+.06*i,A_[0])]); limb(g,"elR",[(SI,(ik("R",(.20,.12,.85))[1],0,0)),(SI+.10+.06*i,(ik("R",(.20,.12,.85))[1],0,0)),(SI+.50+.06*i,(A_[1],0,0))]); rk(g["head"],[(SI,(0,0,0)),(SI+.15+.05*i,(0,0,0)),(SI+.65+.05*i,(-.40,0,0))])
    snd("cloth",SI+.35,.4,pitch=.8); snd("breath",SI+.12,.35,pitch=.8)
    # Hanuman walks in and leaves orange steps
    HD=hanuman2("HD",("flat","flat"),crown="low",tail_=QA); r=HD["root"]; visible(r,[(CO,LF)]); a0,a1=CO,LF+.1; y0,y1=-1.6,1.35; FOOT=[]
    def footmesh():
        P=[[(.052*math.cos(a)*(1.20 if math.sin(a)>0 else .80),.110*math.sin(a)) for a in[k*PI/12 for k in range(24)]]]; o=plate("fo",P,.004,"sind",(0,0,.003),.001); L=[o]+[ball("tq",(-.046+.023*k,.140-.008*abs(k-1),.003),.0135 if k else .018,"sind",(1,1.2,.25),8) for k in range(5)]; e=empty("fe"); parent(L,e); return e
    for f in range(fr(a0),fr(a1)+1):
        t=(f-1)/FPS; u=(t-a0)/(a1-a0); y=y0+(y1-y0)*u; ph=(y-y0)/1.30*2*PI+.5; kf(r,t,location=(X,y,.03*abs(math.sin(ph))),rotation_euler=(.04,.03*math.sin(ph),0))
        for k,o in(("L",0),("R",PI)): s=math.sin(ph+o); kf(HD["leg"+k],t,rotation_euler=(.50*s-.25*max(0,math.cos(ph+o)),0,0),location=((-.135 if k=="L" else .135),.16*s,.52+.05*max(0,math.cos(ph+o)))); aa=ik2("L" if k=="L" else "R",((-1 if k=="L" else 1)*.40,-.24*s+.05,.80+.05*abs(s))); kf(HD["sh"+k],t,rotation_euler=aa[0]); kf(HD["el"+k],t,rotation_euler=(aa[1],0,0))
    for i in range(-3,5):
        y=y0+(i*.65+.10); s=1 if i%2 else -1; o=footmesh(); o.location=(X+s*.135,y+.12,0); t=a0+(y-y0-.05)/(y1-y0)*(a1-a0); visible(o,[(max(CO,t),LF)]); 
        if t>CO: snd("step_stone",t,.9,pitch=.7); dustcloud("ft%d"%i,(X+s*.135,y+.12,.02),t,[(CO,LF)],.30,260,.05,.6)
    for i in range(12): o=footmesh(); s=1 if i%2 else -1; o.location=(X+s*.135,-.4+.62*i,0); visible(o,[(LF,FO),(AM,SI)])
    jet("wd",(X,-.1,1.2),(0,0,-.1),.35,1800,.0050,CO-1,LF,[(CO,LF)],life=1.6,r0=.6,floor=0,stretch=1,seed=8,g=.5,m="lay2"); snd("door_open",CO+.02,.9,pitch=.6)
    snd("crowd",LF,1.0,dur=ASK-LF-.05,pitch=1.05,**{"in":.05,"out":.15}); snd("cloth",ONE+.3,.2)
    # Hanuman kneels before the throne
    HK_=hanuman2("HK",("flat","flat"),crown="low",tail_=[(0,-.13,.98),(.06,-.34,.84),(.24,-.52,.66),(.48,-.56,.56),(.68,-.48,.55),(.76,-.30,.56),(.70,-.18,.60)]); r=HK_["root"]; visible(r,[(LF,FO),(AM,SI)]); r.location=(X,7.55,-.42); [setattr(HK_["leg"+k],"rotation_euler",(-1.50,0,0)) for k in("L","R")]
    arms(HK_,[(LF,(-.03,.36,1.30),(.03,.36,1.30)),(ASK,(-.03,.36,1.30),(.03,.36,1.30)),(ASK+.8,(-.03,.38,1.34),(.03,.38,1.34)),(AM,(-.03,.36,1.32),(.03,.36,1.32)),(AM+.75,(-.03,.40,1.42),(.03,.40,1.42)),(SI,(-.03,.40,1.42),(.03,.40,1.42))]); rk(HK_["head"],[(LF,(-.80,0,0)),(ASK,(-.95,0,0)),(ASK+.9,(-1.0,0,0)),(FO-.05,(-.95,0,0)),(AM,(-.35,0,0)),(AM+.9,(.14,0,0)),(SI,(.16,0,0))])
    snd("fire_near",35.95,.9,dur=1.25); snd("match",35.95,.8,pitch=.6); snd("match",36.15,.6,pitch=.7)
    # blue feet on the steps
    RF=empty("RF"); d,h=dhoti("pita",.33,.42,1.02,.05,23,1.0,2); LL_=empty("LL"); LR_=empty("LR"); [parent(leg("skinB",s,"goldm",.95),o) for s,o in((-1,LL_),(1,LR_))]; parent([d,strip_mesh("hm",h,"goldm",.004),LL_,LR_],RF); RF.rotation_euler=(0,0,PI); visible(RF,[(FE,EM)]); d.shape_key_add(name="b"); k1=d.shape_key_add(name="s")
    for a,v in zip(k1.data,d.data.vertices): w=max(0,(.98-v.co.z)/.85); a.co=v.co+Vector((0,.10*w*w*(1 if v.co.x>0 else -.35),.02*w))
    S0=[(FE,10.12,.54),(FE+.10,10.12,.54),(FE+.55,9.76,.36),(FE+.62,9.76,.36),(FE+1.08,9.40,.18),(EM,9.36,.18)]
    lk(RF,[(t,(X,y+.0,z)) for t,y,z in S0]); FZ_=.485
    lk(LL_,[(FE,(-.115,.02,FZ_)),(FE+.62,(-.115,-.16,FZ_+.18)),(FE+.86,(-.115,.12,FZ_+.20)),(FE+1.10,(-.115,.05,FZ_)),(EM,(-.115,.05,FZ_))]); lk(LR_,[(FE,(.115,.06,FZ_+.05)),(FE+.28,(.115,.22,FZ_+.14)),(FE+.55,(.115,.12,FZ_)),(FE+.80,(.115,-.02,FZ_+.06)),(FE+1.10,(.115,-.15,FZ_+.18)),(EM,(.115,-.15,FZ_+.18))]); [ (setattr(k1,"value",v),k1.keyframe_insert("value",frame=1+t*FPS)) for t,v in((FE,.2),(FE+.35,1),(FE+.62,.3),(FE+.9,-.2),(EM,.4))]
    snd("step_stone",FE+.53,.9,pitch=.8); snd("step_stone",FE+1.08,1.0,pitch=.75); snd("coins",FE+.54,.18,pitch=1.6); snd("cloth",FE+.2,.45)
    for i in range(26): o=ball("pt",(X+q.uniform(-1.2,1.2),q.uniform(8.5,9.16),.012),.022,q.choice(["petal","marig","dred"]),(1.3,.8,.25),8); D_.append(o)
    [visible(o,DS) for o in D_]; visible(RW,[(CO,ASK),(FO,SI)])
    ar("Ds",(X+.6,12.3,4.4),(X,6.0,.6),200,(1,.64,.34),[(CO,ONE),(ASK,EM)],2.2,2.2); ar("Ds2",(X+1.6,10.2,4.2),(X,6.0,.8),150,(1,.68,.38),[(ONE,ASK)],1.6,1.6); ar("Dk",(X-2.2,-2.6,4.4),(X,3.0,1.0),170,(1,.84,.66),DS,2.2,2.2); ar("Dt",(X+.5,5.0,6.0),(X,5.0,0),150,(1,.80,.60),DS,3.0,5.0); ar("Df",(X+1.7,7.2,1.7),(X,9.8,.4),62,(1,.86,.70),[(FE,EM)],.9,.9); ar("Dram",(X-1.3,8.2,3.6),(X,11.4,2.1),75,(1,.86,.70),[(AM,SI)],1.2,1.2); ar("Drb",(X+1.2,13.3,3.4),(X,11.4,2.0),13,(1,.80,.60),[(ONE,ASK)],.9,.9); ar("Dask",(X+1.5,10.2,2.6),(X+.2,8.6,1.2),30,(1,.86,.70),[(ASK,FO)],.8,.8); ar("Dq",(X+1.4,3.2,2.2),(X-1.3,4.2,1.4),62,(1,.82,.62),[(SI,FE)],1.2,1.2); ar("Dq2",(X+.2,1.0,2.4),(X+1.2,2.6,1.4),46,(1,.84,.66),[(LF,ONE)],1.2,1.2)
# ================================================ E: folded hands (x=240) and the embrace (x=280) ================================================
if on("E"):
    X=240; ES=[(FO,AM)]; E_=[]; m_("bokA",(1,.6,.25),.9,Emission_Color=(1,.34,.06,1),Emission_Strength=1.5); m_("bokB",(1,.75,.45),.9,Emission_Color=(1,.50,.14,1),Emission_Strength=1.2); m_("ebk",(.17,.055,.035),.95); E_.append(box("bk",(X,7,1),(16,.1,12),"ebk",0))
    for i in range(44): a=q.uniform(-3.4,3.4); b=q.uniform(-3.0,4.2); E_.append(cyl("bo",(X+a,6.2+q.uniform(-.4,.4),1+b),q.uniform(.10,.26),.02,"bokA" if i%2 else "bokB",rot=(PI/2,0,0),n=28,bev=0))
    HH=empty("HH",(X,0,1.0))
    for s in(-1,1):
        h=myth3d.hand("PH%d"%s,"dFur",1.55,left=s>0,bangle=True); bend(h,[(FO,.03)],.25); e=h["root"]; e.rotation_mode="XYZ"; e.rotation_euler=Euler((PI/2,0,0)).to_matrix().to_4x4().to_euler(); ho=empty("ho",(s*.030,0,0)); e.parent=ho; ho.rotation_euler=(0,0,PI/2 if s<0 else -PI/2); ho.parent=HH
    for t,x,y,z in((FO,.0,.0,0),(FO+.35,.05,.0,.02),(FO+1.1,.02,.03,-.01),(AM,.04,-.02,.02)): kf(HH,t,rotation_euler=(x-.10,y,.20),location=(X,0,1.0+z))
    E_.append(HH); jet("hp",(X,-.02,1.06),(0,0,-.15),.16,1500,.0036,FO-.3,AM,ES,life=.95,r0=.10,floor=0,stretch=1.3,seed=3,g=2.2,m="sind"); snd("sprinkle",FO+.15,.45,pitch=1.1); snd("fist" if False else "leather",FO+.12,.4)
    [visible(o,ES) for o in E_]; ar("Ek",(X-1.0,-1.3,1.9),(X,0,1.05),22,(1,.86,.70),ES,.7,.7); ar("Er",(X+.9,.9,1.7),(X,0,1.05),26,(1,.60,.28),ES,.5,.9); ar("Eb",(X-1.1,.7,.8),(X,0,1.05),8,(1,.5,.25),ES,.5,.8)
    X=280; GS=[(EM,BK)]; G=[]; skygrad("gbk",(1,.26,.03),(1,.58,.16),1.15,.3,4.4); G.append(box("bk",(X,8,1.5),(20,.1,14),"ebk",0)); G.append(cyl("sn",(X+.15,7.4,2.25),2.3,.02,"gbk",rot=(PI/2,0,0),n=80,bev=0)); 
    for s in(-1,1): G+=column_(X+s*2.3,5.2,5.4,.24,"cw2" if "cw2" in M else "dstone",-.6)
    HE=hanuman2("HE",("flat","flat"),crown="low",tail_=[(0,-.13,.98),(.16,-.34,.84),(.42,-.46,.86),(.60,-.42,1.06),(.62,-.36,1.30),(.56,-.32,1.42)]); r=HE["root"]; keys(r,"location",[(EM,(X,-.02,0)),(41.0,(X,.0,0)),(41.15,(X,-.035,0)),(41.5,(X,-.01,0)),(BK,(X,-.012,0))]); keys(r,"rotation_euler",[(EM,(.02,0,0)),(41.0,(.02,0,0)),(41.2,(-.02,.015,0)),(BK,(.03,.02,0))]); G.append(r)
    arms(HE,[(EM,(-.36,.10,.86),(.36,.10,.86)),(41.05,(-.36,.10,.86),(.36,.10,.86)),(41.55,(-.40,.50,1.25),(.40,.50,1.25)),(BK,(-.38,.56,1.30),(.38,.56,1.30))]); rk(HE["head"],[(EM,(.0,0,0)),(41.05,(.0,0,0)),(41.55,(-.18,-.20,0)),(BK,(-.22,-.24,0))])
    # Ram's arms come round from the front
    for s,z,t0_,az in((-1,1.36,40.10,.42),(1,1.14,40.22,.18)):
        h=myth3d.hand("RH%d"%s,"skinB",1.62,left=s<0); bend(h,[(EM,.10),(40.7,.10),(41.05,.02),(BK,.10)],.5); e=h["root"]; ho=empty("hoR"); e.parent=ho; e.rotation_euler=(-PI/2,0,0); e.rotation_euler=Matrix(((0,0,0),(0,0,0),(0,0,0))).to_euler() if False else (0,0,0); ho.rotation_mode="QUATERNION"
        def ori(yaw,roll_,pitch): F=Vector((-s*math.cos(yaw)*math.cos(pitch),-math.sin(yaw)*math.cos(pitch),math.sin(pitch))).normalized(); Pm=Vector((-s*math.sin(yaw)*-1*0,1,0)); Pm=(Pm-F*Pm.dot(F)).normalized(); Xx=F.cross(Pm).normalized(); return Matrix((Xx,F,Pm)).transposed().to_quaternion()
        y_=-.235
        for t,x,y,zz,yaw,p in((EM,s*.95,.30,z-.05,.75,az),(t0_,s*.86,.10,z-.02,.75,az),(t0_+.45,s*.50,-.24,z,.35,az),(41.02,s*.215,-.262,z,-.12,az),(41.20,s*.190,y_-.028,z,-.16,az),(BK,s*.180,y_-.030,z+.005,-.16,az)): kf(ho,t,location=(X+x,y,zz),rotation_quaternion=ori(yaw,0,p))
        sl=lathe("slv",[(.075,-.36),(.092,-.38),(.118,-.50),(.135,-.70),(.150,-1.1),(.155,-1.6)],"saffron",n=36,rot=(-PI/2,0,0)); sl.parent=e; sl.rotation_euler=(-PI/2,0,0); sl2=lathe("slg",[(.074,-.355),(.096,-.372),(.098,-.395),(.092,-.40)],"goldm",n=36,rot=(-PI/2,0,0)); sl2.parent=e; G.append(ho)
    jet("hug",(X,-.27,1.25),(0,-.25,.25),.75,9000,.0036,41.0,41.18,GS,life=1.5,r0=.26,floor=0,stretch=1.0,seed=5,g=1.0,m="sind"); snd("cloth",40.35,.5); snd("leather",41.0,.9,pitch=.7); snd("fist",41.02,.8,pitch=.6); snd("sprinkle",41.1,.4)
    [visible(o,GS) for o in G]; ar("Gk",(X-1.8,-2.2,2.8),(X,0,1.3),70,(1,.84,.66),GS,1,1); ar("Gr",(X+1.9,1.4,2.6),(X,0,1.4),110,(1,.60,.28),GS,.9,1.6); ar("Gl",(X-1.9,1.2,2.2),(X,0,1.4),70,(1,.62,.32),GS,.8,1.4); ar("Gf",(X+1.4,-2.2,1.0),(X,0,1.2),14,(.6,.72,1),GS,1,1)
thr(THR_); world((.40,.36,.42),.16)
# ================================================ camera ================================================
A=lambda x,*p:[(x+a,b,z) for a,b,z in p]
SH_=[(HK,*A(0,(-.25,-2.80,1.25),(0,0,1.97),(-.15,-2.42,1.35),(0,0,2.00))),
 (K2,*A(0,(-.55,-1.95,2.02),(-.02,0,2.02),(-.30,-1.45,2.10),(0,0,2.12))),
 (RA,*A(0,(.30,-3.20,.60),(.02,-1.7,.24),(.16,-2.85,.44),(.02,-1.7,.16))),
 (LA,*A(-16,(.26,-1.12,.40),(0,0,.17),(-.20,-.88,.27),(0,0,.13))),
 (PL,*A(0,(.30,-1.70,1.00),(.22,-.2,.70),(.24,-1.45,.94),(.20,-.2,.71))),
 (BA,*A(-8,(.05,-1.30,.92),(.0,.05,.03),(-.04,-1.12,.76),(.0,.05,.03))),
 (AY,*A(60,(-.50,-2.5,1.55),(.30,1.5,1.44),(-.28,-1.35,1.58),(.32,1.5,1.40))),
 (PN,*A(75,(.0,-1.05,.42),(-.03,0,.23),(-.05,-.85,.38),(-.05,0,.25))),
 (AS,*A(60,(-.55,-3.35,1.70),(-.18,1.0,1.36),(-.45,-2.85,1.68),(-.12,1.0,1.40))),
 (FL,*A(75,(-.50,-1.30,.40),(-.55,.1,.34),(-.58,-1.05,.36),(-.60,.1,.38))),
 (TH,*A(120,(.12,-3.45,1.42),(.10,0,1.32),(.0,-3.0,1.50),(.03,0,1.36))),
 (PO,*A(120,(.55,-1.75,.62),(.88,.7,.55),(.80,-1.05,.80),(.95,.7,.52))),
 (LI,*A(120,(.35,-3.05,1.35),(0,.1,1.78),(-.20,-2.75,1.25),(0,.1,1.80))),
 (DN,*A(120,(-.55,-2.05,1.95),(0,0,1.75),(-.35,-1.95,.75),(0,0,.42))),
 (CO,*A(200,(.45,-4.6,1.15),(0,2.0,1.35),(.30,-1.75,1.30),(0,4.0,1.35))),
 (LF,*A(200,(-.62,.95,1.62),(1.05,2.75,1.40),(-.50,1.45,1.60),(1.12,3.10,1.42))),
 (ONE,*A(200,(-.72,13.45,2.95),(.22,8.6,1.32),(-.62,13.15,2.80),(.24,8.6,1.36))),
 (ASK,*A(200,(1.05,9.75,1.62),(-.05,7.7,.92),(.88,9.45,1.56),(-.05,7.6,.95))),
 (FO,*A(240,(-.05,-1.02,1.10),(0,0,1.03),(.10,-.86,1.12),(0,0,1.05))),
 (AM,*A(200,(.80,4.95,1.22),(-.16,9.6,1.50),(.62,4.40,1.42),(-.16,9.6,1.60))),
 (SI,*A(200,(.55,2.0,1.55),(-1.25,3.6,1.40),(.40,2.6,1.55),(-1.25,4.3,1.40))),
 (FE,*A(200,(.42,8.72,.62),(0,9.95,.74),(.32,8.30,.42),(0,9.45,.44))),
 (EM,*A(280,(.24,-1.95,1.58),(0,0,1.36),(.04,-1.45,1.48),(0,0,1.32))),
 (BK,*A(0,(-.40,-4.2,1.50),(0,-.3,1.15),(-.05,-3.5,.80),(.02,-1.2,.52))),
 (PR,*A(0,(.14,-3.05,.42),(.05,-1.9,.10),(.03,-3.60,.62),(.03,-1.5,.44)))]
shots(SH_,END); cut_holds(CUTS_)
LB={}
if on("T"): a1=empty("a1",(.02,-1.0,.98)); a2=empty("a2",(-16,.4,.50)); LB.update(RP=(a1,(0,0,0)),RQ=(a2,(0,0,0)))
if on("R"): a3=empty("a3",(60.25,2.3,3.15)); LB.update(AY=(a3,(0,0,0)))
if on("F"): a4=empty("a4",(75,.6,.62)); LB.update(AZ=(a4,(0,0,0)))
finish(END,LB)
