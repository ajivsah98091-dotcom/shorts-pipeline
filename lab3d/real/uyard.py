"""Shared set for the Ugna video: the poet's mud house with its courtyard. exec after ubase.py and cuts().
House front at y=0 (door x -.55..+.55, 1.98 high), dark room behind it (y>0), courtyard in front (y<0). People face -Y; Ugna in front of the door = face 180."""
MUD=ph.tex(["clay_plaster","mud_wall","rough_plaster_brick","plaster_brick","beige_wall_001","worn_plaster_wall","plaster"],2.2,tint=(.70,.72,.72),bump=.6,rough=.1,name="mudwall"); MUD.use_fake_user=True
FLO_=ph.tex(["clay_plaster","mud_wall","brown_mud_dry"],3.1,tint=(.74,.74,.72),bump=.5,rough=.18,name="yard"); FLO_.use_fake_user=True
WOOD=ph.tex(["old_planks_02","weathered_planks","weathered_brown_planks","brown_planks_03","planks"],1.3,tint=(.62,.50,.40),name="oldwood"); WOOD.use_fake_user=True
STRAW=ph.tex(["thatch_roof_angled","reed_roof_04","thatch"],2.4,tint=(1.0,.84,.60),name="thatch"); STRAW.use_fake_user=True
strawm=pm("strawm",(.42,.30,.15),.85); claym=ph.tex(["clay_floor_001","clay_plaster","brown_mud_dry","plaster"],.6,tint=(.62,.33,.20),name="claypot"); leafm=pm("leafm",(.10,.17,.045),.45); breadm=pm("bread",(.62,.43,.24),.75)
def at(o,f,loc=None,rot=None):
    if loc is not None: o.location=loc; o.keyframe_insert("location",frame=f)
    if rot is not None: o.rotation_euler=[math.radians(q) for q in rot]; o.keyframe_insert("rotation_euler",frame=f)
def empty(name,loc=(0,0,0),parent=None): e=bpy.data.objects.new(name,None); C.objects.link(e); e.location=loc; e.parent=parent; return e
def slab(name,m,x0,x1,y0,y1,z0,z1,cell=.10,amp=.022,bev=.05,parent=None,seed=0):
    """hand-made block: soft edges and an uneven face, like mud"""
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
    for v in bm.verts: v.co=Vector((x0+(x1-x0)*(v.co.x+.5),y0+(y1-y0)*(v.co.y+.5),z0+(z1-z0)*(v.co.z+.5)))
    if bev: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bev,.45*min(x1-x0,y1-y0,z1-z0)),segments=3,affect="EDGES")
    for ax,a,b in((0,x0,x1),(1,y0,y1),(2,z0,z1)):
        k=int((b-a)/cell)
        for i in range(1,k): p=[0,0,0]; p[ax]=a+(b-a)*i/k; n=[0,0,0]; n[ax]=1; bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p,plane_no=n)
    bm.normal_update()
    for v in bm.verts: v.co+=v.normal*amp*(noise.noise(v.co*1.3+Vector((seed,0,0)))+.45*noise.noise(v.co*4.1))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); return obj(name,me,m,parent)
def strands(name,m,L,r=.0035):
    V_=[];F_=[]
    for p in L: v,f=tube([Vector(q) for q in p],lambda s:r*(1-.5*s),4); k=len(V_); V_+=v; F_+=[tuple(k+x for x in g) for g in f]
    me=bpy.data.meshes.new(name); me.from_pydata(V_,[],F_); return obj(name,me,m)
def roof(x0,x1,y0,y1,z0,h,over=.55,seed=1,n=1500):
    """thatch: ridge along x, front eave with loose straw"""
    q=random.Random(seed); ym=(y0+y1)/2
    for s,ya in((-1,y0-over),(1,y1+over)):
        nx,ny=70,26; v=[];f=[]
        for j in range(ny+1):
            for i in range(nx+1): u=j/ny; x=x0-over+(x1-x0+2*over)*i/nx; y=ym+(ya-ym)*u; z=z0+h*(1-u)-.18*u+.05*math.sin(math.pi*u)+.035*noise.noise(Vector((x*1.7,y*2.2,seed))); v.append((x,y,z))
        f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; me=bpy.data.meshes.new("roof"); me.from_pydata(v,[],f); o=obj("roof",me,STRAW); so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.20; so.offset=0
    sl=Vector((0,(y0-over)-ym,-h-.18)).normalized(); L=[]
    for i in range(n):
        x=q.uniform(x0-over,x1+over); a=Vector((x,y0-over+.10,z0-.15+q.uniform(-.10,.10)))-sl*q.uniform(0,.3); d=(sl+Vector((q.gauss(0,.12),0,q.gauss(-.25,.16)))).normalized(); l=q.uniform(.22,.5); L.append((a,a+d*l*.5,a+d*l+Vector((0,0,-.05*l))))
    strands("eave",strawm,L)
def house(X0=-3.4,X1=3.4,H=2.35,D=3.8):
    slab("wl",MUD,X0,-.62,0,.30,-.1,H,seed=1); slab("wr",MUD,.62,X1,0,.30,-.1,H,seed=2); slab("wt",MUD,-.66,.66,0,.30,2.02,H,seed=3,bev=.02)
    slab("sl",MUD,X0,X0+.28,.2,D,-.1,H,cell=.3,seed=4); slab("sr",MUD,X1-.28,X1,.2,D,-.1,H,cell=.3,seed=5); slab("bk",MUD,X0,X1,D-.28,D,-.1,H,cell=.3,seed=6); slab("ce",WOOD,X0,X1,.05,D,H,H+.08,cell=.6,amp=.004,bev=.01); slab("fl",FLO_,X0,X1,.15,D,-.2,.03,cell=.25,amp=.012,bev=.02)
    slab("plinth",MUD,X0-.15,X1+.15,-.75,.05,-.2,.16,cell=.14,amp=.018,bev=.06,seed=8)       # low mud platform in front of the wall
    slab("step",MUD,-.62,.62,-1.08,-.70,-.2,.09,cell=.12,amp=.012,bev=.05,seed=9)
    for a in((-.68,-.55,-.03,.20,.10,2.05),(.55,.68,-.03,.20,.10,2.05),(-.74,.74,-.04,.21,1.98,2.12),(-.62,.62,-.02,.20,.10,.17)): slab("frame",WOOD,*a,cell=.3,amp=.006,bev=.012)
    roof(X0,X1,0,D,H+.12,1.25)
def door():
    """two plank leaves; turn .rotation_euler z: L negative opens inwards, R positive"""
    R_=[]
    for s in(-1,1):
        e=empty("leaf%d"%s,(s*.55,.10,.17)); R_.append(e); e.rotation_mode="XYZ"
        for i in range(3): a=-s*(.183*i+.006); b=-s*(.183*(i+1)-.004); slab("plank",WOOD,min(a,b),max(a,b),-.02,.02,0,1.80,cell=.4,amp=.003,bev=.006,parent=e,seed=i+s)
        for z in(.30,1.42): a,b=sorted((-s*.02,-s*.54)); slab("bar",WOOD,a,b,.018,.055,z,z+.11,cell=.4,amp=.003,bev=.008,parent=e)
    return R_
def pot(x,y,s=1,z=0):
    o=lathe("pot",[(.001,0),(.07,0),(.14,.05),(.185,.13),(.18,.21),(.12,.285),(.085,.31),(.09,.335),(.115,.35),(.105,.35),(.078,.33),(.075,.31),(.10,.28),(.10,.2),(.001,.19)],claym,(x,y,z),dent=.03); o.scale=(s,)*3; return o
def tulsi(x,y):
    """clay stand with a small tulsi bush"""
    slab("tb",MUD,x-.30,x+.30,y-.30,y+.30,-.1,.22,cell=.1,seed=11); slab("tb",MUD,x-.20,x+.20,y-.20,y+.20,.2,.74,cell=.1,seed=12); slab("tb",MUD,x-.27,x+.27,y-.27,y+.27,.72,.84,cell=.1,seed=13)
    q=random.Random(5); L=[]; V_=[];F_=[]
    for i in range(46):
        a=q.uniform(0,6.28); e=q.uniform(.15,1); l=q.uniform(.22,.50); p=Vector((x+q.gauss(0,.04),y+q.gauss(0,.04),.82)); d=Vector((math.cos(a)*(1-e*.7),math.sin(a)*(1-e*.7),e)).normalized(); tip=p+d*l; L.append((p,p+d*l*.5+Vector((0,0,.02)),tip))
        for k in range(15):
            c=p+d*l*(.3+.7*k/14); u=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(.2,.6))).normalized(); w=u.cross(d).normalized(); s=q.uniform(.013,.024); n=len(V_); V_+=[c,c+u*s+w*s*.55,c+u*s*2.1,c+u*s-w*s*.55]; F_.append((n,n+1,n+2,n+3))
    strands("tst",pm("tstem",(.12,.08,.035),.8),L,.003); me=bpy.data.meshes.new("tl"); me.from_pydata(V_,[],F_); obj("tl",me,leafm,smooth=False)
def gz(x,y): return .020*noise.noise(Vector((x*.8,y*.8,0)))+.008*noise.noise(Vector((x*4,y*4,3)))+.003*noise.noise(Vector((x*17,y*17,1)))   # height of the yard: put things down with it
def leafy(x,y,h=5,seed=1,n=9000,col=(.075,.13,.03),leaf=.09,z=0):
    """tree with leaves (mango, neem): trunk, branches, crown of leaf clusters"""
    q=random.Random(seed); V_=[];F_=[]; tips=[]
    def br_(p,d,l,r,dep):
        P=[p]
        for k in range(5): d=(d+Vector((q.gauss(0,.15),q.gauss(0,.15),q.gauss(.02,.08)))).normalized(); P.append(P[-1]+d*l/5)
        v,f=tube(smooth_line(P,3),lambda s_:r*(1-.4*s_),7); k=len(V_); V_.extend(v); F_.extend([tuple(k+i for i in g) for g in f])
        if dep<2: tips.extend(P[2:])
        if dep:
            for _ in range(4): a=q.randint(3,5); e=(d*.7+Vector((q.gauss(0,.8),q.gauss(0,.8),q.uniform(.0,.6)))).normalized(); br_(P[a],e,l*q.uniform(.55,.8),r*.55,dep-1)
    br_(Vector((0,0,-.1)),Vector((.05,0,1)),h*.36,h*.035,3); me=bpy.data.meshes.new("ltr"); me.from_pydata(V_,[],F_); o=obj("ltrunk",me,WOOD); o.location=(x,y,z)
    V_=[];F_=[]
    for i in range(n):
        c=q.choice(tips)+Vector((q.gauss(0,.055*h),q.gauss(0,.055*h),q.gauss(0,.045*h))); u=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(-.6,.5))).normalized(); w=u.cross(Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1)))).normalized(); s_=leaf*q.uniform(.7,1.3); k=len(V_); V_+=[c,c+u*s_*.5+w*s_*.22,c+u*s_*1.25,c+u*s_*.5-w*s_*.22]; F_.append((k,k+1,k+2,k+3))
    m=pm("lf%d"%seed,col,.5); b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Subsurface Weight"].default_value=0
    me=bpy.data.meshes.new("lf"); me.from_pydata(V_,[],F_); l=obj("leaves",me,m,smooth=False); l.location=(x,y,z); return o,l
def back():
    """nothing empty behind the house: walls to both sides, trees, a neighbour's hut"""
    slab("bw",MUD,-9,-3.3,.05,.32,-.1,1.55,cell=.16,amp=.05,seed=31); slab("bw",MUD,3.3,9,.05,.32,-.1,1.55,cell=.16,amp=.05,seed=32)
    slab("gnd",FLO_,-70,70,.35,70,-.3,-.04,cell=8,bev=0)
    slab("nh",MUD,-10.5,-6.6,3.2,6.5,-.1,2.1,cell=.3,amp=.05,seed=33); roof(-10.5,-6.6,3.2,6.5,2.2,1.2,seed=5,n=500); slab("nh",MUD,6.8,10.5,4,7,-.1,2.1,cell=.3,amp=.05,seed=34); roof(6.8,10.5,4,7,2.2,1.2,seed=6,n=500)
    for i,(x,y,h) in enumerate(((-5.0,7.5,6.5),(-12,10,8),(5.4,8.5,7),(12.5,11,8),(1,12,8),(-19,14,9),(20,15,9),(-15,3,6),(15,2.5,6))): leafy(x,y,h,seed=40+i,n=11000,leaf=.16)
def yard(R_=7.5):
    n=260; g=np.linspace(-1,1,n+1); v=[];f=[]
    for j in g:
        for i in g: x,y=i*R_*2,j*R_-R_+.4; v.append((x,y,gz(x,y)))
    f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]; me=bpy.data.meshes.new("yard"); me.from_pydata(v,[],f); obj("yard",me,FLO_)
    q=random.Random(3); strands("loose",strawm,[((x,y,.012),(x+math.cos(a)*l/2,y+math.sin(a)*l/2,.016),(x+math.cos(a)*l,y+math.sin(a)*l,.010)) for x,y,a,l in [(q.uniform(-4,4),q.uniform(-6,-.9),q.uniform(0,6.28),q.uniform(.04,.16)) for _ in range(420)]],.0014)
def walls(h=1.25):
    """low mud wall round the courtyard"""
    slab("yw",MUD,-6.3,-6.0,-7.5,.3,-.1,h,cell=.16,amp=.05,seed=21); slab("yw",MUD,6.0,6.3,-7.5,.3,-.1,h,cell=.16,amp=.05,seed=22); slab("yw",MUD,-6.3,-1.2,-7.7,-7.4,-.1,h,cell=.16,amp=.05,seed=23); slab("yw",MUD,1.2,6.3,-7.7,-7.4,-.1,h,cell=.16,amp=.05,seed=24)
def rotis(x,y,z=.012):
    """leaf plate with two rotis"""
    q=random.Random(2); n=40; r=.155; V_=[(x,y,z)]; 
    for k,rr in((1,.55),(2,1)): V_+=[(x+r*rr*(1+.05*math.sin(i*3.1))*math.cos(2*math.pi*i/n),y+r*rr*(1+.05*math.sin(i*3.1))*math.sin(2*math.pi*i/n),z+(.004 if k==1 else .022+.006*math.sin(i*1.7))) for i in range(n)]
    F_=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)]; me=bpy.data.meshes.new("lp"); me.from_pydata(V_,[],F_); o=obj("leafplate",me,leafm); so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.0015
    n_=breadm.node_tree; t=n_.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=38; t.inputs["Detail"].default_value=3; tc=n_.nodes.new("ShaderNodeTexCoord"); r_=n_.nodes.new("ShaderNodeValToRGB"); r_.color_ramp.elements[0].position=.36; r_.color_ramp.elements[0].color=(.17,.075,.028,1); r_.color_ramp.elements[1].position=.52; r_.color_ramp.elements[1].color=(.66,.47,.27,1); n_.links.new(tc.outputs["Object"],t.inputs[0]); n_.links.new(t.outputs[0],r_.inputs[0]); n_.links.new(r_.outputs[0],n_.nodes["Principled BSDF"].inputs["Base Color"])
    for i,(dx,dy,dz) in enumerate(((0,0,.016),(.022,-.014,.026))):
        m_=36; V_=[]; 
        for k in range(9): rr=.108*k/8; V_+=[(rr*(1+.03*math.sin(a*3+i))*math.cos(a),rr*(1+.03*math.sin(a*2+i))*math.sin(a),.006*noise.noise(Vector((rr*22*math.cos(a),rr*22*math.sin(a),i*5)))+.004*(1-k/8)) for a in [2*math.pi*j/m_ for j in range(m_)]]
        F_=[(k*m_+j,(k+1)*m_+j,(k+1)*m_+(j+1)%m_,k*m_+(j+1)%m_) for k in range(8) for j in range(m_)]; me=bpy.data.meshes.new("roti"); me.from_pydata(V_,[],F_); o=obj("roti",me,breadm); o.location=(x+dx,y+dy,z+dz); so=o.modifiers.new("s","SOLIDIFY"); so.thickness=.006
def ugna(name="UGNA"):
    b,r=man(name,age=.5,weight=.42,muscle=.78,height=.6,tone=(.100,.093,.079),rough=.62,once=True); dh=wrap(b,r,"dhoti",{"pelvis","thigh_l","thigh_r","spine_01","calf_l","calf_r"},.034,cot,folds=.010,zmin=.27,zmax=1.18,low=.17); return b,r
def jata_down(b,r,f=1,n=260,front=.0,length=.50,seed=70):
    """matted wet hair hanging down his back and shoulders, fixed to the head (pose at picture f). front 0..1 = part of the locks in front of the face"""
    S.frame_set(f); h0=bonepos(r,"head"); h1=bonepos(r,"head",True); ax_=(h1-h0).normalized(); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); bk=-(fw-ax_*fw.dot(ax_)).normalized(); sd=ax_.cross(bk); c=h0+(h1-h0)*.60+bk*.012; q=random.Random(seed); V_=[];F_=[]
    for i in range(n):
        fr=q.random()<front; a=q.uniform(-1.72,1.72)*(1 if not fr else .8)+(math.pi if fr else 0); el=q.uniform(.05,1.1) if not fr else q.uniform(.45,1.0); d=(ax_*el+(bk*math.cos(a)+sd*math.sin(a))*math.sqrt(max(0,1-min(1,el*el)))).normalized(); hz=(bk*math.cos(a)+sd*math.sin(a)); L_=length*q.uniform(.45,1.12)*(1 if not fr else .72); jx,jy=q.uniform(0,6.28),q.uniform(0,6.28); am=q.uniform(.010,.030); wr=q.uniform(-.020,.022)
        P=[c+d*.100]+[c+d.lerp(hz,u).normalized()*(.108+.006*u) for u in((.35,.7) if el>.35 else (.5,))]; w=.118 if not fr else .125; P.append(c+hz*w+ax_*(.01)); 
        for k in range(1,7): u=k/6; P.append(c+hz*(w+wr+.018*u-.02*u*u)+sd*(.05*math.sin(a)*u)+Vector((am*(.3+u)*math.sin(k*1.4+jx),am*(.3+u)*math.cos(k*1.1+jy),-L_*u)))
        r0=q.uniform(.0028,.0068); v,fc=tube(smooth_line(P,5),lambda s,r0=r0,i=i:r0*(1+.22*math.sin(s*60+i)+.12*math.sin(s*150+i*3))*(1 if s<.7 else max(.12,1-(s-.7)*2.9)),6); k=len(V_); V_+=v; F_+=[tuple(k+x for x in g) for g in fc]
    me=bpy.data.meshes.new("jata"); me.from_pydata(V_,[],F_); o=obj("jata",me,hairm); sc=bpy.data.meshes.new("sc"); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=.103); bm.to_mesh(sc); bm.free(); s_=obj("scalp",sc,pm("scalpm",(.006,.004,.003),.95,Specular_IOR_Level=.05)); s_.location=c+ax_*.012
    bpy.context.view_layer.update(); W=(r.matrix_world@r.pose.bones["head"].matrix)
    for x in(o,s_): M=x.matrix_world.copy(); k_=x.constraints.new("CHILD_OF"); k_.target=r; k_.subtarget="head"; k_.inverse_matrix=W.inverted()
    print("JATA",tuple(round(z,2) for z in c)); return o

def palm(x,y,h=8,seed=1,z=0):
    """toddy palm: tall trunk, round crown of fans"""
    q=random.Random(seed); L=smooth_line([Vector((.25*math.sin(i*.5+seed)*i/6,.1*i/6,h*i/6)) for i in range(7)],4); v,f=tube(L,lambda s:.16*(1-.35*s)*(1+.06*math.sin(s*160)),9); me=bpy.data.meshes.new("pt"); me.from_pydata(v,[],f); o=obj("palmtrunk",me,WOOD); o.location=(x,y,z); T=L[-1]; V_=[];F_=[]
    for i in range(34):
        a=q.uniform(0,6.28); e=q.uniform(-.7,1.2); d=Vector((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))); c=T+d*.75; up=d.cross(Vector((0,0,1))).normalized(); w=up.cross(d)
        for k in range(17): b=(k-8)/8*1.25; u=(d*math.cos(b)+up*math.sin(b)).normalized(); t=u.cross(w).normalized(); l=.80*(1-.22*abs(b)); n=len(V_); V_+=[c,c+u*l*.6+t*.035,c+u*l+Vector((0,0,-.10)),c+u*l*.6-t*.035]; F_.append((n,n+1,n+2,n+3))
    me=bpy.data.meshes.new("pf"); me.from_pydata(V_,[],F_); l=obj("fans",me,pm("fan",(.07,.10,.03),.55),smooth=False); l.location=(x,y,z); return o
def hut(x,y,w=4,d=3,h=1.9,seed=1,rh=1.3,z=0):
    slab("hut",MUD,x-w/2,x+w/2,y-d/2,y+d/2,z-.3,z+h,cell=.35,amp=.05,seed=seed); roof(x-w/2,x+w/2,y-d/2,y+d/2,z+h+.05,rh,seed=seed,n=500)
    for sy in(-1,1): slab("hdoor",pm("dark",(.012,.009,.007),.9),x-.42+.3*(seed%3-1),x+.42+.3*(seed%3-1),y+sy*(d/2+.035)-.03,y+sy*(d/2+.035)+.03,0,1.62,cell=2,amp=0,bev=.01)
def front():
    """the village in front of the courtyard (seen when the camera looks towards -Y)"""
    slab("gnd",FLO_,-80,80,-120,-7,-.4,-.035,cell=8,bev=0)
    for a in((-7.5,-13,5,3.4,1.9,3),(6.8,-15,4.4,3.4,2.0,4),(-1.8,-23,5,3.6,2.0,5),(-16,-22,5,3.6,2,6),(14,-26,5,3.6,2,7),(5,-33,5,4,2,8)): hut(*a[:5],seed=a[5])
    for i,(x,y,h) in enumerate(((-11,-17,8),(3.0,-20,7),(11,-20,9),(-5,-30,10),(17,-34,11),(-20,-32,11),(-27,-24,9),(26,-27,9),(1,-42,12))): leafy(x,y,h,seed=60+i,n=13000,leaf=.17)
    for i,(x,y,h) in enumerate(((-3.4,-27,8),(9.5,-31,9),(-13,-28,9),(20,-30,9))): palm(x,y,h,seed=i+1)
shawlm=pm("shawl",(.74,.63,.45),.92,Specular_IOR_Level=.15); shawlm.use_fake_user=True
_n=shawlm.node_tree; _t=_n.nodes.new("ShaderNodeTexCoord"); _w=_n.nodes.new("ShaderNodeTexNoise"); _w.inputs["Scale"].default_value=260; _bp=_n.nodes.new("ShaderNodeBump"); _bp.inputs["Distance"].default_value=.0010; _n.links.new(_t.outputs["Object"],_w.inputs[0]); _n.links.new(_w.outputs[0],_bp.inputs["Height"]); _n.links.new(_bp.outputs[0],_n.nodes["Principled BSDF"].inputs["Normal"])
def bunhair(b,r,f=1,seed=5,low=False):
    """hair combed back into a small knot, fixed to the head"""
    S.frame_set(f); h0=bonepos(r,"head"); h1=bonepos(r,"head",True); ax_=(h1-h0).normalized(); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); bk=-(fw-ax_*fw.dot(ax_)).normalized(); sd=ax_.cross(bk); c=h0+(h1-h0)*.60+bk*.012; q=random.Random(seed); V_=[];F_=[]; kn=(ax_*.78+bk*.62).normalized() if not low else (bk-ax_*.10).normalized()
    def add(P,r0,k=4):
        v,fc=tube(smooth_line(P,k),lambda s:r0*(1-.3*s),5); n=len(V_); V_.extend(v); F_.extend([tuple(n+x for x in g) for g in fc])
    for i in range(640):
        a=q.uniform(-math.pi,math.pi); lb=min(.40,max(-.84,-.84+(abs(a)-1.1)*1.0)); el=q.uniform(lb,.62); d=(ax_*el+(bk*math.cos(a)+sd*math.sin(a))*math.sqrt(1-el*el)).normalized(); R=q.uniform(.099,.106); add([c+(d.lerp(kn,u)).normalized()*(R+.004*u) for u in(0,.25,.5,.75,1)],q.uniform(.0022,.0040))
    K=c+kn*.128
    for i in range(110): e1=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(0,1))).normalized(); e2=e1.cross(kn).normalized(); r_=q.uniform(.018,.034); add([K+(e1*math.cos(w)+e2*math.sin(w))*r_ for w in(0,1,2,3,4,5)],.0030,3)
    me=bpy.data.meshes.new("bun"); me.from_pydata(V_,[],F_); o=obj("bun",me,hairm); bpy.context.view_layer.update(); W=(r.matrix_world@r.pose.bones["head"].matrix); k_=o.constraints.new("CHILD_OF"); k_.target=r; k_.subtarget="head"; k_.inverse_matrix=W.inverted(); return o
def poet(name="POET"):
    """Vidyapati in 3D: only from behind, in the shade or far away (his face is the picture poet_1). White dhoti, cream shawl over the left shoulder"""
    b,r=man(name,age=.62,weight=.56,muscle=.5,height=.5,tone=(.20,.175,.140),rough=.62,once=True)
    wrap(b,r,"pdhoti",{"pelvis","thigh_l","thigh_r","spine_01","calf_l","calf_r"},.036,shawlm,folds=.009,zmin=.13,zmax=1.14,low=.17)
    wrap(b,r,"pshawl",{"spine_01","spine_02","spine_03","clavicle_l","clavicle_r"},.026,shawlm,folds=.007,zmin=.98,zmax=1.60,extra=lambda c:c.z<1.33+1.55*(c.x+.10),cut=(Vector((0,0,1.385)),Vector((-1.55,0,1)).normalized()),hidx=lambda c:c.z<1.27 and c.z<1.10+1.55*(c.x+.10)); return b,r
def fixto(o,r,bone):
    """o keeps its place on a bone from the present picture on"""
    bpy.context.view_layer.update(); W=(r.matrix_world@r.pose.bones[bone].matrix); k_=o.constraints.new("CHILD_OF"); k_.target=r; k_.subtarget=bone; k_.inverse_matrix=W.inverted()

def dhotiback(b,r,f=1,m=None,front=False,long=0):
    """makes the wrapped cloth a dhoti seen from behind: rolled waist and the pleated end tucked in at the back"""
    m=m or cot; S.frame_set(f); p=bonepos(r,"pelvis"); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); bk=Vector((-fw.x,-fw.y,0)).normalized()*(-1 if front else 1); sd=Vector((0,0,1)).cross(bk); R_=[]
    for dz,o_,w in((.118,.140,.055),(.05,.172,.062),(-.09,.205,.075),(-.20,.200,.088),(-.34,.180,.10),(-.50-long,.165,.115+.2*long)): c=p+bk*o_+Vector((0,0,dz)); R_.append((tuple(c-sd*w),tuple(c+sd*w)))
    a=pleats("bpleat",R_,m,k=6,depth=.011)
    L=smooth_line([p+sd*(.172*math.cos(q))+bk*(.012+.135*math.sin(q))+Vector((0,0,.122+.008*math.sin(q*3+1))) for q in [i*2*math.pi/16 for i in range(17)]],4); v_,f_=tube(L,lambda s_:.016+.004*math.sin(s_*31)+.003*math.sin(s_*77),10); me=bpy.data.meshes.new("roll"); me.from_pydata(v_,[],f_); o=obj("roll",me,m)
    fixto(a,r,"pelvis"); fixto(o,r,"pelvis"); return a,o
def stream(name,x,y,r,z0,z1,seed=0,amp=.014,k=1.0):
    """running water from (x,y,z0) down to z1"""
    n=60; L=[Vector((x+.004*math.sin(i*.21+seed),y+.004*math.cos(i*.17+seed),z0+(z1-z0)*i/n)) for i in range(n+1)]; v,f=tube(L,lambda s:r*(1.5-.75*s**.5),14); me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=obj(name,me,wat); su=o.modifiers.new("s","SUBSURF"); su.levels=1; su.render_levels=1; t=bpy.data.textures.new(name,"CLOUDS"); t.noise_scale=.028; e=bpy.data.objects.new(name+"E",None); C.objects.link(e); e.scale=(1,1,2.6)
    for f_ in(1,N): e.location=(seed,0,-2.3*k*(f_-1)/FPS); e.keyframe_insert("location",frame=f_)
    d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.texture_coords="OBJECT"; d.texture_coords_object=e; d.strength=amp; d.mid_level=.5; return o
def blob(name,parts,m,vox=.018,sm=10):
    """one smooth body out of tapered bones: parts = [((x,y,z),r,(x,y,z),r2[,flat]), ...]"""
    bm=bmesh.new()
    for p in parts:
        a,ra,b,rb=Vector(p[0]),p[1],Vector(p[2]),p[3]; k=max(2,int((b-a).length/(min(ra,rb)*.35))+1)
        for i in range(k): u=i/(k-1); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=ra+(rb-ra)*u,matrix=Matrix.Translation(a.lerp(b,u))@Matrix.Diagonal((p[4] if len(p)>4 else 1,1,1,1)))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=obj(name,me,m); r=o.modifiers.new("r","REMESH"); r.mode="VOXEL"; r.voxel_size=vox; r.use_smooth_shade=True; s=o.modifiers.new("s","SMOOTH"); s.factor=.6; s.iterations=sm; return o
def cow(x,y,rot=0,eat=None):
    """white-grey zebu cow, 1.3 m high, looks towards -Y in its own space; head turns down to eat (eat = list of (second, 0..1))"""
    hide=pm("hide",(.52,.47,.40),.75,Specular_IOR_Level=.2); n=hide.node_tree; tc=n.nodes.new("ShaderNodeTexCoord"); no=n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=3.0; no.inputs["Detail"].default_value=5; r=n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color=(.10,.075,.055,1); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].color=(.20,.165,.13,1); r.color_ramp.elements[1].position=.62; n.links.new(tc.outputs["Object"],no.inputs[0]); n.links.new(no.outputs[0],r.inputs[0]); n.links.new(r.outputs[0],n.nodes["Principled BSDF"].inputs["Base Color"]); fu=n.nodes.new("ShaderNodeTexNoise"); fu.inputs["Scale"].default_value=140; bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Distance"].default_value=.004; bp.inputs["Strength"].default_value=.5; n.links.new(tc.outputs["Object"],fu.inputs[0]); n.links.new(fu.outputs[0],bp.inputs["Height"]); n.links.new(bp.outputs[0],n.nodes["Principled BSDF"].inputs["Normal"])
    dark=pm("muz",(.13,.095,.075),.6); hornm=pm("horn",(.09,.07,.055),.4); E_=empty("COW",(x,y,0)); E_.rotation_euler=(0,0,math.radians(rot)); B_=[((0,-.50,.98),.23,(0,.55,1.00),.26,.86),((0,-.45,.88),.24,(0,.45,.86),.28,.86),((0,-.42,1.20),.13,(0,-.32,1.24),.09,.7),((0,.55,1.02),.24,(0,.78,1.02),.17,.8),((0,-.62,.98),.19,(0,-.82,1.06),.14,.62),((0,-.60,.78),.10,(0,-.78,.80),.05,.3)]
    for s in(-1,1): B_+=[((s*.13,-.46,.85),.13,(s*.14,-.47,.48),.062),((s*.14,-.47,.48),.060,(s*.14,-.46,.12),.040),((s*.14,-.47,.10),.050,(s*.14,-.50,.04),.058),((s*.14,.66,.90),.18,(s*.15,.60,.55),.080),((s*.15,.60,.55),.068,(s*.15,.70,.42),.056),((s*.15,.70,.42),.052,(s*.15,.68,.12),.040),((s*.15,.68,.10),.048,(s*.15,.65,.04),.058)]
    o=blob("cowbody",B_,hide,.022); o.parent=E_
    H=empty("COWHEAD",(0,-.74,1.06),E_); h=blob("cowhead",[((0,0,0),.14,(0,-.20,.02),.105,.62),((0,-.20,.04),.115,(0,-.34,-.02),.105,.85),((0,-.34,-.03),.10,(0,-.56,-.16),.066,.88),((0,-.36,-.10),.07,(0,-.54,-.19),.05,.8)],hide,.012); h.parent=H
    z=blob("muzzle",[((0,-.57,-.165),.068,(0,-.60,-.185),.060,1.05)],dark,.008); z.parent=H
    for s in(-1,1):
        v,f=tube(smooth_line([(s*.07,-.24,.10),(s*.12,-.23,.18),(s*.14,-.26,.27),(s*.12,-.31,.33)],5),lambda q:.024*(1-.8*q),10); me=bpy.data.meshes.new("horn"); me.from_pydata(v,[],f); obj("horn",me,hornm,H)
        e=blob("ear",[((s*.10,-.22,.05),.022,(s*.24,-.20,.02),.040),((s*.24,-.20,.02),.040,(s*.32,-.19,-.02),.012)],hide,.008,6); e.parent=H; y_=blob("eye",[((s*.077,-.355,.035),.017,(s*.078,-.365,.033),.016)],pm("ceye",(.004,.003,.003),.06),.005,2); y_.parent=H
    v,f=tube(smooth_line([(0,.93,1.02),(0,1.00,.85),(.01,.99,.60),(.02,.98,.42)],5),lambda q:.022*(1-.6*q),8); me=bpy.data.meshes.new("tail"); me.from_pydata(v,[],f); tl=obj("tail",me,hide,E_); t2=blob("tuft",[((.02,.98,.44),.022,(.02,.98,.26),.038)],hairm,.01); t2.parent=E_
    for f_ in range(1,N+1): t=(f_-1)/FPS; d=tr(t,*eat) if eat else 0; H.rotation_euler=(math.radians(58*d+2*math.sin(t*7)*d+2),0,math.radians(3*math.sin(t*1.3))); H.keyframe_insert("rotation_euler",frame=f_)
    return E_
def bundle(n=26,l=1.15,r=.13,seed=2):
    """bundle of fire wood along x, tied with two ropes, origin in its middle"""
    q=random.Random(seed); bk=bpy.data.materials.get("bark") or ph.tex(["bark_brown_02","bark_brown_01","bark_willow"],.8,tint=(.75,.68,.62),name="bark"); E_=empty("BUNDLE")
    for i in range(n):
        a=i*2.399; d=r*math.sqrt((i+.5)/n); y,z=d*math.cos(a),d*math.sin(a); L=smooth_line([Vector((-l/2*q.uniform(.85,1.08)+l*k/4*q.uniform(.98,1.02),y+q.gauss(0,.006),z+q.gauss(0,.006))) for k in range(5)],3); rr=q.uniform(.012,.024); v,f=tube(L,lambda s,rr=rr,i=i:rr*(1+.15*math.sin(s*23+i)),7); me=bpy.data.meshes.new("stick"); me.from_pydata(v,[],f); obj("stick",me,bk,E_)
    for x in(-.28,.30): v,f=tube([Vector((x,(r+.018)*math.cos(w),(r+.018)*math.sin(w))) for w in [k*2*math.pi/24 for k in range(25)]],lambda s:.009,7); me=bpy.data.meshes.new("rope"); me.from_pydata(v,[],f); obj("rope",me,strawm,E_)
    return E_

def drape(b,r,f=1):
    """the shawl hangs over the left shoulder, long end in front and at the back"""
    S.frame_set(f); a=bonepos(r,"upperarm_l"); c=bonepos(r,"spine_03"); fw=(r.matrix_world.to_3x3()@Vector((0,-1,0))).normalized(); fw=Vector((fw.x,fw.y,0)).normalized(); sd=Vector((0,0,1)).cross(fw).normalized(); sd=sd if sd.dot(a-c)>0 else -sd; top=a-sd*.055; O=[]
    for sg,L_ in((1,((.0,.075,.055),(.095,.050,.058),(.165,-.05,.064),(.185,-.20,.070),(.180,-.36,.080),(.175,-.50,.090))),(-1,((.0,.075,.055),(.085,.045,.058),(.135,-.06,.066),(.150,-.20,.075),(.140,-.34,.085)))):
        R_=[(tuple(top+fw*sg*y+Vector((0,0,z))-sd*w*1.05),tuple(top+fw*sg*y+Vector((0,0,z))+sd*w*.75)) for y,z,w in L_]; o=pleats("bpleatd",R_,shawlm,k=5,depth=.009,seed=4+sg); fixto(o,r,"spine_03"); O.append(o)
    return O
def diya(x,y,z=0,e=9,s=1.0,flame=True):
    """clay lamp with a living flame and its light"""
    b=lathe("diya",[(.001,0),(.030,0),(.034,.006),(.050,.018),(.056,.028),(.052,.029),(.044,.019),(.001,.012)],claym,(x,y,z),dent=.05); b.scale=(s,)*3
    if not flame: return b,None,None
    fm=pm("flame",(1,.45,.10),1,Emission_Color=(1,.42,.10,1),Emission_Strength=26); fl=lathe("flame",[(.0005,-.004),(.006,.002),(.0085,.012),(.007,.024),(.0035,.038),(.0004,.052)],fm,(x+.040*s,y,z+.034*s),n=20); fl.visible_shadow=False
    l=bpy.data.lights.new("lamp","POINT"); l.energy=e; l.color=(1,.52,.20); l.shadow_soft_size=.03; o=bpy.data.objects.new("lamp",l); C.objects.link(o); o.location=(x+.040*s,y,z+.09*s)
    for f in range(1,N+1): t=f/FPS; k=1+.10*math.sin(t*11.3+x)+.07*math.sin(t*23.1)+.05*math.sin(t*5.2); l.energy=e*k; l.keyframe_insert("energy",frame=f); fl.scale=(s*(1.05-.1*k),s*(1.05-.1*k),s*k*1.05); fl.rotation_euler=(.10*math.sin(t*6.1),.12*math.sin(t*8.3+1),0); fl.keyframe_insert("scale",frame=f); fl.keyframe_insert("rotation_euler",frame=f)
    return b,fl,o
