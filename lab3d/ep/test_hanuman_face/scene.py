"""Trial for Ajiv, 2027-01-02: Hanuman's face with feelings. One second = one mood. Nothing here is for publishing."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from godface3d import *
import lib3d,myth3d,nature3d,parts,squirrel3d,vanar3d,hanuman3d
_l=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
ALL=[(0,20)]; E_=["calm","smile","joy","closed","sad","brave","wonder"]
g=muscles("BD","hfur",1.18,"ggold",("flat","flat")); g["root"].scale=(1,)*3
ac=lambda p,u:_l((.56,.200,.035),(.90,.46,.110),u); bc=lambda p,u:_l(ac(p,u),(1.0,.72,.34),.5*max(0,min(1,(p.y-.03)/.09))*max(0,1-abs(p.x)/.20)); squirrel3d.furmat_("hfur")
T=g["torso"]; T.data.materials[0]=M["hfur"]; paint(T,bc); fur(T,30000,.030,bc,lambda p:(p.x*.6,-.12,-1),"hfur",r=.0009,lift=.26,seed=1,jit=.24)
for o in kids(g["root"]):
    if o.type=="MESH" and o.name.split(".")[0] in("ua","fa"): o.data.materials[0]=M["hfur"]; paint(o,ac); fur(o,6500,.026,ac,lambda p:(0,-.15,-1),"hfur",r=.0009,lift=.26,seed=7,jit=.24)
F=hanumanface("HF"); H=F["root"]; H.location=(0,.045,1.590); H.scale=(1.22,)*3
mood(F,[(i,{k:1}) for i,k in enumerate(E_)]); [[setattr(k,"interpolation","CONSTANT") for k in fc.keyframe_points] for o in F["M_"] for fc in fcurves(o.data.shape_keys)]
look(F,[(0,0,0),(1,0,.02),(2,0,.04),(3,0,0),(4,.06,-.14),(5,0,0),(6,0,.16)]); rk(H,[(0,(0,0,0)),(1,(0,.05,.10)),(2,(.05,-.06,-.10)),(3,(-.10,0,0)),(4,(-.07,.09,.16)),(5,(-.03,0,-.06)),(6,(.10,0,.08))]); [const(o) for o in(H,F["eyeL"],F["eyeR"],F["spL"],F["spR"])]
for o in tear(F,1,.62)+tear(F,-1,.25): visible(o,[(4,5)])
m_("marigY",(1.0,.62,.03),.6)
# necklaces, flower garland, shawl
R_=[curve("nk",[((.150+.012*j)*math.sin(a),.035+(.115+.02*j)*math.cos(a)-.02,1.500-.030*j-(.055+.045*j)*max(0,math.cos(a))) for a in[2*PI*i/60 for i in range(60)]],.0062-.001*j,"ggold",True) for j in(0,1)]
R_+=[ball("ng",(.158*math.sin(a),.060+.118*math.cos(a),1.490-.075*math.cos(a)),.0085,"gruby" if i%2 else "gemer",(1,.7,1.1),14) for i,a in enumerate([-1.3+2.6*k/14 for k in range(15)])]
for i in range(31):
    a=-1.8+3.6*i/30; p=Vector((.215*math.sin(a),.085+.125*max(0,math.cos(a))**.6,1.475-.27*max(0,math.cos(a))**1.1)); o=inst("fl",marigold(.033,("marig","marigY")[i%2],i%3),p); n=Vector((math.sin(a)*.5,1,.25)); o.rotation_mode="QUATERNION"; o.rotation_quaternion=n.to_track_quat("Z","Y")
# backdrop: blue dawn, lamps out of focus, a soft golden disc of light
skygrad("bk",(.02,.17,.24),(.004,.045,.11),1.0,1.0,2.4); b=box("bd",(0,-2.6,1.7),(9,.02,6),"bk",0); b.visible_shadow=False
m=M["halo"]=bpy.data.materials.new("halo"); m.use_nodes=True; N,L=nodes(m); N.clear(); o=N.new("ShaderNodeOutputMaterial"); mx=N.new("ShaderNodeMixShader"); tr=N.new("ShaderNodeBsdfTransparent"); em=N.new("ShaderNodeEmission"); em.inputs[0].default_value=(1,.56,.13,1); em.inputs[1].default_value=1.15; tc=N.new("ShaderNodeTexCoord"); gr=N.new("ShaderNodeTexGradient"); gr.gradient_type="SPHERICAL"; vs=N.new("ShaderNodeVectorMath"); vs.operation="SCALE"; vs.inputs[3].default_value=2.5; L(tc.outputs["Object"],vs.inputs[0]); L(vs.outputs[0],gr.inputs[0]); pw=N.new("ShaderNodeMath"); pw.operation="POWER"; pw.inputs[1].default_value=1.15; L(gr.outputs[0],pw.inputs[0]); ml=N.new("ShaderNodeMath"); ml.operation="MULTIPLY"; ml.inputs[1].default_value=.8; L(pw.outputs[0],ml.inputs[0]); L(ml.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); h=box("hl",(0,0,0),(1.05,.002,1.05),"halo",0); h.location=(0,-.6,1.76); h.visible_shadow=False
m_("lamp",(1,.5,.1),1,Emission_Color=(1,.42,.08,1),Emission_Strength=7); q=random.Random(3)
for i in range(26): o=ball("lp",(q.uniform(-1.3,1.3),-2.3,q.uniform(1.0,2.6)),.012,"lamp",seg=10); o.visible_diffuse=False
ar=lambda n,l,t,e,c,a,b:light("AREA",n,l,t,e,c,ALL,shape="RECTANGLE",size=a,size_y=b)
ar("key",(-.95,1.55,2.45),(0,.05,1.70),40,(1,.91,.80),.8,.8); ar("fill",(1.3,1.5,1.55),(0,.05,1.65),11,(.90,.92,1),1.2,1.2); ar("rim",(.95,-.95,2.25),(0,0,1.72),46,(1,.60,.26),.4,1.1); ar("rim2",(-1.05,-.85,1.95),(0,0,1.70),22,(.45,.75,1),.4,1.1); ar("low",(0,1.2,1.05),(0,.05,1.65),4,(1,.72,.46),.6,.3)
world((.25,.32,.42),.25); cam.lens=85; cam.dof.aperture_fstop=5.6
shots([(0,(0,2.16,1.715),(0,.10,1.710),(0,2.12,1.715),(0,.10,1.710))],len(E_)); S.cycles.use_light_tree=False
finish(len(E_),{},exposure=.0)
