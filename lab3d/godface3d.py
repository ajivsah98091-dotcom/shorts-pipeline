"""godface3d (2027-01-02, asked by Ajiv: "Faces and expressions could make it work every video"): faces of holy persons with real eyes, lids, lips and feelings. TRIAL: no face goes into a video before Ajiv has seen and approved it.
from godface3d import *      F=hanumanface("HF") -> dict: root (middle of the head), M_ = all parts that change; mood(F,[(second,{"smile":1}),..]) blends moods; look(F,[(second,side,up)]) moves the eyes; names in MOODS."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from hanuman3d import *
import bmesh
from mathutils.bvhtree import BVHTree
_l=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
ss=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
# mouth: W half width, c corners up, a upper lip up, b lower lip down | eyes: U upper lid, L lower lid (degrees), t outer corner up | brows: i inner end up, o outer end up, m middle up, k closer together | ch cheeks up
CALM=dict(W=.0345,c=.0062,a=.0,b=.0,U=31,L=19,t=4,i=.0,o=.0,m=.0,k=.0,ch=.0)
MOODS=dict(calm={},smile=dict(W=.0420,c=.0125,a=.0022,b=.0050,U=29,L=14,i=.002,m=.005,ch=.8),joy=dict(W=.0440,c=.0125,a=.0045,b=.0190,U=24,L=9,i=.004,m=.006,o=.002,ch=1.0),sad=dict(W=.0300,c=-.0062,U=23,L=17,t=-7,i=.0120,o=-.0050,k=.35,ch=.0),closed=dict(W=.0385,c=.0085,U=-9,L=13,t=1,i=.003,m=.002,ch=.5),brave=dict(W=.0335,c=-.0005,U=24,L=15,t=7,i=-.0075,o=.0045,k=.9,ch=.1),wonder=dict(W=.0235,c=.0010,a=.0060,b=.0140,U=38,L=24,t=3,i=.010,o=.007,m=.011,ch=.0))
# ---------- materials ----------
def skinmat(n,rough=.54,sss=.18):
    """colour from the point attribute col, fine pores"""
    m=M[n]=mat(n,(.6,.3,.2),rough,Subsurface_Weight=sss,Subsurface_Scale=.012,Coat_Weight=.04,Coat_Roughness=.4); N,L=nodes(m); B=N["Principled BSDF"]; B.inputs["Subsurface Radius"].default_value=(1.0,.35,.18); a=N.new("ShaderNodeAttribute"); a.attribute_name="col"; L(a.outputs["Color"],B.inputs["Base Color"]); tc=N.new("ShaderNodeTexCoord"); nz=N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value=190; nz.inputs["Detail"].default_value=3; L(tc.outputs["Object"],nz.inputs["Vector"]); bp=N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.10; bp.inputs["Distance"].default_value=.0012; L(nz.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],B.inputs["Normal"]); return m
def irismat(n,c1,c2):
    """iris that looks to +y: dark ring outside, bright fibres, deep pupil"""
    m=M[n]=mat(n,c1,.06,Coat_Weight=1.0); N,L=nodes(m); B=N["Principled BSDF"]; tc=N.new("ShaderNodeTexCoord"); sx=N.new("ShaderNodeSeparateXYZ"); L(tc.outputs["Object"],sx.inputs[0]); cx=N.new("ShaderNodeCombineXYZ"); L(sx.outputs[0],cx.inputs[0]); L(sx.outputs[2],cx.inputs[1]); ln=N.new("ShaderNodeVectorMath"); ln.operation="LENGTH"; L(cx.outputs[0],ln.inputs[0]); dv=N.new("ShaderNodeMath"); dv.operation="DIVIDE"; dv.inputs[1].default_value=.0200; L(ln.outputs["Value"],dv.inputs[0]); rp=N.new("ShaderNodeValToRGB"); E=rp.color_ramp.elements; E[0].position=.40; E[0].color=(.002,.0015,.001,1); E[1].position=1.0; E[1].color=(.010,.004,.002,1)
    for p,c in((.46,tuple(x*.45 for x in c1)),(.66,c2),(.84,c1),(.94,(.022,.008,.003))): k=E.new(p); k.color=(*c,1)
    L(dv.outputs[0],rp.inputs[0]); at=N.new("ShaderNodeMath"); at.operation="ARCTAN2"; L(sx.outputs[0],at.inputs[0]); L(sx.outputs[2],at.inputs[1]); nz=N.new("ShaderNodeTexNoise"); nz.noise_dimensions="1D"; nz.inputs["Scale"].default_value=9; L(at.outputs[0],nz.inputs["W"]); mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.blend_type="MULTIPLY"; mx.inputs[0].default_value=.55; L(rp.outputs[0],mx.inputs[6]); L(nz.outputs[0],mx.inputs[7]); L(mx.outputs[2],B.inputs["Base Color"]); return m
skinmat("gskin"); irismat("girH",(.20,.075,.018),(.52,.24,.06)); m_("gwhite",(.88,.85,.80),.10,Coat_Weight=1.0,Subsurface_Weight=.15,Subsurface_Scale=.004); m_("glash",(.012,.006,.004),.55); m_("gspark",(1,1,1),.3,Emission_Color=(1,.97,.9,1),Emission_Strength=3.5); m_("gmouth",(.10,.012,.012),.5); m_("gtooth",(.90,.87,.80),.18,Coat_Weight=.6); m_("gtong",(.66,.17,.15),.35,Subsurface_Weight=.2,Subsurface_Scale=.01); m_("gtear",(.80,.90,1),.02,Coat_Weight=1.0,Transmission_Weight=.85,IOR=1.33); m_("gwhiteT",(.94,.90,.80),.6); m_("gredT",(.72,.02,.01),.55); m_("gbrow",(.085,.030,.012),.6); m_("ghair",(.030,.013,.008),.38,Sheen_Weight=.2)
m_("gpearl",(.90,.86,.78),.16,Coat_Weight=1.0); m_("gruby",(.55,.005,.015),.05,Coat_Weight=1.0,Emission_Color=(1,.02,.03,1),Emission_Strength=.15); m_("gemer",(.01,.33,.10),.05,Coat_Weight=1.0); bump(m_("ggold",(1.0,.60,.16),.22,Metallic=1.0),120,.10,.0015)
# ---------- a part that changes with the mood ----------
def morph(F,name,fn,m,col=None):
    """fn(parameters) -> (points, faces), always the same number of points"""
    v,f=fn(CALM); o=mesh_(name,v,f,m); o.shape_key_add(name="calm")
    for k,d in MOODS.items():
        if k=="calm": continue
        w,_=fn({**CALM,**d}); q=o.shape_key_add(name=k); q.data.foreach_set("co",[c for p in w for c in p]); q.slider_max=1.3
    if col: a=o.data.attributes.new("col","FLOAT_COLOR","POINT"); a.data.foreach_set("color",[c for p in v for c in (*col(Vector(p)),1)])
    o.parent=F["root"]; F["M_"].append(o); return o
def mood(F,L):
    """[(second,{"smile":.8,"sad":.2})], everything that is not named goes to 0"""
    for o in F["M_"]:
        K=o.data.shape_keys.key_blocks
        for k in MOODS:
            if k=="calm": continue
            for t,d in L: K[k].value=d.get(k,0); K[k].keyframe_insert("value",frame=1+t*FPS)
    for k in"LR":   # no light spot on a closed eye
        for t,d in L: F["sp"+k].scale=(max(.001,1-min(1,1.6*d.get("closed",0))),)*3; F["sp"+k].keyframe_insert("scale",frame=1+t*FPS)
def look(F,L):
    for k,o_ in(("L",.10),("R",-.10)): keys(F["eye"+k],"rotation_euler",[(t,(u,0,-s+o_)) for t,s,u in L])
def tubep(P,R_,n=8):
    """tube with its own radius at every point"""
    P=[Vector(p) for p in P]; v=[];f=[]; u=None; N=len(P)
    for i,p in enumerate(P):
        d=(P[min(i+1,N-1)]-P[max(i-1,0)]); d=d.normalized() if d.length>1e-9 else Vector((1,0,0))
        if u is None: u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0)))
        u=(u-d*u.dot(d)).normalized(); w=d.cross(u); v+=[tuple(p+(u*math.cos(a)+w*math.sin(a))*R_[i]) for a in[2*PI*k/n for k in range(n)]]
        if i: b=(i-1)*n; f+=[(b+k,b+(k+1)%n,b+n+(k+1)%n,b+n+k) for k in range(n)]
    return v,f
def eye(F,k,c,r,iris,lidcol,skin="gskin"):
    """eyeball, two lids with an almond opening, lashes. c = middle, k = L or R"""
    s=-1 if k=="L" else 1; H=F["root"]; g=empty(F["name"]+"ey"+k,c); g.parent=H; F["eye"+k]=g
    o=ball("ew",(0,0,0),r,"gwhite",seg=48); o.parent=g
    v=[];f=[]; n=48; J=14; cr=r*.590   # cornea and iris: a cap a little in front of the white
    for j in range(J+1):
        q=cr*j/J; y=math.sqrt(max(0,(r*1.008)**2-q*q))+r*.030*(1-(j/J)**2)
        for i in range(n): a=2*PI*i/n; v.append((q*math.cos(a),y,q*math.sin(a)))
        if j: b=(j-1)*n; f+=[(b+i,b+(i+1)%n,b+n+(i+1)%n,b+n+i) for i in range(n)]
    o=mesh_("ir",v,f,iris); o.parent=g
    sp=[ball("hl",(-.0068,r*1.045,.0082),.0036,"gspark",(1,.35,1),12),ball("hl2",(.0060,r*1.045,-.0066),.0016,"gspark",(1,.35,1),10)]
    for x in sp: x.visible_shadow=False; x.visible_diffuse=False; x.visible_glossy=False
    sg=empty(F["name"]+"sp"+k,(0,0,0)); sg.parent=g; F["sp"+k]=sg; parent(sp,sg)
    out=.10*s; RR=r*1.060; sf=F["sm"]; C_=56; A_,Bu,Bd=r*1.15,r*1.08,r*1.16   # outer ellipse of the patch on the face
    def pt(th,ph,R0=RR): a,b=math.radians(th),math.radians(ph); d=Vector((math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b))); d=Matrix.Rotation(-out,3,"Z")@d; return tuple(Vector(c)+d*R0)
    def edge(th,p,up):
        u=max(-1,min(1,th/C_)); base=p["t"]*(th*s/C_)-2; w=math.cos(u*PI/2)
        if up: return base+max(p["U"]*w**.72,-p["L"]*w**.9+.4) if p["U"]>0 else base+p["U"]*w**.9
        return base-p["L"]*w**.90
    def lid(up):
        def fn(p):
            v=[];f=[]; nt,nv=48,16
            for i in range(nt+1):   # first row: thickness of the edge, inside
                th=-C_+2*C_*i/nt; v.append(pt(th,edge(th,p,up),r*1.004))
            for j in range(nv+1):
                w=j/nv
                for i in range(nt+1):
                    u=-1+2*i/nt; th=C_*u; e=Vector(pt(th,edge(th,p,up))); g_=u*PI/2; ox,oz=c[0]+(A_ if u*s>0 else r*1.03)*math.sin(g_),c[2]+(Bu if up else -Bd)*math.cos(g_); oy=sf(ox,oz)
                    x,z=e.x+(ox-e.x)*w,e.z+(oz-e.z)*w; dd=RR*RR-(x-c[0])**2-(z-c[2])**2; ys=c[1]+math.sqrt(dd) if dd>0 else c[1]; k=ss((w-.08)/.74) if up else ss((w-.02)/.70); ys=max(ys,e.y-.004); fl=math.cos(u*PI/2)
                    y=ys+(sf(x,z)-ys)*k+fl*(1-k)*((.0016*math.exp(-((w-.20)/.10)**2)-.0020*math.exp(-((w-.46)/.09)**2)) if up else 0); bb=(r*1.050)**2-(x-c[0])**2-(z-c[2])**2; bl=c[1]+math.sqrt(bb) if bb>0 else -1; q_=max(0,1-abs(y-bl)/.004); y=max(y,bl)+.001*q_*q_; v.append((Vector((x,y+.0003-.0007*ss((w-.72)/.28),z))+F["df"](Vector((x,y,z)),p)*ss(w*1.05))[:])
            n=nt+1
            for j in range(nv+1): b=j*n; f+=[((b+i+1,b+i,b+n+i,b+n+i+1) if not up else (b+i,b+i+1,b+n+i+1,b+n+i)) for i in range(nt)]
            return v,f
        return fn
    morph(F,"lidU"+k,lid(True),skin,lidcol); morph(F,"lidD"+k,lid(False),skin,lidcol)
    def lash(up):
        def fn(p):
            P=[];R_=[]
            for i in range(33):
                th=-C_*1.00+2*C_*i/32; u=i/32 if s>0 else 1-i/32; P.append(pt(th,edge(th,p,up)+(.8 if up else -.8),RR*1.012)); R_.append((.00085+.00105*u if up else .00030+.0003*u))
            e=Vector(P[-1] if s>0 else P[0]); w=e+Vector((s*.0052,-.0035,.0026+p["t"]*.0002))
            if up: P=(P+[tuple(w)]) if s>0 else ([tuple(w)]+P); R_=(R_+[.0002]) if s>0 else ([.0002]+R_)
            return tubep(P,R_,8)
        return fn
    morph(F,"lashU"+k,lash(True),"glash"); morph(F,"lashD"+k,lash(False),"glash")
def hanumanface(name="HF",crown=True,dens=1.0):
    """front +y, middle of the skull at (0,-.01,.09), chin at z -.065; about .26 m high without the crown"""
    H=empty(name); F=dict(root=H,M_=[],name=name); q=random.Random(5)
    EX,EY,EZ,ER=.0465,.0605,.0880,.0365
    A=[el((0,-.014,.092),.118,(1.0,1.02,1.06),seg=40),el((0,.030,.084),.092,(1.06,.80,1.08),seg=40),el((0,.026,.000),.078,(1.10,.98,.86),seg=36)]
    A+=[el((s*.056,.046,.026),.0440,(1.02,.94,1.0),seg=28) for s in(-1,1)]+[el((0,.066,.000),.0640,(1.10,.86,.76),seg=40),el((0,.078,-.040),.0270,(1.35,.86,.82),seg=28)]
    A+=[tb([(-.074,.058,.122),(-.040,.088,.1440),(0,.094,.1300),(.040,.088,.1440),(.074,.058,.122)],[.009,.0120,.013,.0120,.009],None,6,14),tb([(0,.090,.112),(0,.100,.088),(0,.108,.062),(0,.114,.050)],[.0100,.0095,.0110,.0130],None,6,16),el((0,.1190,.0450),.0135,(1.20,.90,.86)),el((-.0145,.1110,.0415),.0098,(1.10,1.0,.86)),el((.0145,.1110,.0415),.0098,(1.10,1.0,.86))]
    fc=sculpt("gf",A,None,.0032,16,0,.55); me=fc.data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces)
    for _ in range(2): bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if all(abs(v.co.x)<.056 and -.040<v.co.z<.018 and v.co.y>.055 for v in e.verts)],cuts=1,smooth=.6,use_grid_fill=True); bmesh.ops.triangulate(bm,faces=bm.faces)
    bm.verts.index_update(); base=[v.co.copy() for v in bm.verts]; tris=[tuple(v.index for v in p.verts) for p in bm.faces]; bm.free()
    bvh=BVHTree.FromPolygons(base,tris); bpy.data.objects.remove(fc)
    sf=lambda x,z:(lambda h:h[0].y if h[0] else .05)(bvh.ray_cast(Vector((x,.4,z)),Vector((0,-1,0)))); F["sf"]=sf; F["sm"]=lambda x,z:sum(sf(x+a,z+b) for a,b in((0,0),(.0018,0),(-.0018,0),(0,.0018),(0,-.0018)))/5
    for p in base:   # sockets, hidden behind the skin of the lids
        for s in(-1,1):
            dz=p.z-EZ; d=((p.x-s*EX)/(ER*(1.13 if p.x*s>EX else 1.00)))**2+(dz/(ER*(1.06 if dz>0 else 1.12)))**2
            if d<.74 and p.y>.03: p.y-=.045*min(1,(.74-d)/.12)
    ZM=-.0045
    zmid=lambda x,p:ZM+p["c"]*(abs(x)/p["W"])**2.1-.0016*math.exp(-(x/.006)**2)*(1 if p["a"]<.001 else .3)
    zup=lambda x,p:zmid(x,p)+p["a"]*max(0,1-(x/p["W"])**2)**.60
    zlo=lambda x,p:zmid(x,p)-p["b"]*max(0,1-(x/p["W"])**2)**.60
    def skin_(p):   # coral red around the eyes, lighter muzzle, blush on the cheeks
        b=Vector((.800,.300,.125)); mz=math.exp(-((p.x/.060)**2+((p.z-.000)/.044)**2)**1.0)*ss((p.y-.03)/.06); b=b.lerp(Vector((.900,.430,.220)),.80*mz)
        ck=sum(math.exp(-(((p.x-s*.056)/.022)**2+((p.z-.040)/.020)**2)) for s in(-1,1)); b=b.lerp(Vector((.78,.170,.090)),.60*min(1,ck)); ns=math.exp(-((p.x/.014)**2+((p.z-.045)/.013)**2)); b=b.lerp(Vector((.70,.20,.11)),.5*ns); fh=max(0,min(1,(p.z-.125)/.03)); b=b.lerp(Vector((.62,.25,.09)),.5*fh); return tuple(b)
    def soft(c,p):   # cheeks, corners of the mouth, brows: how far a point of the skin moves
        d=Vector((0,0,0)); fr_=max(0,min(1,(c.y-.030)/.035))
        if fr_<=0: return d
        for s in(-1,1):
            w=math.exp(-(((c.x-s*.052)/.024)**2+((c.z-.034)/.022)**2))*fr_*p["ch"]; d+=Vector((s*.0035,.0050,.0068))*w
            co_=math.exp(-(((c.x-s*(p["W"]+.004))/.013)**2+((c.z-ZM-p["c"])/.013)**2))*fr_; d+=Vector((s*.0012,-.0032,(p["c"]-CALM["c"])*.55))*co_*(.55+.45*p["ch"])
            bi=math.exp(-(((c.x-s*.022)/.017)**2+((c.z-.130)/.013)**2))*fr_; bo=math.exp(-(((c.x-s*.060)/.018)**2+((c.z-.128)/.013)**2))*fr_; d.z+=.55*(p["i"]*bi+p["o"]*bo+p["m"]*.6*(bi+bo)); d.x-=s*.0022*p["k"]*bi; d.y+=.0022*p["k"]*bi
        return d
    F["df"]=soft
    def facefn(p):
        v=[]
        for c in base:
            d=c+soft(c,p)
            if c.y>.030:
                low=max(0,min(1,(ZM-c.z)/.030))*max(0,min(1,(c.y+.01)/.06)); d.z-=p["b"]*.95*ss(low*1.2); d.y-=p["b"]*.28*ss(low*1.2)   # the jaw
                if abs(c.x)<p["W"]:
                    if p["a"]+p["b"]>.002 and zlo(c.x,p)+.0005<d.z<zup(c.x,p)-.0003: d.y-=.030
                    g=math.exp(-((c.z-zmid(c.x,p))/.0022)**2)*(1-(c.x/p["W"])**4); d.y-=.0030*g*(1 if p["b"]<.002 else 0)
            v.append(tuple(d))
        return v,tris
    fo=morph(F,name+"face",facefn,"gskin",skin_)
    # lips: two soft rolls that follow the opening
    LC=lambda c:(lambda p:c)
    def yy(x,z,p): zz=z+(p["b"]*.9 if z<ZM-.003 else 0); return sf(x,zz)-(p["b"]*.25 if z<ZM-.003 else 0)
    def lip(up):
        def fn(p):
            P=[];R_=[]; n=40
            for i in range(n+1):
                u=-1+2*i/n; x=p["W"]*u; z=(zup if up else zlo)(x,p); r=(.0034+.0022*(1-abs(u)**1.6)+(.0006*math.exp(-((abs(u)-.22)/.14)**2) if up else .0012*(1-u*u)))*(1-.72*abs(u)**5); z+=(r*.62 if up else -r*.70); P.append((x,yy(x,z,p)+.0002-.0016*abs(u)**4,z)); R_.append(r)
            return tubep(P,R_,12)
        return fn
    morph(F,"lipU",lip(True),"gskin",LC((.60,.130,.085))); morph(F,"lipD",lip(False),"gskin",LC((.70,.190,.125)))
    def cav(p):   # the dark inside
        v=[];f=[]; n,m=30,6
        for j in range(m+1):
            for i in range(n+1): x=p["W"]*.96*(-1+2*i/n); a,b=zlo(x,p),zup(x,p); z=a+(b-a)*j/m; v.append((x,yy(x,z,p)-.0165-.006*math.sin(PI*j/m)*(p["b"]>.002),z))
            if j: q_=(j-1)*(n+1); f+=[(q_+i,q_+i+1,q_+n+2+i,q_+n+1+i) for i in range(n)]
        return v,f
    morph(F,"cav",cav,"gmouth")
    def teeth(p):   # one calm row above, no gaps, follows the upper lip
        v=[];f=[]; n=36; op=min(1,(p["a"]+p["b"])/.012); hh=.0074
        for i in range(n+1):
            x=p["W"]*.84*(-1+2*i/n); z=zup(x,p)+.0012; y=sf(x,ZM+.004)-.0070-.010*(1-op)-.10*x*x/.03
            groove=.0006*(abs(math.sin(PI*(i/n)*8))**.35-1)
            for w in(0,.25,.75,1): v.append((x,y+groove+(-.0012 if w in(0,1) else 0),z-hh*op*w*(1-.35*(x/p["W"])**2)))
            if i: b=4*(i-1); f+=[(b+k,b+4+k,b+5+k,b+1+k) for k in range(3)]
        return v,f
    morph(F,"teeth",teeth,"gtooth")
    def tong(p):
        v=[];f=[]; n,m=16,10; op=min(1,p["b"]/.012)
        for j in range(m+1):
            for i in range(n+1): a=PI*i/n; r=.0195*p["W"]/.040; t=j/m; v.append((r*math.cos(a)*(1-.25*t),sf(0,ZM)-.014-.012*(1-op)-.016*t+.0035*math.sin(a),zlo(0,p)+.0006-.004*(1-op)+(.0052*math.sin(a)**.8-.0010*math.exp(-((i-n/2)/1.3)**2))*(1-.2*t)))
            if j: b=(j-1)*(n+1); f+=[(b+i,b+i+1,b+n+2+i,b+n+1+i) for i in range(n)]
        return v,f
    morph(F,"tong",tong,"gtong")
    # nostrils
    for s in(-1,1): o=ball("no",(s*.0098,sf(s*.0098,.0365)-.0012,.0360),.0040,"gmouth",(1.15,.5,.62),14); o.rotation_euler=(0,s*.35,0); o.parent=H
    lc=lambda p:tuple(Vector(skin_(p))*(1-.16*math.exp(-min(((p.x-s*EX)/.022)**2+((p.z-EZ-.003)/.014)**2 for s in(-1,1)))))
    for s,k in((-1,"L"),(1,"R")): eye(F,k,(s*EX,EY,EZ),ER,"girH",lc)
    # brows of single hairs
    def brow(s):
        rr=random.Random(11); HS=[(rr.random(),rr.gauss(0,1),rr.uniform(.8,1.2),rr.uniform(-.25,.25)) for _ in range(int(150*max(.6,dens)))]
        def path(u,p): x=s*(.0150+.0640*u)-s*.0035*p["k"]*(1-u); z=.1265+.0130*math.sin(PI*min(1,u*.80+.10))+p["i"]*max(0,1-u)**1.5+p["o"]*u**1.4+p["m"]*math.sin(PI*min(1,u)); return x,z
        def fn(p):
            v=[];f=[]
            for u,g,l,a in HS:
                u0=u**.85; x,z=path(u0,p); x2,z2=path(min(1.06,u0+.05),p); wd=.0036*(1-.70*u0)+.0006; z+=g*wd*.62; d=Vector((x2-x,0,z2-z)).normalized(); d=(d+Vector((0,0,.55*(1-u0)-.10*g+a))).normalized(); L_=.0125*l*(1-.25*u0); P=[]
                for w in(0,.35,.7,1): xx,zz=x+d.x*L_*w,z+d.z*L_*w; P.append((xx,sf(xx,min(.150,zz))+.0006+.0040*math.sin(PI*w*.75),zz))
                a_,b_=tubep(P,[.00062,.00060,.00040,.00008],5); n0=len(v); v+=a_; f+=[tuple(n0+i for i in t) for t in b_]
            return v,f
        return fn
    for s in(-1,1): morph(F,"brow%d"%s,brow(s),"gbrow")
    # tilak: white U, red line
    sn=lambda x,z,o=.0006:(x,sf(x,z)+o,z); U_=[sn(*p) for p in((-.0125,.1720),(-.0118,.1590),(-.0100,.1470),(-.0066,.1375),(-.0025,.1320),(.0025,.1320),(.0066,.1375),(.0100,.1470),(.0118,.1590),(.0125,.1720))]; v,f=tubep(crom(U_,5),[.0021]*46,8); w=mesh_("tl",v,f,"gwhiteT"); v,f=tubep(crom([sn(0,z) for z in(.1720,.1600,.1490,.1385)],6),[.0024]*19,8); r_=mesh_("tr",v,f,"gredT"); parent([w,r_],H)
    # fur around the face, ruff on the cheeks
    furmat_(name+"m"); fm=name+"m"; C1,C2=(.90,.46,.110),(.56,.200,.035); CL=(1.0,.72,.34)
    hf=sculpt("hf",[el((0,-.016,.092),.1175,(.99,1.03,1.06),seg=40),el((0,.024,-.012),.074,(1.07,.98,.84),seg=32),el((-.060,.030,.026),.045),el((.060,.030,.026),.045),el((0,.060,-.050),.030,(1.3,.9,.7)),tb([(0,-.02,-.02),(0,-.02,-.09),(0,-.02,-.15)],[.078,.072,.082])],fm,.0070,4); hf.parent=H
    for v in hf.data.vertices:   # the fur skin stays behind the bare face
        w=ss((1-((v.co.x/.098)**2+((v.co.z-.070)/(.102 if v.co.z>.07 else .150))**2))/.25)*ss((v.co.y-.0)/.03); v.co.y-=.050*w
    hc=lambda p,u:_l(_l(C2,C1,u),CL,.60*ss((abs(p.x)-.045)/.035)*ss((.055-p.z)/.05)*ss((p.y+.02)/.05)); paint(hf,hc)
    bare=lambda p:p.y>.012 and ((p.x/.0885)**2+((p.z-.070)/(.100 if p.z>.07 else .126))**2)<1
    fur(hf,int(42000*dens),lambda p:.015+.021*ss((abs(p.x)-.050)/.045)*ss((.075-p.z)/.07)+.010*ss((.03-p.y)/.06),hc,lambda p:(p.x*5.5,-.50+(.25 if p.z<-.03 else 0),(.45 if p.z>.11 else -.62)),fm,r=.00058,lift=.30,seed=3,jit=.20,skip=bare)
    fur(hf,int(2600*dens),.017,lambda p,u:_l(C1,CL,.3+.5*u),lambda p:(p.x*2,-.1,-1),fm,r=.00048,lift=.40,seed=9,jit=.25,skip=lambda p:not(p.z<-.066 and p.y>.030))
    # ears with rings
    for s in(-1,1):
        ea=empty(name+"ea%d"%s,(s*.124,.012,.080)); ea.parent=H; ea.scale=(.88,)*3; ea.rotation_euler=(0,s*.12,-s*.80)
        o=sculpt("er",[lathe("o",[(.016,-.008),(.033,-.006),(.0375,.001),(.0350,.0070),(.0270,.0065),(.016,.000),(.004,-.001)],"white",(0,0,0),rot=(0,PI/2*s,0),n=36),el((0,.000,.030),.014,(.55,.9,1.35)),el((0,0,-.031),.0125,(.6,1,1.2))],"gskin",.0026,3); a=o.data.attributes.new("col","FLOAT_COLOR","POINT"); a.data.foreach_set("color",[c for p in o.data.vertices for c in (*((.60,.20,.095) if abs(p.co.y)+abs(p.co.z)>.022 else (.50,.120,.070)),1)]); o.parent=ea
        fo_=empty(name+"kd%d"%s,(s*.014,.014,-.043)); fo_.parent=ea; F["ring%d"%s]=fo_
        P=[curve("k1",[(0,.0155*math.cos(a),-.0165+.0155*math.sin(a)) for a in[2*PI*i/40 for i in range(40)]],.0034,"ggold",True),ball("k2",(0,0,-.0165),.0078,"gruby",(.7,1,1),18)]+[ball("k3",(0,.0210*math.cos(a),-.0165+.0210*math.sin(a)),.0026,"gpearl",seg=10) for a in[2*PI*i/16 for i in range(16)]]+[lathe("k4",[(.001,0),(.0050,-.004),(.0062,-.010),(.0030,-.016),(.001,-.018)],"ggold",(0,0,-.038),n=16)]; parent(P,fo_)
    # long dark hair behind the ears
    furmat_(name+"h"); pts=[];rs=[];cols=[]; K=22
    for i in range(46):
        u=-1+2*i/45; a=u*2.02; x0,y0=.112*math.sin(a),-.016-.116*math.cos(a); ln=q.uniform(.27,.36); wv=q.uniform(0,6.3); P=crom([(x0*.86,y0*.90,.175),(x0*1.06,y0*1.06-.016,.075)]+[(x0*(1.16+.34*w)+.017*math.sin(wv+7*w),y0*(1.10+.05*w)-.014*w+.014*math.cos(wv+7*w),.075-ln*w) for w in(.2,.4,.6,.8,1)],8); P=[Vector(P[round(k*(len(P)-1)/(K-1))]) for k in range(K)]
        for h_ in range(int(190*dens)):
            a2,r2=q.uniform(0,2*PI),q.random()**.6; tw=q.uniform(1.5,3); sh=q.uniform(.86,1); fz=q.uniform(0,6); c_=q.uniform(.5,1.6)
            for k in range(K): w=k/(K-1); R2=.0145*r2*(1-.80*w**2); p=P[min(K-1,round(k*sh))]*1.0; pts.append(p+Vector((math.cos(a2+tw*w)*R2+.0012*math.sin(fz+9*w),math.sin(a2+tw*w)*R2,-.004*w*r2))); rs.append(.00052*(1-w)**.5+.00006)
            cols.append((.050*c_,.021*c_,.010*c_,1))
    hc=bpy.data.hair_curves.new("lh"); hc.add_curves([K]*len(cols)); hc.points.foreach_set("position",[c for p in pts for c in p]); hc.points.foreach_set("radius",rs); A=hc.attributes.new("col","FLOAT_COLOR","CURVE"); A.data.foreach_set("color",[c for x in cols for c in x])
    hc.materials.append(M[name+"h"]); o=bpy.data.objects.new("lh",hc); C.objects.link(o); o.parent=H
    if crown:   # mukut: band with jewels, tall front leaf, three steps, pearls
        cr=empty(name+"cr",(0,-.010,.050)); cr.parent=H; cr.rotation_euler=(.05,0,0); cr.scale=(.915,.915,.76); F["crown"]=cr; sy=1.02
        P=[lathe("c",[(.112,.140),(.1265,.1405),(.1300,.146),(.1290,.153),(.1265,.156),(.1265,.172),(.1290,.175),(.1300,.182),(.1265,.1875),(.112,.188)],"ggold",sy=sy,n=96),lathe("c",[(.108,.184),(.116,.190),(.113,.212),(.101,.232),(.104,.238),(.101,.246),(.088,.262),(.074,.280),(.077,.286),(.074,.293),(.056,.312),(.038,.328),(.041,.334),(.038,.340),(.022,.354),(.013,.362),(.017,.371),(.013,.381),(.004,.400),(.001,.402)],"ggold",sy=sy,n=72)]
        for z,r,m_2,n in((.1478,.1305,.0027,64),(.1805,.1305,.0027,64),(.238,.1045,.0024,52),(.286,.0775,.0022,40)): P+=[ball("p",(r*math.sin(a),r*sy*math.cos(a),z),m_2,"gpearl",seg=10) for a in[2*PI*i/n for i in range(n)]]
        for i in range(18):
            a=2*PI*(i+.5)/18; gm="gruby" if i%2 else "gemer"; P.append(ball("g",(.1275*math.sin(a),.1275*sy*math.cos(a),.164),.0062,gm,(1,.55,1.05),14)); P[-1].rotation_euler=(0,0,-a); c_=curve("gb",[(.0078*math.cos(t),0,.0082*math.sin(t)) for t in[2*PI*k/20 for k in range(20)]],.0011,"ggold",True); c_.location=(.1290*math.sin(a),.1290*sy*math.cos(a),.164); c_.rotation_euler=(0,0,-a); P.append(c_)
        def petal(a,z,h,w,r,tilt,gem=None):
            e=empty("pe",(r*math.sin(a),r*sy*math.cos(a),z)); e.rotation_euler=(tilt,0,-a); L_=[(-w*math.sin(PI*min(1,.12+.88*t))**.75*(1-.15*t),h*t) for t in[k/14 for k in range(15)]]; out=[(x,y) for x,y in L_]+[(-x,y) for x,y in L_[::-1][1:]]; K=[plate("pp",[out],.0050,"ggold",(0,0,0),.0016,rot=(PI/2,0,0))]
            C_=[(x*.97,.0032,y) for x,y in L_]+[(-x*.97,.0032,y) for x,y in L_[::-1][1:]]; K.append(curve("pr",C_,.0015,"ggold",False)); I=[(x*.62,.0036,h*.16+y*.62) for x,y in L_]+[(-x*.62,.0036,h*.16+y*.62) for x,y in L_[::-1][1:]]; K.append(curve("pi",I,.0010,"ggold",False))
            if gem: K.append(ball("pg",(0,.0042,h*.42),w*.34,gem,(1,.42,1.35),18)); K+=[ball("pq",(w*.52*math.cos(t),.0046,h*.42+w*.66*math.sin(t)),.0013,"gpearl",seg=8) for t in[2*PI*k/18 for k in range(18)]]
            K.append(ball("pt",(0,.0015,h+.002),.0030,"gpearl",seg=10)); parent(K,e); return e
        for i in range(-4,5):
            a=i*.37; h=(.082,.066,.056,.048,.042)[abs(i)]; w=(.0265,.0200,.0185,.0170,.0160)[abs(i)]; P.append(petal(a,.186,h,w,.1235,-.10,("gruby","gemer","gruby","gemer","gruby")[abs(i)]))
        for i in range(5,13): P.append(petal(i*.37,.186,.040,.0155,.1235,-.10))
        parent(P,cr)
    mood(F,[(0,{})]); look(F,[(0,0,0)]); return F
_MG={}
def marigold(r=.03,m="marig",seed=1):
    """one flower head of many small petals"""
    k=(round(r,4),m,seed)
    if k not in _MG:
        q=random.Random(seed); e=empty("mg"); P=[ball("c",(0,0,0),r*.72,m,(1,1,.8),14)]
        for j,(z,rr,n,t) in enumerate(((-.15,.92,15,.15),(.12,.84,14,.55),(.36,.64,11,.95),(.55,.38,8,1.3),(.66,.12,4,1.5))):
            for i in range(n): a=2*PI*(i+.5*(j%2))/n+q.uniform(-.1,.1); o=ball("p",(rr*r*math.cos(a),rr*r*math.sin(a),z*r),r*.27,m,(1,.85,.30),10); o.rotation_euler=(0,-t+q.uniform(-.15,.15),a); P.append(o)
        parent(P,e); _MG[k]=bake("MG",e)
    return _MG[k]
def tear(F,s=1,t=.55):
    """a tear on the cheek under the eye; s side, t 0 at the lid .. 1 at the jaw"""
    x=s*(.047+.008*t); z=.062-.056*t; y=F["sf"](x,z)+.0006; d=lathe("td",[(.0001,.0085),(.0012,.0050),(.0030,.0008),(.0036,-.0020),(.0030,-.0044),(.0016,-.0056),(.0001,-.0060)],"gtear",(x,y,z),n=24); d.scale=(1.5,.8,1.5); d.parent=F["root"]; return [d]
