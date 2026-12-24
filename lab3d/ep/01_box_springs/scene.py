"""01 Box springs without springs. Sets: US room (x=0), German slat bed (x=GX), German box-spring bed (x=BX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
GX=5.2; BX=10.4
M["wallB"]=bump(mat("wallB",(.20,.30,.25),.9),60,.08); M["foam"]=bump(mat("foam",(.93,.84,.50),.95),120,.5); M["ball"]=mat("ball",(.55,.03,.05),.08,Coat_Weight=1.0)
M["rust"]=fabric("rust",(.55,.17,.08)); M["gold"]=mat("gold",(1.0,.60,.06),.35,Metallic=.15)
room(0,"wallU","floorU","rugU"); room(GX,"wallG","floorG","rugG"); room(BX,"wallB","floorG","rugU")
sidewalls(0,"wallU"); sidewalls(GX,"wallG"); sidewalls(BX,"wallB")
for i in range(-3,4): box("pan",(i*.72,1.35,.62),(.05,.02,.95),"wallU",.006)
box("panrail",(0,1.345,1.12),(5,.035,.07),"wallU",.01)
nightstand(-1.12,"walnut",1); nightstand(1.12,"walnut",1); lamp(-1.12,.617,"brass"); lamp(1.12,.617,"brass")
nightstand(GX-1.27,"oakx",0); nightstand(GX+1.27,"oakx",0); lamp(GX+1.27,.475,"dark"); lamp(GX-1.27,.475,"dark")
frame(0,2.35,1.15,.75,[((-.15,.02,.22),"art3"),((.18,-.05,.17),"art1")],"walnut")
frame(GX-.42,2.25,.62,.84,[((0,.1,.19),"art1"),((0,-.18,.12),"art2")],"oakx"); frame(GX+.42,2.25,.62,.84,[((0,-.08,.21),"art2"),((.05,.2,.09),"art3")],"oakx")
plant(-1.95,.75,1.15); plant(GX+2.0,.75,1.2)

nightstand(BX-1.27,"oakx",0); nightstand(BX+1.27,"oakx",0); lamp(BX+1.27,.475,"brass"); lamp(BX-1.27,.475,"brass"); plant(BX+2.0,.75,1.15)
# ---------- US bed ----------
W,D=1.53,2.03; cy=.25
box("head",(0,1.27,.80),(1.66,.11,1.15),"tan",.05,6)
for i in range(-2,3):
    if i<2: box("chan",(i*.33+.165,1.205,.90),(.322,.09,.92),"tan",.045,6)
    
box("rail1",(-W/2-.012,cy,.235),(.03,D,.05),"dark",.005); box("rail2",(W/2+.012,cy,.235),(.03,D,.05),"dark",.005)
for y in(-.72,-.1,.6,1.15): box("cross",(0,y,.225),(W,.03,.03),"dark",.004)
for x in(-W/2,0,W/2):
    for y in(-.70,.25,1.12): cyl("leg",(x,y,.10),.018,.20,"dark")
# box spring: timber frame + coils
bs=empty("BOX",(0,cy,.262)); BH=.21; parts=[]
for x in(-W/2+.02,W/2-.02): parts.append(box("bsf",(x,0,.025),(.04,D,.05),"pine",.004))
for i in range(8): parts.append(box("bss",(0,-D/2+.03+i*(D-.06)/7,.025),(W-.06,.07,.022),"pine",.004))
coil=None
for i in range(8):
    for j in range(10):
        x=-W/2+.12+i*(W-.24)/7; y=-D/2+.12+j*(D-.24)/9
        if coil is None:
            pts=[]
            for k in range(0,5*20+1):
                t=k/100; r=.056-.020*math.sin(math.pi*t); a=2*math.pi*5*t; pts.append((r*math.cos(a),r*math.sin(a),.04+(BH-.055)*t))
            coil=curve("coil",pts,.0032,"steel"); o=coil
        else: o=bpy.data.objects.new("coil",coil.data); C.objects.link(o)
        o.location=(x,y,0); parts.append(o)
parts.append(curve("wire",[(x,y,BH-.012) for x,y in rrect(W-.06,D-.06,.05)],.0045,"steel",True))
for i in range(8): x=-W/2+.12+i*(W-.24)/7; parts.append(curve("w",[(x,-D/2+.04,BH-.012),(x,D/2-.04,BH-.012)],.0022,"steel"))
parent(parts,bs)
# its fabric cover (open at the bottom) lifts off separately
cov=empty("COVER",(0,cy,.262)); cp=[box("ct",(0,0,BH+.004),(W+.02,D+.02,.016),"boxf",.007)]
for sx in(-1,1): cp.append(box("cs",(sx*(W/2+.004),0,BH/2+.01),(.012,D+.02,BH-.02),"boxf",.005))
for sy in(-1,1): cp.append(box("cs",(0,sy*(D/2+.004),BH/2+.01),(W+.02,.012,BH-.02),"boxf",.005))
cp.append(curve("cpipe",[(x,y,BH+.006) for x,y in rrect(W+.022,D+.022,.03)],.006,"white",True)); parent(cp,cov)
Z1=.262+BH+.016; MH=.27
mU=mattress("MATU",0,cy,Z1,W,D,MH); topU=Z1+MH+.015
# ---------- German bed ----------
GW,GD=1.80,2.00
box("ghead",(GX,1.27,.62),(1.94,.05,.86),"oakx",.012)
for sx in(-1,1): box("gside",(GX+sx*(GW/2+.035),cy,.33),(.045,GD+.06,.20),"oak",.01)
box("gfoot",(GX,cy-GD/2-.05,.33),(1.94,.045,.20),"oakx",.01); box("gmid",(GX,cy,.30),(.05,GD,.08),"oak",.006)
for sx in(-1,1):
    for y in(cy-GD/2-.03,1.2): box("gleg",(GX+sx*.90,y,.115),(.07,.07,.23),"oak",.01)
slats=[]
for s in(-1,1):
    x=GX+s*GW/4
    for q in(-1,1): box("sr",(x+q*(GW/4-.04),cy,.385),(.035,GD-.02,.055),"oak",.006)
    for i in range(15):
        y=cy-GD/2+.08+i*(GD-.16)/14
        # arched slat
        n=14; L=GW/2-.10; v=[];f=[]
        for k in range(n+1):
            t=k/n; xx=-L/2+L*t; zz=.016*math.sin(math.pi*t)
            v+=[(xx,-.030,zz),(xx,.030,zz),(xx,.030,zz+.010),(xx,-.030,zz+.010)]
            if k:
                b=4*k
                for a in range(4): f.append((b-4+a,b-4+(a+1)%4,b+(a+1)%4,b+a))
        f+=[(0,1,2,3),(4*n+3,4*n+2,4*n+1,4*n)]
        me=bpy.data.meshes.new("slat"); me.from_pydata(v,[],f); me.validate(); o=link(bpy.data.objects.new("slat",me),"slat"); o.location=(x,y,.418)
        bb=o.modifiers.new("b","BEVEL"); bb.width=.003; bb.segments=2; bb.limit_method="ANGLE"; slats.append((s,i,o))
        for q in(-1,1): box("cap",(x+q*(L/2-.004),y,.421),(.035,.068,.022),"dark",.005)
Z2=.447; mG=[mattress("MATG%d"%s,GX+s*GW/4,cy,Z2,GW/2-.008,GD,.20) for s in(-1,1)]; topG=Z2+.215


# slats hidden in the modern US "box spring", and the foam mattress
bsl=[]
for i in range(11):
    s_=box("usl",(0,-D/2+.10+i*(D-.20)/10,.175),(W-.05,.085,.02),"slat",.004); s_.parent=bs; bsl.append(s_)
coils=[o for o in parts if o.name.startswith("coil")]; wires=[o for o in parts if o.name.startswith("w")]
foam=empty("FOAM",(0,cy,Z1)); parent([box("fm",(0,0,.12),(W,D,.24),"foam",.03,5)],foam)
tagU=text3d("TAGU","BOX SPRING",(0,cy-D/2-.02,.30),.155,"gold",.012)
bigU=text3d("BIGU","BOX SPRING",(0,cy-.75,.50),.27,"gold",.045)
# ---------- German box-spring bed ----------
box("bhead",(BX,1.27,.78),(1.94,.12,1.15),"rust",.05,6)
for i in range(-2,3): box("bch",(BX+i*.38,1.19,.88),(.37,.08,.90),"rust",.04,6)
BW=1.80; h1,h2=.27,.25; zb,zm=.12,.12+.27+.012
for x in(-.8,.8):
    for y in(-.70,1.12): cyl("bleg",(BX+x,y,.06),.03,.12,"walnut")
def springbox(name,z,h,nx,ny,r,m,frame_m):
    """open spring unit + a cover that can fly off"""
    e=empty(name,(BX,cy,z)); pr=[]
    for x in(-BW/2+.02,BW/2-.02): pr.append(box("a",(x,0,.02),(.035,D,.04),frame_m,.004))
    for y in(-D/2+.02,D/2-.02): pr.append(box("a",(0,y,.02),(BW,.035,.04),frame_m,.004))
    pr.append(box("a",(0,0,.012),(BW-.05,D-.05,.02),frame_m,.004)); co_=[]
    pts=[(r*(1-.28*math.sin(math.pi*k/100))*math.cos(2*math.pi*5*k/100),r*(1-.28*math.sin(math.pi*k/100))*math.sin(2*math.pi*5*k/100),.03+(h-.05)*k/100) for k in range(101)]
    base=curve(name+"C",pts,.0042,"steel")
    for i in range(nx):
        for j in range(ny):
            o=base if i==j==0 else bpy.data.objects.new(name+"C",base.data)
            if o is not base: C.objects.link(o)
            o.location=(-BW/2+.10+i*(BW-.2)/(nx-1),-D/2+.10+j*(D-.2)/(ny-1),0); co_.append(o)
    pr.append(curve("bw",[(x,y,h-.012) for x,y in rrect(BW-.05,D-.05,.05)],.006,"steel",True)); parent(pr+co_,e)
    cv=empty(name+"COV",(BX,cy,z)); parent([box("cv",(0,0,h/2),(BW+.02,D+.02,h),m,.035,6),curve("cvp",[(x,y,h-.03) for x,y in rrect(BW+.03,D+.03,.05)],.008,"white",True)],cv); return e,cv,co_
b1,c1,k1=springbox("BASE",zb,h1,8,9,.075,"rust","pine"); b2,c2,k2=springbox("MATB",zm,h2,8,9,.070,"matt","white")
# ---------- soft goods ----------
cu=collider((0,cy,topU-.15),(W,D,.30)); cg=collider((GX,cy,topG-.15),(GW,GD,.30))
pU=[puff("PU%d"%i,sx*.37,.98,topU+.10,.68,.44,.10,"pillow",5.5,.03,-.02,.35) for i,sx in enumerate((-1,1))]
pG=[puff("PG%d"%i,GX+sx*.45,.86,topG+.10,.74,.70,.10,"cream",4.0,.035,-.02,.35) for i,sx in enumerate((-1,1))]
sU=sheetcloth("SHEET",0,cy-.27,topU+.03,W+.42,1.50,"sheet")
dU=puff("DUVU",0,cy-.36,topU+.16,W+.52,1.45,.05,"navy",1.3,.036,-.03,.45,10,1.2)
dG=[puff("DG%d"%i,GX+sx*.445,cy-.33,topG+.10,.90,1.45,.06,"linen",2.2,.034,-.04,.4,10,1.0) for i,sx in enumerate((-1,1))]
for f in range(1,56): S.frame_set(f)
dg=bpy.context.evaluated_depsgraph_get()
for o in sim:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; smooth(o)
    sm=o.modifiers.new("cs","CORRECTIVE_SMOOTH") if 0 else None
    if o is sU: so=o.modifiers.new("so","SOLIDIFY"); so.thickness=.003
    if o.name.startswith("D"):
        nx=max(4,int((W+.52 if o is dU else .90)/(.036 if o is dU else .034))); ny=max(4,int(1.45/(.036 if o is dU else .034)))
        cellx=(W+.52 if o is dU else .90)/(6 if o is dU else 3); celly=1.45/(5 if o is dU else 5); nv=(nx+1)*(ny+1); ww=(W+.52 if o is dU else .90)
        me.update(); nor=[v.normal.copy() for v in me.vertices]; inner=0
        for v in me.vertices:
            if v.index<nv: i,j=v.index%(nx+1),v.index//(nx+1)
            else: q=v.index-nv; i,j=q%(nx-1)+1,q//(nx-1)+1
            x=ww*i/nx; y=1.45*j/ny; k=(abs(math.sin(math.pi*x/cellx))*abs(math.sin(math.pi*y/celly)))**.42
            v.co+=nor[v.index]*(.052*k*(1 if v.index>=nv else .15)) + Vector((0,0,.004*math.sin(9*x+3*y)*math.cos(7*y-4*x)))
    s=o.modifiers.new("s","SUBSURF"); s.levels=1; s.render_levels=2
for c in(cu,cg): bpy.data.objects.remove(c)
S.frame_set(1)
topB=zm+h2
def clone(o,dx,dy,dz,m):
    n=o.copy(); n.data=o.data.copy(); n.animation_data_clear(); n.data.materials.clear(); n.data.materials.append(M[m]); C.objects.link(n); n.location=o.location+Vector((dx,dy,dz)); return n
dz=topB-topG
dB=[clone(o,BX-GX,0,dz,"cream") for o in dG]; pB=[clone(o,BX-GX,0,dz,"pillow") for o in pG]

# ========== ACTION (seconds of the voice) ==========
END=37.0
# 0.0 hook: the bed bursts open, box stays; 3.4 cover off -> only slats
for o in coils: o.scale=(1,1,.001); visible(o,[(7.6,15.0),(24.2,33.7)])
for o in wires: visible(o,[(8.6,14.6)])
for o,t,z in [(dU,.02,1.70),(pU[0],.05,1.78),(pU[1],.10,1.78),(sU,.10,1.40),(mU,.30,1.02)]: move(o,t,.85,dz=z)
for o in [dU,*pU,sU]: visible(o,[(0,5.0)])
move(mU,4.2,.8,dz=2.6); visible(mU,[(0,5.0)])
move(cov,4.35,.9,dz=.42); move(cov,5.7,.7,dz=2.2,over=False); visible(cov,[(0,6.4),(15.6,24.3),(24.3,26.9)])
# 7.5 steel coils pop up in a wave (slats sink away)
for i,s_ in enumerate(bsl): grow(s_,7.45+i*.03,1,.001,.25); grow(s_,14.0+i*.05,.001,1,.3)
for q,o in enumerate(coils):
    i,j=divmod(q,10); t=7.75+.045*i+.05*(9-j); grow(o,t,.001,1,.35,2)
    if 1: grow(o,10.95,1,.72,.12,2); grow(o,11.1,.72,1,.35,2)          # foam lands
    t2=13.95+.05*i+.06*(9-j); grow(o,t2,1,.001,.22,2)                    # the springs went
    grow(o,24.05,.001,1,.02,2)
    t3=24.6+.05*i+.05*(9-j); grow(o,t3,1,1.18,.12,2); grow(o,t3+.13,1.18,1,.3,2)
# 9.9 foam arrives, wobbles, settles flat
place(foam,0,dz=1.9); visible(foam,[(9.8,17.45)]); move(foam,9.9,1.1,dz=-.02); spin(foam,11.4,.35,1,0,.035); spin(foam,11.75,.35,1,.035,-.03); spin(foam,12.1,.3,1,-.03,0)
move(foam,13.8,.6,dz=.62); move(foam,15.75,.45,dz=0,over=False)
place(cov,15.55,dz=.45); move(cov,15.6,.4,dz=0,over=False)
visible(tagU,[(16.2,17.45)]); grow(tagU,16.2,.01,1,.3)
# 17.5 German bed: bedding off, no box
for o,t,z in [(dG[0],18.0,1.22),(dG[1],18.1,1.22),(pG[0],18.1,1.26),(pG[1],18.2,1.26),(mG[0],18.75,.75),(mG[1],18.9,.75)]: move(o,t,.8,dz=z)
for o in(mG[0],mG[1]): move(o,20.9,.5,dz=2.2,over=False)
for o in[*dG,*pG,*mG]: visible(o,[(17,21.45)])
# 21.5 a bowling ball rolls over the slats, they bend
bx=GX+GW/4; ball=cyl("tmp",(0,0,-5),.01,.01,"ball"); bpy.data.objects.remove(ball)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.108,location=(bx,1.1,.545)); ball=bpy.context.object; ball.data.materials.append(M["ball"]); smooth(ball); visible(ball,[(21.45,24.3)])
y0,y1=1.12,-.62; t0,t1=21.55,24.1
for f in range(fr(t0),fr(t1)+1):
    k=(f-fr(t0))/(fr(t1)-fr(t0)); y=y0+(y1-y0)*(k*k*.35+k*.65); ball.location=(bx,y,.505); ball.rotation_euler=((y0-y)/.108,0,0); ball.keyframe_insert("location",frame=f); ball.keyframe_insert("rotation_euler",frame=f)
    for s,i,o in slats:
        if s>0:
            o.scale[2]=1-2.6*math.exp(-((o.location.y-y)/.13)**2); o.keyframe_insert("scale",index=2,frame=f)
# 24.3 who still buys the springs: US coil box again, cover hovering
place(cov,24.3,dz=.75); move(cov,24.35,2.4,dz=1.0,over=False)
for s_ in bsl: grow(s_,24.25,1,.001,.02); grow(s_,33.6,.001,1,.02)
for o in coils: grow(o,33.6,1,.001,.02,2)
# 26.9 Germany: the box-spring bed drops into frame, 29.4 opens up: springs on springs
for o,h,t in [(b1,1.5,26.62),(c1,1.5,26.62),(b2,2.0,26.78),(c2,2.0,26.78),(dB[0],2.4,26.95),(dB[1],2.4,27.02),(pB[0],2.6,27.05),(pB[1],2.6,27.12)]: place(o,0,dz=h); move(o,t,.42,dz=0,over=False)
for o in[*dB,*pB]: visible(o,[(0,30.1)])
for o,z in [(dB[0],1.35),(dB[1],1.35),(pB[0],1.42),(pB[1],1.42)]: move(o,28.95,1.1,dz=z*1.7,over=False)
move(c2,29.15,.7,dz=.62); move(b2,29.3,.7,dz=.17); move(c1,29.3,.6,dz=0); 
visible(c1,[(26.5,29.36)])
for kk,o0 in((k1,29.4),(k2,29.55)):
    for q,o in enumerate(kk):
        i,j=divmod(q,9)
        for base_t in(o0,34.95,35.6):
            t=base_t+.04*i+.03*j; grow(o,t,1,1.10,.1,2); grow(o,t+.11,1.10,1,.25,2)
bigB=text3d("BIGB","BOXSPRING",(BX,1.10,1.62),.30,"gold",.05); visible(bigB,[(32.35,37.2)]); grow(bigB,32.35,.01,1,.3)
# 34.0 America kept the word
place(cov,33.9,dz=3); visible(bigU,[(33.85,35.1)]); grow(bigU,33.9,.01,1,.28)

for x in(0,GX,BX): bedroom_light(x,-1 if x==0 else 1)
world()
shots([
 (0,   (1.55,-3.05,1.85),(0,.15,.62),   (1.75,-3.30,1.45),(0,.05,.95)),
 (3.35,(1.35,-2.75,1.10),(0,-.10,.62),  (1.05,-2.25,1.75),(0,.0,.42)),
 (7.45,(1.25,-2.05,1.15),(0,.05,.40),   (.75,-2.25,1.05),(0,.05,.42)),
 (9.85,(-1.75,-2.75,1.35),(0,.10,.62),  (-1.25,-2.75,1.10),(0,.05,.60)),
 (13.85,(-1.0,-2.35,1.20),(0,.0,.50),   (-.45,-2.85,.95),(0,-.2,.48)),
 (17.45,(GX+1.70,-3.55,1.95),(GX,.15,.55),(GX+1.50,-3.35,1.75),(GX,.05,.80)),
 (21.45,(GX-.55,-2.10,1.15),(GX+.38,.15,.40),(GX-.15,-2.15,.95),(GX+.42,-.35,.42)),
 (24.3,(1.55,-2.35,1.20),(0,.05,.55),   (1.05,-2.45,1.00),(0,.05,.55)),
 (26.6,(BX-1.70,-3.55,1.70),(BX,.10,.68),(BX-1.50,-3.30,1.50),(BX,.05,.70)),
 (29.2,(BX-1.50,-2.95,1.15),(BX,.0,.62),(BX-1.05,-2.75,1.05),(BX,.0,.66)),
 (31.1,(BX+1.35,-3.45,1.35),(BX,.15,.90),(BX+.95,-3.55,1.35),(BX,.15,1.05)),
 (33.85,(-.85,-3.35,1.20),(.02,.0,.56),   (-.55,-3.05,1.10),(.02,.0,.56)),
 (35.1,(BX-.95,-2.75,1.10),(BX,.0,.60), (BX-.70,-3.05,1.20),(BX,.05,.80)),
],END)
finish(END,{"COV":(cov,(-.45,-D/2,.10)),"SLU":(bsl[2],(-.35,-.04,.01)),"COILS":(coils[21],(0,0,.12)),"FOAM":(foam,(.10,-D/2,.12)),"SLG":(slats[17][2],(0,-.03,.02)),
 "B1":(b1,(-.55,-D/2,.13)),"B2":(b2,(-.55,-D/2,.13))})
