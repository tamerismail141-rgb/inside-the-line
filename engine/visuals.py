"""Original animated diagrams. Each takes (draw, t) with t in 0..1 over the scene.
Drawing area: x 80..1840, y 190..860. Diagrams are schematic and not to scale."""
import math, random
from common import *

# ---------- float glass ----------
def glass_question(d, t):
    for i,(lab,col) in enumerate([("ROLLED PLATE",RED),("FLOAT GLASS",CYAN)]):
        x = 140+i*880
        box(d,(x,230,x+760,800))
        pts=[(x+60+j*8, 520+(0 if i else 26*math.sin(j/6)+9*math.sin(j/2.3))) for j in range(81)]
        d.line(pts,fill=col,width=30)
        text(d,(x+380,320),lab,52,col)
        if t>.35+i*.15:
            text(d,(x+380,680),"flat on its own" if i else "needs grinding + polishing",40)

def glass_batch(d, t):
    names=[("SILICA SAND",AMBER),("SODA ASH",INK),("LIMESTONE",SILVER),("DOLOMITE",MUTED),("CULLET",CYAN)]
    for i,(n,c) in enumerate(names):
        y=250+i*120
        if t>i*.08:
            box(d,(100,y-45,520,y+45),outline=c); text(d,(310,y),n,36,c)
            arrow(d,(540,y),(850,520),fill=mix(BG,c,.6),width=6)
    box(d,(880,330,1800,720),outline=AMBER)
    level=int(690-220*ease(t*1.4))
    d.rectangle((900,level,1780,700),fill=mix(RED,AMBER,.5+.3*math.sin(t*20)))
    text(d,(1340,390),"MELTING FURNACE",48)
    text(d,(1340,780),"about 1,500 °C",60,AMBER)

def bath(d, t, fill_to=1.0):
    d.rectangle((300,600,1640,720),fill=(92,104,120))
    text(d,(970,660),"MOLTEN TIN",48,INK)
    x1=int(330+1290*ease(fill_to))
    d.polygon([(330,560),(x1,578),(x1,600),(330,600)],fill=CYAN)
    for i in range(6):
        px=350+((t*1.6+i/6)%1)*(x1-380)
        if px>350: d.ellipse((px-7,582,px+7,596),fill=INK)

def glass_float(d, t):
    bath(d,t,t*1.6)
    d.polygon([(100,330),(330,520),(330,575),(100,430)],fill=AMBER)
    text(d,(210,290),"GLASS IN",40,AMBER); text(d,(200,560),"≈1,100 °C",36)
    text(d,(1630,480),"≈600 °C",36); text(d,(1600,520),"solid ribbon",36,CYAN)
    text(d,(970,260),"Glass floats: it is far less dense than tin",48)
    if t>.5: text(d,(970,340),"glass ≈ 2.5 g/cm³     tin ≈ 7 g/cm³",44,MUTED)

def glass_tin(d, t):
    x0,x1=200,1720
    def X(c): return x0+(x1-x0)*c/2800
    d.line((x0,560,x1,560),fill=MUTED,width=8)
    for c in (0,500,1000,1500,2000,2500):
        d.line((X(c),545,X(c),575),fill=MUTED,width=5); text(d,(X(c),620),f"{c:,} °C",32,MUTED)
    g=ease(t*1.8)
    d.line((X(232),480,X(232)+(X(2600)-X(232))*g,480),fill=AMBER,width=40)
    text(d,(X(232),410),"melts 232 °C",38,AMBER)
    if g>.95: text(d,(X(2450),410),"boils ≈2,600 °C",38,AMBER)
    if t>.55:
        d.rectangle((X(600),680,X(1100),730),fill=CYAN)
        text(d,(X(850),780),"float bath working range",40,CYAN)
    text(d,(960,260),"Tin stays liquid across the whole process",52)

def glass_thickness(d, t):
    cases=[("STRETCH FASTER","thinner than 6.8 mm",14,3.0),("LET IT SETTLE","≈ 6.8 mm",44,1.6),("TOP ROLLERS HOLD","thicker than 6.8 mm",90,0.8)]
    for i,(a,b,th,sp) in enumerate(cases):
        y=290+i*220
        if t<i*.22: continue
        text(d,(320,y),a,42,AMBER)
        d.rectangle((620,y+th//2,1400,y+th//2+36),fill=(92,104,120))
        d.rectangle((620,y-th//2,1400,y+th//2),fill=CYAN)
        for k in range(4):
            px=640+((t*sp*2+k/4)%1)*720
            arrow(d,(px,y),(px+50,y),fill=BG,width=8,head=20)
        text(d,(1620,y),b,34)

def glass_lehr(d, t):
    box(d,(330,330,1580,720),outline=AMBER)
    for i in range(10):
        d.rectangle((345+i*122,345,467+i*122,705),fill=mix((150,66,30),PANEL,i/9))
    d.rectangle((100,515,1820,545),fill=CYAN)
    for i in range(14):
        cx=130+i*128
        d.ellipse((cx-28,548,cx+28,604),outline=SILVER,width=6)
        a=t*25
        d.line((cx,576,cx+26*math.cos(a),576+26*math.sin(a)),fill=SILVER,width=5)
    text(d,(955,260),"THE LEHR: slow, controlled cooling",52)
    text(d,(220,450),"≈600 °C",40,AMBER); text(d,(1710,450),"cooler",40,CYAN)
    if t>.5: text(d,(955,790),"Goal: relieve locked-in stress so the ribbon can be cut",42)

def glass_cut(d, t):
    d.rectangle((100,480,1820,560),fill=CYAN)
    fx=((t*2.2)%1)*1500+150
    d.ellipse((fx-12,505,fx+12,529),fill=RED)
    box(d,(820,260,1100,380),outline=AMBER); text(d,(960,320),"SCANNER",40)
    d.polygon([(960,385),(880,478),(1040,478)],fill=mix(BG,AMBER,.35))
    for c in (1300,1650):
        d.line((c,440,c,600),fill=INK,width=8); text(d,(c,400),"CUT",36)
    text(d,(960,690),"Flaws are mapped, then cutters work around them",46)
    text(d,(960,780),"100 million+ measurements per second (Pilkington)",38,MUTED)

# ---------- aluminium can ----------
def can(d, cx, top, w, h, col=SILVER, neck=False, label=True):
    x0,x1=cx-w//2,cx+w//2
    if neck:
        d.polygon([(x0+w*.12,top),(x1-w*.12,top),(x1,top+h*.14),(x0,top+h*.14)],fill=col)
        d.rectangle((x0,top+h*.14,x1,top+h),fill=col)
    else:
        d.rectangle((x0,top,x1,top+h),fill=col)
    d.rectangle((x0+w*.1,top+h*.16,x0+w*.18,top+h-10),fill=mix(col,INK,.6))

def can_question(d, t):
    can(d,960,270,300,520,neck=True)
    for i,(y,a,b) in enumerate([(420,"wall","thinner than the base"),(760,"base","stays close to sheet gauge")]):
        if t>.2+i*.3:
            arrow(d,(1400,y),(1125,y)); text(d,(1580,y-30),a.upper(),48,AMBER); text(d,(1580,y+30),b,30)
    text(d,(420,530),"One flat sheet.\nNo side seam.",54)

def can_cup(d, t):
    for i in range(3):
        for j in range(4):
            cx,cy=200+j*140,330+i*150
            gone = (i*4+j) < t*14
            d.ellipse((cx-60,cy-60,cx+60,cy+60),fill=BG if gone else SILVER,outline=MUTED,width=4)
    text(d,(410,800),"coil of sheet, 0.2–0.3 mm",36)
    arrow(d,(760,480),(940,480))
    py=250+170*ease(math.sin(t*math.pi*3)**2)
    d.rectangle((1180,py,1560,py+160),fill=AMBER); text(d,(1370,py+80),"PUNCH",44,BG)
    d.polygon([(1100,600),(1160,600),(1160,720),(1580,720),(1580,600),(1640,600),(1640,760),(1100,760)],fill=PANEL)
    d.line([(1180,600),(1180,700),(1560,700),(1560,600)],fill=SILVER,width=16)
    text(d,(1370,820),"shallow cup, ≈88 mm across",40)

def can_iron(d, t):
    p=ease(t*1.15)
    tip=300+1250*p
    for k,x in enumerate((760,1040,1320)):
        gap=92-k*14
        for s in (-1,1):
            d.polygon([(x-60,520+s*230),(x+60,520+s*230),(x+30,520+s*gap),(x-30,520+s*(gap+18))],fill=AMBER)
        text(d,(x,800),f"ring {k+1}",34,MUTED)
    th=34-int(22*p)
    d.rectangle((150,500,tip-20,540),fill=MUTED)
    for s in (-1,1):
        d.line((max(200,tip-260-520*p),520+s*(70-int(14*p)),tip,520+s*(70-int(14*p))),fill=SILVER,width=th)
    d.line((tip,450+int(14*p),tip,590-int(14*p)),fill=SILVER,width=34)
    text(d,(960,240),"DRAWING AND WALL IRONING: the wall gets thinner and longer",46)

def can_wall(d, t):
    bars=[("starting sheet",250,MUTED),("finished wall",75,AMBER),("typical office paper",100,CYAN)]
    for i,(n,v,c) in enumerate(bars):
        y=330+i*170
        text(d,(570,y),n,38,anchor="rm")
        w=int(v*3.6*ease(t*2-i*.3))
        if w>4:
            d.rectangle((600,y-45,600+w,y+45),fill=c)
            text(d,(630+w,y),f"≈{v} µm",44,c,anchor="lm")
    text(d,(960,810),"1,000 µm = 1 mm",36,MUTED)

def can_finish(d, t):
    steps=["TRIM","WASH","PRINT","COAT INSIDE","BAKE"]
    for i,s in enumerate(steps):
        x=110+i*350
        on = t*6>i
        box(d,(x,620,x+300,720),outline=AMBER if on else PANEL); text(d,(x+150,670),s,34,INK if on else MUTED)
        col = SILVER if i<2 or not on else (RED if i==2 else mix(SILVER,AMBER,.4))
        can(d,x+150,300,150,260,col)
        if i<4: arrow(d,(x+305,670),(x+345,670),width=6,head=16)

def can_neck(d, t):
    p=ease(t*1.3); w=360
    top=330; nw=w-int(90*p)
    d.polygon([(960-nw//2,top),(960+nw//2,top),(960+w//2,top+110),(960-w//2,top+110)],fill=SILVER)
    d.rectangle((960-w//2,top+108,960+w//2,800),fill=SILVER)
    for s in (-1,1):
        x=960+s*(nw//2+55)
        arrow(d,(x+s*170,370),(x,370))
    text(d,(960,240),"NECKING: many small squeezes, not one big one",48)
    text(d,(430,620),f"step {min(11,1+int(p*11))} of 11\n(ASME example)",48,AMBER)
    if t>.6: text(d,(1520,620),"smaller lid\n= less metal",48,CYAN)

def can_seam(d, t):
    p=ease(t*1.4)
    text(d,(960,260),"THE DOUBLE SEAM: two edges folded into each other",48)
    gap=int(150*(1-p))
    # can body: wall rising into an outward hook
    d.line([(860,800),(860,450),(990,450),(990,540)],fill=SILVER,width=30,joint="curve")
    # lid: flat panel rising over the body hook and curling under it
    lid=[(1300,600),(910,600),(910,390),(1050,390),(1050,590),(960,590),(960,500)]
    d.line([(x,y-gap) for x,y in lid],fill=AMBER,width=30,joint="curve")
    text(d,(640,640),"CAN BODY",48,SILVER); text(d,(1440,600),"LID",48,AMBER)
    if t>.6: text(d,(1430,750),"airtight,\nwithout welding",44,CYAN)

# ---------- bottleneck ----------
def line4(d, t, times, hl=None, note="", queue=True):
    names=["CUT","DRILL","PAINT","PACK"]
    worst=max(range(4),key=lambda i:times[i])
    for i,(n,s) in enumerate(zip(names,times)):
        x=130+i*440
        c = RED if i==worst else CYAN
        box(d,(x,420,x+300,640),outline=c,width=8)
        text(d,(x+150,490),n,46); text(d,(x+150,575),f"{s} s",60,c)
        if i<3: arrow(d,(x+310,530),(x+430,530),fill=MUTED,width=8)
    if queue:
        n=int(1+t*18)
        x=130+worst*440
        for k in range(n):
            px,py=x-30-(k%3)*36, 380-(k//3)*36
            d.rectangle((px,py,px+30,py+30),fill=AMBER)
    rate=3600/max(times)
    text(d,(960,740),f"line output: {rate:.0f} units per hour",60,AMBER)
    if note: text(d,(960,820),note,38,MUTED)

def bn_intro(d,t): line4(d,t,[40,55,90,45],note="invented example, to show the arithmetic")
def bn_math(d,t):
    line4(d,t,[40,55,90,45],queue=False,note="3,600 seconds ÷ 90 seconds = 40")
    text(d,(960,270),"The slowest step sets the pace",56)
def bn_wrong(d,t):
    s=round(40-10*ease(t*2))
    line4(d,t,[s,55,90,45],note="CUT got faster. Output did not change.")
def bn_fix(d,t):
    s=round(90-30*ease(t*1.8))
    line4(d,t,[40,55,s,45],queue=False,note="Same money, spent on PAINT instead")
def bn_move(d,t):
    line4(d,t,[40,55,50 if t>.3 else 60,45],note="PAINT at 50 s: the bottleneck moves to DRILL" if t>.3 else "PAINT at 60 s")
def bn_takt(d,t):
    text(d,(960,260),"TAKT TIME = available time ÷ customer demand",54)
    if t>.2: text(d,(960,420),"7.5 hours = 27,000 seconds",50,CYAN)
    if t>.35: text(d,(960,510),"demand = 450 units",50,CYAN)
    if t>.5: text(d,(960,640),"27,000 ÷ 450 = 60 seconds per unit",64,AMBER)
    if t>.7: text(d,(960,780),"Any step slower than 60 s cannot meet demand",40)
def bn_steps(d,t):
    s=["IDENTIFY the constraint","EXPLOIT it: no idle time","SUBORDINATE: others follow its pace","ELEVATE it: add capacity","REPEAT: find the new one"]
    for i,x in enumerate(s):
        if t*6>i:
            y=240+i*125
            box(d,(360,y,1560,y+100),outline=AMBER)
            d.ellipse((385,y+15,455,y+85),fill=AMBER); text(d,(420,y+50),str(i+1),40,BG)
            text(d,(1000,y+50),x,44)

# ---------- thumbnail art (draws inside x 940..1880, y 200..900) ----------
def thumb_glass(d,t):
    d.rectangle((960,640,1860,800),fill=(92,104,120)); text(d,(1410,720),"LIQUID TIN",70)
    d.rectangle((960,540,1860,640),fill=CYAN); d.polygon([(960,260),(1180,540),(1060,540),(960,420)],fill=AMBER)
    text(d,(1500,470),"GLASS",90,CYAN)
def thumb_can(d,t):
    can(d,1400,200,420,700,neck=True)
    arrow(d,(1780,520),(1615,520),width=34,head=80)
def thumb_bn(d,t):
    for k in range(18): x,y=990+(k%3)*110,720-(k//3)*105; d.rectangle((x,y,x+90,y+85),fill=AMBER)
    box(d,(1400,520,1850,805),outline=RED,width=18); text(d,(1625,600),"90 s",110,RED); text(d,(1625,725),"BOTTLENECK",46)
