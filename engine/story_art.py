"""Original drawn scenes for the story series. draw(d, t, o): t in 0..1, o = scene options."""
import math
from common import *
import fight_art, slide_art, three_art

SKIN=(214,170,138); COAT=(74,78,92); UNIFORM=(38,92,110); YELLOW=(245,200,50); WOOD=(120,84,58)
SKIES={"evening":((74,52,86),(200,118,84)),"rain":((34,44,60),(78,92,110)),"night":((8,14,30),(30,40,70)),"morning":((96,130,168),(216,196,170))}

def person(d,x,y,body,hair,sit=False,s=1.0,old=False):
    head=y-(250 if sit else 330)*s
    if sit:
        d.line([(x,y-60*s),(x+80*s,y-60*s),(x+80*s,y+40*s)],fill=(40,42,54),width=int(34*s),joint="curve")
        d.rounded_rectangle((x-52*s,y-210*s,x+52*s,y-50*s),int(40*s),fill=body)
    else:
        for k in (-24,24): d.line((x+k*s,y-90*s,x+k*s,y+40*s),fill=(40,42,54),width=int(30*s))
        d.rounded_rectangle((x-55*s,y-290*s,x+55*s,y-80*s),int(40*s),fill=body)
    d.ellipse((x-42*s,head-42*s,x+42*s,head+42*s),fill=SKIN)
    if old:
        d.chord((x-45*s,head-47*s,x+45*s,head+20*s),180,360,fill=hair)
    else:
        d.chord((x-48*s,head-52*s,x+48*s,head+34*s),170,370,fill=hair)
        d.ellipse((x-66*s,head-14*s,x-26*s,head+34*s),fill=hair)

def raincoat(d,x,y,s=1.0):
    d.polygon([(x-42*s,y-40*s),(x+42*s,y-40*s),(x+66*s,y+44*s),(x-66*s,y+44*s)],fill=YELLOW)
    d.chord((x-30*s,y-72*s,x+30*s,y-14*s),180,360,fill=YELLOW)
    for k in range(3): d.ellipse((x-5*s,y+(-22+k*22)*s,x+5*s,y+(-12+k*22)*s),fill=(150,110,20))

def draw(d,t,o):
    if o.get("jurayj"):
        import jurayj_art
        return jurayj_art.draw(d,t,o["jurayj"])
    if o.get("moral"):
        import moral_art
        return moral_art.draw(d,t,o["moral"])
    if o.get("barsisa"):
        import barsisa_art
        return barsisa_art.draw(d,t,o["barsisa"])
    if o.get("three"): return three_art.draw(d,t,o)
    if o.get("slide"): return slide_art.draw(d,t,o)
    if o.get("fight"): return fight_art.draw(d,t,o)
    if o.get("note"): return note(d,t,o["note"])
    if o.get("tag"): return tag(d,t)
    top,bot=SKIES[o.get("sky","evening")]
    for i in range(30): d.rectangle((0,180+i*18,W,198+i*18),fill=mix(top,bot,i/29))
    d.rectangle((0,720,W,875),fill=(52,50,58)); d.rectangle((0,720,W,736),fill=AMBER)
    d.line((0,850,W,850),fill=(130,136,150),width=8)
    if not o.get("noclock"):
        d.ellipse((1630,230,1790,390),fill=INK,outline=(30,30,40),width=10)
        d.line((1710,310,1710+38*math.cos(math.radians(60)),310+38*math.sin(math.radians(60))),fill=BLACK,width=10)
        d.line((1710,310,1710,370),fill=BLACK,width=6)
        d.line((1710,180,1710,230),fill=(30,30,40),width=12)
    if o.get("train"):
        x=int(W-(W+200)*ease(t*1.5)) if o["train"]=="arrive" else int(150-1900*ease(max(0,t-.3)*1.4))
        for k in range(3):
            cx=x+k*560
            d.rounded_rectangle((cx,400,cx+540,700),34,fill=(150,54,60))
            for w in range(4): d.rectangle((cx+40+w*125,450,cx+130+w*125,550),fill=(250,222,150))
            for wx in (90,450): d.ellipse((cx+wx-32,680,cx+wx+32,744),fill=BLACK)
    # bench
    d.rectangle((520,640,1020,668),fill=WOOD); d.rectangle((520,540,1020,572),fill=WOOD)
    for x in (545,995): d.line((x,540,x,745),fill=(60,44,34),width=16)
    man=o.get("man",True)
    if man:
        person(d,660,700,COAT,(200,200,206),sit=True,old=True)
    w=o.get("woman")
    if w=="sit": person(d,860,700,UNIFORM,(70,40,30),sit=True)
    elif w=="stand": person(d,1220+int((1-ease(t*2))*200),710,UNIFORM,(70,40,30))
    c=o.get("coat")
    if c=="man": raincoat(d,715,610)
    elif c=="woman": raincoat(d,915,610)
    elif c=="bench": raincoat(d,770,600,1.2)
    if o.get("candy"):
        for k in range(5): d.ellipse((760+k*22,622-(k%2)*14,790+k*22,646-(k%2)*14),fill=YELLOW,outline=INK,width=2)
    if o.get("child"):   # memory: a small faded figure
        g=mix(mix(top,bot,.7),YELLOW,ease(t*1.5)*.8)
        d.ellipse((1345,485,1415,555),fill=g); d.polygon([(1380,550),(1325,700),(1435,700)],fill=g)
    if o.get("sky")=="rain":
        for i in range(220):
            x=(i*97)%W; y=180+((i*53+t*5200)%660)
            d.line((x,y,x-8,y+30),fill=(150,170,200),width=2)

def tag(d,t):
    d.rectangle((0,180,W,875),fill=(22,26,40))
    raincoat(d,960,520,5.0)
    d.rounded_rectangle((830,345,1090,435),10,fill=INK)
    if t>.3: text(d,(960,390),"N O R A",int(46),(150,40,40))

def note(d,t,lines):
    d.rectangle((0,180,W,875),fill=(22,26,40))
    d.rectangle((510,215,1410,850),fill=(238,228,202))
    for y in range(330,830,100): d.line((550,y,1370,y),fill=(190,176,150),width=2)
    for i,l in enumerate(lines):
        if t>i*.2: text(d,(960,295+i*100),l,48,(40,44,80))
