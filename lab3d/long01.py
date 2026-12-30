"""long01: shared things of the long video "Why American Houses Are Made of Wood" (2026-12-30). After the usual two lines:  from long01 import *
mood([(t,"day"|"dusk"|"night"|"morning"|"studio"|"inside"),..])  sky, ambient light and one sun for the whole part, changes at the cuts
B()  collects boxes/prisms, .mesh(name) -> mesh, .obj(name,loc) -> object; copies of a mesh with inst()
whouse(..) American wooden house, lhouse(..) old London house, bhouse(..) London brick house, chouse(..) Chicago house, frame(..) balloon frame, heavy(..) heavy beam frame, chimney(..), suburb(..)
fire(points,size,spans) flames; smoke(x,y,z,spans); sparks(..); firelight(..)      nailmesh(L)      tree_(..), pine_(..) meshes; forest(..)
person(name,coat,pants,hat=..) simple figure with eyes and old hats"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d,kit3d,nature3d
from nature3d import terrain,rockmat,blades,wave,ocean,sea,linear_nodes,animated
from mathutils import noise,Euler,Matrix
visible=lib3d.visible=nature3d.visible=visible_j
RR=random.Random(41); S.cycles.transparent_max_bounces=40
# ================= light =================
MOOD=dict(street=((.70,.80,1),1.15,(.80,.88,.95),(.30,.55,.90),1.1,(1,.88,.70),4.2,(-5.5,-6,7.5)),  # ambient colour, strength | horizon, top, strength | sun colour, energy, direction the light comes from
 day=((.62,.76,1),.62,(.74,.86,.97),(.26,.52,.90),1.12,(1,.92,.80),3.3,(-4,-6,7)),
 noon=((.66,.78,1),.60,(.80,.87,.93),(.33,.58,.90),1.12,(1,.93,.80),3.6,(5,-6,8)),
 dusk=((.28,.33,.60),.44,(1.0,.36,.12),(.045,.07,.22),.85,(1,.48,.26),.55,(-8,3,2.2)),
 night=((.20,.32,.66),.46,(.09,.17,.34),(.014,.028,.09),1.0,(.52,.68,1),1.15,(-5,-5,8)),
 morning=((.70,.73,.82),.74,(.97,.78,.60),(.42,.56,.74),1.0,(1,.76,.54),3.5,(-8,-4,4.2)),
 grey=((.70,.76,.84),.70,(.80,.82,.84),(.52,.60,.70),1.0,(1,.95,.88),1.7,(-4,-6,8)),
 studio=((.80,.84,.95),.46,(.86,.60,.34),(.55,.30,.14),.9,(1,.92,.80),2.9,(-4,-5,7)),
 studiob=((.76,.84,1),.48,(.34,.55,.68),(.10,.24,.40),.9,(1,.93,.82),2.9,(-4,-5,7)),
 inside=((.66,.57,.50),.36,(.12,.07,.04),(.05,.03,.02),.7,(1,.76,.48),2.3,(-5,-5,6)))
def mood(L):
    w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; nt=w.node_tree; N=nt.nodes; K=nt.links.new; bg=N["Background"]; b2=N.new("ShaderNodeBackground"); ms=N.new("ShaderNodeMixShader"); lp=N.new("ShaderNodeLightPath")
    tc=N.new("ShaderNodeTexCoord"); s=N.new("ShaderNodeSeparateXYZ"); K(tc.outputs["Generated"],s.inputs[0]); r=N.new("ShaderNodeMapRange"); r.interpolation_type="SMOOTHSTEP"; r.inputs["From Min"].default_value=.0; r.inputs["From Max"].default_value=.42; K(s.outputs[2],r.inputs["Value"]); mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; K(r.outputs[0],mx.inputs[0]); K(mx.outputs[2],b2.inputs[0])
    K(lp.outputs["Is Camera Ray"],ms.inputs[0]); K(bg.outputs[0],ms.inputs[1]); K(b2.outputs[0],ms.inputs[2]); K(ms.outputs[0],N["World Output"].inputs[0])
    l=bpy.data.lights.new("SUN","SUN"); l.angle=.07; o=bpy.data.objects.new("SUN",l); C.objects.link(o)
    def k(sock,v,f): sock.default_value=v; sock.keyframe_insert("default_value",frame=f)
    for t,m in L:
        a,sa,lo,hi,sb,sc,e,d=MOOD[m] if isinstance(m,str) else m; f=fr(t); k(bg.inputs[0],(*a,1),f); k(bg.inputs[1],sa,f); k(mx.inputs[6],(*lo,1),f); k(mx.inputs[7],(*hi,1),f); k(b2.inputs[1],sb,f)
        l.color=sc; l.energy=e; l.keyframe_insert("color",frame=f); l.keyframe_insert("energy",frame=f); o.rotation_euler=(-Vector(d)).to_track_quat("-Z","Y").to_euler(); o.keyframe_insert("rotation_euler",frame=f)
    const(nt); const(l); const(o); return o
# ================= materials =================
def plank(name,c1,c2,axis=0,rough=.7,sc=1.0,var=.30,bmp=.35):
    """boards: every single board of a mesh has its own grain and brightness"""
    m=mat(name,c1,rough); n=m.node_tree; b=n.nodes["Principled BSDF"]; L=n.links.new; N=n.nodes.new
    tc=N("ShaderNodeTexCoord"); mp=N("ShaderNodeMapping"); s=[11*sc]*3; s[axis]=.8*sc; mp.inputs["Scale"].default_value=s; ge=N("ShaderNodeNewGeometry"); mu=N("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=53; L(ge.outputs["Random Per Island"],mu.inputs[0]); L(mu.outputs[0],mp.inputs["Location"]); L(tc.outputs["Object"],mp.inputs["Vector"])
    t=N("ShaderNodeTexNoise"); t.inputs["Scale"].default_value=2.0; t.inputs["Detail"].default_value=7; t.inputs["Distortion"].default_value=.8; L(mp.outputs[0],t.inputs["Vector"]); r=N("ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*c2,1); r.color_ramp.elements[1].color=(*c1,1); L(t.outputs[0],r.inputs[0])
    h=N("ShaderNodeHueSaturation"); mr=N("ShaderNodeMapRange"); mr.inputs["To Min"].default_value=1-var; mr.inputs["To Max"].default_value=1+var*.45; L(ge.outputs["Random Per Island"],mr.inputs["Value"]); L(mr.outputs[0],h.inputs["Value"]); L(r.outputs[0],h.inputs["Color"]); L(h.outputs[0],b.inputs["Base Color"])
    bp=N("ShaderNodeBump"); bp.inputs["Strength"].default_value=bmp; bp.inputs["Distance"].default_value=.004; L(t.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); M[name]=m; return m
def plank3(name,c1,c2,**k):
    for i,a in enumerate("xyz"): plank(name+a,c1,c2,i,**k)
def bricks(name,c1_,c2_,mortar,sc=1.0,rough=.85):
    m=mat(name,c1_,rough); n=m.node_tree; b=n.nodes["Principled BSDF"]; L=n.links.new
    tc=n.nodes.new("ShaderNodeTexCoord"); s=n.nodes.new("ShaderNodeSeparateXYZ"); a=n.nodes.new("ShaderNodeMath"); a.operation="ADD"; k=n.nodes.new("ShaderNodeCombineXYZ"); t=n.nodes.new("ShaderNodeTexBrick")
    L(tc.outputs["Object"],s.inputs[0]); L(s.outputs[0],a.inputs[0]); L(s.outputs[1],a.inputs[1]); L(a.outputs[0],k.inputs[0]); L(s.outputs[2],k.inputs[1]); L(k.outputs[0],t.inputs["Vector"])
    t.inputs["Color1"].default_value=(*c1_,1); t.inputs["Color2"].default_value=(*c2_,1); t.inputs["Mortar"].default_value=(*mortar,1); t.inputs["Scale"].default_value=1; t.inputs["Brick Width"].default_value=.24*sc; t.inputs["Row Height"].default_value=.08*sc; t.inputs["Mortar Size"].default_value=.007*sc
    L(t.outputs["Color"],b.inputs["Base Color"]); bp=n.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; bp.inputs["Distance"].default_value=.01; bp.invert=True; L(t.outputs["Fac"],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"]); M[name]=m; return m
plank3("old",(.36,.25,.16),(.21,.135,.08)); plank3("fresh",(.80,.55,.28),(.62,.38,.16),rough=.55,var=.18); plank3("oakb",(.28,.165,.09),(.155,.085,.045)); plank3("char",(.030,.024,.022),(.012,.010,.010),rough=.9,var=.5,bmp=.8); plank3("falu",(.44,.060,.030),(.33,.040,.022),var=.12); plank3("wht",(.84,.82,.77),(.74,.72,.67),rough=.6,var=.07,bmp=.15); plank3("blu",(.24,.38,.50),(.19,.31,.42),var=.08,bmp=.15); plank3("sage",(.42,.52,.38),(.34,.43,.31),var=.08,bmp=.15); plank3("butter",(.84,.66,.32),(.74,.56,.25),var=.08,bmp=.15); plank3("tarred",(.10,.055,.03),(.05,.027,.015),var=.3)
plank3("shin",(.25,.185,.14),(.15,.11,.085),var=.45); plank3("slate",(.17,.19,.23),(.11,.125,.155),var=.35); plank3("rtile",(.55,.20,.095),(.42,.135,.065),var=.35)
bricks("bred",(.50,.115,.060),(.38,.075,.042),(.50,.42,.35)); bricks("bmod",(.46,.15,.09),(.36,.10,.06),(.56,.50,.44)); bricks("bbrown",(.34,.19,.12),(.26,.14,.09),(.42,.34,.27)); bricks("bstone",(.62,.57,.47),(.54,.49,.40),(.42,.38,.32),2.2)
m_("plast",(.80,.70,.52),.9); bump(M["plast"],30,.25,.01); m_("plast2",(.74,.58,.40),.9); bump(M["plast2"],30,.25,.01); m_("plast3",(.68,.62,.52),.9)
m_("hole",(.012,.010,.010),.9); m_("pane",(.055,.085,.12),.08,Coat_Weight=1.0); m_("lit",(1,.7,.35),.6,Emission_Color=(1,.52,.17,1),Emission_Strength=2.6); m_("lit2",(1,.85,.6),.6,Emission_Color=(1,.70,.36,1),Emission_Strength=1.5)
bump(m_("ash",(.34,.33,.325),.97),16,1,.035); bump(m_("ash2",(.20,.195,.19),.97),16,1,.03); m_("ember",(1,.25,.03),.7,Emission_Color=(1,.20,.015,1),Emission_Strength=7)
m_("nail",(.115,.105,.105),.38,Metallic=.85); bump(M["nail"],34,.55,.006); m_("naill",(.36,.33,.31),.34,Metallic=.7); bump(M["naill"],34,.5,.006); m_("nailb",(.62,.64,.68),.25,Metallic=1.0); m_("rusty",(.27,.115,.055),.75,Metallic=.35); bump(M["rusty"],40,.6,.004)
bump(m_("dirt",(.27,.185,.115),.95),9,1,.03); bump(m_("mud",(.20,.145,.10),.9),7,1,.03); bump(m_("cobble",(.27,.255,.24),.85),8,.8,.03); bump(m_("dry",(.52,.38,.21),.95),12,1,.03); bump(m_("lawn",(.17,.36,.075),.9),40,.8); bump(m_("meadow",(.30,.36,.10),.95),18,1,.03); bump(m_("sandy",(.66,.54,.36),.95),22,.8,.02)
m_("needle",(.045,.13,.055),.85); m_("needle2",(.065,.17,.065),.85); m_("fol3",(.24,.36,.07),.85); bump(m_("trunk",(.17,.105,.065),.95),20,1,.02); m_("cut",(.76,.56,.33),.7)
m_("parch",(.80,.66,.42),.85); bump(M["parch"],14,.35,.004); m_("wax",(.52,.03,.025),.35,Coat_Weight=.6); m_("goldp",(.95,.55,.14),.25,Metallic=1.0); m_("silver",(.80,.80,.82),.22,Metallic=1.0); m_("snowy",(.9,.9,.92),.7)
for n_,c_ in dict(cBr=(.24,.13,.07),cGr=(.14,.20,.12),cBl=(.08,.13,.22),cRd=(.42,.07,.045),cOc=(.52,.32,.09),cCr=(.72,.62,.46),cBk=(.035,.032,.035),cPl=(.26,.09,.20),cTl=(.07,.26,.28)).items(): fabric_(n_,c_)
# ================= mesh builder =================
class B:
    def __init__(s): s.v=[];s.f=[];s.mi=[];s.ms=[]
    def _m(s,m):
        if m not in s.ms: s.ms.append(m)
        return s.ms.index(m)
    def poly(s,V,F,m,T=None):
        b=len(s.v); s.v+=[tuple(T@Vector(p)) if T else tuple(p) for p in V]; s.f+=[tuple(b+i for i in q) for q in F]; s.mi+=[s._m(m)]*len(F); return s
    def box(s,x,y,z,dx,dy,dz,m,rot=None):
        V=[(a*dx/2,c*dy/2,e*dz/2) for a in(-1,1) for c in(-1,1) for e in(-1,1)]; T=Matrix.Translation((x,y,z))
        if rot: T=T@Euler(rot).to_matrix().to_4x4()
        return s.poly(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,T)
    def bar(s,p,q,w,h,m):
        """beam from p to q with cross section w x h"""
        p,q=Vector(p),Vector(q); d=q-p; L=d.length; R_=d.to_track_quat("X","Z").to_matrix().to_4x4(); T=Matrix.Translation((p+q)/2)@R_; V=[(a*L/2,c*w/2,e*h/2) for a in(-1,1) for c in(-1,1) for e in(-1,1)]
        return s.poly(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,T)
    def prism(s,P,y0,y1,m):
        """polygon (x,z) from y0 to y1"""
        n=len(P); V=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; return s.poly(V,F,m)
    def prismx(s,P,x0,x1,m):
        """polygon (y,z) from x0 to x1"""
        n=len(P); V=[(x0,y,z) for y,z in P]+[(x1,y,z) for y,z in P]; F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]; return s.poly(V,F,m)
    def cyl(s,x,y,z,r,h,m,n=16,r2=None,rot=None):
        r2=r if r2 is None else r2; V=[(r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n),-h/2) for i in range(n)]+[(r2*math.cos(2*PI*i/n),r2*math.sin(2*PI*i/n),h/2) for i in range(n)]; T=Matrix.Translation((x,y,z))
        if rot: T=T@Euler(rot).to_matrix().to_4x4()
        return s.poly(V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,T)
    def add(s,o,loc=(0,0,0),rz=0,sc=1):
        """another builder at a place"""
        T=Matrix.Translation(loc)@Matrix.Rotation(rz,4,"Z")@Matrix.Scale(sc,4); b=len(s.v); s.v+=[tuple(T@Vector(p)) for p in o.v]; s.f+=[tuple(b+i for i in q) for q in o.f]; s.mi+=[s._m(o.ms[k]) for k in o.mi]; return s
    def mesh(s,name):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); [me.materials.append(M[m]) for m in s.ms]; me.polygons.foreach_set("material_index",s.mi); sm=[m in("foli","foli2","fol3","trunk") for m in s.ms]; me.polygons.foreach_set("use_smooth",[sm[k] for k in s.mi]); me.update(); return me
    def obj(s,name,loc=(0,0,0),rz=0,bev=.012):
        o=bpy.data.objects.new(name,s.mesh(name)); C.objects.link(o); o.location=loc; o.rotation_euler[2]=rz
        if bev: bevel(o,bev)
        return o
def bevel(o,w=.012,seg=2):
    b=o.modifiers.new("b","BEVEL"); b.width=w; b.segments=seg; b.limit_method="ANGLE"; b.angle_limit=.6; b.use_clamp_overlap=True; smooth(o); o.modifiers.new("w","WEIGHTED_NORMAL").keep_sharp=True; return o
def put(name,me,loc,rz=0,s=1,bev=0):
    o=inst(name,me,loc,rz,s); bevel(o,bev) if bev else None; return o
def grp(name,objs,loc=(0,0,0)): e=empty(name,loc); parent(objs,e); return e
# ================= houses. front looks to -y, middle of the floor = origin =================
def win(b,x,y,z,w,h,s=-1,frame="whtz",glass="pane",ax="x",bars=(1,2),t=.07,sill=True):
    """window on a wall that looks to s*y (ax="x") or s*x (ax="y")"""
    def q(a,d,z_,da,dd,dz,m): b.box(x+a if ax=="x" else x+s*d,y+s*d if ax=="x" else y+a,z_,da if ax=="x" else dd,dd if ax=="x" else da,dz,m)
    q(0,.012,z,w,.02,h,glass)
    for k in(-1,1): q(k*(w/2+t/2),.03,z,t,.07,h,frame); q(0,.03,z+k*(h/2+t/2),w+2*t,.07,t,frame)
    for i in range(bars[0]): q(-w/2+w*(i+1)/(bars[0]+1),.022,z,.03,.04,h,frame)
    for i in range(bars[1]): q(0,.022,z-h/2+h*(i+1)/(bars[1]+1),w,.04,.03,frame)
    if sill: q(0,.06,z-h/2-t-.02,w+3*t,.14,.05,frame)
def door(b,x,y,z0,w=.95,h=2.05,s=-1,m="oakbz",frame="whtz",panels=True):
    b.box(x,y+s*.02,z0+h/2,w,.05,h,m)
    for k in(-1,1): b.box(x+k*(w/2+.05),y+s*.03,z0+h/2+.05,.10,.09,h+.10,frame)
    b.box(x,y+s*.03,z0+h+.06,w+.26,.10,.13,frame)
    if panels: [b.box(x+k*w*.23,y+s*.05,z0+c,w*.34,.02,d,m) for k in(-1,1) for c,d in((.55,.75),(1.48,.80))]
    b.box(x+w*.38,y+s*.07,z0+1.0,.05,.06,.05,"goldp"); b.box(x,y+s*.22,z0-.06,w+.4,.45,.14,"cobble")
def clap(b,w,d,z0,h,m="old",r=.17,gable=0,gax="x"):
    """clapboards on four sides; gable: height of the triangles (gax="x": they are left and right, ridge runs along x)"""
    n=max(1,round(h/r)); r=h/n
    for i in range(n+(int(gable/r) if gable else 0)):
        z=z0+r*(i+.5); up=max(0,(z-z0-h)/gable) if gable else 0
        if i<n or gax=="y":
            W=w*(1-up)-.02 if gax=="y" else w
            if W>.1: [b.box(0,s*(d/2+.012),z,W+.02,.028,r*1.10,m+"x",(s*.085,0,0)) for s in(-1,1)]
        if i<n or gax=="x":
            D=d*(1-up)-.02 if gax=="x" else d
            if D>.1: [b.box(s*(w/2+.012),0,z,.028,D+.02,r*1.10,m+"y",(0,-s*.085,0)) for s in(-1,1)]
    b.box(0,0,z0+h/2,w,d,h,"hole")
    if gable: (b.prismx([(-d/2,z0+h),(d/2,z0+h),(0,z0+h+gable)],-w/2,w/2,"hole") if gax=="x" else b.prism([(-w/2,z0+h),(w/2,z0+h),(0,z0+h+gable)],-d/2,d/2,"hole"))
    for sx in(-1,1):
        for sy in(-1,1): b.box(sx*(w/2+.015),sy*(d/2+.015),z0+h/2,.12,.12,h,"whtz" if m in("wht","blu","sage","butter","falu") else m+"z")
def roof(b,w,d,z,g,m="shin",over=.28,ax="x",rows=9,t=.05,trim="oldx"):
    """gable roof, ridge along x (ax="x") or y, rows of shingles"""
    if ax=="y": q=B(); roof(q,d,w,z,g,m,over,"x",rows,t,trim); b.add(q,(0,0,0),PI/2); return
    sl=math.atan2(g,d/2); L=math.hypot(g,d/2)+over
    for s in(-1,1):
        for i in range(rows):
            u=(i+.5)/rows*L; y=s*(u*math.cos(sl)); zz=z+g-u*math.sin(sl)+.06
            n=max(3,int((w+2*over)/.5)); W=(w+2*over)/n
            for k in range(n): b.box(-w/2-over+W*(k+.5),y,zz+.012,W-.012,L/rows*1.22,t,m+"y",(-s*(sl-.09),0,0))
        for e in(-1,1): b.bar((e*(w/2+over-.03),0,z+g+.02),(e*(w/2+over-.03),s*L*math.cos(sl),z+g-L*math.sin(sl)+.0),.05,.16,trim)
    b.box(0,0,z+g+.09,w+2*over,.16,.07,m+"x")
def whouse(w=6.4,d=4.8,h=2.9,g=2.3,wall="old",rf="shin",frame="oldz",doorm="oakbz",glass="hole",chim=True,wins=(-2.1,2.1),fl2=True,dx=0,base=True,porch=False,bars=(1,1)):
    b=B(); z0=.30
    if base: b.box(0,0,.14,w+.10,d+.10,.36,"bstone")
    clap(b,w,d,z0,h,wall,.17,g); roof(b,w,d,z0+h,g,rf,trim=wall+"x")
    door(b,dx,-d/2-.03,z0,m=doorm,frame=frame)
    for x in wins: win(b,x,-d/2-.02,z0+1.55,.95,1.25,-1,frame,glass,bars=bars)
    for s in(-1,1):
        for y in(-1.1,1.1): win(b,s*(w/2+.02),y,z0+1.55,.85,1.2,s,frame,glass,"y",bars)
        if fl2: win(b,s*(w/2+.02),0,z0+h+g*.30,.75,.9,s,frame,glass,"y",bars)
    if chim: b.box(w*.30,.25,z0+h+g*.95,.80,.80,g*1.15,"bred"); b.box(w*.30,.25,z0+h+g*1.52,.94,.94,.14,"bred"); b.box(w*.30,.25,z0+h+g*1.60,.5,.5,.05,"hole")
    if porch:
        b.box(0,-d/2-.95,.16,w*.96,1.9,.30,"oldx"); roof_=[(-d/2,z0+h-.05),(-d/2-1.95,z0+h-.55),(-d/2-1.95,z0+h-.65),(-d/2,z0+h-.18)]; b.prismx(roof_,-w*.5,w*.5,rf+"x")
        for x in(-w*.46,-w*.17,w*.17,w*.46): b.box(x,-d/2-1.80,z0+(h-.6)/2,.12,.12,h-.6,"whtz")
        for s in(-1,1):
            b.box(s*w*.315,-d/2-1.80,z0+.85,w*.29,.05,.07,"whtx"); [b.box(s*w*.315+(k-4)*.21,-d/2-1.80,z0+.42,.04,.04,.82,"whtz") for k in range(9)]
        b.box(0,-d/2-2.15,.08,1.4,.5,.16,"oldx")
    return b
def frame(w=6.0,d=4.4,h=2.7,g=2.1,m="fresh",sp=.5,t=.05,dp=.11,floor=True,b=None):
    """balloon frame: many thin boards"""
    b=b or B(); z0=.14
    if floor:
        n=int(w/.25); [b.box(-w/2+.25*(i+.5)*w/(n*.25),0,.05,w/n-.012,d,.05,m+"y") for i in range(n)]
    for s in(-1,1): b.box(0,s*(d/2-dp/2),z0-.03,w,dp,t,m+"x"); b.box(s*(w/2-dp/2),0,z0-.03,dp,d,t,m+"y"); b.box(0,s*(d/2-dp/2),z0+h,w,dp,t*1.6,m+"x"); b.box(s*(w/2-dp/2),0,z0+h,dp,d-2*dp,t*1.6,m+"y")
    n=round(w/sp)
    for i in range(n+1):
        x=-w/2+t/2+(w-t)*i/n
        for s in(-1,1):
            if s<0 and abs(x)<.48: b.box(x,s*(d/2-dp/2),z0+h-.28,t,dp,.55,m+"z"); continue
            b.box(x,s*(d/2-dp/2),z0+h/2,t,dp,h,m+"z")
        for s in(-1,1): b.bar((x,s*(d/2+.22),z0+h-.22*g/(d/2)+.05),(x,0,z0+h+g+.05),t,dp,m+"x")
        b.box(x,0,z0+h+g*.45,t,d*.55,dp*.8,m+"y")
    b.box(0,-d/2+dp/2,z0+2.12,1.05,dp,.12,m+"x"); [b.box(s*.5,-d/2+dp/2,z0+1.05,t,dp,2.1,m+"z") for s in(-1,1)]; b.box(0,0,z0+h+g+.06,w,t,dp*1.3,m+"x")
    n=round(d/sp)
    for i in range(1,n):
        y=-d/2+dp/2+(d-dp)*i/n
        for s in(-1,1): b.box(s*(w/2-dp/2),y,z0+h/2+ (g*(1-abs(y)/(d/2)))/2,dp,t,h+g*(1-abs(y)/(d/2)),m+"z")
    return b
def heavy(w=6.0,d=4.4,h=2.7,g=2.1,m="oakb",T=.26):
    """heavy timber frame: few thick beams"""
    b=B()
    for x in(-w/2,0,w/2):
        for s in(-1,1): b.box(x,s*d/2,h/2,T,T,h,m+"z"); b.bar((x,s*d/2,h),(x,0,h+g),T*.8,T*.8,m+"x"); b.bar((x,s*(d/2-.05),h-.95),(x,s*(d/2-.95),h-.05),T*.6,T*.6,m+"x")
        b.box(x,0,h,T,d+.5,T,m+"y"); b.box(x,0,T/2,T,d,T,m+"y")
    for s in(-1,1): b.box(0,s*d/2,h+T*.6,w+.5,T,T,m+"x"); b.box(0,s*d/2,T/2,w,T,T,m+"x")
    for s in(-1,1):
        for x,e in((-w/2,1),(0,-1),(0,1),(w/2,-1)): b.bar((x,s*d/2,h-.95),(x+e*.95,s*d/2,h-.02),T*.6,T*.6,m+"x")
    b.box(0,0,h+g+.05,w+.5,T*.8,T*.8,m+"x"); return b
def lhouse(w=4.6,d=5,fl=3,seed=0,lit=.5,pl="plast",glass="pane"):
    """old London: timber and plaster, every floor hangs a little further out, gable to the street"""
    q=random.Random(seed); b=B(); H=2.45; o=.38; z=0; bm="oakb"; T=.17
    for f in range(fl):
        W=w-.04; y0=-d/2-o*f; D=d/2-y0; b.box(0,(y0+d/2)/2,z+H/2,W,D,H,pl); ff=y0-.03
        b.box(0,ff-.02,z+.10,w,.16,.22,bm+"x"); b.box(0,ff,z+H-.08,w,.12,.16,bm+"x")
        if f: [b.box(-w/2+.25+i*(w-.5)/6,ff+.12,z-.10,.14,.5,.16,bm+"y") for i in range(7)]
        n=4; X=[-w/2+T/2+(w-T)*i/n for i in range(n+1)]
        for x in X: b.box(x,ff,z+H/2,T,.12,H,bm+"z")
        if f==0:
            dx=q.choice((-1,1))*w*.29; door(b,dx,ff+.02,.12,.95,1.9,m="oakbz",frame="oakbz",panels=False); win(b,-dx*.75,ff+.0,1.45,1.55,.95,-1,"oakbz","lit" if q.random()<lit else glass,bars=(4,2),t=.09)
        else:
            for k in(0,1):
                xx=(-1 if k==0 else 1)*w*.245; win(b,xx,ff-.02,z+1.45,w*.30,1.05,-1,"oakbz","lit" if q.random()<lit else glass,bars=(3,2),t=.08)
            b.box(0,ff,z+.80,w,.12,.12,bm+"x")
            for i in range(n):
                e=q.choice((-1,1)); b.bar((X[i] if e>0 else X[i+1],ff+.01,z+.22),(X[i+1] if e>0 else X[i],ff+.01,z+.76),.08,.12,bm+"x")
        z+=H
    y0=-d/2-o*(fl-1)-.1; g=w*.62; b.prism([(-w/2,z),(w/2,z),(0,z+g)],y0,d/2,pl); ff=y0-.03
    for s in(-1,1): b.bar((s*w/2,ff,z+.02),(0,ff,z+g),.12,.18,bm+"x"); b.bar((s*w*.24,ff,z),(s*w*.24,ff,z+g*.5),.12,.13,bm+"x")
    b.box(0,ff,z+g*.45,w*.5,.12,.13,bm+"x"); win(b,0,ff-.02,z+g*.20,.7,.62,-1,"oakbz","lit" if q.random()<lit else glass,bars=(2,1),t=.07)
    r=B(); L=d+o*(fl-1)+.55; roof(r,L,w,0,g,"rtile" if q.random()<.6 else "shin",.22,"x",8,.05,"oakbx"); b.add(r,(0,(y0-.28+d/2)/2,z),PI/2)
    b.box(w*.28,d*.18,z+g*.85,.7,.7,g*1.3,"bred"); return b
def bhouse(w=5.2,d=5,fl=3,seed=0,wall="bred",lit=0,dr="doorU"):
    """London after the fire: flat brick front, white windows, no wood outside"""
    q=random.Random(seed); b=B(); H=2.75; z=fl*H; b.box(0,0,z/2+.2,w,d,z+.4,wall); ff=-d/2; b.box(0,ff-.03,.25,w+.02,.12,.5,"bstone")
    for f in range(1,fl): b.box(0,ff-.03,f*H+.12,w+.02,.12,.16,"whtx")
    b.box(0,ff-.16,z+.36,w+.10,.42,.22,"whtx"); b.box(0,ff-.08,z+.16,w+.04,.24,.18,"whtx"); b.box(0,0,z+.62,w,d,.45,wall); b.box(0,0,z+.88,w+.06,d+.06,.10,"bstone")
    dx=q.choice((-1,1))*w*.31; door(b,dx,ff-.02,.42,1.0,2.05,m=dr); b.prism([(dx-.75,2.62),(dx+.75,2.62),(dx,3.02)],ff-.22,ff-.0,"whtx")
    for f in range(fl):
        for x in(-w*.31,0,w*.31):
            if f==0 and abs(x-dx)<.3: continue
            win(b,x,ff-.01,f*H+1.65,.92,1.45 if f<2 else 1.1,-1,"whtz","lit2" if q.random()<lit else "pane",bars=(1,3)); b.box(x,ff-.02,f*H+(2.58 if f<2 else 2.40),1.2,.08,.16,"bbrown")
    b.box(w*.5-.45,0,z+1.6,.7,1.2,1.8,wall); [b.cyl(w*.5-.45,y,z+2.65,.13,.4,"rtilex",10) for y in(-.3,.3)]; return b
def chouse(w=5,d=8,fl=2,seed=0,m=None,shop=False,lit=0,glass="pane"):
    """Chicago: narrow wooden house, gable or false front to the street"""
    q=random.Random(seed); m=m or q.choice(["old","wht","butter","blu","sage","old","fresh"]); b=B(); H=2.7; h=fl*H; z0=.22; g=w*.36; tr="whtz" if m!="wht" else "oldz"
    b.box(0,0,.1,w+.05,d+.05,.25,"cobble"); clap(b,w,d,z0,h,m,.20,g,"y"); roof(b,w,d,z0+h,g,"shin",.22,"y",7,.05,"whtx" if m!="old" else "oldx"); ff=-d/2-.02; gl=lambda:"lit" if q.random()<lit else glass
    if shop: b.box(0,ff-.04,z0+h*.5+.55+.6,w+.25,.14,h+1.9-.0 if False else h+1.7,m+"x"); ff-=.12; b.box(0,ff-.05,z0+h+1.85-.25,w+.45,.28,.20,"whtx"); b.box(0,ff-.02,z0+3.0,w+.1,.10,.55,"whtx"); door(b,0,ff,z0,1.0,2.1,m="oakbz",frame=tr); [win(b,s*w*.30,ff,z0+1.35,w*.28,1.5,-1,tr,gl(),bars=(1,1)) for s in(-1,1)]
    else: door(b,-w*.27,ff,z0,.95,2.05,m="oakbz",frame=tr); win(b,w*.20,ff,z0+1.5,.9,1.35,-1,tr,gl(),bars=(1,1))
    for f in range(1,fl): [win(b,x,ff,z0+f*H+1.4,.85,1.3,-1,tr,gl(),bars=(1,1)) for x in(-w*.25,w*.25)]
    if not shop: win(b,0,ff,z0+h+g*.32,.6,.7,-1,tr,gl(),bars=(0,1))
    for s in(-1,1): [win(b,s*(w/2+.02),y,z0+f*H+1.5,.8,1.25,s,tr,gl(),"y",(1,1)) for y in(-d*.25,d*.2) for f in range(fl)]
    b.box(w*.18,d*.2,z0+h+g*.95,.55,.55,1.5,"bred"); return b
def chimney(h=5.2,m="bred"):
    """what is left after the fire"""
    b=B(); b.box(0,0,.55,1.7,1.0,1.1,m); b.box(0,-.46,.50,.95,.14,.80,"hole"); b.box(0,-.50,1.02,1.25,.16,.16,"bstone"); b.box(0,.05,1.45,1.35,.86,.75,m); b.box(0,.08,h/2+.8,.86,.74,h-1.6,m); b.box(0,.08,h-.02,1.0,.88,.16,m); return b
def suburb(col="blu",brick=False,garage=1):
    """American house of today: big gable, garage, lawn in front. Front at y about -4"""
    b=B(); w,d,h=8.4,7.5,3.0; z0=.25; b.box(0,0,.12,w+.05,d+.05,.28,"cobble")
    if brick: b.box(0,0,z0+h/2,w,d,h,"bmod"); clap(b,w,d-.02,z0+h,.01,"wht",.2,2.6)
    else: clap(b,w,d,z0,h,col,.20,2.6)
    roof(b,w,d,z0+h,2.6,"slate",.4,"x",10,.05,"whtx")
    # gable to the front
    q=B(); q.box(0,0,.12,3.62,3.22,.28,"cobble"); clap(q,3.6,3.2,z0,h,"wht" if brick else col,.20,1.9,"y") if not brick else (q.box(0,0,z0+h/2,3.6,3.2,h,"bmod"),clap(q,3.58,3.18,z0+h,.01,"wht",.2,1.9,"y")); roof(q,3.6,4.6,z0+h,1.9,"slate",.3,"y",8,.05,"whtx"); b.add(q,(-2.2,-d/2-.6,0)); fy=-d/2-2.2
    win(b,-2.2,fy-.02,1.75,1.9,1.45,-1,"whtz","pane",bars=(3,1)); win(b,-2.2,fy-.02,z0+h+.72,.75,.8,-1,"whtz","pane",bars=(1,1)); [b.box(-2.2+s*1.24,fy-.05,1.75,.34,.05,1.6,"slatez") for s in(-1,1)]
    door(b,1.0,-d/2-.02,z0,1.0,2.15,m="doorU"); win(b,2.9,-d/2-.02,1.75,1.5,1.35,-1,"whtz","pane",bars=(2,1)); b.box(1.9,-d/2-.75,.12,4.4,1.5,.22,"cobble"); [b.box(x,-d/2-1.35,z0+h/2-.1,.16,.16,h-.1,"whtz") for x in(-.2,1.9,4.0)]; b.prismx([(-d/2,z0+h+.25),(-d/2-1.65,z0+h-.25),(-d/2-1.65,z0+h-.40),(-d/2,z0+h-.02)],-.4,4.3,"slatex")
    for s in(-1,1): [win(b,s*(w/2+.02),y,1.75,1.0,1.3,s,"whtz","pane","y",(1,1)) for y in(-1.8,1.6)]
    b.box(2.6,1.4,z0+h+2.4,.8,.8,2.2,"bmod")
    if garage:
        q=B(); q.box(0,0,.07,4.22,5.62,.20,"cobble"); (q.box(0,0,1.4,4.2,5.6,2.6,"bmod"),clap(q,4.2,5.58,2.7,.01,"wht",.2,1.7,"y")) if brick else clap(q,4.2,5.6,.15,2.6,col,.20,1.7,"y"); roof(q,4.2,5.6,2.75,1.7,"slate",.3,"y",7,.05,"whtx"); q.box(0,-2.83,1.25,3.2,.06,2.2,"whtx"); [q.box(0,-2.87,.18+.55*i+.27,3.1,.03,.50,"whtx") for i in range(4)]; b.add(q,(6.4,-.6,0))
    return b
# ================= fire =================
def _firemat():
    m=bpy.data.materials.new("fireM"); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links.new; N.remove(N["Principled BSDF"]); out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); tc=N.new("ShaderNodeAttribute"); tc.attribute_name="ht"; r=N.new("ShaderNodeValToRGB"); e=r.color_ramp.elements
    e[0].position=0; e[0].color=(1,.42,.035,1); e[1].position=1; e[1].color=(.80,.030,.002,1); q=e.new(.28); q.color=(1,.33,.018,1); q=e.new(.60); q.color=(1,.125,.004,1)
    lw=N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.38; em=N.new("ShaderNodeEmission"); K(tc.outputs["Fac"],r.inputs[0]); K(r.outputs[0],em.inputs[0]); st=N.new("ShaderNodeMapRange"); st.inputs["To Min"].default_value=1.75; st.inputs["To Max"].default_value=.95; K(tc.outputs["Fac"],st.inputs["Value"]); K(st.outputs[0],em.inputs[1]); tr=N.new("ShaderNodeBsdfTransparent"); mx=N.new("ShaderNodeMixShader")
    a=N.new("ShaderNodeMapRange"); a.interpolation_type="SMOOTHSTEP"; a.inputs["From Min"].default_value=.42; a.inputs["From Max"].default_value=.88; K(lw.outputs["Facing"],a.inputs["Value"]); lo=N.new("ShaderNodeMapRange"); lo.inputs["From Max"].default_value=.16; lo.inputs["To Min"].default_value=1; lo.inputs["To Max"].default_value=0; K(tc.outputs["Fac"],lo.inputs["Value"]); ma=N.new("ShaderNodeMath"); ma.operation="MAXIMUM"; K(a.outputs[0],ma.inputs[0]); K(lo.outputs[0],ma.inputs[1]); K(ma.outputs[0],mx.inputs[0]); K(em.outputs[0],mx.inputs[1]); K(tr.outputs[0],mx.inputs[2]); K(mx.outputs[0],out.inputs[0]); M["fireM"]=m
_FL=[]
def _flames():
    _firemat()
    for V in range(5):
        q=random.Random(V); n,ns=12,14; fat=q.uniform(.85,1.25); ph=q.uniform(0,6.28); K_=q.uniform(3.4,4.6); lean=q.uniform(-.10,.10); T=[k/ns for k in range(ns+1)]
        def shape(P,hh):
            o=[]
            for t in T:
                r=.21*fat*((1-t)**.8*min(1,.62+t*2.2)*(1+.18*math.sin(5*t+P+ph)))+.0015; dx=lean*t+.17*t**1.35*math.sin(ph+P-K_*t); dy=.11*t**1.35*math.cos(ph*1.7+P-K_*1.1*t)
                for i in range(n): a=2*PI*i/n; rr=r*(1+(.10+.22*t)*math.sin(3*a+ph+P+4*t)); o.append((dx+rr*math.cos(a),dy+rr*math.sin(a),t*hh))
            return o
        f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(ns) for i in range(n)]
        me=bpy.data.meshes.new("flame%d"%V); me.from_pydata(shape(0,1),[],f); me.materials.append(M["fireM"]); at=me.attributes.new("ht","FLOAT","POINT"); at.data.foreach_set("value",[t for t in T for _ in range(n)]); o=bpy.data.objects.new("flT",me); C.objects.link(o); smooth(o); o.shape_key_add(name="b")
        for i in range(1,4):
            k=o.shape_key_add(name="s%d"%i); hh=(1.12,.92,1.06)[i-1]; [setattr(d,"co",c) for d,c in zip(k.data,shape(i*PI/2,hh))]
            per=q.choice((5,6,5));
            for j in range(0,int(62*FPS/per)+2): k.value=1.0 if j%4==i else 0; k.keyframe_insert("value",frame=1+j*per)
        for fc in fcurves(me.shape_keys):
            for k in fc.keyframe_points: k.interpolation="LINEAR"
        o.hide_render=True; o.location=(0,0,-500); _FL.append(me)
def fire(P,s,spans,grow=None,seed=0,par=None,k=1.0,tall=1.0):
    """flames at the points P=[(x,y,z[,size factor])]; grow=(t0,t1): from small to full; k = how many flames per point"""
    if not _FL: _flames()
    q=random.Random(seed+len(P)); O=[]
    for p in P:
        for j in range(max(1,int(k)) if k>=1 else (1 if q.random()<k else 0)):
            z=s*(p[3] if len(p)>3 else 1)*q.uniform(.7,1.25)*(1 if j==0 else .62); o=bpy.data.objects.new("fl",q.choice(_FL)); C.objects.link(o); o.location=(p[0]+(0 if j==0 else q.uniform(-.3,.3)*s),p[1]+(0 if j==0 else q.uniform(-.2,.2)*s),p[2]-.04*s); o.rotation_euler[2]=q.uniform(-.5,.5); sc=(z,z,z*q.uniform(.95,1.45)*tall); o.scale=sc; o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
            if grow:
                d=(grow[1]-grow[0]); t0=grow[0]+q.uniform(0,.45)*d; keys(o,"scale",[(t0,(.001,)*3),(t0+.55*d,sc)]); visible(o,[(max(a,t0),b_) for a,b_ in spans if b_>t0])
            else: visible(o,spans)
            if par: o.parent=par
            O.append(o)
    return O
def firelight(x,y,z,e,spans,r=.6,seed=0,col=(1,.42,.12),grow=None):
    """flickering light of a fire"""
    l=bpy.data.lights.new("FIRE","POINT"); l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new("FIRE",l); o.location=(x,y,z); C.objects.link(o); q=random.Random(seed)
    for a,b in spans:
        for f in range(fr(a),fr(b)+1,2):
            u=1 if not grow else max(0,min(1,((f-1)/FPS-grow[0])/(grow[1]-grow[0]))); l.energy=e*u*(1+.16*math.sin(f*.9+seed)+q.uniform(-.13,.13)); l.keyframe_insert("energy",frame=f)
    visible(o,spans); return o
_SM={}
def _smokemat(name,c,e=0,gl=(1,.3,.06),dens=.75):
    m=bpy.data.materials.new(name); m.use_nodes=True; N,K=m.node_tree.nodes,m.node_tree.links.new; b=N["Principled BSDF"]; b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=1; b.inputs["Specular IOR Level"].default_value=0
    if e:
        g=N.new("ShaderNodeNewGeometry"); s=N.new("ShaderNodeSeparateXYZ"); K(g.outputs["Normal"],s.inputs[0]); r=N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value=.3; r.inputs["From Max"].default_value=-1; r.inputs["To Max"].default_value=e; K(s.outputs[2],r.inputs["Value"]); b.inputs["Emission Color"].default_value=(*gl,1); K(r.outputs[0],b.inputs["Emission Strength"])
    out=next(n for n in N if n.type=="OUTPUT_MATERIAL"); lw=N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; a=N.new("ShaderNodeMapRange"); a.interpolation_type="SMOOTHSTEP"; a.inputs["From Min"].default_value=.12; a.inputs["From Max"].default_value=.80; a.inputs["To Min"].default_value=dens; a.inputs["To Max"].default_value=0; K(lw.outputs["Facing"],a.inputs["Value"]); oi=N.new("ShaderNodeObjectInfo"); se=N.new("ShaderNodeSeparateColor"); K(oi.outputs["Color"],se.inputs[0]); mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; K(a.outputs[0],mu.inputs[0]); K(se.outputs[0],mu.inputs[1]); K(mu.outputs[0],b.inputs["Alpha"]); M[name]=m
def smoke(x,y,z,spans,n=14,h=7,s=1.5,drift=(1.2,.3),per=3.2,col="dark",seed=0,w=.8,fade_in=None):
    """round soft clouds that rise and spread; col: dark | black (night, glows from below) | white"""
    name="sm_"+col
    if name not in M: _smokemat(name,*dict(dark=((.10,.095,.095),.10),black=((.035,.032,.038),.55),white=((.62,.61,.60),0,(1,1,1),.20),grey=((.36,.35,.35),0,(1,1,1),.35))[col])
    if col not in _SM:
        L=[]
        for V in range(3):
            bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1)
            for v in bm.verts: v.co*=1+.26*noise.noise(v.co*1.5+Vector((V*9,0,0)))+.10*noise.noise(v.co*3.6+Vector((V*9,4,0)))
            me=bpy.data.meshes.new("puff"); bm.to_mesh(me); bm.free(); me.materials.append(M[name]); [setattr(p,"use_smooth",True) for p in me.polygons]; L.append(me)
        _SM[col]=L
    q=random.Random(seed+17); O=[]
    for i in range(n):
        o=bpy.data.objects.new("sm",_SM[col][i%3]); C.objects.link(o); o.visible_shadow=False; ph=i/n; x0,y0=x+q.uniform(-w,w),y+q.uniform(-w,w)*.6; sp=q.uniform(.85,1.2); ss=s*q.uniform(.7,1.25); rz=q.uniform(-1,1); D=(drift[0]*q.uniform(.7,1.4),drift[1]*q.uniform(.5,1.5))
        for a,b in spans:
            T0=a-ph*per
            while T0<b:
                for u,sc,al in((0,.18,0),(.10,.32,.9),(.55,.80,.8),(.995,1.15,0)):
                    t=T0+u*per; f=1+t*FPS; o.location=(x0+D[0]*h/7*u**1.3*2,y0+D[1]*u*2,z+h*sp*u); o.scale=(ss*sc,)*3; o.rotation_euler=(0,0,rz*u*1.5); o.color=(al if fade_in is None else al*max(0,min(1,(t-fade_in[0])/(fade_in[1]-fade_in[0]))),0,0,1)
                    [o.keyframe_insert(p,frame=f) for p in("location","scale","rotation_euler","color")]
                T0+=per
        for fc in fcurves(o):
            for k in fc.keyframe_points: k.interpolation="LINEAR"
        visible(o,spans); O.append(o)
    return O
def sparks(x,y,z,spans,n=70,up=2.6,spread=1.1,r=.022,r0=.8,seed=0,wind=.5,t0=None): return jet("sp%d_%d"%(seed,int(x*10)),(x,y,z),(wind,0,up),spread,n,r,(spans[0][0] if t0 is None else t0)-9*(t0 is None),spans[-1][1],spans,life=2.2,r0=r0,floor=-99,stretch=1.5,seed=seed,g=-.8,m="ember")
# ================= small things =================
def nailmesh(L=.09,m="nail",cutn=False):
    """old square nail, point down at z=0, head on top at z=L"""
    b=B(); w=L*.052; P=[(w*.10,0),(w*.62,L*.12),(w*.95,L*.45),(w,L*.955)]
    for (a,z1),(c,z2) in zip(P,P[1:]): b.poly([(-a,-a,z1),(a,-a,z1),(a,a,z1),(-a,a,z1),(-c,-c,z2),(c,-c,z2),(c,c,z2),(-c,c,z2)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    H=L*.125; n=8 if not cutn else 4; q=random.Random(5); R0=[H*q.uniform(.88,1.10) for _ in range(n)]; V=[(R0[i]*.92*math.cos(2*PI*(i+.5)/n),R0[i]*.92*math.sin(2*PI*(i+.5)/n),L*.945) for i in range(n)]+[(R0[i]*math.cos(2*PI*(i+.5)/n),R0[i]*math.sin(2*PI*(i+.5)/n),L*.968) for i in range(n)]+[(R0[i]*.45*math.cos(2*PI*(i+.5)/n+.2),R0[i]*.45*math.sin(2*PI*(i+.5)/n+.2),L) for i in range(n)]
    b.poly(V,[tuple(range(n))[::-1],tuple(range(2*n,3*n))]+[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in(0,1) for i in range(n)],m); return b.mesh("nailm")
def heap(name,me,n,r,h,loc,seed=0,flat=.35):
    """a heap of nails"""
    q=random.Random(seed); O=[];
    for i in range(n):
        a=q.uniform(0,2*PI); u=q.random()**.55; rr=r*u; z=h*(1-u)*q.uniform(.55,1.0)+.004; o=bpy.data.objects.new("nh",me); C.objects.link(o); o.rotation_euler=(PI/2+q.uniform(-flat,flat),q.uniform(0,6),q.uniform(0,2*PI)); L2=max(v.co.z for v in me.vertices)/2; o.location=Vector((rr*math.cos(a),rr*math.sin(a),z))-o.rotation_euler.to_matrix()@Vector((0,0,L2)); O.append(o)
    return grp(name,O,loc)
def person(name,coat="cBr",pants="cBk",hat=None,hair="hair",skirt=None,eye=True,cape=None,s=1.0):
    """hat: brim | cap | top | tricorn | bonnet | None. Front = +y"""
    g=figure(name,coat,pants,hair); r=g["root"]; h=[]
    if eye: eyes(g)
    if hat=="brim": h=[lathe("ht",[(.105,.150),(.215,.140),(.220,.150),(.112,.172),(.104,.255),(.075,.285),(.004,.290)],"cBk" if coat!="cBk" else "cBr",n=28,sy=1.08)]
    elif hat=="cap": h=[lathe("ht",[(.108,.140),(.122,.160),(.128,.190),(.112,.225),(.05,.250),(.004,.253)],"cBr" if coat!="cBr" else "cGr",n=28,sy=1.12),box("pk",(0,.125,.150),(.15,.10,.018),"cBk",.008)]
    elif hat=="top": h=[lathe("ht",[(.108,.155),(.175,.150),(.178,.162),(.112,.170),(.106,.38),(.118,.40),(.004,.405)],"cBk",n=28,sy=1.05)]
    elif hat=="bonnet": h=[lathe("ht",[(.112,.060),(.124,.12),(.120,.20),(.08,.245),(.004,.250)],"cCr",n=28,sy=1.0)]; h[0].location=(0,-.030,0)
    for o in h: o.parent=g["head"]
    if skirt: P=lathe("sk",[(.165,.98),(.20,.86),(.27,.45),(.33,.05),(.325,.03)],skirt,n=36,sy=.82); P.parent=r
    if cape: P=lathe("cp",[(.10,1.50),(.215,1.40),(.25,1.10),(.29,.62),(.285,.60)],cape,n=36,sy=.86); P.parent=r
    r.scale=(s,s,s); return g
def arms(g,t,L=None,Rr=None):
    """(shoulder x, shoulder y, elbow x) for the left and right arm at the second t"""
    for k,v,sx in(("L",L,-1),("R",Rr,1)):
        if v is None: continue
        for o,e in((g["sh"+k],(v[0],v[1]*1.0-sx*.10,0)),(g["el"+k],(v[2],0,0))): o.rotation_euler=e; o.keyframe_insert("rotation_euler",frame=fr(t))
def bend(g,L):
    """bow the whole body forward: [(t,angle)] by turning the hips back and the root forward"""
    for t,a in L:
        r=g["root"]; r.rotation_euler[0]=-a; r.keyframe_insert("rotation_euler",index=0,frame=fr(t))
        for k in("hipL","hipR"): g[k].rotation_euler[0]=a; g[k].keyframe_insert("rotation_euler",frame=fr(t))
# ================= trees =================
_TR={}
def pine_(V=0):
    if ("p",V) in _TR: return _TR["p",V]
    q=random.Random(V+3); b=B(); H=q.uniform(8.5,11.5); b.cyl(0,0,H*.35,.20,H*.75,"trunk",8,.08)
    for i in range(7):
        u=i/6; r=2.0*(1-u)**.9+.28; z=1.7+u*(H-2.6); m=q.choice(("needle","needle2")); n=13; V_=[(0,0,z+1.75*(1-.35*u))]+[(r*(1 if k%2 else .72)*q.uniform(.9,1.1)*math.cos(2*PI*k/(2*n)),r*(1 if k%2 else .72)*q.uniform(.9,1.1)*math.sin(2*PI*k/(2*n)),z-(.32 if k%2 else 0)) for k in range(2*n)]+[(0,0,z+.25)]
        b.poly(V_,[(0,1+k,1+(k+1)%(2*n)) for k in range(2*n)]+[(2*n+1,1+(k+1)%(2*n),1+k) for k in range(2*n)],m)
    _TR["p",V]=b.mesh("pine%d"%V); return _TR["p",V]
def tree_(V=0,cols=("foli","foli2","fol3")):
    if ("t",V,cols) in _TR: return _TR["t",V,cols]
    q=random.Random(V+11); b=B(); b.cyl(0,0,1.7,.20,3.4,"trunk",10,.11); [b.bar((0,0,2.5+.3*k),(1.0*math.cos(k*2.2),1.0*math.sin(k*2.2),3.7+.2*k),.10,.10,"trunk") for k in range(4)]
    for i in range(16):
        a=q.uniform(0,6.28); r=q.uniform(0,1.35); z=3.5+q.uniform(0,2.1)*(1-r/2.6); R1=q.uniform(.65,1.0); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=R1); of=Vector((i*3.1,V*7,0)); V_=[tuple(v.co*(1+.34*noise.noise(v.co*2.2+of))+Vector((r*math.cos(a),r*math.sin(a),z))) for v in bm.verts]; b.poly(V_,[tuple(v.index for v in f.verts) for f in bm.faces],q.choice(cols)); bm.free()
    _TR["t",V,cols]=b.mesh("tree%d"%V); return _TR["t",V,cols]
def forest(x0,x1,y0,y1,n,spans,kind="mix",s=(.85,1.25),seed=0,z=0,keep=None,gap=1.6):
    q=random.Random(seed+5); P=[]; O=[]; tries=0
    while len(P)<n and tries<n*30:
        tries+=1; x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if keep and keep(x,y): continue
        if any((x-a)**2+(y-c)**2<gap*gap for a,c in P[-160:]): continue
        P.append((x,y)); p=kind=="pine" or(kind=="mix" and q.random()<.5); o=inst("tr",pine_(q.randrange(3)) if p else tree_(q.randrange(3)),(x,y,z if not callable(z) else z(x,y)),q.uniform(0,6.28),q.uniform(*s)); visible(o,spans) if spans else None; O.append(o)
    return O
def ground(name,loc,w,d,m,spans=None): o=box(name,(loc[0],loc[1],loc[2]-.05),(w,d,.10),m,0); visible(o,spans) if spans else None; return o
def hills(x,y,w,d,h,m,spans,seed=0,n=60):
    o=terrain("hill",x,y,w,d,n,lambda a,c,N:-.6+h*max(0,.55+N.noise((a*.045+seed,c*.05,seed)))*min(1,max(0,(c-(y-d/2))/(d*.45))),m); visible(o,spans); return o
def parchment(name,loc,w=1.0,h=1.35,lines=9,seal=True,rot=None):
    b=B(); b.box(0,0,0,w,.012,h,"parch"); q=random.Random(name); b.box(0,-.009,h*.38,w*.62,.004,.055,"ink")
    for i in range(lines): L=w*.74*q.uniform(.72,1); b.box(-w*.37+L/2,-.009,h*.26-i*h*.060,L,.004,.016,"ink")
    o=b.obj(name+"b",bev=.004); P=[o]+[cyl("rl",(0,.0,s*h/2),.035,w+.02,"parch",rot=(0,PI/2,0),n=20) for s in(-1,1)]; e=empty(name,loc); parent(P,e)
    if rot: e.rotation_euler=rot
    if seal: s_=lathe("seal",[(.004,.018),(.06,.020),(.082,.012),(.095,.0),(.09,-.006)],"wax",(w*.27,-.012,-h*.36),n=24,rot=(PI/2,0,0)); s_.parent=e
    return e
def crown(name,s=1.0,loc=(0,0,0)):
    e=empty(name,loc); P=[lathe("cr",[(.098,0),(.104,.0),(.108,.035),(.104,.05),(.098,.05)],"goldp",n=40)]
    for i in range(8):
        a=2*PI*i/8; P+=[cyl("cp",(.103*math.cos(a),.103*math.sin(a),.078),.016,.07,"goldp",.004,n=10),ball("cb",(.103*math.cos(a),.103*math.sin(a),.120),.012,"goldp" if i%2 else "wax",seg=12)]
    P.append(ball("cv",(0,0,.045),.090,"wax",(1,1,.62),20)); parent(P,e); e.scale=(s,)*3; return e
def spanall(objs,spans): [visible(o,spans) for o in objs]
def smoothstep(u): u=max(0,min(1,u)); return u*u*(3-2*u)

# ================= sets =================
class Set:
    """with Set([(a,b)]):  everything made inside is only rendered in these seconds; things that already have their own visible() keep it"""
    def __init__(s,*spans): s.sp=[tuple(x) for x in spans]
    def __enter__(s): s.old=set(o.name for o in bpy.data.objects); return s
    def __exit__(s,*a):
        if a[0]: return False
        J=[]
        for p,q in sorted(s.sp):
            if J and p<=J[-1][1]+.01: J[-1][1]=max(q,J[-1][1])
            else: J.append([p,q])
        for o in bpy.data.objects:
            if o.name in s.old or o.type=="EMPTY" or o.name.startswith("flT"): continue
            if o.animation_data and o.animation_data.action and any(f.data_path=="hide_render" for f in fcurves(o)): continue
            o.hide_render=True; o.keyframe_insert("hide_render",frame=0)
            for p,q in J: o.hide_render=False; o.keyframe_insert("hide_render",frame=fr(p)); o.hide_render=True; o.keyframe_insert("hide_render",frame=fr(q))
def fstop(L):
    """depth of field per shot: [(second, f-number)]; big number = everything sharp"""
    for t,v in L: cam.dof.aperture_fstop=v; cam.dof.keyframe_insert("aperture_fstop",frame=fr(t))
    const(cam)
def torch(name):
    """burning stick; the flame end is at the origin, the grip 0.75 below"""
    e=empty(name); P=[cyl("ts",(0,0,-.40),.022,.80,"oakbz",.028,n=12),ball("tb",(0,0,-.02),.062,"char"+"z",(1,1,1.5),14)]; parent(P,e); return e
def drop(o,t0,t1,z0,z1,x=None,snd_=None,vol=1,pitch=1):
    """free fall from height z0 to z1, tiny bounce"""
    keys(o,"location",[(t0,z0),(t1,z1)],"QUAD",2)
    for fc in fcurves(o):
        if fc.data_path=="location" and fc.array_index==2:
            for k in fc.keyframe_points: k.easing="EASE_IN"
    if snd_: snd(snd_,t1,vol,**({"pitch":pitch} if pitch!=1 else {}))
def paperhouse(name,loc,s=1.0,m="paper"):
    """four walls and two roof halves of paper, each hinged at its lower edge: returns (root, dict of hinges)"""
    e=empty(name,loc); H={}; w,d,h,g=.30,.24,.20,.13; T=.004
    for k,(x,y,rz,L,gab) in dict(f=(0,-d/2,0,w,0),b=(0,d/2,PI,w,0),l=(-w/2,0,-PI/2,d,1),r=(w/2,0,PI/2,d,1)).items():
        q=empty(name+k,(x,y,0)); q.rotation_euler=(0,0,rz); b=B(); P=[(-L/2,0),(L/2,0),(L/2,h)]+([(0,h+g)] if gab else [])+[(-L/2,h)]; b.prism(P,0,T,m)
        if k=="f": b.box(0,-.002,.06,.055,.003,.12,"ink"); [b.box(a*.095,-.002,.12,.05,.003,.05,"ink") for a in(-1,1)]
        o=b.obj(name+k+"o",bev=0); o.parent=q; h2=empty(name+k+"h",(0,0,0)); h2.parent=q; o.parent=h2; q.parent=e; H[k]=h2
    for s_,k in((-1,"rf"),(1,"rb")):
        q=empty(name+k,(0,0,h+g+.004)); b=B(); L=math.hypot(g,d/2)+.025; b.box(0,s_*L/2,0,w+.04,L,T,m); o=b.obj(name+k+"o",bev=0); o.parent=q; q.parent=e; q.rotation_euler=(-s_*math.atan2(g,d/2),0,0); H[k]=q
    e.scale=(s,)*3; return e,H
# ================= from part 2 on =================
def loft(b,rows,m,closed=False,caps=True):
    """skin over rows of points (all rows the same length)"""
    n=len(rows[0]); F=[]
    for i in range(len(rows)-1):
        for k in range(n if closed else n-1): j=(k+1)%n; F.append((i*n+k,(i+1)*n+k,(i+1)*n+j,i*n+j))
    if caps: F+=[tuple(range(n)),tuple((len(rows)-1)*n+i for i in range(n))[::-1]]
    return b.poly([p for r in rows for p in r],F,m)
def ship(name,loc,s=1.0,guns=True,sails=True):
    """old sailing ship, 22 m, bow to +x, water line at z=0"""
    fabric_("sail",(.82,.74,.58)); b=B(); xs=[-10+20*i/24 for i in range(25)]
    def hw(x): u=(x+10)/20; return 2.75*(1-max(0,(u-.55)/.45)**2.4)*(1 if u>.12 else .80+1.66*u)+.03
    def dk(x): u=x/10; return 2.0+1.5*max(0,-u-.15)**1.2*1.6+.9*max(0,u-.45)
    R1=[]
    for x in xs:
        w,d=hw(x),dk(x); q=max(0,(x-7)/3); K=-1.6+1.9*q*q; R1.append([(x+(.9*q)*(k/16-.0),(-1 if k<8 else 1)*w*abs(math.sin(abs(k-8)/8*PI/2))**.55*(1-.12*max(0,(abs(k-8)/8-.6)/.4)),K+(d-K)*(abs(k-8)/8)**1.35) for k in range(17)])
    loft(b,R1,"tarredx"); 
    for s_ in(-1,1):
        for z_,m,h_ in((.62,"goldm_" if "goldm_" in M else "freshx",.30),(1.25,"oakbx",.12)):
            for x,x2 in zip(xs[1:-2],xs[2:-1]): f=lambda X:(X+.9*max(0,(X-7)/3)*.8,s_*(hw(X)*.985+.02),z_*dk(X)/2.0); b.bar(f(x),f(x2),.09,h_,m)
        if guns: [b.box(-7+i*1.6,s_*(hw(-7+i*1.6)+.03),.62*dk(-7+i*1.6)/2.0,.46,.10,.42,"hole") for i in range(9)]; [b.cyl(-7+i*1.6,s_*(hw(-7+i*1.6)+.20),.62*dk(-7+i*1.6)/2.0,.10,.45,"nail",10,rot=(PI/2,0,0)) for i in range(9)]
        for x,x2 in zip(xs[1:-1],xs[2:]): b.bar((x,s_*hw(x)*.90,dk(x)+.35),(x2,s_*hw(x2)*.90,dk(x2)+.35),.10,.10,"oakbx"); b.bar((x,s_*hw(x)*.90,dk(x)-.1),(x,s_*hw(x)*.90,dk(x)+.35),.07,.07,"oakbz")
    for x in xs[1:-1]: b.box(x,0,dk(x)-.22,.86,2*hw(x)*.90,.08,"freshx")
    b.box(-9.9,0,2.2,.12,4.0,2.4,"oakby"); [b.box(-9.98,(i-1.5)*.95,2.6,.05,.62,.8,"lit2") for i in range(4)]; b.bar((9.0,0,2.9),(14.2,0,5.0),.24,.24,"oakbx")
    M_=[(-6.0,11.0),(0,14.5),(5.4,12.4)]; S_=[]
    for mx,h in M_:
        b.cyl(mx,0,h/2+.6,.24,h,"oakbz",12,.11); b.cyl(mx,0,h*.60,.85,.35,"oakbz",14,.95)
        for zz,wy,hh in((h*.33+1.1,3.9,h*.30),(h*.63+.9,3.1,h*.25),(h*.88+.7,2.0,h*.16)):
            b.bar((mx+.25,-wy,zz+hh*.5),(mx+.25,wy,zz+hh*.5),.15,.15,"oakbx")
            if sails: loft(b,[[(mx+.35+1.0*math.sin(PI*u)*math.sin(PI*(.12+.80*v)),-wy*.94*(1+.06*u)+2*wy*.94*(1+.06*u)*v,zz+hh*.5-hh*1.02*u) for v in[k/8 for k in range(9)]] for u in[j/6 for j in range(7)]],"sail",caps=False)
        for s_ in(-1,1): [b.bar((mx-.6+.6*k,s_*2.55,dk(mx)+.3),(mx,s_*.2,h*.58),.035,.035,"ink") for k in range(3)]
        b.poly([(mx,0,h+1.0),(mx+1.7,.15,h+.8),(mx,0,h+.45)],[(0,1,2)],"cRd")
    o=b.obj(name+"o",bev=0); e=empty(name,loc); o.parent=e; e.scale=(s,)*3; return e
def stump(b,x,y,z=0,r=.34): b.cyl(x,y,z+.18,r*1.15,.40,"trunk",12,r*.95); b.cyl(x,y,z+.385,r*.92,.03,"cut",12)
def city(x0,rows,cols,meshes,dy=11.2,dx=4.66,y0=0,seed=0,spans=None):
    """rows of houses back to back with narrow streets; returns the places [(x,y,facing)]"""
    q=random.Random(seed); P=[]
    for j in range(rows):
        for k,(rz,yy) in enumerate(((0,0),(PI,5.3))):
            for i in range(cols):
                x=x0+(i-(cols-1)/2)*dx+(j%2)*1.5+q.uniform(-.05,.05); y=y0+j*(dy+4.6)+yy; inst("ct",meshes[q.randrange(len(meshes))],(x,y,0),rz); P.append((x,y,rz))
    return P
def brickobj(m="bricksolid"):
    """one loose brick .215 x .10 x .065"""
    if m not in M: bump(m_(m,(.50,.13,.07),.85),22,.5,.006); [bump(m_(m+str(i),c,.85),22,.5,.006) for i,c in enumerate(((.52,.14,.075),(.42,.095,.052),(.58,.19,.105)))]

# ================= from part 3 on =================
class Pieces(B):
    """like B, but every box and bar becomes its own object (.o = list), so that it can fly in"""
    def __init__(s,loc=(0,0,0),bev=0): B.__init__(s); s.o=[]; s.loc=Vector(loc); s.bev=bev
    def poly(s,V,F,m,T=None):
        q=B(); q.poly(V,F,m); T=T or Matrix(); o=bpy.data.objects.new("pc",q.mesh("pc")); C.objects.link(o); o.location=T.to_translation()+s.loc; o.rotation_euler=T.to_euler(); s.o.append(o); bevel(o,s.bev) if s.bev else None; return s
def on_slope(g,fz):
    """after walk(): the feet follow the height fz(x,y)"""
    F={fc.array_index:fc for fc in fcurves(g["root"]) if fc.data_path=="location"}
    for k in F[2].keyframe_points: f=k.co.x; k.co.y+=fz(F[0].evaluate(f),F[1].evaluate(f))
    F[2].update()
def link2(o,fa,fb,t0,t1,step=1):
    """a pole or rope (length 1 along x) between two moving points fa(t), fb(t)"""
    for f in range(fr(t0),fr(t1)+1,step):
        t=(f-1)/FPS; a,b_=Vector(fa(t)),Vector(fb(t)); d=b_-a; o.location=(a+b_)/2; o.rotation_euler=d.to_track_quat("X","Z").to_euler(); o.scale=(d.length,1,1); [o.keyframe_insert(p,frame=f) for p in("location","rotation_euler","scale")]
def pole(name,r=.03,m="oakbx"): b=B(); b.box(0,0,0,1,r*2,r*2,m); return b.obj(name,bev=0)
def easein(o):
    for fc in fcurves(o): [setattr(k,"easing","EASE_IN") for k in fc.keyframe_points]
def anvil(loc,s=1.0):
    b=B(); b.box(0,0,.36,.62,.52,.72,"oldz"); b.box(0,0,.76,.34,.26,.08,"nail"); b.box(0,0,.85,.20,.15,.12,"nail"); b.box(.02,0,.965,.50,.20,.12,"nail"); b.cyl(-.36,0,.975,.02,.26,"nail",20,.085,rot=(0,PI/2,0)); o=b.obj("anvil",bev=.012); o.location=loc; o.scale=(s,)*3; return o
def hammer(name,L=.36):
    e=empty(name); b=B(); b.bar((0,0,0),(L,0,0),.028,.034,"freshx"); b.box(0,0,-.005,.052,.052,.13,"nailb"); b.obj(name+"o",bev=.006).parent=e; return e
def ring(b,r0,r1,h,m,n=48,loc=(0,0,0),ax="z"):
    """flat ring (wheel rim)"""
    rows=[]
    for i in range(n+1): a=2*PI*i/n; rows.append([{"z":(r*math.cos(a)+loc[0],r*math.sin(a)+loc[1],z+loc[2]),"y":(r*math.cos(a)+loc[0],z+loc[1],r*math.sin(a)+loc[2]),"x":(z+loc[0],r*math.cos(a)+loc[1],r*math.sin(a)+loc[2])}[ax] for r,z in((r0,-h/2),(r1,-h/2),(r1,h/2),(r0,h/2))])
    return loft(b,rows,m,closed=True,caps=False)
# ================= from part 4 on =================
def toy(m,rf,ch=True):
    """small model house about 1 x .8 x 1.2"""
    b=B(); b.box(0,0,.35,.95,.80,.70,m); b.prismx([(-.40,.70),(.40,.70),(0,1.18)],-.475,.475,m); [b.box(0,s*.27,.98,1.10,.66,.06,rf,(-s*.876,0,0)) for s in(-1,1)]; b.box(-.18,-.41,.22,.20,.03,.44,"oakbz"); b.box(.20,-.41,.38,.24,.03,.22,"pane"); b.box(.20,-.415,.38,.03,.03,.22,"whtz"); [b.box(.20+k*.14,-.415,.38,.03,.04,.27,"whtz") for k in(-1,1)]
    if ch: b.box(.27,.12,1.13,.13,.13,.34,"bred")
    return b
CROWS=((5.2,0),(16.8,PI),(32.2,0),(43.8,PI),(59.2,0),(70.8,PI),(86,0))
def chicago(X,ground_="meadow",lake=True,roads="dry"):
    """streets of the prairie town; returns the places of the houses [(x,y,rz,row)]"""
    ground("gch",(X,60,0),460,320,ground_); b=B(); [b.box(X+x,70,.02,5.2,170,.04,roads) for x in(-60,-36,-12,12,36,60)]; [b.box(X,y,.025,190,5.2,.04,roads) for y in(-2.5,24.5,51.5,78.5)]; b.obj("strs",bev=0)
    if lake: box("lake",(X+110,60,.03),(90,300,.06),"pud",0)
    return [(X+cx+(i-1)*6.2,y,rz,r_) for r_,(y,rz) in enumerate(CROWS) for cx in(-72,-48,-24,0,24,48) for i in range(3)]
CKIND=(("fresh",2,0),("old",2,1),("wht",1,0),("butter",2,0),("blu",2,1),("fresh",1,0))
def cmeshes(lit=0): return [chouse(5,7.5,fl,i,m,shop=bool(sh),lit=lit).mesh("c%d"%i) for i,(m,fl,sh) in enumerate(CKIND)]
def pop(o,t,d=.3,sz=1.0,axis=False):
    """grows out of the ground at t with a small bounce"""
    f=(lambda v:(sz,sz,sz*v)) if axis else (lambda v:(sz*v,)*3); keys(o,"scale",[(t,f(.001)),(t+d*.6,f(1.12)),(t+d,f(1))])
def cut_holds(cuts):
    """not needed in the long parts: every shot has its own things, so all movements run on through the cuts"""
# ================= from part 5 on =================
def stave(name,loc,s=1.0):
    """old Norwegian wooden church: dark, tarred, roof above roof, small turret, dragon heads"""
    b=B(); T="tarred"
    def tier(w,d,z,h,g,y=0,over=.35):
        n=int(w/.22); b.box(0,y,z+h/2,w-.06,d-.06,h,"oakbz"); [b.box(-w/2+(i+.5)*w/n,y+s_*d/2,z+h/2,w/n-.02,.06,h,T+"z") for i in range(n) for s_ in(-1,1)]; n=int(d/.22); [b.box(s_*w/2,y-d/2+(i+.5)*d/n,z+h/2,.06,d/n-.02,h,T+"z") for i in range(n) for s_ in(-1,1)]
    def gab(w,d,z,g,y=0,over=.3,rows=7):
        q=B(); roof(q,d,w,0,g,T,over,"x",rows,.06,"oakbx"); b.add(q,(0,y,z),PI/2); b.prism([(-w/2,z),(w/2,z),(0,z+g-.05)],y-d/2+.02,y+d/2-.02,"oakbz"); n=int(w/.24)
        for i in range(n): x=-w/2+(i+.5)*w/n; h=(1-abs(x)/(w/2))*g; b.box(x,y-d/2-.01,z+h/2,w/n-.02,.05,max(.05,h),T+"z")
    def skirt(w,d,z,o,h,y=0):   # leaning roof around a tier
        for s_ in(-1,1):
            for k in range(4): u=(k+.5)/4; b.box(0,y+s_*(d/2+o*(1-u)),z+h*u,w+2*o*(1-u)+.12,o/4*1.5,.07,T+"x",(s_*math.atan2(h,o),0,0)) ; b.box(s_*(w/2+o*(1-u)),y,z+h*u,o/4*1.5,d+2*o*(1-u)+.12,.07,T+"y",(0,-s_*math.atan2(h,o),0))
    b.box(0,1.2,.2,8.6,12.2,.4,"bstone"); tier(7.4,10.8,.4,2.1,0,1.2); skirt(5.6,9.0,2.45,1.35,1.5,1.2); tier(5.6,9.0,2.5,3.2,0,1.2); skirt(4.0,7.4,5.6,1.15,1.6,1.2); tier(4.0,7.4,5.7,2.6,0,1.2); gab(4.0,7.4,8.2,3.3,1.2)
    tier(1.7,1.7,10.4,1.5,0,1.2); skirt(1.2,1.2,11.8,.45,.7,1.2); b.box(0,1.2,12.6,1.1,1.1,1.0,"oakbz"); b.cyl(0,1.2,14.4,.95,2.8,"tarredz",4,.04,rot=(0,0,PI/4))
    # the porch with its own steep gable, the door, dragon heads
    q=B(); b.box(0,-4.75,1.6,2.3,1.7,2.4,"oakbz"); [b.box(-1.15+(i+.5)*.23,-5.62,1.5,.20,.06,2.2,T+"z") for i in range(10) if not 2<i<7]; gab(2.5,2.2,2.7,2.3,-4.7,.25,5); door(b,0,-5.60,.4,.95,2.0,m="oakbz",frame="oakbz")
    def dragon(y,z,k,dy=-1):
        P=crom([(0,y,z),(0,y+dy*.35*k,z+.30*k),(0,y+dy*.55*k,z+.75*k),(0,y+dy*.95*k,z+1.0*k),(0,y+dy*1.25*k,z+.82*k)],4); [b.bar(a,c,.13*k,.16*k,"oakbx") for a,c in zip(P,P[1:])]
    dragon(-2.7,11.4,1.0); dragon(5.1,11.4,1.0,1); dragon(-5.95,4.95,.7); b.box(0,1.2,16.1,.06,.06,.8,"goldp"); b.box(0,1.2,16.2,.42,.06,.06,"goldp")
    o=b.obj(name,loc,0,.012); o.scale=(s,)*3; return o
def falu_house(w=6.4,d=4.8,h=2.9,g=2.2): return whouse(w,d,h,g,"falu","rtile","whtz","sagez","pane",True,(-2.05,2.05),True,porch=False,bars=(1,2))
def loco(name):
    """old steam train engine, 7 m, front to +x"""
    e=empty(name); b=B(); b.cyl(1.0,0,1.75,.72,3.9,"cBkm",26,rot=(0,PI/2,0)); [b.cyl(-.7+1.1*i,0,1.75,.745,.08,"goldp",26,rot=(0,PI/2,0)) for i in range(4)]; b.cyl(3.0,0,1.75,.70,.18,"nail",26,rot=(0,PI/2,0)); b.cyl(3.12,0,1.75,.16,.10,"goldp",16,rot=(0,PI/2,0)); b.cyl(2.35,0,2.85,.20,.95,"cBkm",18,.20); b.cyl(2.35,0,3.42,.24,.34,"cBkm",18,.42); b.cyl(1.0,0,2.62,.30,.5,"goldp",18,.22); b.cyl(-.1,0,2.58,.22,.36,"cBkm",18,.16)
    b.box(-1.95,0,2.05,1.9,1.75,2.0,"cRdm"); b.box(-1.95,0,3.12,2.3,2.0,.12,"cBkm"); [b.box(-1.8,s*.89,2.45,.85,.03,.75,"lit2") for s in(-1,1)]; b.box(.6,0,.92,5.8,1.2,.22,"nail"); b.box(3.55,0,.70,.16,1.7,.26,"cRdm"); [b.bar((3.6,k*.18,.72),(4.15,k*.07,.18),.05,.05,"nail") for k in range(-4,5)]; b.cyl(3.25,0,2.62,.17,.26,"goldp",16,rot=(0,PI/2,0)); b.cyl(3.40,0,2.62,.14,.03,"lit",16,rot=(0,PI/2,0))
    o=b.obj(name+"o",bev=.012); o.parent=e; W=[]
    for x,r in((-1.7,.58),(-.35,.58),(1.0,.58),(2.3,.32),(3.05,.32)):
        for s in(-1,1):
            q=B(); ring(q,r-.10,r,.12,"nail",26,ax="y"); [q.box(0,0,0,2*r-.14,.05,.05,"cRdm",(0,PI*k/4,0)) for k in range(4)]; q.cyl(0,0,0,.09,.16,"goldp",12,rot=(PI/2,0,0)); w=q.obj(name+"w",bev=0); w.location=(x,s*.72,r); w.parent=e; W.append((w,r))
    return e,W
def boxcar(name,m="falu",L=6.0):
    e=empty(name); b=B(); n=int(L/.24); [b.box(-L/2+(i+.5)*L/n,s*1.05,1.95,L/n-.015,.06,2.1,m+"z") for i in range(n) for s in(-1,1)]; [b.box(s*L/2,0,1.95,.08,2.1,2.1,m+"y") for s in(-1,1)]; b.box(0,0,1.95,L-.1,2.0,2.0,"hole"); b.box(0,0,3.06,L+.3,2.35,.12,"oldx"); b.box(0,0,.80,L,1.9,.20,"nail"); [b.box(0,s*1.11,1.95,1.7,.05,2.0,"oldz") for s in(-1,1)]; [b.bar((k*.8,s*1.15,1.0),(-k*.8,s*1.15,2.9),.09,.04,"whtx") for s in(-1,1) for k in(1,)]; o=b.obj(name+"o",bev=.01); o.parent=e; W=[]
    for x in(-L*.36,-L*.22,L*.22,L*.36):
        for s in(-1,1): q=B(); q.cyl(0,0,0,.36,.12,"nail",24,rot=(PI/2,0,0)); q.box(0,-s*0-.0,0,.5,.14,.05,"cRdm"); w=q.obj(name+"w",bev=0); w.location=(x,s*.72,.36); w.parent=e; W.append((w,.36))
    return e,W
m_("cBkm",(.03,.032,.037),.32,Metallic=.5,Coat_Weight=.5); m_("cRdm",(.45,.045,.03),.35,Coat_Weight=.6)
