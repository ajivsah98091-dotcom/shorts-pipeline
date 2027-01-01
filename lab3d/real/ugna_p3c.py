"""Ugna part 3, 24.417 to 33.5 s (218 pictures): the hair still drips / every drop shines in the dust / the poet sees them / the lota slips out of his hand."""
exec(open("/home/user/real/ubase.py").read()); T0=24.417
cuts([0,26.75-T0,29.333-T0,31.667-T0]); exec(open("/home/user/real/uyard.py").read()); exec(open("/home/user/real/uplain.py").read())
br=brass(); br.use_fake_user=True; keep(); exec(open("/home/user/real/uma.py").read()); plain(12.0,-.5,3.0,n=640,az=-25,el=52); stones(140,x=6,y0=-3,y1=9); bt=bigtree(); only(bt,[3]); haze((-42,-85),(.10,.30),col=(1,.88,.70),e=1.0); hills(-150,9,(.80,.66,.52),5)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(900,300,1)
for k_,(x_,y_,s_) in enumerate(((-14,-46,1.6),(17,-70,1.7))): baretree(x_,y_,s_,seed=11+k_)
u,ur=ugna(); v,vr=poet(); US=figs(u,ur,"U",(0,1,2)); VS=figs(v,vr,"V",(2,3)); cast(US,VS); only(ur,[99]); only(vr,[99]); see()
PX,PY=TX+.05,TY-.46; UX,UY=PX+.42,PY-1.62
def sit(P,f,w=0,lean=0,nod=0,yaw=0): P.pose(f,PX,PY,0,spread=9,drop=.78,feet=((.50,0,0),(.42,0,0)),bend=(4+lean,4+lean+w,3+lean),neck=0,head=(nod,yaw,0),armL=(44,24,-50,24),armR=(40,40,-60,20))
def servant(i,k=1,still=0):
    A=Actor(US[i],ground=.0); A.curl("l",24); A.curl("r",24); each(lambda f,t:A.pose(f,UX,UY,186,spread=-2,drop=.03,feet=((.06,0,4),(-.06,0,4)),bend=(4,4+(0 if still else .8*math.sin(t*1.7)),3),neck=10,head=(14,0,0),armL=(47,-2,-14,8),armR=(47,-2,-14,8))); return A
# 0 the tips of his hair: drop after drop
servant(0,still=1); J=jata_down(u,US[0],f=5,front=.50,length=.46); HB=bonepos(US[0],"head"); print("HEAD",tuple(HB)); W=sorted([tuple(q.co) for q in J.data.vertices if q.co.y>HB.y+.07 and abs(q.co.x-HB.x+.02)<.10],key=lambda c:c[2]); TIP=[]
for c in W:
    if all(math.hypot(c[0]-d[0],c[1]-d[1])>.028 for d in TIP): TIP.append(c)
    if len(TIP)==5: break
print("TIPS",TIP); cx,cy,cz=[sum(c[i] for c in TIP)/len(TIP) for i in range(3)]
for i,c in enumerate(TIP): [falldrop((c[0],c[1],c[2]-.006),a,r=.0046) for a in(.35+.42*i,.35+.42*i+1.35)]
dhotiback(u,US[0],f=5,front=True); lightat((cx,cy+.10,cz-.10),.5); mark([0])
# 1 they fall into the dust, and every one lights up a place
servant(1); dhotiback(u,US[1],f=mid(1),front=True); D_=[(UX-.10,UY+.33),(UX+.07,UY+.41),(UX-.02,UY+.24)]; HT=[27.55-T0,28.17-T0,28.80-T0]
for (x,y),t in zip(D_,HT): falldrop((x,y,1.15),t-.4818,r=.0075); drops(16,lambda q_,x=x,y=y:(x,y,.02),lambda q:(q.gauss(0,.35),q.gauss(0,.35),q.uniform(.5,1.3)),t,t+.05,.0,seed=int(t*100),me=drop(.0026))
mark([1]); [spot(x,y,t,r=.17) for (x,y),t in zip(D_,HT)]; mark([1,2])
# 2 the poet sees them: from behind him, over his shoulder
servant(2); jata_down(u,US[2],f=mid(2),front=.46,length=.44); dhotiback(u,US[2],f=mid(2),front=True); P=Actor(VS[2],ground=.0); h3=empty("H3"); P.grip("r",h3); P.curl("r",60); P.curl("l",30); l2,m2=fullota("LOTA2",em=1.6); GX,GY=PX-.30,PY-.66
def fn(f,t): t-=t0(2); w=math.sin(t*2.2); k=tr(t,(.25,0),(1.0,1)); at(h3,f,(GX,GY+.18,.72)); at(l2,f,(GX,GY+.02,.495),(2*w,2*w,140)); sit(P,f,.6*w,2+3*k,-6+20*k,-10)
each(fn); bunhair(v,VS[2],f=mid(2)); drape(v,VS[2],f=mid(2))
for i,(x,y,t) in enumerate(((UX-.16,UY+.50,.55),(UX+.12,UY+.30,1.25),(UX-.05,UY+.55,1.9))): falldrop((x,y,1.15),t0(2)+t-.4818,r=.008); spot(x,y,t0(2)+t,r=.17)
mark([2])
# 3 the lota slips out of his fingers; slowly; the water keeps shining
P3=Actor(VS[3],ground=.0); h4=empty("H4"); P3.grip("r",h4); P3.curl("l",30); l3,m3=fullota("LOTA3",em=2.6); X3,Y3=PX-.05,PY-.72; TD=32.70-T0; G=1.75; Z3=.50; TL=math.sqrt(2*(Z3-.07)/G)
each(lambda f,t:(at(h4,f,(X3,Y3+.18,.725)),sit(P3,f,0,0,-14))); S.frame_set(mid(3)); p_=bonepos(VS[3],'middle_02_r'); HX3,HY3,HZ3=X3,Y3+.18,.725; X3,Y3,Z3=p_.x+.01,p_.y-.095,p_.z-.222; TL=math.sqrt(2*(Z3-.07)/G); print('HAND3',tuple(p_))
def fn(f,t):
    u=max(0,t-TD); k=min(1,u/TL); z=Z3-.5*G*min(u,TL)**2; w=math.sin(t*26)*.004*tr(t,(t0(3),0),(TD-.3,1),(TD,1),(TD+.1,0)); P3.curl("r",tr(t,(TD-.10,60),(TD+.18,14)),f); at(h4,f,(HX3+w,HY3,HZ3+w+.03*tr(t,(TD,0),(TD+.4,1)))); sit(P3,f,0,0,-14); at(l3,f,(X3+w-.06*k,Y3+.02-.05*k,z),(-16*k,-58*k**1.3,140+30*k))
each(fn); bunhair(v,VS[3],f=mid(3)); drape(v,VS[3],f=mid(3)); q=random.Random(4); dm_=ball("wd",1,shinem,2); dm_.hide_render=True
for i in range(280):   # the water leaves the falling lota: slower than the lota, it hangs in the air
    o=bpy.data.objects.new("wdrop",dm_.data); C.objects.link(o); b=TD+q.uniform(.06,TL+.25); zb=Z3-.5*G*min(b-TD,TL)**2; kb=min(1,(b-TD)/TL); p=Vector((X3-.06*kb-.085*kb-.02+q.gauss(0,.022),Y3-.03+q.gauss(0,.03),zb+.20-.07*kb+q.gauss(0,.01))); v_=Vector((-.10-.30*kb+q.gauss(0,.10),q.gauss(-.04,.10),-.25*(b-TD)+q.uniform(.0,.55))); r_=.0016+.0048*q.random()**2.2
    def fn(f,t,o=o,b=b,p=p,v_=v_,r_=r_): u=t-b; s=0 if u<0 else min(1,u*14); c_=p+v_*max(0,u)+Vector((0,0,-.5*G*.55*max(0,u)**2)); s=0 if c_.z<.01 else s; o.location=c_; o.scale=(r_*s,r_*s,r_*s*(1+min(.8,abs(v_.z-G*.55*u)))); o.keyframe_insert("location",frame=f); o.keyframe_insert("scale",frame=f)
    each(fn)
lg=lightat((X3-.16,Y3-.05,.40),3.0,keys=((TD-.2,.25),(TD+.5,1.5))); mark([3])
fill((PX+2.2,PY+1.0,1.7),(PX,PY,.8),30,1.4,(1,.92,.80),spans=[2]); fill((X3-1.3,Y3-1.2,1.2),(X3,Y3,.4),14,1.0,(1,.93,.82),spans=[3])
camera([(85,5.6,(cx-.50,cy+.78,cz+.05),(cx+.01,cy-.03,cz+.045),(cx-.40,cy+.74,cz-.03),(cx+.01,cy-.03,cz+.005)),
        (60,3.6,(UX-.62,UY+1.15,.30),(UX-.01,UY+.24,.10),(UX-.46,UY+1.02,.24),(UX-.01,UY+.28,.08)),
        (38,4.0,(PX+.10,PY+1.28,1.62),(PX+.20,PY-.95,.42),(PX+.16,PY+1.02,1.58),(PX+.24,PY-1.05,.34)),
        (46,3.6,(X3-.66,Y3-.86,1.42),(X3+.13,Y3-.06,.56),(X3-.64,Y3-.84,1.24),(X3+.10,Y3-.08,.36))],shake=.003)
save(list(US.values())+list(VS.values())+[l2,l3,h3,h4],exposure=-.12)
