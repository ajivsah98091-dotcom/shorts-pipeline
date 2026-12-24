"""10K 01 The Christmas bill. One dollhouse at night (x -2.2..2.2, y -1.5..1.5, front open) in a snowy garden; presents move with motion.npz (made by sim.py)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
import numpy as np
END=25.65; BURST=9.25
IN=[(0,7.55),(21.4,99)]; OUT=[(7.55,21.4)]
# ---------- materials ----------
def glow(name,col,e,sample=False):
    m=mat(name,col,.5); b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=e
    if not sample: m.cycles.emission_sampling="NONE"
    M[name]=m; return m
def paper_(name,c1,c2=None,kind=None,sc=9):
    m=mat(name,c1,.42,Coat_Weight=.25); n=m.node_tree; b=n.nodes["Principled BSDF"]
    if kind:
        tc=n.nodes.new("ShaderNodeTexCoord"); mx=n.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.inputs[6].default_value=(*c1,1); mx.inputs[7].default_value=(*c2,1)
        r=n.nodes.new("ShaderNodeMath"); r.operation="LESS_THAN" if kind=="dots" else "GREATER_THAN"
        if kind=="dots": t=n.nodes.new("ShaderNodeTexVoronoi"); t.inputs["Scale"].default_value=sc; t.inputs["Randomness"].default_value=.15; r.inputs[1].default_value=.27
        else: t=n.nodes.new("ShaderNodeTexWave"); t.bands_direction="DIAGONAL"; t.inputs["Scale"].default_value=sc*.18; r.inputs[1].default_value=.5
        n.links.new(tc.outputs["Object"],t.inputs["Vector"]); n.links.new(t.outputs["Distance" if kind=="dots" else "Fac"],r.inputs[0]); n.links.new(r.outputs[0],mx.inputs[0]); n.links.new(mx.outputs[2],b.inputs["Base Color"])
    M[name]=m; return m
RED,GOLD_,GREEN,NAVY,CREAM=(.72,.035,.055),(.95,.50,.06),(.08,.62,.30),(.025,.05,.16),(.88,.83,.72)
paper_("pRed",RED); paper_("pGold",GOLD_,(1,.80,.42),"dots",8); paper_("pCream",CREAM,RED,"stripe",9); paper_("pNavy",(.04,.09,.30),(1,.72,.25),"dots",9); paper_("pWhite",(.90,.89,.86),(.95,.55,.10),"dots",10); paper_("pGreen",GREEN,(.75,1,.80),"dots",8)
M["rGold"]=mat("rGold",(1.0,.58,.12),.22,Metallic=.55); M["rRed"]=mat("rRed",(.75,.03,.05),.3); M["rWhite"]=mat("rWhite",(.92,.90,.86),.35)
M["snow"]=bump(mat("snow",(.80,.85,.95),.75,Sheen_Weight=.2),7,.35,.05); M["wallN"]=bump(mat("wallN",(.045,.095,.21),.85),60,.08); M["panel"]=mat("panel",(.055,.115,.25),.6)
M["wallE"]=wood("wallE",(.40,.07,.06),(.30,.04,.04),1,.6); M["cut"]=mat("cut",(.86,.80,.68),.6); M["slate"]=bump(mat("slate",(.05,.06,.10),.7),30,.4,.01); M["brick"]=bump(mat("brick",(.36,.12,.08),.9),40,.5,.01)
M["fir"]=mat("fir",(.030,.125,.050),.6); M["firD"]=mat("firD",(.010,.045,.022),.9); M["firB"]=mat("firB",(.018,.060,.055),.8); M["trunk"]=mat("trunk",(.16,.08,.04),.9)
glow("mint",(.06,.62,.30),.10); glow("mintD",(.02,.24,.12),.02); glow("bulbW",(1,.62,.22),14); glow("star",(1,.55,.10),1.3); glow("win",(1,.60,.25),3); 
M["coin"]=mat("coin",(1.0,.62,.13),.24,Metallic=.85); M["bRed"]=mat("bRed",(.75,.03,.05),.12,Coat_Weight=1.0); M["bWhite"]=mat("bWhite",(.92,.90,.86),.2); M["gold"]=mat("gold",(1.0,.47,.03),.35,Metallic=.35,Emission_Strength=.10); M["gold"].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,.55,.08,1)
M["green3"]=mat("green3",(.10,.80,.40),.35,Emission_Strength=.3); M["green3"].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(.1,.8,.4,1)
M["skin"]=mat("skin",(.62,.38,.26),.6); M["hair1"]=mat("hair1",(.06,.03,.02),.7); M["hair2"]=mat("hair2",(.30,.13,.05),.7); M["jean"]=fabric("jean",(.05,.09,.22)); M["boot"]=mat("boot",(.05,.03,.02),.5)
M["coatR"]=fabric("coatR",(.70,.05,.06),120,.5); M["coatC"]=fabric("coatC",(.82,.74,.58),120,.5); M["coatG"]=fabric("coatG",(.95,.52,.08),120,.5); M["knit"]=fabric("knit",(.90,.88,.84),70,.9)
M["rugR"]=fabric("rugR",(.26,.018,.025),70,1); M["rugG"]=fabric("rugG",(.62,.40,.14),70,1)
# ---------- presents ----------
def rawbox(V,F,I,c,d,mi):
    k=len(V); x,y,z=[q/2 for q in d]; V+=[(c[0]+a,c[1]+b,c[2]+e) for a in(-x,x) for b in(-y,y) for e in(-z,z)]
    for f in[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]: F.append(tuple(k+q for q in f)); I.append(mi)
def bake(me,bev,seg=2):
    t=bpy.data.objects.new("t",me); C.objects.link(t); b=t.modifiers.new("b","BEVEL"); b.width=bev; b.segments=seg; b.limit_method="NONE"; t.modifiers.new("w","WEIGHTED_NORMAL")
    for p in me.polygons: p.use_smooth=True
    n=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); return n
def giftmesh(pm,rm):
    """unit box (1x1x1) with lid, ribbon and bow; scaled per present"""
    V,F,I=[],[],[]
    rawbox(V,F,I,(0,0,-.06),(.95,.95,.87),0); rawbox(V,F,I,(0,0,.40),(1,1,.20),0)
    for a,b in((.13,.975),(.975,.13)): rawbox(V,F,I,(0,0,-.06),(a,b,.885),1)
    for a,b in((.13,1.025),(1.025,.13)): rawbox(V,F,I,(0,0,.40),(a,b,.225),1)
    me=bpy.data.meshes.new("gift"); me.from_pydata(V,[],F); me.materials.append(M[pm]); me.materials.append(M[rm])
    for p,i in zip(me.polygons,I): p.material_index=i
    me=bake(me,.012)
    # bow: four loops made of a flat band
    v=[tuple(q.co) for q in me.vertices]; f=[tuple(p.vertices) for p in me.polygons]; idx=[p.material_index for p in me.polygons]
    for a0,s in((45,1),(135,1),(225,1),(315,1),(0,.7),(180,.7)):
        a=math.radians(a0); u=Vector((math.cos(a),math.sin(a),0)); w=Vector((-u.y,u.x,0)); n=12; k=len(v)
        for i in range(n+1):
            t=math.pi*2*i/n; r=.17*s*(1-math.cos(t))*.62; h=.505+.105*s*(math.sin(t)*.8+.8*(1-math.cos(t))*.5)
            p=u*r+Vector((0,0,h)); hw=.055*(.45+.55*math.sin(t/2)); v+=[tuple(p+w*hw),tuple(p-w*hw)]
            if i: q=k+2*i; f.append((q-2,q-1,q+1,q)); idx.append(1)
    m2=bpy.data.meshes.new("gift"); m2.from_pydata(v,[],f); m2.materials.append(M[pm]); m2.materials.append(M[rm])
    for p,i in zip(m2.polygons,idx): p.material_index=i; p.use_smooth=True
    return m2
G=[giftmesh(*q) for q in(("pRed","rGold"),("pGold","rRed"),("pCream","rGold"),("pNavy","rGold"),("pWhite","rRed"),("pRed","rWhite"))]; Gg=giftmesh("pGreen","rGold")
def gift(me,loc,sz,rot=(0,0,0),name="gift"):
    o=bpy.data.objects.new(name,me); o.location=loc; o.scale=sz; o.rotation_euler=rot; C.objects.link(o); return o
def setkeys(o,path,frames,vals,interp=1):
    o.keyframe_insert(path,frame=1)
    for i,fc in enumerate([c for c in fcurves(o) if c.data_path==path]):
        n=len(frames); fc.keyframe_points.add(n-len(fc.keyframe_points)); a=np.empty(n*2,np.float32); a[0::2]=frames; a[1::2]=vals[:,fc.array_index]; fc.keyframe_points.foreach_set("co",a); fc.keyframe_points.foreach_set("interpolation",[interp]*n); fc.update()
Z=np.load("motion.npz"); P,Q=Z["P"],Z["Q"]; P[...,1]=np.where(P[...,1]<-4.0,-8.0-P[...,1],P[...,1]);   # an invisible wall keeps them away from the camera and the number
NF=len(P); presents=[]
rq=random.Random(5); order=[0,1,2,3]+[rq.choice((0,0,1,1,1,2,3,3,3,4,4,5)) for i in range(4,P.shape[1])]
for j in range(P.shape[1]):
    s=int(Z["start"][j]); g=int(Z["group"][j]); o=gift(G[order[j]],(0,0,0),tuple(float(x) for x in Z["size"][j]),name="p%03d"%j); o.rotation_mode="QUATERNION"
    fs=np.arange(s,NF+1); p=P[s-1:,j]; q=Q[s-1:,j]
    mv=np.abs(np.diff(p,axis=0)).max(1)+np.abs(np.diff(q,axis=0)).max(1)>2e-4; keep=np.ones(len(fs),bool); keep[1:-1]=mv[:-1]|mv[1:]
    setkeys(o,"location",fs[keep],p[keep]); setkeys(o,"rotation_quaternion",fs[keep],q[keep])
    if s>1 and g==1 and s<fr(BURST): 
        sz=tuple(o.scale)
        for f,k in((s,.05),(s+4,1)): o.scale=[x*k for x in sz]; o.keyframe_insert("scale",frame=f)
    visible(o,[((s-1)/FPS,12.7)]); presents.append(o)
# ---------- fir trees ----------
def fir(name,h,R,m,md,levels=26,step=.024,nl=.075,seed=1,base=.16,sm=1):
    r=random.Random(seed); v,f,idx=[],[],[]
    for l in range(levels):
        t=(l+.5)/levels; z=h*(base+(1-base-.03)*t); L0=R*(1-t)**.85+.03*h/2; nb=int(7+13*(1-t))
        for b in range(nb):
            a=2*math.pi*(b+r.random()*.6)/nb+l*.7; L=L0*r.uniform(.86,1.08); u=Vector((math.cos(a),math.sin(a),0)); w=Vector((-u.y,u.x,0)); ns=max(3,int(L/step))
            for i in range(ns):
                q=(i+.5)/ns; p=u*(L*q)+Vector((0,0,z-.34*L*q+.20*L*q*q+r.uniform(-.006,.006)))
                for sd in(-1,1,0):
                    ln=nl*(1.05-.45*q)*r.uniform(.8,1.15); d=(u*.75+w*sd*.8+Vector((0,0,.22 if sd else .75))).normalized()*ln; k=len(v); s_=(w if sd==0 else u)*nl*.10
                    v+=[tuple(p-s_),tuple(p+s_),tuple(p+d)]; f.append((k,k+1,k+2)); idx.append(0)
    n=20; k=len(v); v+=[(R*.60*math.cos(2*math.pi*i/n),R*.60*math.sin(2*math.pi*i/n),h*(base+.0)) for i in range(n)]+[(0,0,h*.97)]
    for i in range(n): f.append((k+i,k+(i+1)%n,k+n)); idx.append(1)
    f.append(tuple(k+i for i in range(n))[::-1]); idx.append(1)
    k=len(v); v+=[(.045*h/2*math.cos(2*math.pi*i/12),.045*h/2*math.sin(2*math.pi*i/12),zz) for zz in(0,h*(base+.05)) for i in range(12)]
    for i in range(12): f.append((k+i,k+(i+1)%12,k+12+(i+1)%12,k+12+i)); idx.append(2)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f)
    for x in(m,md,"trunk"): me.materials.append(M[x])
    me.polygons.foreach_set("material_index",idx); return me
def balls(name,pts,r,m,seg=12):
    """many small spheres in one mesh"""
    v,f=[],[]; ri=seg//2
    for c in pts:
        k=len(v); rr=c[3] if len(c)>3 else r
        for i in range(ri+1):
            for j in range(seg): a=math.pi*i/ri; b=2*math.pi*j/seg; v.append((c[0]+rr*math.sin(a)*math.cos(b),c[1]+rr*math.sin(a)*math.sin(b),c[2]+rr*math.cos(a)))
        for i in range(ri):
            for j in range(seg): f.append((k+i*seg+j,k+(i+1)*seg+j,k+(i+1)*seg+(j+1)%seg,k+i*seg+(j+1)%seg))
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),m); smooth(o); return o
def spots(h,R,n,turns,base=.16,off=0,push=1.0):
    out=[]
    for i in range(n):
        t=((i+.5)/n)**.8*.93; a=2*math.pi*turns*t+off; rr=(R*(1-t)**.85+.03*h/2)*.93*push; out.append((rr*math.cos(a),rr*math.sin(a),h*(base+(1-base-.03)*t)-.12*rr,a))
    return out
def starmesh(name,r,m,d=.04):
    v=[(0,-d,0),(0,d,0)]+[((r if i%2==0 else r*.45)*math.sin(math.pi*i/5),0,(r if i%2==0 else r*.45)*math.cos(math.pi*i/5)) for i in range(10)]
    f=[(0,2+(i+1)%10,2+i) for i in range(10)]+[(1,2+i,2+(i+1)%10) for i in range(10)]; me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); return link(bpy.data.objects.new(name,me),m)
TX,TY=-.85,.55; TH,TR=2.12,.80
xt=empty("XMAS",(TX,TY,0)); fo=bpy.data.objects.new("fir",fir("fir",TH,TR,"fir","firD",28,.021,.075)); C.objects.link(fo); st=starmesh("star",.15,"star"); st.location=(0,-.02,TH+.10)
sp=spots(TH,TR,150,9); xl=balls("lights",[(a,b,c,.013) for a,b,c,_ in sp],.013,"bulbW",8)
bb=spots(TH,TR,46,5.5,off=1.3); cols=("bRed","coin","bWhite"); bl=[balls("bauble",[(a,b,c-.04,.048) for a,b,c,_ in bb[q::3]],.045,cols[q],16) for q in range(3)]
stand=cyl("stand",(0,0,.06),.17,.12,"brass",.14); parent([fo,st,xl,stand,*bl],xt)
# ---------- house ----------
floor_=[box("fl",(-2.2+.2*(i+.5),0,-.02),(.197,3.0,.04),"floorU",.002,1) for i in range(22)]
porch=[box("fl",(-3.2+.2*(i+.5),-3.6,-.021),(.197,4.2,.04),"floorU",.002,1) for i in range(32)]+[box("fs",(s*2.31,-3.3,1.9),(.18,3.6,3.8),"wallN",0) for s in(-1,1)]
for o in porch: visible(o,IN)
def wallpoly(name,pts,y,th,m,hole=None):
    """front view outline -> slab; optional window hole (x0,x1,z0,z1)"""
    import bmesh
    if hole:
        x0,x1,z0,z1=hole; o=[]; X0=min(p[0] for p in pts); X1=max(p[0] for p in pts); zt=2.72
        for a,b,c,d in((X0,x0,0,zt),(x1,X1,0,zt),(x0,x1,0,z0),(x0,x1,z1,zt)): o.append(box(name,((a+b)/2,y,(c+d)/2),(b-a,th,d-c),m,0))
        return o
    v=[(x,y+s*th/2,z) for s in(-1,1) for x,z in pts]; n=len(pts); f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); return [link(bpy.data.objects.new(name,me),m)]
WX,WZ,WW,WH=.98,1.55,1.24,1.36
wallpoly("backw",[(-2.2,0),(2.2,0)],1.56,.12,"wallN",(WX-WW/2,WX+WW/2,WZ-WH/2,WZ+WH/2))
wallpoly("gable",[(-2.2,2.72),(2.2,2.72),(0,4.86)],1.56,.12,"pine")
box("gbase",(0,1.55,.09),(4.4,.05,.18),"trim",.01); [box("rail",((a+b)/2,1.485,.98),(b-a,.03,.05),"panel",.008) for a,b in((-2.2,WX-WW/2-.075),(WX+WW/2+.075,2.2))]
for i in range(-4,5):
    x=i*.52-.1
    if abs(x-WX)<WW/2+.05: continue
    box("pn",(x,1.49,.57),(.40,.02,.66),"panel",.012)
# window
for x in(-1,1): box("wf",(WX+x*(WW/2+.03),1.50,WZ),(.09,.12,WH+.14),"trim",.012); 
for z in(-1,1): box("wf",(WX,1.494,WZ+z*(WH/2+.03)),(WW+.156,.12,.094),"trim",.012)
box("sill",(WX,1.44,WZ-WH/2-.09),(WW+.26,.20,.05),"trim",.012); box("mu",(WX,1.55,WZ),(.045,.05,WH),"trim",.008); box("mu",(WX,1.544,WZ+.12),(WW,.05,.045),"trim",.008)
balls("winlights",[(WX+(WW/2+.05)*math.cos(a)*1.0*min(1/max(abs(math.cos(a)),1e-3),1/max(abs(math.sin(a)),1e-3)),1.42,WZ+(WH/2+.05)*math.sin(a)*min(1/max(abs(math.cos(a)),1e-3),1/max(abs(math.sin(a)),1e-3)),.016) for a in[2*math.pi*i/44 for i in range(44)]],.016,"bulbW",8)
sidesw=[]
for s in(-1,1):
    box("sw",(s*2.23,0,1.36),(.05,3.1,2.72),"wallN",0); box("swo",(s*2.33,0,1.33),(.14,3.24,2.76),"wallE",0); box("swc",(s*2.29,-1.56,1.36),(.20,.06,2.74),"cut",.012)
tall=[box('tb',(0,1.47,4.6),(4.6,.05,3.9),'wallN',0)]+[box('ts',(q*2.23,-1.5,4.6),(.05,6.4,3.8),'wallN',0) for q in(-1,1)]
for o in tall: visible(o,[(2.75,7.55)])
af=[box("af",(0,0,2.66),(4.4,3.1,.12),"oakx",0),box("afc",(0,-1.56,2.66),(4.78,.07,.17),"cut",.012)]
visible(af[0],[(0,2.75),(7.55,99)]); visible(af[1],OUT)
visible(box('afx',(0,-2.351,2.66),(4.38,1.6,.12),'oakx',0),[(0,2.75),(21.4,99)])
# roof halves: hinge empties at the ridge, everything of a half hangs on them
ang=math.atan2(2.16,2.55); RL=math.hypot(2.16,2.55)+.30; roof=[]
for s in(-1,1):
    e=empty("ROOF%d"%s,(s*RL/2*math.cos(ang),0,4.98-RL/2*math.sin(ang))); e.rotation_euler=(0,s*ang,0)
    q=[box("rs",(0,0,-.05),(RL,3.5,.10),"slate",.01),box("ru",(0,0,-.115),(RL-.05,3.3,.03),"pine",0),box("rc",(0,-1.74,-.06),(RL,.05,.18),"cut",.012)]
    sn=box("rsn",(0,.02,.07),(RL+.10,3.62,.17),"snow",.08,5); q.append(sn)
    q.append(balls("rl",[(-RL/2+RL*(i+.5)/17,-1.80,-.07-.03*(i%2),.034) for i in range(17)],.034,"bulbW",10))
    if s>0: q+=[box("ch",(.25,.55,.45),(.42,.42,1.1),"brick",.02,rot=(0,-ang,0)),box("chs",(-.15,.55,.94),(.52,.52,.13),"snow",.05,4,rot=(0,-ang,0))]
    parent(q,e); roof.append((s,e))
# ---------- garden ----------
def gz(x,y): d=max(0,math.hypot(x*.8,y)-7); return .05*math.sin(x*.9+1)*math.cos(y*.7)*(0 if abs(x)<2.6 and abs(y)<2 else 1)+.05*d*(1 if y>0 else .0)
n=70; v=[(-30+60*i/n,-20+60*j/n,gz(-30+60*i/n,-20+60*j/n)-.06) for j in range(n+1) for i in range(n+1)]; me=bpy.data.meshes.new("ground"); me.from_pydata(v,[],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]); gr=link(bpy.data.objects.new("ground",me),"snow"); smooth(gr)
bf=fir("bfir",4,1.25,"firB","firD",16,.09,.30,seed=3)
r_=random.Random(7)
for x,y,s in[(-5.6,3.4,1.25),(-4.2,6.2,1.5),(-7.6,5.5,1.7),(-1.4,8.2,1.45),(1.6,9.2,1.75),(4.6,7.6,1.35),(7.2,6.4,1.7),(9.8,8.8,2.0),(-10.5,8.0,1.9),(-3.0,11.5,2.0),(5.5,12.0,2.2),(12.5,6.0,1.6),(0.2,12.5,2.0),(-6.8,10.8,2.1),(9.0,3.0,1.3),(-9.2,1.0,1.4)]:
    o=bpy.data.objects.new("bfir",bf); o.location=(x,y,gz(x,y)-.15); o.scale=(s,s,s); o.rotation_euler[2]=r_.random()*6; C.objects.link(o)
# snowfall: two sheets of flakes that sink the whole time
def flakes(name,n,x,y,z,spans,seed):
    q=random.Random(seed); o=balls(name,[(q.uniform(*x),q.uniform(*y),q.uniform(*z),q.uniform(.012,.030)) for _ in range(n)],.02,"flake",8); o.keyframe_insert("location",frame=1); o.location=(1.6,0,-END*.62); o.keyframe_insert("location",frame=fr(END))
    for fc in fcurves(o):
        for k in fc.keyframe_points: k.interpolation="LINEAR"
    visible(o,spans)
glow("flake",(.85,.90,1),.5)
flakes("snowB",900,(-9,9),(2.2,8),(0,26),[(0,99)],1); flakes("snowF",420,(-7,9),(-5.6,-2.6),(0,26),OUT,2)
# ---------- family (seen from behind) ----------
def doll(name,x,y,h,coat,hair,yaw=0,hat=None,scarf="rRed",long=False):
    e=empty(name,(x,y,0)); k=h/1.7; p=[]
    for s in(-1,1): p+=[cyl("l",(s*.085*k,0,.40*k),.068*k,.72*k,"jean",.080*k,n=20),box("b",(s*.085*k,.03*k,.055*k),(.12*k,.25*k,.11*k),"boot",.045*k,4)]
    p.append(cyl("c",(0,0,1.03*k),.235*k,.72*k,coat,.150*k,n=32,bev=.05*k))
    for s in(-1,1): p+=[cyl("a",(s*.235*k,.03*k,1.06*k),.050*k,.58*k,coat,.062*k,rot=(-.12,s*-.26,0),n=20,bev=.02),balls("h",[(s*.315*k,.07*k,.75*k,.052*k)],.05,"knit",14)]
    bpy.ops.mesh.primitive_torus_add(major_radius=.115*k,minor_radius=.045*k,location=(0,0,1.40*k)); t=bpy.context.object; t.data.materials.append(M[scarf]); smooth(t); p.append(t); p.append(box("sc",(.07*k,-.165*k,1.25*k),(.085*k,.03*k,.30*k),scarf,.012,rot=(-.12,0,.1)))
    p.append(balls("hd",[(0,0,1.56*k,.135*k)],.13,"skin",24)); hh=balls("hr",[(0,-.022*k,1.575*k,.142*k)],.14,hair,24); p.append(hh)
    if long: p.append(cyl("hl",(0,-.055*k,1.44*k),.12*k,.30*k,hair,.13*k,n=24,bev=.05*k))
    if hat:
        ht=balls("ht",[(0,-.012*k,1.605*k,.150*k)],.15,hat,24); 
        for q in ht.data.vertices: q.co.z=max(q.co.z,1.59*k)
        p+=[ht,balls("pp",[(0,-.01*k,1.78*k,.05*k)],.05,"knit",14)]
        bpy.ops.mesh.primitive_torus_add(major_radius=.142*k,minor_radius=.028*k,location=(0,-.012*k,1.595*k)); t=bpy.context.object; t.data.materials.append(M["knit"]); smooth(t); p.append(t)
    parent(p,e); e.rotation_euler[2]=yaw; return e
fam=[doll("DAD",1.62,.35,1.78,"coatC","hair1",.45),doll("MOM",1.10,.62,1.66,"coatG","hair2",.35,None,"rWhite",True),doll("KID",.66,.42,1.05,"coatR","hair1",.55,"coatR","rGold")]
# ---------- the four presents in the garden, the two that stay, the money tree ----------
MX,MY=4.0,-4.4
Y0=-6.0; yard=[]
glowmats=[]
for i,(x,me_,sz) in enumerate([(3.02,G[0],(.52,.48,.40)),(3.66,G[1],(.46,.46,.52)),(4.30,None,(.50,.48,.44)),(4.94,None,(.44,.44,.36))]):
    if me_ is None:   # these two turn green while we look
        nm="turn%d"%i; m=mat(nm,RED if i==2 else CREAM,.42,Coat_Weight=.25); M[nm]=m; c=m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        for t,col in((13.95,RED if i==2 else CREAM),(14.0,GREEN)): c.default_value=(*col,1); c.keyframe_insert("default_value",frame=fr(t))
        me_=giftmesh(nm,"rGold")
    o=gift(me_,(x,Y0+(.10 if i%2 else 0),sz[2]*.485),sz,(0,0,(.2,-.25,.15,-.3)[i]),"yard%d"%i); yard.append(o)
for i,o in enumerate(yard): place(o,0,dz=.0); visible(o,[(12.7,16.95)] if i>1 else [(12.7,21.4)])
for i,o in enumerate(yard):
    b=Vector(o.location); move(o,13.05+.05*(i%2),.55,dx=(-.42,-.34,.30,.40)[i],over=True)
for i in(2,3):
    o=yard[i]; z0=tuple(o.scale)
    for t,k in((13.78,1),(13.97,.80),(14.12,1.16),(14.28,1)): o.scale=[q*k for q in z0]; o.keyframe_insert("scale",frame=fr(t))
for i,x in((0,1.30),(1,1.98)): place(yard[i],17.05,dx=x-(3.02,3.66)[i])
# the two green ones hop into the snow
for i,t in((2,14.62),(3,14.86)):
    o=yard[i]; b=Vector(o.location); a0=Vector(o["cur"]); tgt=Vector((MX,MY,-.45)); n0,n1=fr(t),fr(t+.62)
    for f in range(n0,n1+1):
        k=(f-n0)/(n1-n0); p=a0.lerp(tgt,k); p.z=a0.z*(1-k)+tgt.z*k+1.25*4*k*(1-k)*(1-.25*k); o.location=p; o.keyframe_insert("location",frame=f); o.rotation_euler[0]=-k*1.6; o.keyframe_insert("rotation_euler",frame=f); z=1-.35*k; o.scale=[q*z for q in((.50,.48,.44),(.44,.44,.36))[i-2]]; o.keyframe_insert("scale",frame=f)
mound=balls("mound",[(0,0,0,.62)],.6,"snow",40); mound.location=(MX,MY,-.05)
for q in mound.data.vertices: q.co.z=max(-.1,q.co.z*.34)
mound.scale=(1,1,.35); mound.keyframe_insert("scale",frame=1); mound.scale=(1,1,.35); mound.keyframe_insert("scale",frame=fr(15.15)); mound.scale=(1.12,1.12,1.0); mound.keyframe_insert("scale",frame=fr(15.55))
visible(mound,[(12.7,21.4)])
MH=6.4; MR=1.95; mt=empty("MONEY",(MX,MY,0)); mf=bpy.data.objects.new("mfir",fir("mfir",MH,MR,"mint","mintD",40,.042,.17,seed=5,base=.09)); C.objects.link(mf)
def coins(name,pts,r,th):
    v,f=[],[]; n=24
    for a,b,c,an in pts:
        u=Vector((-math.sin(an),math.cos(an),0)); w=Vector((math.cos(an),math.sin(an),.15)).normalized(); up=u.cross(w)*-1; k=len(v); ctr=Vector((a,b,c-r*.6))
        for s,rr in((-1,.94),(-.6,1),(.6,1),(1,.94),(1,.78),(.6,.74),(-1,.78),(-.6,.74)): v+=[tuple(ctr+(u*math.cos(2*math.pi*i/n)+up*math.sin(2*math.pi*i/n))*r*rr+w*s*th/2) for i in range(n)]
        for q in((0,1),(1,2),(2,3),(3,4),(4,5),(6,0),(7,6)):
            for i in range(n): f.append((k+q[0]*n+i,k+q[0]*n+(i+1)%n,k+q[1]*n+(i+1)%n,k+q[1]*n+i))
        f.append(tuple(k+5*n+i for i in range(n))); f.append(tuple(k+7*n+i for i in range(n))[::-1])
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); o=link(bpy.data.objects.new(name,me),"coin"); return o
mc=coins("mcoins",spots(MH,MR,84,8,.10,push=1.04),.155,.05); ml=balls("mlights",[(a,b,c,.030) for a,b,c,_ in spots(MH,MR,170,10,.10,.4,1.03)],.03,"bulbW",8); ms=starmesh("mstar",.42,"star",.11); ms.location=(0,-.04,MH+.26); parent([mf,mc,ml,ms],mt)
fv=lambda n:(1.07**n-1)/.07
T0,T1,N1,T2=15.10,17.05,17,19.35    # years 0..17 in the close shot, 17..40 in the wide one
for f in range(fr(T0),fr(T2)+1):
    t=(f-1)/FPS; y=N1*(t-T0)/(T1-T0) if t<T1 else N1+(40-N1)*(t-T1)/(T2-T1); s=max(.0008,fv(max(0,min(40,y)))/fv(40)); mt.scale=(s,s,s); mt.keyframe_insert("scale",frame=f)
s=.44; mt.scale=(1,1,1); mt.keyframe_insert("scale",frame=fr(21.4)-1); mt.scale=(s,s,s); mt.keyframe_insert("scale",frame=fr(21.4)); 
place(mt,21.4,dx=2.05-MX,dy=6.4-MY,dz=.1); visible(mt,[(15.1,99)])
t36=text3d("T36","$36,000",(0,-4.7,-.16),1.02,"gold",.14); visible(t36,[(10.40,12.7)]); t89=text3d("T89","$89,000",(MX+.34,MY-2.35,-.15),.95,"gold",.14); visible(t89,[(19.45,21.4)])
place(t36,0,dz=6); move(t36,10.45,.45,dz=0,over=False); place(t89,0,dz=6.5); move(t89,19.5,.45,dz=0,over=False)
# family: outside while the house fills, inside at the end
for e,(x,y,w) in zip(fam,((-2.05,-5.3,-.25),(-1.45,-5.0,-.15),(-.92,-5.45,-.05))):
    b=tuple(e.location); _yaw=e.rotation_euler[2]
    for t,l,yy in((0,b,_yaw),(7.55,(x,y,-.02),w),(21.4,b,_yaw)):
        if t: e.keyframe_insert("location",frame=fr(t)-1); e.keyframe_insert("rotation_euler",frame=fr(t)-1)
        e.location=l; e.rotation_euler[2]=yy; e.keyframe_insert("location",frame=fr(t)); e.keyframe_insert("rotation_euler",frame=fr(t))
    for fc in fcurves(e):
        for k in fc.keyframe_points: k.interpolation="CONSTANT"
visible(fam[0],[(9.05,10.35),(21.4,23.92)]); visible(fam[1],[(9.05,10.35),(21.4,23.92)]); visible(fam[2],[(0,2.75),(9.05,10.35),(21.4,23.92)])
# the two presents of the calmer Christmas
two=[gift(G[0],(.12,-.45,.40*.485),(.52,.48,.40),(0,0,.25),"two"),gift(G[1],(-.50,-.32,.50*.485),(.44,.44,.50),(0,0,-.25),"two")]
for o in two: visible(o,[(21.4,99)])
place(two[0],0,dz=1.5); place(two[1],0,dz=0)
for i,o in enumerate(two): place(o,21.4,dz=0)
rug=box("rug",(-.1,-.35,.012),(3.0,1.7,.024),"rugG",.012,3); box("rug2",(-.1,-.35,.016),(2.78,1.48,.024),"rugR",.012,3)
# ---------- the roof goes ----------
for s,e in roof:
    b=Vector(e.location)
    for t,dz in((8.70,0),(8.78,.05),(8.86,0),(8.93,.07),(9.0,.01),(9.07,.10),(9.14,.03),(BURST-.02,.10)): e.location=b+Vector((0,0,dz)); e.keyframe_insert("location",frame=fr(t))
    e.keyframe_insert("rotation_euler",frame=fr(BURST-.02))
    for t,dx,z,ro in((BURST+.30,1.2,1.35,-.9),(BURST+.62,2.7,1.0,-1.5),(BURST+1.05,3.9,-2.85,-1.05)): e.location=b+Vector((s*dx,0.4,z)); e.rotation_euler[1]=s*(ang+ro); e.keyframe_insert("location",frame=fr(t)); e.keyframe_insert("rotation_euler",frame=fr(t))
    f0=fr(12.7); e.keyframe_insert("location",frame=f0-1); e.keyframe_insert("rotation_euler",frame=f0-1); e.location=b; e.rotation_euler[1]=s*ang; e.keyframe_insert("location",frame=f0); e.keyframe_insert("rotation_euler",frame=f0)
    for fc in fcurves(e):
        for k in fc.keyframe_points:
            k.interpolation="CONSTANT" if k.co.x==f0-1 else "LINEAR" if k.co.x<fr(BURST+.9) else "BEZIER"
    visible(e,OUT)
# ---------- light ----------
def pt(name,loc,e,col,r,spans=None):
    l=bpy.data.lights.new(name,"POINT"); l.energy=e; l.color=col; l.shadow_soft_size=r; o=bpy.data.objects.new(name,l); o.location=loc; C.objects.link(o)
    if spans: visible(o,spans)
    return o
WARM=(1,.70,.40)
visible(area("key",(-1.9,-3.7,2.75),(-.5,.4,.7),(1.1,1.1),120,(1,.80,.58)),IN); visible(area("fill",(2.0,-4.2,1.7),(-.2,.3,.9),(2.2,2.2),30,(.55,.70,1)),IN); visible(area("top",(-.1,.1,2.55),(-.2,.3,0),(2.4,1.2),34,(1,.80,.55)),[(0,2.75),(21.4,99)]); visible(area("top2",(-.1,-.2,4.4),(-.2,.3,0),(2.4,1.2),75,(1,.80,.55)),[(2.75,7.55)])
pt("treeglow",(TX,TY-.9,1.2),9,(1,.62,.28),.25,IN)
pt("gardenB",(-1.0,4.2,4.5),160,(.45,.60,1),.6,IN); pt("roomL",(0,-1.0,2.35),85,WARM,.3,OUT); pt("atticL",(0,-1.2,4.1),45,WARM,.25,[(7.55,BURST),(12.7,21.4)]); pt("atticB",(0,-1.9,5.6),160,WARM,.5,[(BURST,12.7)])
visible(area("moon",(-9,-9,11),(0,0,1.5),(3,3),1500,(.50,.66,1)),OUT); visible(area("front",(4.5,-12,4.0),(0,-1,2.2),(3,3),420,(1,.80,.58)),[(7.55,12.7)]); 
M["gold2"]=mat("gold2",(.95,.36,.015),.45); t89.data.materials.clear(); t89.data.materials.append(M["gold2"])
visible(area("yardkey",(1.0,-10.5,4.6),(MX,MY,1.6),(2,2),330,(1,.80,.56)),[(12.7,21.4)]); pt("mglow",(MX,MY-2.6,2.2),60,(.45,1,.65),.6,[(16.95,21.4)]); pt("back",(2.05,5.0,1.6),60,(.5,1,.7),.5,[(21.4,99)])
w=bpy.data.worlds.new("w"); S.world=w; w.use_nodes=True; n=w.node_tree; bg=n.nodes["Background"]; tc=n.nodes.new("ShaderNodeTexCoord"); sx=n.nodes.new("ShaderNodeSeparateXYZ"); r=n.nodes.new("ShaderNodeValToRGB"); L=n.links.new
L(tc.outputs["Generated"],sx.inputs[0]); L(sx.outputs[2],r.inputs[0]); r.color_ramp.elements[0].color=(.045,.075,.20,1); r.color_ramp.elements[1].color=(.006,.012,.05,1); r.color_ramp.elements[1].position=.55
vo=n.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value=60; L(tc.outputs["Generated"],vo.inputs["Vector"]); lt=n.nodes.new("ShaderNodeMath"); lt.operation="LESS_THAN"; lt.inputs[1].default_value=.055; L(vo.outputs["Distance"],lt.inputs[0]); ad=n.nodes.new("ShaderNodeMix"); ad.data_type="RGBA"; ad.inputs[7].default_value=(1.2,1.2,1.3,1); L(lt.outputs[0],ad.inputs[0]); L(r.outputs[0],ad.inputs[6]); L(ad.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=1.0
AGE=empty("AGE",(.55,.2,2.05)); LAB=empty("LAB",(MX-.2,MY-.5,1.15)); LAB2=empty("LAB2",(MX+.6,MY-1.6,4.4))
shots([
 (0,    (.62,-4.05,1.20),(-.24,.10,.92),  (.32,-3.50,1.10),(-.26,.05,.80)),
 (2.75, (1.25,-4.75,1.60),(-.10,.2,.95),  (.75,-4.35,1.45),(-.05,.1,.98)),
 (6.05, (-1.3,-4.6,2.0),(0,.1,1.05),       (-.7,-4.9,1.7),(0,0,1.25)),
 (7.55, (3.1,-10.0,1.9),(.05,-1,1.65),     (2.3,-9.6,1.7),(0,-1,1.80)),
 (9.05, (-.45,-11.6,1.0),(-.15,-.6,2.1),   (-.25,-13.0,1.1),(-.1,-.6,2.75)),
 (10.35,(1.9,-11.9,2.3),(-.28,-1.8,1.05),   (1.1,-11.3,2.0),(-.2,-1.8,1.0)),
 (12.70,(5.4,-10.7,1.25),(4.02,-5.8,.72),  (5.1,-11.1,1.15),(4.04,-5.8,.70)),
 (14.35,(5.9,-9.3,1.35),(4.75,-5.2,.62),   (4.75,-7.6,.95),(MX,MY,.60)),
 (17.05,(2.2,-13.6,1.5),(3.75,-4.4,1.7),   (1.9,-15.0,1.7),(3.72,-4.4,2.05)),
 (21.4, (.15,-4.0,1.35),(-.55,.4,1.02),    (-.05,-3.7,1.30),(-.55,.4,1.04)),
 (22.6, (-.55,-4.3,1.40),(.62,.4,.98),     (-.35,-4.0,1.36),(.66,.4,1.0)),
 (23.92,(-.42,-3.75,1.05),(.10,.3,.90),    (-.36,-3.40,.98),(.12,.3,.92)),
],END)
finish(END,{"AGE":(AGE,(0,0,0)),"LAB":(LAB,(0,0,0)),"LAB2":(LAB2,(0,0,0))},exposure=-.1)
