"""Faceless painted scenes for the Barsisa story. draw(d,t,k)."""
import math, random
from common import *

def sky(d,top,bot):
    for i in range(70): d.rectangle((0,180+i*10,W,190+i*10),fill=mix(top,bot,i/69))
def stars(d,t,n=140):
    r=random.Random(7)
    for i in range(n):
        x,y=r.randrange(W),r.randrange(190,520); s=2+(math.sin(t*9+i)>0.6)*2
        d.ellipse((x,y,x+s,y+s),fill=(235,232,210))
def moon(d,x,y,bg):
    for i in range(8,0,-1): d.ellipse((x-60-i*14,y-60-i*14,x+60+i*14,y+60+i*14),fill=mix(bg,(250,240,200),.22*(1-i/9)))
    d.ellipse((x-60,y-60,x+60,y+60),fill=(250,240,205))
def hills(d,base,amp,col,shift,phase):
    pts=[(x,base+amp*math.sin((x+shift)/230+phase)+amp*.4*math.sin((x+shift)/71+phase*2)) for x in range(0,W+20,20)]
    d.polygon(pts+[(W,875),(0,875)],fill=col)
def hermitage(d,x,y,lamp,t):
    wall=(34,30,42)
    d.rectangle((x-110,y-200,x+110,y),fill=wall); d.pieslice((x-110,y-290,x+110,y-110),180,360,fill=wall)
    d.rectangle((x+110,y-130,x+210,y),fill=wall)
    if lamp:
        f=lamp*(.9+.1*math.sin(t*40))
        d.rounded_rectangle((x-32,y-150,x+32,y-70),30,fill=mix(wall,(255,196,90),f))
def sheep(d,x,y):
    d.ellipse((x-34,y-22,x+34,y+18),fill=(208,204,196)); d.ellipse((x+22,y-30,x+52,y-4),fill=(56,48,50))
    for k in (-20,-6,10,22): d.line((x+k,y+12,x+k,y+34),fill=(56,48,50),width=6)
def smoke(d,x,y,t,s=1.0):
    r=random.Random(11)
    for i in range(46):
        h=(i/46+t*.6)%1
        cx=x+math.sin(h*9+i)*70*h*s+r.randrange(-20,20); cy=y-h*380*s; rr=(14+h*46)*s
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=mix((8,6,14),(70,34,70),h))
    for dx in (-24,24): d.ellipse((x+dx*s-9,y-300*s,x+dx*s+9,y-288*s),fill=(220,60,50))

def draw(d,t,k):
    e=ease(t)
    if k=="dawn":
        sky(d,(52,60,104),(236,170,120)); hills(d,600,50,(98,72,92),t*60,1); hills(d,700,40,(62,48,66),t*140,3)
        hermitage(d,1300,690,.5,t); hills(d,790,26,(38,32,44),t*230,5)
    elif k in ("night","shelter","tempt","fall"):
        dark={"night":0,"shelter":0,"tempt":.35,"fall":.7}[k]
        top=mix((12,18,44),(30,6,16),dark); sky(d,top,mix((46,62,104),(84,30,40),dark)); stars(d,t,int(150*(1-dark)))
        moon(d,360,330,top); hills(d,640,46,(26,30,54),t*50,2); hermitage(d,1250,720,1 if k!="fall" else 1-e,t)
        hills(d,780,28,(14,16,30),t*120,4)
        if k=="shelter":
            for i in range(5): sheep(d,int(150+i*120+260*e),800+(i%2)*26)
        if k=="tempt": smoke(d,1620,820,t,.3+e*.8)
        if k=="fall": smoke(d,1650,820,t,1.15)
    elif k=="bury":
        sky(d,(10,10,22),(44,30,50)); moon(d,1500,320,(10,10,22)); hills(d,700,30,(20,18,30),0,1)
        d.line((560,760,560,520),fill=(10,8,14),width=22)
        for a,b in ((-90,-90),(80,-120),(-40,-160),(110,-50)): d.line((560,580,560+a,580+b),fill=(10,8,14),width=12)
        d.ellipse((760,745,1120,815),fill=mix((20,18,30),(96,72,58),e)); smoke(d,1380,830,t,.7)
    elif k=="dream":
        sky(d,(34,24,66),(120,96,150)); stars(d,t,90)
        for i in range(4):
            x=330+i*420; y=520+28*math.sin(t*5+i*1.7)
            if t<i*.14: continue
            for dx,dy,r in ((-80,20,70),(0,-25,100),(90,20,72),(0,35,90)): d.ellipse((x+dx-r,y+dy-r,x+dx+r,y+dy+r),fill=(214,206,232))
            d.ellipse((x-60,y+20,x+60,y+55),fill=(96,72,58)); d.line((x+80,y+40,x+80,y-60),fill=(50,40,56),width=10)
        hills(d,800,20,(30,22,48),0,2)
    elif k in ("king","judge"):
        sky(d,(96,50,50),(232,150,86)); hills(d,720,24,(90,56,44),0,3)
        stone=(62,44,44); d.rectangle((520,360,1400,790),fill=stone)
        for x in range(520,1400,110): d.rectangle((x,310,x+60,362),fill=stone)
        for x in (420,1400): d.rectangle((x,280,x+120,790),fill=(48,34,36)); d.polygon([(x-20,280),(x+60,190),(x+140,280)],fill=(48,34,36))
        gap=int(120*e) if k=="king" else 0
        d.pieslice((810,440,1110,740),180,360,fill=(232,168,90)); d.rectangle((810,590,1110,790),fill=(232,168,90))
        d.rectangle((810,590,960-gap,790),fill=(40,26,24)); d.rectangle((960+gap,590,1110,790),fill=(40,26,24))
        if k=="judge": smoke(d,1700,850,t,.9)
    elif k=="alone":
        sky(d,(8,6,14),(34,20,30)); hills(d,740,18,(16,10,18),0,1)
        d.ellipse((900,770,1020,800),fill=(46,34,30)); d.rounded_rectangle((935,720,985,780),18,fill=mix((46,34,40),(255,180,80),1-e))
        smoke(d,int(1240+600*e),840,t,1-e*.6)
    elif k=="lesson":
        sky(d,(24,40,80),(244,190,120)); moon(d,960,int(720-280*e),(24,40,80)); hills(d,720,36,(58,50,80),t*60,2); hills(d,800,20,(28,26,46),t*130,4)
    elif k=="verse":
        sky(d,(10,26,30),(20,54,52))
        d.rounded_rectangle((200,260,1720,800),30,outline=AMBER,width=6)
        for i,l in enumerate(["« كَمَثَلِ الشَّيْطَانِ إِذْ قَالَ لِلْإِنسَانِ اكْفُرْ","فَلَمَّا كَفَرَ قَالَ إِنِّي بَرِيءٌ مِّنكَ","إِنِّي أَخَافُ اللَّهَ رَبَّ الْعَالَمِينَ »","[الحشر: 16]"]):
            rtl(d,(960,350+i*115),l,60 if i<3 else 44,INK if i<3 else AMBER)
