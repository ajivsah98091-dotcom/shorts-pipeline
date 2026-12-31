"""mm_12, the pillow of arrows: film of 18 pictures. Times come from words.json (w(i) = start of word i), so the same film fits another voice."""
import json,sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
from pics3d import *
J=json.load(open("words.json")); T=[x["s"] for x in J["words"]]; T[0]=0; END=J["dur"]+.35; w=lambda i:T[i]
F=Film(os.environ["PICS"],END); P1=F.pic("pillow_1"); m1=F.mask("pillow_1"); q=np.zeros((2048,1152),np.uint8)
cv2.fillPoly(q,[np.array([(360,318),(430,318),(1070,755),(1040,900),(965,1150),(1152,1110),(1152,1650),(850,1650),(728,1142),(614,1032),(614,1004),(600,990),(528,957),(470,908),(170,762),(155,738)])],255); arm=np.zeros((2048,1152),np.uint8); cv2.fillPoly(arm,[np.array([(1000,1400),(1038,1350),(1060,1285),(1078,1210),(1103,1162),(1152,1132),(1152,1505),(1100,1552),(1040,1500)])],255); m1=np.maximum(m1,cv2.GaussianBlur(arm.astype(np.float32)/255,(0,0),2.2)); mp=m1*cv2.GaussianBlur(q.astype(np.float32)/255,(0,0),1.5); ml=np.clip(m1-mp*1.2,0,1); ml[:,760:]=0; B1=fill(P1,np.clip(mp+ml,0,1),41)
yy,xx=np.mgrid[0:2048,0:1152]; line=(ml>0)&(yy>1130)
ml=np.where((yy>1125)|((yy>955)&(xx<330)&(yy>955+.30*xx)),0,ml).astype(np.float32); B1=np.where((ml+mp>.02)[...,None],B1,P1) if 0 else B1
def push(F,t,u,c):
    a=ease(t/.75); g=max(0,t-(w(5)-.22)); k=g*g*2600+g*420; dx=(1-a)*170+k; rot=-(1-a)*4-min(28,g*34); dy=-min(90,g*120)+g*g*160
    M=cv2.getRotationMatrix2D((980,1400),rot,1); M[0,2]+=dx; M[1,2]+=dy; o=B1; f=cv2.warpAffine(P1,M,(1152,2048),borderMode=cv2.BORDER_REPLICATE); al=cv2.warpAffine(mp,M,(1152,2048))[...,None]; o=o*(1-al)+f*al
    s=min(95,g*420)*(1 if g<.35 else max(.45,1-(g-.35)*.8)); N=np.float32([[1,0,s-18*(1-a)],[0,1,-s*.10]]); f=cv2.warpAffine(P1,N,(1152,2048),borderMode=cv2.BORDER_REPLICATE); al=cv2.warpAffine(ml,N,(1152,2048),borderMode=cv2.BORDER_REPLICATE)[...,None]; return F.view(o*(1-al)+f*al,c)
SEG=[((149,299),(965,1592)),((875,227),(411,1653)),((971,355),(352,1632))]
h=[w(6)+.16,w(6)+.36,w(6)+.56]                      # hits on "और तीरों"
def stop(im,t,u): return im+np.array([.03,.0,.05],np.float32)
def nights(im,t,u):
    a=[w(119),w(121),w(123),w(125)]; j=max(k for k in range(3) if t>=a[k]-1e-6); k=(t-a[j])/(a[j+1]-a[j]); return im*(.40+.85*math.sin(math.pi*min(1,k))**.8)
F.shot(0,w(6)-.05,"pillow_1",(600,900,1060),(560,880,980),draw=push,dust=50)
F.shot(w(6)-.05,w(9),"arrows_1",(576,1010,1140),(576,1020,1080),draw=strikes(F.pic("arrows_1"),SEG,h),shake=[(x,26) for x in h],dust=70)
F.shot(w(9),w(14),"headrest_2",(576,1000,1100),(576,960,960),mask=1,dust=40)
F.shot(w(14),w(21),"hanging_2",(576,1000,1140),(560,980,980),dust=45)
F.shot(w(21),w(28),"hanging_2",(430,900,640),(420,1010,600),dust=45)
F.shot(w(28),w(31),"kings",(576,1000,1140),(620,960,1020),mask=1,par=.07,sway=.9,dust=80,shake=[(w(28)+x,8) for x in(.1,.5,.9,1.3)])
F.shot(w(31),w(36),"kings",(800,700,560),(810,690,500),mask=1,par=.05,dust=60)
F.shot(w(36),w(39),"face_1",(560,800,1040),(560,760,960),mask=1,dust=40)
F.shot(w(39),w(46),"pillow_2",(576,1300,900),(560,1330,800),dust=60)
F.shot(w(46),w(52),"face_1",(600,470,760),(610,450,600),mask=1,dust=40)
F.shot(w(52),w(55),"arjuna_1",(576,1000,1140),(560,900,1000),mask=1,dust=60,flash=.35)
F.shot(w(55),w(60),"arjuna_1",(330,520,620),(330,440,540),mask=1,par=.05,dust=60)
F.shot(w(60),w(65),"tear_2",(576,1000,1100),(576,1060,960),dust=20)
F.shot(w(65),w(69),"tear_2",(500,900,640),(500,940,560),dust=20)
F.shot(w(69),w(72),"bow",(560,900,1060),(600,1100,1000),dust=70)
h2=[w(73)+.12,w(74)+.12,w(76)]
F.shot(w(72),w(79),"arrows_1",(600,1180,860),(600,1240,760),draw=strikes(F.pic("arrows_1"),SEG,h2),shake=[(x,34) for x in h2],dust=90)
F.shot(w(79),w(86),"headrest_2",(520,900,900),(500,880,760),mask=1,dust=40)
F.shot(w(86),w(91),"face_1",(560,800,1000),(560,740,880),mask=1,dust=40)
F.shot(w(91),w(95),"healers_2",(576,1000,1100),(576,980,1000),mask=1,par=-.05,sway=.8,dust=40)
F.shot(w(95),w(101),"death",(576,900,1140),(576,800,820),gain=3.0,fx=stop,dust=60,dustcol=(.5,.2,.9),shake=[(w(99),22)])
F.shot(w(101),w(108),"boon_2",(576,1050,1100),(576,1000,980),dust=70,flick=.03)
F.shot(w(108),w(114),"face_1",(600,470,640),(605,455,520),mask=1,dust=30,gain=.85)
F.shot(w(114),w(117),"night",(400,1700,560),(420,1600,700),flick=.08,dust=20,gain=1.5)
F.shot(w(117),w(119),"sunrise_2",(576,900,900),(576,880,1000),dust=50,flash=.8)
F.shot(w(119),w(125),"night",(576,560,900),(576,1010,1140),fx=nights,dust=30,dustcol=(1,.8,.6))
F.shot(w(125),w(133),"sunrise_2",(576,1150,900),(576,850,1140),dust=70,fx=lambda im,t,u:im*(.55+.65*ease(u)))
F.shot(w(133),w(138),"headrest_2",(576,1000,1000),(576,900,1140),mask=1,dust=60,fx=lambda im,t,u:im*(1+.25*u)+np.array([.10,.22,.34],np.float32)*ease(max(0,u-.45)/.55)*.8)
F.shot(w(138),w(147),"ganga",(576,1100,1000),(576,1000,1140),dust=50,flash=.3)
F.shot(w(147),w(153),"pillow_2",(576,1380,900),(576,1300,820),dust=60)
F.shot(w(153),END+1,"pillow_2",(576,1180,860),(560,620,860),dust=70)
if __name__=="__main__":
    print("END",round(END,2),"frames",F.n); o=sys.argv[1]
    F.render(o,[int(float(x)*24) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else None)
