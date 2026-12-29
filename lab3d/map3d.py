"""map3d: animated 3D maps for all channels (Ajiv, 2026-12-29: "implement it from next rendering"). After the usual imports:  from map3d import *
Rules (GUIDE.md, section MAPS): 2 to 4 s, never the first picture, only when the place matters, every coloured country has a source in facts.md.
Data: Natural Earth, public domain (lab3d/maps). Countries by three-letter code: DEU FRA ITA GBR ESP NLD POL USA IND .. ; states by postal code: TX CA NY ..   codes("ital") finds a code.
flatmap(name,loc,region,W=4,H=4,states=False)  map lying on a sea plate, W x H metres, up = north = +y. region = "europe" | "usa" | "world" | (lon,lat,km across).  m=flatmap(..); m.pt(lon,lat) = place on the map
  m.rise("ITA",t,d=.4,h=.12,col="mapA")  the country lifts and takes its colour      m.colour(["DEU","FRA"],t,"mapB",gap=.06)  countries light up one after the other      m.show(spans)
  m.pin(lon,lat,t)  a pin drops      m.route([(lon,lat),..],t0,t1)  a line grows along the way, returns an empty that moves with it (parent a ship to it)      m.ghost("DEU",lon,lat,t,col="mapB")  the country lies in true size on top of another place
globe(name,loc,r,hi={"USA":"mapA"},t_hi=None)  turning earth; g.turn([(t,lon,lat),..]) brings that place to the front (camera looks to +y); g.show(spans)
m.anchor("ITA") and m.root give (object,(x,y,z)) for finish(): the paper label then follows the country. Colours: mapA red, mapB gold, mapC teal, mapD blue."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib3d import *
import lib3d,json,numpy as np
MD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"maps"); _C=json.load(open(MD+"/countries.json")); _U=json.load(open(MD+"/us_states.json"))
COL=dict(mapA=(.72,.07,.04),mapB=(1.0,.50,.03),mapC=(.0,.40,.36),mapD=(.05,.20,.62),mapL=(.60,.45,.25),mapL2=(.50,.37,.20),mapS=(.02,.13,.24))
def codes(q): return [(k,v["n"]) for k,v in list(_C.items())+list(_U.items()) if q.lower() in v["n"].lower()]
def _need(k):
    if k not in _C and k not in _U: raise KeyError(f"Error: no country or state '{k}' on the map, look it up with codes('name')")
def _laea(lon0,lat0):
    a0,b0=math.radians(lon0),math.radians(lat0)
    def f(lon,lat):
        a,b=math.radians(lon)-a0,math.radians(lat); c=math.sin(b0)*math.sin(b)+math.cos(b0)*math.cos(b)*math.cos(a); k=math.sqrt(2/max(.02,1+c))*6371; return k*math.cos(b)*math.sin(a),k*(math.cos(b0)*math.sin(b)-math.sin(b0)*math.cos(b)*math.cos(a))
    return f
def _eqearth(lon,lat):   # Equal Earth: true sizes on a world map
    t=math.asin(math.sqrt(3)/2*math.sin(math.radians(lat))); A=(1.340264,-.081106,.000893,.003796); l=math.radians(lon); d=A[0]+3*A[1]*t**2+t**6*(7*A[2]+9*A[3]*t**2); return 6371*2*math.sqrt(3)*l*math.cos(t)/(3*d),6371*(A[0]*t+A[1]*t**3+t**7*(A[2]+A[3]*t**2))
REG=dict(europe=(13,51,3900),usa=(-96,38.2,5000))
def _clip(P,w,h):
    for ax,s,lim in((0,1,w),(0,-1,w),(1,1,h),(1,-1,h)):
        o=[]; n=len(P)
        for i in range(n):
            a,b=P[i-1],P[i]; ia,ib=s*a[ax]<=lim,s*b[ax]<=lim
            if ia!=ib: u=(s*lim-a[ax])/(b[ax]-a[ax]); o.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u))
            if ib: o.append(b)
        P=o
        if len(P)<3: return []
    return P
def _area(P): return abs(sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))))/2
def _dense(r):
    """long straight borders (49th parallel) get more points, so that they bend like their neighbours"""
    o=[]
    for i in range(len(r)):
        a,b=r[i-1],r[i]; n=max(1,int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))/1.0)) if abs(b[0]-a[0])<90 else 1; o+=[(a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n) for j in range(1,n+1)]
    return o
def _slab(name,L,h,m):
    """flat land with holes, h high, plus a thin dark border line on its upper edge"""
    from mathutils.geometry import delaunay_2d_cdt
    v=[];e=[]
    for q in L:
        n0=len(v); v+=[Vector(p) for p in q]; e+=[(n0+i,n0+(i+1)%len(q)) for i in range(len(q))]
    V,_,F,_,_,_=delaunay_2d_cdt(v,e,[],4,1e-6); n=len(V); vs=[(p.x,p.y,h) for p in V]; fs=[tuple(f) for f in F]
    for q in L:
        b=len(vs); k=len(q); vs+=[(x,y,h) for x,y in q]+[(x,y,0) for x,y in q]; fs+=[(b+i,b+(i+1)%k,b+k+(i+1)%k,b+k+i) for i in range(k)]
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update(); o=link(bpy.data.objects.new(name,me),m)
    if "mapLine" not in M: m_("mapLine",(.10,.05,.025),.8)
    cu=bpy.data.curves.new(name+"l","CURVE"); cu.dimensions="3D"; cu.bevel_depth=.0042; cu.bevel_resolution=0
    for q in L:
        w=cu.splines.new("POLY"); w.points.add(len(q)-1); w.use_cyclic_u=True
        for p,(x,y) in zip(w.points,q): p.co=(x,y,h,1)
    l=bpy.data.objects.new(name+"l",cu); C.objects.link(l); cu.materials.append(M["mapLine"]); l.parent=o; return o
def _colmat(base,c0): M[base]=mat(base,c0,.62); return bump(M[base],60,.12)
class flatmap:
    def __init__(s,name,loc,region="europe",W=4.0,H=4.0,states=False,thick=.045,skip=()):
        s.name=name; s.W,s.H=W,H; s.root_=empty(name,loc); s.o={}; s.c={}; s.up={}; s.thick=thick; s.extra=[]
        if region=="world": s.f=_eqearth; s.k=W/34500; s.world=True
        else: lon,lat,km=REG.get(region,region); s.f=_laea(lon,lat); s.k=W/km; s.world=False; s.c0=(lon,lat)
        if "mapSea" not in M: m_("mapSea",COL["mapS"],.32); m_("mapRim",(.30,.14,.06),.5); m_("pinm",(.92,.90,.86),.25,Coat_Weight=1.0); m_("pind",(.72,.03,.02),.4); m_("routem",(1,.42,.02),.4,Emission_Color=(1,.30,.01,1),Emission_Strength=.9)
        P=[box(name+"sea",(0,0,-.03),(W,H,.06),"mapSea",.01),box(name+"rim",(0,0,-.055),(W+.16,H+.16,.09),"mapRim",.03)]; src={**_C}
        if states: src.pop("USA"); src.update(_U)
        for i,(k,v) in enumerate(src.items()):
            if k in skip or k=="ATA" and not s.world: continue
            L=[]
            for poly in v["p"]:
                if not s.world:
                    x,y=poly[0][0]; c=math.sin(math.radians(s.c0[1]))*math.sin(math.radians(y))+math.cos(math.radians(s.c0[1]))*math.cos(math.radians(y))*math.cos(math.radians(x-s.c0[0]))
                    if c<-.25: continue
                R_=[]
                for ring in poly:
                    q=_clip([(a*s.k,b*s.k) for a,b in(s.f(*p) for p in _dense(ring))],W/2-.01,H/2-.01)
                    if q and _area(q)>1.2e-5*W*W/16: R_.append(q)
                    elif not R_: break
                L+=R_
            if not L: continue
            _colmat(f"{name}_{k}",COL["mapL"] if i%2 else COL["mapL2"]); o=_slab(f"{name}_{k}",L,thick,f"{name}_{k}"); s.o[k]=o; big=max(L,key=_area); s.c[k]=(sum(p[0] for p in big)/len(big),sum(p[1] for p in big)/len(big)); P.append(o)
        parent(P,s.root_); print("map",name,len(s.o),"countries or states")
    def pt(s,lon,lat,z=None): a,b=s.f(lon,lat); return Vector((a*s.k,b*s.k,s.thick if z is None else z))
    def show(s,spans): visible_j(s.root_,spans)
    def _tint(s,k,t,col,d=.25):
        c=M[f"{s.name}_{k}"].node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        for tt,v in((t,tuple(c.default_value)),(t+d,(*COL.get(col,col),1))): c.default_value=v; c.keyframe_insert("default_value",frame=1+tt*FPS)
    def rise(s,k,t,d=.4,h=.12,col="mapA",sound=True):
        _need(k)
        if k not in s.o: raise KeyError(f"Error: {k} is outside of this map")
        o=s.o[k]; z0=o.location.z; keys(o,"location",[(t,(0,0,z0)),(t+d*.75,(0,0,z0+h*1.12)),(t+d,(0,0,z0+h))]); s.up[k]=h; s._tint(k,t,col,d*.6)
        if sound: snd("wood_light",t+.03,.55,pitch=.8)
        return o
    def colour(s,L,t,col="mapB",gap=.06,h=.035,sound=True):
        L=[k for k in L if (_need(k) or k in s.o)]; L.sort(key=lambda k:(s.c[k][0]-s.c[k][1]))
        for i,k in enumerate(L):
            s.rise(k,t+i*gap,.25,h,col,False)
            if sound and i%3==0: snd("wood_light",t+i*gap+.03,.3,pitch=1.0+.02*i)
        return t+len(L)*gap+.25
    def pin(s,lon,lat,t,size=1.0,z=0,sound=True):
        e=empty("PIN",(0,0,0)); parent([lathe("pn",[(.002,0),(.012,.05),(.05,.15),(.058,.19),(.05,.235),(.02,.262),(.002,.265)],"pinm",n=28),ball("pd",(0,0,.19),.060,"pind",(1,1,.42),24)],e); e.scale=(size,)*3; p=s.pt(lon,lat)+Vector((0,0,z)); e.parent=s.root_; keys(e,"location",[(t-.22,p+Vector((0,0,.9))),(t,p),(t+.06,p+Vector((0,0,.03))),(t+.12,p)],"LINEAR"); s.extra.append((e,t-.22))
        if sound: snd("wood",t,.7,pitch=1.2)
        return e
    def route(s,P,t0,t1,r=.012,arc=0):
        Q=crom([s.pt(*p)+Vector((0,0,.02+arc*math.sin(math.pi*i/max(1,len(P)-1)))) for i,p in enumerate(P)],14) if len(P)>2 else [tuple(s.pt(*P[0]).lerp(s.pt(*P[1]),i/24)+Vector((0,0,.02+arc*math.sin(math.pi*i/24)))) for i in range(25)]
        o=curve("RT",Q,r,"routem"); o.parent=s.root_; o.data.bevel_factor_mapping_end="SPLINE"
        for t,v in((t0,0.0),(t1,1.0)): o.data.bevel_factor_end=v; o.data.keyframe_insert("bevel_factor_end",frame=1+t*FPS)
        lin(o.data); e=empty("RE"); e.parent=s.root_; D=[0]
        for a,b in zip(Q,Q[1:]): D.append(D[-1]+(Vector(b)-Vector(a)).length)
        for f in range(fr(t0),fr(t1)+1):
            u=(f-fr(t0))/(fr(t1)-fr(t0))*D[-1]; i=next((j for j in range(len(D)-1) if u<=D[j+1]),len(D)-2); w=(u-D[i])/max(1e-6,D[i+1]-D[i]); a,b=Vector(Q[i]),Vector(Q[i+1]); e.location=a.lerp(b,w); e.rotation_euler=(0,0,math.atan2(b.y-a.y,b.x-a.x)); [e.keyframe_insert(p,frame=f) for p in("location","rotation_euler")]
        s.extra.append((o,t0)); return e
    def ghost(s,k,lon,lat,t,col="mapB",h=.10,src=None,sound=True):
        """true size: the same scale and an equal-area projection around the country's own centre. Not on the world map."""
        _need(k); assert not s.world,"Error: ghost() needs a region map"; v=(src or (_C if k in _C else _U))[k]["p"]; big=max((p[0] for p in v),key=_area); lo=sum(p[0] for p in big)/len(big); la=sum(p[1] for p in big)/len(big); f=_laea(lo,la); L=[]
        for poly in v:
            if math.hypot(poly[0][0][0]-lo,poly[0][0][1]-la)>45: continue
            L+=[[(a*s.k,b*s.k) for a,b in(f(*p) for p in _dense(ring))] for ring in poly]
        n=f"gh_{s.name}_{k}"; M[n]=mat(n,COL.get(col,col),.5); o=_slab(n,L,s.thick*.8,n); o.parent=s.root_; p=s.pt(lon,lat)+Vector((0,0,.006+max([0]+list(s.up.values())))); keys(o,"location",[(t,p+Vector((0,0,1.5))),(t+.40,p+Vector((0,0,h))),(t+.55,p)]); s.extra.append((o,t))
        if sound: snd("wood_heavy",t+.55,.8,pitch=.9)
        return o
    def anchor(s,k): return (s.o[k],(s.c[k][0],s.c[k][1],s.thick))
    def done(s,spans):
        """call last: shows the map in these spans, pins, routes and ghosts only from their own start"""
        s.show(spans)
        for o,t in s.extra: visible_j(o,[(max(a,t),b) for a,b in spans if b>t])
class globe:
    def __init__(s,name,loc,r=1.0,hi=None,t_hi=None,px=4096):
        im=bpy.data.images.load(MD+"/globe_ids.png"); im.colorspace_settings.name="Non-Color"; W,H=im.size; a=np.empty(W*H*4,np.float32); im.pixels.foreach_get(a); ids=np.rint(a.reshape(H,W,4)[:,:,0]*255).astype(int); names=json.load(open(MD+"/globe_ids.json")); bpy.data.images.remove(im); K=W//px
        def tex(h,n):
            lut=np.zeros((256,3),np.float32); lut[0]=COL["mapS"]; lut[255]=(.30,.25,.17)
            for i,k in enumerate(names): lut[i+1]=COL["mapL"] if i%2 else COL["mapL2"]
            for k,c in (h or {}).items(): _need(k); lut[names.index(k)+1]=COL.get(c,c)
            p=lut[ids].reshape(H//K,K,W//K,K,3).mean((1,3)); p=np.where(p<=.0031308,p*12.92,1.055*np.maximum(p,1e-6)**(1/2.4)-.055); q=np.ones((H//K,W//K,4),np.float32); q[:,:,:3]=p; g=bpy.data.images.new(n,W//K,H//K); g.pixels.foreach_set(q.ravel()); g.pack(); return g
        m=mat(name+"M",(1,1,1),.45); N,L=m.node_tree.nodes,m.node_tree.links.new; b=N["Principled BSDF"]; t1=N.new("ShaderNodeTexImage"); t1.image=tex(None,name+"a"); col=t1.outputs[0]
        if hi:
            t2=N.new("ShaderNodeTexImage"); t2.image=tex(hi,name+"b"); mx=N.new("ShaderNodeMix"); mx.data_type="RGBA"; L(col,mx.inputs[6]); L(t2.outputs[0],mx.inputs[7]); col=mx.outputs[2]
            for t,v in([(0,1.0)] if t_hi is None else [(t_hi,0.0),(t_hi+.35,1.0)]): mx.inputs[0].default_value=v; mx.inputs[0].keyframe_insert("default_value",frame=1+t*FPS)
        L(col,b.inputs["Base Color"]); M[name+"M"]=m; nx,ny=128,64; v=[];f=[];uv=[]
        for j in range(ny+1):
            for i in range(nx+1): lo=math.radians(-180+360*i/nx); la=math.radians(-90+180*j/ny); v.append((r*math.cos(la)*math.sin(lo),-r*math.cos(la)*math.cos(lo),r*math.sin(la)))
        for j in range(ny):
            for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1)); uv+=[(i/nx,j/ny),((i+1)/nx,j/ny),((i+1)/nx,(j+1)/ny),(i/nx,(j+1)/ny)]
        me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); u=me.uv_layers.new(); u.data.foreach_set("uv",np.array(uv,np.float32).ravel()); s.o=link(bpy.data.objects.new(name,me),name+"M"); smooth(s.o); s.root_=empty(name+"R",loc); s.o.parent=s.root_; s.r=r
    def turn(s,L,kind="SINE"): keys(s.root_,"rotation_euler",[(t,(math.radians(la),0,0)) for t,lo,la in L],kind); keys(s.o,"rotation_euler",[(t,(0,0,-math.radians(lo))) for t,lo,la in L],kind)
    def show(s,spans): visible_j(s.root_,spans)
