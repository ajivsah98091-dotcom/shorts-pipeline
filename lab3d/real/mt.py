import os
import sys,glob
from PIL import Image
g=sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../kit/real_test",sys.argv[1],"f_*.jpg"))); c=6; w,h=330,587
m=Image.new("RGB",(c*w,-(-len(g)//c)*h))
for i,x in enumerate(g): m.paste(Image.open(x).resize((w,h)),(i%c*w,i//c*h))
m.save(f"/tmp/m_{sys.argv[1]}.png"); print("montage",len(g))
