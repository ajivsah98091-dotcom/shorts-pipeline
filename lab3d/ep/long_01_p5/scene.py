"""LONG 01, part 5: a house by mail, Sweden, Norway, Germany. Sets along x: 0 postman, 100 catalog, 200 train, 400 pieces, 500 scale, 600 torch goes out, 700 street of catalog houses, 900 box, 1000 hex key, 1100 red cottage, 1200 map, 1300 ten houses, 1400 church, 1500 brick house, 1600 permits, 1700 village, 1900 forest."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from long01 import *
from map3d import *
from long01 import cut_holds,visible,ring,win,door
END=53.292-1/24; q=random.Random(5)
CUT=[1.55,4.20,5.45,7.90,11.10,14.95,17.05,19.45,21.30,23.20,25.65,27.65,29.75,31.20,33.20,36.20,37.50,38.70,41.30,44.00,45.40,47.75,50.35]
c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13,c14,c15,c16,c17,c18,c19,c20,c21,c22,c23=CUT; brickobj()
CAT=lambda col="wht",porch=True: whouse(6.6,5.0,2.9,2.3,col,"slate","whtz","doorU","pane",True,(-2.1,2.1),True,porch=porch)
FB=nailmesh(.105,"nailb")
# ================= A: the postman (x=0) =================
AA=[(0,c1)]; X=0
with Set(*AA):
    ground("ga",(X,20,0),200,140,"meadow"); forest(X-50,X+50,14,44,50,AA,"mix",(1,1.6),2,keep=lambda x,y:abs(x-X-2)<7 and y<18); CAT("old").obj("oldh",(X+2.6,5.5,0),bev=.008); b=B(); b.box(X-1.9,.9,.6,.10,.10,1.2,"oldz"); b.box(X-1.9,.9,1.30,.30,.52,.26,"naill"); b.cyl(X-1.9,.9,1.43,.15,.52,"naill",18,rot=(PI/2,0,0)); b.obj("mbox"); fl=box("flag",(X-1.73,1.0,1.42),(.02,.05,.26),"cRd",.004)
    g=person("PM","cBl","cBl","cap"); walk(g,0,c1,(X-5.2,.0),(X-2.35,.35),step="step_grass",vol=.6); bk=B(); bk.box(0,0,0,.24,.05,.32,"cRd"); bk.box(0,-.005,0,.23,.045,.31,"whtx"); o=bk.obj("ctl",bev=.004); o.parent=g["elR"]; o.location=(0,.07,-.33); arms(g,0,None,(.75,0,.8)); arms(g,.7,None,(.8,0,.8)); arms(g,1.35,None,(1.35,0,.25)); sb=ball("sack",(-.22,-.10,.92),.20,"tan",(.7,1,1.2)); sb.parent=g["root"]
snd("tin",1.42,.6)
# ================= B: the catalog (x=100) =================
BB=[(c1,c3)]; X=100
with Set(*BB):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"freshy") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"cTl",0); PW,PH_=.44,.58; b=B(); [b.box(X+s*PW/2,0,.008,PW+.02,PH_+.03,.012,"cRd") for s in(-1,1)]; b.box(X,0,.012,.05,PH_+.03,.018,"cRd"); [b.box(X+s*(PW/2+.002),0,.026,PW-.015,PH_,.026,"paper") for s in(-1,1)]; b.obj("book",bev=.004)
    def pic(b,cx,cy,z,s,wall,rf):
        L=lambda pts,m,dz:b.poly([(cx+x*s,cy+y*s,z+dz) for x,y in pts],[tuple(range(len(pts)))],m); L([(-.5,-.34),(.5,-.34),(.5,.42),(-.5,.42)],"skyp",0); L([(-.5,-.34),(.5,-.34),(.5,-.22),(-.5,-.22)],"lawn",.0004); L([(-.34,-.24),(.34,-.24),(.34,.08),(-.34,.08)],wall,.0008); L([(-.42,.08),(.42,.08),(.28,.32),(-.28,.32)],rf,.0012); L([(-.05,-.24),(.05,-.24),(.05,-.04),(-.05,-.04)],"doorU",.0014); [L([(k-.06,-.14),(k+.06,-.14),(k+.06,.0),(k-.06,.0)],"pane",.0014) for k in(-.2,.2)]
    m_("skyp",(.50,.68,.80),.8); m_("wp",(.84,.82,.77),.8); m_("yp",(.84,.66,.32),.8); m_("rp",(.44,.10,.06),.8); m_("gp",(.35,.45,.32),.8); m_("sp",(.17,.19,.23),.8)
    def lines(b,cx,y0,z,n,w): [b.box(cx-w/2+w*q.uniform(.75,1)/2,y0-i*.026,z,w*q.uniform(.75,1),.007,.0006,"ink") for i in range(n)]
    b=B(); pic(b,X-PW/2,.11,.0402,.36,"yp","sp"); lines(b,X-PW/2,-.08,.0402,7,.34); b.obj("lp",bev=0); b=B(); pic(b,X+PW/2,.05,.0402,.38,"wp","rp"); lines(b,X+PW/2,-.14,.0402,5,.34); b.obj("rp_",bev=0)
    for k,t in enumerate((c1+.05,c1+.62,c1+1.15)):   # cover and pages turn over
        e=empty("pg%d"%k,(X,0,.041+.0025*(3-k))); b=B(); b.box(PW/2,0,0,PW-.01,PH_ if k else PH_+.03,.002 if k else .010,"paper" if k else "cRd")
        if k: pic(b,PW/2,.05,.0012,.36,("gp","yp")[k%2],("rp","sp")[k%2]); lines(b,PW/2,-.14,.0012,5,.33); pic(b,PW/2,.05,-.0012,.0001,"wp","sp")
        else: pic(b,PW/2,.0,.0056,.34,"wp","sp"); b.box(PW/2,.20,.0056,.30,.045,.0006,"goldp")
        o=b.obj("pgo",bev=0); o.parent=e; keys(e,"rotation_euler",[(t,(0,0,0)),(t+.42,(0,-PI+.01+.004*k,0))]); keys(e,"location",[(t,(X,0,.041+.0025*(3-k))),(t+.42,(X,0,.0415+.0018*k))]); snd("page" if k else "book_put",t+.12,1); 
    H=hand("HC","cOc",.95); H.rotation_euler=(0,-.55,-.25); P2=(X+PW/2,.05,.07); lk(H,[(c1,(X+.62,-.45,.30)),(c1+1.75,(X+.62,-.42,.26)),(c2-.05,(X+.45,-.12,.16)),(c2+.30,P2),(c2+.38,(P2[0],P2[1],.058)),(c2+.50,(P2[0]+.03,P2[1]-.02,.12)),(c3,(X+.60,-.25,.22))]); snd("paper",c2+.36,.8)
    TH=toy("whtx","slatex").obj("PT",(X+PW/2,.06,.042),bev=.01); pop(TH,c2+.42,.38,.27); visible(TH,[(c2+.42,c3)]); snd("wood_light",c2+.62,.9); Y08=empty("Y08",(X-.36,.36,.04)); cup=lathe("cup",[(.03,0),(.036,.004),(.042,.06),(.040,.06),(.034,.01),(.004,.008)],"whtx",(X-.66,.26,0),n=30); cf=cyl("cof",(X-.66,.26,.050),.038,.004,"cBr",bev=0)
# ================= C: the train (x=200) =================
CC=[(c3,c4)]; X=200
with Set(*CC):
    ground("gc",(X,30,-.35),400,240,"meadow"); hills(X,95,360,50,9,"foli2",CC,5); forest(X-90,X+90,30,60,60,CC,"mix",(1,1.8),4); b=B(); b.prismx([(-2.0,-.4),(2.0,-.4),(1.4,-.10),(-1.4,-.10)],X-80,X+80,"cobble"); [b.box(X-50+i*.75,0,-.05,.28,2.5,.14,"oakby") for i in range(134)]; [b.box(X,s*.72,.0-.035+.03,160,.08,.10,"nailb") for s in(-1,1)]; [b.box(X-60+i*14,3.4,3.2,.18,.18,6.6,"oakbz") for i in range(9)]; [b.box(X-60+i*14,3.4,6.0,1.4,.10,.10,"oakbx") for i in range(9)]; b.obj("track",bev=0)
    L,W=loco("LOC"); cars=[boxcar("BC%d"%i,("falu","sage","blu")[i%3]) for i in range(4)]; x0,x1=X-6.2,X+8.5; T0,T1=c3-.0,c4; allw=[(L,W,0.0)]+[(e,w,-6.8-6.7*i) for i,(e,w) in enumerate(cars)]
    for e,w,off in allw:
        lk(e,[(T0,(x0+off,0,.06)),(T1,(x1+off,0,.06))],"LINEAR"); [keys(o,"rotation_euler",[(T0,(0,0,0)),(T1,(0,(x1-x0)/r,0))],"LINEAR") for o,r in w]
    for f in range(0,9):   # clouds of steam stay behind
        t=T0-.9+.30*f; xs=x0+2.35+(x1-x0)*(t-T0)/(T1-T0); smoke(xs-1.2,0,3.7,[(max(T0,t),min(T1,t+1.8))],n=1,h=3.2,s=1.25,col="white",w=.05,per=1.9,drift=(-.8,.3),seed=f)
    HB=toy("whtx","slatex").obj("HBX",(0,0,0),bev=.01); HB.parent=cars[1][0]; HB.location=(0,-1.13,1.75); HB.scale=(.9,.03,.9)
snd("steam_whistle",c3+.15,.7); snd("engine",c3,.9,dur=2.4); [snd("steam",c3+.35+.42*i,.5) for i in range(5)]
# ================= D: 30,000 pieces (x=400) =================
DD=[(c4,c5)]; X=400
with Set(*DD):
    ground("gd",(X,10,0),200,140,"lawn"); forest(X-55,X+55,20,46,60,DD,"leaf",(1.1,1.7),4); q3=random.Random(2); PCS=empty("PCS",(X-3,4,2.9)); K=0
    def drop_(o,p,t): keys(o,"location",[(t,Vector(p)+Vector((0,0,5.0))),(t+.24,p),(t+.29,Vector(p)+Vector((0,0,.05))),(t+.34,p)],"QUAD"); easein(o); visible(o,[(max(c4,t),c5)])
    L_=[]
    for r_ in range(3):
        for i in range(12): b=B(); b.box(0,0,0,.09,2.6,.045,"freshy"); L_.append((b,(X-5.6+i*.16+r_*.0,-.2+r_*2.9,.05+.0*r_)))
    for i in range(9): b=B(); b.box(0,0,0,2.4,.24,.05,"freshx"); L_.append((b,(X-1.9,-1.0+i*.30,.05)))
    for i in range(5): b=B(); win(b,0,0,.60,.85,1.05,-1,"whtz","pane",bars=(1,1)); L_.append((b,(X+.35+i*1.12,.2,.05)))
    for i in range(3): b=B(); door(b,0,0,.05,.85,1.9,m="doorU"); L_.append((b,(X+.6+i*1.35,2.3,.0)))
    for i in range(16): b=B(); [b.box(k*.34,0,0,.32,.62,.04,"slatey") for k in range(2)]; L_.append((b,(X+4.9+(i%2)*.75,1.7+(i//2)*.42,.05+.02*(i%2))))
    for i in range(4): b=B(); b.cyl(0,0,.22,.17,.44,"freshz",16); b.cyl(0,0,.45,.15,.02,"nailb",16); L_.append((b,(X+5.4+(i%2)*.45,-.4+(i//2)*.5,0)))
    b=B(); b.box(0,0,.25,.5,.5,.5,"bred"); L_.append((b,(X-2.6,3.2,0))); b=B(); [b.box(0,0,.08+.15*k,1.9,.95,.13,"bred") for k in range(3)]; L_.append((b,(X-1.3,3.4,0)))
    for i in range(6): b=B(); b.prism([(-1.3,0),(1.3,0),(0,1.1)],-.04,.04,"freshx"); L_.append((b,(X-1.0+i*.0+.0,4.6+i*.22,.02)))
    for k,(b,p) in enumerate(L_): o=b.obj("pc",bev=.004); drop_(o,p,c4-.35+2.25*k/len(L_)); 
    for i in range(12): snd("plank" if i%3 else "wood",c4+.10+.17*i,.8,pitch=1+.1*(i%3))
    g=person("RD","cRd","cBk","cap"); stand(g,c4,X+2.0,-1.5,PI+.35); arms(g,c4,(1.0,.15,1.05),(1.0,-.15,1.05)); pp=box("ins",(0,.36,1.18),(.62,.01,.46),"paper",0); pp.parent=g["root"]; pp.rotation_euler=(-.5,0,0); [keys(g["head"],"rotation_euler",[(c4+.45*k,(-.45+(.5 if k in(3,) else 0),0,.25*(-1)**k))]) for k in range(8)]; snd("paper",10.3,.9)
# ================= E: 750 pounds of nails (x=500) =================
EE=[(c5,c6)]; X=500
with Set(*EE):
    b=B(); [b.box(X-4.5+.5*i,1,-.03,.485,8,.06,"oldy") for i in range(19)]; b.box(X,4.0,2.4,18,.2,5,"cTl" if False else "sagex"); b.obj("fl",bev=.006); b=B(); b.box(X,.4,.10,2.7,1.5,.16,"nail"); b.box(X,1.35,1.35,.22,.18,2.6,"nail"); b.obj("scb",bev=.012); PL=empty("PLT",(X,.4,.24)); b=B(); b.box(0,0,0,2.5,1.35,.08,"naill"); b.obj("plt",bev=.01).parent=PL
    b=B(); b.cyl(X,1.22,2.55,.62,.12,"goldp",44,rot=(PI/2,0,0)); b.cyl(X,1.155,2.55,.55,.02,"paper",44,rot=(PI/2,0,0)); [b.box(X+.46*math.cos(a),1.14,2.55+.46*math.sin(a),.10,.012,.018,"ink",(0,-a,0)) for a in[PI*1.25-i*PI*1.5/10 for i in range(11)]]; b.obj("dial",bev=0); ND=empty("ND",(X,1.125,2.55)); b=B(); b.box(.19,0,0,.46,.010,.03,"cRd"); b.cyl(0,0,0,.05,.03,"ink",16,rot=(PI/2,0,0)); b.obj("ndo",bev=0).parent=ND
    PO=[(-.82,.0),(-.27,.0),(.27,.0),(.82,.0),(-.55,.0),(0,.0),(.55,.0),(-.27,0),(.27,0)]; ZZ=[0,0,0,0,.50,.50,.50,1.0,1.0]; TT=[c5+.12+.20*i for i in range(9)]; an=lambda u:-(PI*1.25-PI*1.5*u); keys(ND,"rotation_euler",[(c5,(0,an(.03),0))]+[x for i,t in enumerate(TT) for x in((t+.20,(0,an(.03+.085*i),0)),(t+.30,(0,an(.03+.085*(i+1)+.03),0)))]+[(TT[-1]+.5,(0,an(.78),0)),(TT[-1]+.7,(0,an(.81),0)),(c6,(0,an(.80),0))])
    KG=B(); KG.cyl(0,0,.235,.235,.47,"freshz",24,.235); [KG.cyl(0,0,z,.248,.03,"nail",24) for z in(.08,.39)]; KG.cyl(0,0,.475,.215,.02,"nailb",24); kg=KG.mesh("kg")
    for i,t in enumerate(TT):
        o=inst("kgo",kg,(0,0,0)); bevel(o,.006); p=Vector((X+PO[i][0],.4+PO[i][1],.28+ZZ[i])); keys(o,"location",[(t-.02,p+Vector((0,0,2.8))),(t+.22,p),(t+.27,p+Vector((0,0,.035))),(t+.32,p)],"QUAD"); easein(o); visible(o,[(max(c5,t-.02),c6)]); h_=heap("kh",FB,16,.13,.045,(0,0,.485),i); h_.parent=o; [visible(x,[(max(c5,t-.02),c6)]) for x in kids(h_) if x.type=="MESH"]; snd("wood_heavy",t+.22,1.0,pitch=.9); snd("coins_hit",t+.25,.6)
    LBS=empty("LBS",(X+.95,1.1,2.75)); g=person("CL","cBr","cBk","brim"); stand(g,c5,X-2.2,.2,-PI*.35); keys(g["head"],"rotation_euler",[(c5,(.1,0,0)),(c5+1.9,(.32,0,0)),(c6,(.32,0,0))]); arms(g,c5+1.9,(0,0,.1),(0,0,.1)); arms(g,c5+2.3,(0,0,.1),(2.4,-.2,1.6)); arms(g,c5+2.7,(0,0,.1),(2.5,-.1,1.7)); arms(g,c5+3.1,(0,0,.1),(2.4,-.25,1.6))
# ================= F: nobody burns it (x=600) =================
FF=[(c6,c7)]; X=600
with Set(*FF):
    ground("gf",(X,10,0),200,140,"meadow"); forest(X-55,X+55,16,44,60,FF,"mix",(1,1.7),6,keep=lambda x,y:abs(x-X)<9 and y<18); hills(X,62,240,50,12,"foli2",FF,2); CAT("butter").obj("newh",(X+2.2,4.6,0),bev=.008); [visible(box("wl",(X+2.2+sx*2.1,2.055,1.85),(.94,.012,1.24),"lit",0),FF) for sx in(-1,1)]
    g=person("TQ","cBr","cBk","brim"); stand(g,c6,X-1.75,-.55,-PI*.35); T=torch("TO"); T.parent=g["elR"]; T.location=(0,.57,-.53); T.rotation_euler=(-1.98,0,0); f=fire([(0,0,-.02,1)],.50,FF,par=T,k=3,seed=5); td=c6+1.05; b=B(); b.cyl(0,0,.26,.28,.52,"freshz",22,.32); [b.cyl(0,0,z,.315,.03,"nail",22) for z in(.12,.42)]; b.cyl(0,0,.49,.295,.02,"pud",22); b.obj("tubw",(X-1.02,-.10,0),bev=.004)
    arms(g,c6,(.1,0,.1),(1.15,.0,.45)); arms(g,c6+.35,(.1,0,.1),(1.25,.0,.45)); arms(g,td,(.1,0,.1),(.55,.0,.15)); arms(g,c7,(.1,0,.1),(.55,0,.15)); keys(T,"rotation_euler",[(c6+.35,(-1.98,0,0)),(td,(-4.0,0,0))]); keys(T,"location",[(c6+.35,(0,.57,-.53)),(td,(0,.42,-.75))]); [keys(o,"scale",[(td-.06,o.scale.copy()),(td+.05,(.01,.01,.01))]) for o in f]; keys(g["head"],"rotation_euler",[(c6,(0,0,-.2)),(c6+.4,(-.1,0,-.3)),(td,(-.45,0,-.1)),(c7,(.05,0,.5))])
    smoke(X-1.02,-.10,.5,[(td,c7)],n=9,h=2.0,s=.55,col="white",w=.12,per=1.1,drift=(.25,0),fade_in=(td,td+.1)); jet("spl",(X-1.02,-.10,.5),(0,0,1.7),.8,60,.010,td-.03,td+.12,[(td-.03,c7)],life=.6,r0=.12,floor=.1); firelight(X-1.1,-.6,1.7,60,[(c6,td)],.12,3); firelight(X-3.2,-3.0,2.4,150,FF,.6,4,(1,.75,.52))
snd("fire_near",c6+.05,.8,dur=1.0); snd("splash",td,1); snd("steam",td+.05,1.1)
# ================= G: tens of thousands of families (x=700) =================
GG=[(c7,c8)]; X=700
with Set(*GG):
    ground("gg",(X,40,0),300,200,"lawn"); b=B(); b.box(X,-1.8,.012,200,5,.03,"dry"); [b.box(X,y,.02,200,4.6,.03,"dry") for y in(25,50)]; b.obj("st",bev=0); HM=[CAT(c).mesh("cat%d"%i) for i,c in enumerate(("wht","butter","sage","blu","fresh"))]
    for r_,(y,n_) in enumerate(((7.5,5),(18.0,6),(32.5,7),(43,8),(58,9),(69,10))):
        for i in range(-n_,n_+1): x=X+i*10.4+(5.2 if r_%2 else 0); t=c7-.35+.20*r_+.045*abs(i)+q.uniform(0,.12); o=inst("ct",HM[(i*2+r_)%5],(x,y,0),0 if r_%2==0 else PI); keys(o,"scale",[(t,(1,1,.01)),(t+.2,(1,1,1.08)),(t+.3,(1,1,1))]); visible(o,[(max(c7,t),c8)]); 
    forest(X-70,X+70,6,75,60,GG,"leaf",(.8,1.1),9,keep=lambda x,y:any(abs(y-a)<4.6 for a in(7.5,18,32.5,43,58,69)) or any(abs(y-a)<3 for a in(25,50)))
    for i,(x,ck,h,sk,s_) in enumerate(((-9.6,"cBl","brim",None,1),(-8.9,"cRd","bonnet","cCr",.95),(-.6,"cGr","cap",None,1),(.15,"cOc","bonnet","cBl",.95),(.75,"cTl","cap",None,.6),(9.8,"cBr","top",None,1),(10.6,"cPl","bonnet","cBk",.95))): g=person("FG%d"%i,ck,"cBk",h,skirt=sk,s=s_); stand(g,c7,X+x,.9+.2*(i%2),PI+.1*(i%3-1)); [arms(g,c7+.2*k,(0,0,.1),(2.55,.35+.22*(-1)**k,.2)) for k in range(13)] if i%2==0 else None
for i in range(8): snd("wood" if i%2 else "plank",c7+.05+.16*i,.8,pitch=1.0+.1*(i%3))
# ================= H: a house in a box (x=900) =================
HH=[(c8,c9)]; X=900
bump(m_("card_",(.50,.32,.17),.85),50,.1); m_("tape",(.62,.45,.26),.6)
with Set(*HH):
    ground("gh",(X,20,0),200,140,"lawn"); forest(X-55,X+55,15,44,50,HH,"leaf",(1.1,1.7),4); S_=5.4; h=2.6; b=B(); [b.box(X,2+s*S_/2,h/2,S_,.06,h,"card_") for s in(-1,1)]; [b.box(X+s*S_/2,2,h/2,.06,S_,h,"card_") for s in(-1,1)]; b.box(X,2-S_/2-.04,h/2,.42,.01,h,"tape"); [b.poly([(X+1.55+k*.5+x*.15,2-S_/2-.045,.95+z*.15) for x,z in((-1,0),(-.35,0),(-.35,-1.6),(.35,-1.6),(.35,0),(1,0),(0,1.3))],[tuple(range(7))],"ink") for k in(0,1)]; b.obj("bx",bev=.01)
    for s,ax in((-1,0),(1,0),(-1,1),(1,1)):
        e=empty("fp",(X+(s*S_/2 if ax else 0),2+(0 if ax else s*S_/2),h)); b=B(); (b.box(-s*S_/4,0,0,S_/2,S_-.05,.05,"card_") if ax else b.box(0,-s*S_/4,0,S_-.05,S_/2,.05,"card_")); b.obj("fpo",bev=.008).parent=e; t=c8+.08+(.0 if ax else .12); a=3.85; keys(e,"rotation_euler",[(t,(0,0,0)),(t+.38,(0,s*a,0) if ax else (-s*a,0,0)),(t+.5,(0,s*(a-.1),0) if ax else (-s*(a-.1),0,0))])
    o=whouse(4.6,4.0,2.9,2.0,"wht","slate","whtz","doorU","pane",True,(-1.5,1.5),True).obj("hin",(X,2,-3),bev=.008); th=c8+.42; keys(o,"location",[(th,(X,2,-3.2)),(th+.55,(X,2,1.75)),(th+.72,(X,2,1.55))]); visible(o,[(th,c9)]); snd("paper",c8+.15,1,pitch=.6); snd("leather",c8+.2,.8,pitch=.6); snd("wood_heavy",th+.6,1.2,pitch=.8)
    g=person("HX","cGr","cBr","cap"); stand(g,c8,X+4.6,-1.2,PI*.22); keys(g["head"],"rotation_euler",[(c8,(0,0,0)),(th+.3,(0,0,0)),(th+.7,(.45,0,0)),(c9,(.45,0,0))]); arms(g,th+.2,(0,0,.1),(0,0,.1)); arms(g,th+.7,(2.4,-.3,.4),(2.4,.3,.4))
# ================= I: the little key (x=1000) =================
II=[(c9,c10)]; X=1000
with Set(*II):
    b=B(); [b.box(X-3+.5*i,0,-.03,.485,5,.06,"freshy") for i in range(13)]; b.obj("table",bev=.006); box("bw",(X,2.6,1.4),(14,.1,5),"wallG",0); b=B(); b.box(X-.42,.32,.09,.95,.62,.18,"card_"); b.box(X-.42,.32,.182,.12,.63,.004,"tape"); b.obj("flat",bev=.006); ST=empty("ST",(X+.36,.26,0)); b=B(); b.cyl(0,0,.30,.17,.035,"freshx",30); [b.bar((.09*math.cos(a),.09*math.sin(a),.29),(.15*math.cos(a),.15*math.sin(a),0),.028,.028,"freshz") for a in(.6,2.17,3.74)]; b.obj("sto",bev=.004).parent=ST
    lg=empty("LG",(0,0,0)); b=B(); b.bar((.09*math.cos(5.31),.09*math.sin(5.31),.29),(.15*math.cos(5.31),.15*math.sin(5.31),0),.028,.028,"freshz"); b.obj("lgo",bev=.004).parent=lg; lk(lg,[(c9,(X+.62,-.10,.10)),(c9+.42,(X+.38,.24,.0)),(c9+.50,(X+.36,.26,0))]); keys(lg,"rotation_euler",[(c9,(.5,.4,0)),(c9+.42,(0,0,0))]); snd("wood_light",c9+.46,1)
    sc=empty("SC",(X+.36+.095*math.cos(5.31),.26+.095*math.sin(5.31),.318)); hx=curve("hex",[(0,0,.0),(0,0,.045),(.006,0,.056),(.018,0,.062),(.16,0,.062)],.0085,"nailb"); hx.parent=sc; [keys(sc,"rotation_euler",[(c9+.62,(0,0,.2)),(c10,(0,0,-4.6))],"LINEAR")]; H=hand("HK","cGr",.9); tK=lambda t:.2-4.8*(t-c9-.62)/(c10-c9-.62)
    for f in range(fr(c9),fr(c10)+1): t=(f-1)/FPS; a=tK(max(t,c9+.62)); H.location=(sc.location.x+.15*math.cos(a),sc.location.y+.15*math.sin(a),.40+ (.22*max(0,1-(t-c9)/.6))); H.rotation_euler=(0,-.35,-.45); H.keyframe_insert("location",frame=f); H.keyframe_insert("rotation_euler",frame=f)
    b=B(); b.poly([(X-.12,-.30,.002),(X+.16,-.34,.002),(X+.20,-.04,.002),(X-.08,.0,.002)],[(0,1,2,3)],"paper"); b.obj("instr",bev=0); [cyl("scr",(X-.35+.07*i,-.22+.03*(i%2),.008),.006,.05,"nailb",rot=(PI/2,0,i*.8),n=10) for i in range(4)]
[snd("metal_light",c9+.75+.32*i,.6) for i in range(4)]
# ================= J: Sweden (x=1100) =================
JJ=[(c10,c11)]; X=1100
FH=falu_house().mesh("falu")
with Set(*JJ):
    ground("gj",(X,24,0),240,160,"meadow"); forest(X-60,X+60,14,46,120,JJ,"pine",(1.0,1.6),3); o=inst("fh",FH,(X,5.0,0)); bevel(o,.008); water=box("lk",(X,-9.6,.02),(120,18.5,.03),"pud",0); b=B(); [b.box(X+2.2+.0,-1.4-i*.32,.22,1.3,.29,.05,"oldx") for i in range(14)]; [b.box(X+2.2+s*.55,-1.6-k*1.2,.05,.10,.10,.7,"oakbz") for s in(-1,1) for k in range(4)]; [b.box(X-3.9+i*.32,1.2,.40,.07,.03,.8,"whtz") for i in range(12)]; b.box(X-2.1,1.22,.58,3.9,.03,.07,"whtx"); b.obj("dock"); [stump(b,0,0) for _ in()]; fp=cyl("pole",(X+4.9,2.0,3.2),.045,6.4,"whtz",n=12); DR=empty("DR",(X-.42,2.52,.30)); 
    smoke(X+1.9,5.2,7.6,JJ,n=7,h=3,s=.6,col="white",w=.1,drift=(.7,.1),per=2.6); BT=empty("BOAT",(X-2.4,-3.6,.12)); b=B(); loft(b,[[(x,w_*math.sin(a),-.10+.32*(1-math.cos(a)*.0)-(.28*math.cos(a))) for a in[-PI/2+PI*k/8 for k in range(9)]] for x,w_ in((-1.3,.05),(-.9,.38),(0,.52),(.9,.40),(1.4,.04))],"oldx",caps=False); [b.box(x,0,.12,.22,.85,.04,"freshy") for x in(-.4,.4)]; b.obj("bto",bev=0).parent=BT; keys(BT,"rotation_euler",[(c10+.5*k,(.06*(-1)**k,0,.25)) for k in range(6)]); lk(BT,[(c10,(X-3.0,-3.7,.14)),(c11,(X-2.0,-3.5,.14))])
    g=person("SWF","cBl","cBk","bonnet",skirt="cCr"); walk(g,c10,c10+1.5,(X-.1,1.9),(X+1.1,.2),stop=True,step="step_grass"); [arms(g,c10+1.5+.2*k,(0,0,.1),(2.55,.3+.22*(-1)**k,.2)) for k in range(6)]
snd("bird",c10+.8,.6); snd("wave",c10+.2,.35)
# ================= K: the map (x=1200) =================
M1,M2,M3=(c11,c12),(c13,c14),(c16,c17); X=1200
box("tabm",(X,0,-.16),(60,30,.1),"walnut",0); visible(bpy.data.objects["tabm"],[M1,M2,M3])
mp=flatmap("EU",(X,0,0),(13,57.5,3500),7.0,5.0); mp.rise("SWE",25.80,.4,.16,"mapB"); mp.rise("NOR",30.20,.4,.16,"mapC"); mp.rise("DEU",36.42,.4,.16,"mapA"); mp.done([M1,M2,M3])
# ================= L: nine of ten (x=1300) =================
LL=[(c12,c13)]; X=1300
with Set(*LL):
    ground("gl",(X,20,0),240,140,"meadow"); forest(X-70,X+70,17,46,110,LL,"pine",(1.0,1.6),5); SH=bhouse(5.2,5,2,3,wall="bstone",dr="oakbz").mesh("sth"); WHS=[FH,whouse(6.2,4.8,2.9,2.2,"butter","rtile","whtz","sagez","pane",True,(-2.05,2.05),True,bars=(1,2)).mesh("yh"),whouse(6.2,4.8,2.9,2.2,"wht","rtile","whtz","blu"+"z","pane",True,(-2.05,2.05),True,bars=(1,2)).mesh("wh2")]
    for i in range(10):
        r_=i//5; x=X+(i%5-2)*7.4+(0 if r_==0 else 1.0); y=6.5 if r_==0 else 16.5; z=0 if r_==0 else 1.6; t=c12-.12+.12*i; st=i==7; o=inst("nh",SH if st else WHS[(0,1,0,2,0,0,0,0,1,0)[i]],(x,y,z)); o.scale=(1,)*3; keys(o,"scale",[(t,(1,1,.01)),(t+.18,(1,1,1.10)),(t+.27,(1,1,1))]); visible(o,[(max(c12,t),c13)]); snd("stone" if st else "wood",t+.18,.8)
    b=B(); b.prismx([(13.0,-.2),(14.0,1.6),(30,1.6),(34,-.2)],X-60,X+60,"meadow"); b.obj("bank",bev=0); NIN=empty("NIN",(X+5.5,17,9.6))
# ================= M: the church (x=1400) =================
MM=[(c14,c16)]; X=1400
with Set(*MM):
    HZ=lambda x,y:max(0,(y-14)*.02)+48*smoothstep((y-52)/70)*(.55+.45*noise.noise((x*.018,y*.02,3)))*(1 if y>50 else 0); terrain("mt",X,90,420,230,110,lambda x,y,N:HZ(x,y)-.1,"foli2"); ground("gm",(X,10,-.02),200,86,"lawn"); stave("STV",(X,8,0)); forest(X-60,X+60,26,56,70,MM,"mix",(1.0,1.6),8,keep=lambda x,y:abs(x-X)<9 and y<24); b=B(); [b.box(X-14+i*1.6,-1.0,.40,.9+.3*(i%3),.55,.75+.12*(i%2),"bstone") for i in range(18) if i not in(8,9)]; b.obj("wallc",bev=.03); [box("gr",(X+x,1.6+.8*(i%2),.38),(.42,.10,.78),"bstone",.05) for i,x in enumerate((-8.5,-7.2,-5.9,6.2,7.6,9.0))]; TRE=empty("TRE",(X+3.4,8,11.0))
    g=person("CV","cRd","cBk","cap"); walk(g,c14,c16,(X+.3,-3.2),(X+.2,.9),step="step_gravel",vol=.5); [blades("grc",[(X+q.uniform(-14,14),q.uniform(-3,3),0,q.uniform(.12,.3),q.uniform(0,3),q.uniform(0,6)) for _ in range(900)],"blade",4,.018,.3)]
    for i in range(3): e=empty("cb%d"%i,(0,0,0)); b=B(); b.poly([(0,0,0),(.55,.2,.15),(.6,-.05,.12)],[(0,1,2)],"cBk"); b.poly([(0,0,0),(-.55,.2,.15),(-.6,-.05,.12)],[(0,2,1)],"cBk"); o=b.obj("cbo",bev=0); o.parent=e; lk(e,[(c14+j*.4,(X+2+4.2*math.cos(j*.45+i*2),8+4.2*math.sin(j*.45+i*2),14.8+.4*i)) for j in range(14)]); keys(o,"scale",[(c14+.13*k+.04*i,(1,1,1.5 if k%2 else -.6)) for k in range(40)])
snd("bell",c14+.5,.6,pitch=.7); snd("bell",c14+2.2,.5,pitch=.7); snd("crow",c14+3.6,.4)
# ================= N: Germany, solid brick (x=1500) =================
NN=[(c17,c18)]; X=1500
with Set(*NN):
    ground("gn",(X,20,0),200,140,"lawn"); ground("gn2",(X,-2.2,.02),200,3.2,"slab0"); forest(X-55,X+55,18,44,40,NN,"leaf",(1.0,1.5),4)
    def gh(m,seed):
        b=B(); w,d,h,g_=8.6,7.4,2.9,4.0; b.box(0,0,h/2+.1,w,d,h+.2,m); b.prismx([(-d/2,h+.2),(d/2,h+.2),(0,h+g_)],-w/2+.02,w/2-.02,m); roof(b,w,d,h+.15,g_,"rtile",.35,"x",11,.06,"whtx"); door(b,-.2,-d/2-.02,.12,1.1,2.2,m="oakbz"); [win(b,x,-d/2-.01,1.6,1.25,1.3,-1,"whtz","pane",bars=(1,0)) for x in(-2.9,2.3)]; [win(b,s*(w/2+.01),y,1.6,1.2,1.3,s,"whtz","pane","y",(1,0)) for s in(-1,1) for y in(-1.9,1.7)]; [win(b,s*(w/2+.0),0,h+1.5,1.2,1.2,s,"whtz","pane","y",(1,0)) for s in(-1,1)]; b.box(w*.28,.6,h+g_+.1,.7,.7,1.6,m); return b
    gh("bred",0).obj("gha",(X,4.6,0),bev=.008); gh("bmod",1).obj("ghb",(X-13,6.4,0),bev=0); gh("bbrown",2).obj("ghc",(X+13,6.4,0),bev=0); b=B(); [b.box(X-9+i*.55,-.4,.45,.42,.06,.75,"freshz") for i in range(12)]; [b.box(X+3+i*.55,-.4,.45,.42,.06,.75,"freshz") for i in range(12)]; b.obj("fen",bev=.006); H=fist("FK","cBl",1.3); kn=[c17+.30,c17+.55,c17+.80]; H.rotation_euler=(0,0,-PI/2+.0); 
    g=person("GK","cBl","cBk","cap"); stand(g,c17,X+2.0+1.9,.35,.15); arms(g,c17,(0,0,.1),(1.35,0,.25)); [ (arms(g,t-.10,(0,0,.1),(1.25,0,.55)),arms(g,t,(0,0,.1),(1.45,0,.15))) for t in kn]; visible(H,[(-1,-.5)]); [snd("stone",t,.9,pitch=1.3) for t in kn]
# ================= O: permits 2024 (x=1600) =================
OO=[(c18,c22)]; X=1600
with Set(*OO):
    box("tbo",(X,2,-.05),(16,9,.1),"cBl",0); box("wko",(X,5,2),(20,.1,9),"cBl",0)
    PA=[(c18,c19)]; e=parchment("PRM",(X-.02,-.02,.010),.62,.82,3,False,(-PI/2,0,.08)); [o.data.materials.__setitem__(i,M["paper"]) for o in kids(e) if o.type=="MESH" for i,m in enumerate(o.data.materials) if m.name.startswith("parch")]; [visible(o,PA) for o in kids(e) if o.type=="MESH"]
    PH3=empty("PLN",(X-.07,-.15,.022)); b=B(); [b.bar(a,c,.008,.003,"mapD_") for a,c in(((-.17,-.02,0),(.17,-.02,0)),((-.17,-.02,0),(-.17,.12,0)),((.17,-.02,0),(.17,.12,0)),((-.20,.12,0),(0,.24,0)),((.20,.12,0),(0,.24,0)),((-.17,.12,0),(.17,.12,0)))] if "mapD_" in M else [b.bar(a,c,.008,.003,"cBl") for a,c in(((-.17,-.02,0),(.17,-.02,0)),((-.17,-.02,0),(-.17,.12,0)),((.17,-.02,0),(.17,.12,0)),((-.20,.12,0),(0,.24,0)),((.20,.12,0),(0,.24,0)),((-.17,.12,0),(.17,.12,0)))]; o=b.obj("pln",bev=0); o.parent=PH3; visible(o,PA)
    tm=c18+1.05; H=hand("HSM","cGr",1.0); SMP=[cyl("stk",(0,0,.03),.022,.11,"oakbz",.030,n=20),box("stb",(0,0,-.045),(.16,.10,.045),"cRd",.008)]; parent(SMP,H); H.rotation_euler=(0,-.22,-.2); lk(H,[(c18,(X+.42,-.30,.42)),(tm,(X+.13,-.24,.085)),(tm+.14,(X+.13,-.24,.085)),(tm+.6,(X+.40,-.30,.34)),(c19,(X+.42,-.30,.36))]); [visible(o,PA) for o in kids(H) if o.type=="MESH"]; b=B(); [b.box(X+.13,-.24+s*.036,.018,.15,.006,.002,"cRd") for s in(-1,1)]; [b.box(X+.13+s*.072,-.24,.018,.006,.078,.002,"cRd") for s in(-1,1)]; b.bar((X+.085,-.24,.018),(X+.115,-.262,.018),.010,.002,"cRd"); b.bar((X+.115,-.262,.018),(X+.175,-.218,.018),.010,.002,"cRd"); o=b.obj("smk",bev=0); visible(o,[(tm+.05,c19)]); snd("wood_heavy",tm,1.1,pitch=1.2); PER=empty("PER",(X-.36,.32,.02))
    # two towers of the same height unit: 29 bricks, 28 boards
    PB=[(c19,c22)]; u=.036; q9=random.Random(4)
    for i in range(29):
        t=c19+.05+1.0*i/29; b=B(); b.box(0,0,0,.36,.20,u-.003,"bricksolid%d"%(i%3)); o=b.obj("tb",bev=.003); p=Vector((X-.42,0,u*(i+.5))); keys(o,"location",[(t,p+Vector((0,-.05,.6))),(t+.14,p)],"QUAD"); easein(o); o.rotation_euler[2]=q9.uniform(-.05,.05); visible(o,[(max(c19,t),c22)]); snd("stone",t+.14,.55,pitch=1.4) if i%3==0 else None
    for i in range(28):
        t=c20+.05+.85*i/28; b=B(); b.box(0,0,0,.44,.17,u-.003,"freshx"); o=b.obj("tw",bev=.003); p=Vector((X+.30,0,u*(i+.5))); keys(o,"location",[(t,p+Vector((0,-.05,.6))),(t+.14,p)],"QUAD"); easein(o); o.rotation_euler[2]=q9.uniform(-.05,.05); visible(o,[(max(c20,t),c22)]); snd("wood_light",t+.14,.6) if i%3==0 else None
    m_("ston",(.56,.56,.55),.9); bump(M["ston"],24,.5,.006); m_("ston2",(.46,.46,.47),.9); bump(M["ston2"],24,.5,.006); S9=[]
    for j in range(7):
        for i in range(7-(j%2)):
            t=c21+.10+.028*(j*7+i); b=B(); b.box(0,0,0,.33,.22,.205,("ston","ston2","ston")[(i+j)%3]); o=b.obj("ts",bev=.006); p=Vector((X-1.0+(i+.5*(j%2))*.345,.95,.1025+.21*j)); keys(o,"location",[(t,p+Vector((0,0,1.2))),(t+.16,p)],"QUAD"); easein(o); visible(o,[(t,c22)]); snd("stone",t+.16,.7,pitch=.8) if (j*7+i)%6==0 else None
    BRK=empty("BRK",(X-.42,0,u*29+.07)); WOD=empty("WOD",(X+.30,0,u*28+.07)); PEQ=empty("PEQ",(X-1.30,0,.10))
# ================= P: never gave up on wood (x=1700) =================
PP=[(c22,c23)]; X=1700
with Set(*PP):
    ground("gp",(X,24,0),240,160,"meadow"); forest(X-65,X+65,24,54,130,PP,"pine",(1.0,1.6),6); hills(X,78,320,50,20,"foli2",PP,5); VH=[FH,whouse(6.6,5.4,3.0,2.4,"old","shin","oakbz","oakbz","pane",True,(-2.1,2.1),True,bars=(1,1)).mesh("ah"),whouse(6.2,4.8,2.9,2.2,"butter","rtile","whtz","sagez","pane",True,(-2.05,2.05),True,bars=(1,2)).mesh("yh2")]
    for i,(x,y,k,rz) in enumerate(((-10.5,8,1,.18),(-1.6,6.6,0,.0),(7.6,8.2,2,-.15),(-16,16,0,.3),(-5.5,16.5,2,0),(4.2,17,1,0),(14,16,0,-.3))): o=inst("vh",VH[k],(X+x,y,0),rz); bevel(o,.008) if i<3 else None
    b=B(); b.box(X,-.9,.03,200,3.0,.05,"dirt"); b.obj("way",bev=0); [smoke(X+x+1.9,y+.2,7.7,PP,n=6,h=3,s=.6,col="white",w=.1,drift=(.7,.1),per=2.4,seed=i) for i,(x,y) in enumerate(((-1.6,6.6),(7.6,8.2),(-10.5,8)))]
    g=person("VA","cRd","cBk","cap"); walk(g,c22,c23,(X-4.5,-.8),(X-1.4,-.8),step="step_gravel",vol=.5); lg=B(); lg.cyl(0,.35,1.52,.12,2.2,"trunk",14,rot=(PI/2,0,0)); [lg.cyl(0,.35+s*1.105,1.52,.105,.02,"cut",14,rot=(PI/2,0,0)) for s in(-1,1)]; o=lg.obj("lgs",bev=0); o.parent=g["root"]; o.location=(.24,0,0); arms(g,c22,None,(2.6,.3,.9)); arms(g,c23,None,(2.6,.3,.9)); g=person("VB","cGr","cBr","brim"); stand(g,c22,X+3.2,1.9,PI*.7); [arms(g,c22+.55*k,(.5,0,.4),(1.0 if k%2 else 2.6,0,.4)) for k in range(6)]; ax=empty("ax"); b=B(); b.box(0,0,.0,.045,.045,.85,"freshz"); b.box(0,.10,.36,.035,.24,.15,"nailb"); b.obj("axo",bev=.006).parent=ax; ax.parent=g["elR"]; ax.location=(0,.05,-.30); ax.rotation_euler=(-1.4,0,0); b=B(); stump(b,X+2.75,1.35,.15,.30); [b.cyl(X+3.9+.3*(i%4)+.15*(i//4),2.6,.16+.27*(i//4),.14,.7,"cut",12,rot=(PI/2,0,0)) for i in range(10)]; b.obj("blk",bev=0)
[snd("chop",c22+.55*k+.0,.9) for k in(1,3)]
# ================= Q: where the forest stayed (x=1900) =================
QQ=[(c23,54)]; X=1900
with Set(*QQ):
    HE=lambda x,y:3.0*noise.noise((x*.02,y*.02,4))+(max(0,y-100)*.12); terrain("TE",X,110,460,280,90,lambda x,y,N:HE(x,y),"foli2"); HP=[(-8,20),(3,14),(14,26),(-19,38),(-2,38),(25,48),(9,52),(-32,62),(-10,64),(38,72),(16,78)]; q3=random.Random(8)
    for j in range(32):
        for i in range(-25,26):
            y=-6+j*4.6+max(0,j-14)**1.7*.5; x=X+i*4.8*(1+.016*max(0,j-10))+(j%2)*2.3+q3.uniform(-1,1)
            if abs(x-X)>17+y*.85 or any(math.hypot(x-X-a,(y-c+2.5)*.8)<7.2 for a,c in HP): continue
            inst("e",pine_(i%3) if (i*7+j*5)%5 else tree_((i+j)%3),(x,y+q3.uniform(-1,1),HE(x,y)-.3),q3.uniform(0,6),q3.uniform(.85,1.25))
    for k,(a,c) in enumerate(HP): o=inst("hf",VH[(0,0,2,0,1,0,2,0,0,1,0)[k]],(X+a,c,HE(X+a,c)-.1),q3.uniform(-.3,.3)); bevel(o,.008) if k<3 else None; ti=inst("cl",ground.__self__ if False else FH,(0,0,-400)) if False else None
    [smoke(X+a+1.9,c+.2,HE(X+a,c)+7.6,QQ,n=7,h=4,s=.9,col="white",w=.1,drift=(1.2,.1),per=2.8,seed=k) for k,(a,c) in enumerate(HP[:7])]
snd("bird",c23+.9,.6); snd("leaves",c23+1.6,.5)
# ================= light, camera =================
mood([(0,"day"),(c1,"studiob"),(c3,"morning"),(c4,"noon"),(c5,"studio"),(c6,"dusk"),(c7,"day"),(c9,"studio"),(c10,"noon"),(c11,"studiob"),(c12,"day"),(c13,"studiob"),(c14,"morning"),(c16,"studiob"),(c17,"day"),(c18,"studiob"),(c22,"day"),(c23,"morning")])
fstop([(0,8),(c1,10),(c3,8),(c9,10),(c10,8),(c18,10),(c22,8)])
X=1600
shots([(0,(-3.4,-5.6,1.7),(-1.6,2,1.7),(-2.9,-4.9,1.6),(-1.4,2,1.6)),
 (c1,(99.85,-1.12,.86),(100.05,.0,.05),(99.95,-.98,.76),(100.08,.0,.05)),
 (c2,(100.12,-.86,.52),(100.20,.02,.10),(100.18,-.72,.44),(100.21,.02,.12)),
 (c3,(200.5,-10.5,2.0),(202.0,0,2.2),(203.5,-9.4,1.8),(204.5,0,2.2)),
 (c4,(399.2,-8.6,4.6),(400.3,1.8,.9),(400.2,-7.6,4.0),(400.5,1.8,.95)),
 (c5,(499.2,-4.9,1.75),(499.95,.6,1.45),(499.7,-4.2,1.7),(500.05,.6,1.50)),
 (c6,(598.0,-5.6,1.75),(599.6,1.2,1.45),(598.4,-4.7,1.6),(599.4,1.0,1.35)),
 (c7,(700,-13,6.5),(700,10,2.0),(700.4,-17,11),(700,16,1.6)),
 (c8,(899.0,-9.4,3.2),(900.3,2,2.2),(899.6,-10.6,3.0),(900.3,2,2.9)),
 (c9,(1000.05,-1.05,.68),(1000.10,.14,.17),(1000.18,-.86,.60),(1000.20,.16,.19)),
 (c10,(1098.4,-9.6,1.5),(1100.2,4,2.9),(1099.6,-7.6,1.6),(1100.2,4,2.9)),
 (c11,(1200.2,-3.6,4.6),(1200.2,.05,.0),(1200.4,-2.5,3.3),(1200.35,.55,.05)),
 (c12,(1299.0,-19.5,12.5),(1300.0,10.5,1.0),(1300.0,-17.5,11.5),(1300.2,10.5,1.2)),
 (c13,(1200.0,-2.4,3.2),(1200.0,.35,.05),(1199.7,-1.7,2.5),(1199.75,.55,.05)),
 (c14,(1397.0,-17.5,2.3),(1400,8,6.8),(1398.2,-16.0,2.1),(1400,8,6.9)),
 (c15,(1403.6,-7.5,1.5),(1400.2,6,6.6),(1402.8,-6.6,1.5),(1400.2,6,7.6)),
 (c16,(1200.2,-3.8,3.0),(1200.0,-1.4,.0),(1200.05,-3.3,2.4),(1199.98,-1.25,.05)),
 (c17,(1498.6,-8.8,2.2),(1500.4,4,2.9),(1499.0,-7.8,2.1),(1500.4,4,2.9)),
 (c18,(X-.05,-1.10,.92),(X+.0,-.04,.04),(X+.05,-.94,.76),(X+.03,-.08,.04)),
 (c19,(X-.55,-1.75,.95),(X-.25,0,.50),(X-.35,-1.95,.92),(X-.15,0,.50)),
 (c20,(X+.15,-2.05,.95),(X-.05,0,.50),(X+.05,-2.15,.92),(X-.06,0,.50)),
 (c21,(X-.05,-2.35,1.20),(X-.04,.2,.56),(X+.05,-2.65,1.30),(X-.02,.3,.60)),
 (c22,(1698.2,-9.8,2.2),(1699.2,6,2.9),(1699.4,-8.8,2.1),(1699.6,6,2.9)),
 (c23,(1899,-15,15),(1900,30,5),(1900,-9,13),(1900.6,32,5.5))],END)
cut_holds(CUT)
finish(END,{"Y08":(Y08,(0,0,0)),"PCS":(PCS,(0,0,0)),"LBS":(LBS,(0,0,0)),"SWE":mp.anchor("SWE"),"NIN":(NIN,(0,0,0)),"NOR":mp.anchor("NOR"),"TRE":(TRE,(0,0,0)),"DEU":mp.anchor("DEU"),"PER":(PER,(0,0,0)),"BRK":(BRK,(0,0,0)),"WOD":(WOD,(0,0,0)),"PEQ":(PEQ,(0,0,0))})
