"""test: a speaking person in the simple look, satellite shot in the middle (sat.py)"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
from speak3d import *
END=21.6; cam.lens=50; world((.5,.6,.8),.25); box("fl",(0,2,-.05),(14,10,.1),"floorG",0); box("bw",(0,2.6,2),(14,.2,4.2),"wallU",0); box("tb",(1.0,1.3,.45),(.9,.6,.9),"oak",.02); area("key",(-2.5,-3,3.4),(0,0,1.2),(2,2),170,(1,.93,.84)); area("rim",(2,1.9,2.8),(0,0,1.4),(1,1),70,(1,.8,.6))
a=speaker("Adults/Male_Adult_12"); a.talk(0,4.5); a.only((0,4.6)); a.face(2.7,{"browInnerUp":.6})
b=speaker("Adults/Female_Adult_01"); b.talk(9.45,21.5,move="f_gestic_talk_neutral_01"); b.only((9.45,END)); h=facelight(a)
shots([(0,(.25,-2.3,1.62),(0,0,1.50),(.1,-1.9,1.62),(0,0,1.52)),(9.45,(-.3,-2.2,1.55),(0,0,1.45),(.1,-1.8,1.6),(0,0,1.48))],END)
finish(END,{})
