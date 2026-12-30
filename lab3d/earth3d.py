"""earth3d: realistic Earth and the cloud dive (since 2026-12-30, Ajiv: "Fix this"). After the usual imports:  from earth3d import *
Pictures: NASA Blue Marble and NASA city lights, clouds from the package three-globe (MIT; there from turban/webgl-earth), in lab3d/maps/earth. The caption says "Earth pictures: NASA Earth Observatory".
e=earth("E",(0,0,1.35),1.0)            real Earth: relief, shining sea, moving clouds, blue air, city lights on the night side. Camera looks towards +y
  e.turn([(t,lon,lat),..])             brings that place to the front, soft
  e.route([(lon,lat),..],t0,t1,col=(..),lift=.02)   glowing line that grows from place to place; returns an empty that flies at its tip
  e.pin(lon,lat,t)                     glowing point that pops in
  e.show([(0,2.5)])   e.anchor(lon,lat) -> (object,(x,y,z)) for finish(): the label sticks to the place
cloud_dive(t,d=.9)                     flight through clouds: thin wisps, all white at t, clears again. Put the camera cut exactly at t; move the camera quickly towards the ground before t and down into the next place after it
zoom(t0,t1,far,near)                   helper: distances for a camera that falls faster and faster"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d,random as _r
from mathutils import Vector,Euler,Quaternion,Matrix
ED=os.path.join(os.path.dirname(os.path.abspath(__file__)),"maps","earth")
def _ll(lon,lat,r=1): a,b=math.radians(lon),math.radians(lat); return Vector((r*math.cos(b)*math.sin(a),-r*math.cos(b)*math.cos(a),r*math.sin(b)))   # lon 0 looks to -y (the camera)
def _sph(name,r,par,m,nu=192,nv=96):
    v=[];f=[];uv=[]
    for j in range(nv+1):
        for i in range(nu+1): v.append(_ll(-180+360*i/nu,-90+180*j/nv,r))
    for j in range(nv):
        for i in range(nu): f.append((j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i)); uv+=[(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)]
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); l=me.uv_layers.new(); l.data.foreach_set("uv",[c for q in uv for c in q]); me.polygons.foreach_set("use_smooth",[True]*len(f)); me.materials.append(m); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); o.parent=par; return o
def _nt(name): m=bpy.data.materials.new(name); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes,m.node_tree.links.new
def _img(n,f,space):
    t=n.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(ED+"/"+f,check_existing=True); t.image.colorspace_settings.name=space; t.interpolation="Cubic"; return t
def _math(n,L,op,a,b=None,clamp=False):
    q=n.new("ShaderNodeMath"); q.operation=op; q.use_clamp=clamp
    for i,x in enumerate((a,b)):
        if x is None: continue
        if hasattr(x,"links"): L(x,q.inputs[i])
        else: q.inputs[i].default_value=x
    return q.outputs[0]
class earth:
    def __init__(s,name,loc,r,sun=(-.75,-.62,.42),lights=True):
        s.r=r; s.base=bpy.data.objects.new(name+"0",None); S.collection.objects.link(s.base); s.base.location=loc; s.root=bpy.data.objects.new(name,None); S.collection.objects.link(s.root); s.root.parent=s.base; s.root.rotation_mode="QUATERNION"; s.sun=Vector(sun).normalized(); s.keys_=[]; s.obs=[]
        # ground
        m,t,n,L=_nt(name+"ground"); b=n["Principled BSDF"]; d=_img(n,"day.jpg","sRGB"); hs=n.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value=1.12; hs.inputs["Value"].default_value=1.35; L(d.outputs[0],hs.inputs["Color"]); 
        sp=n.new("ShaderNodeSeparateColor"); L(d.outputs[0],sp.inputs[0]); sea=_math(n,L,"MULTIPLY",_math(n,L,"SUBTRACT",sp.outputs[2],sp.outputs[0]),14.0,True)      # blue minus red = sea
        ad=n.new("ShaderNodeMix"); ad.data_type="RGBA"; ad.blend_type="ADD"; L(_math(n,L,"MULTIPLY",sea,1.0,True),ad.inputs[0]); L(hs.outputs[0],ad.inputs[6]); ad.inputs[7].default_value=(.004,.026,.085,1); L(ad.outputs[2],b.inputs["Base Color"])
        ro=n.new("ShaderNodeMapRange"); ro.inputs["To Min"].default_value=.92; ro.inputs["To Max"].default_value=.34; L(sea,ro.inputs[0]); L(ro.outputs[0],b.inputs["Roughness"]); b.inputs["Specular IOR Level"].default_value=.35
        bw=n.new("ShaderNodeRGBToBW"); L(d.outputs[0],bw.inputs[0]); bp=n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value=.35; bp.inputs["Distance"].default_value=.012*r; L(bw.outputs[0],bp.inputs["Height"]); L(bp.outputs[0],b.inputs["Normal"])
        g=n.new("ShaderNodeNewGeometry"); dt=n.new("ShaderNodeVectorMath"); dt.operation="DOT_PRODUCT"; dt.inputs[1].default_value=s.sun; L(g.outputs["Normal"],dt.inputs[0])
        if lights and os.path.exists(ED+"/night.jpg"): ni=_img(n,"night.jpg","sRGB"); dk=n.new("ShaderNodeMapRange"); dk.inputs["From Min"].default_value=.05; dk.inputs["From Max"].default_value=-.18; L(dt.outputs["Value"],dk.inputs[0]); nb=n.new("ShaderNodeRGBToBW"); L(ni.outputs[0],nb.inputs[0]); st=_math(n,L,"MULTIPLY",dk.outputs[0],_math(n,L,"MULTIPLY",_math(n,L,"SUBTRACT",nb.outputs[0],.06,True),9.0)); b.inputs["Emission Color"].default_value=(1,.62,.28,1); L(st,b.inputs["Emission Strength"])
        s.obs.append(_sph(name+"g",r,s.root,m))
        # clouds, a thin shell that turns a little faster
        m,t,n,L=_nt(name+"clouds"); b=n["Principled BSDF"]; b.inputs["Base Color"].default_value=(1,1,1,1); b.inputs["Roughness"].default_value=1; c=_img(n,"clouds.jpg","Non-Color"); mr=n.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value=.12; mr.inputs["From Max"].default_value=.80; mr.inputs["To Max"].default_value=.93; L(c.outputs[0],mr.inputs[0]); L(mr.outputs[0],b.inputs["Alpha"]); s.cl=_sph(name+"c",r*1.007,s.root,m); s.cl.visible_shadow=True; s.obs.append(s.cl)
        # air: bright towards the rim, only on the sunny side
        m,t,n,L=_nt(name+"air"); n.clear(); o=n.new("ShaderNodeOutputMaterial"); mx=n.new("ShaderNodeAddShader"); tr=n.new("ShaderNodeBsdfTransparent"); em=n.new("ShaderNodeEmission"); em.inputs[0].default_value=(.20,.48,1,1); lw=n.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; g=n.new("ShaderNodeNewGeometry"); dt=n.new("ShaderNodeVectorMath"); dt.operation="DOT_PRODUCT"; dt.inputs[1].default_value=s.sun; L(g.outputs["Normal"],dt.inputs[0]); day=n.new("ShaderNodeMapRange"); day.inputs["From Min"].default_value=-.25; day.inputs["From Max"].default_value=.6; L(dt.outputs["Value"],day.inputs[0])
        f=lw.outputs["Facing"]; up=n.new("ShaderNodeMapRange"); up.interpolation_type="SMOOTHSTEP"; up.inputs["From Min"].default_value=.35; up.inputs["From Max"].default_value=.80; L(f,up.inputs[0]); dn=n.new("ShaderNodeMapRange"); dn.interpolation_type="SMOOTHSTEP"; dn.inputs["From Min"].default_value=1.0; dn.inputs["From Max"].default_value=.80; L(f,dn.inputs[0]); k=_math(n,L,"MULTIPLY",_math(n,L,"MULTIPLY",up.outputs[0],dn.outputs[0]),_math(n,L,"MULTIPLY",day.outputs[0],1.25)); bf=_math(n,L,"SUBTRACT",1.0,g.outputs["Backfacing"]); L(_math(n,L,"MULTIPLY",k,bf),em.inputs[1]); L(tr.outputs[0],mx.inputs[0]); L(em.outputs[0],mx.inputs[1]); L(mx.outputs[0],o.inputs[0]); a=_sph(name+"a",r*1.045,s.base,m,96,48); a.visible_shadow=False; a.visible_diffuse=False; a.visible_glossy=False; s.obs.append(a)
        l=bpy.data.lights.new(name+"sun","SUN"); l.energy=3.6; l.angle=.01; l.color=(1,.97,.92); s.lo=bpy.data.objects.new(name+"sun",l); S.collection.objects.link(s.lo); s.lo.rotation_euler=(-s.sun).to_track_quat("-Z","Y").to_euler(); s.obs.append(s.lo)
    def _q(s,lon,lat): return Quaternion((1,0,0),math.radians(lat))@Quaternion((0,0,1),math.radians(-lon))
    def turn(s,L):
        s.keys_=L; t1=L[-1][0]
        for f in range(fr(L[0][0]),fr(t1)+1):
            t=(f-1)/FPS; i=max(0,min(len(L)-2,sum(t>=x[0] for x in L)-1)) if len(L)>1 else 0; a=L[i]; b=L[min(i+1,len(L)-1)]; k=0 if b is a else max(0,min(1,(t-a[0])/(b[0]-a[0]))); k=k*k*(3-2*k); q=s._q(*a[1:]).slerp(s._q(*b[1:]),k)
            if f>fr(L[0][0]) and q.dot(s.root.rotation_quaternion)<0: q=-q
            s.root.rotation_quaternion=q; s.root.keyframe_insert("rotation_quaternion",frame=f)
        s.cl.rotation_euler=(0,0,0); s.cl.keyframe_insert("rotation_euler",frame=fr(L[0][0])); s.cl.rotation_euler=(0,0,math.radians(3)); s.cl.keyframe_insert("rotation_euler",frame=fr(t1)+1); return s
    def _glow(s,name,col,e): m,t,n,L=_nt(name); b=n["Principled BSDF"]; b.inputs["Base Color"].default_value=(*col,1); b.inputs["Emission Color"].default_value=(*col,1); b.inputs["Emission Strength"].default_value=e; return m
    def route(s,P,t0,t1,col=(1,.50,.06),w=.0042,lift=.012,e=5):
        q=[_ll(a,b) for a,b in P]; pts=[]
        for a,b in zip(q,q[1:]):
            an=a.angle(b); k=max(6,int(an*40)); pts+=[(a*math.sin((1-i/k)*an)+b*math.sin(i/k*an)).normalized()*(1+lift+.10*an*an*4*(i/k)*(1-i/k)*.35) for i in range(k)]
        pts.append(q[-1]*(1+lift)); cu=bpy.data.curves.new("route","CURVE"); cu.dimensions="3D"; sp=cu.splines.new("POLY"); sp.points.add(len(pts)-1); [setattr(sp.points[i],"co",(*(p*s.r),1)) for i,p in enumerate(pts)]; cu.bevel_depth=w*s.r; cu.bevel_resolution=3; cu.materials.append(s._glow("routem",col,e)); o=bpy.data.objects.new("route",cu); S.collection.objects.link(o); o.parent=s.root; s.obs.append(o); cu.bevel_factor_mapping_end="SPLINE"
        for t,v in((t0,0),(t1,1)): cu.bevel_factor_end=v; cu.keyframe_insert("bevel_factor_end",frame=fr(t))
        tip=ball("tip",(0,0,0),w*2.1*s.r,"gold"); tip.data.materials.clear(); tip.data.materials.append(s._glow("tipm",(1,.85,.55),14)); tip.parent=s.root; s.obs.append(tip); ln=[0]
        for a,b in zip(pts,pts[1:]): ln.append(ln[-1]+(b-a).length)
        for f in range(fr(t0),fr(t1)+1):
            u=(f-fr(t0))/max(1,fr(t1)-fr(t0)); u=u*u*(3-2*u); d=u*ln[-1]; i=max(0,min(len(ln)-2,sum(x<=d for x in ln)-1)); tip.location=pts[i].lerp(pts[i+1],(d-ln[i])/max(1e-6,ln[i+1]-ln[i]))*s.r; tip.keyframe_insert("location",frame=f)
        for f,v in((1,0),(fr(t0)-1,0),(fr(t0),1)):
            if f>=1: tip.scale=(v,)*3; tip.keyframe_insert("scale",frame=f)
        return tip
    def pin(s,lon,lat,t,col=(1,.35,.05),size=.016):
        o=ball("pin",_ll(lon,lat,s.r*1.012),size*s.r,"gold"); o.data.materials.clear(); o.data.materials.append(s._glow("pinm",col,8)); o.parent=s.root; s.obs.append(o); sk(o,[(max(0,t-.01),0),(t+.16,1.5),(t+.30,1)]); return o
    def anchor(s,lon,lat): return s.root,tuple(_ll(lon,lat,s.r*1.03))
    def show(s,spans):
        for o in s.obs: visible_j(o,spans)
        return s
def zoom(t0,t1,far,near,n=8): return [(t0+(t1-t0)*i/n,far+(near-far)*(i/n)**2.4) for i in range(n+1)]
def _cloudmat(name,seed,dens):
    """one cloud: round billows, white on top, blue-grey below, open edges"""
    m,t,n,L=_nt(name); n.clear(); o=n.new("ShaderNodeOutputMaterial"); mx=n.new("ShaderNodeMixShader"); tr=n.new("ShaderNodeBsdfTransparent"); em=n.new("ShaderNodeEmission"); tc=n.new("ShaderNodeTexCoord")
    def nz(off,sc=2.1):
        mp=n.new("ShaderNodeMapping"); mp.inputs["Location"].default_value=(seed*3.1+off[0],seed*1.7+off[1],0); L(tc.outputs["Object"],mp.inputs[0]); a=n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value=sc; a.inputs["Detail"].default_value=8; a.inputs["Roughness"].default_value=.56; L(mp.outputs[0],a.inputs["Vector"]); return a.outputs[0]
    h=nz((0,0)); h2=nz((.05,.12)); g=n.new("ShaderNodeVectorMath"); g.operation="LENGTH"; L(tc.outputs["Object"],g.inputs[0]); fall=_math(n,L,"MULTIPLY",g.outputs["Value"],.46); d=_math(n,L,"SUBTRACT",_math(n,L,"ADD",h,.16),fall)      # density: noise minus distance from the middle
    cr=n.new("ShaderNodeMapRange"); cr.interpolation_type="SMOOTHSTEP"; cr.inputs["From Min"].default_value=.30; cr.inputs["From Max"].default_value=.46; L(d,cr.inputs[0]); oi=n.new("ShaderNodeObjectInfo"); sc=n.new("ShaderNodeSeparateColor"); L(oi.outputs["Color"],sc.inputs[0]); a=_math(n,L,"MULTIPLY",cr.outputs[0],sc.outputs[0],True)
    lit=n.new("ShaderNodeMapRange"); lit.inputs["From Min"].default_value=-.075; lit.inputs["From Max"].default_value=.075; L(_math(n,L,"SUBTRACT",h,h2),lit.inputs[0]); ra=n.new("ShaderNodeValToRGB"); ra.color_ramp.elements[0].color=(.34,.47,.66,1); ra.color_ramp.elements[1].color=(1,.985,.95,1); ra.color_ramp.elements[1].position=.72; L(lit.outputs[0],ra.inputs[0]); L(ra.outputs[0],em.inputs[0]); em.inputs[1].default_value=2.3; L(a,mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(em.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); m.cycles.emission_sampling="NONE"; return m
def cloud_dive(t,d=.9,n=20,seed=1,K=.045):
    """cloud sheets rush past the camera; at t everything is white, so the cut is not visible"""
    q=_r.Random(seed); cam=S.camera; cam.data.clip_start=min(cam.data.clip_start,.004)      # K: everything is built tiny and very close, so no cloud can cut into the scene
    if cam.data.dof.use_dof:      # close clouds stay sharp: no depth blur during the dive
        fs=cam.data.dof.aperture_fstop
        for f,v in((max(1,fr(t-d)-1),fs),(fr(t-d),900),(fr(t+d),900),(fr(t+d)+1,fs)): cam.data.dof.aperture_fstop=v; cam.data.dof.keyframe_insert("aperture_fstop",frame=f)
    ms=[_cloudmat("cl%d_%d"%(seed,i),seed*10+i,1.5) for i in range(5)]; me=bpy.data.meshes.new("sheet"); me.from_pydata([(-1.6,-1.6,0),(1.6,-1.6,0),(1.6,1.6,0),(-1.6,1.6,0)],[],[(0,1,2,3)])
    def put(name,m): e=me.copy(); e.materials.append(m); o=bpy.data.objects.new(name,e); S.collection.objects.link(o); o.parent=cam; o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; return o
    def al(o,f,a): o.color=(a,a,a,1); o.keyframe_insert("color",frame=f); o.hide_render=a<=.002; o.keyframe_insert("hide_render",frame=f)
    f0,f1=fr(t-d),fr(t+d); S.cycles.transparent_max_bounces=64
    for i in range(n):      # each sheet flies from 7 m to 0.25 m in front of the camera
        o=put("cloud%d"%i,ms[i%5]); L=.55*d*q.uniform(.8,1.2); c=t-d+L+(2*d-L)*(i+.5)/n; x,y=q.uniform(-1,1),q.uniform(-1,1); al(o,1,0); rz=q.uniform(0,6.28); s_=q.uniform(.62,.95)
        for f in range(fr(c-L)-1,fr(c)+2):
            if f<1: continue
            u=max(0,min(1,((f-1)/FPS-(c-L))/L)); z=.25+6.75*(1-u)**1.6; o.location=(x*(.30+.24*z)*min(1,.35+(1-u)*1.5),y*(.45+.30*z)*min(1,.35+(1-u)*1.5),-z); o.location*=K; o.rotation_euler=(0,0,rz+.12*u); o.scale=(K*s_*(.55+.27*z),)*3; [o.keyframe_insert(p,frame=f) for p in("location","rotation_euler","scale")]; al(o,f,min(1,u*4)*min(1,(1-u)*9) if 0<u<1 else 0)
    m,tt,nn,L_=_nt("white%d"%seed); nn.clear(); o_=nn.new("ShaderNodeOutputMaterial"); mx=nn.new("ShaderNodeMixShader"); tr=nn.new("ShaderNodeBsdfTransparent"); em=nn.new("ShaderNodeEmission"); em.inputs[0].default_value=(.95,.975,1,1); em.inputs[1].default_value=2.3; oi=nn.new("ShaderNodeObjectInfo"); sc=nn.new("ShaderNodeSeparateColor"); L_(oi.outputs["Color"],sc.inputs[0]); L_(sc.outputs[0],mx.inputs[0]); L_(tr.outputs[0],mx.inputs[1]); L_(em.outputs[0],mx.inputs[2]); L_(mx.outputs[0],o_.inputs[0]); m.cycles.emission_sampling="NONE"
    w=put("white",m); w.location=(0,0,-.22*K); w.scale=(K,K,1); al(w,1,0)
    for f in range(max(1,f0-1),f1+2): k=max(0,1-abs((f-1)/FPS-t)/(.20*d)); al(w,f,k*k*(3-2*k))
    SOUNDS.append(["wind",round(max(0,t-d*.8),2),1.3,{"dur":round(1.6*d,2),"in":.5*d,"out":.6*d}])
