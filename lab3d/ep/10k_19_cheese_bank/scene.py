"""10k 19 The bank vault full of cheese. Sets: vault (x 0), aisle with half a million wheels (AX), town square with bank (PX), farmyard (FX), bank counter (CX), prison cell (JX), cheese stall (MX), another bank (LX)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from lib3d import *
import lib3d; visible=lib3d.visible=visible_j
from people3d import *
END=49.9
C_=[0,4.02,6.30,7.70,9.85,12.42,15.90,17.58,19.66,21.55,23.05,26.05,28.02,29.26,30.48,32.72,34.22,36.12,39.06,41.50,42.78,44.50,47.55,49.9]
def sp(i,j=None): return [(C_[i],C_[(i if j is None else j)+1]+(.2 if (i if j is None else j)==22 else 0))]
HOOK,AIS,CEIL,WANT,FARM,LOT,YEAR,COWS,COUNT,CASH,HOST,LOOKA,CLEAN,TURN,HAM,WORK,TRAC,OLD,MORE,CANT,SELL,BAD,LAST=[sp(i) for i in range(23)]
AX,PX,FX,CX,JX,MX,LX=100,200,300,400,470,540,610
VAULT=HOOK+LAST; AISLE=sp(1,2)+sp(11,15)+MORE; TOWN=WANT+CASH; YARD=sp(4,7)+sp(16,17); DESK=COUNT+CANT
# ---------- materials ----------
bump(m_("rind",(.96,.47,.045),.42,Coat_Weight=.25),26,.12,.004); bump(m_("rind2",(.88,.38,.03),.45,Coat_Weight=.2),26,.12,.004); bump(m_("rind3",(1.0,.56,.09),.42,Coat_Weight=.25),26,.12,.004)
bump(m_("chz",(1.0,.76,.30),.75),55,.7,.006); bump(m_("rindn",(1.0,.80,.42),.5),26,.10,.004)
bump(m_("rage",(1.0,.72,.28),.42,Coat_Weight=.3),26,.12,.004); bump(m_("ryear",(1.0,.80,.42),.5),26,.10,.004)
m_("vst",(.62,.66,.70),.26,Metallic=.85); m_("vsd",(.30,.34,.39),.35,Metallic=.7); bump(m_("vwl",(.20,.30,.36),.8),30,.12); m_("vwl2",(.12,.19,.24),.7)
for i,c in enumerate([(.50,.46,.40),(.44,.40,.35),(.56,.52,.46)]): bump(m_("til%d"%i,c,.45),22,.12,.003)
m_("gbill",(1.0,.50,.02),.45,Emission_Color=(1,.40,.0,1),Emission_Strength=.14); m_("gbilld",(.72,.34,.02),.5); m_("pap2",(.93,.92,.88),.8); m_("inkg",(.25,.27,.32),.8)
M["shf"]=wood("shf",(.52,.31,.15),(.36,.20,.09),1); m_("pst",(.25,.14,.07),.7); m_("pink",(.95,.45,.42),.6); bump(m_("mfur",(.33,.31,.32),.9),120,.4); m_("hoof",(.05,.04,.035),.6); m_("horn",(.86,.78,.62),.5)
for n,c in dict(och=(.86,.56,.22),terr=(.72,.32,.18),ros=(.80,.46,.36),crm=(.88,.76,.55),stn=(.70,.63,.52)).items(): bump(m_(n,c,.9),30,.14,.004)
m_("shut",(.07,.26,.17),.6); m_("rtil",(.62,.22,.10),.8); m_("stn2",(.60,.53,.43),.85); bump(m_("dirt",(.52,.36,.21),.95),12,.7,.02); m_("cyp",(.05,.17,.07),.9); bump(m_("hil1",(.26,.44,.12),.95),.8,.4,.1); bump(m_("hil2",(.34,.50,.30),.95),.5,.4,.1); m_("cloud",(1,1,1),1,Emission_Color=(.9,.95,1,1),Emission_Strength=.55)
bump(m_("brk",(.34,.33,.35),.9),18,.5,.01); bump(m_("brk2",(.28,.275,.30),.9),18,.5,.01); m_("barst",(.42,.46,.52),.3,Metallic=.8); m_("mar",(.80,.78,.74),.25,Coat_Weight=.4); m_("mar2",(.62,.66,.68),.25,Coat_Weight=.4); m_("tagr",(.80,.04,.03),.5); m_("awr",(.78,.07,.05),.7); m_("smk",(.62,.62,.64),1,Alpha=.55); m_("rag",(.25,.50,.80),.9); m_("sock",(.90,.90,.86),.9); m_("cap_",(.70,.08,.05),.5)
fabric_("suit",(.045,.075,.19)); fabric_("farms",(.62,.09,.06)); fabric_("tealc",(.03,.34,.36)); m_("straw",(.92,.66,.26),.85)
m_("dkin_",(.03,.07,.06),.5)
def cowmat():
    m=mat("cowm",(1,1,1),.75); N=m.node_tree; b=N.nodes["Principled BSDF"]; tc=N.nodes.new("ShaderNodeTexCoord"); oi=N.nodes.new("ShaderNodeObjectInfo"); ad=N.nodes.new("ShaderNodeVectorMath"); mu=N.nodes.new("ShaderNodeVectorMath"); mu.operation="SCALE"; mu.inputs["Scale"].default_value=9; no=N.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value=2.0; no.inputs["Detail"].default_value=1; r=N.nodes.new("ShaderNodeValToRGB"); r.color_ramp.interpolation="CONSTANT"; r.color_ramp.elements[0].color=(.88,.86,.82,1); r.color_ramp.elements[1].color=(.035,.03,.03,1); r.color_ramp.elements[1].position=.52
    N.links.new(oi.outputs["Location"],mu.inputs[0]); N.links.new(tc.outputs["Object"],ad.inputs[0]); N.links.new(mu.outputs[0],ad.inputs[1]); N.links.new(ad.outputs[0],no.inputs["Vector"]); N.links.new(no.outputs[0],r.inputs[0]); N.links.new(r.outputs[0],b.inputs["Base Color"]); M["cowm"]=m
cowmat()
def colkey(m,L,key="Base Color"):
    i=M[m].node_tree.nodes["Principled BSDF"].inputs[key]
    for t,c in L: i.default_value=(*c,1) if isinstance(c,tuple) else c; i.keyframe_insert("default_value",frame=fr(t))
# ---------- the cheese ----------
WR,WT=.225,.225
def wprof(r=WR,h=WT): return [(r*.93,-h/2),(r*.985,-h/2+.012),(r,-h/2+.035),(r*1.02,0),(r,h/2-.035),(r*.985,h/2-.012),(r*.93,h/2)]
def wheelmesh(name,m="rind",cut=0,r=WR,h=WT,n=56):
    """axis z, centre at the origin; cut = angle of the missing piece (degrees), its middle looks to +x"""
    P=wprof(r,h); c=math.radians(cut)/2; A=[c+(2*PI-2*c)*i/n for i in range(n+(1 if cut else 0))]; W_=len(A); v=[(q*math.cos(a),q*math.sin(a),z) for q,z in P for a in A]; f=[];mi=[]
    for k in range(len(P)-1):
        for i in range(n): j=(i+1)%W_; f.append((k*W_+i,k*W_+j,(k+1)*W_+j,(k+1)*W_+i)); mi.append(0)
    b=len(v); v+=[(0,0,-h/2),(0,0,h/2)]
    for i in range(n): j=(i+1)%W_; f+=[(b,j,i),(b+1,(len(P)-1)*W_+i,(len(P)-1)*W_+j)]; mi+=[0,0]
    if cut:
        b2=len(v)
        for s_,i in((0,0),(1,W_-1)):
            q=len(v); v+=[v[k*W_+i] for k in range(len(P))]+[(0,0,-h/2),(0,0,h/2)]; L=[q+len(P)]+[q+k for k in range(len(P))]+[q+len(P)+1]; f.append(tuple(L if s_ else L[::-1])); mi.append(1)
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.materials.append(M[m]); me.materials.append(M["chz"])
    for p,k in zip(me.polygons,mi): p.material_index=k; p.use_smooth=len(p.vertices)==4
    me.update(); return me
def cheese(name,loc,m="rind",cut=0,r=WR,h=WT,rot_=None):
    o=bpy.data.objects.new(name,wheelmesh(name,m,cut,r,h)); C.objects.link(o); o.location=loc; e=o.modifiers.new("e","EDGE_SPLIT"); e.split_angle=math.radians(40)
    if rot_: o.rotation_euler=rot_
    return o
def bay(name,nl,ny=4,seed=1,pz=.36,py=.50):
    """one part of a rack, open side to +x, length ny*py along y, wheels lie on boards"""
    e=empty(name); q=random.Random(seed); L=ny*py; ms=["rind","rind","rind2","rind3"]; PM=[wheelmesh("bw%d"%k,ms[k],0,n=22) for k in range(4)]; P=[]
    for l in range(nl):
        for i in range(ny): o=bpy.data.objects.new("w",PM[q.randrange(4)]); C.objects.link(o); o.location=(q.uniform(-.01,.012),(i+.5)*py-L/2,.20+l*pz+WT/2); o.rotation_euler[2]=q.uniform(0,6); P.append(o)
    P.append(boxes("bb",[(0,0,.18+l*pz,.46,L,.035,0) for l in range(nl)]+[(x,-L/2+.0,(nl*pz+.2)/2,.055,.055,nl*pz+.2,1) for x in(-.21,.21)],["shf","pst"],.004)); parent(P,e); return bake(name,e)
# ---------- animals ----------
def mouse(name,s=1):
    """looks to -y, stands on z=0"""
    e=empty(name); H=empty(name+"H",(0,-.040,.078)); P=[ball("mb",(0,.028,.046),.046,"mfur",(.88,1.25,1),20)]
    parent([ball("mh",(0,-.004,0),.035,"mfur",(1,1.25,1),20),ball("mn",(0,-.050,-.004),.0085,"pink",seg=10)]+[cyl("me",(q*.031,.008,.036),.027,.007,"mfur",rot=(PI/2-.1,0,q*.25),n=20) for q in(-1,1)]+[cyl("mi",(q*.031,.003,.036),.019,.007,"pink",rot=(PI/2-.1,0,q*.25),n=20) for q in(-1,1)]+[ball("my",(q*.0165,-.031,.012),.0085,"ink",seg=10) for q in(-1,1)]+[ball("mw",(q*.0145,-.0385,.0155),.0027,"signw",seg=6) for q in(-1,1)],H)
    P+=[H]+[ball("mf",(q*.026,-.020,.010),.013,"pink",(1,1.5,.7),10) for q in(-1,1)]+[ball("mp",(q*.018,-.045,.045),.010,"pink",(1,1.3,.8),10) for q in(-1,1)]+[rope("mt",[(0,.08,.03),(.02,.13,.015),(.07,.17,.012),(.10,.23,.02),(.07,.28,.035)],.0065,.003,"pink")]
    parent(P,e); e.scale=(s,s,s); return e,H
def cow(name,x,y,rz):
    """looks to -y"""
    e=empty(name,(x,y,0)); e.rotation_euler[2]=rz; H=empty(name+"H",(0,-.86,1.24)); T=empty(name+"T",(0,.80,1.24)); J=empty(name+"J",(0,-.20,-.10))
    P=[box("cb",(0,0,.98),(.66,1.55,.74),"cowm",.27,8),box("cn",(0,-.74,1.14),(.34,.46,.46),"cowm",.15,6,rot=(-.35,0,0)),ball("cu",(0,.42,.60),.17,"pink",(1,1.1,.8),18)]+[cyl("cl",(a*.21,b,.36),.075,.66,"cowm",.095,n=20) for a in(-1,1) for b in(-.55,.58)]+[cyl("ch",(a*.21,b,.05),.088,.10,"hoof",.080,n=20) for a in(-1,1) for b in(-.55,.58)]
    parent([box("m",(0,-.02,0),(.21,.17,.10),"pink",.045,5)],J)
    parent([box("hh",(0,-.05,.03),(.27,.40,.29),"cowm",.10,6),box("hm",(0,-.26,-.035),(.265,.19,.175),"pink",.075,6),J,ball("ht",(0,.03,.19),.085,"cowm",(1.1,.8,.6),16)]+[ball("nn",(q*.06,-.352,-.01),.017,"hoof",(1,.5,1),10) for q in(-1,1)]+[ball("ce",(q*.095,-.185,.10),.047,"signw",(.9,.8,1.1),16) for q in(-1,1)]+[ball("cp",(q*.098,-.222,.10),.025,"ink",(1,.6,1.1),12) for q in(-1,1)]+[ball("ca",(q*.225,.03,.09),.10,"cowm",(1.15,.35,.55),16) for q in(-1,1)]+[rope("hr",[(q*.09,.02,.17),(q*.155,.0,.23),(q*.150,-.03,.32)],.028,.008,"horn") for q in(-1,1)],H)
    J.location=(0,-.22,-.10); parent([rope("ct",[(0,0,0),(0,.07,-.05),(0,.09,-.35),(.01,.08,-.62)],.022,.014,"cowm"),ball("cx",(.01,.08,-.70),.055,"hoof",(.8,.8,1.7),12)],T); parent(P+[H,T],e); return dict(e=e,H=H,T=T,J=J)
# ---------- money: gold ----------
def gbundle():
    e=empty("gb"); parent([box("b",(0,0,0),(.19,.090,.040),"gbill",.004),box("b2",(0,0,0),(.045,.093,.043),"band",.003),box("b3",(-.060,0,.0205),(.030,.045,.002),"gbilld",0),box("b4",(.060,0,.0205),(.030,.045,.002),"gbilld",0)],e); return bake("GB",e)
GB=gbundle()
def note(name): e=empty(name); parent([box("n",(0,0,0),(.17,.080,.003),"gbill",0),box("n1",(0,0,0),(.145,.055,.005),"rind3",0),cyl("n2",(0,0,0),.021,.007,"gbilld",n=20,bev=0)],e); return e
# ---------- small sound helpers ----------
def steps(t0,t1,d,name,vol):
    t=t0
    while t<t1: snd(name,t,vol); t+=d

# ========== VAULT ==========
VR,VZ=1.18,1.24
def circ(r,n=72,x=0,z=0): return [(x+r*math.cos(2*PI*i/n),z+r*math.sin(2*PI*i/n)) for i in range(n)]
plate("vw",[[(-7,-1.24),(7,-1.24),(7,4.6),(-7,4.6)],circ(VR+.02)[::-1]],.40,"vwl",(0,.20,VZ),.004,rot=(PI/2,0,0))
plate("vr",[circ(VR+.24),circ(VR)[::-1]],.10,"vst",(0,-.05,VZ),.02,rot=(PI/2,0,0)); plate("vr2",[circ(VR+.03),circ(VR-.05)[::-1]],.44,"vsd",(0,.20,VZ),.01,rot=(PI/2,0,0))
for i in range(24): a=2*PI*i/24; ball("vb",((VR+.12)*math.cos(a),-.11,VZ+(VR+.12)*math.sin(a)),.034,"vsd",(1,.5,1),12)
boxes("vtr",[(x,-.02,z,2.0,.08,.06,0) for x in(-2.6,-4.8,2.6,4.8) for z in(.55,1.5,2.6)]+[(0,-.02,3.05,14,.12,.10,0),(0,-.03,.10,14,.10,.20,0)],["vwl2"],.01)
paving("vf",-4,4,-6.5,24,.62,.62,["til0","til1","til2"],off=0); 
DR=empty("DR",(-VR-.20,-.10,VZ)); dx=VR+.20
DH=empty("DH",(dx,-.24,0)); parent([curve("dw",[(.36*math.cos(a),0,.36*math.sin(a)) for a in[2*PI*i/48 for i in range(48)]],.032,"brass",True),cyl("dc",(0,.03,0),.10,.14,"brass",rot=(PI/2,0,0))]+[cyl("ds",(.18*math.cos(a),0,.18*math.sin(a)),.020,.36,"brass",rot=(0,PI/2-a,0),n=16) for a in[k*2*PI/5 for k in range(5)]]+[ball("dk",(.36*math.cos(a),0,.36*math.sin(a)),.05,"brass",seg=16) for a in[k*2*PI/5 for k in range(5)]],DH)
parent([cyl("d0",(dx,.02,0),VR-.01,.26,"vst",rot=(PI/2,0,0),n=96,bev=.03),cyl("d1",(dx,-.13,0),VR-.20,.06,"vsd",rot=(PI/2,0,0),n=96,bev=.02),cyl("d2",(dx,-.17,0),VR-.42,.06,"vst",rot=(PI/2,0,0),n=96,bev=.02),DH,box("dh",(.06,-.05,0),(.30,.22,.62),"vsd",.04)]+[ball("dv",(dx+(VR-.10)*math.cos(a),-.13,(VR-.10)*math.sin(a)),.040,"brass",(1,.5,1),12) for a in[2*PI*i/20 for i in range(20)]]+[cyl("db",(dx+(VR-.06)*math.cos(a),.19,(VR-.06)*math.sin(a)),.05,.14,"brass",rot=(PI/2,0,0),n=20) for a in[2*PI*i/10 for i in range(10)]],DR)
rk(DR,[(0,(0,0,-.20)),(.25,(0,0,-.48)),(.95,(0,0,-1.85)),(1.25,(0,0,-2.02)),(4.0,(0,0,-2.05)),(C_[22],(0,0,-2.02)),(END,(0,0,-2.02))]); rk(DH,[(0,(0,0,0)),(.5,(0,1.6,0)),(4,(0,1.7,0))]); snd("metal_heavy",.06,1.2,pitch=.5); snd("creak",.15,.7,pitch=.5,dur=.9); snd("metal_plate_heavy",1.22,.7,pitch=.5)
BV=bay("BV",8,4,3); 
for k in range(3):
    for s in(-1,1): inst("vb",BV,(s*1.22,1.55+k*2.0,0),0 if s<0 else PI)
for x in(-.95,.95): inst("vbb",BV,(x,7.3,0),-PI/2)
box("vbk",(0,7.7,2),(6,.1,4.4),"pst",0); box("vcl",(0,4.2,3.35),(4,7.4,.1),"pst",0); paving("vf2",-1.8,1.8,.42,12,.6,.6,["til0","til1","til2"],off=0)
[visible(box("vsd",(s*1.70,4,1.7),(.08,7.4,3.4),"pst",0),VAULT) for s in(-1,1)]
for y,e in((1.5,70),(3.6,75),(6.0,75)): light("POINT","vg%d"%int(y),(0,y,2.75),(0,0,0),e,(1,.66,.26),VAULT,shadow_soft_size=.25)
light("SPOT","vgo",(0,5.8,2.2),(0,-2.5,.2),420,(1,.64,.24),VAULT,spot_size=.9,shadow_soft_size=.3)
light("AREA","vk",(2.4,-4.2,3.6),(0,-1.0,.7),150,(1,.93,.84),VAULT,shape="DISK",size=1.6); light("AREA","vfi",(-2.8,-4.6,2.0),(0,-1,.8),60,(.72,.84,1),VAULT,shape="DISK",size=2.4)
# the wheel rolls out, turns and shows its face
HR=.27
def rollpath(o,PT,t0,t1,end=None,r=HR,ease_=lambda u:1-(1-u)**2,spin_end=PI/2,tilt=0,hold=None):
    """a wheel rolls along points on the floor; at the end the missing piece looks up"""
    PT=crom([(*p,0) for p in PT],14); S_=[0]
    for a,b in zip(PT,PT[1:]): S_.append(S_[-1]+math.dist(a,b))
    prev=None
    for f in range(fr(t0),fr(t1)+1):
        u=(f-fr(t0))/(fr(t1)-fr(t0)); s=ease_(u)*S_[-1]; i=next((i for i in range(len(S_)-1) if s<=S_[i+1]),len(S_)-2); w=(s-S_[i])/max(1e-9,S_[i+1]-S_[i]); a,b=Vector(PT[i]),Vector(PT[i+1]); p=a.lerp(b,min(1,w)); d=(b-a).normalized()
        ax=Vector((d.y,-d.x,0)); up=Vector((0,0,1)); ph=-(S_[-1]-s)/r   # ax x-direction chosen so that the wheel turns forward
        B=Matrix((d,up,d.cross(up))).transposed()   # local x -> forward, local y -> up, local z -> axis
        R_=B@Matrix.Rotation(spin_end-ph*1,3,"Z")
        eu=R_.to_euler("XYZ",prev) if prev else R_.to_euler("XYZ"); prev=eu; o.location=(p.x,p.y,r*1.02); o.rotation_euler=eu; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o); return prev,p
W=cheese("HW",(0,0,0),"rind",56,HR,.25); visible(W,VAULT)
eu,pe=rollpath(W,[(-.50,3.2),(-.42,1.9),(-.36,.6),(-.40,-.7),(-.38,-1.75),(-.24,-2.40),(-.06,-2.60),(.04,-2.60),(.10,-2.565)],0,2.05); snd("stone",.35,1.0,pitch=.5); snd("wood_heavy",.62,.8,pitch=.6); snd("stone",1.05,1.0,pitch=.55); snd("stone",1.55,.8,pitch=.6)
base=W.rotation_euler.copy()
for t,a in((2.2,.10),(2.4,-.07),(2.6,.04),(2.8,-.015),(3.0,0),(3.95,0)):
    R_=Matrix.Rotation(a,3,"Y")@base.to_matrix(); W.rotation_euler=R_.to_euler("XYZ",base); W.location=(pe.x+a*HR,pe.y,HR*1.02); W.keyframe_insert("rotation_euler",frame=fr(t)); W.keyframe_insert("location",frame=fr(t))
W.rotation_euler=base; W.location=(pe.x,pe.y,HR*1.02); W.keyframe_insert("rotation_euler",frame=fr(C_[22])); W.keyframe_insert("location",frame=fr(C_[22])); WX,WY=pe.x,pe.y
MO,MOH=mouse("MO",1.45); visible(MO,[(2.55,C_[1])]+LAST); nz=HR*1.02+.055
lk(MO,[(2.55,(WX+.0,WY+.03,nz-.10)),(2.75,(WX,WY+.03,nz-.10)),(2.95,(WX,WY+.02,nz+.030)),(3.05,(WX,WY+.02,nz+.012)),(3.95,(WX,WY+.02,nz+.012)),(C_[22],(WX,WY+.02,nz+.012)),(48.7,(WX,WY+.02,nz+.012)),(48.85,(WX,WY+.02,nz+.045)),(49.0,(WX,WY+.02,nz+.012)),(49.15,(WX,WY+.02,nz+.045)),(49.3,(WX,WY+.02,nz+.012))]); rk(MOH,[(2.7,(0,0,0)),(3.1,(.15,0,.35)),(3.45,(.15,0,-.35)),(3.8,(.1,0,.1)),(C_[22],(0,0,.3)),(48.2,(.2,0,-.4)),(48.8,(-.2,0,0)),(49.5,(-.1,0,.1))]); 
# the visitor looks in, smells it, holds her nose
VI=person("VI","tealc","jean",hair="hair2",length=.72); show(VI,VAULT+SELL,smile=[(0,1.75)]+SELL,frown=[(1.75,C_[1])]+LAST)
stance(VI,0,1.55,-.55,0,PI/2+.25); 
walk(VI,.10,1.35,(1.75,-.50),(.80,-.55),step="step_stone",vol=.4,seen=(.4,1.5),stop=True)
stance(VI,1.5,.80,-.55,0,PI/2+.55,.10); stance(VI,1.85,.80,-.55,0,PI/2+.55,.24); stance(VI,2.15,.82,-.55,0,PI-.55,-.10); stance(VI,3.0,.82,-.55,0,PI-.55,-.04); stance(VI,3.95,.82,-.55,0,PI-.55,-.08)
def pinch(g,k,ts,t_up,x,y,rz,z=0): 
    """hand to the nose, in the figure's own space"""
    s=-1 if k=="L" else 1; ar(g,k,[(ts,(s*.26,.05,.84)),(t_up,(s*.020,.165,1.625))])
ar(VI,"L",[(1.40,(-.26,.05,.84)),(1.95,(-.25,.12,.90)),(2.22,(-.012,.170,1.63)),(3.95,(-.012,.170,1.63))]); ar(VI,"R",[(1.40,(.26,.05,.84)),(2.05,(.26,.10,.90)),(2.35,(.36,.34,1.30)),(2.50,(.44,.30,1.42)),(2.65,(.34,.36,1.28)),(2.80,(.44,.30,1.42)),(2.95,(.34,.36,1.28)),(3.10,(.44,.30,1.42)),(3.25,(.34,.36,1.28)),(3.95,(.40,.32,1.34))]); look(VI,[(0,(0,0,0)),(1.5,(-.1,0,0)),(1.9,(-.25,0,0)),(2.2,(.18,0,.25)),(2.8,(.05,0,.35)),(3.95,(.05,0,.30))]); snd("breath",1.80,.7); snd("cloth",2.18,.6)
# the banker
BA=person("BA","suit","suit",tie="sred",glasses=True,hair="hair",length=.72); BS=LOOKA+sp(12,15)+TRAC+DESK+SELL+LAST
show(BA,BS,smile=COUNT+TRAC+SELL+[(48.72,50.1)],frown=LOOKA+CLEAN+TURN+HAM+WORK+CANT+[(C_[22],48.72)])
# last picture
T=C_[22]; stance(VI,T,-.80,-.60,0,PI+.35,-.06); stance(VI,48.6,-.80,-.60,0,PI+.35,-.12); stance(VI,END,-.84,-.60,0,PI+.35,-.10); ar(VI,"L",[(T,(-.012,.170,1.63)),(END,(-.012,.170,1.63))]); ar(VI,"R",[(T,(.38,.34,1.30))]+[(T+.18*i,((.34,.36,1.24) if i%2 else (.46,.30,1.40))) for i in range(1,12)]); look(VI,[(T,(.05,0,-.2)),(48.6,(.05,0,-.45)),(END,(.05,0,-.45))])
stance(BA,T,.76,-.60,0,PI-.10,.10); stance(BA,47.95,.76,-.60,0,PI-.10,.16); stance(BA,48.65,.76,-.60,0,PI-.10,-.16); stance(BA,49.2,.76,-.60,0,PI-.10,-.12); stance(BA,END,.76,-.60,0,PI-.10,-.13)
for k,s in(("L",-1),("R",1)): ar(BA,k,[(T,(s*.28,.10,.90)),(47.95,(s*.26,.14,.92)),(48.65,(s*.50,.14,1.40)),(49.2,(s*.48,.16,1.36)),(END,(s*.50,.14,1.39))])
look(BA,[(T,(-.25,0,0)),(47.95,(-.35,0,.05)),(48.65,(.30,0,0)),(49.2,(.14,0,.12)),(END,(.16,0,.10))]); snd("breath",47.85,1.2,pitch=.8); snd("cloth",48.2,.5)

# ========== THE AISLE ==========
A_=AX; NLV=27; BAYS=[bay("BA%d"%k,NLV,4,10+k) for k in range(3)]
for k in range(-2,21):
    for s in(-1,1): visible(inst("ab",BAYS[(k*2+s)%3],(A_+s*1.28,k*2.0,0),0 if s<0 else PI),AISLE)
paving("af",A_-2.2,A_+2.2,-6,66,.72,.72,["til0","til1","til2"],off=0); box("ae",(A_,43.5,6),(8,.2,14),"crm",0); box("ac",(A_,18,11.4),(8,54,.2),"crm",0)
[box("asd",(A_+s*1.62,18,5.2),(.06,54,10.4),"pst",0) for s in(-1,1)]
[visible(box("al",(A_,y,10.4),(.5,1.6,.08),"lampw_" if "lampw_" in M else "glw",.02),AISLE) for y in range(-2,42,4)]
[box("abm",(A_,y,10.9),(5,.22,.30),"pst",.02) for y in range(0,42,4)]; visible(box("awi",(A_,43.3,3.2),(1.6,.1,4.2),"sky_",0),AISLE)
for y in(1,7,14,22,32): light("AREA","aa%d"%y,(A_,y,10.2),(A_,y,0),520,(1,.86,.62),AISLE,shape="DISK",size=1.4)
light("AREA","ak",(A_+.5,-5.0,3.4),(A_,1,1.1),130,(1,.90,.74),AISLE,shape="DISK",size=1.5); light("AREA","af",(A_-.6,-4.6,1.4),(A_,1,1.0),36,(.75,.86,1),AISLE,shape="DISK",size=1.4)
W2=cheese("W2",(0,0,0),"rind",0,HR,.25); visible(W2,AIS+CEIL)
rollpath(W2,[(A_-.10,-1.9),(A_+.05,1.0),(A_-.12,4),(A_+.10,7.5),(A_,11)],C_[1],7.68,ease_=lambda u:u*(1.25-.25*u)); snd("stone",C_[1]+.05,.9,pitch=.5); snd("stone",4.75,.7,pitch=.5); snd("stone",5.5,.5,pitch=.5)
LNI=empty("LNI",(A_+.02,.9,1.45)); lk(LNI,[(C_[1],(A_+.0,1.2,1.75)),(6.3,(A_+.0,6.5,2.75))])
# a man high up on a ladder pushes a wheel into the shelf
LD=empty("LD",(A_-.62,3.1,0)); ln=int(9.4/.32); parent([cyl("l",(s*.20,0,4.7),.022,9.4,"oakx",n=12) for s in(-1,1)]+[cyl("lr",(0,0,.3+i*.32),.014,.40,"oakx",rot=(0,PI/2,0),n=8,bev=0) for i in range(ln)],LD); LD.rotation_euler=(0,-.0,PI/2); visible(LD,AIS+CEIL)
LM=person("LM","wht" if False else "rag","lgry",hat="toque",apron="signw"); show(LM,CEIL); LZ=6.02; stance(LM,6.3,A_-.40,3.1,LZ,PI/2,.03); stance(LM,7.7,A_-.40,3.1,LZ,PI/2,.06)
W3=cheese("W3",(0,0,0),"rind3"); visible(W3,CEIL); w3=[(6.3,(A_-.76,3.1,LZ+1.30)),(6.75,(A_-.78,3.1,LZ+1.34)),(7.35,(A_-.98,3.1,LZ+1.34)),(7.7,(A_-1.0,3.1,LZ+1.33))]; lk(W3,w3); [reach(LM,k,[(t,(p[0]+.10,p[1]+d,p[2]-.03)) for t,p in w3]) for k,d in(("L",-.22),("R",.22))]; snd("wood",7.30,.6,pitch=.8)
# LOOKA: the banker with a broom in front of all that
BR=empty("BR"); parent([cyl("bs",(0,0,.0),.016,1.45,"oakx",n=12),box("bh",(0,0,-.74),(.34,.07,.07),"walnut",.02),box("bb",(0,0,-.83),(.33,.055,.14),"straw",.015)],BR); visible(BR,LOOKA)
T=C_[11]; stance(BA,T,A_-.02,.6,0,PI,.02); stance(BA,26.9,A_-.02,.6,0,PI,-.05); stance(BA,28.0,A_-.02,.6,0,PI,-.07); look(BA,[(T,(-.12,0,.35)),(26.45,(-.1,0,-.35)),(26.85,(.42,0,-.20)),(27.35,(.50,0,.20)),(28.0,(.50,0,-.05))])
lk(BR,[(T,(A_+.34,.36,.90)),(28.0,(A_+.34,.36,.90))]); rk(BR,[(T,(0,.04,0)),(28.0,(0,.04,0))]); reach(BA,"L",[(T,(A_+.33,.40,1.20)),(28.0,(A_+.33,.40,1.18))]); reach(BA,"R",[(T,(A_-.30,.46,.86)),(26.9,(A_-.30,.44,.88)),(27.25,(A_-.10,.40,1.66)),(28.0,(A_-.10,.40,1.68))]); snd("breath",27.3,.8,pitch=.75); snd("cloth",27.1,.5)
# CLEAN, TURN, HAMMER: a work table in the aisle
TBW=sp(12,14); visible(box("tb",(A_,.10,.86),(1.15,.66,.07),"oakx",.015),TBW); visible(boxes("tbl",[(A_+a*.50,.10+b*.26,.41,.07,.07,.83,0) for a in(-1,1) for b in(-1,1)]+[(A_,.10,.72,1.0,.54,.10,0)],["oakx"],.008),TBW); TZ=.895
WK=cheese("WK",(0,0,0),"rind",0,.25,.24); visible(WK,TBW)
lk(WK,[(C_[12],(A_,.02,TZ+.12)),(29.2,(A_,.02,TZ+.12)),(C_[13],(A_,.02,TZ+.12)),(29.50,(A_,.02,TZ+.12)),(29.75,(A_,.04,TZ+.36)),(30.02,(A_,.02,TZ+.12)),(30.42,(A_,.02,TZ+.12)),(C_[14],(A_,.0,TZ+.12)),(32.7,(A_,.0,TZ+.12))]); rk(WK,[(C_[12],(0,0,0)),(29.2,(0,0,0)),(C_[13],(0,0,0)),(29.50,(0,0,0)),(30.02,(-PI,0,0)),(30.42,(-PI,0,0)),(C_[14],(0,0,0)),(32.70,(0,0,0))]); snd("wood_heavy",30.02,1.1,pitch=.8); snd("cloth",29.45,.5)
for i in range(2): visible(cheese("wp",(A_+(-.44 if i==0 else .46),.30,TZ+.113),"rind2" if i else "rind3",0,.20,.22),CLEAN)
BYT=.52; T=C_[12]; [stance(BA,t,A_,BYT,0,PI,l) for t,l in((T,.22),(28.5,.26),(28.8,.20),(29.2,.24),(C_[13],.16),(29.5,.24),(29.75,.08),(30.02,.24),(30.42,.18))]
CLO=box("clo",(0,0,0),(.15,.12,.035),"rag",.014); visible(CLO,CLEAN); wp=[(T+i*.145,(A_+.13*math.cos(i*1.35),.0+.10*math.sin(i*1.35),TZ+.262)) for i in range(9)]; lk(CLO,wp); rk(CLO,[(t,(0,0,i*.4)) for i,(t,p) in enumerate(wp)]); reach(BA,"L",[(t,(p[0],p[1]+.02,p[2]+.045)) for t,p in wp]); reach(BA,"R",[(T,(A_-.25,.10,TZ+.16)),(29.2,(A_-.25,.10,TZ+.16))]); [snd("cloth",T+.12+i*.29,.8) for i in range(4)]; snd("squish",28.6,.3,pitch=1.3)
wt=[(C_[13],0),(29.50,0),(29.62,.15),(29.75,.24),(29.88,.15),(30.02,0),(30.42,0)]
for k,s in(("L",1),("R",-1)): reach(BA,k,[(t,(A_+s*.265,.06,TZ+.12+h)) for t,h in wt])
look(BA,[(T,(-.35,0,0)),(29.2,(-.35,0,.1)),(C_[13],(-.3,0,0)),(29.75,(-.05,0,0)),(30.42,(-.3,0,0)),(C_[14],(.35,.3,0)),(30.95,(.45,.85,0)),(31.5,(.45,.85,0)),(32.6,(.45,.80,0))])
# hammer: the ear comes to the cheese
T=C_[14]; BXH=A_-.22; [stance(BA,t,BXH,.56,0,PI-.10,l) for t,l in((T,.70),(30.95,.92),(31.5,.92),(32.3,.95),(32.7,.90))]
HMR=empty("HMR"); parent([cyl("hs",(0,0,.10),.014,.25,"walnut",n=14),cyl("hh",(0,0,.225),.024,.095,"steel",rot=(0,PI/2,0),n=20)],HMR); visible(HMR,HAM)
hits=(31.14,31.42,31.98); K=[(T,1)]+[z for h in hits for z in((h-.13,1),(h,0),(h+.09,.6))]+[(32.7,.8)]
hx=lambda u:(A_+.36,-.06,TZ+.289+.03*u); lk(HMR,[(t,hx(u)) for t,u in K]); rk(HMR,[(t,(0,-PI/2+.62*u,0)) for t,u in K]); reach(BA,"L",[(t,(hx(u)[0]+.02,hx(u)[1]+.02,hx(u)[2]+.0)) for t,u in K]); reach(BA,"R",[(T,(A_-.40,.08,TZ+.05)),(32.7,(A_-.40,.08,TZ+.05))])
for h in hits: snd("wood_light",h,1.3,pitch=.75)
# WORK: he sits on two wheels and can't any more
T=C_[15]; [visible(cheese("ws",(A_+x,y,z*.225+.113),m,rot_=(0,0,a)),WORK) for x,y,z,m,a in((-.02,.42,0,"rind",0),(-.01,.42,1,"rind2",1),(.58,.75,0,"rind3",0),(.58,.75,1,"rind",0),(.57,.75,2,"rind",0),(.58,.75,3,"rind2",0),(-.60,.85,0,"rind",0),(-.60,.85,1,"rind3",0),(-.60,.85,2,"rind2",0))]
r=BA["root"]
for t,z,l in((T,-.27,.10),(33.1,-.29,.20),(33.6,-.27,.10),(34.2,-.29,.18)):
    r.location=(A_-.02,.40+.0,z); r.rotation_euler=(-l,0,PI); [r.keyframe_insert(p,frame=fr(t)) for p in("location","rotation_euler")]
    for k,s in(("L",-1),("R",1)): BA["hip"+k].rotation_euler=(1.42+l,-s*.16,0); BA["kn"+k].rotation_euler=(-1.36,0,0); [BA[q+k].keyframe_insert("rotation_euler",frame=fr(t)) for q in("hip","kn")]
ar(BA,"R",[(T,(.06,.20,1.74)),(T+.3,(-.10,.19,1.76)),(33.35,(.10,.19,1.74)),(33.6,(.30,.36,1.15)),(34.2,(.28,.38,1.05))]); ar(BA,"L",[(T,(-.16,.40,1.00)),(34.2,(-.16,.40,1.00))]); look(BA,[(T,(.10,0,0)),(33.3,(.12,0,.1)),(33.6,(-.40,0,0)),(34.2,(-.45,0,0))]); snd("breath",T+.15,1.0,pitch=.7); snd("cloth",T+.1,.6); snd("breath",33.65,.8,pitch=.65)
sw=ball("swt",(0,0,0),.016,"sweat",(1,1,1.4),10); lk(sw,[(33.35,(A_+.12,.22,1.33)),(33.80,(A_+.18,.12,.03))],"QUAD"); visible(sw,[(33.35,33.80)]); lk(BR,[(T,(A_+.33,.25,.92)),(34.2,(A_+.33,.25,.92))]); rk(BR,[(T,(.30,.05,0)),(34.2,(.30,.05,0))])
# MORE: a wheel on a stool, darker and darker, the money next to it grows
visible(box("st",(A_-.20,.10,.50),(.62,.56,.06),"walnut",.015),MORE); visible(boxes("stl",[(A_-.20+a*.24,.10+b*.21,.235,.055,.055,.47,0) for a in(-1,1) for b in(-1,1)],["walnut"],.006),MORE); visible(box("s2",(A_+.37,.10,.50),(.36,.40,.06),"walnut",.015),MORE); visible(boxes("s2l",[(A_+.37+a*.13,.10+b*.15,.235,.045,.045,.47,0) for a in(-1,1) for b in(-1,1)],["walnut"],.006),MORE)
WA=cheese("WA",(A_-.20,.06,.53+.265),"rage",0,.26,.25); WA.rotation_euler=(PI/2,0,0); visible(WA,MORE); T=C_[18]; colkey("rage",[(T,(1.0,.78,.38)),(39.35,(1.0,.72,.30)),(40.9,(.78,.27,.015)),(41.4,(.74,.24,.012))]); keys(WA,"scale",[(T,(1,1,1)),(40.25,(1,1,1)),(40.42,(1.05,1.05,1.05)),(40.6,(1,1,1))])
for i in range(16):
    z=.53+.022+(i//1)*.0415; t=39.45+i*.092; o=inst("mb",GB,(0,0,0),R.uniform(-.08,.08),1.35); zz=.53+.029+i*.0565; lk(o,[(t-.30,(A_+.37,.08,zz+1.5)),(t,(A_+.37,.08,zz))],"QUAD") if t-.30>T else lk(o,[(T,(A_+.37,.08,zz))]); visible(o,[(max(T,t-.30),C_[19])]); snd("paper_money",max(t,T+.02),.35+.02*i,pitch=1+.02*i)
M3,M3H=mouse("M3",1.3); visible(M3,MORE); M3.location=(A_-.20,.06,.53+.53); M3.rotation_euler[2]=0; rk(M3H,[(T,(0,0,-.6)),(39.9,(0,0,-.7)),(40.4,(.3,0,-.8)),(41.4,(.4,0,-.8))])

# ========== TOWN SQUARE WITH BANK ==========
Z=PX; paving("pp",Z-9,Z+9,-7,30,.9,.62,["slab0","slab2","conc0","conc1"],off=.5); BY=4.2
def casa(x,y,w,h,m,nx,nz,ground_=True):
    box("ca",(Z+x,y+2,h/2),(w,4,h),m,.02); L=[]
    for i in range(nx):
        for k in range(nz):
            cx=Z+x+(i-(nx-1)/2)*w/nx; cz=(3.9 if ground_ else 1.6)+k*2.1
            L+=[(cx,y-.03,cz,.74,.08,1.22,0),(cx,y-.05,cz,.62,.08,1.10,1),(cx,y-.09,cz,.04,.04,1.1,0),(cx,y-.09,cz+.15,.62,.04,.04,0)]+[(cx+s*.58,y-.07,cz,.40,.05,1.22,2) for s in(-1,1)]+[(cx+s*.58,y-.10,cz-.52+.13*j,.34,.03,.05,3) for s in(-1,1) for j in range(9)]
    boxes("cw",L,["frame","glass","shut","leaf"],.004); box("cr",(Z+x,y+1.8,h+.12),(w+.5,4.6,.24),"rtil",.04); boxes("cb",[(Z+x,y-.05,h-.10,w,.14,.16,0),(Z+x,y-.05,3.0,w,.10,.12,0),(Z+x,y-.04,.30,w,.10,.60,0)],["stn2"],.01)
casa(0,BY,6.4,7.4,"och",3,2); casa(-6.2,BY+.5,5.8,6.6,"ros",3,1); casa(6.2,BY+.3,5.8,8.6,"crm",3,2)
# the door of the bank
boxes("bd",[(Z+s*1.18,BY-.22,1.45,.46,.44,2.9,0) for s in(-1,1)]+[(Z,BY-.22,3.10,3.3,.56,.46,0),(Z,BY-.24,3.40,3.6,.66,.16,1)]+[(Z+s*1.18,BY-.24,q,.58,.56,.16,1) for s in(-1,1) for q in(.08,2.80)],["stn","stn2"],.02); visible(box("bdk",(Z,BY-.02,1.4),(1.9,.10,2.8),"hol" if "hol" in M else "ink",0),TOWN); box("bnp",(Z,BY-.52,3.10),(1.9,.05,.44),"dkin_",.01); text3d("bn","BANK",(Z,BY-.56,2.955),.42,"gold",.03)
box("bgl",(Z,BY-.08,2.55),(1.86,.05,.36),"glw",0); BDR=[]
for s in(-1,1):
    e=empty("bdr",(Z+s*.92,BY-.12,0)); parent([box("w",(-s*.45,0,1.18),(.88,.06,2.34),"walnut",.012)]+[box("w2",(-s*.45,-.035,z),(.60,.03,h),"dkw",.02) for z,h in((.62,.75),(1.65,.95))]+[ball("k",(-s*.80,-.07,1.15),.04,"brass",seg=12)],e); BDR.append(e)
    rk(e,[(C_[3],(0,0,-s*-1.75)),(C_[9],(0,0,0)),(21.62,(0,0,0)),(21.95,(0,0,s*1.75)),(23.0,(0,0,s*1.75))])
cyl("fo",(Z+4.0,2.6,.3),.9,.6,"stn",n=40); cyl("fo2",(Z+4.0,2.6,.62),.95,.08,"stn2",n=40)
for x,y in((-3.5,3.7),(3.45,3.9)): cyl("pt",(Z+x,y,.28),.24,.56,"pot",.32,n=28); ball("pf",(Z+x,y,.95),.42,"foli",(1,1,1.1),20)
SUNS=[]; light("SUN","psun",(-5,-6,6),(0,0,0),3.6,(1,.88,.70),TOWN,angle=.06)
# WANT: wheels roll into the bank, one after the other; a passer-by scratches her head
T=C_[3]
for i in range(9):
    o=cheese("rw%d"%i,(0,0,0),("rind","rind3","rind2")[i%3],0,.30,.26); x0=2.6+i*.95
    def pth(d):   # distance along: comes from the right, turns into the door
        return None
    PTS=[(Z+9.5,-.55),(Z+6,-.62),(Z+3,-.55),(Z+1.2,-.15),(Z+.35,1.1),(Z+.05,2.6),(Z,3.9),(Z,5.6)]
    CP=crom([(*p,0) for p in PTS],14); S_=[0]
    for a,b in zip(CP,CP[1:]): S_.append(S_[-1]+math.dist(a,b))
    prev=None
    for f in range(fr(T),fr(C_[4])+1):
        s=min(S_[-1]-.01,max(0.01,11.2-i*1.02+(f-fr(T))/FPS*2.3)); j=next(j for j in range(len(S_)-1) if s<=S_[j+1]); w=(s-S_[j])/(S_[j+1]-S_[j]); a,b=Vector(CP[j]),Vector(CP[j+1]); p=a.lerp(b,w); d=(b-a).normalized(); up=Vector((0,0,1)); R_=Matrix((d,up,d.cross(up))).transposed()@Matrix.Rotation(-s/.30,3,"Z"); eu=R_.to_euler("XYZ",prev) if prev else R_.to_euler("XYZ"); prev=eu; o.location=(p.x,p.y,.305); o.rotation_euler=eu; o.keyframe_insert("location",frame=f); o.keyframe_insert("rotation_euler",frame=f)
    lin(o); visible(o,WANT)
    if i<5: snd("stone",T+.1+i*.42,.8,pitch=.55)
PB=person("PB","ochr","jean",hair="hair",mus=False); show(PB,WANT,frown=WANT,smile=[]); stance(PB,T,Z-.72,.9,0,-.85,0); stance(PB,9.8,Z-.72,.9,0,-.70,0); look(PB,[(T,(0,0,-.5)),(8.4,(0,0,-.1)),(8.9,(0,.2,.1)),(9.8,(0,.25,.2))]); ar(PB,"R",[(T,(.28,.10,.95)),(8.1,(.24,.06,1.72)),(8.35,(.16,.04,1.80)),(8.55,(.24,.05,1.74)),(8.75,(.16,.04,1.80)),(8.95,(.24,.05,1.74)),(9.15,(.16,.04,1.80)),(9.8,(.22,.05,1.76))]); snd("cloth",8.1,.4)
# CASH: the farmer comes out with the money
FA=person("FA","farms","jean",hat="fedora",hm="straw",mus=True,hair="hair2"); parent([chest([(.98,-.115,.115),(1.15,-.105,.105),(1.30,-.095,.095)],"jean",.012)]+[chest([(1.29,s*.085-.014,s*.085+.014),(1.40,s*.085-.014,s*.085+.014)],"jean",.014) for s in(-1,1)],FA["root"])
show(FA,FARM+LOT+YEAR+COWS+COUNT+CASH+OLD+CANT,smile=[(C_[4],11.45),(C_[5],14.75)]+YEAR+COUNT+CASH,frown=[(11.45,C_[5]),(14.75,C_[6])]+COWS+OLD+CANT)
T=C_[9]; walk(FA,T,23.0,(Z+.0,4.9),(Z+.10,.55),step="step_stone",vol=.7,arms=False); snd("door_open",21.66,1.0); 
HMN=[]
for k,s in(("L",-1),("R",1)): ar(FA,k,[(T,(s*.30,.30,1.40)),(22.0,(s*.34,.30,1.52)),(22.25,(s*.42,.24,1.72)),(22.45,(s*.40,.26,1.62)),(22.65,(s*.42,.24,1.74)),(22.85,(s*.40,.26,1.62)),(23.0,(s*.42,.24,1.70))])
for k,s in(("L",-1),("R",1)):
    for i in range(5): n_=note("nf%s%d"%(k,i)); n_.parent=FA["el"+k]; a=(i-2)*.34; n_.scale=(1.7,1.7,1.7); n_.location=(.17*math.sin(a),.035+.006*i,-.31-.17*math.cos(a)); n_.rotation_euler=(PI/2,PI/2+a if False else PI/2-a,0); visible(n_,CASH)
look(FA,[(T,(.1,0,0)),(22.3,(.15,.12,.1)),(22.7,(.15,-.12,-.1)),(23.0,(.15,.1,0))]); snd("paper_money",22.2,.8); snd("paper_money",22.6,.6)

# ========== FARM ==========
X=FX
from mathutils import noise
def ground(x0,x1,y0,y1,n,h,m,name):
    nx,ny=int((x1-x0)/n),int((y1-y0)/n); v=[(X+x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,h(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny)) for j in range(ny+1) for i in range(nx+1)]; f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]; return mesh_(name,v,f,m)
ground(-16,16,-9,9,.4,lambda x,y:-.03+.03*noise.noise((x*.8,y*.8,0)),"grass","gg"); box("yd",(X,1.6,-.04),(7.0,5.6,.10),"dirt",.04)
ground(-60,60,9,34,1.2,lambda x,y:-.03+max(0,(y-12)/20)*(1.6+1.5*noise.noise((x*.09,.3,2))),"hil1","h1"); ground(-90,90,30,70,2.5,lambda x,y:max(0,min(1,(y-30)/18))*(6+6*noise.noise((x*.05,.9,5))),"hil2","h2")
v=[];f=[]; q=random.Random(5)
for i in range(7000):
    x=q.uniform(-9,9); y=q.uniform(-5,9)
    if abs(x)<3.55 and -1.25<y<4.45: continue
    b=len(v); h=q.uniform(.06,.16); a=q.uniform(0,3.1); c_,s_=math.cos(a)*.010,math.sin(a)*.010; v+=[(X+x-c_,y-s_,-.03),(X+x+c_,y+s_,-.03),(X+x+q.uniform(-.05,.05),y,h)]; f.append((b,b+1,b+2))
mesh_("gp",v,f,"blade")
# farmhouse with stable
box("fh",(X-2.4,8.2,2.3),(6.4,5,4.6),"och",.03); 
def gable(x,y,w,d,h,gh,m,rm):
    v=[(X+x-w/2,y,h),(X+x+w/2,y,h),(X+x,y,h+gh),(X+x-w/2,y+d,h),(X+x+w/2,y+d,h),(X+x,y+d,h+gh)]; o=mesh_("gb",v,[(0,1,2),(5,4,3)],m); [setattr(p,"use_smooth",False) for p in o.data.polygons]; a=math.atan2(gh,w/2); LL=math.hypot(gh,w/2)+.5
    for s in(-1,1): box("rf",(X+x+s*(w/4+.12),y+d/2,h+gh/2+.02),(LL,d+.8,.16),rm,.03,rot=(0,s*a,0))
gable(-2.4,5.7,6.4,5,4.6,1.5,"och","rtil"); L=[]
for x,z in((-4.4,3.4),(-2.4,3.4),(-.4,3.4),(-4.4,1.5)): L+=[(X+x,5.68,z,.86,.10,1.16,0),(X+x,5.64,z,.72,.08,1.02,1),(X+x,5.59,z,.05,.05,1.02,0)]+[(X+x+s*.66,5.62,z,.44,.06,1.16,2) for s in(-1,1)]
boxes("fw",L+[(X-1.6,5.66,1.15,2.3,.12,2.3,3),(X-1.6,5.60,1.15,.06,.08,2.2,4)]+[(X-1.6+s*.55,5.59,z,1.0,.06,.12,4) for s in(-1,1) for z in(.4,1.9)],["frame","glass","shut","plv","dkv"],.006)
box("sta",(X+4.4,9.2,1.6),(5.0,4,3.2),"terr",.03); gable(4.4,7.2,5.0,4,3.2,1.2,"terr","rtil"); boxes("stw",[(X+4.4,7.17,1.2,1.7,.10,2.4,0)]+[(X+4.4+s*1.7,7.17,1.9,.7,.10,.6,1) for s in(-1,1)],["ink","glass"],.01)
for x,y,h in((-7.2,9,6.0),(-8.6,10.5,7),(7.9,10,6.4),(9.4,12,7.2),(1.2,13,6.6)): cyl("ct",(X+x,y,.4),.12,.9,"bark",n=12); lathe("cy",[(.05,.5),(.52,1.1),(.66,h*.35),(.46,h*.7),(.05,h)],"cyp",(X+x,y,0),n=20)
for i,(x,z,s) in enumerate(((-9,17,1.5),(6,20,1.9),(15,15,1.4),(-1,24,1.6))): e=empty("cl",(X+x,60,z)); parent([ball("c",(dx_*s,0,dz_*s),r_*s,"cloud",(1.3,.6,.8),16) for dx_,dz_,r_ in((0,0,1.5),(1.8,-.2,1.1),(-1.8,-.3,1.0),(.8,.6,1.1))],e); visible(e,YARD)
fe=[(X+x,4.7,.42,.09,.09,.95,0) for x in(3.6,5.0,6.4,7.8,-6.4,-7.8)]+[(X+5.7,4.66,z,4.5,.05,.10,0) for z in(.40,.74)]+[(X-7.1,4.66,z,1.6,.05,.10,0) for z in(.40,.74)]; boxes("fen",fe,["plk"],.008)
light("SUN","fsun",(-5,-6,6.2),(0,0,0),3.9,(1,.92,.76),YARD,angle=.05)
# table with the new wheel
TS=FARM+LOT+YEAR; TBX=X+.18; visible(box("ft",(TBX,.05,.80),(1.30,.72,.07),"oakx",.015),TS); visible(boxes("ftl",[(TBX+a*.56,.05+b*.28,.38,.08,.08,.78,0) for a in(-1,1) for b in(-1,1)]+[(TBX,.05,.66,1.12,.58,.10,0)],["oakx"],.008),TS); FT=.835
WN=cheese("WN",(TBX-.10,.0,FT+.265),"ryear",0,.26,.25,(PI/2,0,0)); visible(WN,TS); lk(WN,[(C_[4],(TBX-.10,0,FT+.265)),(17.5,(TBX-.10,0,FT+.265))]); keys(WN,"scale",[(C_[4],(1,1,1)),(10.52,(1,1,1)),(10.6,(1.05,1.05,1)),(10.72,(1,1,1))])
FYY=.74; T=C_[4]; [stance(FA,t,X-.02,FYY,z,PI,l) for t,z,l in((T,0,.02),(10.5,0,.12),(10.9,0,.05),(11.5,0,0),(11.85,0,.14),(12.38,0,.16))]
reach(FA,"R",[(T,(X-.42,.30,1.35)),(10.35,(X-.30,.12,1.45)),(10.55,(X-.10,.08,FT+.57)),(10.72,(X-.12,.08,FT+.62)),(10.88,(X-.10,.08,FT+.57)),(11.45,(X-.10,.08,FT+.58)),(11.8,(X-.33,.42,1.80)),(12.38,(X-.33,.42,1.78))]); reach(FA,"L",[(T,(X+.40,.42,.92)),(11.45,(X+.40,.42,.92)),(11.85,(X+.40,.20,FT+.05)),(12.38,(X+.40,.20,FT+.05))]); look(FA,[(T,(0,0,.1)),(10.5,(-.25,0,0)),(11.4,(-.1,0,0)),(11.8,(-.22,0,-.15)),(12.38,(-.18,0,.15))]); snd("wood_light",10.55,.9,pitch=.7); snd("wood_light",10.88,.8,pitch=.7); snd("bird",10.05,.4); snd("breath",11.75,.6,pitch=.8)
# LOT: money rains on the table, then it goes up again. Not today.
T=C_[5]; [stance(FA,t,X-.02,FYY,z,PI,l) for t,z,l in((T,0,.05),(13.5,0,-.02),(13.75,.05,-.05),(13.95,0,-.02),(14.6,0,.02),(15.0,.0,-.10),(15.86,0,-.10))]
PL=[(.33,-.10,0),(.33,.06,0),(.53,-.08,0),(.53,.08,0),(.36,-.02,1),(.52,.0,1),(.43,-.02,2)]+[(-.44,-.08,0),(-.44,.07,0),(-.43,0,1)]
for i,(x,y,l) in enumerate(PL):
    t=13.40+i*.075; o=inst("lm",GB,(0,0,0),R.uniform(-.15,.15),1.25); zz=FT+.027+l*.053; u=14.78+(len(PL)-i)*.035; lk(o,[(t-.32,(TBX+x-.03,y-.05,2.85)),(t,(TBX+x-.03,y-.05,zz)),(u,(TBX+x-.03,y-.05,zz)),(u+.55,(TBX+x-.03,y-.05,3.1))],"QUAD"); visible(o,[(t-.32,u+.56)]); snd("paper_money",t,.7); 
    if i%3==0: snd("paper",u+.05,.6)
h_=[(T,(.42,.36,1.0)),(13.4,(.42,.36,1.0)),(13.7,(.50,.30,1.72)),(14.55,(.48,.32,1.66)),(14.75,(.44,.40,1.40)),(15.15,(.34,.44,1.86)),(15.35,(.30,.46,1.82)),(15.55,(.34,.44,1.90)),(15.86,(.34,.44,1.86))]
for k,s in(("L",-1),("R",1)): ar(FA,k,[(t,(s*p[0],p[1],p[2])) for t,p in h_])
look(FA,[(T,(-.2,0,0)),(13.3,(.25,0,0)),(13.8,(-.1,0,0)),(14.6,(-.15,0,0)),(15.0,(.35,0,0)),(15.86,(.50,0,0))]); snd("cloth",15.0,.5)
# YEAR: a calendar loses its leaves, the wheel gets its colour
T=C_[6]; CAL=empty("CAL",(TBX+.40,-.10,FT)); parent([box("cs",(0,.03,.20),(.34,.03,.40),"walnut",.01,rot=(-.12,0,0)),box("cb",(0,-.005,.19),(.28,.014,.32),"pap2",.003,rot=(-.12,0,0)),box("ct",(0,-.015,.345),(.29,.02,.055),"cap_",.004,rot=(-.12,0,0))]+[box("cg",(-.095+.0475*(i%5),-.018+.0055*(i//5),.255-.045*(i//5)),(.026,.004,.026),"inkg",0,rot=(-.12,0,0)) for i in range(20)],CAL); visible(CAL,YEAR)
for i in range(12):
    e=empty("cp"); parent([box("p",(0,0,0),(.28,.003,.27),"papr",0),box("pr",(0,-.002,.110),(.28,.003,.05),"cap_",0)]+[box("pg",(-.095+.0475*(k%5),-.003,.055-.045*(k//5)),(.026,.002,.026),"inkg",0) for k in range(20)],e); t=16.02+i*.105; a=(TBX+.40,-.135-.0008*(12-i),FT+.185); q=random.Random(i); s=q.uniform(-.25,.35)
    lk(e,[(T,a),(t,a),(t+.12,(a[0]+.05,a[1]-.10,a[2]+.10)),(t+.35,(a[0]+.35+s,a[1]-.35,a[2]+.35+q.uniform(-.1,.2))),(t+.62,(a[0]+1.1+s,a[1]-.5,a[2]+.25+q.uniform(-.2,.3)))]); rk(e,[(T,(-.12,0,0)),(t,(-.12,0,0)),(t+.12,(-.7,.1,.2)),(t+.35,(-1.6,.6,.8)),(t+.62,(-2.6,1.2,1.6))]); visible(e,[(T,min(C_[7],t+.62))]); snd("page",t,.55)
colkey("ryear",[(C_[4],(1.0,.70,.24)),(16.1,(1.0,.70,.24)),(17.4,(.93,.42,.035)),(17.5,(.93,.42,.035))])
stance(FA,T,X-.02,FYY+.05,0,PI,.02); stance(FA,17.5,X-.02,FYY+.05,0,PI,.05); reach(FA,"L",[(T,(X+.20,.30,1.30)),(17.5,(X+.20,.30,1.30))]); reach(FA,"R",[(T,(X-.10,.30,1.22))]+[(16.1+i*.17,(X-.10+.05*(i%2),.24,1.22+.05*(i%2))) for i in range(9)]); look(FA,[(T,(-.1,0,-.4)),(16.8,(-.1,.1,-.4)),(17.5,(-.1,.25,-.3))])
# COWS: three of them look at him, the bowls are empty
T=C_[7]; CWS=[cow("c0",X-.62,2.25,.10),cow("c1",X+.36,2.65,0),cow("c2",X+1.32,2.20,-.12)]; [visible(c["e"],COWS) for c in CWS]
BWL=lathe("bw",[(.10,0),(.17,.02),(.235,.14),(.24,.155),(.222,.150),(.16,.035),(.01,.028)],"steel",n=40).data; 
for i,(x,y) in enumerate(((-.70,.62),(.32,.86),(1.16,.60))):
    o=inst("bo%d"%i,BWL,(X+x,y,.012),0,1.0); visible(o,COWS); b0=(X+x,y,.012); tt=(18.10,18.42,18.72)[i]; lk(o,[(T,b0),(tt,b0),(tt+.10,(b0[0],b0[1]-.10,.03)),(tt+.22,(b0[0],b0[1]-.14,.012)),(19.6,(b0[0],b0[1]-.14,.012))]); rk(o,[(T,(0,0,0)),(tt,(0,0,0)),(tt+.1,(.25,0,0)),(tt+.22,(0,0,0))]); snd("pot",tt+.02,.7,pitch=.9+.12*i)
[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name=="bw" or o.name.startswith("bw.") and o.data==BWL and not o.name.startswith("bo")]
for i,c in enumerate(CWS):
    tt=(18.10,18.42,18.72)[i]; H=c["H"]; h0=(.10,0,(.10,0,-.12)[i]); dn=(1.05,0,0) 
    rk(H,[(T,h0),(tt-.22,(.45,0,h0[2])),(tt,(.62,0,h0[2])),(tt+.30,(.20,0,h0[2])),(tt+.55,(-.05,(.0,.22,-.2)[i],h0[2])),(19.6,(-.05,(.0,.25,-.22)[i],h0[2]))]); rk(c["J"],[(T,(0,0,0)),(18.95+i*.07,(0,0,0)),(19.12+i*.07,(.40,0,0)),(19.45,(.35,0,0)),(19.6,(.1,0,0))]); rk(c["T"],[(T+k*.3,(0,.35*(1 if (k+i)%2 else -1),0)) for k in range(8)])
snd("cow",18.95,1.5); stance(FA,T,X-.72,-.42,0,-.35,0); [stance(FA,t,X-.72,-.42,0,-.35,l) for t,l in((18.3,0),(18.7,-.05),(19.0,-.10),(19.6,-.08))]; 
for k,s in(("L",-1),("R",1)): ar(FA,k,[(T,(s*.30,.08,.86)),(18.75,(s*.30,.10,.88)),(19.05,(s*.50,.26,1.16)),(19.25,(s*.52,.26,1.22)),(19.6,(s*.50,.26,1.16))])
look(FA,[(T,(-.05,0,.2)),(18.3,(-.05,0,-.35)),(18.9,(-.05,0,.05)),(19.6,(0,.12,.05))])
# TRACTOR
bump(m_("tred",(.80,.035,.02),.28,Coat_Weight=.6),30,.10,.003); m_("tyel",(.95,.62,.04),.4)
TR=empty("TR",(X+.42,1.35,0)); TB=empty("TB",(0,0,0)); TB.parent=TR
parent([box("h",(-.72,0,.98),(1.25,.56,.52),"tred",.09,5),box("g",(-1.36,0,.95),(.05,.44,.40),"iron",.02),box("ch",(-.40,0,.62),(1.9,.34,.22),"iron",.03),box("bk",(.42,0,.86),(.66,.60,.42),"tred",.06,4),box("se",(.42,0,1.16),(.40,.42,.09),"boot",.04,4),box("sb",(.63,0,1.36),(.08,.42,.36),"boot",.035,4,rot=(0,.15,0)),cyl("sc",(-.10,0,1.30),.018,.46,"iron",rot=(0,-.55,0),n=12),curve("sw",[(-.24+.17*math.cos(a)*.52,.17*math.sin(a),1.50+.17*math.cos(a)*.85) for a in[2*PI*k/28 for k in range(28)]],.016,"boot",True),cyl("ex",(-.78,.16,1.52),.030,.62,"iron",n=16),cyl("ex2",(-.78,.16,1.84),.040,.10,"iron",n=16)]+[ball("hl",(-1.37,s*.17,1.10),.065,"lampf",(.5,1,1),14) for s in(-1,1)]+[box("mg",(.42,s*.52,1.27),(1.05,.34,.06),"tred",.025) for s in(-1,1)]+[box("mg2",(-.12,s*.52,1.06),(.06,.34,.44),"tred",.02,rot=(0,.28,0)) for s in(-1,1)],TB)
def twheel(name,r,w,x,y,rim):
    e=empty(name,(x,y,r)); n=16; parent([cyl("t",(0,0,0),r*.95,w,"tyr",rot=(PI/2,0,0),n=48,bev=.03),cyl("r",(0,0,0),r*.56,w+.03,rim,rot=(PI/2,0,0),n=36,bev=.01),cyl("r2",(0,0,0),r*.20,w+.07,"tred",rot=(PI/2,0,0),n=24,bev=.01)]+[box("l",(r*.96*math.cos(a),0,r*.96*math.sin(a)),(.05,w*.98,.07),"tyr",.01,rot=(0,-a,0)) for a in[2*PI*k/n for k in range(n)]],e); return e
RW=[twheel("rw",.62,.28,.42,s*.52,"tyel") for s in(-1,1)]; FW=[twheel("fw",.34,.18,-1.05,s*.40,"tyel") for s in(-1,1)]; parent(RW+FW,TR); visible(TR,TRAC+OLD)
T=C_[16]; t2=C_[17]
keys(TB,"location",[(T+i*.085,(0,0,.012*(i%2))) for i in range(24)]+[(t2,(0,0,0))]); snd("engine",T+.02,1.1,dur=1.85)
rk(TB,[(T,(0,0,0)),(t2,(0,0,0)),(37.18,(0,0,0)),(37.42,(0,-.16,0)),(37.52,(0,-.12,0)),(37.62,(0,-.15,0)),(39.0,(0,-.15,0))])
TB.location=(0,0,0); lk(FW[0],[(T,(-1.05,-.40,.34)),(t2,(-1.05,-.40,.34)),(36.95,(-1.05,-.40,.34)),(37.10,(-1.05,-.62,.34)),(37.75,(-1.18,-1.45,.34)),(38.05,(-1.14,-1.62,.09)),(39.0,(-1.14,-1.62,.09))]); rk(FW[0],[(T,(0,0,0)),(36.95,(0,0,0)),(37.10,(0,.2,.1)),(37.75,(.25,-2.2,.7)),(38.05,(PI/2-.0,-2.6,.7)),(39.0,(PI/2,-2.6,.7))]); snd("metal_heavy",36.95,1.0,pitch=.7); snd("metal_plate_heavy",37.42,1.2,pitch=.6); snd("thud",38.03,1.0)
colkey("tred",[(T,(.80,.035,.02)),(36.35,(.80,.035,.02)),(38.0,(.23,.075,.022)),(39.0,(.23,.075,.022))]); colkey("tred",[(T,.28),(36.35,.28),(38,.9)],"Roughness"); colkey("tred",[(T,.6),(36.35,.6),(38,0.)],"Coat Weight"); colkey("tyel",[(T,(.95,.62,.04)),(36.35,(.95,.62,.04)),(38,(.30,.15,.05))])
for i in range(9):
    o=ball("sm",(0,0,0),.10,"smk",seg=14); t=(T+.05+i*.21) if i<8 else 36.6; b=(X+.42-.78,1.51,1.95); en=C_[17] if t<C_[17] else C_[18]; lk(o,[(t,b),(t+.45,(b[0]+.10,b[1],b[2]+.45)),(t+1.0,(b[0]+.35,b[1],b[2]+1.1))]); sk(o,[(t,.25),(t+.45,1.1),(t+1.0,2.2)]); visible(o,[(t,min(t+.98,en))])
stance(BA,T,X-1.18,.10,0,PI-.40,0); stance(BA,36.1,X-1.18,.10,0,PI-.45,0); ar(BA,"L",[(T,(-.30,.20,1.00)),(34.75,(-.30,.20,1.00)),(35.05,(-.50,-.05,1.36)),(35.3,(-.52,-.03,1.42)),(35.5,(-.50,-.05,1.36)),(36.1,(-.52,-.03,1.40))]); ar(BA,"R",[(T,(.28,.12,.90)),(36.1,(.28,.14,.92))]); look(BA,[(T,(0,0,-.1)),(35.0,(0,.12,.35)),(35.5,(.1,.12,.1)),(36.1,(.05,.18,0))]); snd("cloth",34.9,.4)
# OLD: the money next to the tractor gets less
for i in range(11):
    o=inst("om",GB,(0,0,0),R.uniform(-.08,.08),1.6); x,y=X+.98,-.10; zz=.62+.034+i*.067; tt=36.62+(10-i)*.175; a=(x,y,zz)
    if i<2: o.location=a; visible(o,OLD); continue
    lk(o,[(t2,a),(tt,a),(tt+.22,(x+.12,y-.05,zz+.35)),(tt+.55,(x+1.1,y-.2,zz+.8))]); rk(o,[(t2,(0,0,.05)),(tt,(0,0,.05)),(tt+.22,(.4,.3,.5)),(tt+.55,(1.2,1.0,1.6))]); visible(o,[(t2,min(C_[18],tt+.55))]); snd("paper",tt,.45)
visible(box("ob",(X+.98,-.10,.31),(.52,.46,.62),"plk",.012),OLD); visible(boxes("ob2",[(X+.98,-.345,z,.52,.03,.05,0) for z in(.10,.31,.52)],["oakx"],.004),OLD)
stance(FA,t2,X-1.22,.55,0,PI-.85,0); [stance(FA,t,X-1.22,.55,0,PI-.85,l) for t,l in((37.1,0),(37.4,-.10),(37.8,-.04),(39.0,.10))]
for k,s in(("L",-1),("R",1)): ar(FA,k,[(t2,(s*.30,.10,.88)),(37.1,(s*.30,.10,.88)),(37.35,(s*.17,.17,1.66)),(39.0,(s*.17,.17,1.64))])
look(FA,[(t2,(-.1,0,-.2)),(37.1,(-.1,0,-.2)),(37.5,(0,0,-.3)),(39.0,(-.25,0,-.2))])

# ========== BANK COUNTER ==========
def roomC(x,wall,wains,floor=("til0","til1","til2")):
    box("rw",(x,1.75,2.2),(7,.12,4.4),wall,0); boxes("rws",[(x-3+i*.62,1.68,.55,.56,.05,.86,0) for i in range(11)]+[(x,1.66,1.05,7,.09,.08,0),(x,1.66,.06,7,.09,.12,0)],[wains],.01); paving("rf",x-3.4,x+3.4,-4.6,11,.62,.62,list(floor),off=0)
def clock(x,z,h=.45,m=.0): cyl("ck",(x,1.66,z),.27,.06,"walnut",rot=(PI/2,0,0)); cyl("ck2",(x,1.625,z),.235,.02,"signw",rot=(PI/2,0,0),bev=0); box("ch1",(x+.05*math.sin(h),1.61,z+.05*math.cos(h)),(.018,.008,.13),"ink",0,rot=(0,h,0)); box("ch2",(x+.08*math.sin(m),1.605,z+.08*math.cos(m)),(.012,.008,.19),"ink",0,rot=(0,m,0))
Y_=CX; roomC(Y_,"wgr","dkw"); clock(Y_,2.45,1.2,2.6)
for x in(-1.25,1.25):   # small racks with cheese also here
    visible(inst("cbk",BV,(Y_+x,1.42,.0),-PI/2,.80),DESK)
box("cd",(Y_,.10,.98),(.98,.90,.09),"walnut",.02); boxes("cd2",[(Y_,.10,.47,.80,.74,.94,0)],["dkw"],.01); boxes("cd3",[(Y_+s*.19,-.285,.48,.32,.04,.72,0) for s in(-1,1)],["walnut"],.015); CT=1.025
inlight("ci",Y_,DESK,150,(1,.86,.66),55,(.70,.82,1)); lampc("clm",Y_+.0,.55,2.9,DESK,16)
T=C_[8]; WC=cheese("WC",(0,0,0),"rind",0,.24,.225); visible(WC,DESK); wc=[(T,(Y_-.34,.06,CT+.115)),(20.0,(Y_-.34,.06,CT+.115)),(20.75,(Y_+.16,.10,CT+.115)),(21.5,(Y_+.16,.10,CT+.115))]; lk(WC,wc+[(C_[19],(Y_+.20,.16,CT+.115)),(42.7,(Y_+.20,.16,CT+.115))]); snd("wood_heavy",20.05,.5,pitch=.7); snd("stone",20.25,.6,pitch=.6)
stance(FA,T,Y_-.86,.10,0,-PI/2,.10); [stance(FA,t,Y_-.86,.10,0,-PI/2,l) for t,l in((20.0,.10),(20.7,.30),(21.0,.12),(21.5,.08))]
for k,dy in(("L",.24),("R",-.24)): reach(FA,k,[(t,(p[0]-.12,p[1]+dy*.8,p[2]+.01)) for t,p in wc[:3]]+[(21.05,(Y_-.36,.10+dy*.6,CT+.10)),(21.5,(Y_-.34,.10+dy*.6,CT+.10))])
look(FA,[(T,(-.15,0,0)),(20.7,(-.05,0,-.1)),(21.1,(-.3,0,-.15)),(21.5,(-.1,.1,-.4))])
stance(BA,T,Y_+.88,.12,0,PI/2,.05); [stance(BA,t,Y_+.88,.12,0,PI/2,l) for t,l in((20.4,.05),(20.85,.10),(21.15,.30),(21.5,.22))]
MS=empty("MS"); parent([inst("m",GB,(x_,y_,.026+l*.053),.03*i,1.25) for i,(x_,y_,l) in enumerate(((0,-.07,0),(0,.07,0),(0,-.07,1),(0,.07,1),(0,0,2)))],MS); visible(MS,COUNT); ms=[(T,(Y_+.36,-.23,CT)),(20.80,(Y_+.36,-.23,CT)),(21.15,(Y_-.16,-.23,CT)),(21.5,(Y_-.18,-.23,CT))]; lk(MS,ms); rk(MS,[(T,(0,0,PI/2)),(21.5,(0,0,PI/2))]); reach(BA,"L",[(t,(p[0]+.12,p[1],p[2]+.08)) for t,p in ms]); reach(BA,"R",[(T,(Y_+.46,.34,CT+.06)),(20.5,(Y_+.46,.34,CT+.06)),(20.8,(Y_+.40,.28,CT+.12)),(21.5,(Y_+.42,.28,CT+.12))]); look(BA,[(T,(-.2,0,0)),(20.8,(-.25,0,0)),(21.5,(-.1,0,.1))]); snd("paper_money",20.85,1.0); snd("wood_light",21.12,.6)
# CANT: empty pockets
T=C_[19]; stance(FA,T,Y_-.80,-.10,0,-PI/2-1.05,0); [stance(FA,t,Y_-.80,-.10,z,-PI/2-1.05,l) for t,z,l in((41.8,0,.05),(42.05,0,-.05),(42.7,0,-.03))]
for k,s in(("L",-1),("R",1)):
    PO=empty("po"+k,(s*.150,.085,.93)); parent([lathe("p",[(.012,0),(.040,-.03),(.050,-.10),(.035,-.15),(.005,-.16)],"sock",n=18,sy=.45)],PO); PO.parent=FA["root"]; PO.rotation_euler=(.40,-s*.35,0); sk(PO,[(T,.02),(41.80,.02),(41.98,1.75),(42.08,1.5),(42.7,1.5)]); visible(PO,[(41.80,C_[20])]); PO.location=(s*.105,.155,.93)
    ar(FA,k,[(T,(s*.20,.12,.86)),(41.80,(s*.20,.12,.86)),(41.98,(s*.32,.20,.92)),(42.20,(s*.50,.24,1.12)),(42.35,(s*.52,.24,1.18)),(42.7,(s*.50,.24,1.12))])
look(FA,[(T,(-.35,0,0)),(41.9,(-.3,0,0)),(42.2,(.02,.22,0)),(42.7,(.0,.25,0))]); snd("cloth",41.82,1.0); snd("cloth",42.15,.5)
stance(BA,T,Y_+.88,.12,0,PI/2+.35,.0); stance(BA,42.7,Y_+.88,.12,0,PI/2+.35,.05); 
for k in("L","R"): s=-1 if k=="L" else 1; ar(BA,k,[(T,(-s*.10,.27,1.18)),(42.7,(-s*.10,.27,1.18))])
look(BA,[(T,(-.1,0,.1)),(42.1,(-.12,0,0)),(42.35,(-.08,.12,.12)),(42.7,(-.08,.12,.12))])

# ========== CELL ==========
J_=JX; q=random.Random(9); L=[]
for j in range(17):
    x=-1.8-(.2 if j%2 else 0)
    while x<1.9: 
        if not(abs(x+.2-.55)<.42 and 8<=j<=11): L.append((J_+x+.2,1.5,.12+j*.22,.385,.12,.205,q.randrange(2)))
        x+=.40
boxes("jw",L,["brk","brk2"],.012); boxes("jwb",[(J_,1.58,1.7,4.2,.06,.0+1.2,0)] and [(J_,1.60,.85,4.4,.06,1.7,0),(J_,1.60,3.2,4.4,.06,1.2,0),(J_-1.05,1.60,2.2,2.3,.06,1.0,0),(J_+1.6,1.60,2.2,1.2,.06,1.0,0)],["brk2"],0); visible(box("jsk",(J_+.55,1.95,2.3),(1.6,.05,1.5),"sky_",0),HOST); boxes("jwr",[(J_+.55+i*.16,1.5,2.28,.035,.035,.95,0) for i in(-2,-1,0,1,2)],["barst"],.006)
paving("jf",J_-2.2,J_+2.2,-3,10,.55,.55,["brk","brk2"],off=.5); [box("js",(J_+s*1.75,-.2,1.9),(.12,3.6,3.8),"brk2",0) for s in(-1,1)]
box("jb",(J_,.42,.46),(1.10,.44,.08),"plk",.012); boxes("jbl",[(J_+s*.44,.42,.21,.09,.36,.42,0) for s in(-1,1)],["dkv"],.01)
T=C_[10]; WJ=cheese("WJ",(J_,.36,.50+.275),"rind",0,.27,.25,(PI/2,0,0)); visible(WJ,HOST)
PLQ=empty("PLQ",(J_,.225,.66)); parent([box("pq",(0,0,0),(.27,.012,.115),"signw",.004),text3d("pt","402 117",(0,-.010,-.028),.070,"ink",.002)],PLQ); visible(PLQ,HOST)
GA=empty("GA",(J_,-.30,0)); parent([cyl("g",((i+.5)*.30,0,1.35),.022,2.8,"barst",n=16) for i in range(-5,5)]+[box("gh",(0,0,z),(3.0,.05,.055),"barst",.01) for z in(.06,1.52,2.70)]+[box("gl",(.30,-.03,1.14),(.30,.03,.18),"vsd",.01)],GA)
lk(GA,[(T,(J_,-.30,2.42)),(23.85,(J_,-.30,2.42)),(24.12,(J_,-.30,0)),(24.18,(J_,-.30,.05)),(24.25,(J_,-.30,0)),(26,(J_,-.30,0))],"QUAD"); visible(GA,HOST); snd("gate",24.10,1.5); snd("metal_plate_heavy",24.12,1.2,pitch=.6)
LK=empty("LK"); LKS=curve("ls",[(-.038,0,0),(-.038,0,.055)]+[(.038*math.cos(a),0,.055+.038*math.sin(a)) for a in[PI-PI*k/12 for k in range(13)]]+[(.038,0,0)],.010,"steel"); parent([box("lb",(0,0,-.05),(.13,.05,.115),"brass",.014,4),cyl("lk",(0,-.026,-.045),.012,.006,"ink",rot=(PI/2,0,0),n=16,bev=0),box("lk2",(0,-.027,-.065),(.008,.005,.03),"ink",0),LKS],LK)
lk(LK,[(24.70,(J_+.30,-.75,2.4)),(25.02,(J_+.30,-.40,1.13)),(25.14,(J_+.30,-.395,1.10)),(26,(J_+.30,-.395,1.10))]); lk(LKS,[(24.70,(0,0,.05)),(25.05,(0,0,.05)),(25.14,(0,0,0))]); rk(LK,[(25.14,(0,0,0)),(25.24,(0,.30,0)),(25.4,(0,-.22,0)),(25.6,(0,.12,0)),(25.8,(0,0,0))]); visible(LK,[(24.70,C_[11])]); snd("latch",25.12,1.5)
M2,M2H=mouse("M2",1.7); visible(M2,HOST); lk(M2,[(T,(J_+.42,.34,.50)),(24.12,(J_+.42,.34,.50)),(24.24,(J_+.42,.34,.64)),(24.38,(J_+.42,.34,.50)),(26,(J_+.42,.34,.50))]); rk(M2,[(T,(0,0,-.1)),(26,(0,0,-.1))]); rk(M2H,[(T,(0,0,-.9)),(23.9,(0,0,-.9)),(24.12,(-.2,0,.2)),(24.9,(-.2,0,.2)),(25.15,(-.35,0,.3)),(25.5,(0,0,-.8)),(26,(0,0,-.8))])
light("AREA","jk",(J_+1.0,-3.0,3.2),(J_,.3,.8),75,(.80,.88,1),HOST,shape="DISK",size=1.2); light("SPOT","js",(J_+.75,3.2,4.4),(J_-.05,.2,.6),1100,(1,.86,.60),HOST,spot_size=.42,shadow_soft_size=.05); light("AREA","jf",(J_-1.4,-2.8,1.0),(J_,.3,.7),16,(1,.75,.5),HOST,shape="DISK",size=1.4)

# ========== STALL ==========
K_=MX; T=C_[20]; paving("mp",K_-5,K_+5,-5,22,.9,.62,["slab0","slab2","conc0","conc1"],off=.5)
box("mw",(K_,3.0,3),(12,.2,6.4),"ros",0); L=[]
for x in(-2.3,0,2.3): L+=[(K_+x,2.86,3.6,.80,.10,1.4,0),(K_+x,2.82,3.6,.66,.08,1.26,1)]+[(K_+x+s*.62,2.84,3.6,.42,.06,1.4,2) for s in(-1,1)]
boxes("mww",L+[(K_,2.88,.35,12,.08,.7,3)],["frame","glass","shut","stn2"],.006)
box("mt",(K_,.12,.86),(2.1,.80,.07),"oakx",.012); boxes("mt2",[(K_-1.0+.2*i,-.27,.43,.19,.03,.80,i%2) for i in range(11)],["awr","signw"],.004)
boxes("aw",[(K_-1.26+.28*i,.10,2.62,.28,1.7,.05,i%2) for i in range(10)],["awr","signw"],.004).rotation_euler[0]=0; boxes("aw2",[(K_-1.26+.28*i,-.76,2.50,.28,.04,.24,i%2) for i in range(10)],["awr","signw"],.01); [cyl("ap",(K_+s*1.2,y,1.3),.03,2.6,"signw",n=14) for s in(-1,1) for y in(-.62,.85)]
MT=.895; WM=cheese("WM",(0,0,0),"rind2",0,.26,.25); visible(WM,SELL); wm=[(T,(K_+.02,-.02,MT+.265)),(43.55,(K_+.02,-.02,MT+.265)),(43.75,(K_-.03,-.10,MT+.30)),(44.4,(K_-.50,-.42,MT+.30))]; lk(WM,wm); rk(WM,[(T,(PI/2,0,0)),(44.4,(PI/2,0,0))])
for x,z,m in((.55,0,"rind"),(.55,1,"rind3"),(.98-.05,0,"rind2")): visible(cheese("ms",(K_+x+.05,.18,MT+.113+z*.225),m),SELL)
TG=empty("TG"); parent([plate("t",[[(-.17,-.10),(.10,-.10),(.17,0),(.10,.10),(-.17,.10)]],.016,"tagr",(0,0,0),.004,rot=(PI/2,0,0)),cyl("th",(.115,-.009,0),.013,.006,"signw",rot=(PI/2,0,0),n=16,bev=0),text3d("tt","SOLD",(-.035,-.012,-.034),.088,"signw",.002)],TG); TG.parent=WM; visible(TG,[(42.84,C_[21])])
lk(TG,[(42.84,(.0,1.6,.20)),(43.08,(0,.02,.142)),(44.4,(0,.02,.142))],"QUAD"); rk(TG,[(42.84,(-PI/2,.5,0)),(43.08,(-PI/2,.12,0)),(43.16,(-PI/2,.30,0)),(43.28,(-PI/2,.18,0)),(44.4,(-PI/2,.18,0))]); snd("wood_light",43.08,1.0); snd("paper",43.09,.8)
stance(BA,T,K_+.12,.80,0,PI,.05); [stance(BA,t,K_+.12,.80,0,PI,l) for t,l in((43.05,.12),(43.3,0),(44.4,.03))]
ar(BA,"L",[(T,(-.42,.30,1.62)),(43.05,(-.34,.42,1.45)),(43.3,(-.48,.24,1.72)),(43.55,(-.44,.26,1.62)),(43.8,(-.48,.24,1.72)),(44.05,(-.44,.26,1.62)),(44.4,(-.48,.24,1.72))]); ar(BA,"R",[(T,(.30,.40,1.10)),(43.55,(.30,.40,1.10)),(43.85,(.36,.46,1.18)),(44.4,(.32,.40,1.28))]); look(BA,[(T,(-.2,0,0)),(43.4,(.02,0,.15)),(44.4,(.02,.1,.25))])
stance(VI,T,K_-.62,-.42,0,-1.0,0); [stance(VI,t,x,-.42-.0,0,r_,l) for t,x,r_,l in((43.4,K_-.62,-1.0,.10),(43.75,K_-.66,-.95,.05),(44.4,K_-.94,-1.0,-.06))]
for k,dx_,dy_ in(("L",-.12,.12),("R",.12,-.12)): reach(VI,k,[(T,(K_-.36,-.20+(.1 if k=="L" else -.12),1.05))]+[(43.50,(wm[1][1][0]-.24,-.02+(.10 if k=="L" else -.16),wm[1][1][2]))]+[(t,(p[0]-.24,p[1]+(.10 if k=="L" else -.16),p[2])) for t,p in wm[2:]])
look(VI,[(T,(-.2,0,0)),(44.4,(-.1,0,0))]); snd("cloth",43.6,.5); snd("stone",43.62,.5,pitch=.7)
light("SUN","msun",(-4.5,-6,5),(0,0,0),3.4,(1,.90,.74),SELL,angle=.06); light("AREA","mf",(K_+1.6,-3.4,2.0),(K_,.4,1.2),50,(1,.9,.8),SELL,shape="DISK",size=1.6)

# ========== ANOTHER BANK ==========
B_=LX; T=C_[21]; roomC(B_,"wbl","mar2",("mar","mar2","mar")); clock(B_,2.62,.4,1.6); box("lc",(B_,1.15,.55),(3.6,.55,1.10),"mar",.02); box("lc2",(B_,1.12,1.13),(3.8,.70,.07),"walnut",.015); boxes("lcg",[(B_-1.6+.4*i,.90,1.62,.02,.02,.95,0) for i in range(9)]+[(B_,.90,2.10,3.3,.05,.05,0)],["brass"],.004)
[cyl("lp",(B_+s*1.55,.95,2.0),.17,4.0,"mar",n=36) for s in(-1,1)]; inlight("li",B_,BAD,170,(1,.93,.84),70,(.72,.84,1))
MA=person("MA","forg","gry",hair="hair",tie="ochr",length=.72); show(MA,BAD,smile=[(T,45.75)],frown=[(45.75,46.75)],open=[(46.75,C_[22])])
stance(MA,T,B_,.10,0,PI,0); [stance(MA,t,B_,.10,0,PI,l) for t,l in((44.75,.05),(45.1,0),(45.6,0),(46.0,.05),(46.6,-.06),(47.5,-.03))]; h_=[(T,(-.28,.08,.86)),(46.45,(.28,.10,.88)),(46.75,(.48,.28,1.16)),(46.95,(.50,.28,1.22)),(47.5,(.48,.28,1.16))]; [ar(MA,k,([(T,(.34,.24,1.50)),(44.68,(.46,.20,1.62)),(44.84,(.32,.24,1.64)),(45.0,(.46,.20,1.62)),(45.16,(.32,.24,1.60)),(45.45,(.28,.10,.90))] if k=="R" else [h_[0]] and [h_[0]])+[(t,(s*p[0],p[1],p[2])) for t,p in h_[1:]]) for k,s in(("L",-1),("R",1))]
look(MA,[(T,(0,0,.1)),(45.6,(0,0,.1)),(45.95,(0,0,-.55)),(46.35,(0,0,.55)),(46.7,(0,.15,0)),(47.5,(0,.2,0))])
OT=[("O1",dict(coat="wine",legs="wine",skirt=True,hair="hair2"),-.52,.42,-.88,.55,1),("O2",dict(coat="lgry",legs="navyc",tie="sblu",hair="hair",mus=True),.52,.42,.90,.55,-1),("O3",dict(coat="ochr",legs="jean",hair="hair"),-.70,-.62,-.78,-.62,1),("O4",dict(coat="navyc",legs="lgry",hair="hair2",glasses=True),.72,-.60,.80,-.60,-1)]
for i,(n_,kw,x0,y0,x1,y1,s) in enumerate(OT):
    g=person(n_,**kw); tt=45.12+(.0,.14,.26,.36)[i]; show(g,BAD,smile=[(T,tt)],frown=[(tt,C_[22])]); rz0=PI+(-.10*s); rz1=math.atan2(.10-y1,0-x1)*1.0-PI/2
    rz1=(PI-.55*s) if y0>0 else (-s*(PI/2-.0)+(.25*s)*-1+0); rz1=rz1 if abs(rz1-rz0)<PI else rz1+2*PI*(1 if rz1<rz0 else -1)
    stance(g,T,B_+x0,y0,0,rz0,0); stance(g,tt,B_+x0,y0,0,rz0,0); stance(g,tt+.35,B_+x0,y0,0,rz1,.10); stance(g,46.62+i*.03,B_+x0,y0,0,rz1,.04); stance(g,46.92+i*.03,B_+x1,y1,0,rz1,-.12); stance(g,47.5,B_+x1,y1,0,rz1,-.10)
    k="R" if s>0 else "L"; o_="L" if k=="R" else "R"; q_=1 if k=="R" else -1; ar(g,k,[(T,(q_*.28,.08,.86)),(tt+.15,(q_*.28,.10,.88)),(tt+.45,(q_*.012,.170,1.63)),(47.5,(q_*.012,.170,1.63))])
    ar(g,o_,[(T,(-q_*.28,.08,.86)),(tt+.45,(-q_*.28,.12,.92))]+[(tt+.65+j*.17,(-q_*(.36 if j%2 else .46),.34,1.24 if j%2 else 1.40)) for j in range(int((47.5-tt-.65)/.17))]); look(g,[(T,(0,0,.25*s)),(44.85,(-.05,0,-.35*s)),(tt,(.16,0,.1*s)),(tt+.2,(-.1,0,0)),(47.5,(-.05,0,0))]); snd("cloth",tt+.3,.5); snd("step_stone",46.75+i*.04,.6)
snd("breath",45.05,1.0); snd("cloth",44.65,.4)

[box("und",(x_,12,-.10),(12,64,.05),"pst",0) for x_ in(0,AX,PX,CX,JX,MX,LX)]   # nothing blue between the floor stones
# ---------- light and sky ----------
daylight(((0,.16,.3),(C_[1],.13,.3),(C_[3],.46,1.0),(C_[4],.50,1.0),(C_[8],.22,.6),(C_[9],.46,1.0),(C_[10],.07,.3),(C_[11],.13,.3),(C_[16],.50,1.0),(C_[18],.13,.3),(C_[19],.22,.6),(C_[20],.46,1.0),(C_[21],.24,.6),(C_[22],.16,.3)),sky=(.15,.42,1))
# ---------- camera ----------
A,P,F,Q,J,K,B=AX,PX,FX,CX,JX,MX,LX
CAMS=[
 ((.10,-4.95,.70),(.02,0,1.02),      (.06,-4.50,.60),(.05,0,.76)),
 ((A+.10,-4.2,.75),(A,1,.72),       (A-.05,-1.2,1.55),(A,6,2.0)),
 ((A+.62,-.9,3.6),(A-.42,3.1,5.4),  (A+.55,-.2,5.6),(A-.55,3.1,7.35)),
 ((P-.55,-4.7,1.35),(P+.15,2.5,1.35),(P-.10,-4.0,1.45),(P+.0,2.6,1.45)),
 ((F+.45,-2.75,1.45),(F+.08,.4,1.24),(F+.10,-2.15,1.42),(F+.06,.4,1.20)),
 ((F-.45,-2.65,1.40),(F+.12,.4,1.33),(F-.10,-2.45,1.35),(F+.12,.4,1.36)),
 ((F+.70,-2.05,1.38),(F+.34,.0,1.06),(F+.45,-1.85,1.32),(F+.36,.0,1.06)),
 ((F+.55,-3.7,1.65),(F+.15,1.4,.98), (F+.35,-3.25,1.60),(F+.18,1.4,1.02)),
 ((Q-.25,-3.75,1.70),(Q+.0,.2,1.17),(Q+.05,-3.35,1.62),(Q+.0,.2,1.15)),
 ((P+.55,-3.3,1.30),(P+.05,2.6,1.35),(P+.20,-2.9,1.35),(P+.08,1.6,1.28)),
 ((J-.35,-2.75,1.05),(J+.02,.3,.90), (J+.10,-1.95,1.00),(J+.02,.3,.84)),
 ((A+.0,-1.75,1.55),(A+.0,.8,1.45),  (A+.0,-4.6,1.0),(A+.0,1.2,2.15)),
 ((A+.45,-1.85,1.75),(A+.02,.25,1.18),(A+.20,-1.65,1.65),(A+.02,.25,1.16)),
 ((A-.55,-1.95,1.50),(A+.0,.25,1.18),(A-.30,-1.80,1.45),(A+.0,.25,1.20)),
 ((A+.30,-1.80,1.40),(A-.02,.15,1.22),(A+.10,-1.50,1.35),(A-.02,.15,1.20)),
 ((A+.55,-2.5,1.05),(A+.0,.4,.80),   (A+.25,-2.25,1.10),(A+.0,.4,.82)),
 ((F-.55,-4.75,1.45),(F-.02,1.0,1.02), (F-.20,-4.35,1.40),(F-.0,1.0,1.02)),
 ((F-.25,-4.75,1.40),(F-.04,1.0,.92), (F+.0,-4.40,1.35),(F-.02,1.0,.90)),
 ((A+.30,-2.10,1.10),(A+.06,.1,.90), (A+.08,-1.90,1.12),(A+.06,.1,.94)),
 ((Q-.30,-3.45,1.55),(Q-.10,.1,1.12),(Q-.20,-3.10,1.50),(Q-.14,.1,1.12)),
 ((K+.35,-3.05,1.50),(K-.02,.2,1.30),(K+.0,-2.95,1.45),(K-.16,.2,1.30)),
 ((B+.25,-4.1,1.60),(B+.0,.2,1.15),  (B-.05,-3.85,1.55),(B+.0,.2,1.18)),
 ((.06,-4.75,.66),(.0,0,.86),        (.03,-4.35,.60),(.0,0,.78)),
]
shots([(C_[i],*c) for i,c in enumerate(CAMS)],END)
cam.dof.aperture_fstop=8; cam.clip_end=300
cut_holds(C_[1:-1])
finish(END,{"NI":(LNI,(0,0,0))},exposure=-.12)
