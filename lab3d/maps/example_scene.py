"""example for map3d: globe, Europe, Texas and Germany in true size. Run it in an empty folder."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from kit3d import *
from lib3d import *
from map3d import *
import map3d
E230=[k for k,v in map3d._C.items() if v["c"]=="Europe" and k not in("RUS",)]
box("tab",(20,0,-.16),(90,12,.1),"walnut",0)
g=globe("GL",(0,0,1.35),1.0,{"USA":"mapD"}); g.turn([(0,-125,20),(1.0,-96,36),(2.2,4,46),(2.7,10,50)]); g.show([(0,2.5)])
m=flatmap("EU",(20,0,0),(12,51,3500),4,5.8); m.colour(E230,2.8,"mapB",.035); m.rise("ITA",4.8,.4,.14,"mapA"); m.pin(12.5,41.9,5.4,z=.14); m.done([(2.5,6.2)])
u=flatmap("US",(40,0,0),(-96,36,3600),4,5.8,states=True); u.rise("TX",6.6,.4,.05,"mapD"); u.ghost("DEU",-98.6,31.2,7.6,"mapB"); u.done([(6.2,10)])
light("SUN","s",(-4,-4,7),(0,0,0),3.0,(1,.90,.76),[(0,14)],angle=.05); daylight(((0,.6,1.0),),(.42,.62,.85))
shots([(0,(.2,-5.0,1.7),(0,0,1.35),(0,-3.1,1.55),(0,0,1.4)),(2.5,(20,-3.0,4.6),(20,-.15,0),(20.1,-2.5,3.2),(20.05,-.75,0)),(6.2,(40.1,-3.2,4.6),(40,-.1,0),(39.9,-2.3,2.7),(39.9,-.55,.05))],9.6)
finish(9.6,{"IT":m.anchor("ITA")})
