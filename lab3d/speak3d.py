"""speak3d: ready 3D people who speak, for every daily scene.py (since 2026-12-30). After the usual imports:  from speak3d import *
  p=speaker("Adults/Male_Adult_12",loc=(0,0,0),face=0,scale=1)     115 people, names in real/rocketbox_files.txt; they look towards -y (the camera); 1.8 m tall; real Microsoft Rocketbox people, MIT
  p.talk(t0,t1,move="m_gestic_talk_neutral_01")     from second t0 to t1 of the voice: lips follow words.json, body moves, eyes blink. Moves: names of files in Assets/Animations (women: f_...)
  p.smile(t,v)  p.face(t,{"browInnerUp":.6})  p.bone("head") = place of the head for camera and light       p.only((t0,t1),..) = visible only in these seconds
  facelight(p) = soft light on the face from the front left, cool one from the right, warm edge from behind
Caption: "Characters: Microsoft Rocketbox (MIT)"."""
import os,sys,json; _L=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_L)
from kit3d import *
os.environ["RBOX_HOME"]=_L+"/real"; exec(open(_L+"/real/talk.py").read()); exec(open(_L+"/real/rbox.py").read())
class speaker(rbox):
    def __init__(s,who,loc=(0,0,0),face=0,scale=1):
        rbox.__init__(s,who,loc,face,FPS); s.root.scale=(scale,)*3; s.w=[]
    def talk(s,t0,t1,move="m_gestic_talk_neutral_01",start=0):
        W=json.load(open("words.json")); W=W["words"] if isinstance(W,dict) else W; W=[w for w in W if t0-.05<=w["s"]<t1]
        if not W: sys.exit(f"speak3d: nobody speaks between {t0} and {t1} s")
        s.play(move,t0,start,t1-t0+.3); s.say(W,amp=.66); s.blink(t1); return s
    def only(s,*spans):
        for o in kids(s.root)+[s.me]: visible(o,list(spans))
        return s
def facelight(p,power=1):
    h=p.bone("head"); f=lambda x,y,z:(h.x+x,h.y+y,h.z+z); area("fl1",f(-1.4,-2.0,.6),tuple(h),(1.1,1.1),60*power,(1,.91,.80)); area("fl2",f(1.7,-.8,.4),tuple(h),(.9,.9),26*power,(.72,.85,1)); area("fl3",f(.8,1.2,.8),tuple(h),(.5,.5),42*power,(1,.80,.55)); return h
