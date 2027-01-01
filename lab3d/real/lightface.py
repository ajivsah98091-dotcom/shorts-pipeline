"""lightface.py <faces folder>   poet_1.jpg (the only face of the poet) in the light of the miracle: white-gold light from the front left, night behind -> poet_light.jpg + poet_light_m.png;
and by the glow of evening fire from the right, courtyard dusk -> poet_dusk.jpg + _m.png.   Uses the clean matte of nightface.py (poet_night_m.png)."""
import numpy as np,cv2,sys
D=sys.argv[1]+"/"; a=cv2.imread(D+"poet_1.jpg").astype(np.float32)/255; H,W=a.shape[:2]; al=cv2.imread(D+"poet_night_m.png",0).astype(np.float32)/255; Y,X=np.mgrid[0:H,0:W].astype(np.float32); lin=a**2.2; lum=a.mean(2); rng=np.random.default_rng(2)
d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); g=cv2.GaussianBlur(lum,(0,0),14)
def out(n,bg,L,col,amb,rimc,rim,k):
    cl=cv2.GaussianBlur(np.clip((lum-.42)/.2,0,1)*np.clip((Y-760)/60,0,1),(0,0),16); o=lin*(L*(1-.55*cl))[...,None]*np.array(col,np.float32)*k+lin*np.array(amb,np.float32)+rim[...,None]*np.array(rimc,np.float32)*(.25+lin)
    o=bg*(1-al[...,None])+o*al[...,None]; o=np.clip(o,0,1.4); o=o/(1+.25*o)*1.1; o=np.clip(o,0,1)**(1/2.2)+rng.normal(0,.006,(H,W,1)); cv2.imwrite(D+n+".jpg",(np.clip(o,0,1)*255).astype(np.uint8),[1,95]); cv2.imwrite(D+n+"_m.png",(al*255).astype(np.uint8))
# 1 the light of the miracle: cool white from the left, a little gold
L=np.clip(1.25-(X-820)/760,.10,1.3); L=cv2.GaussianBlur(L,(0,0),40); r=np.hypot(X+150,Y-420); bg=np.exp(-(r/620)**1.5)[...,None]*np.array([.75,.52,.34],np.float32)+np.array([.030,.012,.004],np.float32); rim=np.clip(1-d/26,0,1)*np.clip((1050-X)/260,0,1)*(Y>120)
out("poet_light",bg,L,(1.12,1.0,.92),(.055,.035,.022),(1.0,.9,.8),rim,1.55)
# 2 evening in the courtyard, fire from the right, blue rest of daylight
L=np.clip(.25+(X-700)/760,.10,1.25); L=cv2.GaussianBlur(L,(0,0),40); b=cv2.GaussianBlur(a,(0,0),30)**2.2; r=np.hypot(X-2150,Y-760); bg=b*np.array([.20,.11,.08],np.float32)+np.exp(-(r/620)**1.6)[...,None]*np.array([.02,.14,.42],np.float32); rim=np.clip(1-d/24,0,1)*np.clip((X-1400)/150,0,1)*(Y>120)
out("poet_dusk",bg,L,(.34,.66,1.15),(.10,.07,.05),(.1,.45,1.0),rim,1.35)
