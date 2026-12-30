"""demo 2026-12-30: a Rocketbox man speaks the first two sentences of 10KF story 26, vertical, 4.3 s"""
import sys; sys.path.insert(0,"/home/user/real")
exec(open("/home/user/real/base.py").read()); exec(open("/home/user/real/crew.py").read()); exec(open("/home/user/real/room.py").read()); exec(open("/home/user/real/talk.py").read()); exec(open("/home/user/real/rbox.py").read())
VARY=0; cuts([0]); back(0,3.2); pendant(-1.0,2.3,2.25,3.4,40); pendant(1.15,2.6,2.35,3.4,40)
p=rbox("Adults/Male_Adult_12"); p.play("m_gestic_talk_neutral_01",0,0,4.4)
W_=json.load(open(os.path.realpath("/home/user/real")+"/../../kit/v3d/10k_26_syrup_heist/words.json")); W_=W_["words"] if isinstance(W_,dict) else W_
p.say([w for w in W_ if w["s"]<4.2]); p.blink(4.3,3); p.face(2.7,{"browInnerUp":.6,"browOuterUpLeft":.5,"browOuterUpRight":.4},.3)
S.frame_set(20); h=p.bone("head"); print("HEAD",tuple(h))
fill((-1.4,-2.0,h.z+.6),h,60,1.1,(1,.91,.80)); fill((1.7,-.8,h.z+.4),h,26,.9,(.72,.85,1)); fill((.8,1.2,h.z+.8),h,42,.5,(1,.80,.55))
camera([(50,3.2,(.18,-2.15,h.z-.02),(h.x,h.y,h.z-.18),(.08,-1.70,h.z+.02),(h.x,h.y,h.z-.10))],shake=.003); save([p.arm],exposure=.05)
