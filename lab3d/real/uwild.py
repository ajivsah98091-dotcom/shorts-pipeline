"""Places outside the village for the Ugna video (exec after uma.py): green field, river bank, forest by day and night; running figures, tracking camera."""
def inst(o,loc,rz=0,s=1.0,tilt=0):
    """the same mesh again at another place"""
    n=o.copy(); C.objects.link(n); n.parent=None; n.location=loc; n.rotation_euler=(tilt,0,rz); n.scale=(s,)*3 if not isinstance(s,tuple) else s; return n
def land(name,x0,x1,y0,y1,m,h=.05,sc=.5,n=160,z=0,f=None):
    v=[]; nx=n; ny=n
    for j in range(ny+1):
        for i in range(nx+1): x=x0+(x1-x0)*i/nx; y=y0+(y1-y0)*j/ny; v.append((x,y,z+h*noise.noise(Vector((x*sc,y*sc,1)))+h*.35*noise.noise(Vector((x*sc*4,y*sc*4,2)))+(f(x,y) if f else 0)))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]); return obj(name,me,m)
def grassm(name,col): m=pm(name,col,.55); return m
def tuft(name,m,n=260,w=.45,h=(.35,.9),r=.0042,seed=1,lean=.25):
    q=random.Random(seed); L=[]
    for i in range(n): x,y=q.gauss(0,w*.5),q.gauss(0,w*.5); a=q.uniform(0,6.28); hh=q.uniform(*h); l=lean*hh*q.uniform(.3,1.3); L.append(smooth_line([(x,y,-.03),(x+l*.25*math.cos(a),y+l*.25*math.sin(a),hh*.55),(x+l*math.cos(a),y+l*math.sin(a),hh*q.uniform(.86,1))],3))
    return strands(name,m,L,r)
def field(cx,cy,w=10,l=16,path=.45,seed=3,h=(.5,.95)):
    """ripe green field with a narrow path along y"""
    gm=grassm("crop",(.105,.155,.030)); gy=grassm("crop2",(.23,.20,.055)); T=[tuft("crop%d"%i,gm if i%3 else gy,300,.62,h,.0040,seed+i,.34) for i in range(5)]; q=random.Random(seed); O=[]
    st=.40
    for i in range(int(w/st)):
        for j in range(int(l/st)):
            x=cx-w/2+i*st+q.gauss(0,.07); y=cy-l/2+j*st+q.gauss(0,.07)
            if abs(x-cx)<path: continue
            O.append(inst(T[q.randrange(5)],(x,y,0),q.uniform(0,6.28),q.uniform(.8,1.15)))
    for t in T: t.location=(cx+w/2,cy-l/2,-9)
    return O
def water(name,x0,x1,y0,y1,z=0,col=(.020,.040,.045),speed=.25):
    m=pm(name,col,.045,Specular_IOR_Level=.9); n=m.node_tree; tc=n.nodes.new("ShaderNodeTexCoord"); mp=n.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value=(.55,1.6,1); n.links.new(tc.outputs["Object"],mp.inputs[0]); no=n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=2.2; no.inputs["Detail"].default_value=5; n.links.new(mp.outputs[0],no.inputs[0]); bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Distance"].default_value=.035; bp.inputs["Strength"].default_value=.7; n.links.new(no.outputs[0],bp.inputs["Height"]); n.links.new(bp.outputs[0],n.nodes["Principled BSDF"].inputs["Normal"])
    for f_ in(1,N): mp.inputs["Location"].default_value=(speed*f_/FPS,speed*.4*f_/FPS,0); mp.inputs["Location"].keyframe_insert("default_value",frame=f_)
    me=bpy.data.meshes.new(name); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); return obj(name,me,m,smooth=False)
def trunk(name,h=11,r=.22,seed=1,m=None):
    q=random.Random(seed); P=[Vector((0,0,-.3))]; d=Vector((q.gauss(0,.05),q.gauss(0,.05),1)).normalized()
    for k in range(7): d=(d+Vector((q.gauss(0,.05),q.gauss(0,.05),.1))).normalized(); P.append(P[-1]+d*h/7)
    v,f=tube(smooth_line(P,5),lambda s:r*(1-.55*s)*(1+1.1*math.exp(-s*26))*(1+.05*math.sin(s*37+seed)),14); v=[Vector(a)+Vector((1,0,0))*(.06*r/.2*noise.noise(Vector(a)*1.7+Vector((seed,0,0)))) for a in v]
    for i in range(6):   # branches high up
        b=P[q.randint(4,6)]; a=q.uniform(0,6.28); e=Vector((math.cos(a),math.sin(a),q.uniform(.2,.8))); w,g=tube(smooth_line([b,b+e*1.0,b+e*2.1+Vector((0,0,.5))],4),lambda s:r*.34*(1-.7*s),7); k=len(v); v=list(v)+w; f=f+[tuple(k+i_ for i_ in t) for t in g]
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(a) for a in v],[],f); return obj(name,me,m or bark_())
def crown(name,m,n=5200,r=2.6,seed=2,leaf=.15,flat_=.55):
    q=random.Random(seed); V_=[];F_=[]; cl=[Vector((q.gauss(0,r*.5),q.gauss(0,r*.5),q.gauss(0,r*.5*flat_))) for _ in range(46)]
    for i in range(n): c=q.choice(cl)+Vector((q.gauss(0,.34),q.gauss(0,.34),q.gauss(0,.24))); u=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(-.5,.5))).normalized(); w=u.cross(Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1)))).normalized(); s=leaf*q.uniform(.6,1.3); k=len(V_); V_+=[c,c+u*s*.5+w*s*.24,c+u*s*1.2,c+u*s*.5-w*s*.24]; F_.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(a) for a in V_],[],F_); return obj(name,me,m,smooth=False)
def forest(x0=-15,x1=15,y0=-12,y1=26,n=95,free=lambda x,y:abs(x)>1.0,seed=5,under=260,far=150):
    """deep forest: tall trunks, crowns, bushes, leaves on the ground"""
    gm=ph.tex(["forest_leaves_02","forest_ground_04","forrest_ground_01","brown_mud_leaves_01"],2.2,tint=(.62,.60,.50),name="fgr"); land("fland",x0-14,x1+14,y0-14,y1+14,gm,.10,.45,200); q=random.Random(seed)
    T=[trunk("trk%d"%i,q.uniform(10,13),q.uniform(.16,.34),i+1) for i in range(5)]; lm=pm("fleaf",(.045,.085,.020),.5); lm2=pm("fleaf2",(.085,.11,.025),.5); K=[crown("crn%d"%i,lm if i%2 else lm2,seed=i+2) for i in range(4)]; B=[crown("bsh%d"%i,lm2 if i%2 else lm,n=900,r=.55,seed=i+20,leaf=.085,flat_=.7) for i in range(4)]; G=[tuft("fgt%d"%i,lm2 if i else lm,70,.30,(.12,.42),.0035,i+30,.6) for i in range(3)]; P=[]
    k=0
    while k<n:
        x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if not free(x,y) or any(math.hypot(x-a,y-b)<1.25 for a,b in P): k+=.05; continue
        P.append((x,y)); s=q.uniform(.8,1.25); inst(T[q.randrange(5)],(x,y,0),q.uniform(0,6.28),s); inst(K[q.randrange(4)],(x+q.gauss(0,.5),y+q.gauss(0,.5),q.uniform(7.5,10.5)),q.uniform(0,6.28),q.uniform(.9,1.4)); k+=1
    for i in range(under):
        x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if free(x,y): (inst(B[q.randrange(4)],(x,y,q.uniform(.15,.45)),q.uniform(0,6.28),q.uniform(.5,1.3)) if i%3==0 else inst(G[q.randrange(3)],(x,y,0),q.uniform(0,6.28),q.uniform(.7,1.4)))
    V_=[];F_=[]; dl_=pm("dleaf",(.16,.085,.030),.8)
    for i in range(5200): x,y=q.uniform(-5,5),q.uniform(y0,y0+22); a=q.uniform(0,6.28); s=q.uniform(.03,.07); z=.10*noise.noise(Vector((x*.45,y*.45,1)))+.035*noise.noise(Vector((x*1.8,y*1.8,2)))+.012; t=q.gauss(0,.25); c=Vector((x,y,z)); u=Vector((math.cos(a),math.sin(a),t)); w=Vector((-math.sin(a),math.cos(a),q.gauss(0,.25))); k_=len(V_); V_+=[tuple(c-u*s),tuple(c+w*s*.5),tuple(c+u*s),tuple(c-w*s*.5)]; F_.append((k_,k_+1,k_+2,k_+3))
    me=bpy.data.meshes.new("dl"); me.from_pydata(V_,[],F_); obj("dl",me,dl_,smooth=False)
    for i in range(far):   # the forest goes on: no open horizon
        x,y=q.uniform(x0-24,x1+24),q.uniform(y0-26,y0-1); inst(T[q.randrange(5)],(x,y,0),q.uniform(0,6.28),q.uniform(.9,1.4)); inst(K[q.randrange(4)],(x,y,q.uniform(5,10)),q.uniform(0,6.28),q.uniform(1.3,2.0)); inst(B[q.randrange(4)],(x+q.uniform(-2,2),y+1,q.uniform(.5,1.6)),q.uniform(0,6.28),q.uniform(2.2,4.2))
    for i in range(far//2): x,y=(x0-1-q.uniform(0,14) if i%2 else x1+1+q.uniform(0,14)),q.uniform(y0,y1+8); inst(T[q.randrange(5)],(x,y,0),q.uniform(0,6.28),q.uniform(.9,1.3)); inst(K[q.randrange(4)],(x,y,q.uniform(5,10)),q.uniform(0,6.28),q.uniform(1.3,1.9)); inst(B[q.randrange(4)],(x,y,q.uniform(.5,1.4)),q.uniform(0,6.28),q.uniform(2.0,3.6))
    land("ffar",x0-160,x1+160,y0-160,y1+120,pm("ffarm",(.030,.030,.014),.95),.3,.05,60,z=-.45)
    for o in T+K+B+G: o.location=(0,0,-60)
    return P
def fz(x,y): return .10*noise.noise(Vector((x*.45,y*.45,1)))+.035*noise.noise(Vector((x*1.8,y*1.8,2)))      # height of the forest floor
def fog(ys,al,col,e,w=120,h=14):
    """layers of mist across the view"""
    haze(ys,al,col=col,e=e)
    for o in S.objects:
        if o.name.startswith("Plane"): o.scale=(w,h,1); o.location.z=h/2-1
def rays(src,tgts,m=None,w0=.15,w1=1.1,alpha=.05,col=(.6,.78,1)):
    """shafts of light: soft cones from src to the targets"""
    m=bpy.data.materials.new("raym"); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o_=n.nodes.new("ShaderNodeOutputMaterial"); ad=n.nodes.new("ShaderNodeAddShader"); tp=n.nodes.new("ShaderNodeBsdfTransparent"); em=n.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(*col,1); lw=n.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; iv=n.nodes.new("ShaderNodeMath"); iv.operation="SUBTRACT"; iv.inputs[0].default_value=1; n.links.new(lw.outputs["Facing"],iv.inputs[1]); pw=n.nodes.new("ShaderNodeMath"); pw.operation="POWER"; pw.inputs[1].default_value=2.4; n.links.new(iv.outputs[0],pw.inputs[0]); mu=n.nodes.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=alpha; n.links.new(pw.outputs[0],mu.inputs[0]); n.links.new(mu.outputs[0],em.inputs[1]); n.links.new(tp.outputs[0],ad.inputs[0]); n.links.new(em.outputs[0],ad.inputs[1]); n.links.new(ad.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"; O=[]
    for t in tgts: v,f=tube([Vector(src).lerp(Vector(t),k/6) for k in range(7)],lambda s:w0+(w1-w0)*s,18); me=bpy.data.meshes.new("ray"); me.from_pydata([tuple(a) for a in v],[],f[:-2]); o=obj("ray",me,m); o.visible_shadow=False; O.append(o)
    return O
# ---------- running figures, tracking camera ----------
def dressV(r,f,shawl=True):
    o=[bunhair(v,r,f=f),dhotiback(v,r,f=f,m=shawlm)]; return o+([drape(v,r,f=f)] if shawl else [])
def hold_lota(r,f,side="r",dx=.072):
    """the lota hangs in the hand (fixed at picture f)"""
    S.frame_set(f); p=bonepos(r,"middle_02_"+side); a=r.rotation_euler.z; ox=(-1 if side=="r" else 1)*dx; l=lota("LOTAH",br,(p.x+ox*math.cos(a),p.y+ox*math.sin(a),p.z-.203)); l.rotation_euler=(0,math.radians(-6),a+2.6); fixto(l,r,"hand_"+side); return l
def runner(R,s,x,y,face,speed=3.1,T=.64,lean=1.5,g=0,look=0,phase=0):
    """runs through shot s; (x,y) = place at its first second. returns pos(t)"""
    A=Actor(R,ground=g); A.curl("r",62); A.curl("l",30); a=math.radians(face); d=(math.sin(a),-math.cos(a)); pos=lambda t:(x+d[0]*speed*(t-t0(s)),y+d[1]*speed*(t-t0(s)))
    each(lambda f,t:A.run(f,t-t0(s)+9*T,*pos(t),face,speed=speed,T=T,lean=lean,look=look*math.sin(t*2.3),phase=phase,armR=lambda w:(44,-20*w-4,-40,26),armL=lambda w:(46,34*w-2,-78,44))); return pos
def track(s,lens,fs,cam_,tgt_,shake=.006):
    """camera of shot s as functions of time (after camera()): tracking without easing"""
    for f in range(1,N+1):
        if shot(f)!=s: continue
        t=(f-1)/FPS; j=Vector((shake*math.sin(f*.55)+shake*.5*math.sin(f*1.3),0,shake*math.sin(f*.7+1)+shake*.6*math.sin(f*1.7))); co.location=Vector(cam_(t))+j; tg.location=Vector(tgt_(t))+j*.6; cam.lens=lens; cam.dof.aperture_fstop=fs; co.keyframe_insert("location",frame=f); tg.keyframe_insert("location",frame=f); cam.keyframe_insert("lens",frame=f); cam.dof.keyframe_insert("aperture_fstop",frame=f)
# ---------- Shivling, temple ----------
def stone_mats():
    global LING,STN,WHT,GOLD,ASHM
    LING=ph.tex(["slab_tiles","granite_tile","rock_surface","dark_rock","rock_face_03"],.5,tint=(.26,.25,.26),rough=-.12,bump=.25,name="ling"); STN=ph.tex(["rock_wall_08","stone_wall","rock_face_03","sandstone_blocks"],1.2,tint=(.62,.60,.56),name="stonem"); WHT=ph.tex(["painted_plaster_wall","plastered_wall","white_plaster_02","beige_wall_001"],2.0,tint=(.92,.84,.70),bump=.5,name="limew"); GOLD=pm("gold",(.95,.58,.16),.24,Metallic=1); ASHM=pm("ashm",(.80,.78,.72),.9); [setattr(m,"use_fake_user",True) for m in(LING,STN,WHT,GOLD,ASHM)]
def shivling(x,y,z=0,s=1.0,base=False,parent=None,ash=True,m=None):
    """smooth dark stone with three lines of ash; base=True: on the round stone with the spout"""
    E_=empty("LINGAM",(x,y,z),parent); E_.scale=(s,)*3; h=.40; prof=[(.001,-.30),(.120,-.30),(.122,0),(.121,.14),(.118,.22)]+[(.118*math.cos(a),.22+.165*math.sin(a)) for a in [i*math.pi/2/9 for i in range(1,9)]]+[(.001,.385)]
    lathe("lingam",prof,m or LING,n=72,parent=E_)
    if not ash: return E_
    for k,z_ in enumerate((.165,.190,.215)):
        v,f=tube([Vector((.1215*math.cos(a),.1215*math.sin(a),z_+.004*math.sin(a*3+k))) for a in [math.radians(-90-52+104*i/24) for i in range(25)]],lambda s_:.0052*math.sin(math.pi*(.08+.84*s_))**.4,8); me=bpy.data.meshes.new("ash3"); me.from_pydata([tuple(q) for q in v],[],f); obj("ash3",me,ASHM,E_)
    d=ball("tilak",.011,pm("tilakm",(.62,.05,.02),.6)); d.parent=E_; d.location=(0,-.1215,.190); d.scale=(1,.35,1.35)
    if base:
        lathe("pind",[(.001,-.30),(.34,-.30),(.35,-.24),(.27,-.20),(.25,-.12),(.30,-.07),(.345,-.045),(.345,-.01),(.30,0),(.285,-.030),(.125,-.030),(.001,-.03)],LING,n=72,parent=E_); slab("spout",LING,-.07,.07,-.62,-.27,-.075,-.012,cell=.1,amp=.002,bev=.02,parent=E_)
    return E_
def garland(P,m=None,r=.019,sag=0,n=60,parent=None,seed=3):
    """marigold garland along points P"""
    m=m or bpy.data.materials.get("marim") or pm("marim",(.92,.30,.015),.65); m2=bpy.data.materials.get("marim2") or pm("marim2",(.95,.55,.03),.65); q=random.Random(seed); L=smooth_line(P,12); D=[0]
    for a,b in zip(L,L[1:]): D.append(D[-1]+(b-a).length)
    me=[]
    for mm in(m,m2):
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=3,radius=r)
        for v in b.verts: v.co*=1+.16*noise.noise(v.co*190)+.10*math.sin(v.co.z*900)
        e=bpy.data.meshes.new("mgf"); b.to_mesh(e); b.free(); e.materials.append(mm); me.append(e)
    k=max(2,int(D[-1]/(r*1.55)))
    for i in range(k+1):
        d=D[-1]*i/k; j=max(0,min(len(L)-2,next((w for w in range(len(D)-1) if D[w+1]>=d),len(L)-2))); p=L[j].lerp(L[j+1],(d-D[j])/max(1e-6,D[j+1]-D[j])); o=bpy.data.objects.new("mgf",me[1 if i%7==3 else 0]); C.objects.link(o); o.location=p; o.parent=parent; o.rotation_euler=[q.uniform(0,6) for _ in range(3)]
def bellobj(x,y,z,l=.35,s=1.0,m=None):
    """temple bell on a chain; origin at the hook, swing with rotation"""
    BE=empty("BELL",(x,y,z)); BE.scale=(s,)*3; m=m or GOLD; lathe("bell",[(.001,-l),(.03,-l),(.062,-l-.03),(.080,-l-.09),(.090,-l-.17),(.112,-l-.24),(.140,-l-.27),(.136,-l-.275),(.104,-l-.245),(.082,-l-.17),(.070,-l-.09),(.001,-l-.03)],m,parent=BE); v,f=tube([Vector((0,0,-l*i/5)) for i in range(6)],lambda s_:.008,7); me=bpy.data.meshes.new("rop"); me.from_pydata([tuple(a) for a in v],[],f); obj("rop",me,m,BE); lathe("clap",[(.001,-l-.31),(.022,-l-.30),(.026,-l-.28),(.010,-l-.26),(.008,-l-.05),(.001,-l-.05)],m,parent=BE); return BE
def temple(x,y,s=1.0,m=None,trim=None,z=0,seed=1,lay=17,w=1.0,inner=True,flag=True):
    """small invented temple: plinth, steps, cell with a door towards -y, stepped curved tower, golden top, flag"""
    E_=empty("TEMPLE",(x,y,z)); E_.scale=(s,)*3; m=m or WHT; trim=trim or pm("trimr",(.55,.10,.04),.7); S_=lambda n,mm,*a,**k:slab(n,mm,*a,parent=E_,**k)
    S_("pl",STN,-1.75,1.75,-1.9,1.6,-.4,.30,cell=.3,amp=.02,bev=.04); [S_("st",STN,-.75,.75,-1.9-.30*(3-k),-1.6-.30*(3-k)+.05,-.4,.075+.075*k-.0,cell=.2,amp=.012,bev=.03,seed=k) for k in range(3)]
    for a in((-1.10,-.46,-1.0,1.1,.28,2.05),(.46,1.10,-1.0,1.1,.28,2.05),(-1.1,1.1,.95,1.15,.28,2.05),(-.5,.5,-1.0,-.80,1.72,2.05)): S_("cl",m,a[0],a[1],a[2],a[3],a[4],a[5],cell=.25,amp=.010,bev=.02,seed=seed)
    for a in((-.56,-.46,-1.05,-.98,.28,1.80),(.46,.56,-1.05,-.98,.28,1.80),(-.60,.60,-1.06,-.97,1.72,1.84)): S_("fr",trim,*a,cell=.3,amp=.004,bev=.01)
    S_("cor",trim,-1.24,1.24,-1.16,1.26,2.05,2.17,cell=.3,amp=.006,bev=.03); H=.155
    for k in range(lay):
        u=k/lay; r=1.06*(1-.80*u**1.75)*w; z0=2.17+H*k; S_("sh",m,-r,r,.05-r,.05+r,z0,z0+H*.80,cell=.5,amp=.006,bev=.02,seed=k); S_("sh",m if k%4 else trim,-r*.93,r*.93,.05-r*.93,.05+r*.93,z0+H*.78,z0+H*1.02,cell=.6,amp=.004,bev=.01,seed=k)
        for sx,sy in((1,0),(-1,0),(0,-1)): S_("rib",m,*( (sx*r-.05,sx*r+.05,.05-.28*(1-u*.6),.05+.28*(1-u*.6)) if sx else (-.28*(1-u*.6),.28*(1-u*.6),.05+sy*r-.05,.05+sy*r+.05)),z0,z0+H*.86,cell=.5,amp=.004,bev=.015,seed=k)
    zt=2.17+H*lay; rr=1.06*.20*w; am=[(.001,0),(rr*1.1,0),(rr*1.9,.06),(rr*2.05,.13),(rr*1.9,.20),(rr*1.0,.26),(.001,.26)]; lathe("amal",am,m,(0,.05,zt),n=40,parent=E_); lathe("kal",[(.001,0),(.07,.0),(.05,.05),(.12,.12),(.13,.19),(.07,.27),(.04,.31),(.06,.34),(.02,.40),(.001,.58)],GOLD,(0,.05,zt+.25),n=32,parent=E_)
    if flag:
        v,f=tube([Vector((.16,.05,zt+.1)),Vector((.17,.05,zt+.7)),Vector((.18,.05,zt+1.35))],lambda s_:.012,7); me=bpy.data.meshes.new("pole"); me.from_pydata([tuple(a) for a in v],[],f); obj("pole",me,GOLD,E_); n=16; me=bpy.data.meshes.new("flag"); me.from_pydata([(.18+.62*i/n,.05,zt+1.32-.02*i/n-(j/6)*.36*(1-i/n)-.18*i/n*(j/6)) for j in range(7) for i in range(n+1)],[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(6) for i in range(n)]); fl=obj("flag",me,pm("flagm",(.92,.22,.01),.7),E_); wv=fl.modifiers.new("w","WAVE"); wv.use_y=False; wv.use_normal=True; wv.height=.07; wv.width=.35; wv.narrowness=3; wv.speed=.055; wv.time_offset=-100
    if inner: S_("in",pm("darkin",(.10,.065,.04),.9),-.9,.9,.85,.95,.3,2.0,cell=.6,amp=.01,bev=.01)
    return E_
