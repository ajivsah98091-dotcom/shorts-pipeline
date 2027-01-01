"""toon3d: own cartoon characters that speak with lip sync (since 2026-12-31+1, first used in lab3d/ep/de_02_kiosk_becher). Needs only bpy. After the usual imports:  from toon3d import *
  c=Toon("cup",scale=.34)      a paper cup with face, arms, gloves, legs      m=Toon("man")   a seller from the hips up, same face system      both look towards -y
  c.anim(t0,t1,f)              f(t) gives a dict for second t; what is missing stays normal: loc (x,y,z), yaw, flat (1 = solid, .1 = sticker), sq (squash), bob, lean, roll, twist,
                               hl hr = hands, fl fr = feet (x,y,z) in units of the character, pl pr = pitch of the feet, look (x,z) -1..1, lid 0 open..1 shut, brow (height,turn: + angry, - worried)
  c.say(words,loud)            words = part of words.json; loud = loudness of the voice per picture (0..1). Mouth shapes of German, English, Hindi letters (real/talk.py) times the real loudness
  c.mood([(t,{"SMILE":.6}),..])  SMILE SAD GRIN OH; smooth between the seconds      c.blinks: every 2 to 4 s by itself
  run(ph), stand_(t) = ready legs and arms     mix(P,Q,u) = between two poses"""
import os,sys,json,math,random
from kit3d import *
from lib3d import *
from sculta3d import act
from mathutils import Matrix,Quaternion
_L=os.path.dirname(os.path.abspath(__file__)); _ns={}; exec(open(_L+"/real/talk.py").read(),_ns); text2vis=_ns["text2vis"]
PI=math.pi; rad=math.radians; V3=Vector
# mouth: half width, up, down, corners, teeth, tongue
VP=dict(REST=(.115,.005,.005,.030,0,0),PP=(.090,.003,.003,.004,0,0),FF=(.095,.016,.012,.004,.016,0),TH=(.100,.028,.034,.006,.018,.035),DD=(.105,.030,.038,.008,.022,.030),kk=(.105,.034,.050,.006,.018,.020),CH=(.062,.042,.050,0,.024,0),SS=(.118,.024,.026,.012,.036,0),nn=(.100,.026,.032,.008,.018,.028),RR=(.082,.034,.046,.002,.016,.020),
 aa=(.125,.058,.140,.010,.030,.060),E=(.138,.042,.078,.016,.028,.040),I=(.150,.030,.046,.024,.034,.020),O=(.072,.070,.095,0,.012,.025),U=(.048,.046,.055,0,0,0),SMILE=(.155,.004,.004,.070,0,0),SAD=(.110,.005,.005,-.050,0,0),GRIN=(.155,.012,.115,.052,.040,.050),OH=(.060,.070,.085,0,0,.02))
m_("mouthin",(.10,.008,.012),.5); m_("teeth",(.93,.92,.88),.25,Coat_Weight=.5); m_("tongue",(.78,.16,.17),.4,Coat_Weight=.4); m_("eyew_",(.96,.96,.94),.12,Coat_Weight=1.0,Emission_Color=(1,1,1,1),Emission_Strength=.10); m_("pup",(.006,.006,.008),.08,Coat_Weight=1.0); m_("glint",(1,1,1),.3,Emission_Color=(1,1,1,1),Emission_Strength=3.0)
m_("glove_",(.92,.91,.88),.6); m_("limb",(.025,.026,.032),.35,Coat_Weight=.4)
def _mesh(name,v,f,mats,mi=None,par=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v],[],f); [me.materials.append(M[m]) for m in mats]
    if mi: me.polygons.foreach_set("material_index",mi)
    me.polygons.foreach_set("use_smooth",[True]*len(f)); me.update(); o=bpy.data.objects.new(name,me); C.objects.link(o); o.parent=par; return o
def capsule(name,r0,r1,L,m,par=None,n=16):
    P=[(r0*math.sin(a),-r0*math.cos(a)) for a in[PI/2*i/5 for i in range(6)]]+[(r1*math.cos(a),L+r1*math.sin(a)) for a in[PI/2*i/5 for i in range(6)]]; v=[];f=[]
    for r,z in P: v+=[(max(r,1e-4)*math.cos(2*PI*k/n),max(r,1e-4)*math.sin(2*PI*k/n),z) for k in range(n)]
    for i in range(len(P)-1): f+=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for k in range(n)]
    return _mesh(name,v,f,[m],par=par)
def sph(name,loc,r,m,par=None,seg=24,keep=None):
    rr=r if isinstance(r,tuple) else (r,)*3; rg=seg//2; v=[];f=[]
    for i in range(rg+1):
        a=PI*i/rg; v+=[(rr[0]*max(math.sin(a),1e-4)*math.cos(2*PI*k/seg),rr[1]*max(math.sin(a),1e-4)*math.sin(2*PI*k/seg),rr[2]*math.cos(a)) for k in range(seg)]
    for i in range(rg if keep is None else int(rg*keep)): f+=[(i*seg+k,(i+1)*seg+k,(i+1)*seg+(k+1)%seg,i*seg+(k+1)%seg) for k in range(seg)]
    o=_mesh(name,v,f,[m],par=par); o.location=loc; return o
class Face:
    """surf(x,z,e) = point of the head e above its skin"""
    def __init__(s,par,surf,mouth_z,eye,k=1,lip="lip",lidm="cup_",brow="limb",iris="iris"):
        s.k=k; s.surf=surf; s.mz=mouth_z; s.par=par; N=26; s.N=N; v,f,mi=s.geo(VP["REST"],True); s.o=_mesh("mouth",v,f,["mouthin","teeth","tongue",lip],mi,par); s.o.shape_key_add(name="Basis"); s.K={}
        for n,p in VP.items():
            if n=="REST": continue
            kb=s.o.shape_key_add(name=n,from_mix=False); q=s.geo(p); kb.data.foreach_set("co",[c for u in q for c in u]); s.K[n]=kb; kb.value=0
        ex,ez,rx,ry,rz=eye; s.eyes=[]
        for sg in(-1,1):
            e=empty("eye",surf(sg*ex,ez,-ry*.25)); e.parent=par; e.scale=(rx,ry,rz); a=-math.atan2(surf(sg*ex,ez,0)[0],-surf(sg*ex,ez,0)[1])*-.55; e.rotation_euler=(0,0,a)
            sph("ew",(0,0,0),1.0,"eyew_",e,32); ir=sph("ir",(0,-.95,0),(.66,.10,.52),iris,e); pu=sph("pu",(0,-1.02,0),(.44,.08,.35),"pup",e); gl=sph("gl",(.2,-1.14,.2),(.15,.04,.12),"glint",e,12); gl2=sph("gl",(-.18,-1.13,-.16),(.07,.03,.06),"glint",e,12); li=sph("li",(0,0,0),1.17,lidm,e,32,.52); la=curve("lash",[(1.17*math.cos(PI*j/20),-1.17*math.sin(PI*j/20),-.07) for j in range(21)],.055,"limb"); la.parent=li
            b=capsule("bw",.020*k,.016*k,.125*k,brow,par); s.eyes.append((e,ir,pu,gl,gl2,li,b,sg,ex,ez,rz))
    def geo(s,p,full=False):
        w,u,d,co,te,to=[x*s.k for x in p]; co=p[3]*s.k; N=s.N if hasattr(s,"N") else 26; A=[PI*i/N for i in range(N+1)]; g=lambda a:max(0,math.sin(a))**.8; S=lambda x,y,e:s.surf(x,s.mz+y,e*s.k)
        top=[(w*math.cos(a),u*g(a)+co*math.cos(a)**2) for a in A]; bot=[(w*math.cos(a),-d*g(a)+co*math.cos(a)**2) for a in A]; v=[];f=[];mi=[]
        def strip(a,b,e,m):
            z=len(v); v.extend([S(*p,e) for p in a]+[S(*p,e) for p in b]); n=len(a); f.extend([(z+i,z+i+1,z+n+i+1,z+n+i) for i in range(n-1)]); mi.extend([m]*(n-1))
        strip(top,bot,.005,0); h=u+d; t_=min(te,.55*h); strip([(x*.94,y-.002*s.k) for x,y in top],[(x*.94,y-.002*s.k-t_*max(0,math.sin(a))**.35*(1 if 0<a<PI else 0)) for (x,y),a in zip(top,A)],.009,1)
        q=.66; tb=[(w*q*math.cos(a),-d*max(0,1-(q*math.cos(a))**2)**.4+co*(q*math.cos(a))**2+.004*s.k) for a in A]; strip([(x,y+min(to,.5*h)*math.sin(a)) for (x,y),a in zip(tb,A)],tb,.008,2)
        L=top+bot[1:-1][::-1]; n=len(L); z=len(v); R=.0135*s.k; c=6
        for i in range(n):
            a,b=L[i-1],L[(i+1)%n]; tx,ty=b[0]-a[0],b[1]-a[1]; l=math.hypot(tx,ty) or 1; nx,ny=-ty/l,tx/l
            if l<1e-6: nx,ny=(1,0) if L[i][0]>0 else (-1,0)
            v.extend([S(L[i][0]+nx*R*math.cos(2*PI*j/c),L[i][1]+ny*R*math.cos(2*PI*j/c),.006+.0135*math.sin(2*PI*j/c)) for j in range(c)])
        f.extend([(z+i*c+j,z+i*c+(j+1)%c,z+((i+1)%n)*c+(j+1)%c,z+((i+1)%n)*c+j) for i in range(n) for j in range(c)]); mi.extend([3]*(n*c)); return (v,f,mi) if full else v
    def objs(s): return [x for e in s.eyes for x in e[1:7]]
    def set(s,look,lid,brow):
        lx,lz=max(-1,min(1,look[0]))*.36,max(-1,min(1,look[1]))*.36
        for e,ir,pu,gl,gl2,li,b,sg,ex,ez,rz in s.eyes:
            y=-math.sqrt(1-lx*lx-lz*lz); ir.location=(lx,y*.92,lz); pu.location=(lx*1.05,y*.985,lz*1.05); gl.location=(lx+.20,y*1.065,lz+.20); gl2.location=(lx-.18,y*1.065,lz-.16)
            L=lid[0 if sg<0 else 1] if isinstance(lid,(tuple,list)) else lid; li.rotation_quaternion=Quaternion((1,0,0),rad(-62+150*L)); k=s.k; h,tu=brow; c=s.surf(sg*ex,ez+rz+(.050+.05*h)*k,.022*k); d=V3((1,0,0)); q=Matrix.Rotation(-sg*0+(sg*tu*-.55),4,"Y")@Matrix.Rotation(PI/2,4,"Y"); b.rotation_quaternion=q.to_quaternion(); b.location=V3(c)-(q.to_3x3()@V3((0,0,.0625*k)))
    def say(s,words,loud,amp=1.0,fps=24):
        ev=[]
        for w in words:
            V=text2vis(w["w"]); T=sum(d for _,d in V); t=w["s"]; k=(min(w["e"],w["s"]+.75)-w["s"])/T
            for v,d in V: ev.append((v,t,t+d*k)); t+=d*k
        if not ev: return
        used=sorted({v for v,_,_ in ev if v in s.K}); f0=int((ev[0][1]-.12)*fps); f1=int((ev[-1][2]+.16)*fps)
        for q in range(max(0,f0),f1+1):
            t=q/fps; W={v:0 for v in used}
            for v,a,b in ev:
                if v in W and a-.06<t<b+.06: W[v]=max(W[v],min(1,(t-a+.06)/.07,(b+.06-t)/.07))
            S_=sum(W.values()); g=.30+.85*min(1,loud[min(q,len(loud)-1)]/.42)
            for v in used: x=W[v]/max(1,S_)*(1 if v=="PP" else g)*amp; s.K[v].value=x; s.K[v].keyframe_insert("value",frame=q+1)
class Toon:
    def __init__(s,kind="cup",scale=1.0,name=None,sleeve="sleeve",shoe="shoe_",skin="skin_",shirt="shirt_"):
        s.kind=kind; s.S=scale; s.root=empty(name or kind); s.body=empty("body"); s.body.parent=s.root; P=s.body; s.ob=[s.root,s.body]
        if kind=="cup":
            R=lambda z:.27+.13*z/.98; s.hip=.42; s.L=(.25,.25,.22,.22); s.sh=(.375,.50); s.hx=.13; s.ank=.075
            lathe("cu",[(0,0),(R(0)-.01,0),(R(0),.012),(R(.3),.3),(R(.6),.6),(R(.98),.98),(0,.985)],"cup_",n=64).parent=P; lathe("sl",[(R(.03)+.004,.03),(R(.03)+.016,.04),(R(.22)+.016,.22),(R(.22)+.004,.23)],sleeve,n=64).parent=P
            lathe("sl",[(R(.115)+.018,.115),(R(.145)+.018,.145)],"cup_",n=64).parent=P
            lathe("li",[(.395,.955),(.435,.965),(.440,1.00),(.425,1.02),(.405,1.03),(.385,1.10),(.370,1.115),(.345,1.115),(.335,1.085),(0,1.085)],"lid_",n=64).parent=P; sph("so",(0,-.27,1.10),(.055,.022,.012),"mouthin",P,16)
            surf=lambda x,z,e:((R(z)+e)*math.sin(x/R(z)),-(R(z)+e)*math.cos(x/R(z)),z); s.face=Face(P,surf,.405,(.128,.700,.112,.060,.145))
        else:
            s.hip=.92; s.L=(.27,.26,0,0); s.sh=(.215,.43); s.hx=0; hc=V3((0,-.01,.80)); hr=V3((.172,.170,.205))
            lathe("to",[(.17,-.05),(.195,.05),(.20,.20),(.215,.34),(.185,.45),(.10,.52),(.065,.54),(.06,.62)],shirt,sy=.72,n=40).parent=P; lathe("ne",[(.062,.50),(.060,.64)],skin,n=24).parent=P
            ap=lathe("ap",[(.20,-.05),(.212,.05),(.214,.20),(.205,.34)],"apron_",sy=.74,n=40); ap.parent=P; s.head=empty("hd",hc); s.head.parent=P; s.ob.append(s.head); H=s.head
            sph("h",(0,0,0),tuple(hr),skin,H,40); [sph("ear",(sg*.170,.01,-.01),(.028,.040,.052),skin,H,16) for sg in(-1,1)]; sph("no",(0,-.176,-.025),(.030,.034,.028),skin,H,16)
            hh=sph("hair",(0,.022,.038),(.180,.172,.190),"hair_",H,40,.50); hh.rotation_euler=(rad(-20),0,0); [sph("cu",(.055*i-.11,-.105-.02*math.cos(i-2),.165+.012*(i%2)),(.050,.055,.045),"hair_",H,16) for i in range(5)]
            def surf(x,z,e):
                q=max(.02,1-(x/hr[0])**2-(z/hr[2])**2); y=-hr[1]*math.sqrt(q); n=V3((x/hr[0]**2,y/hr[1]**2,z/hr[2]**2)).normalized(); return tuple(V3((x,y,z))+n*e)
            s.face=Face(H,surf,-.098,(.062,.030,.040,.026,.050),k=.50,lip="lipm_",lidm=skin,brow="hair_")
        s.ob+=s.face.objs(); a,b,c,d=s.L; k=1 if kind=="cup" else .9; am=("limb","limb") if kind=="cup" else (shirt,skin); r=(.040,.036) if kind=="cup" else (.062,.042)
        s.arm={}
        for h in"lr":
            u=capsule("ua",r[0],r[0]*.92,a,am[0],s.root); w=capsule("fa",r[0]*.9,r[1],b,am[1],s.root); g=empty("gl"); g.parent=s.root; q=.95 if kind=="cup" else .62; gm="glove_" if kind=="cup" else skin; sg=-1 if h=="l" else 1
            sph("pa",(0,0,.050*q),(.085*q,.052*q,.085*q),gm,g,20)
            for i in range(4): fi=capsule("fi",.028*q,.025*q,.085*q,gm,g,10); fi.location=((i-1.5)*.043*q,0,.095*q); fi.rotation_euler=(rad(8),rad((i-1.5)*13),0)
            th=capsule("th",.029*q,.026*q,.075*q,gm,g,10); th.location=(-sg*.060*q,-.01,.035*q); th.rotation_euler=(0,rad(-sg*62),0)
            if kind=="cup": lathe("cf",[(.046,-.03),(.060,-.025),(.060,.0),(.046,.005)],"glove_",n=20).parent=g
            s.arm[h]=(u,w,g); s.ob+=[u,w,g]
        s.leg={}
        if kind=="cup":
            for h in"lr":
                u=capsule("ul",.045,.042,c,"limb",s.root); w=capsule("ll",.042,.038,d,"limb",s.root); g=empty("fo"); g.parent=s.root
                sph("sh",(0,-.055,.005),(.085,.150,.075),shoe,g,24); box("so",(0,-.055,-.045),(.170,.310,.040),"glove_",.019,4).parent=g; sph("tc",(0,-.150,-.010),(.072,.068,.050),"glove_",g,20); s.leg[h]=(u,w,g); s.ob+=[u,w,g]
        r=random.Random(kind); t=.9; s.bl=[]
        while t<300: s.bl.append(t); t+=r.uniform(1.7,3.6)
    D=dict(loc=(0,0,0),yaw=0,flat=1,sq=1,bob=0,lean=0,roll=0,twist=0,hl=(-.50,-.06,.52),hr=(.50,-.06,.52),fl=(-.14,0,0),fr=(.14,0,0),pl=0,pr=0,look=(0,0),lid=0,brow=(0,0),head=(0,0,0),size=1,blink=True)
    def _limb(s,u,w,g,a,b,l1,l2,hint,flip=None):
        d=b-a; L=min(max(d.length,1e-4),(l1+l2)*.998); n=d.normalized(); b=a+n*L; x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); p=(hint-n*hint.dot(n)); p=p.normalized() if p.length>1e-5 else V3((0,1,0)); m=a+n*x+p*h
        u.location=a; u.rotation_quaternion=(m-a).to_track_quat("Z","Y"); w.location=m; w.rotation_quaternion=(b-m).to_track_quat("Z","Y"); g.location=b; return b-m
    def anim(s,t0,t1,fn):
        def f(t):
            p=dict(s.D); p.update(fn(t)); z=s.S*p["size"]; s.root.location=p["loc"]; s.root.rotation_quaternion=Quaternion((0,0,1),rad(p["yaw"])); s.root.scale=(z,z*p["flat"],z)
            q=p["sq"]; Rb=Matrix.Rotation(rad(p["twist"]),4,"Z")@Matrix.Rotation(rad(p["lean"]),4,"X")@Matrix.Rotation(rad(p["roll"]),4,"Y"); hz=s.hip+p["bob"]; s.body.location=(0,0,hz); s.body.rotation_quaternion=Rb.to_quaternion(); w=1/math.sqrt(max(.2,q)); s.body.scale=(w,w,q)
            B=Matrix.Translation((0,0,hz))@Rb@Matrix.Diagonal((w,w,q,1))
            if s.kind!="cup": e=p["head"]; s.head.location=(0,-.01,.80); s.head.rotation_quaternion=(Matrix.Rotation(rad(e[2]),4,"Z")@Matrix.Rotation(rad(e[0]),4,"X")@Matrix.Rotation(rad(e[1]),4,"Y")).to_quaternion(); s.head.scale=(1,1,1)
            for h,sg in(("l",-1),("r",1)):
                a=B@V3((sg*s.sh[0],0,s.sh[1])); u,v,g=s.arm[h]; d=s._limb(u,v,g,a,V3(p["h"+h]),s.L[0],s.L[1],V3((sg*.7,.55,-.7))); g.rotation_quaternion=d.to_track_quat("Z","Y")@Quaternion((0,0,1),PI if False else 0); [setattr(o,"scale",(1,1,1)) for o in(u,v,g)]
                if s.kind=="cup":
                    u,v,g=s.leg[h]; ft=V3(p["f"+h])+V3((0,0,s.ank)); s._limb(u,v,g,B@V3((sg*s.hx,0,.03)),ft,s.L[2],s.L[3],V3((sg*.15,-1,0))); g.rotation_quaternion=Quaternion((1,0,0),rad(p["p"+h])); [setattr(o,"scale",(1,1,1)) for o in(u,v,g)]
            L=p["lid"]
            if p["blink"]:
                b=max([0]+[1-abs(t-x-.06)/.09 for x in s.bl if abs(t-x-.06)<.09])
                L=tuple(max(x,b) for x in(L if isinstance(L,(tuple,list)) else (L,L)))
            s.face.set(p["look"],L,p["brow"])
        act(s.ob,t0,t1,f); return s
    def say(s,words,loud,amp=1.0): s.face.say(words,loud,amp); return s
    def mood(s,L):
        for n in("SMILE","SAD","GRIN","OH"):
            k=s.face.K[n]
            for t,D in L: k.value=D.get(n,0); k.keyframe_insert("value",frame=1+t*FPS)
        return s
def sst(t,a,b): u=max(0,min(1,(t-a)/(b-a))); return u*u*(3-2*u)
def mix(P,Q,u):
    o={}
    for k in {**P,**Q}:
        a=P.get(k,Toon.D.get(k,Q.get(k))); b=Q.get(k,Toon.D.get(k,P.get(k)))
        if isinstance(a,bool): o[k]=b if u>.5 else a
        elif isinstance(a,(tuple,list)) or isinstance(b,(tuple,list)): a=a if isinstance(a,(tuple,list)) else (a,a); b=b if isinstance(b,(tuple,list)) else (b,b); o[k]=tuple(x+(y-x)*u for x,y in zip(a,b))
        else: o[k]=a+(b-a)*u
    return o
def run(ph,amp=1.0,case=True):
    """running on the spot; ph in radians, one step = pi. The right hand can hold a suitcase"""
    c,s_=math.cos(ph),math.sin(ph); ft=lambda q:(-.34*math.cos(q)*amp,max(0,math.sin(q))*.26*amp); a,b=ft(ph),ft(ph+PI)
    return dict(fl=(-.12,a[0],a[1]),fr=(.12,b[0],b[1]),pl=-28*math.sin(ph-.6)*amp,pr=-28*math.sin(ph+PI-.6)*amp,bob=.05*abs(math.sin(ph))*amp,lean=10*amp,roll=3*c*amp,twist=6*c*amp,hl=(-.50,.30*c*amp-.08,.62),hr=(.52,(-.12 if case else -.30)*c*amp+.02,.40 if case else .62),sq=1+.03*math.sin(2*ph))
