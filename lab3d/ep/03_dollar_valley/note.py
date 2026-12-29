"""draws note.png: an invented green note (no portrait, no real design). Run once, the picture is in git."""
from PIL import Image,ImageDraw,ImageFont
import glob,math
W,H=1440,800; f=lambda s:ImageFont.truetype(glob.glob("/usr/share/fonts/**/InterDisplay-Black.otf",recursive=True)[0],s)
P,D,M=(214,226,190),(24,84,48),(92,146,96); im=Image.new("RGB",(W,H),P); d=ImageDraw.Draw(im)
for k in range(26):   # fine wavy lines
    d.line([(x,80+k*26+14*math.sin(x/70+k*.5)) for x in range(60,W-60,8)],fill=(186,208,166),width=3)
d.rounded_rectangle((26,26,W-26,H-26),34,outline=D,width=30); d.rounded_rectangle((74,74,W-74,H-74),22,outline=M,width=8)
for x in range(60,W-60,44):
    for y in(41,H-41): d.ellipse((x-7,y-7,x+7,y+7),fill=P)
for y in range(90,H-80,44):
    for x in(41,W-41): d.ellipse((x-7,y-7,x+7,y+7),fill=P)
c=(W//2,H//2); d.ellipse((c[0]-262,c[1]-262,c[0]+262,c[1]+262),fill=D)
for k in range(48): a=k*2*math.pi/48; d.ellipse((c[0]+238*math.cos(a)-9,c[1]+238*math.sin(a)-9,c[0]+238*math.cos(a)+9,c[1]+238*math.sin(a)+9),fill=P)
d.ellipse((c[0]-212,c[1]-212,c[0]+212,c[1]+212),fill=P); d.text((c[0],c[1]-4),"$",font=f(390),fill=D,anchor="mm")
for x in(200,W-200):
    for y in(185,H-185): d.ellipse((x-88,y-88,x+88,y+88),fill=D); d.text((x,y-2),"1",font=f(132),fill=P,anchor="mm")
for x in(255,W-255): d.text((x,c[1]),"ONE",font=f(104),fill=D,anchor="mm")
im.save("note.png",optimize=True)
