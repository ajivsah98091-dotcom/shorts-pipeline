"""Example: the talking paper cup, 120 m tall, stands in a Google Earth flight.  python3 lab3d/maps/example_earthshot.py <tracking.json> <folder for the pictures> [1,40,90] [per cent]
Then: python3 lab3d/earthshot.py comp <google pictures> <folder> shot.mp4 <credit box>"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from toon3d import *
from earthshot import rig,save
a=sys.argv; n=rig(a[1])
m_("cup_",(.92,.85,.72),.5); m_("sleeve",(.82,.05,.04),.5); m_("lid_",(.03,.026,.028),.22,Coat_Weight=.7); m_("lip",(.33,.07,.05),.45); m_("iris",(.10,.32,.30),.2); m_("shoe_",(.82,.05,.04),.25,Coat_Weight=.7)
cam=S.camera; S.frame_set(n); yaw=math.degrees(math.atan2(cam.location.x,-cam.location.y))   # the face turns to the camera of the last picture
c=Toon("cup",scale=100); END=n/FPS
c.anim(0,END,lambda t:dict(loc=(0,0,0),yaw=yaw,bob=.012*math.sin(t*5),hr=(.52,-.10,.95+.05*math.sin(t*9)))); c.mood([(0,{"SMILE":.7}),(END,{"SMILE":.7})])
save(a[2],[int(x) for x in a[3].split(",")] if len(a)>3 and a[3] else None,pct=int(a[4]) if len(a)>4 else 100)
