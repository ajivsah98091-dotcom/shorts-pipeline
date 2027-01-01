"""Ugna part 6, 0 to 8.208 s (197 pictures): he runs: feet / lane / field / river bank, Ugna! Ugna! / people stare at him."""
exec(open("/home/user/real/ubase.py").read()); T0=0
cuts([0,1.583,2.167,2.958,5.917]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); exec(open("/home/user/real/uwild.py").read()); see()
house(); yard(); walls(); front(); back(); mark([0,1,4])
u,ur=ugna(); v,vr=poet(); VS=figs(v,vr,"V",(0,1,2,3,4)); NS={i:twin(v,vr,"N%d"%i) for i in range(3)}; cast(VS); [only(r,[4]) for r in NS.values()]; only(ur,[99]); only(vr,[99]); see()
sunny(-78,13,e=4.6,col=(1,.60,.32),sky=.95); softsky(); day(jump(2.0,1.9,1.6,1.2,2.0)); see()
du=puffmat("dust",(.86,.66,.46),.42)
# 0 bare feet run out of the gate, the lota in his hand
p0=runner(VS[0],0,.0,-8.1,0,speed=3.0); dressV(VS[0],F(.8)); hold_lota(VS[0],F(.8)); [puffs("ft%d"%i,du,6,(p0(.10+.32*i)[0]+.06*(-1)**i,p0(.10+.32*i)[1]-.10,.03),(0,.25,.22),.8,.04,.34,t0=.10+.32*i,t1=.30+.32*i,seed=i+3,spread=.07) for i in range(5)]; mark([0])
# 1 the lane between the huts
p1=runner(VS[1],1,-1.0,-11.0,-8,speed=3.3,phase=.3); dressV(VS[1],mid(1)); hold_lota(VS[1],mid(1)); mark([1])
# 2 through the field
FX,FY=300,0; field(FX,FY,15,22,path=.34); land("fsoil",FX-60,FX+60,FY-60,FY+60,FLO_,.06,.4,90,z=-.02); q=random.Random(4); [leafy(FX+a,FY+b,h,seed=90+i,n=9000,leaf=.17) for i,(a,b,h) in enumerate(((-13,-26,8),(-4,-30,9),(6,-27,8),(15,-29,10)))]; slab("farg",FLO_,FX-200,FX+200,FY-260,FY-50,-.3,-.05,cell=40,bev=0); mark([2])
p2=runner(VS[2],2,FX,FY+4.5,0,speed=3.2,phase=.1); dressV(VS[2],mid(2)); hold_lota(VS[2],mid(2)); mark([2])
# 3 at the river: he calls over the water
RX,RY=-300,0; land("bank",RX-30,RX+30,RY-3.2,RY+14,FLO_,.10,.45,150,f=lambda x,y:-.14*max(0,min(1,(RY-.6-y)/1.6))); water("riv",RX-300,RX+300,RY-90,RY-1.2,z=-.09); slab("far3",MUD,RX-300,RX+300,RY-130,RY-88,-.4,.5,cell=20,amp=.3,bev=.1); [leafy(RX+a,RY+b,h,seed=70+i,n=8000,leaf=.24,z=.3) for i,(a,b,h) in enumerate(((-30,-94,9),(-16,-93,11),(-3,-96,9),(9,-93,12),(24,-95,10),(40,-94,11),(-46,-94,11)))]; rg=tuft("reed",grassm("reedm",(.12,.14,.04)),120,.30,(.5,1.2),.005,9,.2); [inst(rg,(RX+a,RY+b,-.10),a,.9+.1*(a%2)) for a,b in((-2.9,-1.1),(-2.3,-1.3),(-3.6,-.9),(2.6,-1.2),(3.3,-.95),(4.1,-1.3),(-4.6,-1.2))]; rg.location=(RX-3.3,RY-1.35,-.10); mark([3])
A=Actor(VS[3],ground=-.005); hu,hw=empty("HU"),empty("HW"); A.grip("r",hu); A.grip("l",hw); A.curl("r",64); A.curl("l",22); C1,C2=4.05,4.98
def fn(f,t):
    k=tr(t,(3.0,0),(3.5,1)); c=max(tr(t,(C1-.15,0),(C1+.08,1),(C1+.55,.25)),tr(t,(C2-.15,0),(C2+.08,1),(C2+.7,.3))); y=RY+.9-1.15*tr(t,(2.9,0),(3.7,1)); w=math.sin(t*2.1); at(hu,f,(RX-.36-.05*c,y-.24-.10*c,1.16+.52*k+.07*c)); at(hw,f,(RX+.30+.16*c,y-.30-.10*c,1.12+.32*c)); A.pose(f,RX,y,0,spread=2,drop=.03+.01*c,feet=((.18*math.sin(t*9)*(1-k),0,0),(-.18*math.sin(t*9)*(1-k),0,0)),bend=(4+4*c,4+5*c+w,3+3*c),neck=-3-4*c,head=(-4-7*c,8*math.sin(t*1.2),0),armL=(30,56,-50,0),armR=(24,70,-40,0))
each(fn); dressV(VS[3],mid(3)); S.frame_set(mid(3)); l3=hold_lota(VS[3],mid(3)); mark([3])
# 4 people at the wall stare; he runs past
red=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.62,.14,.08),name="redc"); och=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.80,.60,.30),name="ochc")
grn=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.22,.34,.24),name="grnc"); brn=ph.tex(["rough_linen","cotton_jersey"],.35,tint=(.42,.27,.17),name="brnc"); [recolor(NS[i_],"pshawl",m_) for i_,m_ in((0,brn),(1,grn),(2,red))]
for i,(x,y,fa) in enumerate(((-.55,-10.1,-12),(.10,-10.35,8),(.80,-10.0,30))):
    r=NS[i]; A=Actor(r,ground=-.03); [A.curl(s,26) for s in "lr"]
    def fn(f,t,r=r,A=A,x=x,y=y,fa=fa,i=i): u_=t-t0(4); w=math.sin(t*1.9+i*2); k=tr(u_,(.5+.2*i,0),(1.1+.2*i,1)); A.pose(f,x+.02*w,y,fa-22*k,spread=-2,drop=.02,bend=(2,2+w,2),neck=3,head=(3,(-26 if i<2 else -18)*k+(22 if i==1 else 0)*tr(u_,(1.3,0),(1.7,1)),0),armL=(46,-3,-20,14),armR=(44 if i!=2 else 30,6+(40 if i==2 else 0)*k,-24-(20 if i==2 else 0)*k,12))
    each(fn); turban(v,r,mid(4),(och,brn,red)[i],seed=i+2); dhotiback(v,r,f=mid(4),m=shawlm)
p4=runner(VS[4],4,2.1,-14.4,-102,speed=2.3); dressV(VS[4],mid(4)); hold_lota(VS[4],mid(4)); mark([4])
camera([(42,4,(0,0,1),(0,-1,1),(0,0,1),(0,-1,1))]*3+[(34,5.0,(RX+1.15,RY+3.6,1.62),(RX-.10,RY-2.5,1.32),(RX+.70,RY+2.7,1.58),(RX-.10,RY-2.5,1.36)),(40,3.6,(.62,-7.3,1.62),(-.30,-13.0,1.28),(.45,-7.9,1.60),(-.55,-13.0,1.28))],shake=.004)
track(0,36,3.6,lambda t:(1.45,p0(t)[1]-1.45,.48),lambda t:(-.02,p0(t)[1]+.02,.52)); track(1,34,4.0,lambda t:(p1(t)[0]+.45,p1(t)[1]+2.5,1.55),lambda t:(p1(t)[0]-.1,p1(t)[1]-2,1.15),.012); track(2,36,3.6,lambda t:(p2(t)[0]+.75,p2(t)[1]+2.5,1.45),lambda t:(p2(t)[0]-.05,p2(t)[1]-1.5,1.05),.012)
save(list(VS.values())+list(NS.values())+[hu,hw],exposure=.10)
