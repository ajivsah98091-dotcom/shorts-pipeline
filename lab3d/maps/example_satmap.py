"""example for satmap: from Europe down to the houses of Baarle, where the Dutch-Belgian border runs through the town"""
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from satmap import *
m=Map(); BX,BY=4.9303,51.4440
m.cam([(0,2.0,49.0,3.1,4,10),(2.0,4.9,51.7,5.7,-4,30),(3.4,4.9,51.55,6.1,-7,34),(6.4,BX,BY,13.6,0,20),(9.0,BX,BY,15.6,6,34)])
m.country("NLD",.5,5.2,ORANGE,hatch=True); m.country("BEL",1.3,5.2,BLUE); m.border("NLD","BEL",2.0,4.8,.9)
m.label("NETHERLANDS",5.75,52.55,.8,4.3,.62); m.label("BELGIUM",4.55,50.65,1.5,4.3,.72); m.pin(BX,BY,3.0,4.9); m.close("nl")
R=json.load(open(sys.argv[2])); m.area(R,5.3,99,BLUE,hatch=True,alpha=.5); [m.line(r,5.9,99,1.1,YELLOW,6) for r in R]
m.label("BAARLE",BX,BY+.0062,5.9,7.6,.8); m.flag("be",BX-.0022,BY-.0004,7.2,99,.62); m.flag("nl",BX+.0026,BY-.0024,7.5,99,.62)
o=sys.argv[1]; T=9.6
if len(sys.argv)>3: m.render(o,T,only=[float(x) for x in sys.argv[3].split(",")])
else: m.render(o,T)
