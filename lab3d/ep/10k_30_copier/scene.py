"""Story 29, the whole video as one 3D scene: 54.2 s, 24 fps, 9:16, 20 shots, one camera per shot (switched by markers).
1 unit = 10 cm (macro set: 1 unit = 1 mm). build(D) makes everything; D = folder with the pictures, room.exr and assets.blend (Poly Haven, CC0; only Blender 5.x can open it).
Sets stand far apart: A copy room, B macro paper, V vault, C lab 2002, R table with notes."""
import bpy, math, os, random
from mathutils import Vector, Matrix
N=1301
OFF=dict(A=(0,0,0),B=(300,0,0),V=(600,0,0),C=(900,0,0),R=(1200,0,0))
# shot: name, first frame, set(s) shown
SHOTS=[("hook",1,"A"),("list",62,"A"),("cat",97,"A"),("stop",145,"A"),("sniff",200,"A"),("face",267,"A"),("inside",301,"A"),("ruler",325,"B B1"),("where",410,"A"),("turn",446,"A"),("zeros",491,"A"),
       ("five",581,"B B2"),("vault",617,"V"),("lab",677,"C"),("old",749,"C"),("row",812,"R"),("fade",966,"R"),("page",1036,"A"),("refuse",1127,"A"),("wide",1194,"A"),("afraid",1237,"A")]
def build(D):
    bpy.ops.wm.read_homefile(use_empty=True); S=bpy.context.scene; random.seed(3)
    S.frame_start,S.frame_end=1,N; R=S.render; R.fps=24; R.engine="CYCLES"; R.resolution_x,R.resolution_y=1080,1920; R.resolution_percentage=100
    c=S.cycles; c.samples=40; c.use_denoising=True; c.max_bounces=5; c.transparent_max_bounces=9; c.sample_clamp_indirect=6; c.caustics_reflective=c.caustics_refractive=False
    R.use_motion_blur=True; R.motion_blur_shutter=.45; R.use_persistent_data=True; S.view_settings.view_transform="AgX"; S.view_settings.exposure=.7
    try: S.view_settings.look="AgX - Punchy"
    except TypeError: pass
    col=S.collection; TAG={}; SHOW={}; cur=["A"]; org=[Vector((0,0,0))]
    J=lambda n: os.path.join(D,n)
    def reg(o,show=None):
        col.objects.link(o); TAG[o]=cur[0]
        if show: SHOW[o]=show
        return o
    def use(tag): cur[0]=tag; org[0]=Vector(OFF[tag[0]])
    # ================= materials
    def mat(name,rgb,rough=.5,metal=0,bump=0,bscale=300,wear=0,dirt=0):
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]; A=t.nodes.new; K=t.links.new
        b.inputs["Base Color"].default_value=(*rgb,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
        if not(bump or wear or dirt): return m
        co=A("ShaderNodeTexCoord").outputs["Object"]
        def noise(sc,det,ro=.5,vec=None):
            n=A("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=sc; n.inputs["Detail"].default_value=det; n.inputs["Roughness"].default_value=ro; K(vec or co,n.inputs["Vector"]); return n.outputs[0]
        def rng(v,a,b_,c_,d):
            r=A("ShaderNodeMapRange"); K(v,r.inputs[0])
            for i,q in enumerate((a,b_,c_,d)): r.inputs[i+1].default_value=q
            return r.outputs[0]
        def ma(op,a,b_):
            n=A("ShaderNodeMath"); n.operation=op
            for i,q in enumerate((a,b_)):
                if isinstance(q,(int,float)): n.inputs[i].default_value=q
                else: K(q,n.inputs[i])
            return n.outputs[0]
        # fine grain, a soft unevenness like moulded plastic, thin scratches in two directions
        h=ma("MULTIPLY",noise(bscale,3),bump)
        h=ma("ADD",h,ma("MULTIPLY",noise(1.3,3),.9*max(wear,.3)))
        scr=None
        for ang in(.35,1.9):
            mp=A("ShaderNodeMapping"); mp.inputs["Rotation"].default_value=(ang*.6,ang*.3,ang); mp.inputs["Scale"].default_value=(1.1,46,46); K(co,mp.inputs[0]); q=rng(noise(1,2,.6,mp.outputs[0]),.70,.76,0,1); scr=q if scr is None else ma("MAXIMUM",scr,q)
        scr=ma("MULTIPLY",scr,rng(noise(.9,4),.5,.62,0,1)); h=ma("SUBTRACT",h,ma("MULTIPLY",scr,.9*wear))
        bp=A("ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=.006; K(h,bp.inputs["Height"]); K(bp.outputs[0],b.inputs["Normal"])
        smear=noise(2.1,5,.62); K(ma("ADD",rng(smear,.35,.7,max(.05,rough-(.05 if metal else .16)),min(1,rough+(.05 if metal else .16))),ma("MULTIPLY",scr,.18*wear)),b.inputs["Roughness"])
        # colour: blotches, dirt in the corners
        f=ma("MULTIPLY",rng(noise(1.1,6,.72),.56,.34,0,1),(.05 if metal else .16)+.25*dirt)
        if dirt:
            ao=A("ShaderNodeAmbientOcclusion"); ao.samples=2; ao.inputs["Distance"].default_value=.35; f=ma("ADD",f,ma("MULTIPLY",ma("POWER",ma("SUBTRACT",1,ao.outputs["AO"]),1.6),.75*dirt))
        f=ma("ADD",f,ma("MULTIPLY",scr,.25*wear)); mx=A("ShaderNodeMix"); mx.data_type="RGBA"; mx.clamp_factor=True; K(f,mx.inputs[0]); mx.inputs[6].default_value=(*rgb,1); mx.inputs[7].default_value=(rgb[0]*.42,rgb[1]*.36,rgb[2]*.27,1); K(mx.outputs[2],b.inputs["Base Color"])
        return m
    def emit(name,rgb,s):
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); e=t.nodes.new("ShaderNodeEmission"); o=t.nodes.new("ShaderNodeOutputMaterial")
        e.inputs[0].default_value=(*rgb,1); e.inputs[1].default_value=s; t.links.new(e.outputs[0],o.inputs[0]); return m,e
    def pic(name,file,rough=.8,gamma=1.3,tl=.2,bump=0):
        m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; b=t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value=rough; A=t.nodes.new; K=t.links.new
        ti=A("ShaderNodeTexImage"); ti.image=img(file); ti.extension="EXTEND"; g=A("ShaderNodeGamma"); g.inputs[1].default_value=gamma; K(ti.outputs[0],g.inputs[0]); K(g.outputs[0],b.inputs["Base Color"])
        if tl: tb=A("ShaderNodeBsdfTranslucent"); mm=A("ShaderNodeMixShader"); mm.inputs[0].default_value=tl; K(g.outputs[0],tb.inputs[0]); K(b.outputs[0],mm.inputs[1]); K(tb.outputs[0],mm.inputs[2]); K(mm.outputs[0],t.nodes["Material Output"].inputs[0])
        if bump:
            n=A("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=bump; n.inputs["Detail"].default_value=8; bp=A("ShaderNodeBump"); bp.inputs["Strength"].default_value=.6; bp.inputs["Distance"].default_value=.06; K(A("ShaderNodeTexCoord").outputs["Object"],n.inputs["Vector"]); K(n.outputs[0],bp.inputs["Height"]); K(bp.outputs[0],b.inputs["Normal"])
        return m
    IM={}
    def img(f,data=False):
        if f not in IM:
            IM[f]=bpy.data.images.load(J(f)); IM[f].pack()
            if data: IM[f].colorspace_settings.name="Non-Color"
        return IM[f]
    # ================= shapes
    def obj(name,verts,faces,m,bev=0,seg=3,loc=(0,0,0),par=None,uv=None,smooth=False):
        me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts],[],faces); o=bpy.data.objects.new(name,me); reg(o); o.location=loc if par else Vector(loc)+org[0]; o.parent=par
        if m: me.materials.append(m)
        if uv:
            ul=me.uv_layers.new(name="UVMap")
            for l in me.loops: ul.data[l.index].uv=uv(me.vertices[l.vertex_index].co)
        if smooth or bev:
            for p in me.polygons: p.use_smooth=True
        if bev:
            b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=seg; b.limit_method="ANGLE"; w=o.modifiers.new("n","WEIGHTED_NORMAL"); w.keep_sharp=True
        return o
    def box(name,x0,x1,y0,y1,z0,z1,m,bev=.03,seg=3,par=None):
        a,b,h=(x1-x0)/2,(y1-y0)/2,(z1-z0)/2; v=[(i*a,j*b,k*h) for k in(-1,1) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]
        return obj(name,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,bev,seg,((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),par)
    def quad(name,x0,x1,y0,y1,z,m,par=None): return obj(name,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m,par=par)
    def cyl(name,x,y,z,r,h,m,par=None,n=48,bev=.02,r2=None):
        r2=r if r2 is None else r2; v=[((r if k==0 else r2)*math.cos(i*2*math.pi/n),(r if k==0 else r2)*math.sin(i*2*math.pi/n),k*h) for k in(0,1) for i in range(n)]
        return obj(name,v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,min(bev,abs(h)*.45),3,(x,y,z),par)
    def ring(name,cx,cy,r0,r1,z,m,n=64,par=None): return obj(name,[(cx+q*math.cos(i*2*math.pi/n),cy+q*math.sin(i*2*math.pi/n),z) for q in(r0,r1) for i in range(n)],[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m,par=par)
    def torus(name,R_,r,m,loc=(0,0,0),par=None,n=72,k=14):
        v=[((R_+r*math.cos(b*2*math.pi/k))*math.cos(a*2*math.pi/n),(R_+r*math.cos(b*2*math.pi/k))*math.sin(a*2*math.pi/n),r*math.sin(b*2*math.pi/k)) for a in range(n) for b in range(k)]
        return obj(name,v,[(a*k+b,((a+1)%n)*k+b,((a+1)%n)*k+(b+1)%k,a*k+(b+1)%k) for a in range(n) for b in range(k)],m,loc=loc,par=par,smooth=True)
    def text(s,x,y,z,size,m,par=None):
        cu=bpy.data.curves.new("t","FONT"); cu.body=s; cu.size=size; cu.align_x="CENTER"; cu.align_y="CENTER"; cu.extrude=.0005; cu.materials.append(m)
        o=bpy.data.objects.new("t_"+s,cu); reg(o); o.location=Vector((x,y,z))+(Vector() if par else org[0]); o.parent=par; return o
    def empty(name,loc,par=None): o=bpy.data.objects.new(name,None); reg(o); o.location=Vector(loc)+(Vector() if par else org[0]); o.parent=par; return o
    def light(name,kind,loc,aim,power,rgb,size=1,par=None,glossy=False,**k):
        l=bpy.data.lights.new(name,kind); l.energy=power; l.color=rgb; o=bpy.data.objects.new(name,l); reg(o); o.location=Vector(loc)+(Vector() if par else org[0]); o.parent=par
        if kind=="AREA": l.size=size
        else: l.shadow_soft_size=size
        for q,v in k.items(): setattr(l,q,v)
        if aim is not None: o.rotation_euler=(Vector(aim)-Vector(loc)).to_track_quat("-Z","Y").to_euler()
        o.visible_camera=False; o.visible_glossy=glossy; return o
    # ================= ready models (Poly Haven)
    AS={}
    if os.path.exists(J("assets.blend")):
        try:
            with bpy.data.libraries.load(J("assets.blend")) as (a,b): b.objects=[n for n in a.objects if not n.startswith(("wdg","hlp","cur_","rig","geo_"))]; b.materials=[n for n in a.materials if n=="wood_table_001"]
            AS={o.name:o for o in b.objects if o}
        except Exception as e: print("assets not opened:",str(e)[:80])
    def model(pre,loc,rz=0,s=10,rx=0,lo=None,hi=None,step=1):
        M=Matrix.Translation(Vector(loc)+org[0])@Matrix.Rotation(rz,4,"Z")@Matrix.Rotation(rx,4,"X")@Matrix.Scale(s,4); r=[]
        for n,o in sorted(AS.items()):
            if n.startswith(pre) and o.type=="MESH" and (lo is None or lo<=o.location.x<hi):
                q=o.copy(); reg(q); q.parent=None; q.matrix_world=M@Matrix.Translation((-(lo or 0),0,0))@o.matrix_basis; r.append(q)
        return r
    BOOKS=("book_","catalogue_","magazine_")
    wood=bpy.data.materials.get("wood_table_001") or mat("wood",(.20,.10,.05),.45,0,.3,60,.5,0)
    if "wood_table" in wood.name:       # the photo is very dark: lighter and less red
        t=wood.node_tree
        for l in list(t.links):
            if l.to_node.type=="BSDF_PRINCIPLED" and l.to_socket.name=="Base Color": g=t.nodes.new("ShaderNodeGamma"); g.inputs[1].default_value=.62; h=t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=.72; h.inputs["Hue"].default_value=.515; q,z=l.from_socket,l.to_socket; t.links.new(q,g.inputs[0]); t.links.new(g.outputs[0],h.inputs["Color"]); t.links.new(h.outputs[0],z); break
    # ================= shared materials
    shell=mat("shell",(.60,.61,.59),.42,0,.35,240,1,.9); beige=mat("beige",(.55,.47,.31),.46,0,.35,240,1.2,1.1); rim=mat("rim",(.075,.08,.09),.36,0,.3,260,1,.3); dark=mat("dark",(.03,.032,.037),.38,0,.35,260,1)
    pad=mat("pad",(.78,.77,.73),.62,0,.5,90,.8,.9); steel=mat("steel",(.55,.56,.58),.28,1,.1,200,.8); ink=mat("ink",(.72,.74,.75),.5); cav=mat("cavity",(.004,.004,.005),.6); btn=mat("btn",(.17,.18,.20),.45,0,.2,200,.6,.5)
    white=mat("paperwhite",(.80,.79,.75),.8); wm,_=emit("white",(1,1,1),5); rm,_=emit("redmark",(.75,.01,.01),2.2); dm,_=emit("prog",(.9,.97,1),1.6)
    def glassmat():
        g=bpy.data.materials.new("glass"); g.use_nodes=True; t=g.node_tree; t.nodes.clear(); A=t.nodes.new; K=t.links.new
        tr=A("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value=(.90,.95,.93,1); gl=A("ShaderNodeBsdfGlossy"); mx=A("ShaderNodeMixShader"); fr=A("ShaderNodeFresnel"); fr.inputs[0].default_value=1.5; co=A("ShaderNodeTexCoord").outputs["Object"]
        def rg(sc,det,*v):
            n=A("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=sc; n.inputs["Detail"].default_value=det; K(co,n.inputs["Vector"]); r=A("ShaderNodeMapRange"); K(n.outputs[0],r.inputs[0])
            for i,q in enumerate(v): r.inputs[i+1].default_value=q
            return r.outputs[0]
        K(rg(1.7,10,.45,.75,.045,.10),gl.inputs["Roughness"]); K(fr.outputs[0],mx.inputs[0]); K(tr.outputs[0],mx.inputs[1]); K(gl.outputs[0],mx.inputs[2])
        df=A("ShaderNodeBsdfDiffuse"); df.inputs[0].default_value=(.55,.60,.60,1); m9=A("ShaderNodeMixShader"); mxx=A("ShaderNodeMath"); mxx.operation="MAXIMUM"; K(rg(60,1,.70,.76,.06,.42),mxx.inputs[0]); K(rg(1.1,12,.52,.74,.05,.17),mxx.inputs[1]); K(mxx.outputs[0],m9.inputs[0]); K(mx.outputs[0],m9.inputs[1]); K(df.outputs[0],m9.inputs[2]); K(m9.outputs[0],A("ShaderNodeOutputMaterial").inputs[0]); return g
    glass=glassmat()
    KEYS=[]      # functions called for every frame
    def put(d,q,v,f): setattr(d,q,v); d.keyframe_insert(q,frame=f)
    # ================= the copier
    gx,gy=2.15,1.10
    def copier(sh,old=False):
        box("front",-3.3,3.3,-1.42,-gy,-.55,.03,sh,.06); box("back",-3.3,3.3,gy,2.0,-.55,.03,sh,.06); box("left",-3.3,-gx,-gy-.05,gy+.05,-.55,.028,sh,.02); box("right",gx,3.3,-gy-.05,gy+.05,-.55,.028,sh,.02)
        for n,a in(("r1",(-gx-.16,gx+.16,-gy-.16,-gy,0,.045)),("r2",(-gx-.16,gx+.16,gy,gy+.16,0,.045)),("r3",(-gx-.16,-gx,-gy,gy,0,.045)),("r4",(gx,gx+.16,-gy,gy,0,.045))): box(n,*a,rim,.012)
        low=[box("cavity",-gx-.1,gx+.1,-gy-.1,gy+.1,-.62,-.56,cav,0),box("lower",-3.3,3.3,-1.42,2.0,-8.7,-.63,sh,.06)]
        for o in low: SHOW[o]=lambda f:not 301<=f<325
        # paper drawers, output tray with paper, side slots, rollers, a worn sticker
        for i in range(3):
            z=-8.2+i*1.72; low.append(box("drawer",-3.05,3.05,-1.56,-1.38,z,z+1.6,sh,.05)); box("grip",-.75,.75,-1.575,-1.5,z+1.05,z+1.34,dark,.04); box("label",2.3,2.75,-1.566,-1.55,z+1.1,z+1.3,white,0)
        box("door",-3.05,3.05,-1.50,-1.38,-2.9,-.95,sh,.05); box("slot",-3.36,-3.2,-1.0,1.3,-2.55,-1.9,cav,.02); tr=box("tray",-5.5,-3.2,-1.1,1.3,-2.75,-2.62,rim,.05); tr.rotation_euler[1]=math.radians(9)
        for i in range(7): q=box("sheet",-5.2+random.uniform(-.05,.05),-3.4,-.95+random.uniform(-.04,.04),1.1,-2.60+i*.022,-2.585+i*.022,white,0); q.rotation_euler=(0,math.radians(9),random.uniform(-.02,.02))
        for i in range(9): box("vent",3.28,3.315,-.2+i*.18,-.1+i*.18,-3.2,-1.6,cav,0)
        for x in(-2.9,2.9):
            for y in(-1.1,1.6): cyl("roller",x-.15,y,-8.85,.2,.3,dark).rotation_euler[1]=math.pi/2
        v,f=[],[]
        def tick(x0,x1,y0,y1,z=.0462): i=len(v); v.extend([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]); f.append((i,i+1,i+2,i+3))
        for i in range(-42,43): le_=.085 if i%10==0 else .06 if i%5==0 else .038; x=i*.05; tick(x-.0022,x+.0022,gy+.008,gy+.008+le_); tick(x-.0022,x+.0022,-gy-.008-le_,-gy-.008)
        obj("ticks",v,f,ink)
        for i in range(-4,5): text(str(abs(i)*5),i*.5+.04,gy+.125,.0463,.05,ink)
        quad("glass",-gx,gx,-gy,gy,0,glass)
        lid=empty("lid",(0,1.77,.10)); box("lid_shell",-2.75,2.75,-3.75,0,.10,.34,sh,.07,4,lid); box("lid_pad",-2.35,2.35,-3.45,-.35,.03,.11,pad,.035,4,lid); box("lid_grip",-.6,.6,-3.84,-3.70,.13,.26,dark,.04,3,lid)
        for x in(-1.9,1.9): box("hinge",x-.28,x+.28,1.58,1.95,.0,.22,dark,.04); cyl("pin",x-.3,1.77,.12,.06,.6,steel).rotation_euler[1]=math.pi/2
        car=empty("car",(0,0,0)); SHOW[box("carriage",-.17,.17,-gy+.04,gy-.04,-.40,-.24,dark,.02,3,car)]=lambda f:not 301<=f<325; box("rail1",-gx,gx,-gy+.02,-gy+.06,-.46,-.41,steel,.008); box("rail2",-gx,gx,gy-.06,gy-.02,-.46,-.41,steel,.008)
        lm,le=emit("lamp",(1,1,1),30); box("lamp",-.045,.045,-gy+.1,gy-.1,-.24,-.205,lm,.012,3,car)
        lo=light("lampglow","AREA",(0,0,-.19),None,10,(1,1,1),.22,car,True,shape="RECTANGLE"); ld=lo.data; ld.size_y=1.9; lo.rotation_euler[0]=math.pi
        pan=empty("panel",(0,-1.40,-.04)); pan.rotation_euler[0]=math.radians(20); pan.scale=(.85,.85,1)
        box("p_body",-3.1,3.1,-1.55,.05,-.3,.06,rim,.05,4,pan); box("p_bezel",-.62,.62,-.96,-.12,.05,.085,dark,.025,3,pan)
        def screen(name,rgb,s,z): m,e=emit(name,rgb,s); return quad(name,-.55,.55,-.89,-.19,z,m,pan),e
        s1,e1=screen("scr_ok",(.30,.42,.10) if old else (.16,.55,.75),.8 if old else 1.1,.0865); s2,e2=screen("scr_stop",(.9,.02,.012),3.2,.0875); cy=-.54; q=.7071
        wk=[s2,quad("icon",-.20,.20,cy-.095,cy+.095,.0885,wm,pan),text("20",0,cy,.0888,.17,rm,pan),ring("no",0,cy,.235,.285,.0892,wm,par=pan)]
        for z,w_,m in((.0894,.045,rm),(.0896,.022,wm)): wk.append(obj("slash",[(-q*.25+q*w_,cy+q*.25+q*w_,z),(-q*.25-q*w_,cy+q*.25-q*w_,z),(q*.25-q*w_,cy-q*.25-q*w_,z),(q*.25+q*w_,cy-q*.25+q*w_,z)],[(0,1,2,3)],m,par=pan))
        pg=[quad("p%d"%i,-.36+i*.27,-.18+i*.27,-.6,-.46,.0872,dm,pan) for i in range(3)]; s3,_=screen("scr_fine",(.02,.42,.10),.9,.0876)
        fi=[s3,obj("tick",[(x,y,.0888) for x,y in((-.25,-.54),(-.19,-.48),(-.07,-.60),(.20,-.33),(.26,-.39),(-.07,-.72))],[(0,1,2,5),(2,3,4,5)],wm,par=pan)]
        for r in range(4):
            for k in range(3): cyl("key",.92+k*.27,-.24-r*.2,.055,.085,.035,btn,pan); text("*0#"[k] if r==3 else str(r*3+k+1),.92+k*.27,-.24-r*.2,.0915,.075,ink,pan)
        face=[screen("scr_face",(.9,.02,.012),1.0,.0874)[0]]
        for x in(-.24,.24): face+=[ring("eye",x,-.44,.0001,.155,.089,wm,40,pan),ring("pupil",x,-.40,.0001,.07,.0895,cav,32,pan)]
        mv=[(-.24+i*.04,-.72+.028*math.sin(i*1.57)+d,.089) for d in(-.018,.018) for i in range(13)]; face.append(obj("mouth",mv,[(i,i+1,14+i,13+i) for i in range(12)],wm,par=pan))
        for x,a_ in((-.24,.07),(.24,-.07)): face.append(obj("brow",[(x-.15,-.245-a_,.089),(x+.15,-.245+a_,.089),(x+.15,-.215+a_,.089),(x-.15,-.215-a_,.089)],[(0,1,2,3)],wm,par=pan))
        for o in face: SHOW[o]=(lambda f:False) if old else (lambda f:f>=1246)
        for i,k in enumerate((-2.6,-2.25,-1.9)): box("key2",k-.13,k+.13,-.42,-.28,.05,.085,btn,.03,3,pan); box("key2",k-.13,k+.13,-.68,-.54,.05,.085,btn,.03,3,pan)
        cyl("start_ring",-1.1,-.5,.05,.23,.03,steel,pan); gm,ge=emit("start",(.05,.9,.25),3); cyl("start",-1.1,-.5,.07,.175,.035,gm,pan)
        po=light("panelred","AREA",(0,-2.0,.75),None,0,(1,.03,.02),1.0); pl=po.data; po.rotation_euler=(math.radians(62),0,0)
        def state(f,lx,r=0,p=1,gr=False,w=1,la=-99,shk=0):       # lamp place, red, pulse, green screen, white power, lid angle
            put(car,"location",org_+Vector((lx,0,0)),f); cl=(mix(.93,1,r),mix(.98,.012,r),mix(1,.008,r)); le.inputs[0].default_value=(*cl,1); le.inputs[1].default_value=mix(22*w,3.2*p,r); ld.color=cl; ld.energy=mix(70*w,190*p,r)
            for d,k in((le.inputs[0],"default_value"),(le.inputs[1],"default_value"),(ld,"color"),(ld,"energy")): d.keyframe_insert(k,frame=f)
            put(pl,"energy",60*r*p,f); put(e2.inputs[1],"default_value",mix(.35,.75,p),f); put(ge.inputs[0],"default_value",(mix(.05,1,r),mix(.9,.02,r),mix(.25,.01,r),1),f); put(ge.inputs[1],"default_value",mix(1.2,1.6*p,r),f)
            lid.rotation_euler=(math.radians(la),shk*.004,0); lid.keyframe_insert("rotation_euler",frame=f)
        org_=org[0].copy(); return state,wk,fi,pg
    # ================= paper: notes and sheets
    def notemat(front,back,fr,br):
        nm=bpy.data.materials.new("note"); nm.use_nodes=True; t=nm.node_tree; t.nodes.clear(); A=t.nodes.new; K=t.links.new
        def ma(op,a=None,b=None,c_=None):
            n=A("ShaderNodeMath"); n.operation=op
            for i,q in enumerate((a,b,c_)):
                if q is None: continue
                if isinstance(q,(int,float)): n.inputs[i].default_value=q
                else: K(q,n.inputs[i])
            return n.outputs[0]
        def mixc(f,a,b):
            n=A("ShaderNodeMix"); n.data_type="RGBA"; K(f,n.inputs[0])
            for i,q in((6,a),(7,b)):
                if isinstance(q,tuple): n.inputs[i].default_value=q
                else: K(q,n.inputs[i])
            return n.outputs[2]
        uv=A("ShaderNodeUVMap").outputs[0]; mp=A("ShaderNodeMapping"); mp.inputs["Location"].default_value=(0,1,0); mp.inputs["Scale"].default_value=(1,-1,1); K(uv,mp.inputs[0]); bf=A("ShaderNodeNewGeometry").outputs["Backfacing"]
        def tx(f,v,d=False): n=A("ShaderNodeTexImage"); n.image=img(f,d); n.extension="EXTEND"; K(v,n.inputs[0]); return n.outputs[0]
        rings=mixc(bf,tx(fr,uv,True) if fr else (0,0,0,1),tx(br,mp.outputs[0],True) if br else (0,0,0,1)); cm=mixc(bf,tx(front,uv),tx(back,mp.outputs[0]) if back else tx(front,uv))
        fade=A("ShaderNodeValue"); pw=A("ShaderNodeValue"); pw.outputs[0].default_value=0; fade.outputs[0].default_value=0
        cm=mixc(ma("MULTIPLY",fade.outputs[0],ma("SUBTRACT",1,rings)),cm,(.80,.77,.62,1)); g=A("ShaderNodeGamma"); g.inputs[1].default_value=1.4; K(cm,g.inputs[0]); pb=A("ShaderNodeBsdfPrincipled"); pb.inputs["Roughness"].default_value=.72; K(g.outputs[0],pb.inputs["Base Color"])
        tl=A("ShaderNodeBsdfTranslucent"); K(cm,tl.inputs[0]); ms=A("ShaderNodeMixShader"); ms.inputs[0].default_value=.24; K(pb.outputs[0],ms.inputs[1]); K(tl.outputs[0],ms.inputs[2])
        co=A("ShaderNodeTexCoord").outputs["Object"]; n1=A("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value=70; n1.inputs["Detail"].default_value=4; n2=A("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=3.2; n2.inputs["Detail"].default_value=5; K(co,n1.inputs["Vector"]); K(co,n2.inputs["Vector"])
        bp=A("ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=.03; K(ma("MULTIPLY_ADD",n1.outputs[0],.16,n2.outputs[0]),bp.inputs["Height"]); K(bp.outputs[0],pb.inputs["Normal"])
        em=A("ShaderNodeEmission"); em.inputs[0].default_value=(1,.40,.002,1); K(ma("MULTIPLY",rings,pw.outputs[0]),em.inputs[1]); ash=A("ShaderNodeAddShader"); K(ms.outputs[0],ash.inputs[0]); K(em.outputs[0],ash.inputs[1]); K(ash.outputs[0],A("ShaderNodeOutputMaterial").inputs[0]); return nm,pw.outputs[0],fade.outputs[0]
    def paper(name,w_,h_,m,shapes,nx=60,ny=30):
        vs=[((i/nx-.5)*w_,(j/ny-.5)*h_,0) for j in range(ny+1) for i in range(nx+1)]; o=obj(name,vs,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m,uv=lambda p:(p.x/w_+.5,p.y/h_+.5),smooth=True)
        o.shape_key_add(name="Basis"); ks=[]
        for i,fn in enumerate(shapes):
            k=o.shape_key_add(name="k%d"%i); k.slider_min=-3; k.slider_max=3; k.value=0; ks.append(k)
            for v,p in enumerate(vs): k.data[v].co=(p[0],p[1],fn(p[0]/w_*2,p[1]/h_*2))
        return o,ks
    rest=lambda u,v: .008+.050*max(0,u-.35)**2*(1+.5*v)+.035*max(0,-u-.5)**2*(1-v)+.006*(1+math.sin(3.1*u+1.2*v))
    nshape=(rest,lambda u,v:-rest(-u,v),lambda u,v:.34*(u*u-.33),lambda u,v:.10*math.sin(3.4*u+1.5*v),lambda u,v:.20*max(0,-u-.1)**2,lambda u,v:.16*max(0,u+v-.7)**2)
    sshape=(lambda u,v:.035*max(0,u-.5)**2*(1+v)+.03*max(0,-u-.6)**2+.008*(1+math.sin(2.6*u+v)),lambda u,v:.38*u*u+.10*u*v)
    ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a)))); lin=lambda a,b,x:min(1,max(0,(x-a)/(b-a))); mix=lambda a,b,q:a+(b-a)*q; V=Vector
    # ================= world: soft room light
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; wt=w.node_tree; bg=wt.nodes.get("Background") or wt.nodes.new("ShaderNodeBackground"); e=wt.nodes.new("ShaderNodeTexEnvironment"); e.image=img("room.exr"); mp_=wt.nodes.new("ShaderNodeMapping"); mp_.inputs["Rotation"].default_value[2]=math.radians(130)
    wt.links.new(wt.nodes.new("ShaderNodeTexCoord").outputs["Generated"],mp_.inputs[0]); wt.links.new(mp_.outputs[0],e.inputs[0]); wt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.26
    def blinds(loc,aim,power,rgb,n=11,gap=.34):      # sun through a window blind: stripes on the wall and the lid
        light("sun","SPOT",loc,aim,power,rgb,.05,spot_size=math.radians(34),spot_blend=.25); d=(V(aim)-V(loc)).normalized(); q=d.to_track_quat("-Z","Y"); g=empty("slats",V(loc)+d*3.2); g.rotation_euler=q.to_euler()
        for i in range(n): o=quad("slat",-3,3,(i-n/2)*gap*.42,(i-n/2)*gap*.42+gap*.20,0,cav,g); o.visible_camera=o.visible_glossy=o.visible_diffuse=False
    def room(wall,floor):
        quad("floor",-40,40,-40,7,-9.05,floor); o=obj("wall",[(-40,7,-9.1),(40,7,-9.1),(40,7,26),(-40,7,26)],[(0,1,2,3)],wall); box("skirting",-40,40,6.8,7.02,-9.05,-8.0,white,.04); obj("side",[(-17,7,-9.1),(-17,-40,-9.1),(-17,-40,26),(-17,7,26)],[(0,1,2,3)],wall)
    plaster=mat("plaster",(.36,.42,.43),.85,0,.8,24,.5,.5); carpet=mat("carpet",(.09,.10,.115),.95,0,1.2,55,0,.3); cream=mat("cream",(.52,.44,.30),.85,0,.8,24,.5,.5); lino=mat("lino",(.16,.13,.09),.5,0,.2,40,1,.3)
    # ================= SET A: copy room
    use("A"); room(plaster,carpet); stA,wkA,fiA,pgA=copier(shell)
    light("key","AREA",(-3.6,-2.2,5.2),(0,0,0),50,(1,.93,.84),1.6); light("fill","AREA",(4.5,-3,4),(0,0,0),22,(.70,.82,1),3); light("spot","SPOT",(-1.4,-1.0,5.2),(0,.05,0),620,(1,.96,.88),.25,spot_size=math.radians(25),spot_blend=.85)
    light("wallwash","AREA",(4,1,13),(5,7,2),420,(1,.90,.76),4); light("front","AREA",(3,-14,6),(0,0,-4),420,(.80,.88,1),5); blinds((-9,-5.5,7.5),(.3,1.9,1.9),8500,(1,.78,.50))
    o=light("belly","AREA",(1.2,-.3,-2.6),(0,0,0),16,(.8,.9,1),1.5); SHOW[o]=lambda f:301<=f<325
    cork=mat("cork",(.30,.17,.08),.9,0,1.5,40,0,.3); box("board",-4.6,3.4,6.82,6.98,4.9,9.6,cork,.02)
    for a in((-4.7,3.5,4.78,4.95),(-4.7,3.5,9.55,9.72)): box("boardframe",a[0],a[1],6.74,7,a[2],a[3],wood,.02)
    for i,(x,z,a) in enumerate(((-3.5,7.9,.05),(-1.9,7.1,-.04),(-.2,8.0,.02),(1.5,7.2,.06),(2.5,8.2,-.07))): o=box("memo",x-.55,x+.55,6.78,6.79,z-.8,z+.8,(white,mat("yel",(.75,.60,.16),.8),white,mat("pink",(.72,.35,.34),.8),white)[i],0); o.rotation_euler[1]=a; cyl("pin",x,6.79,z+.68,.06,.1,rm if 0 else steel).rotation_euler[0]=math.pi/2
    model("steel_frame_shelves_01",(9.6,4.3,-9.05)); model("steel_frame_shelves_01",(-10.5,4.3,-9.05))
    for z,a in((-.43,0),(3.85,.95)): model(BOOKS,(4.9,4.2,z),lo=a,hi=a+.93); model(BOOKS,(-15.1,4.2,z),lo=a+1.0 if a<.5 else .5,hi=a+1.9 if a<.5 else 1.4)
    for x,z,r_ in((7.6,8.1,.2),(11.6,8.1,-.1),(-12.5,8.1,.1),(-8.4,-4.6,-.2),(8.0,-4.6,.1),(11.9,-8.9,0)): model("cardboard_box_01",(x,4.3,z),r_,9)
    model("potted_plant_02",(5.6,-.2,-9.05),.6,9.5)
    # the note, the list, the cat, the page with five rings
    L,Hh=1.56,.66; nm,nP,nF=notemat("note_us_front.jpg","note_us_back.jpg",None,"note_us_back_rings.png"); note,nk=paper("note",L,Hh,nm,nshape,72,30); SHOW[note]=lambda f:f<1036
    def sheet(name,w_,h_,m,f0,f1,fo): o,k=paper(name,w_,h_,m,sshape,40,28); k[0].value=1; SHOW[o]=lambda f:f0<=f<fo+11; return o,k[1]
    shl=[(*sheet("list",1.92,1.36,pic("list","list.png"),56,66,141),56,66,141,.060,-3,1),(*sheet("cat",1.90,1.35,pic("cat","cat.png"),99,109,137),99,109,137,.095,4,-1)]
    pm,pP,_=notemat("page.jpg",None,"page_rings.png",None); page,pk=paper("page",1.70,1.20,pm,sshape,40,28); pk[0].value=1; SHOW[page]=lambda f:f>=1038
    HIT,HIT2,LAND,HIT3=8,176,200,1160; AGAIN=(26,42); edge=-.84
    def lampx(f):
        if f<=HIT: return mix(-1.22,edge,lin(1,HIT,f)**1.4)
        if f<52: return edge-.20*math.exp(-(f-HIT)/9)*abs(math.sin((f-HIT)*.42))-sum(.24*math.sin(math.pi*lin(h-10,h,f)) for h in AGAIN)    # slams against the money again and again
        if f<68: return mix(edge,-1.85,ss(52,63,f))
        if f<109: return mix(-1.85,1.85,ss(67,89,f))
        if f<157: return mix(1.85,-1.85,ss(108,126,f))
        if f<200: return mix(-1.85,edge+.03,lin(157,HIT2,f)**1.25) if f<=HIT2 else edge+.03-.12*math.exp(-(f-HIT2)/6)*abs(math.sin((f-HIT2)*.5))
        if f<267: return -1.55+.45*ss(202,213,f)-.14*ss(214,218,f)+.34*ss(219,228,f)-.10*ss(229,233,f)+.80*ss(234,262,f)+.035*math.sin(f*1.7)*lin(203,208,f)*(1-lin(258,266,f))    # sniffs its way under the note
        if f<301: return mix(-1.2,1.2,ss(269,299,f))
        if f<325: return mix(1.0,-1.0,lin(299,326,f))
        if f<1036: return -1.95
        if f<1127: return -1.95
        if f<=HIT3: return mix(-1.95,-.62,lin(1133,HIT3,f)**1.2)
        if f<1194: return -.62-.18*math.exp(-(f-HIT3)/7)*abs(math.sin((f-HIT3)*.45))
        if f<1237: return -.70
        return -.70-1.15*ss(1239,1252,f)+.03*math.sin(f*2.1)
    def red(f):
        if f<62: return lin(HIT,HIT+1.5,f) if f<56 else 1-lin(56,60,f)
        if f<200: return lin(HIT2,HIT2+1.5,f)
        return 0 if f<1127 else lin(HIT3,HIT3+1.5,f)
    def lidang(f): return -99 if f<1237 else mix(-99,-5,ss(1247,1262,f)**1.5)-12*math.sin(math.pi*lin(1262,1268,f))-15*ss(1272,1284,f)+.8*math.sin(f*2.3)*lin(1262,1266,f)
    hit=lambda f:HIT if f<100 else HIT2 if f<1000 else HIT3
    def keyA(f,t):
        r=red(f); p=(.62+.38*math.cos((f-hit(f))*2*math.pi/16)) if r>.5 else 1; shake=sum(math.exp(-(f-h)/5)*math.sin((f-h)*2.4) for h in(HIT,*AGAIN,HIT2,HIT3) if f>=h)
        white=1 if f<200 or 1127<=f else .85 if f<267 else .8 if f<325 else .0 if f<1036 else .12
        stA(t,lampx(f),r,p,w=white,la=lidang(f),shk=math.sin(f*2.7) if f>1262 else 0)
        a=lin(HIT2,LAND,f); up=4*a*(1-a); hop=math.sin(math.pi*lin(HIT,HIT+10,f))*.22+sum(math.sin(math.pi*lin(h,h+8,f))*.12 for h in AGAIN); b=lin(448,466,f); u2=4*b*(1-b); tr=ss(238,264,f)
        x=.04*ss(HIT2,LAND,f)+.012*shake; y=.05-.10*a-.35*up; ro=math.pi*2*ss(0,1,a)
        put(note,"location",(x,y,.012+1.15*up+hop+.85*u2+.012*abs(math.sin(f*1.3))*(1 if 205<f<262 else 0)),t); put(note,"rotation_euler",(ro+math.pi*ss(0,1,b)+.7*hop,-.30*up*math.sin(a*5)+.25*u2*math.sin(b*4),math.radians(mix(-5,4,ss(HIT2,LAND,f)))+.01*shake),t)
        fl=ss(0,.18,a)*(1-ss(.80,1,a))+.7*ss(0,.2,b)*(1-ss(.78,1,b)); fr=1-(ss(0,.2,a)-ss(.8,1,a)); q=ss(.35,.9,b)
        vals=(fr*(1-ss(0,.4,b)),q,.75*fl*math.cos(a*9+b*7),.8*fl*math.sin((a+b)*14+1),sum(math.sin(math.pi*lin(h,h+11,f)) for h in(HIT,*AGAIN))*.9+.75*math.sin(math.pi*lin(205,217,f))+.95*math.sin(math.pi*lin(221,241,f)),.5*math.sin(math.pi*lin(414,444,f)))
        for k,v in zip(nk,vals): put(k,"value",v,t)
        put(nP,"default_value",3.2*ss(552,562,f) if f<1000 else 0,t)
        for o,bd,f0,f1,fo,zz,an,sd in shl:
            q=ss(f0,f1,f)**.8; out=lin(fo,fo+11,f)**1.7; put(o,"location",(mix(.9*sd,.02,q)+4.6*out,mix(-.75,.02,q)+.1*out,zz+2.3*(1-q)**1.3+.9*out),t); put(o,"rotation_euler",(math.radians(mix(38,0,q)),math.radians(mix(-22*sd,0,q)-25*out),math.radians(mix(22*sd,an,q)-18*out)),t); put(bd,"value",.9*(1-q)*math.cos(q*5)+.55*math.sin(math.pi*min(1,out*1.6)),t)
        q=ss(1038,1052,f)**.8; put(page,"location",(mix(.7,.05,q)+.01*shake,mix(-.8,.0,q),.03+2.2*(1-q)**1.3),t); put(page,"rotation_euler",(math.radians(mix(34,0,q)),math.radians(mix(-20,0,q)),math.radians(mix(20,-3,q))),t); put(pk[1],"value",.9*(1-q)*math.cos(q*5)+.10*math.exp(-max(0,f-HIT3)/8)*math.sin((f-HIT3)*1.1)*(f>=HIT3),t)
        put(pP,"default_value",.45*ss(1094,1104,f)*(1+.6*ss(1127,1160,f)),t)
    KEYS.append(("A",keyA)); grn=lambda f:88<=f<97 or 125<=f<140
    for o in wkA: SHOW[o]=lambda f:red(f)>=.5 and f<1246
    for o in fiA: SHOW[o]=grn
    for i,o in enumerate(pgA): SHOW[o]=lambda f,i=i: not(red(f)>=.5 or grn(f) or (f//4)%4<i)
    # ================= SET B: paper under the microscope, 1 unit = 1 mm
    use("B"); FIVE=[((x-165)/40,-(y-84)/40) for x,y in((0,0),(112,62),(232,8),(322,104),(180,168))]
    for tag,fl in(("B1","macro0.jpg"),("B2","macro20.jpg")):
        cur[0]=tag; o,_=paper("macro",15,20,pic(tag,fl,.85,1.35,.15,9),(),60,80); o.modifiers.new("s","SUBSURF").levels=1
    cur[0]="B"; quad("under",-60,60,-60,60,-.3,mat("warm",(.5,.47,.33),.9))
    fib=[mat("fib%d"%i,c_,.7) for i,c_ in enumerate(((.80,.78,.62),(.55,.12,.10),(.10,.17,.42),(.74,.72,.55)))]
    for i in range(190):
        cu=bpy.data.curves.new("fibre","CURVE"); cu.dimensions="3D"; cu.bevel_depth=random.uniform(.008,.019); sp=cu.splines.new("NURBS"); sp.points.add(4); x,y,a=random.uniform(-7.4,7.4),random.uniform(-9.5,9.5),random.uniform(0,6.3)
        for p in sp.points: p.co=(x,y,random.uniform(-.01,.035),1); a+=random.uniform(-.6,.6); x+=.38*math.cos(a); y+=.38*math.sin(a)
        sp.use_endpoint_u=True; cu.materials.append(fib[random.choices((0,1,2,3),(6,1,1,5))[0]]); o=bpy.data.objects.new("fibre",cu); reg(o); o.location=org[0]
    gold=[]
    for i,(x,y) in enumerate(FIVE):
        m=mat("gold%d"%i,(.78,.40,.035),.42,.25,.5,9); b_=m.node_tree.nodes["Principled BSDF"]; b_.inputs["Emission Color"].default_value=(1,.33,.01,1); o=torus("zero",.42,.13,m,(x,y,.022),None,96,12); o.scale=(1,1,.28); gold.append(b_.inputs["Emission Strength"])
    cur[0]="B1"; rs=mat("rulersteel",(.40,.41,.42),.38,.35,.10,3,.25); box("ruler",-30,30,2.9,40,.03,.55,rs,.10); v,f=[],[]
    for i in range(-14,15): le_=1.9 if i%5==0 else 1.1; k=len(v); v+=[(i-.045+FIVE[0][0]%1-.5,2.98,.556),(i+.045+FIVE[0][0]%1-.5,2.98,.556),(i+.045+FIVE[0][0]%1-.5,2.98+le_,.556),(i-.045+FIVE[0][0]%1-.5,2.98+le_,.556)]; f.append((k,k+1,k+2,k+3))
    obj("mmticks",v,f,mat("tickink",(.02,.02,.02),.5)); text("mm",3.2,5.7,.556,1.1,mat("tickink2",(.02,.02,.02),.5)); cur[0]="B"
    light("mkey","AREA",(-9,5,7),(0,0,0),900,(1,.92,.80),3,glossy=True); light("mfill","AREA",(10,-9,9),(0,0,0),420,(.72,.84,1),6,glossy=True)
    def keyB(f,t):
        for i,g in enumerate(gold): put(g,"default_value",1.5*ss(325+i*4.5,329+i*4.5,f)*(1-.55*ss(352,372,f)) if f<500 else 1.6*ss(584+i*3.2,589+i*3.2,f),t)
    KEYS.append(("B",keyB))
    # ================= SET V: bank vault
    use("V"); vs_=mat("vsteel",(.42,.44,.47),.30,1,.2,120,.45); vd=mat("vdark",(.16,.17,.19),.38,1,.2,120,.45); brass=mat("brass",(.72,.44,.14),.26,1,.1,100,.8); n=96; v=[]; f=[]; RR=5.2
    for i in range(n): a=i*2*math.pi/n; cx_,sz_=math.cos(a),math.sin(a); m_=18/max(abs(cx_),abs(sz_)); v+=[(RR*cx_,0,RR*sz_),(m_*cx_,0,m_*sz_),(RR*cx_,3.4,RR*sz_)]
    for i in range(n): j=(i+1)%n; f+=[(i*3,i*3+1,j*3+1,j*3),(i*3+2,i*3,j*3,j*3+2)]
    obj("vwall",v,f,mat("vconc",(.30,.31,.33),.7,0,.8,6,.8,.5)); o=torus("vring",RR+.45,.42,vs_); o.rotation_euler[0]=math.pi/2
    for i in range(24): a=i*math.pi/12; o=cyl("rivet",(RR+1.45)*math.cos(a),-.02,(RR+1.45)*math.sin(a),.20,.22,vs_,bev=.08); o.rotation_euler[0]=math.pi/2
    box("vfloor",-9,9,.15,22,-5.6,-4.1,vd,.05); box("vback",-9,9,20,21,-6,9,vd,0); nstk=pic("stk","note_us_front.jpg",.7,1.4,0); edgem=mat("edge",(.20,.36,.20),.8,0,2,30); bandm=mat("bandm",(.78,.70,.45),.7)
    for i in range(3):
        box("vshelf",-4.6,4.6,4.2,9,-4.1+i*2.55,-3.95+i*2.55,vs_,.03)
        for k in range(5):
            for h in range(random.randint(1,3)): x=-3.6+k*1.8+random.uniform(-.05,.05); z=-3.95+i*2.55+h*.52; box("stack",x-.8,x+.8,4.5,5.2,z,z+.48,edgem,.01); obj("band",[(x-.22,4.48,z+.01),(x+.22,4.48,z+.01),(x+.22,4.48,z+.47),(x-.22,4.48,z+.47)],[(0,1,2,3)],bandm)
    light("gold","AREA",(0,2.6,4.3),(0,5,-2),900,(1,.70,.34),3); light("vk","AREA",(-9,-14,9),(0,0,0),2600,(.72,.84,1),5,glossy=True); light("vf","AREA",(11,-12,-2),(0,0,0),900,(1,.80,.6),4,glossy=True)
    hv=empty("vhinge",(RR+.3,-.2,0));
    def vc(name,r,y0,y1,m,bev=.12): o=cyl(name,-(RR+.3),y1+.2,0,r,y1-y0,m,hv,96,bev); o.rotation_euler[0]=math.pi/2; return o
    vc("vdoor",RR-.06,-.9,1.1,vs_); vc("vdoor2",RR-.9,-1.25,-.85,vd); vc("vdoor3",RR-2.1,-1.5,-1.2,vs_); vc("vinner",RR-.7,1.0,2.2,vd)
    for i in range(12): a=i*math.pi/6+.13; o=cyl("vbolt",-(RR+.3)+(RR-.45)*math.cos(a),-.68,(RR-.45)*math.sin(a),.20,.16,brass,hv,bev=.06); o.rotation_euler[0]=math.pi/2
    wh=empty("vwheel",(-(RR+.3),-2.05,0),hv); wh.rotation_euler[0]=math.pi/2; torus("wr",1.75,.15,brass,par=wh); cyl("hub",0,0,-.45,.42,.75,brass,wh,bev=.1)
    for i in range(5): a=i*2*math.pi/5; o=cyl("spoke",0,0,0,.085,1.75,brass,wh,24); o.rotation_euler=(0,math.pi/2,a)
    for z in(-2.2,2.2): box("vh",RR-.1,RR+1.5,-1.1,.3,z-.55,z+.55,vd,.12)
    def keyV(f,t): q=lin(620,650,f)**2.2; put(hv,"rotation_euler",(0,0,math.radians(62*(1-q)+1.2*math.exp(-max(0,f-650)/3)*abs(math.sin((f-650)*1.2))*(f>=650))),t); put(wh,"rotation_euler",(math.pi/2,-3.6*ss(652,676,f),0),t)
    wh.rotation_mode="XZY"; KEYS.append(("V",keyV))
    # ================= SET C: lab in England, 2002
    use("C"); room(cream,lino); stC,wkC,fiC,pgC=copier(beige,True); obj("calendar",[(-1.85,6.93,4.6),(1.15,6.90,4.6),(1.15,6.97,8.9),(-1.85,6.97,8.9)],[(0,1,2,3)],pic("cal","calendar.jpg",.75,1.3,0,3),uv=lambda p:((p.x+1.85)/3,(p.z-4.6)/4.3)); cyl("nail",-.35,6.95,8.75,.07,.2,steel).rotation_euler[0]=math.pi/2
    fx0,fx1=5.2,13.2; box("fr1",fx0-.5,fx0,6.6,7.1,-9,10.1,wood,.05); box("fr2",fx1,fx1+.5,6.6,7.1,-9,10.1,wood,.05); box("fr3",fx0-.6,fx1+.6,6.55,7.1,10.1,10.8,wood,.05); box("d1",fx0,fx0+1,6.72,6.98,-9,10.1,wood,.04); box("d2",fx1-1,fx1,6.72,6.98,-9,10.1,wood,.04); box("d3",fx0+1,fx1-1,6.72,6.98,8.9,10.1,wood,.04); box("d4",fx0+1,fx1-1,6.72,6.98,-9,-2.2,wood,.04)
    cyl("knob",fx0+.5,6.45,-.9,.3,.35,brass,bev=.1).rotation_euler[0]=math.pi/2
    wl=[o for o in bpy.data.objects if o.name.startswith("wall") and TAG.get(o)=="C"][0]; wl.data.clear_geometry(); wl.data.from_pydata([(-40,7,-9.1),(fx0,7,-9.1),(fx0,7,26),(-40,7,26),(fx1,7,-9.1),(40,7,-9.1),(40,7,26),(fx1,7,26),(fx0,7,10.5),(fx1,7,10.5)],[],[(0,1,2,3),(4,5,6,7),(8,9,7,2)])
    fg=bpy.data.materials.new("frost"); fg.use_nodes=True; t=fg.node_tree; t.nodes.clear(); a_=t.nodes.new("ShaderNodeBsdfRefraction"); a_.inputs["Roughness"].default_value=.29; a_.inputs["IOR"].default_value=1.45; a_.inputs[0].default_value=(.86,.93,.92,1); b_=t.nodes.new("ShaderNodeBsdfGlossy"); b_.inputs["Roughness"].default_value=.3; m_=t.nodes.new("ShaderNodeMixShader"); m_.inputs[0].default_value=.07; t.links.new(a_.outputs[0],m_.inputs[1]); t.links.new(b_.outputs[0],m_.inputs[2]); t.links.new(m_.outputs[0],t.nodes.new("ShaderNodeOutputMaterial").inputs[0])
    nt=t.nodes.new("ShaderNodeTexNoise"); nt.inputs["Scale"].default_value=5; nt.inputs["Detail"].default_value=2; bt=t.nodes.new("ShaderNodeBump"); bt.inputs["Strength"].default_value=.5; bt.inputs["Distance"].default_value=.05; t.links.new(t.nodes.new("ShaderNodeTexCoord").outputs["Object"],nt.inputs["Vector"]); t.links.new(nt.outputs[0],bt.inputs["Height"]); t.links.new(bt.outputs[0],a_.inputs["Normal"])
    obj("frosted",[(fx0+1,6.85,-2.2),(fx1-1,6.85,-2.2),(fx1-1,6.85,8.9),(fx0+1,6.85,8.9)],[(0,1,2,3)],fg); corr,_=emit("corridor",(1,.84,.60),.55); obj("corridor",[(-4,18,-9),(28,18,-9),(28,18,14),(-4,18,14)],[(0,1,2,3)],corr); cl_,_=emit("corrlamp",(1,.88,.66),2.6); obj("corrlamp",[(7,17.5,2),(17,17.5,2),(17,17.5,9),(7,17.5,9)],[(0,1,2,3)],cl_)
    pv,pf=[],[]       # the scientist: nobody real, only a shape behind the glass; rounded parts melted together
    def limb(a,b,ra,rb,sy=1,n=20,m=10):
        a,b=V(a),V(b); q=(b-a).to_track_quat("Z","X") if (b-a).length>1e-4 else V((0,0,1)).to_track_quat("Z","X"); k0=len(pv); L_=(b-a).length
        for r_ in range(2*m+2):
            t_=(r_ if r_<=m else r_-1)/(2*m)*math.pi; lo_=r_<=m; rr=ra if lo_ else rb; c_=V((0,0,0 if lo_ else L_))-V((0,0,rr*math.cos(t_)))
            for h in range(n): p=q@(c_+V((rr*math.sin(t_)*math.cos(h*2*math.pi/n),rr*math.sin(t_)*math.sin(h*2*math.pi/n),0))); pv.append((a.x+p.x,(a.y+p.y)*sy,a.z+p.z))
        for r_ in range(2*m+1):
            for h in range(n): pf.append((k0+r_*n+h,k0+r_*n+(h+1)%n,k0+(r_+1)*n+(h+1)%n,k0+(r_+1)*n+h))
    man=empty("person",(0,0,0))
    def part(name,m,vox=.10,it=6):       # melt the limbs made so far into one piece of clothing, skin or hair
        o=obj(name,[tuple(p) for p in pv],list(pf),m,par=man,smooth=True); q=o.modifiers.new("r","REMESH"); q.mode="VOXEL"; q.voxel_size=vox; q.use_smooth_shade=True; q=o.modifiers.new("s","SMOOTH"); q.iterations=it; pv.clear(); pf.clear(); return o
    skin=mat("skinb",(.42,.25,.17),.55); limb((0,-.06,6.60),(0,0,7.10),.66,.78); limb((0,0,5.4),(0,0,6.3),.52,.48); limb((0,-.72,6.85),(0,-.80,6.72),.13,.16)
    for k in(-1,1): limb((k*.74,.05,6.8),(k*.80,.05,7.0),.13,.13)
    part("head",skin,.07,4); limb((0,.18,7.2),(0,.2,7.5),.86,.68); limb((-.35,-.12,7.62),(.3,-.12,7.75),.42,.34); part("hair",mat("hair",(.035,.022,.015),.6),.07,3)
    limb((-.95,0,5.0),(.95,0,5.0),.50,.50,.8); limb((0,0,5.0),(0,0,5.35),.9,.55,.6); limb((0,0,4.3),(0,0,1.6),1.30,1.05,.62); limb((0,0,1.6),(0,0,-3.2),1.05,1.45,.62)
    arms=(((-1.42,0,4.85),(-1.85,.1,2.5),(-1.7,-.5,.4)),((1.42,0,4.85),(2.2,-.2,3.1),(1.72,-.8,5.2)))
    for a_,b_,c_ in arms: limb(a_,b_,.48,.37); limb(b_,c_,.36,.28)
    part("labcoat",mat("labcoat",(.62,.63,.62),.8))
    for a_,b_,c_ in arms: limb(c_,(c_[0],c_[1]-.1,c_[2]+(.45 if c_[2]>3 else -.55)),.24,.20)
    part("hands",skin,.07,3); limb((0,-.62,4.6),(0,-.72,3.1),.13,.20); part("tie",mat("tie",(.05,.09,.25),.7),.06,1)
    for k in(-1,1): limb((k*.62,0,-2.6),(k*.68,0,-7.6),.62,.42)
    part("trousers",mat("trousers",(.06,.065,.08),.9))
    o=light("corrfront","AREA",(-1.2,-2.1,7.6),(0,0,4.9),420,(1,.93,.82),1.6,man); o.visible_transmission=False; o.visible_glossy=False
    hn=obj("heldnote",[(.55,-1.25,5.75),(2.55,-1.25,5.75),(2.55,-1.25,6.60),(.55,-1.25,6.60)],[(0,1,2,3)],pic("hn","note_xx_front.jpg",.8,1.3,.35),par=man,uv=lambda p:((p.x-.55)/2,(p.z-5.75)/.85)); hn.rotation_euler[1]=.12; text("LAB",9.2,6.80,7.6,1.5,mat("sign",(.02,.03,.03),.5)).rotation_euler[0]=math.pi/2
    light("ck","AREA",(-4,-3,6),(0,0,0),85,(1,.84,.60),2); light("cw","AREA",(-2,0,13),(1,7,5),520,(1,.84,.60),4); light("cf","AREA",(5,-4,4),(0,0,0),26,(.7,.82,1),3); light("cspot","SPOT",(-1.2,-1.2,5.2),(0,.05,0),520,(1,.90,.74),.25,spot_size=math.radians(26),spot_blend=.85)
    model("steel_frame_shelves_01",(-10.5,4.3,-9.05)); model(BOOKS,(-15.1,4.2,3.85),lo=.3,hi=1.2); model(BOOKS,(-15.1,4.2,-.43),lo=1.3,hi=2.2); model("cardboard_box_01",(-10.2,4.3,8.1),.1,9)
    xm,xP,_=notemat("note_xx_front.jpg","note_xx_back.jpg","note_xx_front_rings.png","note_xx_back_rings.png"); xn,xk=paper("xnote",1.56,.66,xm,nshape,60,26); xk[0].value=1; HC=788
    def keyC(f,t):
        r=lin(HC,HC+1.5,f); p=.62+.38*math.cos((f-HC)*2*math.pi/16) if r>.5 else 1; sh_=math.exp(-max(0,f-HC)/5)*math.sin((f-HC)*2.4)*(f>=HC); lx=mix(-1.9,-.86,lin(756,HC,f)**1.15) if f<=HC else -.86-.16*math.exp(-(f-HC)/8)*abs(math.sin((f-HC)*.45)); stC(t,lx,r,p); q=lin(HC,HC+9,f)
        put(xn,"location",org_c+V((.012*sh_,.05,.012+.16*4*q*(1-q)*.6)),t); put(xn,"rotation_euler",(0,0,math.radians(5)+.02*sh_),t); put(xk[4],"value",1.1*math.sin(math.pi*q)+.7*math.sin(math.pi*lin(798,810,f)),t)
        g=lin(700,742,f); put(man,"location",org_c+V((mix(16.5,8.0,g**.9),mix(11.0,9.2,ss(.3,1,g)),-1.1+.13*abs(math.sin(f*.28))*(1-ss(.85,1,g)))),t); put(man,"rotation_euler",(0,.03*math.sin(f*.28)*(1-g),.9*(1-ss(.6,1,g))),t)
    org_c=org[0].copy(); KEYS.append(("C",keyC))
    for o in wkC: SHOW[o]=lambda f:f>HC
    for o in fiC: SHOW[o]=lambda f:False
    for i,o in enumerate(pgC): SHOW[o]=lambda f,i=i:f<=HC and (f//4)%4>=i
    # ================= SET R: notes on a desk
    use("R"); obj("table",[(-9,-6,0),(9,-6,0),(9,22,0),(-9,22,0)],[(0,1,2,3)],wood,uv=lambda p:(p.y/15,p.x/15)); ROW=[]
    for i,(k,x,y,a) in enumerate((("xx",0,0,2),("eu",.08,.95,-3),("gb",-.06,1.92,2.5),("us",.05,2.9,-2),("eu",-.08,3.85,3),("xx",.06,4.8,-2.5),("gb",-.04,5.75,2),("us",.05,6.7,-3),("eu",-.05,7.65,2),("xx",.04,8.6,-2))):
        fr="back" if k=="us" else "front"; m,pw_,fd=notemat(f"note_{k}_{fr}.jpg",None,f"note_{k}_{fr}_rings.png",None); o,ks=paper("row%d"%i,1.56,.66,m,nshape,48,22); ks[0].value=1+.3*(i%3); o.location=org[0]+V((x,y,.008)); o.rotation_euler[2]=math.radians(a); ROW.append((o,pw_,fd))
    m,fP,fD=notemat("note_gb_front.jpg",None,"note_gb_front_rings.png",None); fn_,ks=paper("fadenote",1.56,.66,m,nshape,60,26); ks[0].value=1; fn_.location=org[0]+V((4.5,.5,.008)); fn_.rotation_euler[2]=math.radians(-4)
    model("magnifying_glass_01",(1.14,-.66,.14),math.radians(38),4.6,-math.pi/2); model("stationery_supplies_pen_blue",(1.35,1.6,.02),1.2,9); model("stationery_supplies_pencil_old",(-1.2,2.7,-.7),1.9,9); model("stationery_supplies_pen_red",(5.7,1.3,.05),.5,9)
    light("rk","AREA",(-4,3,5),(0,2,0),210,(1,.88,.70),1.6); light("rf","AREA",(5,-3,5),(0,2,0),90,(.68,.82,1),3); light("rk2","AREA",(2.5,1.5,4),(4.5,.5,0),70,(1,.9,.74),1.2); blinds((-7,8,7),(0,3,0),2600,(1,.80,.54),14)
    on=(876,890,909,925,935,944,951,958,962,966)
    def keyR(f,t):
        for (o,pw_,fd),h in zip(ROW,on): put(pw_,"default_value",3.2*ss(h-4,h+3,f),t)
        put(fD,"default_value",ss(990,1012,f),t); put(fP,"default_value",3.2*ss(1008,1018,f),t)
    KEYS.append(("R",keyR))
    # ================= cameras, one per shot
    PTS={}
    def cam(i,lens,fst,fn):
        nme,f0,_=SHOTS[i]; f1=SHOTS[i+1][1]-1 if i+1<len(SHOTS) else N; cd=bpy.data.cameras.new(nme); o=bpy.data.objects.new("cam_"+nme,cd); col.objects.link(o); cd.sensor_fit="HORIZONTAL"; cd.sensor_width=24; cd.lens=lens; cd.clip_start=.02; cd.clip_end=400; cd.dof.use_dof=True; cd.dof.aperture_fstop=fst; off=V(OFF[SHOTS[i][2][0]])
        for f in range(f0,f1+1):
            r=fn((f-f0)/max(1,f1-f0),f); loc,aim=V(r[0]),V(r[1]); foc=V(r[2]) if len(r)>2 and r[2] else aim; rot=(aim-loc).to_track_quat("-Z","Y").to_matrix()
            if len(r)>3: rot=rot@Matrix.Rotation(r[3],3,"Z")
            e_=rot.to_euler("XYZ",o.rotation_euler); put(o,"location",loc+off,f); put(o,"rotation_euler",e_,f); put(cd.dof,"focus_distance",(foc-loc).length,f)
        mk=S.timeline_markers.new(nme,frame=f0); mk.camera=o; return o
    le3=lambda a,b,q:V(a).lerp(V(b),q); kick=lambda f,h:.03*math.exp(-(f-h)/5)*math.sin((f-h)*2.4) if f>=h else 0; sm=lambda q:ss(0,1,q)
    jump=lambda f:(lambda a:4*a*(1-a))(lin(HIT2,LAND,f))
    c0=cam(0,44,1.0,lambda q,f:(le3((-1.50,-1.95,1.50),(-1.22,-1.92,1.36),q)+V((0,0,kick(f,HIT))),(.03,.20,.10),(0,0,0)))
    cam(1,42,1.6,lambda q,f:(le3((-.25,-1.75,3.9),(-.10,-1.30,3.7),q),(0,-.12,0)))
    cam(2,42,1.3,lambda q,f:(le3((1.60,-2.40,1.85),(1.30,-2.50,1.95),q),(.0,.16,.05)))
    cam(3,38,1.0,lambda q,f:(le3((1.75,-2.30,1.15),(1.45,-2.45,1.30),q)+V((0,0,kick(f,HIT2))),V((-.16,.15,.10))+V((0,0,.50*jump(f))),(0,0,.1+.8*jump(f))))
    cam(4,37,.8,lambda q,f:(le3((-1.55,-1.95,.72),(-.25,-2.15,1.0),sm(q)),le3((-.60,.08,.06),(.02,.08,.03),sm(q)),le3((-.72,-.1,.05),(0,-.1,.03),q)))
    cam(5,50,.9,lambda q,f:(le3((.22,-1.10,1.75),(.05,-.72,1.45),q),(.045,-.05,0)))
    cam(6,26,2.5,lambda q,f:(le3((.30,-.45,-1.75),(.12,-.25,-1.55),q),(.03,0,0),None,.10))
    FR=FIVE[0]
    cam(7,50,2.2,lambda q,f:(le3((1.2,-15.5,15.5),(FR[0]+.7,-6.0,9.2),ss(.28,.85,q)),le3((.0,1.0,0),(FR[0]+.35,2.35,.2),ss(.28,.85,q)),None,-.05*(1-q)))
    cam(8,42,1.0,lambda q,f:(le3((-1.55,-2.35,1.25),(-.55,-2.65,1.45),sm(q)),(.05,.15,.05)))
    cam(9,42,1.0,lambda q,f:(le3((1.10,-2.35,1.55),(.75,-2.15,1.75),q),V((.03,.10,.06))+V((0,0,.45*(lambda b:4*b*(1-b))(lin(448,466,f)))),(0,0,.05)))
    CL=V((-.365,-.24,.02))
    cam(10,50,.9,lambda q,f:(le3((.35,-1.55,3.1),CL+V((.05,-.42,.72)),ss(.05,.80,q)),le3((.03,-.05,0),CL,ss(.0,.62,q)),None,.03))
    cam(11,34,2.4,lambda q,f:(le3((-1.0,-4.4,17.0),(.5,-3.6,15.4),sm(q)),le3((-.1,-.3,0),(.1,-.1,0),q),None,.05*(1-2*q)))
    cam(12,30,4,lambda q,f:(le3((-4.5,-19.5,-1.6),(-2.2,-16.2,-1.0),sm(q)),le3((1.6,0,.6),(.1,0,.5),sm(q)),(0,-2,0)))
    cam(13,36,1.6,lambda q,f:(le3((-.6,-1.6,6.3),(2.6,-3.6,5.2),ss(.22,.85,q)),le3((-.35,7,6.6),(9.0,7,4.2),ss(.22,.85,q))))
    cam(14,46,1.0,lambda q,f:(le3((-1.25,-2.45,1.55),(-.75,-2.30,1.45),q)+V((0,0,kick(f,HC))),(.02,.18,.06),(0,0,.02)))
    def rowy(f): return .05+.95*ss(880,892,f)*1+.97*ss(899,911,f)+4.75*ss(926,966,f)
    cam(15,50,1.0,lambda q,f:(lambda y,z_:((.06-.12*z_,y-1.80+.75*z_,3.0-1.15*z_),(-.03-.20*z_,y+.05-.05*z_,0),None,.02))(rowy(f),ss(820,852,f)*(1-.45*ss(924,940,f))))
    cam(16,50,1.4,lambda q,f:(le3((4.55,-.75,2.75),(4.27,.02,.95),ss(.1,.95,q)),le3((4.5,.47,0),(4.265,.33,0),ss(.1,.9,q)),None,-.06))
    PC=V((.08,-.02,.03))
    cam(17,46,1.0,lambda q,f:(le3((.95,-2.55,2.25),PC+V((.05,-.80,1.02)),ss(.22,.74,q)),le3((.02,.10,.1),PC,ss(.10,.6,q))))
    cam(18,44,1.1,lambda q,f:(le3((-.75,-1.25,1.85),(-.45,-1.02,1.70),q)+V((0,0,kick(f,HIT3))),(.03,.07,.04),(0,0,.02)))
    cam(19,30,4,lambda q,f:(le3((6.2,-14.5,4.6),(4.9,-12.6,4.1),sm(q)),(.3,0,-1.6),(0,-1,0)))
    cam(20,38,1.8,lambda q,f:(le3((1.05,-4.25,1.30),(.55,-3.55,.95),sm(q)),le3((-.1,.2,.75),(-.14,0,.28),ss(.25,.7,q)),(0,-1.0,.1)))
    S.camera=c0
    # ================= keys: every frame; at a cut the old and the new pose are held half a frame, so nothing smears
    first=[s_[1] for s_ in SHOTS]; sets={f:s_[2].split() for i,s_ in enumerate(SHOTS) for f in range(s_[1],SHOTS[i+1][1] if i+1<len(SHOTS) else N+1)}
    for tag,fn in KEYS:
        for f in range(1,N+1):
            if tag in sets[f]:
                fn(f,f)
                if f in first: fn(f,f-.49)
                if f+1 in first: fn(f,f+.49)
    for o,tag in TAG.items():
        sh_=SHOW.get(o); last=None
        for f in ([1]+first[1:] if not sh_ else range(1,N+1)):
            h=not(tag in sets[f] and (sh_ is None or sh_(f)))
            if h!=last:
                if last is not None: o.hide_render=o.hide_viewport=last; o.keyframe_insert("hide_render",frame=f-1); o.keyframe_insert("hide_viewport",frame=f-1)
                o.hide_render=o.hide_viewport=h; o.keyframe_insert("hide_render",frame=f); o.keyframe_insert("hide_viewport",frame=f); last=h
    S.frame_set(1); return S
