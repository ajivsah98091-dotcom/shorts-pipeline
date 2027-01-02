"""SHORT 01 of the long video long_01 (Ajiv, 2027-01-02: "Go"): this brick house is made of wood. Tool: lab3d/cutdown.py. Only the opening (0 to 7.2 s) is new, the rest are sets of long_01, filmed upright."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from cutdown import build
N=1214; P="long_01_p"
PIC=[(0,P+"6",50.0,50.0,57.17),(7.2083,P+"1",20.375,20.375,22.40),(9.2917,P+"1",22.5417,22.4583,30.4),(17.0,P+"2",7.625,7.4583,11.40),(20.6667,P+"2",11.5417,11.4583,17.05),
 (26.1667,P+"4",4.9583,5.0833,9.35),(30.5417,P+"4",14.0833,14.0,18.6),(35.0417,P+"4",18.75,18.6667,22.95),(39.25,P+"4",23.125,23.0,27.0),(43.125,P+"6",29.9167,29.875,37.6)]
def opening(g,T):
    """one shot until 2.95 s: a hand pulls one brick out, the whole brick wall comes down, a wooden house still stands. Then a knock on the wood, then the house without its bricks"""
    import math; B,Set,inst,lk,keys,visible,snd,PI,hand,fist,ball,box,smoke,Vector=[g[k] for k in "B Set inst lk keys visible snd PI hand fist ball box smoke Vector".split()]; co,tg,fcurves,fr,FPS=[g[k] for k in "co tg fcurves fr FPS".split()]
    X=1700; II=[(T,T+7.3)]; C2,C3=T+2.95,T+4.0
    with Set(*II):
        g["yard"](X,II,11); b,w,d,h,z0=g["usbrick"](); g["framewall"](b,w,d,h,z0); g["fronts"](b,w,d,h,z0); b.obj("UF2",(X,0,0),bev=.006); tb=T+.80; O=g["skin"](X,w,d,h,z0,II,(tb,1.15))
        # the one brick: next to the door, at the height of the eyes
        k=min(range(len(O)),key=lambda i:abs(O[i][1]-1.15)+abs(O[i][2]-1.68)+(9 if O[i][0].scale[0]<.95 else 0)); br,bx,bz=O[k]; p0=Vector((X+bx,-d/2-.10,bz)); br.animation_data_clear(); visible(br,[(T,T+2.2)]); s=2.1; HB=hand("HB2","cBl",2.2); HB.scale=(s,)*3; HB.rotation_euler=(0,.42,-.50)
        L=[(T,0,0,0),(T+.10,0,0,0),(T+.22,0,-.05,0),(T+.34,.01,-.07,0),(T+.66,.22,-.55,-.04),(T+1.0,1.4,-1.2,-.15),(T+1.45,6.0,-2.0,-.3)]
        lk(br,[(t,(p0.x+u,p0.y+v,p0.z+w_)) for t,u,v,w_ in L]); keys(br,"rotation_euler",[(T,(0,0,0)),(T+.34,(0,0,.05)),(T+.7,(.1,0,-.12)),(T+1.45,(.3,.2,-.5))]); lk(HB,[(t,(p0.x+.16+u,p0.y+v-.05,p0.z+.03+w_)) for t,u,v,w_ in L]); visible(HB,[(T,T+1.45)]); visible(br,[(T,T+1.45)])
        g["jet"]("dst2",(p0.x,p0.y-.05,p0.z),(0,-.5,.1),.3,70,.010,T+.15,T+.9,[(T+.15,T+1.6)],life=.8,r0=.10,floor=.0,stretch=1,m="conc1")
        smoke(X,-4.2,.1,[(tb+.55,C2)],n=14,h=1.3,s=1.0,col="grey",w=4.0,per=1.7,drift=(.5,-.5),fade_in=(tb+.55,tb+.85))
        # knock on the wood
        fk=fist("FK2","cBl",1.2); fk.rotation_euler=(0,.35,-1.0); stx=[-4.77+(9.6-.06)*i/22 for i in range(23)]; sx=min(stx,key=lambda v:abs(v-1.35)); q0=(X+sx,-d/2-.030,1.55); kn=[C2+.33,C2+.55,C2+.77]
        lk(fk,[(C2,(q0[0]+.12,q0[1]-.25,q0[2]))]+[x for t in kn for x in((t-.10,(q0[0]+.03,q0[1]-.09,q0[2])),(t,q0),(t+.04,(q0[0]+.005,q0[1]-.02,q0[2])))]+[(C3,(q0[0]+.08,q0[1]-.15,q0[2]))]); visible(fk,[(C2,C3)]); [snd("wood",t,1.3) for t in kn]
        # a red bird lands on the roof that still stands
        e=g["empty"]("BIRD2",(0,0,0)); g["parent"]([ball("b1",(0,0,.07),.065,"tR",(1.4,.9,.95)),ball("b2",(.075,0,.145),.042,"tR"),box("b3",(.125,0,.142),(.035,.012,.012),"tO",.003),box("b4",(-.11,0,.075),(.11,.05,.012),"cBk",.004)],e); e.scale=(2.6,)*3; lk(e,[(C3,(X+7,-5,6.0)),(C3+1.35,(X+1.5,-3.65,3.16)),(T+7.3,(X+1.5,-3.65,3.16))]); visible(e,[(C3,T+7.3)])
    snd("stone",T+.14,1.1,pitch=1.1); snd("sprinkle",T+.34,.8); [snd("stone",tb+.35+.12*i,1.15 if i<9 else .8,pitch=.75+.12*(i%4)) for i in range(13)]; snd("wood_heavy",tb+2.0,.7,pitch=.8); snd("wings",C3+.95,.6); snd("bird",C3+1.8,.7)
    cx=X+1.15
    K=[(T,(cx+.55,-6.9,1.75),(cx,-3.3,1.55)),(T+.55,(cx+.55,-7.3,1.75),(cx,-3.3,1.55)),(T+1.9,(X+1.2,-12.9,2.0),(X+.35,-2,1.75)),(T+2.9,(X+1.0,-13.4,2.1),(X+.3,-2,1.75)),
       (C2,(X+sx-.95,-d/2-1.50,1.80),(X+sx+.10,-3.1,1.42)),(C3-.05,(X+sx-.80,-d/2-1.20,1.74),(X+sx+.10,-3.1,1.44)),(C3,(X+3.2,-10.2,1.6),(X+.7,-1,1.7)),(T+7.3,(X-1.0,-12.9,2.2),(X+.2,-1,1.8))]
    for o,i in((co,1),(tg,2)):
        for a in K: o.location=a[i]; o.keyframe_insert("location",frame=fr(a[0]))
        for fc in fcurves(o):
            for kp in fc.keyframe_points:
                if kp.co.x>=fr(T)-.1: kp.interpolation="CONSTANT" if min(abs(kp.co.x-fr(c-.05)) for c in(C2,C3))<1.2 and kp.co.x<fr(C3)-.5 and min(abs(kp.co.x-fr(c)) for c in(C2,C3))>.4 else "SINE"; kp.easing="EASE_IN_OUT"
CAM={P+"6":{"new":dict(mood="day",fstop=9),34.30:dict(back=1.1,back2=1.0)},
 P+"1":{20.35:dict(back=1.05,dx=.28,dz=-.05),22.45:dict(back=1.1),23.80:dict(back=1.15)},
 P+"2":{7.45:dict(back=.85,dz=-2),9.35:dict(back=1.0),13.20:dict(back=1.1)},
 P+"4":{5.05:dict(back=.62,dz=-.1),7.85:dict(back=.8,dz=-1),14.00:dict(back=1.85),16.15:dict(back=1.1),23.00:dict(back=.85,dx=-.55,dx2=-.35,dz=-.15),25.15:dict(back=1.55,dx=.08)}}
if __name__=="__main__": build(__file__,N,PIC,CAM,{P+"6":opening})
