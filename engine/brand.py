from PIL import Image, ImageDraw
from common import *
def mark(d,cx,cy,r):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=BG)
    d.rectangle((cx-r*.68,cy+r*.12,cx+r*.68,cy+r*.24),fill=CYAN)
    for i,h in enumerate((.3,.62,.42)):
        x=cx-r*.55+i*r*.42
        d.rectangle((x,cy+r*.06-r*h,x+r*.26,cy+r*.06),fill=AMBER if i==1 else INK)
    for i in range(3):
        x=cx-r*.42+i*r*.42; d.ellipse((x-r*.1,cy+r*.3,x+r*.1,cy+r*.5),outline=CYAN,width=max(3,int(r*.045)))
logo=Image.new("RGB",(800,800),BG); mark(ImageDraw.Draw(logo),400,400,390); logo.save("../brand/logo.png")
b=Image.new("RGB",(2560,1440),BG); d=ImageDraw.Draw(b)
for x in range(0,2560,80): d.line((x,0,x,1440),fill=(20,36,58))
d.rectangle((0,900,2560,916),fill=CYAN)
for x in range(60,2560,160): d.ellipse((x-30,922,x+30,982),outline=(60,90,120),width=8)
mark(d,700,720,150)
text(d,(910,670),NAME.upper(),92,INK,anchor="lm")
text(d,(912,775),"How things are made, and why that way",44,AMBER,anchor="lm")
b.save("../brand/banner.png")
