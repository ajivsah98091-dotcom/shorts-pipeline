"""Ugna part 1, 17.708 to 19.875 s (52 pictures): a village of Mithila at sunrise, the old lota has just been put down on the doorstep."""
exec(open("/home/user/real/ubase.py").read())
cuts([0]); exec(open("/home/user/real/uyard.py").read())
br=brass(); br.use_fake_user=True; keep()
house(); yard(); walls(); front(); tulsi(2.3,-3.3)
lo=lota("LOTA",br,(.05,-.88,.100))
for f in range(1,N+1): t=(f-1)/FPS; k=math.exp(-3.2*t); at(lo,f,(.05,-.88,.100+.03*max(0,1-t*9)),(5*k*math.sin(t*17),4*k*math.cos(t*17),-35))
D1=drop(.0045); drops(14,lambda t:(.05+.085*math.cos(t*41),-.88+.085*math.sin(t*41),.30),lambda q:(q.gauss(0,.25),q.gauss(0,.25),q.uniform(.2,.8)),0,.25,.09,seed=3,me=D1)
sm=puffmat("smoke",(.62,.60,.62),.16)
puffs("sm1",sm,14,(-7.0,-13,3.4),(.35,0,.55),5,.3,1.7,seed=2,spread=.10); puffs("sm2",sm,14,(5.4,-33,3.7),(.4,0,.6),5,.4,2.2,seed=3,spread=.10)
# birds cross the sky
for i in range(7):
    me=bpy.data.meshes.new("bird"); me.from_pydata([(0,-.10,0),(0,.12,0),(.30,.02,0),(-.30,.02,0),(.14,-.05,0),(-.14,-.05,0)],[],[(0,4,2,1),(0,1,3,5)]); o=obj("bird",me,pm("crow",(.02,.02,.022),.8),smooth=False); o.shape_key_add(name="b"); k=o.shape_key_add(name="up"); 
    for a in(2,3): k.data[a].co.z=.24
    for a in(4,5): k.data[a].co.z=.08
    r=random.Random(i)
    for f in range(1,N+1): t=(f-1)/FPS; k.value=.5+.75*math.sin(t*19+i*1.7); k.keyframe_insert("value",frame=f); at(o,f,(-9+i*1.5+3.2*t+r.uniform(-.6,.6),-24-i*.9,9.6+.55*(i%3)+.15*math.sin(t*2+i)),(0,0,-90))
sunny(-66,11,e=5.5,col=(1,.62,.32),sky=.62); haze((-18,-30,-48),(.06,.12,.20),col=(1,.70,.44),e=.75)
for o in S.objects:
    if o.name.startswith("Plane"): o.scale=(400,120,1)
fill((-1.6,.1,1.5),(0,-.9,.2),3,1.0,(1,.80,.62))
camera([(30,5.6,(-.62,.02,.62),(.16,-2.2,.52),(-.44,-.12,.50),(.20,-2.4,.56))],shake=.003)
save([],exposure=.15)
