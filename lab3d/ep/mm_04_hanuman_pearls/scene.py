"""mythical_Minds 04: why did Hanuman break the pearls? x=0 the green hall of Ayodhya (he stands at (0,4.6), throne y=10.6), x=30 hook, x=45 breaking a pearl, x=60 coronation from behind, x=75 the gift, x=90 shoe, x=105 the man's hand, x=120 the palm, x=140 the light."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from hanuman3d import *
import lib3d,myth3d,nature3d,parts,squirrel3d,vanar3d,hanuman3d
visible=lib3d.visible=myth3d.visible=nature3d.visible=parts.visible=squirrel3d.visible=vanar3d.visible=hanuman3d.visible=visible_j
END=41.4; q=random.Random(4); ONLY=os.environ.get("ONLY",""); on=lambda k:not ONLY or k in ONLY
c=[0,2.98,4.36,6.72,9.60,11.00,12.20,14.45,15.72,17.34,19.50,20.80,22.00,23.90,25.76,27.02,28.86,30.20,31.52,34.74,36.50,38.22]; c=[(fr(x)-1)/FPS for x in c]; CUTS_=c[1:]
HK,TE,AY,ST,PD,P1,JH,DT,KH,VA,PU,DH,BO,JS,TA,TU,CH,SM,HA,AN,UD,LA=c
HALL=[(TE,AY),(PD,P1),(JH,VA),(PU,DH),(BO,JS),(TA,AN),(UD,END+1)]
ss=lambda u:(lambda u:u*u*(3-2*u))(max(0,min(1,u)))
def kf(o,t,**k):
    for p,v in k.items(): setattr(o,p,v); o.keyframe_insert(p,frame=1+t*FPS)
def ekey(o,L):
    for t,v in L: o.data.energy=v; o.data.keyframe_insert("energy",frame=1+t*FPS)
def lamp_(name,loc,e,col,spans,r=.05,L=None):
    o=light("POINT",name,loc,(loc[0],loc[1],loc[2]-1),e,col,spans,shadow_soft_size=r)
    if L: ekey(o,L)
    return o
def ar(name,loc,tgt,e,col,spans,sx=1.2,sy=1.2,L=None):
    o=light("AREA",name,loc,tgt,e,col,spans,shape="RECTANGLE",size=sx,size_y=sy)
    if L: ekey(o,L)
    return o
def emis(m,L):
    B=next(n for n in M[m].node_tree.nodes if n.type=="BSDF_PRINCIPLED").inputs["Emission Strength"]
    for t,v in L: B.default_value=v; B.keyframe_insert("default_value",frame=1+t*FPS)
# ---------- materials: green marble, ivory, gold ----------
bump(m_("gm1",(.010,.060,.043),.13,Coat_Weight=.5),9,.05); bump(m_("gm2",(.018,.092,.064),.13,Coat_Weight=.5),9,.05); bump(m_("iv",(.80,.70,.55),.45),18,.12,.005); bump(m_("iv2",(.62,.50,.36),.55),18,.12,.005); bump(m_("gw",(.014,.105,.078),.75),16,.2,.01); bump(m_("gw2",(.010,.070,.055),.75),16,.2,.01)
skygrad("day",(1,.40,.09),(.62,.62,.52),1.05,.6,4.4); m_("string",(.55,.06,.03),.6); m_("thr",(.80,.55,.18),.4,Metallic=.6)
def column_(x,y,h,r,m,z=0):
    L_=[(r*1.55,0),(r*1.55,.10),(r*1.35,.12),(r*1.42,.20),(r*1.15,.26),(r,.34)]+[(r*(1-.10*i/22)*(1+(.04 if i%2 else 0)),.34+(h-1.0)*i/22) for i in range(23)]+[(r*1.15,h-.62),(r,h-.56),(r*1.35,h-.38),(r*1.7,h-.22),(r*1.75,h)]
    return [lathe("col",L_,m,(x,y,z),n=28)]+[lathe("cg",[(r*a,b),(r*(a+.13),b+.02),(r*(a+.13),b+.06),(r*a,b+.08)],"goldm",(x,y,z),n=28) for a,b in((.97,h-.72),(1.03,.30),(1.0,1.0))]
def arch(x,y,w,h0,rise,W,H,m,th=.34,cusps=9,rim=True):
    P=[(w*u,h0+rise*(1-abs(u)**1.7)**.75-.07*abs(math.sin(PI*cusps*(u+1)/2))**.8*(1 if abs(u)<.97 else 0)) for u in[-1+i/70 for i in range(141)]]
    o=plate("arch",[[(-W,0),(-w,0)]+P+[(w,0),(W,0),(W,H),(-W,H)]],th,m,(x,y,0),.012,rot=(PI/2,0,0)); return [o]+([curve("ar",[(x-w,y-s*(th/2+.01),0)]+[(x+a,y-s*(th/2+.01),b) for a,b in P]+[(x+w,y-s*(th/2+.01),0)],.030,"goldm") for s in(1,-1)] if rim else [])
def floor_(X,y0,y1,w=4.0,s=.8):
    nx=int(2*w/s); return boxes("fl",[(X-w+s*(i+.5),y0+s*(j+.5),-.03,s-.006,s-.006,.06,(i+j)%2) for i in range(nx) for j in range(int((y1-y0)/s)+1)],["gm1","gm2"],.004)
def backdrop(X,spans,y=2.6,sun=1.0,ax=1.0):
    """out of focus hall behind a close picture"""
    P=[floor_(X,-1.6,y+1.4,2.8,.4)]+arch(X+ax,y+1.4,.80,1.0,.9,5,5,"gw",.3)+column_(X+ax-1.25,y+.7,4,.15,"iv")+column_(X+ax+1.25,y+.7,4,.15,"iv"); d=cyl("dsk",(X+ax,y+2.6,1.3),2.2,.02,"day",rot=(PI/2,0,0),n=60,bev=0); d.visible_shadow=False; P.append(d)
    for i in range(7): x=X-1.9+.62*i; e=diya2((x,y+.55+.2*(i%2),0),1.5); P.append(e)
    [visible(o,spans) for o in P]
    for o in(ar("bdk",(X-1.2,-1.0,2.0),(X,.1,.4),34*sun,(1,.86,.68),spans,.9,.9),ar("bdr",(X+.9,1.5,1.7),(X,0,.4),46*sun,(1,.68,.38),spans,.7,1.1)): o.visible_glossy=False
    ar("bdb",(X-1.5,y,2.5),(X,y+1.5,1),70,(1,.75,.5),spans,1,1); return P
def couple(big=False):
    """Ram and Sita on one seat as calm shapes, front to -y. No faces: they are only seen as shining or dark figures"""
    e=empty("CPL"); out={}
    def fig(x,w,h,crown,lady_):
        P=[el((x,0,.62*h),.165*w,(1.05,.78,1.25)),el((x,.0,.80*h),.190*w,(1.18,.64,.72)),el((x,0,.94*h),.058,(1.1,1.1,1.5)),el((x,-.01,1.08*h),.094,(.92,1,1.14)),el((x,0,.46*h),.22*w,(1.10,.95,.60)),el((x-.17*w,0,.875*h),.062*w),el((x+.17*w,0,.875*h),.062*w)]
        for s in(-1,1): P+=[tb([(x+s*.17*w,0,.86*h),(x+s*.245*w,-.03,.67*h),(x+s*.17*w,-.20,.545*h)],[.056*w,.050*w,.040*w]),tb([(x+s*.08*w,.0,.47*h),(x+s*.14*w,-.25,.48*h),(x+s*.13*w,-.40,.44*h),(x+s*.10*w,-.40,.12)],[.10*w,.088*w,.078*w,.048*w]),el((x+s*.10*w,-.44,.06),.045,(1,1.7,.7))]
        if crown: P+=[lathe("k",[(.100,0),(.118,.02),(.112,.06),(.118,.085),(.092,.13),(.058,.17),(.050,.18),(.026,.215),(.030,.23),(.006,.265)],"white",(x,0,1.15*h),n=28)]
        if lady_: P+=[tb([(x,.05,1.10*h),(x,.075,.90*h),(x,.08,.62*h)],[.105,.150,.185]),el((x,.025,1.10*h),.112,(1,.95,1.10)),lathe("k",[(.05,0),(.055,.02),(.02,.07),(.004,.11)],"white",(x,0,1.21*h),n=20),tb([(x-.22,-.38,.34),(x,-.42,.36),(x+.22,-.38,.34)],[.13,.14,.13]),tb([(x-.20,-.38,.14),(x,-.42,.14),(x+.20,-.38,.14)],[.14,.15,.14])]
        else: P+=[tb([(x-.18,-.02,.92*h),(x-.02,-.15,.72*h),(x+.16,-.04,.55*h)],[.03,.035,.03])]
        return P
    a=sculpt("cR",fig(-.29,1.06,1.05,True,False),None,.014,4); b=sculpt("cS",fig(.30,.86,.97,False,True),None,.014,4); a.parent=b.parent=e; return e,a,b
def raymat(n,L,st=2.2,col=(1,.62,.24)):
    m=M[n]=bpy.data.materials.new(n); m.use_nodes=True; N,LL=nodes(m); N.clear(); out=N.new("ShaderNodeOutputMaterial"); mx=N.new("ShaderNodeMixShader"); tr=N.new("ShaderNodeBsdfTransparent"); em=N.new("ShaderNodeEmission"); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=st; at=N.new("ShaderNodeAttribute"); at.attribute_name="al"; mu=N.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.use_clamp=True; LL(at.outputs["Fac"],mu.inputs[0]); LL(mu.outputs[0],mx.inputs[0]); LL(tr.outputs[0],mx.inputs[1]); LL(em.outputs[0],mx.inputs[2]); LL(mx.outputs[0],out.inputs[0])
    for t,v in L: mu.inputs[1].default_value=v; mu.inputs[1].keyframe_insert("default_value",frame=1+t*FPS)
def rays(name,m,n=22,seed=2,a0=.05,L0=2.6,L1=4.4):
    """soft rays of light round the origin, flat side to y"""
    v=[];f=[];al=[]; r3=random.Random(seed)
    for i in range(n):
        a=2*PI*i/n+r3.uniform(-.06,.06); w=r3.uniform(.06,.15); L_=r3.uniform(L0,L1)
        for j in range(7):
            u=j/6
            for g,o in((-1,0),(-.5,.55),(0,1),(.5,.55),(1,0)): aa=a+g*w; v.append(((a0+L_*u)*math.cos(aa),.01*i,(a0+L_*u)*math.sin(aa))); al.append(o*(1-u)**1.4*.75)
            if j: b=len(v)-10; f+=[(b+k,b+k+1,b+k+6,b+k+5) for k in range(4)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); a_=me.attributes.new("al","FLOAT","POINT"); a_.data.foreach_set("value",al); o=link(bpy.data.objects.new(name,me),m); o.visible_shadow=False; return o
def rimglow(n,core,rim,st):
    """a figure of light: calm warm inside, bright edges, no details"""
    m=M[n]=bpy.data.materials.new(n); m.use_nodes=True; N,LL=nodes(m); N.clear(); out=N.new("ShaderNodeOutputMaterial"); em=N.new("ShaderNodeEmission"); lw=N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.42; rp=N.new("ShaderNodeValToRGB"); e=rp.color_ramp.elements; e[0].position=.40; e[0].color=(*core,1); e[1].position=.93; e[1].color=(*rim,1); LL(lw.outputs["Facing"],rp.inputs[0]); LL(rp.outputs[0],em.inputs[0]); em.inputs[1].default_value=st; LL(em.outputs[0],out.inputs[0]); return m
# ================================================ H: the hall ================================================
HY=4.6
if on("H"):
    H_=[floor_(0,-4,12,4.0,.8)]+[boxes("inl",[(s*1.62,4,.001,.07,16,.006,0) for s in(-1,1)],["iv"],0)]
    for y in(-.4,2.4,5.2,8.0): H_+=column_(-2.55,y,5.2,.20,"iv")+column_(2.55,y,5.2,.20,"iv")+[box("cb",(0,y,5.45),(8.2,.40,.42),"iv2",.04)]
    for s in(-1,1):
        H_.append(box("w",(s*4.0,4,3),(.2,18,6.2),"gw",.02))
        for y in(1.0,3.8,6.6): P_=arch(0,0,.72,1.7,.85,1.05,3.4,"iv",.10); w_=empty("wi",(s*3.86,y,.5)); w_.rotation_euler=(0,0,PI/2); parent(P_,w_); pn=box("pn",(s*3.89,y,1.95),(.02,1.6,2.9),"day" if s<0 else "gw2",0); pn.visible_shadow=False; H_+=[w_,pn]
    H_+=[box("cei",(0,4,5.75),(8.4,18,.2),"gw2",0)]+arch(0,12.4,1.75,2.3,1.75,6,7.5,"gw",.4)+arch(0,-4.3,1.35,2.2,1.5,6,7.5,"gw",.4)
    for y in(13.4,-5.6): d=box("sk",(0,y,3),(12,.1,9),"day",0); d.visible_shadow=False; H_.append(d)
    H_+=[lathe("s%d"%k,[(2.05-.32*k,0),(2.07-.32*k,.03),(2.05-.32*k,.17),(.004,.175)],"iv" if k%2 else "gm2",(0,10.9,.17*k),n=80,sy=.80) for k in range(4)]; TZ=.69
    H_+=[lathe("cu",[(.72,0),(.80,.06),(.80,.16),(.70,.24),(.004,.25)],"sariR",(0,11.0,TZ+.22),sy=.62),lathe("ba",[(.74,0),(.84,.03),(.80,.20),(.74,.23)],"goldm",(0,11.0,TZ),sy=.62,n=60)]
    # royal umbrella over the throne
    UM=empty("UM",(0,11.45,0)); parent([cyl("po",(0,0,1.9),.026,2.9,"goldm",n=16),lathe("um",[(1.02,-.16),(1.04,-.02),(1.0,.0),(.82,.22),(.50,.38),(.14,.46),(.05,.50),(.07,.56),(.02,.66),(.003,.76)],"iv",(0,0,3.32),n=72),lathe("ug",[(1.045,-.03),(1.065,-.01),(1.045,.02)],"goldm",(0,0,3.32),n=72)]+[ball("ut",(1.03*math.cos(a),1.03*math.sin(a),3.13),.030,"goldm" if i%2 else "pearl",(1,1,1.5),10) for i,a in enumerate([k*PI/20 for k in range(40)])],UM); H_.append(UM)
    CP,ca,cb=couple(); m_("silA",(.030,.020,.045),.45,Sheen_Weight=.3); m_("silB",(.075,.006,.018),.45,Sheen_Weight=.3); ca.data.materials.append(M["silA"]); cb.data.materials.append(M["silB"]); CP.location=(0,11.0,TZ+.03); CP.scale=(1.0,)*3; H_.append(CP)
    # hanging cloths: they sway, and stand still when the court falls silent
    for i,(x,y) in enumerate([(s*1.75,y) for y in(2.4,5.2,8.0) for s in(-1,1)]):
        b=empty("bn",(x,y,5.25)); parent([strip_mesh("bs",[[(-.27+.54*u/8,.03*math.sin(u*1.4+w*.5),-1.75*w/12-(.22*(1-abs(u-4)/4) if w==12 else 0)) for u in range(9)] for w in range(13)],"cYe" if i%4 in(0,3) else "sariR",.006),cyl("br",(0,0,.0),.02,.66,"goldm",rot=(0,PI/2,0),n=12)],b); H_.append(b)
        for f in range(int(TE*FPS),int(END*FPS)+3,4): t=f/FPS; a=1 if t<CH else max(0,1-(t-CH)/.7) if t<UD else 1.6*ss((t-UD)/.5); b.rotation_euler=(.10*a*math.sin(1.9*t+i),.05*a*math.sin(1.5*t+2*i),0); b.keyframe_insert("rotation_euler",frame=1+f)
    [visible(o,HALL) for o in H_]
    # light
    HN_=[x for x in HALL if x[0] not in(UD,)]; U_=[(UD,END+1)]
    ar("Ht",(0,12.1,4.0),(0,5,.6),420,(1,.80,.52),HN_,2.4,2.0); ar("Hl",(-3.6,3.6,3.0),(.4,4.6,1.0),330,(1,.86,.64),HN_,1.6,2.6); ar("Hk",(1.9,-.6,3.8),(0,4.4,1.2),230,(1,.90,.76),HN_,1.8,1.8); ar("Hc",(0,4,5.3),(0,4.2,0),200,(.80,.94,1),HN_,3.0,6.0); ar("He",(-1.2,1.2,4.6),(.4,-2.6,1.6),190,(1,.86,.64),HN_,1.6,1.6); ar("Hu",(1.9,-.6,3.8),(0,4.4,1.0),26,(.62,.80,1),U_,2,2); ar("Hu2",(0,12.1,4),(0,5,.6),70,(1,.7,.4),U_,2,2)
    for o in S.objects:
        if o.type=="LIGHT" and o.name[:2] in("Ht","Hc","He"): o.visible_glossy=False
    # the men of the court: two rows, all look at him
    ROW=[]; sp_=[(PD,P1),(JH,DT),(KH,VA),(PU,DH),(TU,CH),(SM,AN)]
    for i in range(12):
        s=-1 if i%2 else 1; k=i//2; x,y=s*(1.34+.12*(k%2)),2.0+1.02*k; b,h=putman("rw%d"%i,man(i,"stand" if i%3 else "chin"),(x,y,0),PI/2 if s>0 else -PI/2,.97+.03*(i%3)); ROW.append((b,h,s,x,y))
        look=lambda tx,ty:((math.atan2(ty-y,tx-x)-PI/2)-(PI/2 if s>0 else -PI/2)+PI)%(2*PI)-PI
        a=max(-1.1,min(1.1,look(0,HY))); r0=random.Random(i)
        rk(h,[(PD,(.05,0,a*.4)),(PD+.45+.05*(i%4),(.05,0,a)),(P1,(.05,0,a)),(JH,(.02,0,a)),(KH,(0,0,a)),(KH+.5,(.06,0,a+(.5 if k%2 else -.5))),(VA,(.08,0,a+(.5 if k%2 else -.5))),(PU,(0,0,a)),(CH-.1,(0,0,a)),(CH,(.0,0,-a*.7+r0.uniform(-.3,.3))),(CH+.18,(.0,0,-a*.7)),(CH+.50+.03*(i%3),(.03,0,a)),(SM,(.03,0,a)),(HA,(.0,0,a)),(AN,(-.10,0,a))])
        visible(b,sp_+[(CH,SM),(BO,BO+.01)][:1]); visible(h,sp_+[(CH,SM)])
        x,y=s*(.98+.17*k),4.95+.55*k; fb,fh=putman("fd%d"%i,man(i,"fold"),(x,y,0),0,1.0); fb.rotation_euler=(0,0,math.atan2(HY+.9-y,-x)-PI/2); rk(fh,[(UD,(-.05,0,0)),(UD+.3+.06*i%4,(-.05,0,0)),(UD+1.1,(-.42,0,0)),(END,(-.46,0,0))]); [visible(o,U_) for o in(fb,fh)]
    # ---- Hanuman
    HN=hanu("HN",[(0,-.13,.98),(-.03,-.32,.84),(-.12,-.50,.74),(-.26,-.58,.84),(-.33,-.54,1.06),(-.30,-.48,1.26),(-.20,-.46,1.34),(-.13,-.46,1.26)]); r=HN["root"]; bpy.context.view_layer.update(); FT=min((HN[k].matrix_world@o.matrix_local@v.co).z for k in("legL","legR") for o in HN[k].children if o.type=="MESH" for v in o.data.vertices); print("feet were",round(FT,3),"above the floor"); r.location=(0,HY,-FT-.003); visible(r,HALL); HN["hR"]["proxy"].animation_data_clear(); HN["hL"]["proxy"].animation_data_clear(); HN["hR"]["proxy"].hide_render=HN["hL"]["proxy"].hide_render=True
    LD=(-.36,.10,.86); RD=(.36,.10,.86); MO=(.10,.24,1.66)
    ARMS=[(TE,(-.16,.36,1.28),(.30,.36,1.36)),(TE+.30,(-.12,.34,1.46),(.13,.27,1.58)),(TE+.62,(-.11,.27,1.62),(.11,.26,1.64)),(TE+.80,(-.24,.30,1.60),(.27,.30,1.62)),(AY-.06,(-.36,.30,1.42),(.40,.30,1.42)),
      (PD,(-.34,.12,.90),(.44,.26,1.36)),(PD+.9,(-.34,.12,.90),(.50,.26,1.52)),(P1-.06,(-.34,.12,.90),(.50,.26,1.52)),
      (JH,(-.34,.12,.92),(.26,.36,1.50)),(JH+.55,(-.34,.12,.92),(.30,.34,1.95)),(13.66,(-.34,.12,.92),(.30,.34,1.97)),(13.80,(-.34,.12,.92),(.34,.40,1.80)),(13.98,(-.34,.12,.92),(.42,-.02,2.00)),(14.20,(-.34,.12,.92),(.44,-.02,1.92)),(DT-.06,(-.34,.12,.92),(.42,.05,1.70)),
      (DT,(-.20,.40,1.28),(.24,.40,1.30)),(DT+.5,(-.10,.36,1.40),(.12,.36,1.42)),(KH,(-.16,.38,1.28),(.20,.40,1.30)),(KH+.8,(-.10,.36,1.44),(.12,.34,1.50)),(VA-.06,(-.22,.34,1.40),(.26,.34,1.40)),(PU,(-.12,.38,1.30),(.14,.38,1.30)),(DH-.06,(-.12,.38,1.34),(.14,.38,1.34)),
      (BO,LD,(.30,.34,1.80)),(JS-.06,LD,(.30,.34,1.80)),(TA,(-.30,.14,.94),(.34,.14,.94)),(TU,LD,RD),(CH-.06,LD,RD),(CH,LD,RD),(SM-.06,LD,RD),(SM,LD,RD),(HA-.06,(-.36,.12,.88),(.36,.12,.88))]
    arms(HN,ARMS)
    rk(HN["head"],[(TE,(-.05,0,.05)),(TE+.6,(.0,0,0)),(TE+.72,(-.12,0,0)),(AY-.06,(-.20,0,0)),(PD,(-.10,0,-.10)),(PD+.8,(-.05,0,-.35)),(P1-.06,(-.05,0,-.35)),(JH,(-.10,0,-.10)),(JH+.55,(.22,0,-.16)),(13.66,(.24,.0,-.18)),(13.95,(.0,0,.0)),(DT-.06,(-.18,0,0)),(DT,(-.2,0,0)),(KH,(-.2,0,0)),(VA-.06,(-.1,0,0)),(PU,(-.2,0,0)),(DH-.06,(-.2,0,0)),(BO,(.1,0,0)),(TA,(-.05,0,.2)),(TU,(-.10,0,0)),(TU+.9,(-.10,0,0)),(TU+1.3,(-.02,0,-.35)),(CH-.06,(-.02,0,-.35)),(CH,(-.02,0,-.35)),(CH+.7,(-.05,0,-.1)),(SM,(-.02,0,0)),(SM+.35,(-.02,0,0)),(SM+1.05,(-.42,0,0)),(HA-.06,(-.45,0,0)),(UD,(.05,0,0)),(UD+1.2,(.14,0,0)),(END,(.14,0,0))])
    grip(HN["hR"],[(TE,.75),(TE+.68,.75),(TE+.80,.35),(AY-.06,.2),(PD,.85),(JH,.62),(13.90,.62),(14.02,.12),(DT,.6),(BO,.6),(TA,.3),(CH,.25),(HA-.06,.2),(HA,.12),(HA+1.55,.12),(HA+1.90,.62),(AN,.62),(UD,.15)],.7); grip(HN["hL"],[(TE,.75),(TE+.68,.75),(TE+.80,.35),(AY-.06,.2),(PD,.25),(DT,.6),(TA,.3),(CH,.25),(HA-.06,.2),(HA,.12),(HA+1.55,.12),(HA+1.90,.62),(AN,.62),(UD,.15)],.7)
    # TE: the pearl breaks at his mouth, the halves and two more pearls fall
    tb_=3.70
    for i,(s,v) in enumerate(((-1,(-.75,-.75,1.0)),(1,(.80,-.70,1.1)))):
        o=half(.040,seed=3+i); fly(o,tb_,(s*.10,HY+.10,1.66),v,7.5,0,.03,(PI/2,0,s),spin_=(8,5*s,3)); visible(o,[(tb_,AY)])
    o=pearl(.040); o.parent=HN["hR"]["root"]; o.location=(.045,.085,.050); visible(o,[(TE,tb_)])
    snd("cloth",BO+.12,.45); snd("cloth",JS+.70,.35); snd("breath",SM+.45,.45,pitch=.7); snd("ice",tb_,1.3,pitch=1.15); snd("breath",TE+.35,.35,pitch=.7); snd("glass_light",4.28,.5,pitch=1.3)
    for i in range(7): o=pearl(.017); a=q.uniform(-1,1); fly(o,tb_+.02*i,(a*.12,HY+.05,1.60),(a*1.3,-.5-q.random()*.6,.5+q.random()),7.5,0,.017,(0,0,0)); visible(o,[(tb_+.02*i,AY)])
    # PD: the necklace hangs from his hand
    NL=empty("NL"); NL.scale=(1.7,)*3; NN=30
    for i in range(NN): a=2*PI*i/NN; o=pearl(.0150 if i!=NN//2 else .026); o.parent=NL; w=.095*math.sin(a)*(1-.25*math.cos(a)); o.location=(w,0,-.21*(1-math.cos(a))-.0)
    hp=lambda x:(x[0],HY+x[1],x[2]-.03)
    for t,x in((PD,(.44,.26,1.36)),(PD+.9,(.50,.26,1.52)),(P1,(.50,.26,1.52))): kf(NL,t,location=hp(x))
    for k in range(0,34,2): t=PD+k/24; kf(NL,t,rotation_euler=(0,.22*math.sin(5.2*(t-PD))*math.exp(-.7*(t-PD)),.35*math.sin(2.3*(t-PD))))
    visible(NL,[(PD,P1)]); ar("Nl",(1.7,3.0,2.3),(.5,HY+.3,1.3),40,(1,.95,.86),[(PD,P1)],.5,.5); snd("glass_light",PD+.10,.35,pitch=1.4); snd("crowd",PD+.05,.35,dur=1.25)
    # JH: half against the light, then over the shoulder
    HF=half(.048,seed=5); HF.rotation_mode="QUATERNION"; hh=lambda x:(x[0]-.035,HY+x[1]+.02,x[2]+.105)
    for t,x in((JH,(.26,.36,1.50)),(JH+.55,(.30,.34,1.95)),(13.66,(.30,.34,1.97)),(13.80,(.34,.40,1.80)),(13.96,(.42,.0,1.99))): kf(HF,t,location=hh(x),rotation_quaternion=Euler((1.25,-.3,0)).to_quaternion())
    fly(HF,13.96,hh((.42,.0,1.99)),(-.10,-2.35,1.5),7.5,0,.03,(PI,0,.5),spin_=(-9,2,3)); visible(HF,[(JH,DT)]); snd("cloth",13.80,.5,pitch=1.1); emis("nacre",[(0,0),(JH,0),(JH+.5,.55),(13.7,.55),(DT-.1,0),(BO,0),(BO+.6,.5),(JS-.1,0),(LA,0),(LA+.8,.0),(39.6,.8),(END,1.1)])
    # DT: floor behind his feet. second. third.
    FL_=[]; r1=random.Random(8)
    for i in range(16): a=r1.uniform(-.55,.62); b=r1.uniform(-1.25,-.30); o=half(r1.uniform(.030,.036),seed=1+i%4); o.location=(a,HY+b,.027); o.rotation_euler=(r1.choice((.5,-.7,PI-.3,PI/2)),r1.uniform(-.4,.4),r1.uniform(0,6)); FL_.append(o)
    for i in range(9): o=pearl(.017); o.location=(r1.uniform(-.6,.7),HY+r1.uniform(-1.3,-.3),.017); FL_.append(o)
    [visible(o,[(DT,VA),(PU,DH),(TA,AN),(UD,END+1)]) for o in FL_]
    for t0,x,s in((14.52,-.10,1),(15.03,.17,-1)):
        for k in(0,1): o=half(.040,seed=6+k); H=fly(o,t0-.32+.05*k,(x,HY-.10,1.05),(.10*s*(1 if k else -1),-.95-.25*k,.2),8.0,0,.033,((.45,.2,1) if k else (PI-.4,.2,2)),spin_=(7,4,2),n2=2); visible(o,[(DT,VA),(PU,DH),(TA,AN)]); [snd("china" if k else "glass_light",h,.85-.25*j,pitch=1.35-.1*k) for j,h in enumerate(H[:2]) if h<KH]
    # KH: three men whisper, seen from behind
    for i,(x,y,rz,kx,kd) in enumerate(((-.44,2.15,-.42,1,"side"),(.44,2.15,.42,3,"chin"),(1.02,2.6,.62,0,"stand"))):
        b,h=putman("wh%d"%i,man(kx,kd),(x,y,0),rz); s=1 if i==0 else -1
        for k in range(0,42,2): t=KH+k/24; u=ss((t-KH-.05-.15*i)/.5); kf(b,t,rotation_euler=(.03*u,.10*u*s,rz)); kf(h,t,rotation_euler=(.10*u+.05*u*math.sin(9*t+i),.10*s*u,(-.75 if i==0 else .80)*u+.05*math.sin(7*t+2*i)))
        [visible(o,[(KH,VA)]) for o in(b,h)]
    for x,y,k,rz in((-.80,2.30,2,-.32),(.86,2.55,4,.30)): b,h=putman("pw",man(k,"side"),(x,y,0),rz); [visible(o,[(PD,P1)]) for o in(b,h)]; rk(h,[(PD,(0,0,-rz*1.5)),(PD+.6,(.04,0,0)),(P1,(.04,0,0))])
    snd("crowd",KH+.05,.9,dur=1.45,pitch=1.15); snd("cloth",KH+.2,.35)
    # PU: one man steps forward
    QM=courtier("QM",9,False); walk(QM,PU-.55,PU+.80,(1.02,2.25),(.52,3.15),stop=True,step="step_stone",vol=.75,seen=(PU,DH)); visible(QM["root"],[(PU,DH)]); a0,a1=ik("R",(.20,.16,1.0)),ik("R",(.02,.52,1.18)); X_=near([(PU,a0),(PU+.35,a0),(PU+.95,a1),(DH,a1)]); limb(QM,"shR",[(t,a) for t,a,e in X_]); limb(QM,"elR",[(t,(e,0,0)) for t,a,e in X_]); a2=ik("L",(-.12,.20,1.05)); limb(QM,"shL",[(PU,a2[0])]); limb(QM,"elL",[(PU,(a2[1],0,0))]); rk(QM["head"],[(PU,(0,0,.1)),(PU+.9,(-.10,0,.25)),(DH,(-.16,0,.25))])
    # BO: a half pearl held up to the throne
    BH=bighand("BOH",True,1.0); e=BH["root"]; hkeys(e,[(BO,(.25,6.72,1.18),(-.12,.35,.93),(-.72,.55,-.30)),(BO+.75,(.185,6.80,1.445),(-.12,.35,.93),(-.80,.5,-.25)),(JS-.06,(.175,6.84,1.465),(-.14,.36,.92),(-.80,.5,-.25))]); grip(BH,[(BO,.62)],.55,(.85,1,1.05,1.1)); hvis(BH,[(BO,JS)])
    HG=half(.036,seed=7); HG.parent=e; HG.location=(.055,.128,.060); HG.rotation_euler=(-1.9,.2,0); HG.scale=(1.25,)*3; visible(HG,[(BO,JS)]); ar("Bo1",(-1.0,5.9,2.2),(.15,6.8,1.5),26,(1,.92,.80),[(BO,JS)],.6,.6); ar("Bo2",(1.1,7.7,2.1),(.15,6.8,1.5),30,(1,.78,.48),[(BO,JS)],.6,.6)
    # TA: the mocker
    TM=courtier("TM",0,True); e=TM["root"]; e.location=(1.02,3.35,0); visible(e,[(TA,TU)]); A_=[ik("R",(-.02,.24,1.18)),ik("R",(.10,.44,1.38)),ik("R",(.06,.50,1.36))]; X_=near([(TA,A_[0]),(TA+.35,A_[0]),(TA+.75,A_[1]),(TA+1.0,A_[2]),(TU,A_[1])]); limb(TM,"shR",[(t,a) for t,a,x in X_]); limb(TM,"elR",[(t,(x,0,0)) for t,a,x in X_]); a2=ik("L",(-.26,.10,.98)); limb(TM,"shL",[(TA,a2[0])]); limb(TM,"elL",[(TA,(a2[1],0,0))])
    for k in range(0,32,2): t=TA+k/24; kf(e,t,location=(1.02-.06*ss((t-TA)/.9),3.35+.08*ss((t-TA)/.9),0),rotation_euler=(-.05-.05*ss((t-TA)/.6)-.018*math.sin(11*t),0,.62)); kf(TM["head"],t,rotation_euler=(.06+.05*math.sin(11*t),.12*math.sin(3*t),.12))
    snd("crowd",TA+.05,.7,dur=2.9,pitch=1.05); snd("cloth",TA+.4,.35)
    # TU: his finger points at Hanuman
    m_("skP",(.17,.085,.045),.5); m_("slP",(.012,.095,.055),.8)
    PH=bighand("PNT",True,1.05,"skP",furry=False,bangle=False); e=PH["root"]; hkeys(e,[(TU,(.30,2.70,1.02),(-.25,.95,.18),(-.75,-.15,-.65)),(TU+.40,(.17,2.98,1.24),(-.12,.98,.10),(-.75,-.15,-.65)),(TU+.65,(.18,2.94,1.23),(-.12,.98,.06),(-.75,-.15,-.65)),(TU+.95,(.165,3.02,1.26),(-.12,.98,.12),(-.75,-.15,-.65)),(CH-.06,(.17,3.0,1.25),(-.12,.98,.10),(-.75,-.15,-.65))]); grip(PH,[(TU,.92)],.9,(.02,1,1,1)); sl=lathe("slv",[(.044,-.20),(.060,-.205),(.075,-.36),(.10,-.8),(.12,-1.5)],"slP",n=36,rot=(-PI/2,0,0)); sl.parent=e; sg=lathe("sg",[(.050,-.195),(.066,-.20),(.068,-.235),(.055,-.24)],"goldm",n=36,rot=(-PI/2,0,0)); sg.parent=e; hvis(PH,[(TU,CH)]); snd("cloth",TU+.12,.45); ar("Pn",(-.7,1.9,2.3),(.15,3.0,1.2),1.5,(1,.90,.78),[(TU,CH)],.6,.6)
    # CH: silence, one pearl rolls and stops
    RP=pearl(.040); 
    for k in range(0,34): t=CH+k/24; u=min(1,(t-CH)/1.0); w=1-(1-u)**2; kf(RP,t,location=(.52-.44*w,3.45-.95*w,.040))
    lin(RP); visible(RP,[(CH,SM)]); snd("coins",CH+.03,.30,pitch=1.5); snd("dice",CH+.30,.4,pitch=1.4); snd("dice",CH+.62,.3,pitch=1.3)
    # ---- HA: the chest. hands lie on it, then a seam of light opens
    for o in list(HN["head"].children): 
        visible(o,[(a,b) for a,b in HALL if a!=TA]+[(TA,HA)])
    XR=[(HA,(-.42,.20,.98),(.42,.20,.98)),(HA+.12,(-.42,.20,.98),(.42,.20,.98)),(HA+.75,(-.115,.235,1.235),(.115,.235,1.235)),(HA+1.62,(-.110,.235,1.235),(.110,.235,1.235)),(HA+1.95,(-.105,.225,1.24),(.105,.225,1.24)),(HA+2.75,(-.255,.250,1.25),(.255,.250,1.25)),(AN-.06,(-.275,.250,1.25),(.275,.250,1.25)),(UD,(-.42,.14,1.16),(.42,.14,1.16)),(UD+1.4,(-.52,.12,1.30),(.52,.12,1.30)),(END,(-.54,.12,1.32),(.54,.12,1.32))]
    arms(HN,XR,sw=1.4)
    from mathutils.bvhtree import BVHTree
    T_=HN["torso"]; bvh=BVHTree.FromPolygons([v.co.copy() for v in T_.data.vertices],[tuple(p.vertices) for p in T_.data.polygons]); fy=lambda x,z:(lambda h:h[0].y if h[0] else .12)(bvh.ray_cast(Vector((x,.6,z)),Vector((0,-1,0))))
    SEAM=[]
    def alpha(n,col,st):
        m=M[n]=bpy.data.materials.new(n); m.use_nodes=True; N,LL=nodes(m); N.clear(); out=N.new("ShaderNodeOutputMaterial"); mx=N.new("ShaderNodeMixShader"); tr=N.new("ShaderNodeBsdfTransparent"); em=N.new("ShaderNodeEmission"); em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=st; at=N.new("ShaderNodeAttribute"); at.attribute_name="al"; LL(at.outputs["Fac"],mx.inputs[0]); LL(tr.outputs[0],mx.inputs[1]); LL(em.outputs[0],mx.inputs[2]); LL(mx.outputs[0],out.inputs[0]); return m
    alpha("seamA",(1,.36,.05),2.2); alpha("seamB",(1,.60,.20),4.2)
    for nm,wd,off,mm,e0 in(("seam2",1.0,.028,"seamA",.10),("seam",.80,.034,"seamB",.42)):
        def rows(w,h=1.0): return [[(w*wd*.100*(abs(math.sin(PI*j/36))**.8)*(-1+2*i/16),0,1.235+.205*h*(-1+2*j/36)*(1 if wd==1 else .95)) for i in range(17)] for j in range(37)]
        pj=lambda R:[[(x,fy(x,z)+off+.012*(1-(abs(i-8)/8)**2),z) for i,(x,_,z) in enumerate(L)] for L in R]
        o=strip_mesh(nm,pj(rows(.02,.35)),mm,0); at=o.data.attributes.new("al","FLOAT","POINT"); at.data.foreach_set("value",[ss((1-abs(i-8)/8)/(1-e0))*min(1,ss(min(j,36-j)/5+.05)) for j in range(37) for i in range(17)]); o.parent=HN["root"]; o.shape_key_add(name="a"); K_=o.shape_key_add(name="b"); B_=pj(rows(1.0)); [setattr(d,"co",Vector(p)) for d,p in zip(K_.data,[p for L in B_ for p in L])]; kk=o.shape_key_add(name="c"); B_=pj(rows(.16,.9)); [setattr(d,"co",Vector(p)) for d,p in zip(kk.data,[p for L in B_ for p in L])]
        for t,v in((HA+1.60,0),(HA+1.95,1),(HA+2.05,1),(HA+2.75,0),(AN,0)): kk.value=v; kk.keyframe_insert("value",frame=1+t*FPS)
        for t,v in((HA+1.60,0),(HA+2.05,0),(HA+2.75,1),(AN,1.08)): K_.value=v; K_.slider_max=2; K_.keyframe_insert("value",frame=1+t*FPS)
        o.visible_shadow=False; SEAM.append(o); visible(o,[(HA+1.60,AN)])
    ar("Hf",(-1.0,6.1,2.3),(0,HY,1.2),46,(1,.88,.70),[(HA,AN)],.8,.8,[(HA,46),(HA+1.6,46),(HA+2.7,16),(AN,14)]); lamp_("Hg",(0,HY+.42,1.25),0,(1,.60,.22),[(HA,AN)],.05,[(HA,0),(HA+1.6,0),(HA+2.0,5),(HA+2.8,13),(AN,16)])
    snd("cloth",HA+.3,.4,pitch=.8); snd("thud_soft",HA+.75,.8,pitch=.8); snd("fire_near",HA+1.9,.9,dur=1.3,pitch=.8)
    # ---- UD, LA: the hall fills with light
    lamp_("U1",(0,HY+.75,1.45),0,(1,.66,.28),U_,.18,[(UD,170),(UD+.9,480),(LA,430),(END,430)]); lamp_("U2",(0,HY+2.2,2.2),0,(1,.72,.36),U_,.5,[(UD,30),(UD+1.0,260),(END,240)])
    raymat("ray",[(UD,.05),(UD+.9,.42),(END,.42)],2.2,(1,.52,.14)); RY=rays("ray","ray",22,2); RY.location=(0,HY+.55,1.35); keys(RY,"rotation_euler",[(UD,(0,0,0)),(END,(0,.35,0))],"LINEAR"); keys(RY,"scale",[(UD,(.35,1,.35)),(UD+1.0,(1,1,1)),(END,(1.08,1,1.08))]); visible(RY,U_)
    # last picture: pearls on the floor that take the light
    LP=[]
    for i,(x,y,s_,a,b) in enumerate(((.0,2.60,1.5,.95,.25),(-.20,2.86,1.15,.8,-.5),(.21,2.80,1.1,1.0,.9),(-.10,3.12,1.0,.7,.2),(.13,3.24,1.05,.9,-.4),(.36,3.10,.95,.8,1.2),(-.38,3.20,1.0,.8,-1.0))): o=half(.036,seed=1+i%5); o.scale=(s_,)*3; o.location=(x,y,.031*s_); o.rotation_euler=(a,0,b); LP.append(o)
    for i in range(12): o=pearl(.020); o.location=(q.uniform(-.55,.55),q.uniform(2.75,3.9),.020); LP.append(o)
    [visible(o,[(LA,END+1)]) for o in LP]; ar("Lp",(-.8,1.7,1.0),(0,2.7,0),7,(.70,.85,1),[(LA,END+1)],.6,.6)
    snd("cloth",UD+.45,.5); snd("fire_near",UD,.6,dur=1.7,pitch=.7)
# ================================================ K: the hook ================================================
if on("K"):
    X=30; SP=[(HK,TE)]; backdrop(X,SP); GR=.62; TS=.52
    hR=bighand("KR",True,1.0); hL=bighand("KL",False,1.0); hx=lambda t:.150+.012*ss(t/TS)+.004*math.sin(60*t)*ss(t/TS)*(t<TS)+(.075*ss((t-TS)/.13) if t>TS else 0)
    for h,s in((hR,1),(hL,-1)):
        L_=[]
        for k in range(0,73): t=k/24; z=.60+(.03*ss((t-TS)/.12) if t>TS else 0); L_.append((t,(X+s*(hx(t)+.012+.30*ss((t-TS-.10)/.75)*(t>TS)),0,z),(-s*(.34+.25*ss((t-TS)/.5)*(t>TS)),.42,.86),(-s*.25,.86,-.42)))
        hkeys(h["root"],L_); grip(h,[(0,.80),(TS,.86),(TS+.16,.80),(1.3,.6),(2.2,.35)],1.15); hvis(h,SP)
    gp=lambda s,t:Vector((X+s*hx(t),.055,.60+.052))
    NU,NLW=9,17; R=[.0155]*NU+[.0145+.0085*math.sin(PI*(i+.5)/NLW) for i in range(NLW)]; R[NU+NLW//2]=.040; OB=[pearl(r) for r in R]
    def path(i,t):
        a,b=gp(-1,t),gp(1,t); w=abs(b.x-a.x)
        if i<NU: u=.13+.74*i/(NU-1); return a.lerp(b,u)+Vector((0,-.006,-4*u*(1-u)*(.045-.030*ss(t/TS))+.0015*math.sin(80*t+i)*ss(t/TS)))
        k=i-NU; th=PI*(.12+.76*k/(NLW-1)); d=.215-.012*ss(t/TS); return Vector(((a.x+b.x)/2-math.cos(th)*w/2*.93,-.012,a.z-.012-d*math.sin(th)**.95-.012*(k==NLW//2)))
    V0=[]; r1=random.Random(12)
    for i in range(len(R)):
        if i<NU: u=(i+.5)/NU*2-1; V0.append((u*1.25+r1.uniform(-.15,.15),r1.uniform(-.55,.35),r1.uniform(.5,1.35)))
        else: u=(i-NU+.5)/NLW*2-1; V0.append((u*.95+r1.uniform(-.25,.25),r1.uniform(-.35,.45),r1.uniform(-.15,.85)*(1 if i-NU!=NLW//2 else 0)))
    big=NU+NLW//2; V0[big]=(.0,-.10,.15); rel=[TS+.004*abs(i-NU//2)*1.5 if i<NU else TS+.02+.004*abs(i-big) for i in range(len(R))]; P0=[path(i,rel[i]) for i in range(len(R))]
    HT=psim(OB,R,P0,V0,rel,TE+.05,0,7.0,.58,.9,(X-.62,X+.62,-.36,1.5),path=path,seed=5,fixed=[((X-.072,-.085,.04),.052,1.25),((X+.072,-.085,.04),.052,1.25)]); [visible(o,SP) for o in OB]
    tbig=next(t for t,i,v in HT if i==big); print("big pearl lands",tbig); [visible(OB[big],[(0,tbig)])]; pb=Vector(path(big,rel[big])); bx,by=X+.0,-.075
    for s in(-1,1): o=half(.040,seed=3+s,m="pearl"); o.rotation_mode="QUATERNION"; L_=[(tbig,.0,.040,0),(tbig+.10,.022,.062,.25),(tbig+.24,.052,.040,.75),(tbig+.38,.060,.047,1.05),(tbig+.52,.066,.040,.92),(tbig+.75,.068,.040,1.0),(TE,.070,.040,.97)]; [kf(o,t,location=(bx+s*x,by-.02*min(1,a),z),rotation_quaternion=(Euler((.62*min(1,a),0,s*-.25*min(1,a))).to_quaternion()@Euler((0,-s*(PI/2)*(1-.72*min(1.1,a)),0)).to_quaternion())) for t,x,z,a in L_]; visible(o,[(tbig,TE)])
    # the string
    for s in(-1,1):
        def st(t):
            a=gp(s,t); u=ss((t-TS)/.35); return [tuple(a+Vector((-s*(.15*(1-u)*k/8+.05*u*math.sin(k*.5+t*6)),-.006-.03*u*k/8,-(.015*(1-u)*(k/8)+.20*u*(k/8))))) for k in range(9)]
        cu=curve("str",st(0),.0030,"string"); sp0=cu.data.splines[0]
        for k in range(0,73):
            for p,qq in zip(sp0.points,st(k/24)): p.co=(*qq,1); p.keyframe_insert("co",frame=1+k)
        visible(cu,SP)
    snd("leather",.12,.6,pitch=1.3); snd("belt",TS,1.2,pitch=1.4); snd("ice",tbig,1.3,pitch=1.1); hitsound([h for h in HT if abs(h[0]-tbig)>.06],seen=(HK,TE),vol=.75)
    ar("Kk",(X-.7,-1.0,1.5),(X,0,.45),15,(1,.93,.84),SP,.5,.5); ar("Kr",(X+.8,.7,1.3),(X,0,.45),14,(1,.74,.44),SP,.4,.8)
# ================================================ M: close pictures ================================================
if on("M"):
    # P1: two hands break one pearl open
    X=45; SP=[(P1,JH)]; backdrop(X,SP,3.0); T1=11.62
    for s in(1,-1):
        h=bighand("PB%d"%s,s>0,1.0); d=lambda t:.052+.050*ss((t-T1)/.22)
        hkeys(h["root"],[(P1,(X+s*(.118),.012,.565),(-s*.72,.28,.62),(-s*.60,.62,-.50)),(T1,(X+s*.115,.012,.585),(-s*.72,.28,.62),(-s*.60,.62,-.50)),(T1+.20,(X+s*.180,.012,.595),(-s*.68,.28,.66),(-s*.60,.62,-.50)),(JH-.06,(X+s*.188,.0,.588),(-s*.66,.26,.66),(-s*.60,.62,-.50))]); grip(h,[(P1,.50),(T1,.55),(T1+.2,.50)],.75,(.8,1,1.1,1.2)); hvis(h,SP)
        o=half(.052,seed=2+s); o.rotation_mode="QUATERNION"; Q0=Euler((0,-s*PI/2,0)).to_quaternion(); Q1=Euler((.95,0,s*-.30)).to_quaternion()@Euler((0,-s*.42,0)).to_quaternion()
        for t,x,z,u in((P1,.0,.605,0),(T1-.05,.0,.625,0),(T1+.20,.066,.632,.85),(T1+.32,.070,.628,1),(JH-.06,.074,.626,1)): kf(o,t,location=(X+s*x,-.022-.02*u,z),rotation_quaternion=Q0.slerp(Q1,u))
        visible(o,SP)
    CR=[]
    for i in range(16): o=half(.0045,seed=i%5,m="pearl"); CR.append(o); a=q.uniform(0,6.3); fly(o,T1+q.uniform(0,.05),(X,-.03,.63),(.55*math.cos(a),-.25*q.random(),.55*math.sin(a)+.4),7,0,.004,(0,0,a)); visible(o,[(T1,JH)])
    snd("ice",T1,1.4,pitch=1.0); snd("china",T1+.03,.6,pitch=1.4); ar("M1",(X-.7,-.9,1.5),(X,0,.6),12,(1,.93,.84),SP,.5,.5); ar("M1r",(X+.7,.7,1.2),(X,0,.6),14,(1,.74,.44),SP,.4,.8)
    # VA: the half rolls to a shoe and is pushed away
    X=90; SP=[(VA,PU)]; backdrop(X,SP,2.4); fabric_("velv",(.36,.015,.06))
    def shoe(s): 
        P=[tb([(0,-.10,.050),(0,-.02,.052),(0,.07,.046),(0,.145,.038)],[.044,.046,.050,.034],None,6,20),tb([(0,.14,.036),(0,.185,.045),(0,.205,.080),(0,.190,.105),(0,.172,.100)],[.030,.017,.011,.009,.006],None,6,14)]; b=sculpt("shoe",P,"velv",.0045,3); e=empty("SHO"); L=[b,box("so",(0,.03,.007),(.088,.27,.014),"goldm",.006,3),lathe("co",[(.040,.0),(.048,.006),(.048,.016),(.040,.022)],"goldm",(0,-.065,.088),n=36,sy=1.35)]+[ball("jw",(.052*math.sin(a),.055+.055*math.cos(a),.092-.020*abs(math.sin(a))*1.5-.012*(1-math.cos(a))*0),.006,"tG" if i%2 else "goldm",seg=10) for i,a in enumerate([k*PI/6 for k in range(-3,4)])]+[ball("jb",(0,.075,.097),.012,"dred",(1,1.2,.6),14)]
        L+=[lathe("lg",[(.030,.0),(.036,.05),(.050,.16),(.062,.30),(.085,.36),(.11,.60),(.13,1.1)],"cWh",(0,-.068,.075),n=36),lathe("rb",[(.110,.27),(.150,.275),(.170,.50),(.20,1.0)],"cPu",(0,-.068,.075),n=44),lathe("rg",[(.112,.262),(.156,.266),(.160,.300),(.115,.300)],"goldm",(0,-.068,.075),n=44)]; parent(L,e); return e
    S1,S2=shoe(1),shoe(-1); SR=PI/2+.42; S2.location=(X+.30,.27,0); rk(S2,[(VA,(0,0,SR-.12))]); TK=18.72
    for t,x,y,z,a in((VA,.185,.10,0,0),(TK-.55,.185,.10,0,0),(TK-.25,.255,.13,.035,.12),(TK,.155,.085,.004,-.06),(TK+.12,.125,.072,.004,-.05),(PU,.18,.10,0,0)): kf(S1,t,location=(X+x,y,z),rotation_euler=(a,0,SR))
    [visible(o,SP) for o in(S1,S2)]; HR=half(.040,seed=4); HR.rotation_mode="QUATERNION"
    for k in range(0,53):
        t=VA+k/24; u=min(1,(t-VA)/.80); w=1-(1-u)**2; x=-.44+.365*w; y=-.27+.25*w; a=9.5*w
        if t>TK: u2=min(1,(t-TK)/.6); w2=1-(1-u2)**2; x=-.075-.115*w2; y=-.02-.10*w2; a=9.5-5.5*w2
        lie=ss((t-VA-.55)/.35) if t<TK else 1-ss((t-TK)/.10)*.0; kf(HR,t,location=(X+x,y,.040-.002*lie),rotation_quaternion=Euler((0,0,.70)).to_quaternion()@Euler((0,a*(1-lie)*1.0+(t>TK)*-2.0*math.sin(PI*min(1,(t-TK)/.6))*.5,0)).to_quaternion()@Euler((.85*lie+(1-lie)*PI/2,0,0)).to_quaternion())
    lin(HR); visible(HR,SP); snd("coins",VA+.03,.35,pitch=1.5); snd("dice",VA+.60,.7,pitch=1.3); snd("leather",TK,.8,pitch=1.1); snd("dice",TK+.10,.7,pitch=1.4); snd("dice",TK+.38,.4,pitch=1.3)
    ar("M2",(X-.8,-.9,1.1),(X,0,.1),9,(1,.92,.82),SP,.5,.5)
    # DH: a man's hand lifts one half and turns it: empty
    X=105; SP=[(DH,BO)]; backdrop(X,SP,2.6); r1=random.Random(3)
    PL_=[]
    while len(PL_)<18:
        a=r1.uniform(0,6.3); d=.05+.26*r1.random()**.8; pt=(d*math.cos(a)*.9,d*math.sin(a))
        if all(math.dist(pt,z)>.072 for z in PL_): PL_.append(pt)
    for i,(dx,dy) in enumerate(PL_): a=r1.uniform(0,6.3); o=half(r1.uniform(.030,.038),seed=1+i%5); o.location=(X+dx,.05+dy,.029); o.rotation_euler=(r1.uniform(-.9,.9) if i%3 else PI+r1.uniform(-.4,.4),r1.uniform(-.5,.5),a); visible(o,SP)
    for i in range(12): o=pearl(.015); o.location=(X+r1.uniform(-.33,.33),r1.uniform(-.2,.4),.015); visible(o,SP)
    h=bighand("DHH",True,.95,"skC0",furry=False,bangle=False); e=h["root"]; sl=lathe("slv",[(.044,-.17),(.060,-.175),(.075,-.36),(.10,-.8),(.12,-1.5)],"cPu",n=36,rot=(-PI/2,0,0)); sl.parent=e; sg=lathe("sg",[(.050,-.165),(.066,-.17),(.068,-.205),(.055,-.21)],"goldm",n=36,rot=(-PI/2,0,0)); sg.parent=e
    F0,Pm0=(-.62,.30,-.45),(-.40,.05,-.90); F1,Pm1=(-.90,.30,.16),(.05,-.42,.90)
    hkeys(e,[(DH,(X+.135,-.055,.200),F0,Pm0),(DH+.18,(X+.110,-.035,.165),F0,Pm0),(DH+.55,(X+.10,-.05,.27),(-.85,.3,-.05),(-.10,-.97,-.10)),(DH+.95,(X+.075,-.05,.275),F1,Pm1),(BO-.06,(X+.070,-.05,.285),F1,Pm1)]); grip(h,[(DH,.30),(DH+.18,.46),(DH+.9,.40),(BO,.36)],.55); hvis(h,SP)
    o=half(.036,seed=6); o.parent=e; o.location=(.0,.052,.056); o.rotation_euler=(-.12,.10,0); o.scale=(1.1,)*3; visible(o,SP); snd("glass_light",DH+.18,.6,pitch=1.2); snd("dice",DH+.30,.4,pitch=1.4); snd("cloth",DH+.55,.3); ar("M3",(X-.7,-.9,1.2),(X,0,.2),10,(1,.92,.82),SP,.5,.5)
    # JS: the open palm turns, all pearls fall
    X=120; SP=[(JS,TA)]; backdrop(X,SP,2.8); h=bighand("JSH",True,1.25); e=h["root"]; TT=24.62
    KH_=[(JS,(X+.06,.0,.62),(-.95,.15,.10),(-.05,-.35,.94)),(TT-.15,(X+.055,.0,.635),(-.95,.15,.10),(-.05,-.35,.94)),(TT+.45,(X+.075,.0,.66),(-.93,.10,-.30),(-.30,-.94,-.05)),(TA-.06,(X+.085,.0,.665),(-.90,.10,-.38),(-.30,-.92,-.20))]; hkeys(e,KH_); grip(h,[(JS,.30),(TT-.1,.30),(TT+.4,.10)],.5); hvis(h,SP)
    PP=[]; r1=random.Random(5)
    while len(PP)<21:
        pt=(r1.uniform(-.044,.044),r1.uniform(-.030,.105),r1.choice((.036,.038,.040,.062))); lim=(pt[2]-.04)*.75
        if abs(pt[0])<.044-lim and -.03+lim<pt[1]<.105-lim and all(math.dist(pt,z)>.0325 for z in PP): PP.append(pt)
        else: fails=globals().get("fails",0)+1
        if globals().get("fails",0)>4000: PP.append((r1.uniform(-.02,.02),r1.uniform(0,.07),.10)); fails=0
    OB=[pearl(.0165) for _ in PP[:21]]; bpy.context.view_layer.update()
    def wp(i,t): S.frame_set(int(t*FPS)+1,subframe=(t*FPS)%1); return e.matrix_world@Vector(PP[i])
    tab={}; 
    for k in range(int(JS*FPS)-1,int(TA*FPS)+2):
        S.frame_set(k+1); mw=e.matrix_world.copy(); 
        for i in range(len(OB)): tab[i,k]=mw@Vector(PP[i])
    def path2(i,t): a=t*FPS; k=int(math.floor(a+1e-6)); u=a-k; return tab[i,k].lerp(tab[i,min(k+1,int(TA*FPS)+1)],max(0,u))
    rel=[TT+.10+.011*(20-i)+r1.uniform(0,.05) for i in range(len(OB))]; P0=[path2(i,rel[i]) for i in range(len(OB))]; HT=psim(OB,[.0165]*len(OB),P0,[(r1.uniform(-.12,.12),-.22+r1.uniform(-.12,.05),r1.uniform(-.15,.05)) for _ in OB],[JS-1/24]+rel[1:] if False else rel,TA+.05,0,6.5,.55,.9,(X-.5,X+.5,-.34,1.2),path=path2,seed=7)
    for i,o in enumerate(OB):
        for k in range(int(JS*FPS),int(min(rel)*FPS)+1): o.location=tab[i,k]; o.keyframe_insert("location",frame=k+1)
        lin(o,"location"); visible(o,SP)
    hitsound(HT,seen=(JS,TA),vol=.7); ar("M4",(X-.7,-1.0,1.5),(X,0,.5),14,(1,.93,.84),SP,.5,.5)
# ================================================ C: the coronation, from behind the throne ================================================
if on("C"):
    X=60; SP=[(AY,ST)]; C_=[floor_(X,-1,9,4,.8)]+[box("cw",(X+s*3.6,4,3),(.2,14,6.2),"gw",.02) for s in(-1,1)]+arch(X,7.6,1.5,2.2,1.6,6,7.5,"gw",.4)
    for y in(2.2,4.8): C_+=column_(X-2.0,y,5.2,.20,"iv")+column_(X+2.0,y,5.2,.20,"iv")
    d=box("sk",(X,9.0,3),(12,.1,9),"day",0); d.visible_shadow=False; C_.append(d)
    for i in range(14): s=-1 if i%2 else 1; b,h=putman("cm%d"%i,man(i%12,"fold"),(X+s*(.62+.46*(i//2%3)),3.4+.62*(i//2),-.55),PI+s*.15); C_+=[b,h]; rk(h,[(AY,(0,0,0)),(AY+.7,(.0,0,0)),(AY+1.5,(-.25,0,0))])
    C_+=[box("da",(X,.3,-.30),(3.4,2.4,.6),"iv2",.03)]
    # carved back of the throne
    fabric_("tvel",(.15,.008,.030))
    P_=[(.86*u,.86+.24*(1-abs(u)**2.2)+.05*abs(math.cos(PI*3*u))) for u in[-1+i/40 for i in range(81)]]; C_+=[plate("bk",[[(-.86,.0)]+P_+[(.86,.0)]],.09,"tvel",(X,-.30,0),.015,rot=(PI/2,0,0)),curve("br",[(X-.86,-.35,0)]+[(X+a,-.35,b) for a,b in P_]+[(X+.86,-.35,0)],.034,"goldm")]+[ball("bb",(X+a,-.36,b-.075),.016,"pearl",seg=12) for a,b in P_[2:-2:4]]+[ball("bl",(X+s*.86,-.34,.99),.062,"goldm",(1,1,1.3)) for s in(-1,1)]
    for k,s_ in((-1,1),(0,1.15),(1,1)):   # three golden lotus flowers
        for j in range(12): a_=2*PI*j/12; C_.append(ball("ro",(X+.52*k+.10*s_*math.cos(a_),-.355,.62+.10*s_*math.sin(a_)),.048*s_,"goldm",(.95,.22,.42),14)); C_[-1].rotation_euler=(0,-a_,0)
        C_.append(ball("ro",(X+.52*k,-.365,.62),.040*s_,"goldm",(1,.5,1),16)); C_.append(ball("ro",(X+.52*k,-.385,.62),.020,"pearl",(1,1,1),12))
    C_.append(curve("rl",[(X-.80,-.36,.86+0*a_),(X+.80,-.36,.86)],.010,"goldm"))
    RK=muscles("RK","skinB",.95,"goldm",("flat","flat")); e=RK["root"]; e.location=(X-.36,.02,-.32); sc=empty("rh"); parent([ball("hr",(0,-.022,.085),.121,"jata",(1.02,1.02,1.08))]+[rope("lk",[(x,-.10,.06),(x*1.25,-.150,-.06),(x*1.35,-.145,-.18),(x*1.15,-.150,-.29-.2*abs(x))],.023,.010,"jata") for x in(-.082,-.055,-.028,0,.028,.055,.082)]+[ball("er",(s*.106,.0,.060),.022,"skinB",(.5,1,1.3),12) for s in(-1,1)]+[lathe("ek",[(.010,-.03),(.024,-.016),(.012,0)],"goldm",(s*.114,0,.030),n=16) for s in(-1,1)],RK["head"]); RK["head"].location=(0,0,1.655)
    parent([strip_mesh("shw",[[((-.31+.62*i/20)*(1+.10*w),-.175+.10*abs(i/10-1)**2.2-.018*math.sin(i*1.25+w*3)*(.3+w),1.47-.80*w-.10*math.sin(PI*i/20)*(1-w)) for i in range(21)] for w in[j/14 for j in range(15)]],"pita",.007),lathe("nk",[(.088,1.49),(.126,1.478),(.138,1.455),(.110,1.44)],"goldm",sy=.86,n=44)],e); arms(RK,[(0,(-.24,.36,1.0),(.24,.36,1.0))],b=.95); rk(RK["head"],[(AY,(-.10,0,0)),(AY+1.1,(-.14,0,0)),(AY+1.5,(-.04,0,0)),(AY+2.0,(-.02,0,-.12)),(ST,(-.02,0,-.12))]); C_.append(e)
    SI=lady("SI","sariR","goldp","blouseG"); e=SI["root"]; e.location=(X+.40,.02,-.18); C_.append(e); rk(SI["head"],[(AY,(0,0,.1)),(AY+.7,(.02,0,.38)),(ST,(.02,0,.42))]); a=ik("L",(-.12,.30,1.0)); b=ik("R",(.12,.30,1.0)); [limb(SI,k,[(0,v)]) for k,v in(("shL",a[0]),("elL",(a[1],0,0)),("shR",b[0]),("elR",(b[1],0,0)))]
    # her pearls: the necklace of the story
    for i in range(30):
        a=2*PI*i/30; bk=max(0,-math.sin(a)); o=pearl(.0165); o.parent=SI["root"]; kf(o,AY,location=(.112*math.cos(a)*(1+.10*bk),-.008+.100*math.sin(a)*(1+.22*bk),1.462-.055*bk-.05*max(0,math.sin(a)))); C_.append(o)
    CW=empty("CW"); parent([lathe("cr",[(.114,0),(.133,.005),(.138,.025),(.131,.050),(.133,.080),(.139,.120),(.136,.160),(.118,.205),(.088,.240),(.094,.252),(.074,.275),(.046,.300),(.050,.312),(.026,.338),(.032,.354),(.010,.385),(.003,.400)],"goldm",sy=1.03,n=56)]+[ball("gm",(.139*math.cos(a),.143*math.sin(a),.025),.012,"dred" if i%2 else "tG",seg=10) for i,a in enumerate([k*PI/10 for k in range(20)])]+[ball("gp",(.140*math.cos(a),.144*math.sin(a),.105),.009,"pearl",seg=10) for a in[k*PI/12 for k in range(24)]]+[plate("lf",[[(-.030,0),(-.036,.040),(0,.115),(.036,.040),(.030,0)]],.009,"goldm",(.136*math.cos(a),.140*math.sin(a),.05),.002,rot=(PI/2-.06,0,a+PI/2)) for a in[k*PI/5+.1 for k in range(10)]],CW)
    TC=AY+1.15; keys(CW,"location",[(AY,(X-.36,.02,1.86)),(TC,(X-.36,.0,1.425)),(ST,(X-.36,.0,1.425))]); rk(CW,[(AY,(.0,0,-.3)),(TC,(-.06,0,0)),(AY+1.5,(-.02,0,0)),(ST,(.0,0,-.1))]); C_.append(CW); snd("metal_light",TC,.6,pitch=.8); snd("cloth",AY+.3,.3);
    for s in(-1,1):
        h=bighand("CH%d"%s,s>0,1.05,"skinN",furry=False,bangle=False); e=h["root"]; hkeys(e,[(AY,(X-.36+s*.205,-.02,1.87),(-s*.42,-.28,-.35),(-s*.9,.2,.10)),(TC,(X-.36+s*.205,-.04,1.45),(-s*.42,-.28,-.35),(-s*.9,.2,.10)),(TC+.18,(X-.36+s*.215,-.04,1.46),(-s*.42,-.28,-.35),(-s*.9,.2,.10)),(TC+.75,(X-.36+s*.50,-.02,2.00),(-s*.25,-.28,-.55),(-s*.9,.2,.10)),(ST,(X-.36+s*.60,.0,2.3),(-s*.25,-.28,-.55),(-s*.9,.2,.10))]); grip(h,[(AY,.22),(TC,.22),(TC+.2,.08)],.6); sl=lathe("slv",[(.044,-.20),(.056,-.205),(.066,-.36),(.080,-.8),(.090,-1.5)],"saffron",n=36,rot=(-PI/2,0,0)); sl.parent=e; C_.append(e)
    PT=[]
    for i in range(46):
        o=ball("pt",(0,0,0),.017,("marig","petal","dred")[i%3],(1.3,.9,.25),8); x,y=X+q.uniform(-1.1,1.1),q.uniform(-.55,1.6); z0=q.uniform(1.6,3.6)
        for k in range(0,58,6): t=AY+k/24; kf(o,t,location=(x+.05*math.sin(3*t+i),y,z0-.85*(t-AY)),rotation_euler=(3*t+i,2*t,i))
        lin(o); C_.append(o)
    [visible(o,SP) for o in C_]; ar("C1",(X+.2,6.6,4.0),(X,0,1.2),300,(1,.80,.50),SP,2,2); ar("C2",(X-1.6,-2.4,3.0),(X,0,1.1),85,(1,.88,.72),SP,1.2,1.2); ar("C3",(X+1.8,-1.6,2.2),(X+.3,0,1.2),34,(.80,.92,1),SP,.8,1.2); ar("C4",(X,3.0,4.6),(X,4.5,.8),90,(1,.86,.66),SP,2.4,2.4)
# ================================================ G: the gift ================================================
if on("G"):
    X=75; SP=[(ST,PD)]; backdrop(X,SP,3.0)
    for s in(-1,1):
        h=bighand("GB%d"%s,s>0,1.08); hkeys(h["root"],[(ST,(X+s*.060,-.055,.33),(-s*.10,.93,.18),(-s*.34,-.12,.93)),(ST+1.7,(X+s*.056,-.045,.365),(-s*.10,.93,.18),(-s*.34,-.12,.93)),(ST+2.1,(X+s*.056,-.045,.350),(-s*.10,.93,.18),(-s*.34,-.12,.93)),(PD-.06,(X+s*.056,-.045,.375),(-s*.10,.93,.22),(-s*.34,-.12,.93))]); grip(h,[(ST,.16),(ST+1.6,.16),(PD,.30)],.3); hvis(h,SP)
        g=bighand("GS%d"%s,s<0,.88,"skinF",furry=False,bangle=False); e=g["root"]; zz=lambda a:a
        hkeys(e,[(ST,(X+s*.128,.075,.90),(-s*.12,-.34,-.93),(-s*.75,.62,-.15)),(ST+1.35,(X+s*.105,.075,.60),(-s*.12,-.34,-.93),(-s*.75,.62,-.15)),(ST+1.75,(X+s*.090,.075,.555),(-s*.12,-.34,-.93),(-s*.75,.62,-.15)),(ST+2.0,(X+s*.105,.09,.585),(-s*.05,-.34,-.93),(-s*.75,.62,-.15)),(PD,(X+s*.17,.16,.78),(-s*.05,-.34,-.93),(-s*.75,.62,-.15))]); grip(g,[(ST,.72),(ST+1.72,.72),(ST+1.95,.22),(PD,.20)],.8)
        parent([lathe("bg",[(.036,-.004),(.0415,0),(.036,.004)],("goldm","dred","tG")[i%3],(0,-.105-.0125*i,0),n=32,rot=(PI/2,0,0)) for i in range(8)]+[lathe("slv",[(.048,-.30),(.060,-.305),(.075,-.45),(.09,-.8),(.10,-1.4)],"blouseG",n=32,rot=(-PI/2,0,0)),lathe("sg",[(.050,-.292),(.064,-.297),(.064,-.325),(.052,-.33)],"goldm",n=32,rot=(-PI/2,0,0))],e); hvis(g,SP)
    N_=34; PR_=[pearl(.0150+.0050*math.sin(PI*i/N_)**3 if i!=N_//2 else .030) for i in range(N_)]
    tk=lambda t:(ST,.90,.128) if False else None
    def hz(t): a=ss((t-ST)/1.35); b=ss((t-ST-1.35)/.40); return .90-.30*a-.045*b,.128-.023*a-.015*b
    for i,o in enumerate(PR_):
        u=i/N_; an=2*PI*u; sidex=math.sin(an); dn=(1-math.cos(an))/2   # loop, both ends in her fingers at the top
        k=abs(i-N_//2); a2=k*.62*(1 if i>N_//2 else -1)+.3; rr=.013+.0042*k; pl=Vector((X+rr*1.15*math.cos(a2)+(.0 if k else 0),.035+rr*1.05*math.sin(a2)*1.15,.405+.018*(k%3==0)+.0016*k))
        for f in range(int(ST*FPS),int(PD*FPS)+1):
            t=f/FPS; z,x=hz(t); L_=.30; top=z-.078; v_=abs(2*u-1); sx=1 if u<.5 else -1; w_=1-v_   # w_ 0 at the fingers .. 1 at the lowest pearl
            p=Vector((X+sx*x*.80*math.cos(w_*PI/2),.018+.006*math.sin(5*t+i*.4)*w_,top-L_*math.sin(w_*PI/2))); bed=pl.z+.0*(t>0)
            m=ss((bed+.045-p.z)/.060); p=p.lerp(Vector((pl.x,pl.y,max(pl.z,p.z))),m)
            if t>ST+1.70: p=p.lerp(pl,ss((t-ST-1.70)/.28))
            if t>ST+2.1: p.z+=.025*ss((t-ST-2.1)/(PD-.06-ST-2.1))
            o.location=p; o.keyframe_insert("location",frame=1+f)
        lin(o); visible(o,SP)
    snd("bracelet" if False else "metal_ring",ST+.25,.35,pitch=1.5); [snd("glass_light",ST+t,v,pitch=p) for t,v,p in((1.02,.45,1.4),(1.28,.5,1.3),(1.52,.55,1.45),(1.80,.75,1.25),(1.93,.5,1.4))]
    ar("G1",(X-.7,-1.0,1.4),(X,0,.45),13,(1,.93,.84),SP,.5,.5); ar("G2",(X+.7,.8,1.3),(X,0,.45),12,(1,.76,.46),SP,.4,.8)
# ================================================ N: in the light ================================================
if on("N"):
    X=140; SP=[(AN,UD)]; N_=[]
    m=M["gold_in"]=mat("gold_in",(0,0,0),1); N,LL=nodes(m); tc=N.new("ShaderNodeTexCoord"); mp=N.new("ShaderNodeMapping"); LL(tc.outputs["Object"],mp.inputs[0]); mp.inputs["Scale"].default_value=(.42,0,.30); gr=N.new("ShaderNodeTexGradient"); gr.gradient_type="SPHERICAL"; LL(mp.outputs[0],gr.inputs[0]); rp=N.new("ShaderNodeValToRGB"); E_=rp.color_ramp.elements; E_[0].color=(.20,.035,.004,1); E_[1].color=(1,.80,.42,1); k=E_.new(.45); k.color=(.85,.27,.035,1); k=E_.new(.75); k.color=(1,.55,.13,1); LL(gr.outputs[0],rp.inputs[0]); B=next(n for n in N if n.type=="BSDF_PRINCIPLED"); LL(rp.outputs[0],B.inputs["Emission Color"]); B.inputs["Emission Strength"].default_value=1.25
    o=box("gb",(0,0,0),(9,.02,9),"gold_in",0); o.location=(X,3.2,1.15); o.visible_shadow=False; N_.append(o)
    rimglow("glR",(.34,.070,.006),(1,.80,.42),1.5); rimglow("glS",(.42,.075,.012),(1,.80,.46),1.5); rimglow("glL",(.50,.13,.012),(1,.78,.36),1.4)
    def paintall(e,m):
        for o in kids(e):
            if o.type in("MESH","CURVE","META","FONT") and o.data.materials: o.data=o.data.copy(); [o.data.materials.__setitem__(i,M[m]) for i in range(len(o.data.materials))]
    RM=ram2("RMN"); e=RM["root"]
    for o in list(RM["head"].children): bpy.data.objects.remove(o)
    for o in list(e.children):
        if o.name.startswith(("RMNq","sp")): [bpy.data.objects.remove(k) for k in reversed(kids(o))]
    parent([sculpt("hdx",[el((0,.0,.055),.106,(.92,1.0,1.16)),el((0,.0,-.03),.075)],"glR",.007,4),lathe("crx",[(.112,.110),(.133,.115),(.138,.135),(.131,.160),(.133,.19),(.139,.23),(.136,.27),(.118,.315),(.088,.350),(.094,.362),(.074,.385),(.046,.410),(.050,.422),(.026,.448),(.032,.464),(.010,.495),(.003,.51)],"glR",n=48)]+[plate("lf",[[(-.030,0),(-.036,.040),(0,.115),(.036,.040),(.030,0)]],.009,"glR",(.136*math.cos(a),.140*math.sin(a),.155),.002,rot=(PI/2-.06,0,a+PI/2)) for a in[k*PI/5+.1 for k in range(10)]]+[rope("lk",[(x_*.10,-.04,.04),(x_*.135,-.05,-.08),(x_*.15,-.03,-.20)],.030,.012,"glR") for x_ in(-1,1)],RM["head"])
    RM["head"].location=(0,.0,1.590); RM["head"].scale=(1.04,)*3
    parent([strip_mesh("shr",[[(-.20+.40*w+.075*(u-.5)*1.4,.150+.030*math.sin(w*PI)+.010*math.sin(u*9),1.43-.44*w+.11*(u-.5)) for u in[k/8 for k in range(9)]] for w in[k/12 for k in range(13)]],"saffron",.008)]+[ball("gl",(.17*math.sin(a),.165-.03*abs(math.sin(a)),1.44-.33*math.cos(a)),.030,"marig",seg=12) for a in[-1.5+3.0*k/18 for k in range(19)]]+[strip_mesh("sf",[[(.05*(u-.5)*(1.6+w),.185+.05*w+.008*math.sin(u*9),.96-.62*w) for u in[k/6 for k in range(7)]] for w in[k/10 for k in range(11)]],"goldm",.007)],e)
    arms(RM,[(0,(-.36,.16,.98),(.40,.24,1.50))],b=.90); bow=curve("bow",crom([(0,-.05,-.92),(0,-.13,-.80),(0,-.02,-.45),(0,.07,-.14),(0,.03,0),(0,.07,.14),(0,-.02,.45),(0,-.13,.80),(0,-.05,.92)]),.017,"glR"); bow.location=(-.39,.20,1.02); bow.rotation_euler=(0,.05,-1.2); bow.parent=e; stg=curve("stg",[(0,-.08,-.90),(0,-.08,.90)],.004,"glR"); stg.parent=bow
    SN=lady("SN","sariR","goldp","blouseG"); e2=SN["root"]; [limb(SN,k,[(0,v)]) for k,v in(("shL",ik("L",(-.05,.26,1.22))[0]),("elL",(ik("L",(-.05,.26,1.22))[1],0,0)),("shR",ik("R",(.05,.26,1.22))[0]),("elR",(ik("R",(.05,.26,1.22))[1],0,0)))]
    crn=lathe("cs",[(.108,.155),(.124,.162),(.126,.185),(.112,.215),(.080,.255),(.050,.285),(.052,.296),(.018,.330),(.003,.35)],"glS",n=40); crn.parent=SN["head"]; veil=sculpt("vl",[tb([(0,-.02,1.70),(0,-.07,1.50),(0,-.11,1.15),(0,-.12,.75)],[.118,.150,.205,.225])],"glS",.012,4); veil.parent=e2
    paintall(e,"glR"); paintall(e2,"glS"); e.rotation_euler=e2.rotation_euler=(0,0,PI); e.location=(X-.30,0,.16); e2.location=(X+.33,.02,.16); e.scale=(.90,)*3; e2.scale=(.90,)*3; N_+=[e,e2]
    m_("haloH",(1,.8,.4),1,Emission_Color=(1,.60,.20,1),Emission_Strength=1.25)
    for x_,z_,r_ in((-.30,1.66,.23),(.33,1.62,.20)):
        d=cyl("hd",(X+x_,.30,z_),r_,.01,"haloH",rot=(PI/2,0,0),n=64,bev=0); d.visible_shadow=False; N_.append(d); d=curve("hr",[(X+x_+(r_+.012)*math.cos(a_),.29,z_+(r_+.012)*math.sin(a_)) for a_ in[2*PI*k/64 for k in range(64)]],.007,"haloN" if "haloN" in M else "haloH",True); d.visible_shadow=False; N_.append(d)
    N_.append(lathe("lt",[(.50,-.02),(.74,.03),(.78,.10),(.70,.15),(.004,.16)],"glL",(X,0,0),n=60,sy=.7))
    for r_,z_,n_,tl in((.82,.06,15,.75),(.70,.10,13,1.05)):
        for j in range(n_): a_=2*PI*(j+(.5 if n_==13 else 0))/n_; o=ball("pt",(X+r_*math.sin(a_),-.7*r_*math.cos(a_),z_),.17,"glL",(.62,.20,1.0),18); o.rotation_euler=(tl,0,a_); N_.append(o)
    raymat("rayN",[(AN,.55),(AN+.7,.8),(UD,.9)],1.9,(1,.70,.30)); RN=rays("rayN","rayN",26,5,.3,2.4,4.2); RN.location=(X,2.2,1.25); keys(RN,"rotation_euler",[(AN,(0,0,0)),(UD,(0,.22,0))],"LINEAR"); N_.append(RN)
    m_("haloN",(1,.8,.4),1,Emission_Color=(1,.62,.22,1),Emission_Strength=1.5)
    # rings of light we fly through
    for i in range(5):
        o=curve("rg",[((.62+.02*i)*math.cos(a_),0,(1.02+.03*i)*math.sin(a_)) for a_ in[2*PI*k/80 for k in range(80)]],.010+.004*i,"haloN",True) if i<3 else empty("rgx"); y=-1.2-.62*i; o.visible_shadow=False; keys(o,"location",[(AN,(X,y,1.12)),(UD,(X,y-1.3,1.12))],"LINEAR"); N_.append(o)
    jet("mo",(X,.2,1.0),(0,-.5,.35),.75,420,.0050,AN-2,UD,SP,life=2.4,r0=1.0,floor=-2,stretch=1.0,g=-.05,m="haloN")
    [visible(o,SP) for o in N_]; ar("N1",(X-1.2,-2.0,2.4),(X,0,1.1),46,(1,.84,.58),SP,1,1); ar("N2",(X+1.3,.9,2.2),(X,0,1.2),70,(1,.72,.38),SP,.8,1.2); snd("fire_near",AN,.5,dur=1.7,pitch=.7)
world((.66,.80,.76),.25)
A=lambda x,*p:[(x+a,b,z) for a,b,z in p]
SH_=[(HK,*A(30,(.03,-.86,.70),(0,0,.44),(.0,-.62,.40),(.0,-.02,.13))),
 (TE,*A(0,(.62,2.75,1.82),(.02,HY,1.62),(.46,2.95,1.78),(.02,HY,1.58))),
 (AY,*A(60,(.10,-2.35,1.85),(.0,.3,1.34),(.03,-1.75,1.66),(.02,.3,1.36))),
 (ST,*A(75,(.10,-.92,.74),(0,.02,.53),(.03,-.74,.66),(0,.02,.46))),
 (PD,*A(0,(-.12,.85,1.86),(.16,HY,1.26),(.10,1.35,1.80),(.20,HY,1.32))),
 (P1,*A(45,(.03,-.60,.70),(0,0,.585),(.0,-.47,.70),(0,0,.60))),
 (JH,*A(0,(-.42,2.85,1.52),(.12,HY,1.72),(-.34,3.10,1.50),(.12,HY,1.74))),
 (DT,*A(0,(.42,HY-2.05,.30),(.02,HY-.40,.20),(.30,HY-1.75,.24),(.02,HY-.45,.15))),
 (KH,*A(0,(.12,.55,1.72),(.05,2.3,1.50),(.08,.70,1.70),(.05,2.3,1.50))),
 (VA,*A(90,(-.16,-.72,.30),(-.01,.05,.11),(-.10,-.58,.24),(-.01,.05,.10))),
 (PU,*A(0,(.95,5.35,1.48),(.62,2.9,1.30),(.85,5.10,1.50),(.42,3.1,1.34))),
 (DH,*A(105,(.02,-.62,.48),(.01,.02,.18),(.0,-.50,.46),(.01,.0,.23))),
 (BO,*A(0,(-.02,6.10,1.56),(.10,6.90,1.57),(-.02,6.28,1.58),(.03,10.6,1.62))),
 (JS,*A(120,(.05,-.90,.66),(-.02,0,.50),(.0,-.84,.52),(-.02,0,.33))),
 (TA,*A(0,(.62,5.05,1.50),(1.0,3.40,1.40),(.60,4.80,1.52),(.97,3.42,1.44))),
 (TU,*A(0,(.10,2.05,1.52),(.05,HY,1.30),(.08,2.20,1.50),(.05,HY,1.32))),
 (CH,*A(0,(-.10,1.42,.34),(.02,3.6,.62),(-.06,1.58,.26),(.02,3.6,.58))),
 (SM,*A(0,(-.30,2.35,1.62),(0,HY,1.44),(-.18,2.75,1.60),(0,HY,1.46))),
 (HA,*A(0,(.05,HY+.90,1.10),(0,HY,1.08),(.0,HY+.84,1.13),(0,HY,1.115))),
 (AN,*A(140,(0,-3.7,1.18),(0,0,1.02),(0,-2.75,1.20),(0,0,1.04))),
 (UD,*A(0,(.10,.65,1.05),(0,HY,1.50),(.0,1.35,1.10),(0,HY,1.46))),
 (LA,*A(0,(.02,2.02,.30),(0,2.66,.05),(.0,1.55,.36),(0,HY,.66)))]
shots(SH_,END)
if on("K"):   # the camera follows the falling pearl
    for o,L in((co,[(0,(30.03,-.76,.68)),(.55,(30.03,-.74,.67)),(1.35,(30.02,-.72,.50)),(2.93,(30.0,-.56,.38))]),(tg,[(0,(30,0,.505)),(.55,(30,0,.50)),(1.30,(30,-.03,.20)),(2.93,(30,-.05,.115))])):
        for fc in fcurves(o):
            for k in [k for k in fc.keyframe_points if k.co.x<fr(TE)-.5][::-1]: fc.keyframe_points.remove(k)
        for t,p in L: o.location=p; o.keyframe_insert("location",frame=fr(t) if t<2.9 else fr(TE)-1)
        for fc in fcurves(o):
            for k in fc.keyframe_points:
                if k.co.x<fr(TE)-1.5: k.interpolation="SINE"; k.easing="EASE_IN_OUT"
                elif k.co.x<fr(TE)-.5: k.interpolation="CONSTANT"
cut_holds(CUTS_)
a1=empty("a1",(60.02,2.0,2.55)); finish(END,dict(AY=(a1,(0,0,0))))
