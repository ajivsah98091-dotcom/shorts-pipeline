"""nature3d: water, rock, mist, sky, grass for PLACES (tested on 2026-12-26 in lab3d/ep/test_nature_13, pictures in lab3d/jobs/test-nature-r1.jpg). After the two usual imports:  from nature3d import *
For the place only: people, hands and the object of the story stay in the simple look. One or two such places per video. Costs about 2 to 3 times the render time of a simple shot, still within the free machines.
rockmat(name,c1,c2,moss=None,scale,bump,moss amount)  rock, sand, earth with two colours and moss on top      terrain(name,cx,cy,w,d,n,h(x,y,noise),mat)  ground, hills (ridge = mountain height)
depth(M[k],colour,k,caustic=0,floor=None)  the colour of the distance: under water (.012,.20,.32),.075 with caustic 1.25; morning mist (1,.60,.36),.012,0,(low z, high z, rest). LAST step, once per material; objects of another shot need their own material.
blades(name,[(x,y,z,height,angle,phase)],mat,w=.02)  thousands of swaying blades: sea grass, reed, meadow      rays(spots,spans)  light rays under water      surface(z,spans)  the water surface seen from below
sea(name,cx,t0,t1,amp,mat) + ocean(name,colour)  a moving sea seen from above; wave(x,y,t) gives its height, so that a boat rides on it      sky([(t,horizon,top,strength),...])  colour of the sky, changes at a cut"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
LONG=62; q_=random.Random(3)
def nodes(m): return m.node_tree.nodes,m.node_tree.links.new
def animated(node,sock,speed):
    s=node.inputs[sock]; s.default_value=0; s.keyframe_insert("default_value",frame=1); s.default_value=speed*LONG; s.keyframe_insert("default_value",frame=fr(LONG)+1)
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
        for j in range(0,int(LONG)+3): k.value=1.0 if j%4==i+1 else 0; k.keyframe_insert("value",frame=1+j*1.0*FPS)
    return o
def surfmat():
    m=bpy.data.materials.new("surf"); m.use_nodes=True; N,L=nodes(m); N.remove(N["Principled BSDF"]); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); e=N.new("ShaderNodeEmission"); g=N.new("ShaderNodeNewGeometry"); n=N.new("ShaderNodeTexNoise"); n.noise_dimensions="4D"; n.inputs["Scale"].default_value=.55; n.inputs["Detail"].default_value=6; n.inputs["Distortion"].default_value=.7; animated(n,"W",.5); L(g.outputs["Position"],n.inputs["Vector"]); r=N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.40; r.color_ramp.elements[1].position=.62; r.color_ramp.elements[0].color=(.05,.46,.58,1); r.color_ramp.elements[1].color=(.80,1.0,.98,1); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=.95; L(e.outputs[0],out.inputs[0]); linear_nodes(m.node_tree); M["surf"]=m
def raymat():
    m=bpy.data.materials.new("raym"); m.use_nodes=True; N,L=nodes(m); N.remove(N["Principled BSDF"]); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); t=N.new("ShaderNodeBsdfTransparent"); e=N.new("ShaderNodeEmission"); e.inputs[0].default_value=(.62,.95,1,1); tc=N.new("ShaderNodeTexCoord"); s=N.new("ShaderNodeSeparateXYZ"); L(tc.outputs["UV"],s.inputs[0])
    ax=N.new("ShaderNodeMath"); ax.operation="PINGPONG"; ax.inputs[1].default_value=.5; L(s.outputs[0],ax.inputs[0]); mr=N.new("ShaderNodeMapRange"); mr.interpolation_type="SMOOTHSTEP"; mr.inputs["From Max"].default_value=.5; L(ax.outputs[0],mr.inputs["Value"]); mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; L(mr.outputs[0],mu.inputs[0]); tp=N.new("ShaderNodeMapRange"); tp.interpolation_type="SMOOTHSTEP"; tp.inputs["From Min"].default_value=1.0; tp.inputs["From Max"].default_value=.68; L(s.outputs[1],tp.inputs["Value"]); fd=N.new("ShaderNodeMath"); fd.operation="MULTIPLY"; L(s.outputs[1],fd.inputs[0]); L(tp.outputs[0],fd.inputs[1]); L(fd.outputs[0],mu.inputs[1]); m2=N.new("ShaderNodeMath"); m2.operation="MULTIPLY"; m2.inputs[1].default_value=.55; L(mu.outputs[0],m2.inputs[0]); L(m2.outputs[0],e.inputs[1]); a=N.new("ShaderNodeAddShader"); L(t.outputs[0],a.inputs[0]); L(e.outputs[0],a.inputs[1]); L(a.outputs[0],out.inputs[0]); M["raym"]=m
def rays(spots,spans,h=6.2,dx=-1.7):
    """spots = [(x,y,half width),...]; thin planes that glow at the top and fade out below"""
    if "raym" not in M: raymat()
    for x,y,w1 in spots:
        w2=w1*2.6; me=bpy.data.meshes.new("ry"); me.from_pydata([(x-w1,y,h),(x+w1,y,h),(x+dx+w2,y,0),(x+dx-w2,y,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); [setattr(uv.data[k],"uv",c) for k,c in enumerate(((0,1),(1,1),(1,0),(0,0)))]; o=link(bpy.data.objects.new("ry",me),"raym"); o.visible_shadow=False; o.visible_diffuse=False; visible(o,spans)
        for a,b in spans: keys(o,"location",[(a,(0,0,0)),((a+b)/2,(q_.uniform(-.35,.35),0,0)),(b,(0,0,0))])
def surface(z,spans,x=0,y=8):
    if "surf" not in M: surfmat(); depth(M["surf"],(.010,.16,.27),.045)   # no hard line where the surface ends
    o=box("su",(x,y,z),(60,50,.02),"surf",0); o.visible_shadow=False; o.visible_diffuse=False; visible(o,spans); return o
def wave(x,y,t): return .20*math.sin(x*.55+t*1.5)+.13*math.sin(y*.8-x*.25+t*1.9+1)+.07*math.sin(x*1.7+y*1.1+t*2.7)+.035*math.sin(3.1*x-2.2*y+t*3.4)
def ocean(name="ocean",c=(.004,.10,.13)):
    wm=mat(name,c,.05); wm.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value=.6; M[name]=wm; N,L=nodes(wm); b=N["Principled BSDF"]; g=N.new("ShaderNodeNewGeometry"); n=N.new("ShaderNodeTexNoise"); n.noise_dimensions="4D"; n.inputs["Scale"].default_value=2.4; n.inputs["Detail"].default_value=9; n.inputs["Roughness"].default_value=.62; L(g.outputs["Position"],n.inputs["Vector"]); animated(n,"W",.9); bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.55; bp.inputs["Distance"].default_value=.10; L(n.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); linear_nodes(wm.node_tree); return wm
def sea(name,cx,t0,t1,amp=1.0,m="ocean",n=190,y0=-9):
    """52 m wide around x=cx, from y0 to 70 m away; moves from t0 to t1 (the shot, at most about 5 s). Height = amp*wave(x-cx,y,t)"""
    X=[(cx-26+52*i/n) for i in range(n+1)]; Y=[y0+70*(j/n)**1.9 for j in range(n+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    co_=lambda t:[(x,y,amp*wave(x-cx,y,t)*max(.15,1-y/60)) for y in Y for x in X]; me=bpy.data.meshes.new(name); me.from_pydata(co_(t0),[],f); o=link(bpy.data.objects.new(name,me),m); smooth(o); o.shape_key_add(name="b")
    for i in range(1,int((t1-t0)/.25)+3):
        t=t0+.25*i; k=o.shape_key_add(name="w%d"%i); [setattr(d,"co",c) for d,c in zip(k.data,co_(t))]
        for tt,v in((t-.25,0),(t,1),(t+.25,0)): k.value=v; k.keyframe_insert("value",frame=1+tt*FPS)
    for fc in fcurves(o.data.shape_keys):
        for k in fc.keyframe_points: k.interpolation="LINEAR"
    visible(o,[(t0,t1)]); return o
def ridge(x,y,N,w=15,d=9,top=5.6):
    """height of a craggy mountain around (0,0) for terrain()"""
    q=math.hypot(x/w,y/d); r=0;a=1;f=.09
    for k in range(7): r+=a*(1-abs(N.noise((x*f+3,y*f,k*7.3))))**2; a*=.52; f*=2.05
    return -1.2+max(0,1-q**1.6)*(1.5+top*r)
def sky(S_):
    """[(second, colour at the horizon, colour above, strength),...]: golden morning ((1,.60,.30),(.10,.30,.62),1.0), under water ((.010,.16,.27),(.35,.86,.92),.55), snow day ((.80,.86,.95),(.35,.50,.72),1.0)"""
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; L=nt.links.new; bg=N["Background"]; tc=N.new("ShaderNodeTexCoord"); s=N.new("ShaderNodeSeparateXYZ"); L(tc.outputs["Generated"],s.inputs[0]); r=N.new("ShaderNodeMapRange"); r.interpolation_type="SMOOTHSTEP"; r.inputs["From Min"].default_value=.02; r.inputs["From Max"].default_value=.46; L(s.outputs[2],r.inputs["Value"]); mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; L(r.outputs[0],mx.inputs[0]); L(mx.outputs[2],bg.inputs[0])
    for t,lo,hi,st in S_:
        for k,c in((6,lo),(7,hi)): mx.inputs[k].default_value=(*c,1); mx.inputs[k].keyframe_insert("default_value",frame=fr(t))
        bg.inputs[1].default_value=st; bg.inputs[1].keyframe_insert("default_value",frame=fr(t))
    const(nt)
