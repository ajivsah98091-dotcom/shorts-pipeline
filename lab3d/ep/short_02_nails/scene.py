"""SHORT 02 of the long video long_01 (Ajiv, 2027-01-02: "Go"): houses burned for their nails. Tool: lab3d/cutdown.py. Only the opening (0 to 3.4 s) is new, the rest are sets of long_01, filmed upright."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from cutdown import build
N=1100; P="long_01_p"
PIC=[(0,P+"1",50.0,50.0,53.33),(3.375,P+"1",3.8333,3.8333,8.0),(7.5833,P+"1",8.1667,8.0833,11.9),(11.1667,P+"3",9.8333,9.6667,12.1),(13.4583,P+"3",14.2917,14.25,21.8),(20.2917,P+"3",21.875,21.875,28.9),
 (27.2083,P+"3",29.0,28.9583,38.15),(36.4167,P+"5",1.75,1.5833,5.4),(40.0833,P+"5",11.375,11.125,17.0)]
def opening(g,T):
    """one shot: an empty wooden house burns, falls down, and only its glowing nails are left"""
    import math,random; B,Set,inst,lk,keys,visible,snd,PI,smoke,sparks,fire,firelight,empty,nailmesh,ground,hills,forest,terrain,M,m_=[g[k] for k in "B Set inst lk keys visible snd PI smoke sparks fire firelight empty nailmesh ground hills forest terrain M m_".split()]; co,tg,fcurves,fr=[g[k] for k in "co tg fcurves fr".split()]
    X=1800; E=T+3.5; A=[(T,E)]; tf=T+.95; q=random.Random(5); m_("hotn",(.30,.07,.02),.5,Emission_Color=(1,.15,.008,1),Emission_Strength=1.25); hot=nailmesh(.20,"hotn")
    ash=lambda x,y:-.02+max(0,1-math.hypot((x-X)/4.6,(y+.6)/3.9)**2.2)*(.13+.05*math.sin(x*2.1+1)*math.cos(y*1.7)+.03*math.sin(x*6.3+y*4.1))
    with Set(*A):
        ground("go",(X,10,-.03),260,150,"meadow"); hills(X,62,240,50,15,"foli2",A,2); forest(X-60,X+60,14,44,60,A,"mix",(.9,1.5),1)
        HO=empty("HO",(X,0,0)); o=g["whouse"]().obj("HAo",(0,0,0)); o.parent=HO
        F=[(x,.0,5.35,1.15) for x in(-3.1,-2.3,-1.5,-.7,.1,.9,2.6,3.2)]+[(x,-1.5+.35*math.sin(x*3),4.05+.18*math.sin(x*3),.95) for x in(-2.9,-2.0,-1.0,.1,1.1,2.1,3.0)]
        fire(F,1.75,[(T,tf+.62)],k=3,seed=1,par=HO); fire([(sx*2.1+dx,-2.46,1.42,.72) for sx in(-1,1) for dx in(-.3,.05,.32)]+[(x,-2.75,2.95,.55) for x in(-2.3,-1.9,1.9,2.4,.2)],1.35,[(T,tf+.62)],k=2,seed=2,par=HO)
        keys(HO,"scale",[(T,(1,1,1)),(tf,(1,1,1)),(tf+.14,(1.01,1.01,.95)),(tf+.60,(1.12,1.1,.03))],"QUAD"); keys(HO,"rotation_euler",[(tf,(0,0,0)),(tf+.5,(.03,-.05,0))],"QUAD"); visible(o,[(T,tf+.60)])
        ash_o=terrain("ASHo",X,-.6,12,10,110,lambda x,y,N:ash(x,y),"ash"); visible(ash_o,[(tf+.53,E)])
        b=B()
        for i in range(34):
            x,y=X+q.uniform(-3.9,3.9),q.uniform(-2.2,2.6); a=q.uniform(0,PI); L=q.uniform(.7,2.2); z=ash(x,y)
            if y<-1.0 and abs(x-X)<1.5: continue
            b.bar((x-L/2*math.cos(a),y-L/2*math.sin(a),z+.02),(x+L/2*math.cos(a),y+L/2*math.sin(a),z+q.uniform(.05,.5)),q.uniform(.08,.17),q.uniform(.08,.17),"charx")
        for x,y,h in((X-2.9,1.7,1.9),(X-3.0,-1.2,1.0),(X+2.9,1.2,1.5),(X-.9,2.1,1.2)): b.bar((x,y,0),(x+.12,y+.05,h),.17,.17,"charx")
        o=b.obj("bmso",bev=.01); visible(o,[(tf+.34,E)])
        for i in range(16):   # burning boards fall with the house
            x,y=X+q.uniform(-3.2,3.2),q.uniform(-2.9,-1.9); o=g["box"]("bb",(0,0,0),(.13,.10,q.uniform(1.0,2.2)),"charz",.01); t=tf+q.uniform(0,.35); z=q.uniform(2.0,4.6); T_=math.sqrt(2*z/9.8)*.75; e=(x+q.uniform(-.5,.5),y-q.uniform(.1,.9),.12)
            if abs(e[0]-X)<.9: e=(X+(1.3 if e[0]>X else -1.3),e[1],.12)
            lk(o,[(t,(x,y,z)),(t+T_,e)],"QUAD"); keys(o,"rotation_euler",[(t,(q.uniform(-.4,.4),q.uniform(-.4,.4),0)),(t+T_,(1.5,q.uniform(-.2,.2),q.uniform(0,3)))]); visible(o,[(t,E)])
            for fc in fcurves(o): [setattr(k,"easing","EASE_IN") for k in fc.keyframe_points]
        smoke(X,-1.2,.2,[(tf+.35,E)],n=20,h=3.6,s=1.5,col="black",w=2.9,per=2.0,drift=(1.0,.3),fade_in=(tf+.35,tf+.55)); smoke(.6+X,.4,6.0,[(T,tf+.7)],n=18,h=9,s=2.1,col="black",drift=(1.6,.5),w=2.2)
        sparks(X,-.3,5.2,[(T,tf+.6)],n=110,r0=2.6,r=.026,seed=3); sparks(X,-1.6,.4,[(tf+.45,E)],n=190,r0=2.2,r=.013,seed=4,up=3.4,t0=tf+.42)
        firelight(X,-4.6,3.0,620,[(T,tf+.55)],1.0,1); firelight(X,-1.2,7.0,420,[(T,tf+.5)],1.0,2); firelight(X+.2,-2.6,1.5,120,[(tf+.45,E)],.7,5); fire([(X-2.5,.2,.2,.7),(X+2.3,-.3,.2,.8),(X+1.0,1.6,.2,.6),(X-1.0,1.9,.2,.8)],1.0,[(tf+.5,E)],k=2,seed=8)
        # the nails: glowing, in the middle of the ashes
        for i in range(64):
            a=q.uniform(0,2*PI); r=.95*q.random()**.6; x,y=X+r*math.cos(a),-2.15+r*.62*math.sin(a); o=inst("hn",hot,(x,y,ash(x,y)+.02+.05*(1-r)*q.random()),q.uniform(0,6),q.uniform(.85,1.15),PI/2+q.uniform(-.25,.10)); visible(o,[(tf+.40,E)])
        for i,(x,y,t_) in enumerate(((-.02,-2.42,.35),(.26,-2.25,-.28),(-.30,-2.2,.22))): o=inst("hs",hot,(X+x,y,ash(X+x,y)-.03),i*1.3,1.5,t_,t_*.4); visible(o,[(tf+.40,E)])
    snd("wood_heavy",tf+.05,1.0,pitch=.6); snd("wood_heavy",tf+.42,1.4,pitch=.5); snd("plank",tf+.5,1.1,pitch=.6); snd("sprinkle",tf+.95,.8); snd("metal_light",tf+1.15,.8)
    K=[(T,(X+.9,-13.0,2.0),(X+.1,0,3.05)),(tf,(X+.5,-11.6,1.9),(X,0,2.7)),(tf+1.25,(X+.05,-4.35,1.05),(X,-2.2,.02)),(E,(X-.05,-3.85,.82),(X,-2.2,.02))]
    for o,i in((co,1),(tg,2)):
        for a in K: o.location=a[i]; o.keyframe_insert("location",frame=fr(a[0]))
        for fc in fcurves(o):
            for kp in fc.keyframe_points:
                if kp.co.x>=fr(T)-.1: kp.interpolation="SINE"; kp.easing="EASE_IN_OUT"
CAM={P+"1":{"new":dict(mood="dusk",fstop=10),5.66:dict(back=1.0,dx=.1,dz=-.1)},
 P+"3":{14.25:dict(back=.85,dx=1.5,dx2=1.5,dz=-.25),18.70:dict(back=.92,dx=-.2,dz=-.2),26.05:dict(back=1.3,back2=1.75),33.40:dict(back=.85),34.80:dict(back=1.15)},
 P+"5":{14.95:dict(back=1.05,dx=-.55)}}
if __name__=="__main__": build(__file__,N,PIC,CAM,{P+"1":opening})
