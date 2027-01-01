"""mythical_Minds 07: one grain of rice feeds ten thousand. x=300 the hill with the guests (hook, crowd), x=0 the camp in the forest (vessel on a stone at (0,0)), x=12 the leaf plates, x=600 the river, x=900 the evening."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from camp import *
END=48.45; q=random.Random(7); ONLY=os.environ.get("ONLY",""); on=lambda k:not ONLY or k in ONLY
c=[0,2.98,4.45,7.20,8.94,10.96,12.30,14.05,16.05,17.94,20.55,22.58,23.58,25.98,27.08,29.46,32.21,33.98,35.81,36.62,37.26,40.17,42.85,44.27,45.50]; c=[(fr(x)-1)/FPS for x in c]; CUTS_=c[1:]
HK,GR,FC,PO,RU,EM,EA,DU,CR,CU,RV,TA,PR,KR,SI,TE,BR,RI,P1,P2,R2,BE,GO,L1,L2=c
HILL=[(HK,FC),(CR,CU)]; CAMP=[(FC,CR),(CU,RV),(TA,R2)]; RIV=[(RV,TA),(R2,L1)]; EVE=[(L1,END+1)]; PZ=.38
rx=lambda a:Euler((a,0,0)).to_matrix()
def tipped(v,X,Y,t,a,s=1.0,z=0):
    """the vessel rolls forward (to -y) on its belly by the angle a"""
    h=(.225+.075*ss(a/.7))*s; kf(v,t,location=Vector((X,Y-.28*s*a,z+h))+rx(a)@Vector((0,0,-.225*s)),rotation_euler=(a,0,0),scale=(s,)*3)
TREES=[tree(1),tree(2,10.5,.28,spread=2.9),tree(3,8,.20,spread=2.2)]; TU=[]
for i in range(4): o=tuft(i,.20+.04*i,18); TU.append(o)
def grass(name,P,spans,s=1.0,i0=0):
    for i in range(4):
        o=bpy.data.objects.new("tf",TU[i].data); C.objects.link(o); o.scale=(s*(1+.15*i),)*3; o.rotation_euler=(0,0,i*1.7); people(name+str(i),o,[p for k,p in enumerate(P) if k%4==i],spans)
# ================================================ H: the hill with ten thousand guests ================================================
if on("H"):
    X=300; hz=lambda y:-.95+.050*max(0,y-2)+.00052*max(0,y-20)**2
    g_=terrain("hg",X,75,220,160,110,lambda a,b,N_:hz(b)+.10*N_.noise((a*.2,b*.2,1)),"hillg"); visible(g_,HILL)
    sl=rope("slab",[(0,0,0),(0,0,.1)],1,1,"slabS"); bpy.data.objects.remove(sl)
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1); from mathutils import noise as nz_
    for v in bm.verts: p=v.co.copy(); d=1+.16*nz_.noise(p*1.4)+.05*nz_.noise(p*4); p=Vector((p.x*1.5*d,p.y*1.05*d,p.z*.9*d)); p.z=min(p.z,.42+.012*nz_.noise(p*3)); v.co=p
    me=bpy.data.meshes.new("slab"); bm.to_mesh(me); bm.free(); slab=link(bpy.data.objects.new("slab",me),"slabS"); smooth(slab); slab.location=(X,.05,-.432); visible(slab,[(HK,FC)])
    # the banana leaf in front of the vessel
    def banana(name,loc,rz,L_=1.05,W_=.40):
        rows=[]
        for j in range(33):
            t=j/32; w=W_*.5*math.sin(PI*min(1,.03+.97*t))**.55; rows.append([(w*u,-L_*t,.012+.020*abs(u)**1.5+.006*math.sin(t*9)+.004*math.sin(t*70)*abs(u)) for u in[-1+i/7 for i in range(15)]])
        e=empty(name,loc); parent([strip_mesh("bl",rows,"banL",.004),rope("bm",[(0,-L_*t,.0165+.006*math.sin(t*9)) for t in(0,.12,.25,.37,.5,.62,.5,.75,.98)],.008,.003,"tulv")],e); e.rotation_euler=(0,0,rz); return e
    BL=banana("BL",(X+.02,.10,.0),.10); visible(BL,[(HK,FC)])
    VH=vessel("VH"); visible(VH,[(HK,FC)])
    TH=lambda t:.30+1.28*ss(t/.62)-.16*ss((t-.66)/.30)+(.05*math.exp(-3.2*(t-.96))*math.sin(9*(t-.96)) if t>.96 else 0)
    for k in range(0,110): t=k/24; tipped(VH,X,.66,t,TH(t),1.35)
    GZ=.026; G1=grainmesh(.165,"riceG",36,"G1"); grp=.012
    for k in range(0,110):
        t=k/24; u=max(0,min(1,(t-.42)/1.10)); w=1-(1-u)**2; y=.33-.79*w; z=GZ+grp+.15*(1-ss((u-.02)/.25))+(.030*abs(math.sin((u-.27)*PI/.2))*math.exp(-6*(u-.27)) if u>.27 else 0)+.0*t
        rock=(.22*math.exp(-2.4*(t-1.52))*math.sin(8*(t-1.52)) if t>1.52 else 0); kf(G1,t,location=(X+.02+.05*w,y,z),rotation_euler=(.66*w/grp*.35+rock,0,.35*w))
    lin(G1); visible(G1,[(.40,FC)])
    snd("metal_heavy",.10,1.2,pitch=.75); snd("metal_plate_heavy",.62,1.1,pitch=.8); snd("metal",.95,.5,pitch=.8); snd("dice",.78,.7,pitch=1.3); snd("dice",1.02,.5,pitch=1.4); snd("wood_light",1.30,.35,pitch=1.7)
    # the guests: about ten thousand, all in six objects
    KD=[disciple(i,("carry","side","fold")[i%3]) for i in range(8)]; PT=[[] for _ in KD]; y=11.0; n=0
    while y<150:
        W_=7+y*.52; x=-W_+q.uniform(0,1)
        while x<W_:
            if not(abs(x)<.5 and y<12): PT[q.randrange(8)].append((X+x+q.uniform(-.3,.3),y+q.uniform(-.35,.35),hz(y))); n+=1
            x+=q.uniform(.85,1.35)
        y+=1.05 if y<70 else 1.4
    print("guests",n)
    for i,(m_e,P) in enumerate(zip(KD,PT)):
        o=bpy.data.objects.new("dsc",m_e); C.objects.link(o); o.rotation_euler=(0,0,PI+(i%3-1)*.12); o.scale=(1+.03*(i%4),)*3; G=people("cr%d"%i,o,[(a,b,h) for a,b,h in P],HILL)
        for k in range(0,110,3): t=k/24; kf(G,t,location=(.03*math.sin(2*t+i),-.35*t,.035*abs(math.sin(4.2*t+i*1.1))-.0175*t))
        for k in range(0,50,2): t=CR+k/24; kf(G,t,location=(.04*math.sin(4.2*t+i),-1.25*(t-CR),.05*abs(math.sin(5*t+i*1.1))-.06*(t-CR)))
    snd("crowd",1.95,.55,dur=1.0); snd("crowd",CR,1.0,dur=CU-CR-.05); [snd("step_grass",CR+.15+.3*k,.45,pitch=.9+.06*(k%3)) for k in range(6)]
    grass("hgr",[(X+(a:=q.uniform(-1,1)*(3+b*.5)),b,hz(b)-.02) for b in[3+14*q.random()**1.3 for _ in range(900)] if 1],HILL,1.5)
    light("SUN","Hs",(6,9,6.0),(0,0,0),4.2,(1,.72,.42),HILL,angle=.03); light("SUN","Hf",(-4,-8,7),(0,0,0),1.25,(.95,.86,.80),HILL,angle=.5)
    ar("Hk",(X-1.5,-1.5,1.9),(X,.1,.2),34,(1,.90,.76),[(HK,FC)],.9,.9); ar("Hr",(X+1.5,1.2,1.3),(X,.2,.3),26,(1,.66,.34),[(HK,FC)],.4,1.2)
# ================================================ F: the camp ================================================
if on("F"):
    gh=lambda a,b,N_=None:(.30*noise.noise((a*.11,b*.11,1))+.10*noise.noise((a*.35,b*.35,4)))*min(1,max(0,(math.hypot(a,b)-3.5)/5))*min(1,max(0,(math.hypot(a-12,b)-2)/3))+.02*noise.noise((a*1.3,b*1.3,2))
    G_=terrain("gf",5,8,64,64,150,gh,"gnd"); F_=[G_]
    r1=random.Random(5); spots=[]
    while len(spots)<62:
        a,b=r1.uniform(-24,34),r1.uniform(-15,38)
        if (abs(a)<4.6 and -14<b<7.5) or (abs(a-12)<3.6 and -7<b<5) or (abs(a-.5)<1.6 and b>0) : continue
        if all(math.dist((a,b),s)>2.7 for s in spots): spots.append((a,b))
    for i,(a,b) in enumerate(spots): F_.append(inst("TR",TREES[i%3],(a,b,gh(a,b)-.05),r1.uniform(0,6.28),r1.uniform(.85,1.35)))
    r1=random.Random(6); gp=[]
    while len(gp)<2600:
        a,b=r1.uniform(-9,18),r1.uniform(-7,16); d=math.hypot(a,b)
        if d<1.25 or (d<4.2 and r1.random()<.80) or (abs(a)<.7 and b<0) or math.hypot(a-12,b*1.8)<1.9: continue
        gp.append((a,b,gh(a,b)-.01))
    grass("fg",gp,CAMP,1.0)
    for i in range(170): a,b=r1.uniform(-5,16),r1.uniform(-4,7); o=box("lf",(a,b,gh(a,b)+.018),(.075,.040,.003),("rbB","rbC","plateR")[i%3],0,rot=(r1.uniform(-.3,.3),r1.uniform(-.3,.3),r1.uniform(0,6))); F_.append(o) if math.hypot(a,b)>.9 else bpy.data.objects.remove(o)
    # the stone with the vessel
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=5,radius=1)
    for v in bm.verts: p=v.co.copy(); d=1+.18*noise.noise(p*1.3+Vector((3,1,2)))+.05*noise.noise(p*4); p=Vector((p.x*.86*d,p.y*.74*d,p.z*.62*d)); p.z=min(p.z,.38+.008*noise.noise(p*4)); v.co=p
    me=bpy.data.meshes.new("stn"); bm.to_mesh(me); bm.free(); o=link(bpy.data.objects.new("stn",me),"slabS"); smooth(o); F_.append(o)
    # leaf hut, fire, water pots
    hut=empty("hut",(-2.9,5.2,0)); hp=[lathe("hr",[(2.15,1.25),(2.20,1.28),(1.55,2.0),(.85,2.75),(.16,3.5),(.05,3.7)],"straw",n=40),lathe("hw",[(1.45,0),(1.45,1.7)],"straw",n=40)]+[rope("hs",[((2.16-.25*k)*math.cos(a),(2.16-.25*k)*math.sin(a),1.24+.29*k) for k in range(8)],.05,.03,"straw") for a in[2*PI*j/44 for j in range(44)]]+[box("dr",(.55,-1.36,.72),(.85,.25,1.44),"ink",.05,rot=(0,0,.38))]+[cyl("hp",(1.9*math.cos(a),1.9*math.sin(a),.65),.045,1.3,"bowm",n=12) for a in[2*PI*j/8+.2 for j in range(8)]]; parent(hp,hut); F_.append(hut)
    FIX,FIY=1.75,1.0; fire=empty("fire",(FIX,FIY,0)); parent([ball("fs",(.34*math.cos(a),.34*math.sin(a),.05),.10,"slabS",(1.1,1,.8),14) for a in[2*PI*j/10 for j in range(10)]]+[cyl("lg",(.0,0,.08+.03*(j%2)),.040,.62,"barkT",n=12,rot=(PI/2-.12,0,j*1.05)) for j in range(3)],fire); F_.append(fire); FL=[]
    for i in range(6): f=flame(2.6+.5*(i%3)); f.location=(FIX+.11*math.cos(i*2.1),FIY+.11*math.sin(i*2.1),.10); FL.append(f)
    for f_,f in enumerate(FL):
        for k in range(int(FC*FPS),int(R2*FPS)+2,3):
            t=k/24; w=1-.94*ss((t-18.75)/.35) if CU<=t<RV else 1; f.scale=(w**.5*q.uniform(.9,1.1),w**.5,w*q.uniform(.75,1.25)+.001); f.rotation_euler=(q.uniform(-.12,.12)+(.9 if CU<=t<RV and t>18.3 else 0),q.uniform(-.12,.12),0); [f.keyframe_insert(p,frame=1+k) for p in("scale","rotation_euler")]
        visible(f,CAMP)
    pot=lambda s,x,y:lathe("wp",[(.06*s,0),(.14*s,.02*s),(.20*s,.12*s),(.19*s,.22*s),(.10*s,.30*s),(.09*s,.33*s),(.13*s,.37*s),(.12*s,.37*s)],"clay",(x,y,gh(x,y)),n=40); F_+=[pot(1,-1.55,2.2),pot(.8,-1.95,1.8),pot(1.1,-2.1,2.5)]
    [visible(o,CAMP) for o in F_]
    # ---- the vessel
    V=vessel("V"); visible(V,[(a,b) for a,b in CAMP]); kf(V,FC,location=(0,0,PZ),rotation_euler=(0,0,0))
    emis_=lambda m,L:[(lambda B:(setattr(B,"default_value",v),B.keyframe_insert("default_value",frame=1+t*FPS)))(next(n for n in M[m].node_tree.nodes if n.type=="BSDF_PRINCIPLED").inputs["Emission Strength"]) for t,v in L]
    emis_("dhG",[(FC,5),(EM+.25,5),(EM+.95,0),(END,0)])
    ld=cyl("gd",(0,0,PZ+.30),.20,.004,"dhG",bev=0); ld.visible_shadow=False; visible(ld,[(FC,PO),(RU,EM)]); hpR=inst("hpR",heap(.27,.085,520,.030,9),(0,0,PZ+.27)); visible(hpR,[(RU,EA)])
    for t,z,s in((RU,.315,1),(EM+.30,.315,1),(EM+1.05,.055,.55),(EA,.03,.25)): kf(hpR,t,location=(0,0,PZ+z),scale=(s*.80,s*.80,s*.7))
    hpR2=inst("hx",hpR.data,(0,0,0)); bpy.data.objects.remove(hpR2)
    pt("Vg",(0,0,PZ+.44),0,(1,.66,.28),[(FC,PO),(RU,EA)],.06,[(FC,16),(PO,20),(RU,8),(EM+.25,8),(EM+.95,0),(EA,0)])
    # FC: five brothers and the vessel that feeds everybody, seen from behind
    def brother(i):
        sk=("skinN","skD1","skD0")[i%3]; g=krishna2("PB%d"%i,True,False); e=g["root"]
        for nm in [o.name for o in kids(e) if o.name.split(".")[0] in("cr","lf","gm","pfe","gl","flu","cu","cb","shw","ek")]:
            if nm in bpy.data.objects: [bpy.data.objects.remove(z) for z in reversed(kids(bpy.data.objects[nm]))]
        for o in kids(e):
            if o.type in("MESH","CURVE") and o.data.materials:
                for j in range(len(o.data.materials)):
                    if o.data.materials[j]==M["skinB"]: o.data.materials[j]=M[sk]
                    if o.data.materials[j]==M["pita"]: o.data.materials[j]=M[("cream","rbD","rbB")[i%3]]
        parent([ball("bun",(0,-.05,.245),.060,"jata",(1,1,1.1)),lathe("br",[(.044,.20),(.055,.206),(.044,.212)],"bowm",(0,-.05,0),n=20),drape(("marig","cream","rbD")[i%3],.55)],g["head"])
        sh=[o for o in g["head"].children if o.name.startswith("shw")][0]; sh.parent=g["inner"]; arms(g,[(0,(-.20,.34,1.02),(.20,.34,1.02))],b=.88); return bake("PAND%d"%i,e)
    BRO=[brother(i) for i in range(3)]; BP=[(-1.28,-.95,1.0,1),(-.68,-1.62,1.08,0),(.72,-1.62,1.0,2),(1.34,-.90,.97,0),(-1.55,.10,.97,2)]
    for i,(x,y,s,k) in enumerate(BP):
        o=inst("bro",BRO[k],(x,y,0),math.atan2(-y,-x)-PI/2,s); visible(o,[(FC,PO)])
        for j in range(0,68,4): t=FC+j/24; kf(o,t,rotation_euler=(.03*math.sin(1.7*t+i),.02*math.sin(1.3*t+i*2),math.atan2(-y,-x)-PI/2))
        p_=inst("lp",leafplate(.17,i),(x*.60,y*.60,.02),i); visible(p_,[(FC,PO)]); h_=inst("hp",heap(.105,.060,240,.022,20+i%2),(x*.60,y*.60,.030)); visible(h_,[(FC,PO)])
    snd("fire_near",FC+.1,.5,dur=2.5); snd("bird",FC+.6,.35)
    # PO: rice without end, one plate after the other
    Y0=12; VP=vessel("VP"); visible(VP,[(PO,RU)]); PL=[leafplate(.20,30+k) for k in range(3)]; HP_=[heap(.145,.105,520,.026,40+k) for k in range(2)]
    vx=lambda t:Y0-.92+1.30*ss((t-PO-.05)/(RU-PO)) ; vx=lambda t:Y0-.72+1.02*(t-PO)
    for k in range(0,46):
        t=PO+k/24; a=1.62+.05*math.sin(9*(t-PO)); s=.72; p=Vector((vx(t),.30,.80)); kf(VP,t,location=p+rx(a)@Vector((0,0,-.3*s)),rotation_euler=(a,.10*math.sin(5*(t-PO)),0),scale=(s,)*3)
    for i in range(-2,5):
        x=Y0-.52+.46*i; o=inst("pl",PL[i%3],(x,-.02,.012),i); visible(o,[(PO,RU)]); h_=inst("hp",HP_[i%2],(x,-.02,.028),i*1.3); t0=PO+(x-.13-(Y0-.72))/1.02; 
        if t0<PO-.05: kf(h_,PO,scale=(1,1,1))
        else: kf(h_,PO,scale=(.02,.02,.02)); kf(h_,t0,scale=(.02,.02,.02)); kf(h_,t0+.30,scale=(1,1,1))
        visible(h_,[(max(PO,t0),RU)])
    for i in range(2): o=inst("pl",PL[i],(Y0+.05+.5*i,.46,.012),i); visible(o,[(PO,RU)]); o=inst("hp",HP_[i],(Y0+.05+.5*i,.46,.028),i); visible(o,[(PO,RU)])
    J=jet("pr",(0,-.0,0),(0,-.42,-.55),.16,900,.0075,PO-1,RU+.5,[(PO,RU)],life=.46,r0=.055,floor=-.72,stretch=2.1,m="rice"); 
    for k in range(0,46): t=PO+k/24; kf(J,t,location=(vx(t),.26,.77))
    lin(J); snd("sprinkle",PO+.02,1.1,dur=1.65,pitch=.8); snd("leaves",PO+.35,.4); snd("leaves",PO+.85,.4)
    for s in(-1,1):   # her hands carry it
        h=bighand("PH%d"%s,s>0,1.0,"skinF",furry=False,bangle=False); hkeys(h["root"],[(PO+k/24,(vx(PO+k/24)+s*.232,.20,.86),(-s*.28,-.10,-.95),(-s*.95,0,.28)) for k in range(0,46,3)]); grip(h,[(PO,.35)],.6); hvis(h,[(PO,RU)])
        sv=[lathe("bg",[(.036,-.004),(.0415,0),(.036,.004)],("goldm","dred","goldm")[i%3],(0,-.105-.0125*i,0),n=32,rot=(PI/2,0,0)) for i in range(5)]; parent(sv,h["root"]); [visible(z,[(PO,RU)]) for z in sv]
    # RU: one condition: she puts down her empty plate. EM: the light goes out
    DP=inst("DP",leafplate(.19,50),(0,0,0),.4); DPx=(.43,-.40); h=bighand("RH",True,1.0,"skinF",furry=False,bangle=False); a=[(RU,.62),(RU+.85,.046),(RU+1.20,.046),(RU+1.95,.40)]
    hkeys(h["root"],[(RU,(.72,-.52,PZ+.50),(-.70,.45,-.35),(-.30,.25,.90)),(RU+.85,(.605,-.50,PZ+.030),(-.80,.50,-.05),(-.10,.20,.95)),(RU+1.15,(.62,-.51,PZ+.030),(-.80,.50,-.05),(-.10,.20,.95)),(RU+1.9,(1.05,-.70,PZ+.20),(-.80,.50,-.05),(-.10,.20,.95))]); grip(h,[(RU,.20)],.7); hvis(h,[(RU,EM)])
    sv=[lathe("bg",[(.036,-.004),(.0415,0),(.036,.004)],("goldm","dred","goldm")[i%3],(0,-.105-.0125*i,0),n=32,rot=(PI/2,0,0)) for i in range(5)]; parent(sv,h["root"]); [visible(z,[(RU,EM)]) for z in sv]
    for t,x,y,z,r in((RU,DPx[0]+.05,DPx[1]-.03,PZ+.52,.25),(RU+.85,*DPx,PZ+.008,0),(EM,*DPx,PZ+.008,0)): kf(DP,t,location=(x,y,z),rotation_euler=(r,0,.4))
    visible(DP,[(RU,DU)]); snd("leaves",RU+.85,.9,pitch=.9); snd("chain",RU+.45,.3,pitch=2); snd("fire_near",EM,.3,dur=.6,pitch=1.2); snd("sprinkle",EM+.3,.7,dur=.75,pitch=.9); snd("breath",EM+.75,.5,pitch=.7)
    # ---- Draupadi
    DR=draupadi("DR"); r=DR["root"]; visible(r,[(EA,DU),(PR,KR),(KR,SI)])
    def armsF(g,L):
        for i,k in((1,"L"),(2,"R")): X_=near([(x[0],ik(k,x[i])) for x in L]); rk(g["sh"+k],[(t,a) for t,a,e in X_]); rk(g["el"+k],[(t,(e,0,0)) for t,a,e in X_])
    kf(r,EA,location=(.10,-.98,0),rotation_euler=(0,0,0)); kf(r,PR,location=(-.02,-1.02,0),rotation_euler=(0,0,0)); kf(r,KR,location=(-.75,-.45,0),rotation_euler=(0,0,-.9))
    armsF(DR,[(EA,(-.16,.34,1.02),(.16,.34,1.02)),(EA+.5,(-.10,.30,.98),(.10,.30,.98)),(13.60,(-.10,.30,.98),(.10,.30,.98)),(13.95,(-.14,.24,1.15),(.06,.20,1.22)),(PR,(-.03,.25,1.22),(.03,.25,1.22)),(KR,(-.03,.25,1.22),(.03,.25,1.22))])
    rk(DR["head"],[(EA,(.22,0,0)),(13.45,(.22,0,0)),(13.85,(-.02,0,-.75)),(DU-.06,(-.02,0,-.80)),(PR,(-.06,0,0)),(24.25,(-.06,0,0)),(24.95,(.30,0,0)),(KR-.06,(.32,0,0)),(KR,(.10,0,.2)),(26.6,(-.05,0,.55))])
    for k in range(int(EA*FPS),int(SI*FPS)+1,3):
        t=k/24; w=1.0 if t>PR else .35; DR["hair"].rotation_euler=(.03*w*math.sin(2.1*t)-.06*w,.02*w*math.sin(1.7*t),.16*w*math.sin(2.6*t)+.06*w); DR["hair"].keyframe_insert("rotation_euler",frame=1+k); kf(DR["skirt"],t,rotation_euler=(.012*w*math.sin(2*t),.012*w*math.sin(2.3*t+1),.03*w*math.sin(1.8*t)))
    snd("cloth",EA+.3,.5); snd("birds",EA+.05,.3,dur=1.1); snd("drum",13.50,.5,pitch=.5); snd("drum",13.82,.6,pitch=.5); snd("cloth",13.75,.4); snd("wind_soft",PR,.6,dur=2.2); snd("cloth",24.3,.4)
    # ---- Durvasa
    DV=durvasa("DV"); r=DV["root"]; visible(r,[(DU,CR),(CU,RV)]); SF=staff(); visible(SF,[(DU,CR),(CU,RV),(RV,PR)])
    DX,DY=.30,-4.6; kf(r,DU,location=(DX,DY-.45,0),rotation_euler=(0,0,0)); kf(r,DU+.42,location=(DX,DY,0)); kf(r,CU,location=(DX,DY+.2,0),rotation_euler=(0,0,0)); kf(r,RV-.06,location=(DX,DY+.24,0))
    S0=(DX+.44,DY+.22,0)
    for t,dy,z,a in((DU,-.38,.34,-.10),(DU+.34,0,.0,0),(CR-.05,0,0,0)): kf(SF,t,location=(S0[0],S0[1]+dy,z),rotation_euler=(a,0,0))
    for t,z,a in((CU,.0,0),(18.25,.0,0),(18.68,.62,-.10),(19.20,.66,-.12),(19.42,.0,0),(RV-.06,0,0)): kf(SF,t,location=(S0[0],S0[1]+.2,z),rotation_euler=(a,0,0))
    arms(DV,[(DU,(-.34,.10,.90),(.42,.12,1.30)),(DU+.34,(-.34,.10,.90),(.44,.20,1.02)),(CR,(-.34,.10,.90),(.44,.20,1.02)),(CU,(-.34,.10,.90),(.44,.20,1.02)),(18.25,(-.34,.10,.90),(.44,.20,1.02)),(18.68,(-.46,.26,1.55),(.44,.20,1.64)),(19.20,(-.48,.28,1.60),(.44,.20,1.68)),(19.42,(-.50,.26,1.30),(.44,.20,1.02)),(RV-.06,(-.44,.16,1.05),(.44,.20,1.02))],b=.84)
    rk(DV["head"],[(DU,(.0,0,0)),(DU+1.2,(-.05,0,0)),(CR,(-.05,0,.2)),(CU,(-.02,0,0)),(18.7,(-.14,0,0)),(19.2,(-.14,0,0)),(19.45,(.06,0,0)),(RV,(.02,0,0))])
    for t_ in(DU+.34,19.42):
        d=jet("du%d"%t_,(S0[0],S0[1]+(.2 if t_>16 else 0),.02),(0,0,.5),.75,170,.0075,t_,t_+.14,[(t_,t_+1.1)],life=.9,r0=.04,floor=.0,stretch=1.1,g=1.3,m="dust")
    snd("step_gravel",DU+.12,.6); snd("fist",DU+.34,1.5,pitch=.6); snd("thud",DU+.34,1.1,pitch=.6); snd("leather",DU+.05,.4); snd("step_gravel",DU+.62,.4); snd("cloth",DU+.9,.4)
    snd("wind",18.2,1.0,dur=2.2); snd("wings",18.85,.9); snd("wings",19.15,.7,pitch=1.2); snd("crow",19.75,.5); snd("fist",19.42,1.5,pitch=.5); snd("thunder",19.45,.7)
    m_("birdD",(.05,.045,.05),.8)
    def bird(t0,p,v,s,ph):
        e=empty("gu"); W=[]
        for k in(-1,1): w=empty("gw",(k*.03,0,0)); parent([plate("wp",[[(0,-.05),(k*.22,-.03),(k*.48,.05),(k*.30,.06),(0,.06)][::k]],.012,"birdD",(0,0,0),.003)],w); W.append((k,w))
        parent([ball("gb",(0,0,0),.055,"birdD",(.8,2.3,.8),12)]+[w for _,w in W],e); e.scale=(s,)*3; e.rotation_euler=(.35,0,math.atan2(v[1],v[0])-PI/2)
        for k in range(0,54,2):
            t=t0+k/24
            if t>RV: break
            d=t-t0; kf(e,t,location=(p[0]+v[0]*d,p[1]+v[1]*d,p[2]+v[2]*d+.1*math.sin(8*t+ph)))
            for kk,w in W: w.rotation_euler[1]=-kk*.75*math.sin(d*26+ph); w.keyframe_insert("rotation_euler",index=1,frame=1+t*FPS)
        visible(e,[(t0,RV)])
    for i in range(16): bird(18.72+.035*i,(q.uniform(-2.8,2.8),q.uniform(3.5,8),q.uniform(1.0,3.0)),(q.uniform(-2.4,2.4),q.uniform(-3.4,-.6),q.uniform(2.0,3.6)),q.uniform(.8,1.3),i)
    for i in range(70):   # leaves in the wind
        o=box("wl",(0,0,0),(.085,.048,.003),("rbB","lfB","rbC")[i%3],0); x,y,z=q.uniform(-4,1.5),q.uniform(-4.3,2.5),q.uniform(.1,3); v=q.uniform(2.0,3.6)
        for k in range(0,66,4): t=CU+k/24; d=max(0,t-18.2); kf(o,t,location=(x+v*d*d*.5*min(1,d)+.3*math.sin(3*t+i),y,max(.02,z+.35*math.sin(2.5*t+i)*min(1,d)+ (0 if d else 0))),rotation_euler=(4*d+i,3*d,i))
        visible(o,[(18.25,RV)])
    # TA: the staff knocks on the empty vessel
    SQ=Vector((.74,-.36,.62)).to_track_quat("Z","Y").to_euler()
    for t,d_ in((TA,.30),(TA+.28,.34),(TA+.42,.0),(TA+.54,.13),(PR-.06,.20)): kf(SF,t,location=(.270+.74*d_,-.105-.36*d_,PZ+.275+.62*d_),rotation_euler=SQ)
    for k in range(0,15): t=TA+.42+k/24; kf(V,t,location=(0,0,PZ),rotation_euler=(0,-.075*math.exp(-3.2*k/24)*math.sin(15*k/24),0))
    kf(V,TA,location=(0,0,PZ),rotation_euler=(0,0,0)); kf(V,PR,rotation_euler=(0,0,0))
    snd("metal_ring",TA+.42,1.4,pitch=.55); snd("pot",TA+.42,1.1,pitch=.7)
    TAK=TA+.42
    # PR: the feather comes down
    FE=feather(.34)
    for k in range(int(24.55*FPS),int(KR*FPS)+1): t=k/24; u=(t-24.55)/(KR-24.55); kf(FE,t,location=(-.36+.40*u+.10*math.sin(u*7.5),-1.72,1.86-.50*u),rotation_euler=(.18*math.sin(u*6),1.10+.55*math.cos(u*7.5),.25*math.sin(u*5)))
    visible(FE,[(24.55,KR)]); snd("leaves",25.3,.35,pitch=1.4)
    # ---- Krishna comes, sits down, is hungry
    KW=krishna2("KW",False); r=KW["root"]; visible(r,[(KR,SI)])
    for k in range(0,29):
        t=KR+k/24; d=t-KR; y=-3.05+1.10*d; ph=d*5.6; kf(r,t,location=(.42,y,.018*abs(math.sin(ph))),rotation_euler=(0,.025*math.sin(ph),.08)); kf(KW["inner"] if "inner" in KW else KW["head"],t,rotation_euler=(-.03,0,.25*ss(d/.6)))
        for g_,o_ in(("L",0),("R",PI)): kf(KW["leg"+g_],t,rotation_euler=(.20*math.sin(ph+o_),0,0)); kf(KW["sh"+g_],t,rotation_euler=(-.34*math.sin(ph+o_)+.05,(-1 if g_=="R" else 1)*.10,0)); kf(KW["el"+g_],t,rotation_euler=(.40,0,0)); 
    fe=KW["feather"]; r0=tuple(fe.rotation_euler)
    [snd("step_grass",KR+.15+.56*k,.8) for k in range(2)]; snd("anklet" if False else "chain",KR+.2,.3,pitch=1.9); snd("birds",KR,.5,dur=1.0)
    KS=krishna2("KS",True); r=KS["root"]; SP=[(SI,TE),(P2,R2)]; visible(r,SP); SE=(0,-1.42,.10); mat_=lathe("as",[(.52,0),(.56,.015),(.56,.06),(.50,.085),(.004,.09)],"straw",(0,-1.32,0),n=60); visible(mat_,SP); kf(r,SI,location=SE); kf(r,P2,location=SE)
    LK=inst("LK",leafplate(.20,51),(.62,-1.20,.02),0); visible(LK,SP+[(SI,SI+.01)][:0])
    beat=(27.70,27.98,28.30,28.74,29.02); O=Vector((0,0,.735-.0)); hr=lambda x,y,z:(x,y,z); up_=(.56,.26,.98); dn_=(.60,.24,.80); A_=[(SI,(-.30,.24,.94),up_)]
    for b_ in beat: A_+=[(b_-.11,(-.30,.24,.94),up_),(b_,(-.30,.24,.94),dn_)]; snd("wood_light",b_,.95,pitch=.75); snd("leaves",b_,.5)
    A_+=[(beat[-1]+.15,(-.30,.24,.94),up_),(TE-.06,(-.30,.24,.94),up_)]; A_+=[(P2,(-.30,.24,.94),(.20,.38,1.38)),(P2+.28,(-.30,.24,.94),(.05,.27,1.64)),(R2,(-.30,.24,.94),(.05,.26,1.64))]; arms(KS,A_,b=.88)
    rk(KS["head"],[(SI,(0,0,-.1)),(27.6,(0,0,-.1)),(28.0,(.06,0,-.45)),(28.7,(.02,0,.35)),(TE-.06,(-.04,0,.45)),(P2,(0,0,0)),(P2+.3,(-.20,0,0)),(R2,(-.24,0,0))])
    for g_ in(KS,KW):
        fe=g_["feather"]; r0=tuple(fe.rotation_euler)
        for k in range(int(KR*FPS),int(R2*FPS)+2,4): t=k/24; kf(fe,t,rotation_euler=(r0[0]+.05*math.sin(t*3.1),r0[1]+.07*math.sin(t*2.6+1),r0[2]))
    kf(V,SI,location=(0,0,PZ),rotation_euler=(0,0,0))
    # TE: a tear falls into the empty vessel, then she turns it: nothing
    TR=ball("tear",(0,0,0),.019,"tearM" if "tearM" in M else "white",(1,1,1.5),16); m_("tearM",(.75,.88,1),.05,Coat_Weight=1,Emission_Color=(.55,.8,1,1),Emission_Strength=.5); TR.data.materials[0]=M["tearM"]; bz=PZ+.024
    for k in range(0,12): t=30.06+k/24; d=k/24; kf(TR,t,location=(.03,-.02,max(bz+.01,PZ+.95-4.9*d*d)))
    visible(TR,[(30.06,30.50)]); tb_=30.06+math.sqrt(.926/4.9); sp=jet("ts",(.03,-.02,bz),(0,0,.55),.40,70,.006,tb_,tb_+.05,[(tb_,tb_+.6)],life=.5,r0=.01,floor=bz-.01,stretch=1.2,m="tearM")
    for i in range(3): o=curve("tr",[(math.cos(a),math.sin(a),0) for a in[2*PI*k/48 for k in range(48)]],.035,"tearM",True); o.location=(.03,-.02,bz+.004); t0=tb_+.10*i; kf(o,t0,scale=(.005,)*3); kf(o,t0+.55,scale=(.15,.15,.03)); visible(o,[(t0,t0+.5)])
    pu=ball("tp",(.03,-.02,bz),.034,"tearM",(1,1,.18),20); kf(pu,tb_,scale=(.2,.2,1)); kf(pu,tb_+.15,scale=(1,1,1)); visible(pu,[(tb_,BR)]); snd("drip",tb_,1.5,pitch=.75)
    TV=31.18
    for t,a in((TE,0),(TV,0),(TV+.55,.62),(BR-.06,.66)): kf(V,t,location=Vector((0,0,PZ+.225+.03*ss(a/.6)))+rx(a)@Vector((0,0,-.225)),rotation_euler=(a,0,0))
    HS=[]
    for s in(-1,1):
        h=bighand("TH%d"%s,s>0,1.0,"skinF",furry=False,bangle=False); cs=lambda a:Vector((0,0,PZ+.255))+rx(a)@Vector((s*.292,-.02,.05))
        hkeys(h["root"],[(TE,(s*.62,.16,PZ+.36),(-s*.55,-.50,-.10),(-s*.80,-.45,0)),(TV-.45,(s*.60,.14,PZ+.34),(-s*.55,-.50,-.10),(-s*.80,-.45,0)),(TV-.03,(s*.345,.03,PZ+.27),(-s*.35,-.80,.05),(-s*.92,-.30,0)),(TV+.55,(s*.345,.0,PZ+.30),(-s*.35,-.75,-.30),(-s*.92,-.30,0)),(BR-.06,(s*.345,.0,PZ+.30),(-s*.35,-.75,-.32),(-s*.92,-.30,0))]); grip(h,[(TE,.25),(TV,.38)],.5); hvis(h,[(TE,BR)])
        sv=[lathe("bg",[(.036,-.004),(.0415,0),(.036,.004)],("goldm","dred","goldm")[i%3],(0,-.105-.0125*i,0),n=32,rot=(PI/2,0,0)) for i in range(5)]; parent(sv,h["root"]); [visible(z,[(TE,BR)]) for z in sv]
    ar("TEl",(.35,-.25,2.5),(0,0,PZ),38,(1,.92,.80),[(TE,BR)],.5,.5); snd("metal_light",TV+.05,.5,pitch=.7); snd("chain",TV-.1,.3,pitch=2)
    # BR: "bring the vessel": his open hand, her hands bring it
    KH=bighand("KH",True,1.18,"skinB",furry=False); hkeys(KH["root"],[(BR,(.34,-.78,PZ+.10),(-.55,.80,.05),(-.10,-.15,.98)),(BR+.35,(.26,-.66,PZ+.16),(-.55,.80,.12),(-.10,-.15,.98)),(33.20,(.26,-.66,PZ+.16),(-.55,.80,.12),(-.10,-.15,.98)),(33.62,(.36,-.52,PZ+.10),(-.45,.85,.0),(-.60,.10,.72)),(RI-.06,(.37,-.46,PZ+.11),(-.45,.85,.0),(-.75,.10,.60))]); grip(KH,[(BR,.12),(BR+.55,.12),(BR+.85,.42),(BR+1.1,.12),(33.2,.12),(RI-.06,.30)],.6); hvis(KH,[(BR,RI)])
    for t,y,z in((BR,.95,.10),(BR+.42,.90,.10),(33.55,-.12,.045),(33.70,-.14,.0),(RI-.06,-.14,0)): kf(V,t,location=(-.05,y,PZ+z),rotation_euler=(0,0,0))
    for s in(-1,1):
        h=bighand("BH%d"%s,s>0,1.0,"skinF",furry=False,bangle=False); hkeys(h["root"],[(t,(-.05+s*.318,y+.02,PZ+z+.27),(-s*.30,-.20,-.93),(-s*.93,0,.30)) for t,y,z in((BR,.95,.10),(BR+.42,.90,.10),(33.55,-.12,.045),(33.70,-.14,0))]+[(RI,(-.05+s*.46,.10,PZ+.50),(-s*.30,-.20,-.93),(-s*.93,0,.30))]); grip(h,[(BR,.34)],.5); hvis(h,[(BR,RI)])
        sv=[lathe("bg",[(.036,-.004),(.0415,0),(.036,.004)],("goldm","dred","goldm")[i%3],(0,-.105-.0125*i,0),n=32,rot=(PI/2,0,0)) for i in range(5)]+[lathe("slv",[(.048,-.34),(.060,-.345),(.075,-.50),(.09,-.8),(.10,-1.4)],"blouseG",n=32,rot=(-PI/2,0,0))]; parent(sv,h["root"]); [visible(z,[(BR,RI)]) for z in sv]
    snd("cloth",BR+.2,.4); snd("metal_heavy",33.66,.9,pitch=.9); snd("chain",33.2,.3,pitch=2)
    # RI: the finger on the rim, the grain and a little green
    kf(V,RI,location=(0,0,PZ),rotation_euler=(.38,0,0)); VM=Matrix.Translation((0,0,PZ))@Euler((.38,0,0)).to_matrix().to_4x4()
    ga=-PI/2+.10; gl=Vector((.196*math.cos(ga),.196*math.sin(ga),.4855)); G2=grainmesh(.052,"riceG",28,"G2"); G2.location=VM@(gl+Vector((0,.0,.008))); G2.rotation_euler=(.38,.0,ga+PI/2+.25); visible(G2,[(RI,P1)])
    SG=tulsi_leaf(.034,"SG"); SG.location=VM@(gl+Vector((-.045,.004,.004))); SG.rotation_euler=(.38,0,1.9); visible(SG,[(RI,P1)])
    HF=bighand("HF",True,1.10,"skinB",furry=False); L_=[]
    for k in range(0,44,2):
        t=RI+k/24; u=ss((t-RI)/1.14); a=ga+2.45*(1-u)+.17; tip=VM@Vector((.222*math.cos(a),.222*math.sin(a),.505)); fd=Vector((-.62,.52,-.50)).normalized(); pm=Vector((-.45,.05,-.85)); z_=pm-fd*pm.dot(fd); z_.normalize(); x_=fd.cross(z_); L_.append((t,tuple(tip-fd*.150*1.1-x_*.028*1.1-z_*.016*1.1),tuple(fd),tuple(z_)))
    hkeys(HF["root"],L_); [setattr(k,"interpolation","LINEAR") for fc in fcurves(HF["root"]) for k in fc.keyframe_points]; grip(HF,[(RI,.9)],.9,(.03,1,1,1)); hvis(HF,[(RI,P1)])
    snd("metal_ring",RI+.1,.35,pitch=1.2,dur=.9) if False else snd("sprinkle",RI+.05,.25,dur=1.0,pitch=1.6); snd("glass_light",RI+1.16,.6,pitch=1.3)
    # P1: the grain on his fingertip
    FX,FY,FZ_=0,-.9,1.10; HG=bighand("HG",True,1.15,"skinB",furry=False); fd=Vector((-.28,.25,.92)).normalized(); pm=Vector((-.25,-.95,.15)); z_=(pm-fd*pm.dot(fd)).normalized(); x_=fd.cross(z_); B0=Vector((FX,FY,FZ_)); tipo=fd*.150*1.15+x_*.028*1.15
    hkeys(HG["root"],[(P1,tuple(B0-tipo+Vector((.05,0,-.10))),tuple(fd),tuple(z_)),(P1+.30,tuple(B0-tipo),tuple(fd),tuple(z_)),(P2-.06,tuple(B0-tipo+Vector((-.01,0,.03))),tuple(fd),tuple(z_))]); grip(HG,[(P1,.85)],.9,(.10,1,1,1)); hvis(HG,[(P1,P2)])
    G3=grainmesh(.056,"riceG",36,"G3"); visible(G3,[(P1,P2)]); G3.parent=HG["root"]; G3.location=(.028,.146,.030); G3.rotation_euler=(.15,.0,.35); snd("breath",P1+.25,.3,pitch=.8)
    # P2: he eats it, a ring of light goes out over the ground
    ring=strip_mesh("RG",[[(r_*math.cos(a),r_*math.sin(a),z_) for a in[2*PI*i/120 for i in range(121)]] for r_,z_ in((.90,0),(.96,.03),(1.0,.05),(1.04,.03),(1.08,0))],"ringM" if "ringM" in M else "dhG",0); m_("ringM",(1,.7,.3),1,Emission_Color=(1,.60,.20,1),Emission_Strength=3.2); ring.data.materials[0]=M["ringM"]; ring.visible_shadow=False; kf(ring,P2+.20,location=(0,-1.3,.10),scale=(.3,.3,1.5)); kf(ring,R2,scale=(9,9,3)); lin(ring,"scale"); visible(ring,[(P2+.20,R2)])
    pt("P2l",(0,-.75,1.15),0,(1,.66,.26),[(P2,R2)],.15,[(P2,5),(P2+.20,10),(P2+.34,700),(R2,260)]); snd("drum",P2+.24,1.2,pitch=.5); snd("temple_bell",P2+.26,.9,pitch=.8)
    # light of the camp
    D1=[(FC,DU)]; D2=[(DU,CR)]; D3=[(CU,RV)]; D4=[(TA,KR)]; D5=[(KR,R2)]
    light("SUN","Fs",(5.5,8.5,6.4),(0,0,0),5.0,(1,.70,.38),[(FC,CR),(TA,R2)],angle=.02); light("SUN","Ff",(-4,-7,8),(0,0,0),.85,(.78,.86,.82),[(FC,CR),(TA,R2)],angle=.6)
    sd=light("SUN","Fd",(5.5,8.5,6.4),(0,0,0),5.0,(1,.70,.38),D3,angle=.02); ekey(sd,[(CU,5.0),(18.3,5.0),(18.9,.6),(RV,.6)]); sf=light("SUN","Fd2",(-4,-7,8),(0,0,0),.85,(.70,.80,1),D3,angle=.6); ekey(sf,[(CU,.85),(18.3,.85),(18.9,.6),(RV,.6)]); ar("Fdr",(3.2,-2.0,3.6),(DX,DY,1.4),90,(.55,.70,1),D3,1,2,[(CU,10),(18.3,10),(18.9,210),(RV,210)])
    pt("Ffi",(FIX,FIY,.45),45,(1,.48,.16),[(FC,CR),(TA,R2)],.1); ar("F1",(-2.6,-3.6,3.2),(0,-.6,.7),120,(1,.88,.70),[(FC,PO),(EA,DU),(PR,TE),(P2,R2)],1.6,1.6); ar("F2",(Y0-1.6,-2.0,2.2),(Y0,0,.3),60,(1,.90,.74),[(PO,RU)],1,1); ar("F3",(-1.3,-1.7,1.9),(0,0,PZ+.2),34,(1,.90,.76),[(RU,EA),(TA,PR),(TE,P1)],.9,.9); ar("F3r",(1.5,1.3,1.6),(0,0,PZ+.3),40,(1,.66,.34),[(RU,EA),(TA,PR),(BR,P1)],.5,1.2)
    ar("F4",(-.9,-2.2,1.9),(0,-.9,1.1),16,(1,.90,.78),[(P1,P2)],.6,.6); ar("F4r",(.8,.1,1.6),(0,-.9,1.1),26,(1,.70,.38),[(P1,P2)],.4,.9); ar("F5",(DX-2.4,DY-2.2,2.6),(DX,DY,1.0),60,(1,.84,.64),[(DU,CR)],1.2,1.2)
    jet("mo",(0,-.5,1.3),(.10,-.02,.05),.22,260,.0045,FC-4,R2,[(FC,PO),(EA,CR),(PR,TE),(P2,R2)],life=4,r0=2.6,floor=-2,stretch=1.0,g=0,m="haloN" if "haloN" in M else "flI")
# ================================================ R: the river ================================================
if on("R"):
    X=600; ocean("rivw",(.010,.085,.085)); wl=0; gr=lambda b:(.10+.10*min(8,-1.2-b) if b<-1.2 else -.09*(b+1.2)*1.9+.10 if b<4 else -.85) if b<46 else -.85+.55*(b-46)
    G_=terrain("rg",X,15,110,110,150,lambda a,b,N_:max(-1.2,min(1.9,gr(b)))+.10*N_.noise((a*.22,b*.22,3)),"gnd"); R_=[G_]; r1=random.Random(8)
    for i in range(40): a,b=r1.uniform(-34,34),r1.uniform(52,64); R_.append(inst("TR",TREES[i%3],(X+a,b,1.6),r1.uniform(0,6.28),r1.uniform(1.0,1.5)))
    for i in range(30):
        a,b=r1.uniform(-16,16),r1.uniform(-36,-16); 
        if abs(a)>1.6: R_.append(inst("TR",TREES[i%3],(X+a,b,.9),r1.uniform(0,6.28),r1.uniform(.9,1.3)))
    for s in(-1,1):
        for b in(-9,-13): R_.append(inst("TR",TREES[(b+s)%3],(X+s*(5.2+(b%3)),b,.8),b,1.1))
    [visible(o,RIV) for o in R_]; grass("rgr",[(X+r1.uniform(-9,9),b,gr(b)) for b in[-2.2-13*r1.random()**1.2 for _ in range(1100)]],RIV,1.1)
    for a,b in((RV,TA),(R2,BE),(BE,GO)): sea("sea%d"%a,X,a,b,.13,"rivw",150,-3)
    # everybody: on the way down, in the water, and at once still
    KB=[disciple(i,"side",False) for i in range(6)]; KF=[disciple(i,("up","belly","side","carry")[i%4]) for i in range(8)]; PB=[[] for _ in KB]; PW=[[] for _ in KF]; PW2=[[] for _ in KB]
    y=-4.2
    while y<-.4:
        x=-5.5
        while x<5.5: 
            if not(-1.5<x<.9 and y<-2.2): PB[r1.randrange(6)].append((X+x+r1.uniform(-.25,.25),y+r1.uniform(-.25,.25),gr(y)))
            x+=r1.uniform(.75,1.2)
        y+=.95
    for W_,y0 in((PW,5.5),(PW2,1.5)):
        y=y0
        while y<44:
            x=-5-y*.42
            while x<5+y*.42: W_[r1.randrange(len(W_))].append((X+x+r1.uniform(-.3,.3),y+r1.uniform(-.35,.35),max(-.78,gr(y)))); x+=r1.uniform(.95,1.7)
            y+=1.25
    STP=39.17
    for i,(me,P) in enumerate(zip(KB,PB)):
        o=bpy.data.objects.new("dsb",me); C.objects.link(o); G=people("rb%d"%i,o,P,[(RV,TA)])
        for k in range(0,52,2): t=RV+k/24; d=t-RV; kf(G,t,location=(.03*math.sin(4.6*t+i),1.05*d,-.11*d+.04*abs(math.sin(5.2*t+i*1.1))),rotation_euler=(0,0,0))
    for i,(me,P) in enumerate(zip(KB,PW2)):
        o=bpy.data.objects.new("dsw",me); C.objects.link(o); G=people("rw%d"%i,o,P,[(RV,TA)]); [kf(G,RV+k/24,location=(0,.25*k/24,-.10+.12*math.sin(3.1*k/24+i*1.3))) for k in range(0,52,2)]
    for i,(me,P) in enumerate(zip(KF,PW)):
        o=bpy.data.objects.new("dsf",me); C.objects.link(o); o.rotation_euler=(0,0,PI+(-.9,.5,-.3,1.0,0,.8,-.7,.2)[i]); o.scale=(1+.03*(i%4),)*3; G=people("rf%d"%i,o,P,[(R2,GO)])
        for k in range(0,142,2):
            t=R2+k/24; w=1-ss((t-STP)/.07); dip=max(0,math.sin(4.6*(t-R2)+i*.8))**1.5; kf(G,t,location=(.05*math.sin(3*t+i)*w,0,(-.48*dip)*w))
    # five of them near, one after the other, all with faces
    NE=[]
    for i,(x,y,k) in enumerate(((-.62,4.2,0),(.55,4.6,2),(-.05,6.0,5),(1.45,5.6,4),(-1.5,5.4,1))):
        a=bpy.data.objects.new("ne",KF[k]); C.objects.link(a); NE.append(a); z=-.72
        for kk in range(0,70): t=R2+kk/24; w=1-ss((t-STP)/.07); kf(a,t,location=(X+x,y,z-.42*w*max(0,math.sin(5.0*(t-R2)+i*1.25))**1.5),rotation_euler=(0,.06*w*math.sin(5*t+i),PI+.35*w*math.sin(2.2*t+i)))
        visible(a,[(R2,BE)])
    for i,(x,y) in enumerate(((-.62,4.2),(.55,4.6),(1.45,5.6),(-1.5,5.4))): jet("sp%d"%i,(X+x,y-.1,.25),(0,-.5,1.9),.85,420,.0065,R2-1,STP-.25,[(R2,BE)],life=.55,r0=.16,floor=.0,stretch=1.5,m="spray",seed=i)
    snd("swim",R2+.05,1.0); snd("splash",R2+.42,.9); snd("splash",R2+.95,.8,pitch=1.15); snd("swim",R2+1.3,.9); snd("splash",R2+1.65,.7,pitch=.9); snd("crowd",R2,.7,dur=STP-R2-.02); snd("drip",STP+.35,.9); snd("drip",STP+.72,.6,pitch=1.2)
    snd("crowd",RV,.8,dur=1.95); [snd("step_gravel",RV+.2+.33*k,.55,pitch=.9+.05*(k%3)) for k in range(6)]; snd("splash",RV+1.3,.35,pitch=1.2)
    if on("D"):
        DW=durvasa("DW"); r=DW["root"]; visible(r,[(RV,TA)]); SF2=staff("ST2"); visible(SF2,[(RV,TA)])
        for k in range(0,52,2): t=RV+k/24; d=t-RV; y=-5.6+.50*d; kf(r,t,location=(X-.34,y,gr(y)+.025*abs(math.sin(4.4*d))-.0),rotation_euler=(0,.02*math.sin(4.4*d),0)); ph=(d%1.4)/1.4; kf(SF2,t,location=(X+.10,y+.45-.25*math.sin(2*PI*d/1.4),gr(y)+.10*max(0,math.sin(2*PI*d/1.4))),rotation_euler=(.10*math.sin(2*PI*d/1.4),0,0))
        arms(DW,[(RV,(-.34,.12,.92),(.42,.26,1.10)),(RV+.35,(-.34,.12,.92),(.42,.30,1.12)),(RV+.8,(-.34,.60,1.42),(.42,.24,1.10)),(TA,(-.36,.60,1.46),(.42,.30,1.12))],b=.84); rk(DW["head"],[(RV,(0,0,.1)),(RV+1,(-.05,0,.25)),(TA,(-.05,0,.3))])
    # BE: three of them, the bellies grow
    BEL=[]
    for i,(x,y,sk,rb,bd,w_) in enumerate(((-.50,2.35,"skD1","rbA",None,1.0),(.10,2.05,"skD0","rbB","jata",1.2),(.66,2.55,"skD2","rbC",None,1.05))):
        g=hermit("hb%d"%i,sk,rb,bd); e=g["root"]; EY=eyes(g); EB=[curve("eb",[(s*(.016+.048*k/6),.106-.014*(k/6),.146+.012*math.sin(PI*k/6)+.014*(1-k/6)) for k in range(7)],.0052,"jata") for s in(-1,1)]; parent(EB,g["head"]); mo=ball("mo",(0,.104,.040),.013,"ink",(1,.4,.8),14); mo.parent=g["head"]; nz=ball("nz",(0,.110,.088),.019,sk,(.9,1,1.15),12); nz.parent=g["head"]
        B=g["bel"]
        t0=40.35+.16*i; GZ=gr(y)
        for t,sx,sy_ in((BE,.90,.72),(t0,.90,.72),(t0+.55,1.28,1.72*w_**.3),(t0+.70,1.22,1.60*w_**.3),(t0+.85,1.27,1.68*w_**.3),(GO,1.27,1.68*w_**.3)): kf(B,t,scale=(sx,sy_,1.02+.16*(sx-.9)),location=(0,.03+.045*(sy_-.72),1.06))
        fy=lambda s_:.03+.045*(s_-.72)+.142*s_; w1,w2=(.14,fy(.72)+.03,1.02),(.17,fy(1.68)+.0,1.02); ml=lambda p,s:(s*p[0],p[1],p[2])
        L_=[(BE,ml((.20,.24,1.30),-1),ml((.20,.24,1.30),1)),(t0-.08,ml((.20,.24,1.28),-1),ml((.20,.24,1.28),1)),(t0+.22,ml((.17,.30,1.06),-1),ml((.17,.30,1.06),1)),(t0+.55,ml((.19,.27,1.05),-1),ml((.19,.27,1.05),1))]
        for k_ in range(6): tt=t0+.75+.28*k_; L_.append((tt,ml((.19,.265,1.05+.035*(-1)**k_),-1),ml((.19,.265,1.05-.035*(-1)**k_),1)))
        if i==1: L_=L_[:4]+[(41.35,(-.19,.27,1.05),(.19,.27,1.05)),(41.60,(-.19,.27,1.05),(.30,.40,1.22)),(41.78,(-.19,.27,1.05),(.12,.42,1.24)),(41.96,(-.19,.27,1.05),(.32,.42,1.24)),(42.14,(-.19,.27,1.05),(.12,.42,1.24)),(42.32,(-.19,.27,1.05),(.30,.42,1.22)),(GO,(-.19,.27,1.05),(.22,.34,1.10))]
        arms(g,L_,b=.62)
        rk(g["head"],[(BE,(0,0,.25*(1-i))),(t0,(0,0,.2*(1-i))),(t0+.25,(.34,0,0)),(t0+.75,(.30,0,0)),(t0+1.0,(-.02,.05,(-.5,0,.5)[i])),(41.9,(-.02,-.05,(-.55,.1,.55)[i])),(GO,(.0,.05,(-.3,-.15,.3)[i]))]+([] if i!=1 else []))
        kf(mo,BE,scale=(.7,1,.35)); kf(mo,t0,scale=(.7,1,.35)); kf(mo,t0+.18,scale=(1.1,1,1.35)); kf(mo,GO,scale=(.9,1,.9)); kf(e,BE,location=(X+x,y,GZ),rotation_euler=(0,0,PI+(.12,0,-.12)[i])); 
        for k_ in range(0,66,6): t=BE+k_/24; kf(e,t,location=(X+x,y,GZ),rotation_euler=(-.05*ss((t-t0)/.5)+.012*math.sin(3*t+i),.02*math.sin(2.1*t+i),PI+(.16,0,-.16)[i]))
        visible(e,[(BE,GO)]); snd("squish",t0+.1,.55,pitch=.7); snd("fist",t0+.28,.35,pitch=1.3)
    # the leaf bowl with food that nobody wants floats away
    LB=empty("LB"); a=inst("lb",leafplate(.17,60),(0,0,0),0); b=inst("lh",heap(.10,.06,240,.022,20),(0,0,.022)); a.parent=b.parent=LB; [kf(LB,BE+k/24,location=(X+.12-.34*ss((k/24-.9)/1.7),1.52-.18*ss((k/24-.9)/1.7),.035+.012*math.sin(k/5)),rotation_euler=(.05*math.sin(k/7),.05*math.cos(k/6),.5*k/24)) for k in range(0,66,3)]; visible(LB,[(BE,GO)]); snd("wave",41.3,.35)
    # GO: on tiptoe back into the forest
    WK=[]
    for i,(x,y,sk,rb,ph) in enumerate(((-.42,-4.5,"skD1","rbA",0),(.36,-4.0,"skD0","rbB",1.5),(-.98,-5.8,"skD2","rbC",.8),(.95,-5.6,"skD1","rbD",2.3),(.02,-6.6,"skD0","rbA",3.0),(-.45,-8.2,"skD2","rbB",1.0),(.62,-8.0,"skD1","rbC",.2))):
        g=hermit("gw%d"%i,sk,rb,None,True); e=g["root"]; g["bel"].scale=(1.25,1.55,1.08); g["bel"].location=(0,.075,1.06); arms(g,[(GO,(-.19,.27,1.05),(.19,.27,1.05))],b=.62); cyc=.62
        for k in range(0,38):
            t=GO+k/24; d=t-GO; p=2*PI*d/(2*cyc)+ph; y_=y-.62*d; hop=.055*abs(math.sin(p)); z=gr(y_)+.050+hop*.6; kf(e,t,location=(X+x+.03*math.sin(p),y_,z),rotation_euler=(-.10,.07*math.sin(p),PI))
            for s_,o_ in(("L",0),("R",PI)): m_x=max(0,math.sin(p+o_)); g["hip"+s_].rotation_euler=(.85*m_x-.06,0,0); g["kn"+s_].rotation_euler=(-1.25*m_x,0,0); [g[q_+s_].keyframe_insert("rotation_euler",frame=1+t*FPS) for q_ in("hip","kn")]
        rk(g["head"],[(GO,(.05,0,0)),(GO+.35,(.05,0,0)),(GO+.7,(.0,0,(-1.0,.9,.3,-.4,.1,0,0)[i])),(L1,(.05,0,0))]); visible(e,[(GO,L1)])
    [snd("step_grass",GO+.18+.31*k,.45,pitch=1.25) for k in range(4)]; snd("frog" if False else "birds",GO,.3,dur=1.3)
    light("SUN","Rs",(4.5,9,6.0),(0,0,0),4.2,(1,.76,.48),[(RV,TA),(R2,GO)],angle=.03); light("SUN","Rf",(-4,-8,7),(0,0,0),1.5,(.92,.90,.88),[(RV,TA),(R2,GO)],angle=.5); light("SUN","Rg",(5,-9,5.0),(0,0,0),4.0,(1,.72,.42),[(GO,L1)],angle=.03); light("SUN","Rg2",(-3,8,7),(0,0,0),1.1,(.85,.90,.95),[(GO,L1)],angle=.5); ar("Rb",(X-1.6,-.9,2.4),(X,2.2,1.2),60,(1,.90,.78),[(BE,GO)],1.2,1.2)
# ================================================ E: the evening ================================================
if on("E"):
    X=900; bump(m_("egr",(.10,.065,.05),.9),7,.6,.03); G_=terrain("eg",X,30,160,80,120,lambda a,b,N_:.05*N_.noise((a*.5,b*.5,1))*min(1,abs(b-.2)/2)+.9*max(0,(b-30)/30)*N_.noise((a*.08,b*.08,3)),"egr"); visible(G_,EVE)
    VL=vessel("VL"); visible(VL,EVE); tipped(VL,X,.66,L1,1.44,1.35); tipped(VL,X,.66,L2-.05,1.44,1.35); leaf=None
    if on("H"): b2=banana("BL2",(X+.02,.10,.0),.10); visible(b2,[(L1,L2)])
    G4=grainmesh(.165,"riceG",36,"G4"); G4.location=(X+.07,-.46,.040); G4.rotation_euler=(.2,0,.35); visible(G4,[(L1,L2)]); kf(G4,L1,rotation_euler=(.0,0,.30)); kf(G4,L2,rotation_euler=(.35,0,.45))
    cosmos("cos",[(L2,0),(45.75,0),(47.15,1),(END,1)])
    KC=krishna2("KC",True); e=KC["root"]; paintall(e,"cos"); e.location=(X,1.9,0); visible(e,[(L2,END+1)]); arms(KC,[(0,(-.42,.24,.95),(.42,.24,.95))],b=.88); rk(KC["head"],[(L2,(.02,0,0)),(46.6,(-.04,0,0)),(END,(-.06,0,0))]); fe=KC["feather"]; r0=tuple(fe.rotation_euler); [kf(fe,L2+k/24,rotation_euler=(r0[0]+.05*math.sin(k/8),r0[1]+.07*math.sin(k/9+1),r0[2])) for k in range(0,76,4)]
    kf(VL,L2,location=(X+.84,2.75,.02),rotation_euler=(0,0,0),scale=(.95,)*3); VL.rotation_euler=(0,0,0)
    ar("E1",(X-1.3,-1.6,1.9),(X,.1,.2),16,(.62,.70,1),[(L1,L2)],.9,.9); ar("E2",(X+1.5,1.3,1.1),(X,.2,.3),42,(1,.50,.20),[(L1,L2)],.4,1.2); pt("E3",(X+.07,-.50,.30),1.6,(1,.80,.50),[(L1,L2)],.03); ar("E4",(X+2.6,4.6,1.8),(X+.9,1.4,.3),120,(1,.48,.20),[(L2,END+1)],1,1.5); pt("E5",(X,1.15,.75),0,(.72,.50,1),[(L2,END+1)],.3,[(L2,0),(45.9,0),(47.2,26),(END,26)])
    jet("st",(X,2.1,1.0),(0,0,.12),.34,300,.0055,46.1,END+1,[(46.1,END+1)],life=2.3,r0=.75,floor=-1,stretch=1.0,g=-.05,m="riceS" if "riceS" in M else "haloN"); snd("fire_near",L2+.9,.35,dur=1.9,pitch=.6)
    snd("wood_light",L1+.1,.25,pitch=1.6); snd("frog",L1+.5,.3,pitch=.9)
# ================================================ sky, air, camera ================================================
m_("sunD",(1,.8,.5),.5,Emission_Color=(1,.62,.28,1),Emission_Strength=3.0)
def disc(x,y,z,r,spans,m="sunD"): o=ball("SUND",(x,y,z),r,m,seg=48); o.visible_shadow=False; o.visible_diffuse=False; visible(o,spans)
disc(900,620,66,46,EVE)
MO=(1,.66,.36); MF=(.95,.74,.42); MD=(.16,.19,.26); ME=(.55,.20,.16)
DAY=((1.0,.68,.34),(.20,.46,.80),1.0); FO=((1.0,.70,.34),(.30,.54,.62),.75); DK=((.20,.24,.33),(.05,.07,.13),.60); EV=((1.0,.34,.13),(.045,.045,.20),.85); RD=((1.0,.72,.38),(.20,.48,.76),1.0)
SK=[(0,*DAY),(FC,*FO),(CR,*DAY),(CU,*FO)]+[(18.3+.1*i,*[tuple(a+(b-a)*ss(i/7) for a,b in zip(FO[j],DK[j])) for j in(0,1)],FO[2]+(DK[2]-FO[2])*ss(i/7)) for i in range(8)]+[(RV,*RD),(TA,*FO),(R2,*RD),(L1,*EV)]; sky(SK)
mist([(0,(1,.64,.32),.0085),(FC,(.92,.66,.33),.013),(CR,(1,.64,.32),.0085),(CU,(.92,.66,.33),.013)]+[(18.3+.1*i,tuple(a+(b-a)*ss(i/7) for a,b in zip((.92,.66,.33),(.10,.13,.19))),.013) for i in range(8)]+[(RV,(1,.70,.38),.010),(TA,(.92,.66,.33),.013),(R2,(1,.70,.38),.010),(GO,(.80,.58,.30),.014),(L1,(.62,.20,.12),.010)],skip=("sunD","cos","dhG","ringM","World"))
A=lambda x,*p:[(x+a,b,z) for a,b,z in p]
SH_=[(HK,*A(300,(.06,-1.88,.84),(.0,.20,.30),(.03,-1.55,.62),(.03,.10,.36))),
 (GR,*A(300,(.10,-1.02,.30),(.07,-.44,.075),(.06,-.90,.22),(.07,-.44,.085))),
 (FC,(.35,-6.3,1.95),(0,.2,.95),(.10,-4.5,1.58),(0,.1,.72)),
 (PO,(11.42,-1.72,1.02),(11.62,.05,.36),(12.45,-1.62,.96),(12.62,.05,.36)),
 (RU,(-.50,-1.85,1.36),(.17,-.16,PZ+.16),(-.34,-1.68,1.38),(.25,-.18,PZ+.14)),
 (EM,(-.10,-.98,1.62),(0,-.02,PZ+.34),(-.02,-.62,1.58),(0,.0,PZ+.20)),
 (EA,(-.75,-3.65,1.62),(.05,-.4,.95),(-.45,-3.0,1.55),(.08,-.4,1.02)),
 (DU,(.85,-6.6,.24),(.60,-4.3,.34),(.50,-7.2,1.05),(.30,-4.3,1.25)),
 (CR,(300.3,6.0,1.3),(300,16,1.35),(300.9,1.5,10.5),(300,42,4.6)),
 (CU,(-.55,-7.1,.75),(.25,-3.5,1.55),(-.35,-6.5,.70),(.28,-3.5,1.62)),
 (RV,*A(600,(.75,-9.4,2.55),(.0,0,1.05),(.55,-8.2,2.85),(.0,2,.85))),
 (TA,(-.42,-1.35,1.12),(.10,-.1,PZ+.28),(-.36,-1.24,1.08),(.10,-.1,PZ+.28)),
 (PR,(.35,-3.0,1.52),(.0,-.9,1.38),(.20,-2.72,1.48),(.0,-.9,1.34)),
 (KR,(.95,-5.3,1.25),(.25,-1.0,1.12),(.75,-4.9,1.35),(.15,-1.0,1.12)),
 (SI,(-.85,-3.7,1.42),(.16,-1.2,.66),(-.45,-3.35,1.30),(.16,-1.2,.68)),
 (TE,(.0,-.52,1.98),(.0,-.01,PZ+.20),(.0,-.44,1.60),(.0,-.01,PZ+.22)),
 (BR,(-.25,-1.75,1.28),(.04,-.1,PZ+.18),(-.14,-1.55,1.18),(.06,-.1,PZ+.16)),
 (RI,(-.12,-.86,1.30),(.02,-.24,PZ+.38),(-.02,-.66,1.10),(.02,-.31,PZ+.37)),
 (P1,(-.04,-1.46,1.16),(.01,-.9,1.085),(-.03,-1.36,1.15),(.0,-.9,1.10)),
 (P2,(.28,-3.7,1.35),(.0,-1.2,.80),(.28,-4.1,1.60),(.0,-1.2,.74)),
 (R2,*A(600,(.25,.2,1.55),(.0,6,.50),(.10,.9,1.45),(.0,6,.55))),
 (BE,*A(600,(.10,-.75,1.08),(.08,2.3,.78),(.09,-.35,1.05),(.08,2.3,.80))),
 (GO,*A(600,(.25,-.9,1.75),(.0,-5,1.05),(.15,-1.5,1.65),(.0,-6,1.10))),
 (L1,*A(900,(.10,-1.55,.52),(.05,-.05,.22),(.06,-1.25,.40),(.06,-.16,.17))),
 (L2,*A(900,(.15,-2.5,.95),(.10,1.9,.86),(.0,-.45,.95),(.0,1.9,.84)))]
shots(SH_,END)
for t,f in((0,4.0),(1.75,4.0),(2.55,22),(GR-.05,22)): cam.dof.aperture_fstop=f; cam.dof.keyframe_insert("aperture_fstop",frame=1+t*FPS)
for t,f in((GR,5.0),(FC,4.0),(CR,8),(CU,5),(RV,11),(TA,4),(R2,11),(BE,6),(L1,4),(L2,9)): cam.dof.aperture_fstop=f; cam.dof.keyframe_insert("aperture_fstop",frame=fr(t))
cut_holds(CUTS_); const(cam) if False else None
a1=empty("a1",(.9,2.2,2.35)); a2=empty("a2",(.30,-4.3,2.45)); S.cycles.sample_clamp_direct=8
finish(END,dict(VN=(a1,(0,0,0)),DU=(a2,(0,0,0))),exposure=float(os.environ.get("EXPO","-.10")))
