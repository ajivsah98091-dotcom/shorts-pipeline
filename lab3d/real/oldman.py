"""10KF 11, 26.20 to 32.95 s: twenty years of insurance, one loaf of bread."""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/base.py").read()); exec(open("/home/user/real/crew.py").read()); exec(open("/home/user/real/room.py").read())
VARY=0; cuts([0,1.55,3.15,4.75]); rr=random.Random(6); BX=20
# ---------- insurance office (x 0) and bakery (x 20): he looks at us over the counter ----------
back(0,3.4); K=Mesh()
for x in(-2.9,2.35):      # shelves full of files
    K.box("darkw",x-.62,x+.62,2.95,3.38,0,2.5)
    for z in(.35,.75,1.15,1.55,1.95): K.box("paper",x-.56,x+.56,2.90,2.95,z,z+.30); K.box("brass",x-.10,x+.10,2.88,2.90,z+.12,z+.17); [K.box("darkw",x+q-.008,x+q+.008,2.885,2.95,z,z+.30) for q in(-.28,0,.28)]
K.box("darkw",-1.95,-1.60,3.30,3.40,1.3,2.6); K.done(.006); H0=counter(0,0)
for x in(-1.2,1.35): pendant(x,1.7,2.35,3.4,26)
back(BX,3.4,"curtain",((-2.9,2.4),(.75,2.4)),floor="slab"); H1=counter(BX,0,top="marble",m="darkw"); K=Mesh()
K.box("darkw",BX-.42,BX+.62,3.36,3.42,0,2.75); K.box("day",BX-.30,BX+.50,3.33,3.37,1.05,2.45); K.box("brass",BX-.36,BX-.30,3.28,3.36,1.0,1.12); K.done(.006); pendant(BX-1.0,1.5,2.35,3.4,24); pendant(BX+1.2,1.5,2.35,3.4,24)
lathe("scale",[(0,0),(.09,0),(.09,.02),(.02,.04),(.015,.20),(.13,.21),(.14,.235),(.135,.235),(.12,.215),(0,.212)],brass,40,(BX+.78,-.02,H1))
P={}
P["old"]=person("OLD","clerk",(.44,.40,.34),"old_caucasian_male","short04",dict(eyebrows_left_inner_up=.35,eyebrows_right_inner_up=.35,mouth_corner_puller=.45),age=1.0,weight=.42,muscle=.4,height=.46)
P["old2"]=person("OLDB","clerk",(.44,.40,.34),"old_caucasian_male","short04",dict(eyebrows_left_inner_up=.95,eyebrows_right_inner_up=.95,mouth_open=.22,mouth_corner_depressor=.7,eye_left_opened_up=.3,eye_right_opened_up=.3),age=1.0,weight=.42,muscle=.4,height=.46)
P["cle"]=person("CLE","clerk",(.36,.36,.40),"middleage_caucasian_male","short02",dict(),age=.6,weight=.5,muscle=.5,height=.54)
P["bak"]=person("BAK","baker",(.92,.90,.85),"middleage_caucasian_male","short04",dict(),age=.6,weight=.68,muscle=.55,height=.55)
P["w1"]=person("W1","lady",(.40,.30,.30),"young_caucasian_male2","short04",dict(),gender=0,age=.6,weight=.5,muscle=.4,height=.48)
P["w2"]=person("W2","jacket",(.40,.40,.36),"young_caucasian_male","short04",dict(),age=.6,weight=.5,height=.55)
grey(P["old"][0]); grey(P["old2"][0])
A={k:Actor(r,0) for k,(b,r) in P.items()}; T={}
for k in("old","old2","cle","bak"):
    for s_ in "lr": T[k+s_]=empty("T"+k+s_); A[k].grip(s_,T[k+s_]); A[k].fist(s_,22 if k!="old2" else 14)
for k in("w1","w2"): [A[k].fist(s_,24) for s_ in "lr"]
# ---------- the policy ----------
im=Image.new("RGB",(900,1240),(206,190,146)); d=ImageDraw.Draw(im); K_=(56,44,34); RD=(140,36,26)
d.rectangle([40,40,860,1200],outline=K_,width=8); d.rectangle([60,60,840,1180],outline=K_,width=3); d.text((450,170),"VERSICHERUNG",font=FO(84),fill=K_,anchor="mm"); d.line([(120,240),(780,240)],fill=K_,width=4); d.text((450,350),"1903 – 1923",font=FO(112),fill=RD,anchor="mm")
for i in range(20):      # one stamp for every year
    x,y=150+(i%5)*150,520+(i//5)*130; d.rectangle([x-58,y-46,x+58,y+46],outline=K_,width=3); d.text((x,y),str(1903+i+(1 if i>9 else 0) if 0 else 1904+i),font=FO(40),fill=K_,anchor="mm"); d.ellipse([x-40+7*(i%3),y-40,x+40+7*(i%3),y+40],outline=RD,width=5)
d.text((450,1090),"20 JAHRE",font=FO(76),fill=K_,anchor="mm"); im.save("/tmp/real/pol.png"); pol=sheet("policy",.24,.33,pic("/tmp/real/pol.png","polm"),.003)
hp=heap(46,"payout",.30,.16); hb=heap(40,"pay",.30,.17,r=random.Random(5),top_=4); lf=loaf(); lf.rotation_mode="XYZ"
for f in range(1,N+1):
    t=(f-1)/FPS; s=shot(f); u=t-CUT[s]; br=.5*math.sin(t*1.8)
    o=A["old"]; o2=A["old2"]; c=A["cle"]; b=A["bak"]
    # policy: he holds it, then puts it on the counter; the clerk turns it round in the close picture
    if s==0:
        k=tr(u,(.55,0),(1.25,1)); p=Vector((.0,.36,1.20)).lerp(Vector((0,.02,H0+.004)),k); at(pol,f,p,(tr(u,(.55,62),(1.25,0)),0,180 if 0 else 0)); hl,hr2=p+Vector((.15,.07,-.02+.05*k)),p+Vector((-.15,.07,-.02+.05*k))
        o.pose(f,0,.62,0,z=0,drop=.03,bend=(6+7*k,6+5*k,8),neck=6,head=(tr(u,(0,-2),(.5,-4),(1.0,-20)),0,0),armL=(42,30,-70,30),armR=(42,30,-70,30))
    else:
        if s==1: at(pol,f,(0,.0,H0+.004),(0,0,3)); 
        k=tr(u,(.35,0),(.9,1)) if s==2 else 0; hl,hr2=Vector((.36,.24,H0+.07)).lerp(Vector((.33,.12,H0+.17)),k),Vector((-.36,.24,H0+.07)).lerp(Vector((-.33,.12,H0+.17)),k)
        if s==1: hr2=Vector((-.10+.16*tr(u,(.2,0),(1.4,1)),.235+.01*math.sin(u*9),H0+.085)); hl=Vector((.24,.26,H0+.07))
        o.pose(f,0,.62,0,z=0,drop=.03,bend=(5,5+3*k,5),neck=5,head=(tr(u,(0,-20),(.45,-3),(1.2,-8)),6*math.sin(u*3) if s==2 else 0,0),armL=(42,30,-70,30),armR=(42,30,-70,30))
    at(T["oldl"],f,hl); at(T["oldr"],f,hr2)
    # clerk, from the left behind the counter
    if s==1:
        k=tr(u,(.10,0),(.45,1),(1.1,1),(1.5,.6)); at(T["cler"],f,Vector((.45,-.40,1.05)).lerp(Vector((.14,-.13,H0+.075)),k)+Vector((0,.10*math.sin(max(0,u-.45)*4)*k,0))); at(T["clel"],f,(-.55,-.45,1.0))
    else:
        k=tr(u,(.0,0),(.55,1)); at(T["cler"],f,Vector((-1.10,-.16,H0+.12)).lerp(Vector((-.42,-.16,H0+.10)),k)); at(T["clel"],f,Vector((-1.18,.06,H0+.12)).lerp(Vector((-.46,.04,H0+.10)),k))
    c.pose(f,-.98 if s!=1 else .1,-.62,180+(-52 if s!=1 else 0),z=0,bend=(10,8,6),neck=4,head=(12,0,0),armL=(42,30,-70,30),armR=(42,30,-70,30))
    k=tr(u,(0,0),(.60,1)); at(hp,f,Vector((-.78,-.02,H0)).lerp(Vector((0,-.02,H0)),k) if s==2 else (0,-.02,H0),(0,0,4))
    # bakery: he pushes the heap over, one loaf comes back
    k=tr(u,(.05,0),(.75,1)); g=tr(u,(.85,0),(1.35,1)); p=Vector((BX-.36,-.34,1.12)).lerp(Vector((BX-.03,.03,1.12)),k).lerp(Vector((BX-.02,.33,1.11)),g); at(lf,f,p,(-14*g,0,tr(u,(0,40),(.75,0)))); at(hb,f,(BX+.40,-.03,H1),(0,0,-3))
    q=tr(u,(.25,0),(.80,1)); w=.004*math.sin(u*9)*g; hl=Vector((BX+.38,.26,H1+.10)).lerp(p+Vector((.16,.04,-.035+w)),q); hr2=Vector((BX-.38,.30,H1+.10)).lerp(p+Vector((-.16,.04,-.035+w)),q); at(T["old2l"],f,hl); at(T["old2r"],f,hr2)
    o2.pose(f,BX,.68,0,z=0,drop=.04,bend=(3+2*g,3+2*g,3+2*g),neck=4+3*g,head=(tr(u,(0,-8),(.4,2),(1.0,16),(1.45,14),(1.95,-10)),tr(u,(0,14),(.6,0)),tr(u,(1.2,0),(1.9,5))),armL=(42,30,-70,30),armR=(42,30,-70,30))
    k2=tr(u,(.92,0),(1.4,1)); hb_=Vector((BX-.36,-.34,1.12)).lerp(Vector((BX-.03,.03,1.12)),k)+Vector((-.12,-.13,-.05)); at(T["bakr"],f,hb_.lerp(Vector((BX-.62,-.40,1.0)),k2)); at(T["bakl"],f,(BX-.80,-.28,1.02)); b.pose(f,BX-.50,-.56,180-38,z=0,bend=(9,9,7),neck=2,head=(10,0,0),armL=(42,30,-70,30),armR=(42,30,-70,30))
    for i,(k_,x,y,fc) in enumerate((("w1",BX+.72,1.65,12),("w2",BX-.62,1.95,-14))): w_=math.sin(t*1.2+i*2); A[k_].pose(f,x,y,fc,z=0,sway=.02*w_,bend=(3,3,2),head=(2,12*w_,0))
    for k_ in("old","old2","cle","bak"): A[k_].hold("l",f,1); A[k_].hold("r",f,1)
only(pol,(0,1)); only(hp,(2,)); only(P["cle"][1],(2,)); point(A['old'],'r',F(CUT[1])); A['old'].fist('r',22,F(CUT[1])-1); A['old'].fist('r',22,F(CUT[2])); 
ph.sky(["kloofendal_28d_misty_puresky"],.35)
for ox,sp in((0,(0,1,2)),(BX,(3,))):
    fill((ox-1.5,-1.7,2.4),(ox,.5,1.2),95,1.5,(1,.90,.76),sp); fill((ox+1.7,1.6,2.7),(ox,.5,1.3),75,1.0,(1,.70,.42),sp); fill((ox-1.9,2.9,2.0),(ox,.6,1.3),90,1.5,(1,.93,.82),sp)
fill((-.5,-.9,2.0),(0,0,1.0),22,.7,(1,.88,.7),(1,))
camera([(52,2.4,(.36,-1.80,1.34),(.0,.52,1.34),(.22,-1.50,1.34),(.0,.50,1.32)),
 (50,3.0,(.02,-.72,1.78),(.01,.02,H0),(.015,-.56,1.60),(.01,.02,H0)),
 (42,2.8,(.58,-1.80,1.48),(.02,.42,1.27),(.42,-1.50,1.44),(.0,.42,1.30)),
 (50,2.4,(BX+.10,-1.65,1.42),(BX+.02,.52,1.28),(BX-.04,-1.10,1.40),(BX+.0,.56,1.36))],.004)
save([a.r for a in A.values()]+[pol,hp,hb,lf]+list(T.values()))
