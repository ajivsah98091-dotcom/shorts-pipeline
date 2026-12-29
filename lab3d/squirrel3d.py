"""squirrel3d (2026-12-29, mm_11_squirrel): a palm squirrel with real fur.  from squirrel3d import *   (after myth3d; parts.py of mm_10 is not needed)
fur(obj,n,len,col,flow,..) puts thousands of hairs on ANY mesh object (rigid parts only: the hair follows the object, not a deformation)
Q=squirrel("SQ")  real size (body 15 cm), front = +y, feet on z=0. Joints: Q["root"], body, head, earL/R, lidL/R, fl1/fl2/fr1/fr2 (front legs), hl1/hl2/hr1/hr2 (hind legs), t0..t8 (tail)
stripes and state: Q["mat"] values W (front edge of the stripes, y in m: .07 = none, -.09 = all), GL (glow), WET (0..1), SAND (0..1): val(Q,"GL",[(t,v),..])
gallop(Q,t0,t1,path,step) runs along a list of points; tailwave(Q,t0,t1,..); look(Q,t,..)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit3d import *
from lib3d import *
from nature3d import *
from myth3d import *
from mathutils import Vector,Matrix,Euler,noise
import numpy as np
PI=math.pi
def _joined(objs):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); bm=bmesh.new()
    for o in objs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); me=bpy.data.meshes.new("jn"); bm.to_mesh(me); bm.free()
    for o in objs: bpy.data.objects.remove(o)
    return me
def fuse(name,objs,m,vox=.0022,it=4):
    """many simple shapes become one soft body"""
    o=bpy.data.objects.new(name,_joined(objs)); C.objects.link(o); r=o.modifiers.new("r","REMESH"); r.mode="VOXEL"; r.voxel_size=vox; s=o.modifiers.new("s","SMOOTH"); s.factor=.5; s.iterations=it
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; o.data.materials.clear(); o.data.materials.append(M[m]); smooth(o); return o
def e_(p,r,s=(1,1,1),rot=None,seg=20): o=ball("e",p,r,"white",s,seg); o.rotation_euler=rot or (0,0,0); return o
def furmat_(n):
    """colour, stripes and their state come from attributes of every hair (and every point of the skin)"""
    m=M[n]=mat(n,(.3,.2,.1),.62); N,L=nodes(m); B=N["Principled BSDF"]; B.inputs["Specular IOR Level"].default_value=.35
    A=lambda k,out:(lambda a:(setattr(a,"attribute_name",k),a.outputs[out])[1])(N.new("ShaderNodeAttribute"))
    V=lambda k,v:(lambda a:(setattr(a,"name",k),setattr(a,"label",k),setattr(a.outputs[0],"default_value",v),a.outputs[0])[3])(N.new("ShaderNodeValue"))
    def X(op,a,b=None,cl=False):
        q=N.new("ShaderNodeMath"); q.operation=op; q.use_clamp=cl
        for s,x in zip(q.inputs,(a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): s.default_value=x
            else: L(x,s)
        return q.outputs[0]
    def mix(f,a,b,mode="MIX"):
        q=N.new("ShaderNodeMix"); q.data_type="RGBA"; q.blend_type=mode
        for i,x in((0,f),(6,a),(7,b)):
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            elif isinstance(x,tuple): q.inputs[i].default_value=(*x,1)
            else: L(x,q.inputs[i])
        return q.outputs[2]
    col=A("col","Color"); st=A("st","Fac"); yy=A("yy","Fac"); dk=A("dk","Fac"); W=V("W",-.12); GL=V("GL",0); WET=V("WET",0); SA=V("SAND",0)
    drawn=X("MULTIPLY",X("SUBTRACT",yy,W),160,True); on=X("MULTIPLY",st,drawn); c=mix(X("MULTIPLY",dk,drawn),col,(.085,.050,.028)); c=mix(on,c,(.95,.86,.66)); c=mix(X("MULTIPLY",WET,.42),c,(.20,.115,.062)); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=95; tc=N.new("ShaderNodeTexCoord"); L(tc.outputs["Object"],nz.inputs["Vector"])
    c=mix(X("MULTIPLY",SA,X("MULTIPLY",X("SUBTRACT",nz.outputs[0],.36),5,True)),c,(.86,.56,.22)); L(c,B.inputs["Base Color"]); L(X("SUBTRACT",.62,X("MULTIPLY",WET,.38)),B.inputs["Roughness"])
    # the glow: all stripes a little, the moving front edge a lot
    edge=X("SUBTRACT",1,X("MULTIPLY",X("ABSOLUTE",X("SUBTRACT",yy,W)),42),True); B.inputs["Emission Color"].default_value=(1,.62,.20,1); L(X("MULTIPLY",on,X("MULTIPLY",GL,X("ADD",1,X("MULTIPLY",edge,2.2)))),B.inputs["Emission Strength"]); return m
def val(Q,k,LL,kind="SINE"):
    s=Q["mat"].node_tree.nodes[k].outputs[0]
    for t,v in LL: s.default_value=v; s.keyframe_insert("default_value",frame=1+t*FPS)
    if kind!="BEZIER":
        for fc in fcurves(Q["mat"].node_tree):
            for q in fc.keyframe_points:
                if q.interpolation=="BEZIER": q.interpolation=kind; q.easing="EASE_IN_OUT"
def paint(o,col,st=None,dk=None):
    me=o.data; n=len(me.vertices); a=me.attributes.new("col","FLOAT_COLOR","POINT"); s=me.attributes.new("st","FLOAT","POINT"); y=me.attributes.new("yy","FLOAT","POINT"); d=me.attributes.new("dk","FLOAT","POINT"); P=[p.co.copy() for p in me.vertices]
    a.data.foreach_set("color",np.array([(*[c*.55 for c in col(p,.5)],1) for p in P],dtype=np.float32).ravel()); s.data.foreach_set("value",np.array([st(p) if st else 0 for p in P],dtype=np.float32)); y.data.foreach_set("value",np.array([p.y for p in P],dtype=np.float32)); d.data.foreach_set("value",np.array([dk(p) if dk else 0 for p in P],dtype=np.float32))
def fur(o,n,ln,col,flow,m,st=None,dk=None,r=.00030,lift=.42,seed=1,jit=.22,K=5,curl=.0,skip=None):
    """n hairs of length ln (number or function of the point) on o; flow(p) = direction in which the hair lies; col(p,u) = colour, u = random 0..1"""
    q=random.Random(seed); me=o.data; me.calc_loop_triangles(); T=me.loop_triangles; ar=np.array([t.area for t in T]); cs=np.cumsum(ar); cs/=cs[-1]; vs=me.vertices; pts=[]; cols=[]; sts=[]; yys=[]; dks=[]; rs=[]
    while len(cols)<n:
        t=T[int(np.searchsorted(cs,q.random()))]; a,b=q.random(),q.random()
        if a+b>1: a,b=1-a,1-b
        A_,B_,C_=[vs[i] for i in t.vertices]; p=A_.co*(1-a-b)+B_.co*a+C_.co*b
        if skip and skip(p): n-=1; continue
        nn=(A_.normal*(1-a-b)+B_.normal*a+C_.normal*b).normalized(); f=Vector(flow(p)); f=f-nn*f.dot(nn); f=f.normalized() if f.length>1e-5 else Vector((0,0,0)); d=(nn*lift+f*(1-lift)+Vector((q.gauss(0,jit),q.gauss(0,jit),q.gauss(0,jit)))*.5).normalized(); L_=(ln(p) if callable(ln) else ln)*q.uniform(.72,1.15); u=q.random()
        for k in range(K): w=k/(K-1); pts.append(p-nn*.0004+d*L_*w+(f*.35-nn*.10)*L_*w*w+Vector((0,0,-curl*L_*w*w))); rs.append(r*(1-w)**.6+.00003)
        cols.append((*col(p,u),1)); sts.append(st(p) if st else 0); yys.append(p.y); dks.append(dk(p) if dk else 0)
    hc=bpy.data.hair_curves.new(o.name+"F"); hc.add_curves([K]*len(cols)); hc.points.foreach_set("position",np.array([c for p in pts for c in p],dtype=np.float32)); hc.points.foreach_set("radius",np.array(rs,dtype=np.float32))
    A=hc.attributes.new("col","FLOAT_COLOR","CURVE"); A.data.foreach_set("color",np.array(cols,dtype=np.float32).ravel())
    for k,x in(("st",sts),("yy",yys),("dk",dks)): A=hc.attributes.new(k,"FLOAT","CURVE"); A.data.foreach_set("value",np.array(x,dtype=np.float32))
    hc.materials.append(M[m]); h=bpy.data.objects.new(o.name+"F",hc); C.objects.link(h); h.parent=o; return h
_lerp=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
SX=.0172   # distance of the outer stripes from the middle
def stripe(p):
    """1 inside one of the three stripes on the back"""
    if p.z<.050 or p.y>.054 or p.y<-.082: return 0
    k=1-max(0,(p.y-.030)/.024)**2*.55-max(0,(-.045-p.y)/.037)**2*.55; w=.0031*max(.15,k)
    return max(max(0,min(1,(w-abs(p.x-x*(.55+.45*k)))/.0008+.5)) for x in(-SX,0,SX))
def saddle(p): return max(0,min(1,(.0290-abs(p.x))/.008))*max(0,min(1,(p.z-.050)/.008))*max(0,min(1,(.056-p.y)/.012))*max(0,min(1,(p.y+.090)/.014))
m_("eyeS",(.006,.004,.003),.04,Coat_Weight=1.0); m_("eyeW",(1,1,1),.3,Emission_Color=(1,1,1,1),Emission_Strength=1.6); m_("noseS",(.30,.115,.095),.35); m_("earS",(.72,.36,.27),.6,Subsurface_Weight=.2); m_("pawS",(.62,.34,.25),.55,Subsurface_Weight=.15); m_("whis",(.85,.82,.76),.4); m_("mouthS",(.06,.02,.015),.6); m_("grain",(1.0,.66,.26),.45,Emission_Color=(1,.55,.15,1),Emission_Strength=.10)
def squirrel(name="SQ",dens=1.0,seed=1):
    m=name+"m"; furmat_(m); Q={"mat":M[m]}; root=empty(name); by=empty(name+"B",(0,0,.0)); by.parent=root; Q["root"]=root; Q["body"]=by; q=random.Random(seed)
    BR=(.36,.225,.115); BR2=(.24,.145,.075); GR=(.44,.34,.23); PALE=(.86,.74,.56)
    # body
    def bc(p,u):
        c=_lerp(BR2,BR,u); c=_lerp(c,GR,.5*u*u); k=max(0,min(1,(.036-p.z)/.016)); return _lerp(c,_lerp(PALE,(.70,.55,.38),u*.6),k)
    b=fuse(name+"b",[e_((0,-.045,.048),.0365,(1.0,1.12,1.02)),e_((0,-.010,.052),.0335,(1.0,1.5,1.0)),e_((0,.030,.053),.0315,(1.0,1.25,1.02)),e_((0,.054,.064),.0245,(1,1.15,1.1)),e_((0,-.078,.044),.021)],m,.0022,5); b.parent=by; paint(b,bc,stripe,saddle)
    h=fur(b,int(30000*dens),lambda p:(.0088+.0030*max(0,-p.y/.08))*(1-.42*saddle(p)),bc,lambda p:(p.x*2.0*(1-saddle(p)),-1,-.25*(1-saddle(p))),m,stripe,saddle,seed=seed,jit=.13); Q["bodym"]=b
    # head
    hd=empty(name+"H",(0,.070,.078)); hd.parent=by; Q["head"]=hd
    def hc_(p,u):
        c=_lerp(BR2,BR,u); k=max(0,min(1,(-.004-p.z)/.010))*max(0,min(1,(p.y+.012)/.02)); k=max(k,max(0,1-math.dist((abs(p.x),p.y,p.z),(.0205,.0165,.0075))/.0145)**.6*.95); return _lerp(c,PALE,k)
    s=fuse(name+"h",[e_((0,.0,.004),.0285,(1.0,1.05,.98)),e_((0,.020,-.004),.0195,(1.02,1.05,.88)),e_((0,.034,-.0075),.0125,(1.05,.95,.82)),e_((-.0135,.016,-.010),.0145),e_((.0135,.016,-.010),.0145)],m,.0017,4); s.parent=hd; paint(s,hc_)
    ed=lambda p:min(math.dist((abs(p.x),p.y,p.z),(.0215,.0170,.0075)),9)
    fur(s,int(13000*dens),lambda p:.0052 if p.y<.022 else .0030,hc_,lambda p:(p.x*1.2,-1,.15),m,r=.00026,lift=.36,seed=seed+3,skip=lambda p:ed(p)<.0098 or math.dist(p,(0,.0465,-.0055))<.0042)
    P=[]
    for sg,k in((-1,"L"),(1,"R")):
        ey=empty(name+"E"+k,(sg*.0195,.0160,.0075)); ey.scale=(.93,)*3; ey.parent=hd; Q["eye"+k]=ey; P=[ball("ey",(0,0,0),.0102,"eyeS",(.92,1,1.06),28),ball("hl",(sg*.0047,.0065,.0045),.0016,"eyeW",seg=10),ball("hl2",(sg*.0074,.0038,-.0038),.0011,"eyeW",seg=8)]; parent(P,ey)
        yw=empty(name+"yw"+k); yw.parent=ey; yw.rotation_euler=(0,0,-sg*1.12); lid=empty(name+"lid"+k); lid.parent=yw; v=[];f=[]; nu,nv=22,9
        for j in range(nv+1):
            a=PI*.5*j/nv
            for i in range(nu+1): t=PI*i/nu; v.append((.0109*math.cos(t)*.95,-.0113*math.sin(t)*math.cos(a)*-1*0+.0113*math.sin(t)*math.cos(a+PI/2),.0113*math.sin(t)*math.sin(a+PI/2)*1.06))
            if j: c=j*(nu+1); f+=[(c-nu-1+i,c-nu+i,c+1+i,c+i) for i in range(nu)]
        l=mesh_("lid",v,f,m); so=l.modifiers.new("s","SOLIDIFY"); so.thickness=.0007; paint(l,lambda p,u:_lerp(BR2,BR,.6)); l.parent=lid
        if l.data.vertices[(nu+1)*4+nu//2].normal.dot(l.data.vertices[(nu+1)*4+nu//2].co)<0: l.data.flip_normals()
        fur(l,int(900*dens),.0030,lambda p,u:_lerp(BR2,BR,u),lambda p:(0,0,1),m,r=.00022,lift=.22,seed=seed+9,jit=.12); la=curve("lash",[tuple(Vector(v[i])*1.03) for i in range(1,nu)],.00050,"eyeS"); la.parent=lid; Q["lid"+k]=lid; lid.rotation_euler=(0,0,sg*-.0)
        ea=empty(name+"A"+k,(sg*.0170,-.006,.0245)); ea.rotation_euler=(-.12,sg*.42,sg*-.35); ea.parent=hd; Q["ear"+k]=ea
        eo=fuse("ea",[e_((0,0,.0065),.0108,(.95,.34,1.10)),e_((0,.001,-.002),.0085,(.9,.55,.8))],m,.0011,2); eo.parent=ea; paint(eo,lambda p,u:_lerp(BR2,BR,u)); fur(eo,int(1500*dens),.0032,lambda p,u:_lerp(BR,GR,u),lambda p:(0,-.4,1),m,r=.00020,lift=.3,seed=seed+5,skip=lambda p:p.y>.0020 and p.z>-.001 and math.hypot(p.x,p.z-.0065)<.0078)
        parent([ball("ei",(0,.0022,.0066),.0074,"earS",(.95,.28,1.12),20)],ea)
    parent([ball("no",(0,.0468,-.0052),.0040,"noseS",(1.25,.75,.85),16),curve("mo",[(0,.0476,-.0080),(0,.0468,-.0118)],.00032,"mouthS")]+[curve("mo2",crom([(0,.0468,-.0118),(s_*.0036,.0452,-.0142),(s_*.0078,.0400,-.0128)],5),.00034,"mouthS") for s_ in(-1,1)],hd)
    for s_ in(-1,1): parent([curve("wh",crom([(s_*.0085,.0415,-.0075+.0016*i),(s_*(.026+.002*i),.040-.004*i,-.0085+.005*i),(s_*(.044+.002*i),.029-.006*i,-.012+.009*i)],6),.00016,"whis") for i in range(4)],hd)
    # legs
    lc=lambda p,u:_lerp(_lerp(BR2,BR,u),PALE,.35*max(0,min(1,(-.018-p.z)/.012)))
    def leg(k,x,y,z,hind):
        a=empty(name+k+"1",(x,y,z)); a.parent=by; Q[k+"1"]=a; sg=-1 if x<0 else 1
        if hind:
            t=fuse("th",[e_((0,.004,-.002),.0215,(.62,1.12,1.02)),e_((0,.016,-.016),.0110,(.8,1,1.1))],m,.0018,3); t.parent=a; paint(t,lc); fur(t,int(3600*dens),.0072,lc,lambda p:(0,-.7,-.6),m,seed=seed+7+sg); j=empty(name+k+"2",(0,.012,-.022)); j.parent=a; Q[k+"2"]=j
            f=fuse("fo",[e_((0,-.008,-.0085),.0058,(1,1.3,1)),e_((0,.006,-.0125),.0052,(1.05,2.6,.72))],m,.0012,2); f.parent=j; paint(f,lc); fur(f,int(900*dens),.0030,lc,lambda p:(0,1,-.2),m,r=.0002,lift=.25,seed=seed+9); parent([ball("to",(tx,.0215+.0015*(1-abs(tx)/.004),-.0135),.0021,"pawS",(.8,2.1,.8),10) for tx in(-.0042,-.0014,.0014,.0042)],j)
        else:
            t=fuse("ua",[e_((0,0,-.003),.0115,(.72,1.05,1.25)),e_((0,.001,-.018),.0072,(.85,.95,1.4))],m,.0014,3); t.parent=a; paint(t,lc); fur(t,int(1700*dens),.0060,lc,lambda p:(0,-.4,-1),m,seed=seed+11+sg); j=empty(name+k+"2",(0,.002,-.025)); j.parent=a; Q[k+"2"]=j
            f=fuse("fa",[e_((0,.001,-.006),.0056,(.9,.95,1.6)),e_((0,.0035,-.0155),.0046,(1.1,1.4,.8))],m,.0011,2); f.parent=j; paint(f,lc); fur(f,int(900*dens),.0034,lc,lambda p:(0,0,-1),m,r=.0002,lift=.25,seed=seed+13); parent([ball("fi",(tx,.0112+.0012*(1-abs(tx)/.0036),-.0170),.0017,"pawS",(.8,2.3,.8),10) for tx in(-.0036,-.0012,.0012,.0036)],j)
    leg("fl",-.0205,.046,.043,False); leg("fr",.0205,.046,.043,False); leg("hl",-.0275,-.044,.0385,True); leg("hr",.0275,-.044,.0385,True)
    # tail: nine joints, long two-coloured hair
    pr=by; pz=(0,-.088,.046); n=9
    for i in range(n):
        j=empty(f"{name}t{i}",pz); j.parent=pr; Q["t%d"%i]=j; l=.0215; o=fuse("tl",[e_((0,-l*.5,0),.0062*(1-.05*i),(1,2.3,1))],m,.0013,1); o.parent=j; w=i/(n-1)
        tc=lambda p,u:_lerp((.13,.085,.055),(.66,.56,.44),1 if u>.55 else .12+.3*u); paint(o,tc); L_=(.0185+.0125*math.sin(PI*min(1,.18+w*.92)))*(1 if i<n-1 else .95)
        fur(o,int(2600*dens),L_,tc,(lambda p:(0,-1,0)) if i<n-1 else (lambda p:(0,-1,.0)),m,r=.00030,lift=.40 if i<n-1 else .34,seed=seed+20+i,jit=.26); pr=j; pz=(0,-l,0)
    root["sq"]=1; relax(Q,0); return Q
TAILREST=[-.50,-.42,-.34,-.22,-.05,.22,.36,.40,.34]   # x-rotation of every tail joint: minus = up
def sr(Q,k,L,kind="SINE"): keys(Q[k],"rotation_euler",L,kind)
def relax(Q,t):
    """on all fours, tail in an S"""
    for k in("body","head","fl1","fr1","fl2","fr2","hl1","hr1","hl2","hr2"): Q[k].rotation_euler=(0,0,0); Q[k].keyframe_insert("rotation_euler",frame=1+t*FPS)
    for i,a in enumerate(TAILREST): Q["t%d"%i].rotation_euler=(a,0,0); Q["t%d"%i].keyframe_insert("rotation_euler",frame=1+t*FPS)
    for k in "LR": Q["lid"+k].rotation_euler=(.35,0,0); Q["lid"+k].keyframe_insert("rotation_euler",frame=1+t*FPS)
def situp(Q,t,a,head=None,arms=.9,bend=0):
    """sits on the hind legs, back up by the angle a (radians); keyed at t. head = extra head pitch (plus = up), bend = head to the side"""
    p=Vector((0,-.046,.020)); R_=Euler((a,0,0)).to_matrix(); b=Q["body"]; b.rotation_euler=(a,0,0); b.location=p-R_@p; fm=1+t*FPS; [b.keyframe_insert(k,frame=fm) for k in("rotation_euler","location")]
    h=Q["head"]; h.rotation_euler=(-a*.72+(head or 0),0,bend); h.keyframe_insert("rotation_euler",frame=fm)
    for k in("hl","hr"): Q[k+"1"].rotation_euler=(-a*.92,0,0); Q[k+"1"].keyframe_insert("rotation_euler",frame=fm); Q[k+"2"].rotation_euler=(0,0,0); Q[k+"2"].keyframe_insert("rotation_euler",frame=fm)
    for k,s in(("fl",1),("fr",-1)): Q[k+"1"].rotation_euler=(-a*.4+arms*.5,0,s*-.25*min(1,a)); Q[k+"1"].keyframe_insert("rotation_euler",frame=fm); Q[k+"2"].rotation_euler=(arms*.9*min(1,a*1.6),0,0); Q[k+"2"].keyframe_insert("rotation_euler",frame=fm)
def ears(Q,L):
    """[(t, 1 up .. -1 laid back)]"""
    for s,k in((-1,"L"),(1,"R")): keys(Q["ear"+k],"rotation_euler",[(t,(-.12-.45*(1-v)*.5-(.35 if v<0 else 0)*-v,s*(.42+.55*(1-v)*.5),s*-.35)) for t,v in L])
def shake(Q,t0,t1,a=.40,hz=7.5):
    """shakes itself like a wet dog"""
    for f in range(fr(t0),fr(t1)+1):
        t=(f-1)/FPS; u=(t-t0)/(t1-t0); e=math.sin(PI*min(1,u*1.05))**.6; s=math.sin(2*PI*hz*(t-t0)); Q["body"].rotation_euler=(0,a*s*e,.10*s*e); Q["head"].rotation_euler=(.05*e,-a*.9*math.sin(2*PI*hz*(t-t0)-.9)*e,0); [Q[k].keyframe_insert("rotation_euler",frame=f) for k in("body","head")]
        for i in range(9): Q["t%d"%i].rotation_euler=(TAILREST[i]*.7,0,.16*e*math.sin(2*PI*hz*(t-t0)-1.2-.5*i)); Q["t%d"%i].keyframe_insert("rotation_euler",frame=f)
def lids(Q,L):
    """[(t, 0 open .. 1 closed)]"""
    for k in "LR": keys(Q["lid"+k],"rotation_euler",[(t,(.35-2.22*v,0,0)) for t,v in L])
def blink(Q,t,d=.13): lids(Q,[(t-.05,0),(t+.02,1),(t+d,0)])
def tail(Q,L,wave=(0,0,0)):
    """L=[(t, list of 9 x-angles, side angle z per joint)]"""
    for t,A,z in L:
        for i in range(9): o=Q["t%d"%i]; o.rotation_euler=(A[i],0,z*(1+.12*i)); o.keyframe_insert("rotation_euler",frame=1+t*FPS)
def tailwave(Q,t0,t1,A=TAILREST,ax=.05,az=.07,sp=5.0,step=2,lag=.55):
    for f in range(fr(t0),fr(t1)+1,step):
        t=(f-1)/FPS
        for i in range(9): o=Q["t%d"%i]; o.rotation_euler=(A[i]+ax*math.sin(sp*t-i*lag),0,az*math.sin(sp*.63*t-i*lag+1)); o.keyframe_insert("rotation_euler",frame=f)
def gallop(Q,t0,t1,path,cyc=.34,hop=.030,ph0=0,step=None,vol=.4,ease_=False,seen=None):
    """runs in jumps along path=[(x,y,z),..]; legs, back and tail move with it"""
    P=crom(path,14); D=[0]; [D.append(D[-1]+math.dist(a,b)) for a,b in zip(P,P[1:])]; r=Q["root"]; last=None
    def at(s):
        s=max(0,min(D[-1]-1e-6,s)); i=next(k for k in range(len(D)-1) if D[k+1]>=s); w=(s-D[i])/max(1e-9,D[i+1]-D[i]); return Vector(P[i]).lerp(Vector(P[i+1]),w),Vector(P[i+1])-Vector(P[i])
    for f in range(fr(t0),fr(t1)+1):
        t=(f-1)/FPS; u=min(1,(t-t0)/(t1-t0)); u=1-(1-u)**1.7 if ease_ else u; p,d=at(u*D[-1]); amp=min(1,(1-u)*6) if ease_ else 1; a=2*PI*((t-t0)/cyc)+ph0; air=max(0,math.sin(a)); r.location=p+Vector((0,0,hop*air*amp)); hz=math.hypot(d.x,d.y); r.rotation_euler=(math.atan2(d.z,hz)*.8,0,math.atan2(d.y,d.x)-PI/2); [r.keyframe_insert(k,frame=f) for k in("location","rotation_euler")]
        c=math.cos(a); Q["body"].rotation_euler=(.24*c*amp,0,0); Q["head"].rotation_euler=(-.20*c*amp,0,0)
        for k,o in(("fl",.0),("fr",.35)): q=math.cos(a+o); Q[k+"1"].rotation_euler=(1.05*q*amp,0,0); Q[k+"2"].rotation_euler=((-.35-.55*q)*amp,0,0)
        for k,o in(("hl",.0),("hr",.30)): q=math.cos(a+PI*.95+o); Q[k+"1"].rotation_euler=(.85*q*amp,0,0); Q[k+"2"].rotation_euler=((-.25-.55*q)*amp,0,0)
        for i in range(9): Q["t%d"%i].rotation_euler=(TAILREST[i]*(1-.75*amp)+(.05-.02*i)*amp+.13*amp*math.sin(a-i*.5-.6),0,.05*math.sin(a*.5-i*.4)*amp)
        for k in("body","head","fl1","fl2","fr1","fr2","hl1","hl2","hr1","hr2",*["t%d"%i for i in range(9)]): Q[k].keyframe_insert("rotation_euler",frame=f)
        n=math.floor((a-PI)/(2*PI)+1e-6)
        if step and last is not None and n!=last and amp>.3 and (not seen or seen[0]<=t<seen[1]): snd(step,t,vol,pitch=1.5)
        last=n
def grains(Q,n=420,seed=2,part="bodym",r=(.0008,.0019)):
    """sand that sticks to the back"""
    q=random.Random(seed); o=Q[part]; vs=[p for p in o.data.vertices if p.co.z>.040]; e=empty("gr"); e.parent=o; L=[]
    for _ in range(n): p=q.choice(vs); s=q.uniform(*r); b=p.co+p.normal*q.uniform(.004,.0085); L.append((b,s))
    v=[];f=[]
    for c,s in L:
        k=len(v); v+=[tuple(c+Vector(d)*s) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; f+=[(k+a,k+b,k+c_) for a,b,c_ in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    g=mesh_("gr",v,f,"grain"); g.parent=e; return e
