"""Original flat scenes for the short moral stories. draw(d,t,o): o = dict(sky=..., items=[...])."""
import math, random
from common import *

SKY={"morning":((120,160,200),(246,206,150)),"noon":((86,150,208),(196,224,236)),"evening":((62,48,92),(232,134,88)),"night":((10,16,38),(44,58,100))}
WOOD=(112,78,52); CLAY=(182,104,70); GOLD=(240,190,70)

def figure(d,x,y,col,s=1.0):
    """A faceless hooded shape."""
    d.polygon([(x-70*s,y),(x-42*s,y-190*s),(x+42*s,y-190*s),(x+70*s,y)],fill=col)
    d.ellipse((x-48*s,y-262*s,x+48*s,y-166*s),fill=col)

def draw(d,t,o):
    top,bot=SKY[o.get("sky","noon")]; e=ease(t)
    for i in range(60): d.rectangle((0,180+i*12,W,192+i*12),fill=mix(top,bot,i/59))
    if o.get("sky")=="night":
        r=random.Random(5)
        for i in range(110):
            x,y=r.randrange(W),r.randrange(190,560); d.ellipse((x,y,x+3,y+3),fill=(230,228,210))
    else:
        d.ellipse((230,250,370,390),fill=(252,230,170))
    for base,col,ph in ((690,mix(bot,(70,60,70),.6),1),(770,mix(bot,(40,32,40),.82),3)):
        d.polygon([(x,base+34*math.sin(x/240+ph+t*.3)) for x in range(0,W+20,20)]+[(W,875),(0,875)],fill=col)
    for it in o["items"]:
        k,x=it[0],it[1]
        if k=="man": figure(d,x,820,(52,60,82))
        elif k=="old": figure(d,x,820,(92,84,92),.9)
        elif k=="youth": figure(d,x,820,(58,112,104),.85)
        elif k=="woman": figure(d,x,820,(120,62,86),.95)
        elif k=="stall":
            d.rectangle((x-190,660,x+190,800),fill=WOOD)
            for i in range(6): d.polygon([(x-210+i*70,480),(x-140+i*70,480),(x-150+i*70,540),(x-220+i*70,540)],fill=CLAY if i%2 else INK)
            for sx in (-195,185): d.rectangle((x+sx,480,x+sx+12,800),fill=WOOD)
        elif k=="scale":
            tilt=it[2]*e
            d.line((x,650,x,480),fill=GOLD,width=14); d.line((x-150,500-tilt,x+150,500+tilt),fill=GOLD,width=12)
            for s in (-1,1):
                px,py=x+s*150,500+s*tilt
                d.line((px,py,px-55,py+90),fill=GOLD,width=4); d.line((px,py,px+55,py+90),fill=GOLD,width=4)
                d.chord((px-65,py+50,px+65,py+130),0,180,fill=GOLD)
        elif k=="bread":
            for i in range(it[2]): d.ellipse((x+i*56-40,635-(i%2)*16,x+i*56+40,680-(i%2)*16),fill=(214,156,82),outline=(140,92,44),width=3)
        elif k=="house":
            d.rectangle((x-190,540,x+190,800),fill=(104,78,70)); d.polygon([(x-220,545),(x,420),(x+220,545)],fill=(74,48,46))
            lit=it[2]
            d.rectangle((x-140,600,x-60,680),fill=(255,206,110) if lit else (34,30,38))
            d.pieslice((x+30,630,x+130,730),180,360,fill=(58,40,30)); d.rectangle((x+30,680,x+130,800),fill=(58,40,30))
        elif k=="letter":
            y=int(520-60*e); d.rectangle((x-90,y,x+90,y+115),fill=(240,232,208))
            d.line([(x-90,y),(x,y+62),(x+90,y)],fill=(150,130,100),width=5)
        elif k=="buckets":
            d.line((x-150,590,x+150,590),fill=WOOD,width=12)
            for s in (-1,1):
                bx=x+s*140
                d.line((bx,590,bx,660),fill=WOOD,width=5); d.polygon([(bx-48,660),(bx+48,660),(bx+34,750),(bx-34,750)],fill=CLAY)
                if s>0 and it[2]:
                    d.line((bx-6,668,bx+8,712),fill=(30,20,20),width=6)
                    for j in range(4):
                        yy=712+((t*9+j/4)%1)*110; d.ellipse((bx+4,yy,bx+16,yy+18),fill=(120,200,235))
        elif k=="flowers":
            r=random.Random(9); n=int(it[2]*min(1,t*1.5))
            for i in range(n):
                fx=x+r.randrange(-420,420); fy=r.randrange(800,860)
                d.line((fx,fy,fx,fy-34),fill=(70,140,80),width=5)
                c=[(240,96,110),GOLD,(238,238,230),(170,120,220)][i%4]; d.ellipse((fx-13,fy-48,fx+13,fy-22),fill=c)
        elif k=="candle":
            h=it[2]; fl=6*math.sin(t*50)
            d.rectangle((x-90,720,x+90,740),fill=WOOD); d.rectangle((x-18,720-h,x+18,720),fill=(236,226,196))
            if h>0:
                for i in range(6,0,-1): d.ellipse((x-30-i*22,690-h-30-i*22,x+30+i*22,690-h+30+i*22),fill=mix(mix(top,bot,(690-h-180)/720),(255,190,90),.05*(7-i)))
                d.ellipse((x-16,660-h-fl,x+16,716-h),fill=(255,196,80))
