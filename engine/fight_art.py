"""Original fantasy duel: Sakhr (stone guardian) vs Wameed (small lightning warrior). draw(d,t,o)."""
import math, random
from common import *

FIRE=(255,140,40); STONE=(112,108,116); DARK=(72,68,80); BOLT=(150,235,255); CLOAK=(40,70,150); WATER=(36,110,170)

def bolt(d,a,b,seed,w=9):
    r=random.Random(seed); pts=[a]
    for i in range(1,9):
        f=i/9; pts.append((a[0]+(b[0]-a[0])*f+r.randint(-38,38), a[1]+(b[1]-a[1])*f+r.randint(-38,38)))
    pts.append(b); d.line(pts,fill=(60,130,200),width=w*3,joint="curve"); d.line(pts,fill=BOLT,width=w,joint="curve")

def giant(d,x,y,arm=0.0,glow=1.0,kneel=0.0,crack=0.0):
    y+=kneel*90; c=mix(STONE,FIRE,.25+.75*glow) if glow else DARK
    P=lambda pts,f: d.polygon([(x+a,y+b) for a,b in pts],fill=f,outline=(30,28,36))
    for s in (-1,1): P([(s*30,-160),(s*130,-150),(s*150,40-kneel*90),(s*40,40-kneel*90)],DARK)
    P([(-190,-430),(-60,-480),(120,-470),(200,-400),(130,-140),(-120,-140)],STONE)
    P([(-70,-560),(40,-585),(95,-520),(60,-455),(-55,-460)],STONE)
    for s in (-32,28): d.ellipse((x+s,y-535,x+s+24,y-515),fill=c)
    d.line([(x-90,y-430),(x-30,y-340),(x-70,y-270),(x+10,y-180)],fill=c,width=10)
    d.line([(x+110,y-420),(x+40,y-330),(x+80,y-240)],fill=c,width=8)
    if crack: d.line([(x+10,y-470),(x-20,y-380),(x+35,y-300),(x-10,y-220),(x+20,y-145)],fill=INK,width=int(6+18*crack))
    # fists: back one hangs, front one swings
    P([(180,-400),(265,-330),(285,-190),(200,-170)],DARK); P([(190,-200),(300,-195),(305,-100),(195,-95)],STONE)
    hx,hy=-290-160*arm,-260+150*arm-260*math.sin(math.pi*min(arm,1))
    d.line([(x-170,y-390),(x+hx,y+hy)],fill=DARK,width=90)
    P([(hx-85,hy-70),(hx+60,hy-85),(hx+85,hy+55),(hx-60,hy+80)],STONE)

def fighter(d,x,y,face=1,glow=True,stone=0.0):
    body=mix(CLOAK,STONE,stone); skin=mix((200,160,130),STONE,stone)
    d.polygon([(x-20*face,y-120),(x-150*face*(1-stone),y-40),(x-60*face,y-20),(x-10*face,y-60)],fill=mix((28,44,104),DARK,stone))
    for k in (-22,30): d.line([(x,y-55),(x+k,y)],fill=DARK,width=18)
    d.polygon([(x-30,y-130),(x+30,y-130),(x+38,y-45),(x-38,y-45)],fill=body)
    d.ellipse((x-30,y-188,x+30,y-128),fill=skin)
    d.chord((x-38,y-198,x+38,y-122),160,380,fill=body)
    if glow and not stone:
        d.ellipse((x+4*face,y-164,x+18*face if face>0 else x+4*face,y-152) if face>0 else (x-18,y-164,x-4,y-152),fill=BOLT)
        d.line([(x+30*face,y-100),(x+120*face,y-160)],fill=BOLT,width=10)

def burst(d,x,y,f,seed):
    r=random.Random(seed)
    for i in range(22):
        a=i/22*6.283+r.random()*.2; r0=40+f*160; r1=r0+60+r.random()*220*(1-f)
        d.line((x+r0*math.cos(a),y+r0*math.sin(a),x+r1*math.cos(a),y+r1*math.sin(a)),fill=INK if i%2 else AMBER,width=10)
    for i in range(18):
        a=-r.random()*3.14; v=200+r.random()*420
        px=x+math.cos(a)*v*f; py=y+math.sin(a)*v*f+380*f*f; s=8+r.random()*18
        d.polygon([(px-s,py),(px,py-s),(px+s,py+s*.4)],fill=STONE)

def draw(d,t,o):
    k=o["fight"]; hit=.55
    shake=0
    if k in ("clash","quake","final") and hit<t<hit+.3: shake=int(26*(1-(t-hit)/.3)*math.sin(t*260))
    dx,dy=shake,shake//2
    top,bot=((14,10,32),(120,44,52)) if k not in ("flood","after") else ((14,28,56),(70,120,150))
    for i in range(30): d.rectangle((0,180+i*18,W,198+i*18),fill=mix(top,bot,i/29))
    for base,col,step in ((640,(44,30,54),260),(720,(30,22,40),340)):
        pts=[(0,875)]+[(i*step//2+dx,base-(150 if i%2 else 0)) for i in range(0,2*W//step+3)]+[(W,875)]
        d.polygon(pts,fill=col)
    d.rectangle((0,760+dy,W,875),fill=(40,32,38))
    r=random.Random(5)
    for i in range(70):   # drifting embers
        x=(r.randrange(W)+t*90)%W; y=180+(r.randrange(680)-t*160)%680
        d.ellipse((x,y,x+6,y+6),fill=FIRE)
    gx,gy=1350+dx,790+dy; wx,wy=430+dx,790+dy; e=ease(t*2)
    if k=="rise":
        giant(d,gx,gy+int((1-e)*560),glow=e); d.rectangle((0,790+dy,W,875),fill=(40,32,38))
    elif k=="arrive":
        giant(d,gx,gy); y=int(200+590*ease(t*2.5))
        if t<.55: bolt(d,(wx-60,180),(wx,y-80),int(t*30),14)
        fighter(d,wx,y)
        if .4<t<.7: burst(d,wx,780,(t-.4)/.3,3)
    elif k=="speed":
        giant(d,gx,gy,glow=1)
        spots=[(420,790),(900,420),(1650,700),(1180,330),(700,790),(1720,400),(1000,760)]
        i=min(int(t*12),11); a,b=spots[i%7],spots[(i+1)%7]; f=(t*12)%1
        for j in range(3): bolt(d,spots[(i-j)%7],spots[(i-j+1)%7],i-j,8-j*2)
        fighter(d,int(a[0]+(b[0]-a[0])*f),int(a[1]+(b[1]-a[1])*f),1 if b[0]>a[0] else -1)
        if f>.6: burst(d,gx-40,500,(f-.6)*2,i)
    elif k in ("clash","quake"):
        giant(d,gx,gy,arm=ease((t-.25)/.3))
        px=int(430+420*ease(t/hit)) if k=="clash" else int(850-520*ease((t-hit)*3)) if t>hit else 850
        py=int(790-330*math.sin(math.pi*min(t/hit,1)*.5)) if k=="clash" else 790
        if t>hit and k=="clash": px=int(850-600*ease((t-hit)*3)); py=int(460+330*ease((t-hit)*3))
        for j in range(6): d.line((px-90-j*70,py-70+(j%3)*24,px-30-j*30,py-70+(j%3)*24),fill=BOLT,width=6)
        fighter(d,px,py)
        if t>hit: burst(d,880,520 if k=="clash" else 780,min(1,(t-hit)/.35),9)
    elif k=="charge":
        giant(d,gx,gy,arm=.5,glow=1,kneel=.4); g=ease(t)
        for j in range(int(3+g*9)):
            a=j*2.4+t*9; bolt(d,(wx+int(300*math.cos(a)),650+int(300*math.sin(a))),(wx,690),j+int(t*24),5)
        d.ellipse((wx-int(40+g*120),690-int(40+g*120),wx+int(40+g*120),690+int(40+g*120)),outline=BOLT,width=12)
        fighter(d,wx,wy)
    elif k=="final":
        px=int(wx+(gx-wx+260)*ease((t-.3)/.25))
        giant(d,gx,gy,arm=.2,glow=1 if t<hit else max(0,1-(t-hit)*2),crack=ease((t-hit)*4) if t>hit else 0)
        if t>.3: bolt(d,(wx,700),(px,560),int(t*40),22)
        fighter(d,px,640 if t>.3 else 790)
        if t>hit: burst(d,gx,500,min(1,(t-hit)/.4),21)
        if hit<t<hit+.05: d.rectangle((0,180,W,875),fill=INK)
    elif k=="flood":
        giant(d,1100+dx,gy,glow=0,kneel=1,crack=1)
        h=int(260*ease(t*1.3))
        for i,c in enumerate((WATER,(60,140,200))):
            pts=[(x,860-h+i*40+22*math.sin(x/90+t*14+i*2)) for x in range(700,W+40,40)]
            d.polygon([(700,875)]+pts+[(W,875)],fill=c)
        fighter(d,520,790,glow=False)
    elif k=="after":
        for i in range(5): d.line([(x,800+i*18+10*math.sin(x/70+t*5+i)) for x in range(1150,W+40,40)],fill=WATER,width=14)
        s=ease(t*1.2); giant(d,1000,800,glow=0,kneel=1,crack=1)
        fighter(d,1210,790,face=-1,glow=False,stone=s)
        for j in range(3): d.ellipse((330+j*90,720,370+j*90,760),fill=AMBER)
