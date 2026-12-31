"""Shared set: the dry plain at noon with the one bare tree (exec after ubase.py, cuts() and uyard.py). Tree trunk at TX,TY."""
TX,TY=0.0,6.0
def stones(n=90,seed=0,x=4,y0=-4,y1=8,keep=lambda a,b:True):
    for i in range(n):
        r=random.Random(i+seed*1000); a=r.uniform(-x,x); b=r.uniform(y0,y1)
        if not keep(a,b): continue
        me=bpy.data.meshes.new("st"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=r.uniform(.008,.045))
        for v in bm.verts: v.co*=1+.5*noise.noise(v.co*40+Vector((i,0,0))); v.co.z*=.6
        bm.to_mesh(me); bm.free(); o=obj("st",me,bpy.data.materials["farM"]); o.location=(a,b,.004)
def plain(size=7.0,cx=0,cy=0,az=62,el=60,e=8.5,n=560):
    g1,_=ground("near",size,cx,cy,n=n); g2,_=ground("far",460,0,120,n=60,amp=.0,scale=2.4); g2.location.z=-.035
    hills(260,14,(.42,.34,.28),2); hills(170,7,(.48,.36,.26),7); sunny(az,el,e=e,col=(1,.92,.78),sky=.95); haze((22,45,90),(.04,.09,.20),col=(1,.88,.70),e=1.05)
    for o in S.objects:
        if o.name.startswith("Plane"): o.scale=(900,300,1)
def bigtree(x=TX,y=TY,s=2.1,seed=3): return baretree(x,y,s,seed)
def thorn(x,y,h=1.2,seed=1,n=520):
    """dry thorn bush"""
    q=random.Random(seed); L=[]
    for i in range(70):
        a=q.uniform(0,6.28); e=q.uniform(.25,1.2); d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); p=Vector((q.gauss(0,.10),q.gauss(0,.10),0)); l=h*q.uniform(.6,1.15); P=[p]
        for k in range(4): d=(d+Vector((q.gauss(0,.22),q.gauss(0,.22),q.gauss(-.02,.14)))).normalized(); P.append(P[-1]+d*l/4)
        L.append(P)
        for _ in range(int(n/70)): k=q.randint(1,3); b=P[k].lerp(P[k+1],q.random()); u=(d+Vector((q.gauss(0,.9),q.gauss(0,.9),q.gauss(.1,.6)))).normalized(); m_=q.uniform(.10,.30)*h; L.append([b,b+u*m_*.5+Vector((0,0,.01)),b+u*m_])
    o=strands("thorn",pm("thornm",(.16,.105,.062),.9),L,.0055*h); o.location=(x,y,0); V_=[];F_=[]
    for i in range(2600): P=q.choice(L); a=P[-1].lerp(P[-2],q.random()); u=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); w=u.cross(Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1)))).normalized(); s=q.uniform(.012,.026)*h; k=len(V_); V_+=[a,a+u*s*.5+w*s*.3,a+u*s*1.2,a+u*s*.5-w*s*.3]; F_.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new("tlf"); me.from_pydata(V_,[],F_); l=obj("thornleaf",me,pm("tleaf",(.19,.17,.065),.7),smooth=False); l.parent=o; return o
def fullota(name="LOTAF",em=0):
    """the lota full to the brim: (lota, water material of the depth; key its Emission Strength for the Ganga glow)"""
    l=lota(name,br); me=bpy.data.meshes.new("surf"); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=70,y_segments=70,size=.080); [bm.verts.remove(q_) for q_ in [q_ for q_ in bm.verts if q_.co.length>.0785]]; bm.to_mesh(me); bm.free(); sf=obj("surf",me,wat); wv=sf.modifiers.new("w","WAVE"); wv.height=.0045; wv.width=.016; wv.narrowness=80; wv.speed=.010; wv.time_offset=-200; sf.parent=l; sf.location=(0,0,.2035)
    m=pm("deep_"+name,(.10,.16,.17),.08,Emission_Color=(.45,.78,1,1),Emission_Strength=em); fl=lathe("depth",[(.001,.150),(.040,.160),(.0515,.176),(.0545,.188),(.069,.1995),(.0755,.2030),(.001,.2030)],m,(0,0,0),n=48); fl.parent=l; return l,m
def glow(m,keys):
    s=m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for f in range(1,N+1): s.default_value=tr((f-1)/FPS,*keys); s.keyframe_insert("default_value",frame=f)
