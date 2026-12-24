import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from kit3d import *
b=box("b",(0,0,.5),(1,1,1),"oak",.05); box("f",(0,0,-.05),(9,9,.1),"wallU",0); spin(b,0,37,2,0,18); bedroom_light(0); world()
shots([(0,(2,-3,1.6),(0,0,.5),(1,-3,1.8),(0,0,.5)),(18,(-2,-3,1.4),(0,0,.5),(-1,-3,2),(0,0,.5))],37.0); finish(37.0,{"B":(b,(0,0,.5))})
