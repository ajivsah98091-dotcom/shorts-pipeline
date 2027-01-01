"""Shared for the Ugna video from part 3c on (exec after ubase, cuts, uyard, uplain): mark/figures, light that changes, drops that shine, Mahadev as a shining silhouette."""
mid=lambda s:F((CUT+[N/FPS])[s])+3; t0=lambda s:CUT[s]; seen=set()
def see(): global seen; seen={o.name for o in S.objects}
def mark(s):
    """everything made since the last mark/see is visible only in these shots"""
    global seen; [only(o,s) for o in S.objects if o.name not in seen and (o.parent is None or o.parent.name in seen)]; see()
def figs(b,r,name,shots):
    """one copy of a figure per shot, all made before the first only()"""
    R={i:twin(b,r,"%s%d"%(name,i)) for i in shots}; return R
def cast(*groups):
    """visible only in their shot; the original person never"""
    for R in groups: [only(R[i],[i]) for i in R]
def each(fn):
    for f in range(1,N+1): fn(f,(f-1)/FPS)
def day(keys,sun=None,hz=None):
    """light of the whole scene as a factor over time: keys=((second,factor),...); a jump needs two keys 1/24 s apart"""
    bg=S.world.node_tree.nodes["Background"].inputs[1]; b0=bg.default_value; L=[o.data for o in S.objects if o.name.startswith("sun")]; e0=[l.energy for l in L]; H=[m.node_tree.nodes for m in bpy.data.materials if m.name.startswith("haze")]; H=[[n for n in q if n.type=="EMISSION"][0].inputs[1] for q in H]; h0=[h.default_value for h in H]
    for f in range(1,N+1):
        t=(f-1)/FPS; bg.default_value=b0*tr(t,*keys); bg.keyframe_insert("default_value",frame=f); ks=tr(t,*(sun or keys)); kh=tr(t,*(hz or keys))
        for l,e in zip(L,e0): l.energy=e*ks; l.keyframe_insert("energy",frame=f)
        for h,e in zip(H,h0): h.default_value=e*kh; h.keyframe_insert("default_value",frame=f)
def jump(*K):
    """keys for day(): one value per shot, without a soft change over the cut: jump(1,.1,(.1,1)) ; a pair = changes during the shot"""
    o=[]
    for i,k in enumerate(K): a=CUT[i]; b=(CUT+[N/FPS])[i+1]-1/FPS; x,y=(k if isinstance(k,tuple) else (k,k)); o+=[(a,x),(b-.01,y)]
    return o
shinem=pm("shine",(.6,.85,1),.1,Emission_Color=(.36,.70,1,1),Emission_Strength=1.9); shinem.use_fake_user=True
gangam=pm("ganga",(.82,.94,1),.03,Transmission_Weight=1.0,IOR=1.333,Emission_Color=(.30,.62,1,1),Emission_Strength=.10); gangam.use_fake_user=True
def lightat(loc,e,col=(.50,.80,1),size=.05,keys=None):
    l=bpy.data.lights.new("pt","POINT"); l.energy=e; l.color=col; l.shadow_soft_size=size; o=bpy.data.objects.new("pt",l); C.objects.link(o); o.location=loc
    if keys: each(lambda f,t:(setattr(l,"energy",e*tr(t,*keys)),l.keyframe_insert("energy",frame=f)))
    return o
def ball(name,r,m,sub=3):
    me=bpy.data.meshes.new(name); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r); bm.to_mesh(me); bm.free(); return obj(name,me,m)
def falldrop(p,ts,ground=.012,r=.006,g=9.8,m=None,grow=.55):
    """a drop grows at p, lets go at second ts and falls; returns the second of the hit"""
    o=ball("drop1",r,m or shinem); th=ts+math.sqrt(2*max(.01,p[2]-ground)/g)
    def fn(f,t):
        u=t-ts; s=max(0,min(1,(u+grow)/grow)) if u<0 else (1 if t<th else 0); z=p[2]-.5*g*max(0,u)**2; o.location=(p[0],p[1],max(ground,z)); k=1.35 if u>0 else 1+.3*s; o.scale=(s/k**.5,s/k**.5,s*k); o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
    each(fn); return th
_sp=None
def spot(x,y,t,z=.018,r=.16,hold=1.0,e=1.2):
    """where a drop falls, the dust shines: ring of light that stays"""
    global _sp
    if not _sp:
        _sp=bpy.data.materials.new("spotm"); _sp.use_nodes=True; n=_sp.node_tree; n.nodes.clear(); L=n.links.new; o=n.nodes.new("ShaderNodeOutputMaterial"); mx=n.nodes.new("ShaderNodeAddShader"); tp=n.nodes.new("ShaderNodeBsdfTransparent"); em=n.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(.35,.70,1,1); tc=n.nodes.new("ShaderNodeTexCoord"); g=n.nodes.new("ShaderNodeTexGradient"); g.gradient_type="QUADRATIC_SPHERE"; L(tc.outputs["Object"],g.inputs[0]); oi=n.nodes.new("ShaderNodeObjectInfo"); sp=n.nodes.new("ShaderNodeSeparateColor"); L(oi.outputs["Color"],sp.inputs[0]); a=n.nodes.new("ShaderNodeMath"); a.operation="MULTIPLY"; L(g.outputs[1],a.inputs[0]); L(sp.outputs[0],a.inputs[1]); b=n.nodes.new("ShaderNodeMath"); b.operation="MULTIPLY"; b.inputs[1].default_value=2.6; L(a.outputs[0],b.inputs[0]); L(b.outputs[0],em.inputs[1]); L(tp.outputs[0],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(mx.outputs[0],o.inputs[0]); _sp.cycles.emission_sampling="NONE"; _sp.use_fake_user=True
    me=bpy.data.meshes.new("spot"); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); o=obj("spot",me,_sp,smooth=False); o.location=(x,y,z); o.visible_shadow=False
    def fn(f,T_): u=T_-t; k=0 if u<0 else min(1,u/.16); a=0 if u<0 else hold*(1+1.4*math.exp(-u*6)); s=max(1e-4,r*(.35+.65*k)*(1 if u>=0 else 0)); o.scale=(s,s,s); o.color=(a,a,a,1); o.keyframe_insert("scale",frame=f); o.keyframe_insert("color",frame=f)
    each(fn)
    return lightat((x,y,z+.06),e,keys=((t-.02,0),(t+.05,2.2),(t+.5,hold)))
def river(name,P,r,m=None,amp=.010,k=1.0,seed=0,t1=None,dur=1.0):
    """water that runs along the points P (glowing); t1,dur = it grows out from the first point"""
    L=smooth_line(P,10); v,f=tube(L,lambda s:r*(.75+.5*math.sin(s*9+seed)**2*.5),12); me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=obj(name,me,m or gangam)
    if t1 is not None: b=o.modifiers.new("b","BUILD"); b.frame_start=F(t1); b.frame_duration=int(dur*FPS)
    t=bpy.data.textures.new(name,"CLOUDS"); t.noise_scale=.05; e=empty(name+"E"); e.scale=(1,1,2.2); [at(e,f_,(seed,0,1.5*k*(f_-1)/FPS*-1)) for f_ in(1,N)]; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.texture_coords="OBJECT"; d.texture_coords_object=e; d.strength=amp; d.mid_level=.5; return o
def sparks(n,src,t0_,t1_,life=1.6,vz=(.1,.3),r=.0014,spread=.1,seed=5,m=None,sway=.02):
    """small lights that rise slowly"""
    q=random.Random(seed); me=ball("spk0",r,m or shinem,2); me.hide_render=True; d_=me.data
    for i in range(n):
        o=bpy.data.objects.new("spk",d_); C.objects.link(o); b=q.uniform(t0_,t1_); p=Vector(src(q)); v=q.uniform(*vz); k0=q.uniform(.6,1.6); a=q.uniform(0,6); j=Vector((q.gauss(0,spread),q.gauss(0,spread),q.gauss(0,spread)))
        for f in range(1,N+1):
            t=(f-1)/FPS-b; s=k0*max(0,min(1,t*4))*max(0,1-max(0,t)/life); o.scale=(s,)*3; o.location=p+j+Vector((sway*math.sin(t*3+a),sway*math.cos(t*2.4+a),max(0,t)*v)); o.keyframe_insert("scale",frame=f); o.keyframe_insert("location",frame=f)
def flood(name,P,n=20,w=.012,r=(.0012,.0048),seed=0,t1=None,dur=1.0):
    """running water made of many thin threads that cross each other"""
    q=random.Random(seed)
    for i in range(n): a,b=q.uniform(0,6.28),q.uniform(0,6.28); river(name,[Vector(p)+Vector((math.cos(a+k*.9),math.sin(a+k*.9)*.5,0))*w*q.uniform(.3,1.1)*min(1,.35+k*.2) for k,p in enumerate(P)],q.uniform(*r),amp=.005,seed=seed+i*1.7,k=q.uniform(.8,1.3),t1=None if t1 is None else t1+q.uniform(0,.25),dur=dur)
# ---------- Mahadev: only from behind, as silhouette or as light ----------
def head_axes(r,f):
    S.frame_set(f); h0=bonepos(r,"head"); h1=bonepos(r,"head",True); ax_=(h1-h0).normalized(); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); bk=-(fw-ax_*fw.dot(ax_)).normalized(); sd=ax_.cross(bk); return h0,h1,ax_,bk,sd,h0+(h1-h0)*.60+bk*.012
def crescent(R=.085,m=None):
    V_=[];F_=[]; n=40; m=m or pm("moon",(.95,.97,1),.3,Emission_Color=(.85,.93,1,1),Emission_Strength=7)
    for y in(-.006,.006):
        for i in range(n+1):
            a=math.radians(-205+230*i/n); c=Vector((R*math.cos(a),y,R*math.sin(a))); w=.36*R*math.sin(math.pi*i/n)**.8+.0008; d=c.normalized() if 0 else Vector((math.cos(a),0,math.sin(a))); V_+=[c,c-d*w]
    k=2*(n+1); F_=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]+[(k+2*i,k+2*i+1,k+2*i+3,k+2*i+2) for i in range(n)]+[(2*i,k+2*i,k+2*i+2,2*i+2) for i in range(n)]+[(2*i+1,2*i+3,k+2*i+3,k+2*i+1) for i in range(n)]; me=bpy.data.meshes.new("crescent"); me.from_pydata(V_,[],F_); return obj("crescent",me,m)
def trident(loc,h=2.25,rot=(0,0,0),m=None):
    E_=empty("TRI",loc); E_.rotation_euler=rot; m=m or pm("trim",(.10,.075,.05),.35,Metallic=.8)
    def tb(P,r): v,f=tube(smooth_line(P,8),r,10); me=bpy.data.meshes.new("tri"); me.from_pydata(v,[],f); return obj("tri",me,m,E_)
    tb([(0,0,0),(0,0,h*.4),(0,0,h*.8)],lambda s:.014); tb([(0,0,h*.8),(0,0,h*.92),(0,0,h+.06)],lambda s:.013*(1-.95*max(0,(s-.7)/.3)) if s>.7 else .013)
    for s_ in(-1,1): tb([(0,0,h*.80),(s_*.085,0,h*.815),(s_*.125,0,h*.87),(s_*.110,0,h*.93),(s_*.135,0,h+.005)],lambda s:.012*(1-.93*max(0,(s-.72)/.28)) if s>.72 else .012)
    lathe("triring",[(.001,-.02),(.026,-.012),(.030,0),(.026,.012),(.001,.02)],m,(0,0,h*.80),n=20,parent=E_)
    dm=lathe("damaru",[(.001,-.075),(.052,-.075),(.055,-.068),(.018,0),(.055,.068),(.052,.075),(.001,.075)],m,(.055,.0,h*.70),n=28,parent=E_); dm.rotation_euler=(0,math.radians(78),0); return E_
def mukut(b,r,f=1,seed=11,moon=True,side=1):
    """matted hair wound up high on the head, with the crescent moon; fixed to the head"""
    h0,h1,ax_,bk,sd,c=head_axes(r,f); q=random.Random(seed); V_=[];F_=[]; up=(ax_*.93+bk*.30).normalized(); e1=sd; e2=up.cross(sd)
    def add(P,r0,k=4,n=7):
        v,fc=tube(smooth_line(P,k),lambda s:r0*(1+.16*math.sin(s*43+r0*900))*(1-.25*s),n); i=len(V_); V_.extend(v); F_.extend([tuple(i+x for x in g) for g in fc])
    top=c+up*.118
    for i in range(190):   # hair pulled up from the whole rim of the head
        a=2*math.pi*i/190+q.uniform(-.02,.02); el=q.uniform(-.30,.30); d=(ax_*el+(bk*math.cos(a)+sd*math.sin(a))*math.sqrt(1-el*el)).normalized()
        if d.dot(-bk)>.55 and el<.12: continue
        add([c+d.lerp(up,u).normalized()*(.103+.010*u) for u in(0,.3,.6,.85)]+[top+(e1*math.sin(a)+e2*-math.cos(a))*.030+up*.03],q.uniform(.0045,.0075))
    for k,(R_,z,n_) in enumerate(((.072,.010,9),(.068,.042,9),(.060,.074,8),(.050,.104,7),(.036,.132,6),(.018,.154,5))):   # coils
        for j in range(n_): a0=q.uniform(0,6.28); rr=R_*q.uniform(.80,1.08); add([top+(e1*math.cos(a0+w*1.1)+e2*math.sin(a0+w*1.1))*rr*(1+.04*math.sin(w*3+j))+up*(z+.012*math.sin(w+j)+q.gauss(0,.003)) for w in range(7)],q.uniform(.008,.013))
    for j in range(26): a=q.uniform(0,6.28); add([top+(e1*math.cos(a)+e2*math.sin(a))*.02+up*.14,top+(e1*math.cos(a)+e2*math.sin(a))*.035+up*q.uniform(.17,.21),top+(e1*math.cos(a+.5)+e2*math.sin(a+.5))*.07+up*q.uniform(.15,.20)],.0045)
    me=bpy.data.meshes.new("mukut"); me.from_pydata(V_,[],F_); o=obj("mukut",me,hairm); O=[o]
    if moon:
        m_=crescent(.070); m_.location=top+sd*side*.088+up*.085; R_=Matrix((sd*side,-bk,up)).transposed(); m_.rotation_euler=(R_@Matrix.Rotation(math.radians(-24),3,"Y")).to_euler(); O.append(m_)
    for x in O: fixto(x,r,"head")
    return O,top,up
def snake(b,r,f=1,side=1):
    """serpent round the neck, its hood above one shoulder; only an outline"""
    S.frame_set(f); p=bonepos(r,"neck_01"); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); sd=Vector((0,0,1)).cross(fw).normalized()*side; z=Vector((0,0,1)); m=pm("snake",(.05,.045,.035),.35)
    P=[p+(sd*math.cos(a)*.088+fw*(math.sin(a)*.085+.02))+z*(.035+.018*math.cos(a)-.03*max(0,math.sin(a))) for a in [math.radians(x) for x in range(-40,321,30)]]; P+=[p+sd*.15+fw*.03+z*.055,p+sd*.19+fw*.03+z*.10,p+sd*.185+fw*.035+z*.155,p+sd*.175+fw*.055+z*.185]
    v,fc=tube(smooth_line(P,6),lambda s:.016*(.35+.65*min(1,s*5)) if s<.90 else .016*(1+1.0*math.sin(math.pi*min(1,(s-.90)/.10))),10); me=bpy.data.meshes.new("snake"); me.from_pydata(v,[],fc); o=obj("snake",me,m); fixto(o,r,"spine_03"); return o
def halo(loc,size=3.2,e=7,col=(1,.86,.62),col2=(.28,.55,1),rays=.55,keys=None,tilt=0):
    """round light with soft rays, a plane that stands across the view (normal = y)"""
    m=bpy.data.materials.new("halom"); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); L=n.links.new; N_=n.nodes.new
    def mt(op,a,b=None,c_=None):
        x=N_("ShaderNodeMath"); x.operation=op
        for i,v in enumerate((a,b,c_)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L(v,x.inputs[i])
        return x.outputs[0]
    o_=N_("ShaderNodeOutputMaterial"); ad=N_("ShaderNodeAddShader"); tp=N_("ShaderNodeBsdfTransparent"); em=N_("ShaderNodeEmission"); tc=N_("ShaderNodeTexCoord"); sx=N_("ShaderNodeSeparateXYZ"); L(tc.outputs["Object"],sx.inputs[0]); x,y=sx.outputs[0],sx.outputs[1]; r=mt("SQRT",mt("ADD",mt("MULTIPLY",x,x),mt("MULTIPLY",y,y))); an=mt("ARCTAN2",y,x)
    cx=N_("ShaderNodeCombineXYZ"); L(mt("COSINE",an),cx.inputs[0]); L(mt("SINE",an),cx.inputs[1]); v_=N_("ShaderNodeValue"); L(v_.outputs[0],cx.inputs[2]); no=N_("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=4.5; no.inputs["Detail"].default_value=3; L(cx.outputs[0],no.inputs[0]); [setattr(v_.outputs[0],"default_value",q_) or v_.outputs[0].keyframe_insert("default_value",frame=f_) for f_,q_ in((1,0),(N,N/FPS*.10))]
    edge=mt("MAXIMUM",mt("SUBTRACT",1,r),0); core=mt("EXPONENT",mt("MULTIPLY",r,-7.5)); ry=mt("MULTIPLY",mt("POWER",mt("MAXIMUM",mt("MULTIPLY_ADD",no.outputs[0],2.4,-.75),0),2.2),mt("EXPONENT",mt("MULTIPLY",r,-3.0))); st=mt("MULTIPLY",mt("ADD",core,mt("MULTIPLY",ry,rays)),mt("POWER",edge,1.3)); K_=N_("ShaderNodeValue"); K_.outputs[0].default_value=e; L(mt("MULTIPLY",st,K_.outputs[0]),em.inputs[1])
    mxc=N_("ShaderNodeMix"); mxc.data_type="RGBA"; L(mt("MINIMUM",mt("MULTIPLY",r,2.6),1),mxc.inputs[0]); mxc.inputs[6].default_value=(*col,1); mxc.inputs[7].default_value=(*col2,1); L(mxc.outputs[2],em.inputs[0]); L(tp.outputs[0],ad.inputs[0]); L(em.outputs[0],ad.inputs[1]); L(ad.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
    if keys: each(lambda f,t:(setattr(K_.outputs[0],"default_value",e*tr(t,*keys)),K_.outputs[0].keyframe_insert("default_value",frame=f)))
    me=bpy.data.meshes.new("halo"); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); o=obj("halo",me,m,smooth=False); o.location=loc; o.rotation_euler=(math.radians(90+tilt),0,0); o.scale=(size,size,size); o.visible_shadow=False; o.visible_diffuse=False; return o
def backlight(loc,tgt,e,size=1.6,col=(1,.84,.60),keys=None):
    o=fill(loc,tgt,e,size,col); o.visible_camera=False
    if keys: l=o.data; each(lambda f,t:(setattr(l,"energy",e*tr(t,*keys)),l.keyframe_insert("energy",frame=f)))
    return o
def stars(y=45,n=420,x=60,z0=-6,z1=50,seed=3):
    """night sky: wall of deep blue with stars"""
    m=bpy.data.materials.new("sky9"); m.use_nodes=True; nn=m.node_tree; nn.nodes.clear(); L=nn.links.new; o_=nn.nodes.new("ShaderNodeOutputMaterial"); em=nn.nodes.new("ShaderNodeEmission"); tc=nn.nodes.new("ShaderNodeTexCoord"); no=nn.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=.055; no.inputs["Detail"].default_value=7; L(tc.outputs["Object"],no.inputs[0]); rp=nn.nodes.new("ShaderNodeValToRGB"); e=rp.color_ramp.elements; e[0].position=.36; e[0].color=(.002,.005,.016,1); e[1].position=.72; e[1].color=(.035,.075,.20,1); k=e.new(.56); k.color=(.010,.024,.075,1); L(no.outputs[0],rp.inputs[0]); L(rp.outputs[0],em.inputs[0]); em.inputs[1].default_value=1; L(em.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
    me=bpy.data.meshes.new("sky9"); me.from_pydata([(-x*2,y,-40),(x*2,y,-40),(x*2,y,90),(-x*2,y,90)],[],[(0,1,2,3)]); w=obj("sky9",me,m,smooth=False); w.visible_shadow=False
    q=random.Random(seed); sm=pm("star",(1,1,1),.5,Emission_Color=(.8,.9,1,1),Emission_Strength=16); V_=[];F_=[]
    for i in range(n): c=Vector((q.uniform(-x,x),y-1,q.uniform(z0,z1))); s=.020*q.random()**4+.0055; k=len(V_); s*=y/22; V_+=[c+Vector((-s,0,0)),c+Vector((0,0,-s)),c+Vector((s,0,0)),c+Vector((0,0,s))]; F_.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new("stars"); me.from_pydata(V_,[],F_); return w,obj("stars",me,sm,smooth=False)
def mahadev(b,r,x,y,face=0,f=1,ground=.0,length=.62,side=1,snk=True,arms=None,armr=None,tri=True,z=None,breath=1.0):
    """dresses one copy of ugna() as Mahadev: hair wound high with moon, long locks, serpent, trident in the right hand"""
    A=Actor(r,ground=ground); h=empty("HTRI"); tri and A.grip("r",h); A.curl("r",74 if tri else 22); A.curl("l",22); a=math.radians(face); fx=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)); tx=fx(-.50,-.20); h.location=(*fx(-.455,-.175),ground+1.22)
    def fn(f_,t): w=math.sin(t*1.5)*breath; A.pose(f_,x,y,face,spread=-2,drop=.02,feet=((.05,0,4),(-.05,0,4)),bend=(0,-1+.7*w,-1),side=.5*w,neck=-1,head=(-1,0,0),armL=arms or (47,-3,-15,8),armR=armr or ((36,20,-70,0) if tri else (47,-3,-15,8)))
    each(fn); jata_down(b,r,f=f,front=.0,length=length,n=300); O,top,up=mukut(b,r,f,side=side); dhotiback(b,r,f=f,front=True); dhotiback(b,r,f=f); T_=trident((*tx,ground),rot=(0,0,a)) if tri else None
    if snk: snake(b,r,f,side=side)
    return A,top,up,T_
def prints(P,fade,e=3.0,col=(.45,.75,1),keep_=0):
    """shining footprints: P = (x,y,angle,side), each goes dark at its second in fade"""
    m=bpy.data.materials.get("printm")
    if not m: m=bpy.data.materials.new("printm"); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o_=n.nodes.new("ShaderNodeOutputMaterial"); em=n.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value=(*col,1); oi=n.nodes.new("ShaderNodeObjectInfo"); sp=n.nodes.new("ShaderNodeSeparateColor"); mu=n.nodes.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=e; n.links.new(oi.outputs["Color"],sp.inputs[0]); n.links.new(sp.outputs[0],mu.inputs[0]); n.links.new(mu.outputs[0],em.inputs[1]); ad=n.nodes.new("ShaderNodeAddShader"); tp=n.nodes.new("ShaderNodeBsdfTransparent"); n.links.new(tp.outputs[0],ad.inputs[0]); n.links.new(em.outputs[0],ad.inputs[1]); n.links.new(ad.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
    O=[]
    for (x,y,a,s),t_ in zip(P,fade):
        V_=[];F_=[]
        def disc(cx,cy,rx,ry,n=22): k=len(V_); V_.extend([(cx*s+rx*math.cos(w),cy+ry*math.sin(w),0) for w in [2*math.pi*i/n for i in range(n)]]); F_.append(tuple(range(k,k+n)))
        disc(0,-.085,.030,.036); disc(.012,-.035,.024,.040); disc(.0,.040,.043,.042)
        for i,(tx,ty,r) in enumerate(((-.030,.108,.0165),(-.006,.114,.0115),(.013,.108,.0105),(.030,.098,.0095),(.044,.084,.0085))): disc(tx,ty,r,r*1.25)
        me=bpy.data.meshes.new("print"); me.from_pydata(V_,[],F_); o=obj("print",me,m,smooth=False); o.location=(x,y,.022); o.rotation_euler=(0,0,a); o.visible_shadow=False; l=lightat((x,y,.10),.9,keys=((t_,1),(t_+.45,0)))
        each(lambda f,t,o=o,t_=t_:(setattr(o,"color",(max(keep_,1-max(0,min(1,(t-t_)/.45))),)*3+(1,)),o.keyframe_insert("color",frame=f))); O.append(o)
    return O
def kneel(P,f,x,y,face=180,w=0,nod=-14,bend=3,join=None,armL=(30,50,-86,26),armR=(30,50,-86,26)):
    """kneels upright with folded hands; join=(empty l, empty r, gap, height, forward)"""
    P.pose(f,x,y,face,spread=7,drop=.44,hip=.06,feet=((-.24,.02,62),(-.27,.02,62)),bend=(bend,bend+w,bend),neck=-6 if nod<0 else 6,head=(nod,0,0),armL=armL,armR=armR)
    if join:
        h,k,g,z,fw=join; a=math.radians(face); c=(x+fw*math.sin(a),y-fw*math.cos(a)); r=(math.cos(a),math.sin(a)); at(h,f,(c[0]+r[0]*g,c[1]+r[1]*g,z)); at(k,f,(c[0]-r[0]*g,c[1]-r[1]*g,z))
# ---------- courtyard work ----------
def broom(l=.60,n=170,seed=3):
    """short Indian grass broom; origin = the hand, the grass points along -z, flat fan across x"""
    q=random.Random(seed); E_=empty("BROOM"); L=[]
    for i in range(n): a=q.gauss(0,1); b=q.gauss(0,.35); L.append(smooth_line([(.010*a,.010*b,.12),(.011*a,.011*b,0),(.022*a,.016*b,-l*.45),(.050*a,.024*b,-l*q.uniform(.88,1.04))],3))
    o=strands("straw",strawm,L,.0024); o.parent=E_
    for z in(.09,.03,-.05): v,f=tube([Vector((.030*math.cos(w),.022*math.sin(w),z+.004*w)) for w in [k*2*math.pi/16 for k in range(17)]],lambda s:.006,6); me=bpy.data.meshes.new("band"); me.from_pydata(v,[],f); obj("band",me,pm("bandm",(.25,.05,.03),.8),E_)
    return E_
def sweep(R,s,x,y,face,l=.60,T=1.05,amp=.24,hz=.53,rate=1.0,adv=.10):
    """a figure sweeps the ground, bent low; returns the broom. s = its shot"""
    A=Actor(R,ground=.0); h=empty("HSW%s"%s); A.grip("r",h); A.curl("r",72); A.curl("l",26); B=broom(l); a=math.radians(face); fw=(math.sin(a),-math.cos(a)); rt=(-math.cos(a),-math.sin(a)); B.rotation_mode="XYZ"
    def fn(f,t):
        t-=t0(s); w=math.sin(2*math.pi*t/T*rate); px,py=x+fw[0]*adv*t,y+fw[1]*adv*t; u=amp*w; hx,hy=px+fw[0]*.50+rt[0]*(.10+u),py+fw[1]*.50+rt[1]*(.10+u); up_=.02*max(0,math.cos(2*math.pi*t/T*rate)); at(h,f,(hx,hy,hz+up_)); at(B,f,(hx,hy,hz+up_+.0),(-33,26*w,face))
        A.pose(f,px,py,face,spread=5,drop=.10,hip=-.10,feet=((.16,0,0),(-.10,0,0)),bend=(21,20+1.5*w,17),twist=7*w,neck=6,head=(8,0,0),armL=(40,18,-50,30),armR=(34,46,-26,6))
    each(fn); return A,B,fw,rt
def turban(b,r,f,m,seed=2):
    """wound cloth on the head, for people of the village"""
    h0,h1,ax_,bk,sd,c=head_axes(r,f); q=random.Random(seed); V_=[];F_=[]; t_=c+ax_*.035
    for k in range(15):
        ti=(ax_+bk*q.uniform(-.25,.35)+sd*q.uniform(-.35,.35)).normalized(); e1=ti.cross(Vector((.3,1,.1))).normalized(); e2=ti.cross(e1); R_=q.uniform(.108,.126); z=q.uniform(-.005,.06); v,fc=tube(smooth_line([t_+(e1*math.cos(w)+e2*math.sin(w))*R_+ti*(z+.01*math.sin(w*2+k)) for w in [i*2*math.pi/9 for i in range(10)]],4),lambda s:.021,8); n=len(V_); V_+=v; F_+=[tuple(n+i for i in g) for g in fc]
    me=bpy.data.meshes.new("turban"); me.from_pydata(V_,[],F_); o=obj("turban",me,m); s_=ball("turbantop",.108,m); s_.location=t_+ax_*.02; [fixto(x,r,"head") for x in(o,s_)]; return o
def veil(b,r,f,m,length=.62,open_=.72):
    """cloth of a sari over head and shoulders, open in front"""
    h0,h1,ax_,bk,sd,c=head_axes(r,f); n=46; K=[(-.9,.02,.0),(-.55,.085,.0),(-.1,.118,.0),(.35,.129,.0),(.85,.160,.012),(1.2,.218,.02),(1.6,.246,.02),(2.2,.262,.02),(3.0,.266,.02),(4.2,.272,.02),(5.6,.285,.0)]; V_=[]; rows=smooth_line([Vector(k) for k in K],4); z0=c+ax_*.125; L_=length+.28
    for j,(u,rad,_) in enumerate([tuple(p) for p in rows]):
        h=(u+.9)/6.5; z=z0-Vector((0,0,1))*(h**1.05*L_)+ax_*0
        for i in range(n+1):
            a=-math.pi*open_+2*math.pi*open_*i/n; fq=min(1,max(0,(u-.2)/1.4)); w=1+(.050*math.sin(a*10+u*.5+2.2*noise.noise(Vector((a*1.3,u*.5,7))))+.075*noise.noise(Vector((a*2.1,u*.45,3))))*fq ; q9=max(0,min(1,(u-.45)/.6)); sx=1+.24*q9*q9*(3-2*q9); bun=.062*math.exp(-((u-.02)/.48)**2)*max(0,math.cos(a))**2; V_.append(z+bk*(math.cos(a)*(rad*w+bun)+.01)+sd*(math.sin(a)*rad*w*sx)+Vector((0,0,.004*noise.noise(Vector((a*3,u*2,1))))))
    F_=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(len(rows)-1) for i in range(n)]; me=bpy.data.meshes.new("veil"); me.from_pydata([tuple(p) for p in V_],[],F_); o=obj("veil",me,m); so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.004; s_=o.modifiers.new("s","SUBSURF"); s_.levels=1; s_.render_levels=1; fixto(o,r,"spine_03"); return o
def softsky(c=3.0):
    """the sky picture has its own bright sun: cut it off, so that only our sun throws hard light"""
    n=S.world.node_tree; e=[x for x in n.nodes if x.type=="TEX_ENVIRONMENT"][0]; v=n.nodes.new("ShaderNodeVectorMath"); v.operation="MINIMUM"; v.inputs[1].default_value=(c,c,c); n.links.new(e.outputs[0],v.inputs[0]); n.links.new(v.outputs[0],n.nodes["Background"].inputs[0])
def palms(P,f,ext=7):
    """turns both hands outwards, so that the palms can meet flat"""
    for s,sg in(("l",1),("r",-1)): P.rot("hand_"+s,f,(P.__dict__["curlax_"+s],-ext),(P.tw(s)[0],14*sg))
# ---------- fire ----------
def fire(name,src,t0_,t1_,size=1.0,n=26,e=7,light=40,seed=1,still=None,col=(1,.40,.08),up=.55):
    """living flames at src(t): soft glowing puffs, tongues, a flickering light and sparks. still=(a,b): between these seconds everything stands still in the air"""
    q=random.Random(seed); T_=(lambda t:t) if not still else (lambda t:t if t<still[0] else still[0]+(t-still[0])*.06 if t<still[1] else still[0]+(still[1]-still[0])*.06+(t-still[1]))
    om=bpy.data.materials.get("fireo") or puffmat("fireo",(1,.25,.02),.50,em=e*.42); ym=bpy.data.materials.get("firey") or puffmat("firey",(1,.52,.08),.62,em=e*.85); me=bpy.data.meshes.new(name); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)])
    for i in range(n):
        y_=i%2; m2=me.copy(); m2.materials.append(ym if y_ else om); o=bpy.data.objects.new(name,m2); C.objects.link(o); c=o.constraints.new("COPY_ROTATION"); c.target=co; o.visible_shadow=False; L=q.uniform(.32,.55)*(1 if not y_ else .7); off=q.random()*L; j=[q.gauss(0,1) for _ in range(4)]
        def fn(f,t,o=o,L=L,off=off,j=j,y_=y_):
            tt=T_(t); u=((tt+off)/L)%1; on=t0_<=t<=t1_; p=Vector(src(t-(u*L*.35 if not still else 0))); k=size*(.055 if y_ else .075)*(.45+1.1*math.sin(math.pi*min(1,u*.9+.12))); o.location=p+Vector((.022*j[0]+.03*math.sin(tt*9+j[2])*u,.022*j[1],u*.40*up/.55+.01*j[3]))*size; a=(min(1,u*7)*(1-u)**.8) if on else 0; o.scale=(k*(.62-.22*u)*(a>0),k*1.45*(a>0),k); o.color=(a,a,a,1); [o.keyframe_insert(w,frame=f) for w in("location","scale","color")]
        each(fn)
    l=bpy.data.lights.new("firel","POINT"); l.color=(1,.46,.16); l.shadow_soft_size=.06*size; lo_=bpy.data.objects.new("firel",l); C.objects.link(lo_)
    def fl(f,t): tt=T_(t); l.energy=light*(1+.22*math.sin(tt*13.1)+.16*math.sin(tt*29.3+1)+.1*math.sin(tt*6.1)) if t0_<=t<=t1_ else 0; lo_.location=Vector(src(t))+Vector((0,0,.13*size)); l.keyframe_insert("energy",frame=f); lo_.keyframe_insert("location",frame=f)
    each(fl); return lo_
def embers(n,src,t0_,t1_,vz=(.3,1.1),spread=.25,r=.0032,seed=7,still=None,life=(.5,1.3),burst=None):
    """sparks that fly out of a fire; still=(a,b): they hang in the air; burst=second: most of them start there"""
    T_=(lambda t:t) if not still else (lambda t:t if t<still[0] else still[0]+(t-still[0])*.05 if t<still[1] else still[0]+(still[1]-still[0])*.05+(t-still[1]))
    q=random.Random(seed); m=bpy.data.materials.get("ember") or pm("ember",(1,.4,.1),.5,Emission_Color=(1,.36,.06,1),Emission_Strength=30); d_=ball("em0",r,m,1); d_.hide_render=True
    for i in range(n):
        o=bpy.data.objects.new("emb",d_.data); C.objects.link(o); b=burst+abs(q.gauss(0,.12)) if burst is not None and q.random()<.8 else q.uniform(t0_,t1_); p=Vector(src(b)); v=Vector((q.gauss(0,spread),q.gauss(0,spread),q.uniform(*vz))); L=q.uniform(*life); k0=q.uniform(.5,1.5); a=q.uniform(0,6)
        def fn(f,t,o=o,b=b,p=p,v=v,L=L,k0=k0,a=a): u=T_(t)-T_(b); s=k0*max(0,1-u/L) if 0<=u<L and t>=b else 0; o.location=p+v*max(0,u)+Vector((.03*math.sin(u*9+a),.03*math.cos(u*8+a),-.9*max(0,u)**2)); o.scale=(s,s,s*1.6); o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
        each(fn)
def burnwood(l=.72,seed=4):
    """a piece of fire wood, origin where the hand holds it, the other end (+z) burns"""
    E_=empty("WOODB"); bk=bpy.data.materials.get("bark") or ph.tex(["bark_brown_02","bark_brown_01","bark_willow"],.8,tint=(.75,.68,.62),name="bark"); q=random.Random(seed)
    def part(z0,z1,m,r0,r1): L=smooth_line([Vector((.012*math.sin(z*9+seed),.010*math.cos(z*7),z)) for z in [z0+(z1-z0)*i/5 for i in range(6)]],5); v,f=tube(L,lambda s:(r0+(r1-r0)*s)*(1+.10*math.sin(s*17+seed)+.05*math.sin(s*43)),12); me=bpy.data.meshes.new("bw"); me.from_pydata(v,[],f); return obj("bw",me,m,E_)
    part(-.12,l*.62,bk,.020,.024); cm=pm("charw",(.012,.010,.009),.9); n=cm.node_tree; t=n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=34; t.inputs["Detail"].default_value=4; tc=n.nodes.new("ShaderNodeTexCoord"); r=n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.52; r.color_ramp.elements[0].color=(0,0,0,1); r.color_ramp.elements[1].position=.64; r.color_ramp.elements[1].color=(1,.20,.02,1); n.links.new(tc.outputs["Object"],t.inputs[0]); n.links.new(t.outputs[0],r.inputs[0]); b=n.nodes["Principled BSDF"]; n.links.new(r.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=9
    part(l*.60,l,cm,.0245,.015); return E_,b.inputs["Emission Strength"]
# ---------- Sushila: only from behind, hands, or dark (her face is the picture wife_1) ----------
def sari_mats():
    global SARI,BLOU,BANG
    SARI=ph.tex(["rough_linen","cotton_jersey","fabric_pattern_05"],.30,tint=(.60,.115,.075),name="sari"); BLOU=SARI; BANG=pm("bang",(.50,.02,.03),.15); [setattr(m,"use_fake_user",True) for m in(SARI,BLOU,BANG)]
def sushila(name="SUSH"):
    b,r=man(name,gender=0,age=.55,weight=.50,muscle=.42,height=.46,tone=(.20,.165,.130),rough=.62,once=True,skin="middleage_caucasian_female"); wrap(b,r,"blouse",{"spine_01","spine_02","spine_03","clavicle_l","clavicle_r","upperarm_l","upperarm_r"},.016,BLOU,folds=.004,zmin=1.0,zmax=1.50,extra=lambda c:abs(c.x)<.30,hidx=lambda c:c.z<1.22 and abs(c.x)<.12)
    bi=b.vertex_groups["body"].index if "body" in b.vertex_groups else None; kz=(b.data.shape_keys and [k.co.z for k in b.shape_key_add(name="tmp2_",from_mix=True).data]) or [v_.co.z for v_ in b.data.vertices]
    if b.data.shape_keys and "tmp2_" in b.data.shape_keys.key_blocks: b.shape_key_remove(b.data.shape_keys.key_blocks["tmp2_"])
    g=b.vertex_groups.new(name="hid_legs"); g.add([i for i,z_ in enumerate(kz) if .16<z_<.90 and abs(b.data.vertices[i].co.x)<.30],1,"REPLACE"); mk=b.modifiers.new("hid_legs","MASK"); mk.vertex_group="hid_legs"; mk.invert_vertex_group=True; return b,r
def sari(b,r,f,veil_=True,length=.95,open_=.80):
    """skirt with folds from the waist to the ankles, cloth over head and back; bangles"""
    S.frame_set(f); p=bonepos(r,"pelvis"); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); fw=Vector((fw.x,fw.y,0)).normalized(); sd=Vector((0,0,1)).cross(fw); gr=min(bonepos(r,"foot_l").z,bonepos(r,"foot_r").z)-.075; n=120; rows=22; V_=[]; zt=p.z+.13
    for j in range(rows+1):
        u=j/rows; z=zt+(gr+.03-zt)*u; a_=.172+.055*math.sin(math.pi*min(1,u*2.2))+.055*u; b_=.145+.075*math.sin(math.pi*min(1,u*2.0))+.075*u
        for i in range(n):
            w=2*math.pi*i/n; fr=max(0,math.cos(w))**3; d=.004+.020*u*(.5+.9*fr); fold=math.sin(w*(13+0)+2.0*noise.noise(Vector((math.cos(w)*2,math.sin(w)*2,u*.8))))*d+.016*u*noise.noise(Vector((math.cos(w)*1.5,math.sin(w)*1.5,u*1.5+3))); V_.append(Vector((p.x,p.y,z))+fw*(math.cos(w)*(b_+fold))+sd*(math.sin(w)*(a_+fold))+Vector((0,0,.010*noise.noise(Vector((w*2,u,5)))*u)))
    F_=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(rows) for i in range(n)]; me=bpy.data.meshes.new("skirt"); me.from_pydata([tuple(v_) for v_ in V_],[],F_); o=obj("skirt",me,SARI); so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.003; fixto(o,r,"pelvis"); R_=[o,bunhair(b,r,f,low=True)]
    if veil_: R_.append(veil(b,r,f,SARI,length=length,open_=open_))
    for s in "lr":
        a=bonepos(r,"hand_"+s); e=bonepos(r,"lowerarm_"+s); d=(a-e).normalized(); u1=d.cross(Vector((.1,.3,1))).normalized(); u2=d.cross(u1)
        for k in range(4): c=a-d*(.030+.011*k); v,fc=tube([c+(u1*math.cos(w)+u2*math.sin(w))*.033 for w in [i*2*math.pi/20 for i in range(21)]],lambda s_:.0034,6); me=bpy.data.meshes.new("bangle"); me.from_pydata([tuple(x) for x in v],[],fc); bo=obj("bangle",me,BANG if k%2 else br); fixto(bo,r,"lowerarm_"+s); R_.append(bo)
    return R_
def bark_(): return bpy.data.materials.get("bark") or ph.tex(["bark_brown_02","bark_brown_01","bark_willow"],.8,tint=(.75,.68,.62),name="bark")
def stove(x,y,rot=0):
    """clay stove: open in front, a pot on top"""
    E_=empty("STOVE",(x,y,0)); E_.rotation_euler=(0,0,math.radians(rot))
    for a in((-.36,-.20,-.24,.26),(.20,.36,-.24,.26),(-.36,.36,.16,.32)): slab("stv",MUD,a[0],a[1],a[2],a[3],-.05,.34,cell=.07,amp=.020,bev=.05,parent=E_,seed=int(a[0]*50))
    slab("stv",MUD,-.38,.38,-.26,.02,.31,.38,cell=.07,amp=.012,bev=.03,parent=E_,seed=77); am=pm("ash",(.16,.14,.13),.95); q=random.Random(4)
    for i in range(7): a=q.uniform(-.5,.5); L=[Vector((q.uniform(-.10,.10)+a*t*.3,.10-.42*t*q.uniform(.7,1),.06+.02*i*.4-.02*t)) for t in(0,.5,1)]; v,f=tube(smooth_line(L,4),lambda s:.016,8); me=bpy.data.meshes.new("stk"); me.from_pydata(v,[],f); obj("stk",me,bark_(),E_)
    lathe("ash",[(.001,.03),(.12,.025),(.19,.0)],am,(0,0,.0),n=24,dent=.3,parent=E_); return E_
def breakpot(x,y,z,th,m=None,seed=3,s=1.0,milk=True):
    """clay pot falls from height z (lets go so that it hits at second th) and breaks: pieces and milk"""
    o=pot(x,y,s,z); tf=math.sqrt(2*z/9.8)
    def fn(f,t): u=t-(th-tf); zz=z-.5*9.8*max(0,u)**2; k=0 if t>=th else 1; o.location=(x,y,max(0,zz)); o.rotation_euler=(.5*max(0,u),.3*max(0,u),0); o.scale=(s*k,)*3; [o.keyframe_insert(w,frame=f) for w in("location","rotation_euler","scale")]
    q=random.Random(seed); prof=[(.14,.05),(.185,.13),(.18,.21),(.12,.285),(.095,.33)]
    for i in range(18):
        a0=q.uniform(0,6.28); k=q.randint(0,3); da=q.uniform(.45,.9); (r0,z0),(r1,z1)=prof[k],prof[k+1]; V_=[]; g=5
        for jj in range(g+1):
            for ii in range(g+1): u=ii/g; w=jj/g; e=1-.16*(abs(u-.5)*2)**2*q.uniform(.6,1); rr=r0+(r1-r0)*w*e; zz=z0+(z1-z0)*w; a=a0+da*(u-.5)*(1-.35*abs(w-.5)); V_.append(Vector((rr*math.cos(a),rr*math.sin(a),zz))*s)
        c=sum(V_,Vector())/len(V_); me=bpy.data.meshes.new("shard"); me.from_pydata([tuple(v-c) for v in V_],[],[(jj*(g+1)+ii,jj*(g+1)+ii+1,(jj+1)*(g+1)+ii+1,(jj+1)*(g+1)+ii) for jj in range(g) for ii in range(g)]); p=obj("shard",me,m or claym); so=p.modifiers.new("so","SOLIDIFY"); so.thickness=.010; out_=Vector((c.x,c.y,0)).normalized(); v0=out_*q.uniform(.4,1.5)+Vector((0,0,q.uniform(.3,1.5))); w=[q.uniform(-9,9) for _ in range(3)]; z00=max(.02,c.z*.6); tl=(v0.z+math.sqrt(v0.z**2+19.6*z00))/9.8; fin=[q.uniform(-.3,.3)+(math.pi/2 if q.random()<.5 else 0),q.uniform(-.3,.3),q.uniform(0,6)]
        def fs(f,t,p=p,c=c,v0=v0,w=w,tl=tl,fin=fin,z00=z00): u=t-th; k=0 if u<0 else 1; uu=max(0,min(u,tl)); fr=min(1,uu/tl); p.location=Vector((x+c.x,y+c.y,0))+Vector((v0.x,v0.y,0))*uu+Vector((0,0,max(.022,z00+v0.z*uu-4.9*uu*uu))); p.rotation_euler=[fin[i_]+w[i_]*(tl-uu)*.8 for i_ in range(3)]; p.scale=(k,)*3; [p.keyframe_insert(w_,frame=f) for w_ in("location","rotation_euler","scale")]
        each(fs)
    each(fn)
    if milk:
        mm=pm("milk",(.90,.87,.80),.22,Subsurface_Weight=.15); su=lathe("milkp",[(.001,.012),(.5,.011),(.85,.008),(.97,.004),(1.0,-.004)],mm,(x,y,gz(x,y)+.004),n=70,dent=.55); each(lambda f,t:(setattr(su,"scale",(1e-4,)*3 if t<th else ((.12+.34*(1-math.exp(-(t-th)*3.2))),)*2+(1,)),su.keyframe_insert("scale",frame=f))); bm_=ball("md",.006,mm,2); bm_.hide_render=True; drops(150,lambda t:(x,y,.06),lambda q_:(q_.gauss(0,.85),q_.gauss(0,.85),q_.uniform(.4,2.4)),th,th+.05,.0,seed=5,me=bm_.data,r=(.35,1.5),spread=.05)
    return o
def flat(P,g=3,f=1,close=.9,sides="lr"):
    """flat hands with the fingers side by side (for folded hands, blessing, pointing)"""
    for s in sides:
        D=lambda n:(P.b[n].tail_local-P.b[n].head_local).normalized(); dm=D("middle_01_"+s); ax=P.__dict__["curlax_"+s]
        for fi in("index","middle","ring","pinky"):
            q_=D(f"{fi}_01_{s}").rotation_difference(dm); a=q_.axis; d=math.degrees(q_.angle)*close
            for j in(1,2,3): P.rot(f"{fi}_0{j}_{s}",f,*(((a,d),(ax,g*.8)) if j==1 else ((ax,g),)))
def recolor(R,part,m):
    """another material for the clothes of one copy of a person (part = first letters of the cloth name)"""
    for o in R.children_recursive:
        if o.type=="MESH" and o.name.startswith(part):
            for sl in o.material_slots: sl.link="OBJECT"; sl.material=m
