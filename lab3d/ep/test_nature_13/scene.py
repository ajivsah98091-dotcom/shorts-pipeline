"""TEST, not an episode: two shots of 10k story 13 in the normal look (NEW=0) and with the nature techniques (NEW=1).
0.0-4.6 under water (the hook), 4.6-7.6 canoe on the open sea in the morning."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
NEW=os.environ.get("NEW","1")=="1"; END=7.6; B1=200; SEA=[(0,4.6)]; TOP=[(4.6,8)]; q_=random.Random(3)
# ---------- tools for nature (go to lib3d.py if the test is good) ----------
def nodes(m): return m.node_tree.nodes,m.node_tree.links.new
def animated(node,sock,speed):
    s=node.inputs[sock]; s.default_value=0; s.keyframe_insert("default_value",frame=1); s.default_value=speed*END; s.keyframe_insert("default_value",frame=fr(END)+1)
def linear_nodes(nt):
    if nt.animation_data and nt.animation_data.action:
        for fc in fcurves(nt):
            for k in fc.keyframe_points: k.interpolation="LINEAR"
def rockmat(name,c1,c2,moss=None,scale=2.2,bumpd=.05,m_amt=.55):
    """procedural rock: two colours in layers and spots, moss on everything that looks up"""
    m=mat(name,c1,.9); N,L=nodes(m); b=N["Principled BSDF"]; tc=N.new("ShaderNodeNewGeometry"); a=N.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value=scale; a.inputs["Detail"].default_value=12; a.inputs["Roughness"].default_value=.68; L(tc.outputs["Position"],a.inputs["Vector"])
    r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*c1,1); L(a.outputs[0],r.inputs[0]); col=r.outputs[0]
    if moss:
        sp=N.new("ShaderNodeSeparateXYZ"); L(tc.outputs["Normal"],sp.inputs[0]); ad=N.new("ShaderNodeMath"); ad.operation="ADD"; L(sp.outputs[2],ad.inputs[0]); n2=N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=scale*2.3; n2.inputs["Detail"].default_value=8; L(tc.outputs["Position"],n2.inputs["Vector"]); L(n2.outputs[0],ad.inputs[1])
        mr=N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=1.45-m_amt; mr.inputs["From Max"].default_value=1.65-m_amt; L(ad.outputs[0],mr.inputs["Value"]); mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; L(mr.outputs[0],mx.inputs[0]); L(col,mx.inputs[6]); mx.inputs[7].default_value=(*moss,1); col=mx.outputs[2]
    L(col,b.inputs["Base Color"]); bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.9; bp.inputs["Distance"].default_value=bumpd; L(a.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); M[name]=m; return m
def depth(m,col,k,caustic=0,floor=None):
    """colour of the distance (water or mist) by camera distance, very cheap; caustic = dancing light on everything that looks up"""
    N,L=nodes(m); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); src=out.inputs[0].links[0].from_socket; cd=N.new("ShaderNodeCameraData")
    if caustic:
        b=next((n for n in N if n.type=="BSDF_PRINCIPLED"),None); ge=N.new("ShaderNodeNewGeometry"); no=N.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=1.3; L(ge.outputs["Position"],no.inputs["Vector"]); mv=N.new("ShaderNodeMix"); mv.data_type="VECTOR"; mv.inputs[0].default_value=.16; L(ge.outputs["Position"],mv.inputs[4]); L(no.outputs["Color"],mv.inputs[5])
        vo=N.new("ShaderNodeTexVoronoi"); vo.voronoi_dimensions="4D"; vo.feature="F1"; vo.inputs["Scale"].default_value=2.1; fl=N.new("ShaderNodeMapping"); fl.inputs["Scale"].default_value=(1,1,.25); L(mv.outputs[1],fl.inputs[0]); L(fl.outputs[0],vo.inputs["Vector"]); animated(vo,"W",.55)
        p=N.new("ShaderNodeMath"); p.operation="POWER"; p.inputs[1].default_value=3.2; mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=1.55; L(vo.outputs["Distance"],mu.inputs[0]); L(mu.outputs[0],p.inputs[0]); sp=N.new("ShaderNodeSeparateXYZ"); L(ge.outputs["Normal"],sp.inputs[0]); up=N.new("ShaderNodeMapRange"); up.inputs["From Min"].default_value=-.35; L(sp.outputs[2],up.inputs["Value"])
        s=N.new("ShaderNodeMath"); s.operation="MULTIPLY"; L(p.outputs[0],s.inputs[0]); L(up.outputs[0],s.inputs[1]); s2=N.new("ShaderNodeMath"); s2.operation="MULTIPLY"; s2.inputs[1].default_value=caustic; L(s.outputs[0],s2.inputs[0]); e=N.new("ShaderNodeEmission"); L(s2.outputs[0],e.inputs[1])
        if b and b.inputs["Base Color"].links: L(b.inputs["Base Color"].links[0].from_socket,e.inputs[0])
        elif b: e.inputs[0].default_value=b.inputs["Base Color"].default_value
        ad=N.new("ShaderNodeAddShader"); L(src,ad.inputs[0]); L(e.outputs[0],ad.inputs[1]); src=ad.outputs[0]; linear_nodes(m.node_tree)
    f=N.new("ShaderNodeMath"); f.operation="MULTIPLY"; f.inputs[1].default_value=-k; L(cd.outputs["View Distance"],f.inputs[0]); x=N.new("ShaderNodeMath"); x.operation="EXPONENT"; L(f.outputs[0],x.inputs[0]); o=N.new("ShaderNodeMath"); o.operation="SUBTRACT"; o.inputs[0].default_value=1; L(x.outputs[0],o.inputs[1]); fac=o.outputs[0]
    if floor:   # mist lies low: full below floor[0], gone above floor[1]
        ge2=N.new("ShaderNodeNewGeometry"); s3=N.new("ShaderNodeSeparateXYZ"); L(ge2.outputs["Position"],s3.inputs[0]); mr=N.new("ShaderNodeMapRange"); mr.interpolation_type="SMOOTHSTEP"; mr.inputs["From Min"].default_value=floor[0]; mr.inputs["From Max"].default_value=floor[1]; mr.inputs["To Min"].default_value=1; mr.inputs["To Max"].default_value=floor[2]; L(s3.outputs[2],mr.inputs["Value"]); mm=N.new("ShaderNodeMath"); mm.operation="MULTIPLY"; L(fac,mm.inputs[0]); L(mr.outputs[0],mm.inputs[1]); fac=mm.outputs[0]
    em=N.new("ShaderNodeEmission"); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=1; ms=N.new("ShaderNodeMixShader"); L(fac,ms.inputs[0]); L(src,ms.inputs[1]); L(em.outputs[0],ms.inputs[2]); L(ms.outputs[0],out.inputs[0])
def terrain(name,cx,cy,w,d,n,h,m):
    from mathutils import noise
    v=[(cx-w/2+w*i/n,cy-d/2+d*j/n,h(cx-w/2+w*i/n,cy-d/2+d*j/n,noise)) for j in range(n+1) for i in range(n+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),m); smooth(o); return o
def blades(name,spots,m,seg=6,w=.03,sway=.12):
    """many swaying ribbons in one mesh; shape keys make them move"""
    rows=[];f=[]
    for x,y,z,h,a,ph in spots:
        b=len(rows)
        for k in range(seg+1):
            t=k/seg; ww=w*(1-t)**.6+.002
            for s in(-1,1): rows.append((x+s*ww*math.cos(a),y+s*ww*math.sin(a),z+h*t,t,a,ph,h))
        for k in range(seg): c=b+2*k; f.append((c,c+1,c+3,c+2))
    pos=lambda P:[(x+sway*h*t**1.6*math.sin(ph+P+t*2.2),y+sway*.5*h*t**1.6*math.cos(ph+P*1.0+t),z) for x,y,z,t,a,ph,h in rows]
    me=bpy.data.meshes.new(name); me.from_pydata(pos(0),[],f); o=link(bpy.data.objects.new(name,me),m); smooth(o); o.shape_key_add(name="b")
    for i,P in enumerate((math.pi/2,math.pi,1.5*math.pi)):
        k=o.shape_key_add(name="s%d"%i); [setattr(d,"co",c) for d,c in zip(k.data,pos(P))]
        for j in range(0,int(END/1.0)+3): k.value=1.0 if j%4==i+1 else 0; k.keyframe_insert("value",frame=1+j*1.0*FPS)
    return o
# ========== SHOT 1: under water ==========
if NEW: rockmat("stone",(.62,.47,.27),(.27,.18,.10),(.07,.16,.04),1.9,.06,.42); rockmat("sandr",(.52,.42,.25),(.34,.27,.16),None,3.2,.02); rockmat("reef",(.34,.26,.22),(.13,.11,.12),(.42,.14,.20),1.6,.10,.60)
else: bump(m_("stone",(.56,.52,.44),.9),14,.5,.02); bump(m_("sandr",(.78,.68,.46),.95),50,.3); bump(m_("reef",(.30,.24,.22),.9),6,.6,.05)
m_("kelp",(.12,.30,.05),.5,**({"Subsurface_Weight":.55,"Transmission_Weight":.0} if NEW else {})); m_("coral",(.85,.22,.14),.6,**({"Subsurface_Weight":.5} if NEW else {})); m_("coral2",(.80,.45,.10),.6,**({"Subsurface_Weight":.5} if NEW else {})); m_("fishm",(1.0,.40,.02),.3,Coat_Weight=.6); m_("fishw",(.92,.90,.85),.3)
m_("hull",(.10,.05,.02),.6); m_("hull2",(.16,.07,.025),.55); m_("ray",(1,1,1),1); m_("sandb",(.80,.66,.42),.95)
def ground(x,y,N): return (.10*N.noise((x*.35,y*.35,1))+.05*N.noise((x*.9,y*.9,2))+(.022*math.sin((y+.35*N.noise((x*.7,y*.7,5)))*9+x*.8) if NEW else 0)) -(.10 if math.hypot(x,y)<1.0 else 0)*max(0,1-math.hypot(x,y))
gr=terrain("gr",0,6,36,30,240 if NEW else 60,ground,"sandr"); visible(gr,SEA)
def wheel(name,R0=1.32,r0=.27,T=.40,n=160,k=26):
    P=[]   # closed profile from the hole over the front to the rim and back
    for i in range(k): u=i/(k-1); P.append((r0+(R0-r0)*u,-T/2*(1-.45*u**2)*(1 if 0<i<k-1 else .72)))
    P+=[(R0+.03,-.08),(R0+.045,0),(R0+.03,.08)]+[(r,-y) for r,y in P[::-1]]+[(r0-.02,.06),(r0-.025,0),(r0-.02,-.06)]
    m=len(P); v=[(r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n)) for i in range(n) for r,y in P]; f=[(i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j) for i in range(n) for j in range(m)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),"stone"); smooth(o)
    t=bpy.data.textures.new("cw","CLOUDS"); t.noise_scale=.55; t.noise_depth=4 if NEW else 1; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=.16 if NEW else .07; d.mid_level=.5
    if NEW: t2=bpy.data.textures.new("cw2","VORONOI"); t2.noise_scale=.22; d2=o.modifiers.new("d2","DISPLACE"); d2.texture=t2; d2.strength=.035
    return o
ST=wheel("STONE"); visible(ST,SEA); keys(ST,"location",[(0,(0,0,3.05)),(1.1,(0,0,1.18))],kind="QUAD")
for fc in fcurves(ST):
    for k in fc.keyframe_points: k.easing="EASE_IN"
for t,z in((1.1,1.18),(1.25,1.24),(1.42,1.18)): ST.location=(0,0,z); ST.keyframe_insert("location",frame=fr(t))
keys(ST,"rotation_euler",[(0,(.10,.45,-.25)),(1.1,(0,.0,-.20)),(1.5,(-.10,.05,-.20)),(2.0,(-.07,.04,-.20)),(4.6,(-.07,.04,-.20))])
def dust(name,n,v,r,t0,t1,life,r0,g): return jet(name,(0,-.05,.10),(0,0,v),1.5 if n>500 else .9,n,r,t0,t1,SEA,life=life,r0=r0,floor=-.3,stretch=1.0,seed=3,g=g,m="sandr")
dust("D1",9000 if NEW else 700,.55,.007 if NEW else .024,1.08,1.34,2.6,1.0,.9)
for i,(x,y,s) in enumerate(((-2.7,3.2,1.2),(2.9,3.8,1.5),(-4.4,6.5,2.2),(4.8,8,2.6),(.6,9.5,1.6),(-1.6,6.2,.8),(1.9,1.6,.42),(-1.75,1.0,.34))):
    o=ball("rf",(x,y,-.05*s),.75*s,"reef",(1.15,.9,.85),48 if NEW else 20); t=bpy.data.textures.new("rf%d"%i,"CLOUDS"); t.noise_scale=.45*s; t.noise_depth=5 if NEW else 1; d=o.modifiers.new("d","DISPLACE"); d.texture=t; d.strength=(.75 if NEW else .35)*s; d.texture_coords="GLOBAL"; visible(o,SEA)
    if NEW: su=o.modifiers.new("s","SUBSURF"); su.levels=0; su.render_levels=1; o.modifiers.move(1,0)
def coral(x,y,s,m,seed):
    r=random.Random(seed); e=[]
    def br(p,d,l,w,k):
        q=p+d*l; e.append(curve("cr",[tuple(p),tuple((p+q)/2+Vector((r.uniform(-.1,.1)*l,0,0))),tuple(q)],w,m))
        if k: [br(q,(d+Vector((r.uniform(-.8,.8),r.uniform(-.6,.6),r.uniform(0,.4)))).normalized(),l*.74,w*.74,k-1) for _ in range(3 if NEW else 2)]
    br(Vector((x,y,-.05)),Vector((0,0,1)),.22*s,.030*s,3 if NEW else 2); [visible(o,SEA) for o in e]
for a in((-1.55,-.10,1.0,"coral",1),(1.70,.15,1.15,"coral2",2),(-2.3,1.7,1.5,"coral2",3),(2.45,2.0,1.4,"coral",4)): coral(*a)
sp=[(x,y,-.06,q_.uniform(.35,1.0)*(1.6 if y>2 else .75),q_.uniform(0,6.3),q_.uniform(0,6.3)) for x,y in[(q_.uniform(-6,6),q_.uniform(-.6,9)) for _ in range(5200 if NEW else 130)] if math.hypot(x,y)>1.55 and (abs(x)>1.45 or y>1.9) and (not NEW or math.sin(x*1.3+1)*math.cos(y*1.1)>.05)]
kb=blades("kelp",sp,"kelp",w=.020 if NEW else .045); visible(kb,SEA)
def fish(name,s,path,spans,m="fishm"):
    e=empty(name); b=ball("fb",(0,0,0),.13,m,(1.5,.42,.85),32); tl=empty("tl",(-.17,0,0)); parent([plate("ft",[[(0,0),(-.15,.11),(-.10,0),(-.15,-.11)]],.014,m,(0,0,0),.003,rot=(math.pi/2,0,0))],tl); parent([b,tl,lathe("fs",[(.112,-.018),(.116,0),(.112,.018)],"fishw",rot=(0,math.pi/2,0),sy=.45),plate("fd",[[(-.08,0),(-.02,.08),(.07,.02),(.08,0)]],.012,m,(0,0,.095),.003,rot=(math.pi/2,0,0))]+[ball("fe",(.115,sg*.043,.03),.017,"ink",seg=12) for sg in(-1,1)],e); e.scale=(s,)*3
    keys(e,"location",[(t,p) for t,p,_ in path],kind="BEZIER"); keys(e,"rotation_euler",[(t,(0,0,a)) for t,_,a in path])
    for f in range(1,fr(4.7),3): tl.rotation_euler[2]=.5*math.sin(f*1.1); tl.keyframe_insert("rotation_euler",index=2,frame=f)
    visible(e,spans); return e
fish("F1",1.05,[(0,(1.5,1.6,1.5),2.6),(1.9,(.75,1.05,1.22),2.9),(2.5,(.08,.75,1.18),-1.75),(3.3,(-.02,-.42,1.17),-1.55),(4.0,(-.35,-.85,1.30),-2.4),(4.6,(-.9,-.95,1.5),3.0)],SEA)
if NEW:   # a small shoal far away
    for i in range(26): x0=q_.uniform(-1,1.5); y0=q_.uniform(4,6); z0=q_.uniform(2.2,3.3); fish("fs",.55,[(0,(x0+2.2,y0,z0),3.1),(4.6,(x0-2.4,y0,z0+.3),3.1)],SEA,"fishw")
def seaworld():
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links.new; bg=N["Background"]; tc=N.new("ShaderNodeTexCoord"); s=N.new("ShaderNodeSeparateXYZ"); L(tc.outputs["Generated"],s.inputs[0]); r=N.new("ShaderNodeValToRGB"); L(s.outputs[2],r.inputs[0]); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[0].color=(.010,.16,.27,1) if NEW else (.02,.26,.42,1); r.color_ramp.elements[1].position=.62; r.color_ramp.elements[1].color=(.35,.86,.92,1) if NEW else (.10,.55,.75,1)
    sk=N.new("ShaderNodeValToRGB"); L(s.outputs[2],sk.inputs[0]); sk.color_ramp.elements[0].position=.02; sk.color_ramp.elements[0].color=(1.0,.60,.30,1) if NEW else (.62,.80,1,1); sk.color_ramp.elements[1].position=.46; sk.color_ramp.elements[1].color=(.10,.30,.62,1) if NEW else (.30,.58,.95,1)
    mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; L(r.outputs[0],mx.inputs[6]); L(sk.outputs[0],mx.inputs[7]); L(mx.outputs[2],bg.inputs[0])
    for t,v,st in((0,0,.55 if NEW else .95),(4.6,1,1.0)): mx.inputs[0].default_value=v; mx.inputs[0].keyframe_insert("default_value",frame=fr(t)); bg.inputs[1].default_value=st; bg.inputs[1].keyframe_insert("default_value",frame=fr(t))
    const(nt)
seaworld()
# the surface seen from below, the boat, the light rays
def surfmat():
    m=bpy.data.materials.new("surf"); m.use_nodes=True; N,L=nodes(m); N.remove(N["Principled BSDF"]); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); e=N.new("ShaderNodeEmission"); g=N.new("ShaderNodeNewGeometry"); n=N.new("ShaderNodeTexNoise"); n.noise_dimensions="4D"; n.inputs["Scale"].default_value=.55 if NEW else .3; n.inputs["Detail"].default_value=6 if NEW else 1; n.inputs["Distortion"].default_value=.7 if NEW else 0; animated(n,"W",.5); L(g.outputs["Position"],n.inputs["Vector"]); r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.40; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(.05,.46,.58,1); r.color_ramp.elements[1].color=(.80,1.0,.98,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=.95 if NEW else 1.5; L(e.outputs[0],out.inputs[0]); linear_nodes(m.node_tree); M["surf"]=m
surfmat(); su=box("su",(0,8,6.2),(60,50,.02),"surf",0); su.visible_shadow=False; su.visible_diffuse=False; visible(su,SEA)
bt=empty("BT",(.55,2.6,6.05)); parent([lathe("bh",[(.02,-.30),(.26,-.24),(.40,-.05),(.44,.08)],"hull",sy=3.6,n=40),box("bo",(1.0,0,.0),(.14,2.4,.12),"hull",.05),box("bp",(.55,.5,.05),(1.0,.05,.05),"hull",.01),box("bp",(.55,-.5,.05),(1.0,.05,.05),"hull",.01)],bt); visible(bt,SEA); keys(bt,"rotation_euler",[(0,(.04,.05,.5)),(1.2,(-.04,-.05,.52)),(2.4,(.04,.05,.54)),(3.6,(-.04,-.04,.56)),(4.6,(.03,.03,.58))])
def raymat():
    m=bpy.data.materials.new("raym"); m.use_nodes=True; N,L=nodes(m); N.remove(N["Principled BSDF"]); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); t=N.new("ShaderNodeBsdfTransparent"); e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=(.62,.95,1,1); tc=N.new("ShaderNodeTexCoord"); s=N.new("ShaderNodeSeparateXYZ"); L(tc.outputs["UV"],s.inputs[0])
    ax=N.new("ShaderNodeMath"); ax.operation="PINGPONG"; ax.inputs[1].default_value=.5; L(s.outputs[0],ax.inputs[0]); mr=N.new("ShaderNodeMapRange"); mr.interpolation_type="SMOOTHSTEP"; mr.inputs["From Max"].default_value=.5; L(ax.outputs[0],mr.inputs["Value"]); mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; L(mr.outputs[0],mu.inputs[0]); L(s.outputs[1],mu.inputs[1]); m2=N.new("ShaderNodeMath"); m2.operation="MULTIPLY"; m2.inputs[1].default_value=.42 if NEW else .20; L(mu.outputs[0],m2.inputs[0]); L(m2.outputs[0],e.inputs[1]); a=N.new("ShaderNodeAddShader"); L(t.outputs[0],a.inputs[0]); L(e.outputs[0],a.inputs[1]); L(a.outputs[0],out.inputs[0]); M["raym"]=m
raymat()
for i in range(11 if NEW else 4):
    x=q_.uniform(-3.2,3.4); y=q_.uniform(1.6,5.5); w1=q_.uniform(.12,.35); w2=w1*2.6; h=6.2; dx=-1.7
    me=bpy.data.meshes.new("ry"); me.from_pydata([(x-w1,y,h),(x+w1,y,h),(x+dx+w2,y,0),(x+dx-w2,y,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[k],"uv",c) for k,c in enumerate(((0,1),(1,1),(1,0),(0,0)))]; o=link(bpy.data.objects.new("ry",me),"raym"); o.visible_shadow=False; o.visible_diffuse=False; visible(o,SEA); keys(o,"location",[(0,(0,0,0)),(2.3,(q_.uniform(-.35,.35),0,0)),(4.6,(0,0,0))])
# ========== SHOT 2: canoe on the open sea ==========
if NEW: rockmat("isle",(.15,.24,.07),(.20,.17,.13),(.07,.20,.035),.10,.6,.75); 
else: m_("isle",(.14,.36,.10),.9)
wm=mat("ocean",(.004,.10,.13) if NEW else (.02,.30,.46),.05 if NEW else .12); wm.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=.6; M["ocean"]=wm
if NEW:
    N,L=nodes(wm); b=N["Principled BSDF"]; g=N.new("ShaderNodeNewGeometry"); n=N.new("ShaderNodeTexNoise"); n.noise_dimensions="4D"; n.inputs["Scale"].default_value=2.4; n.inputs["Detail"].default_value=9; n.inputs["Roughness"].default_value=.62; L(g.outputs["Position"],n.inputs["Vector"]); animated(n,"W",.9); bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=.10; L(n.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); linear_nodes(wm.node_tree)
else: bump(wm,1.5,.5,.10)
def wave(x,y,t): return .20*math.sin(x*.55+t*1.5)+.13*math.sin(y*.8-x*.25+t*1.9+1)+.07*math.sin(x*1.7+y*1.1+t*2.7)+.035*math.sin(3.1*x-2.2*y+t*3.4)
def sea(n,amp):
    X=[(B1-26+52*i/n) for i in range(n+1)]; Y=[-9+70*(j/n)**1.9 for j in range(n+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    co_=lambda t:[(x,y,amp*wave(x-B1,y,t)*max(.15,1-y/60)) for y in Y for x in X]; me=bpy.data.meshes.new("sea"); me.from_pydata(co_(4.6),[],f); o=link(bpy.data.objects.new("sea",me),"ocean"); smooth(o); o.shape_key_add(name="b"); K=[4.6+.25*i for i in range(1,14)]
    for i,t in enumerate(K):
        k=o.shape_key_add(name="w%d"%i); [setattr(d,"co",c) for d,c in zip(k.data,co_(t))]
        for tt,v in((t-.25,0),(t,1),(t+.25,0)): k.value=v; k.keyframe_insert("value",frame=1+tt*FPS)
    for fc in fcurves(o.data.shape_keys):
        for k in fc.keyframe_points: k.interpolation="LINEAR"
    return o
A_=1.0 if NEW else .35; se=sea(190 if NEW else 60,A_); visible(se,TOP)
def hill(x,y,N):
    x-=B1+5.5; y-=(50.5 if NEW else 46); d=math.hypot(x/15,y/9); 
    if not NEW: return -1+7.5*max(0,1-d*d)
    r=0;a=1;f=.09
    for k in range(7): r+=a*(1-abs(N.noise((x*f+3,y*f,k*7.3))))**2; a*=.52; f*=2.05
    return -1.2+max(0,1-d**1.6)*(1.5+5.6*r)
hl=terrain("isle",B1+5.5,50.5 if NEW else 46,34,20,260 if NEW else 40,hill,"isle"); visible(hl,TOP)
def palm(x,y,z,s):
    P=[(x+.5*s*(k/8)**2,y,z+2.6*s*k/8) for k in range(9)]; o=[curve("pt",P,.05*s,"bark")]; top=Vector(P[-1])
    for i in range(11 if NEW else 6):
        a=i*2.4; L_=1.25*s; v=[];f=[]; n=16 if NEW else 5
        if NEW:   # every leaf gets its needles
            for k in range(n):
                t=k/n; c=top+Vector((math.cos(a),math.sin(a),0))*L_*t+Vector((0,0,.35*s*math.sin(t*2.6)-.75*s*t*t)); sd=Vector((-math.sin(a),math.cos(a),0)); 
                for sg in(-1,1): b=len(v); w=.36*s*math.sin(math.pi*min(1,t+.12))**.7; e=c+sd*sg*w+Vector((math.cos(a),math.sin(a),-.55))*w*.5; fw=Vector((math.cos(a),math.sin(a),0))*.035*s; v+=[tuple(c-fw),tuple(c+fw),tuple(e)]; f.append((b,b+1,b+2))
        else:
            for k in range(n+1): t=k/n; c=top+Vector((math.cos(a),math.sin(a),0))*L_*t+Vector((0,0,.3*s*math.sin(t*2.6)-.7*s*t*t)); w=.13*s*math.sin(math.pi*min(1,t*.9+.1)); v+=[(c.x-w*math.sin(a),c.y+w*math.cos(a),c.z),(c.x+w*math.sin(a),c.y-w*math.cos(a),c.z)]; f+=[(2*k-2,2*k-1,2*k+1,2*k)] if k else []
        me=bpy.data.meshes.new("pl"); me.from_pydata(v,[],f); o.append(link(bpy.data.objects.new("pl",me),"foli2"))
    [visible(q,TOP) for q in o]
for i in range(16 if NEW else 7): palm(B1-7.5+i*(1.35 if NEW else 3)+q_.uniform(-.3,.3),38.4+q_.uniform(-.6,1.2),.35,q_.uniform(.85,1.35))
bc=terrain("bc",B1+5.5,38.6,31,5,60,lambda x,y,N:.35-.16*abs(y-38.9)**1.5,"sandb"); visible(bc,TOP)
CN=empty("CN",(B1-.2,3.0,0)); parent([lathe("ch",[(.03,-.34),(.30,-.27),(.42,-.02),(.45,.16),(.41,.17),(.36,.02),(.26,-.18),(.03,-.22)],"hull2",sy=6.2,n=56),box("of",(-1.75,0,-.04),(.20,3.6,.18),"hull2",.08,4)]+[box("oa",(-.88,y,.18),(1.9,.07,.06),"wood1x",.015) for y in(-.9,.9)]+[curve("ms",[(0,.35,.1),(0,.35,3.5)],.045,"wood1x")],CN) if M.__setitem__("wood1x",mat("wood1x",(.42,.26,.12),.7)) is None else 0
v=[];f=[];n=14
for j in range(n+1):
    for i in range(n+1): a,b=i/n,j/n; wd=(1-b)*1.9; v.append((.04+a*wd*.25,.35-a*wd-.12*b,.95+2.5*b+.55*a*(1-b))); v[-1]=(v[-1][0]+.42*math.sin(math.pi*a)*math.sin(math.pi*(b*.85+.1)),v[-1][1],v[-1][2])
f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]; me=bpy.data.meshes.new("sail"); me.from_pydata(v,[],f); m_("sailm",(.80,.62,.36),.9,**({"Subsurface_Weight":.4} if NEW else {})); so=link(bpy.data.objects.new("sail",me),"sailm"); smooth(so); so.parent=CN
fabric_("clothr",(.55,.10,.06)); m_("skinb",(.20,.09,.045),.6); m_("hairb",(.015,.012,.012),.8)
for i,(y,a) in enumerate(((-1.35,.35),(1.45,-.1))):
    e=empty("pp",(0,y,.02)); parent([lathe("pt",[(.16,.0),(.19,.12),(.165,.32),(.20,.50),(.17,.60),(.07,.66),(.055,.72)],"skinb",sy=.7),lathe("pc",[(.215,-.02),(.22,.10),(.18,.16)],"clothr",sy=.95),ball("ph",(0,0,.84),.115,"skinb",(.92,1,1.12)),ball("pr",(0,-.02,.875),.12,"hairb",(1,1,1.0)),curve("ar",[(.19,0,.54),(.34,.10,.34),(.42,.30,.30)],.045,"skinb"),curve("ar",[(-.19,0,.54),(-.30,.10,.40),(.30,.28,.52)],.045,"skinb")],e); e.rotation_euler[2]=a; e.parent=CN
    pd=empty("pd",(.42,.30,.30)); parent([curve("pdl",[(0,0,.45),(0,0,-.75)],.022,"wood1x"),box("pdb",(0,0,-.92),(.03,.16,.42),"wood1x",.012)],pd); pd.parent=e
    for t in range(0,8): pd.rotation_euler[0]=.55 if t%2 else -.35; pd.keyframe_insert("rotation_euler",frame=1+(4.4+t*.5)*FPS)
visible(CN,TOP)
for f in range(fr(4.6),fr(END)+2,2): t=(f-1)/FPS; y=3.0+.55*(t-4.6); CN.location=(B1-.2,y,A_*wave(-.2,y,t)+.10); CN.rotation_euler=(A_*.55*(wave(-.2,y+1.2,t)-wave(-.2,y-1.2,t)),A_*-.35*(wave(.6,y,t)-wave(-1,y,t)),.12); [CN.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
# ---------- sound: every movement has its own ----------
snd("cloth",.10,.5,pitch=.45); snd("bubbles_run",.12,.9,dur=1.0,pitch=.7); snd("thud",1.1,1.7,pitch=.45); snd("stone",1.12,1.0,pitch=.5); snd("ground",1.12,1.2,pitch=.5); snd("sprinkle",1.35,.5,pitch=.5,dur=1.6); snd("stone",1.42,.5,pitch=.45); snd("bubbles",2.45,.8); snd("swim",2.6,.35,pitch=1.3); snd("bubbles",3.3,.6,pitch=1.2); snd("swim",3.7,.3,pitch=1.4); snd("creak",3.05,.3,pitch=.6)
for t in range(1,8):   # the paddle goes into the water once in every second
    T=4.4+t*.5
    if t%2 and T<END-.1: snd("splash",T,.7,pitch=.9)
snd("wave",5.0,.6,pitch=.8); snd("creak",5.35,.5,pitch=.7); snd("cloth",5.75,.6,pitch=.6); snd("seagull",6.3,.35); snd("wave",6.6,.6,pitch=.9); snd("creak",7.1,.4,pitch=.75)
# ---------- light ----------
light("SUN","s1",(-2.2,-2.6,8),(0,0,0),2.6 if NEW else 3.2,(.90,1,.94),SEA,angle=.04)
light("AREA","s1f",(-2.4,-3.2,2.6),(0,0,1.1),90 if NEW else 120,(1,.93,.82) if NEW else (.75,.95,1),SEA,shape="DISK",size=2)
if NEW: light("SUN","s2",(9,16,4.2),(0,0,0),4.2,(1,.56,.26),TOP,angle=.03); light("SUN","s2b",(-6,-8,6),(0,0,0),.9,(.6,.75,1),TOP,angle=.3)
else: light("SUN","s2",(-5,-7,8),(0,0,0),3.8,(1,.94,.84),TOP,angle=.03)
if NEW:
    for k in("stone","sandr","reef","kelp","coral","coral2","fishm","fishw","hull"): depth(M[k],(.012,.20,.32),.075,1.25 if k in("stone","sandr","reef") else .6)
    depth(M["isle"],(1.0,.60,.36),.012,0,(-.5,5.5,.45)); [depth(M[k],(1.0,.60,.36),.006,0) for k in("foli2","bark")]
    depth(M["ocean"],(.95,.62,.40),.0045,0)
box("scol",(0,0,-50),(1,1,1),"ink",0)
# ---------- camera ----------
shots([(0,(.30,-4.0,1.05),(.05,0,1.62),(.12,-3.65,.95),(.02,0,1.50)),(4.6,(B1+1.7,-4.6,1.35),(B1+.35,4,1.75),(B1+1.1,-4.0,1.15),(B1+.35,5,1.75))],END)
cut_holds([4.6]); S.render.resolution_x,S.render.resolution_y=720,1280
finish(END,{"A":(ST,(0,0,0))},exposure=.05)
