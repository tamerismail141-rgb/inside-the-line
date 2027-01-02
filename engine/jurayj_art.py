"""Faceless, dignified scenes for the Jurayj documentary. draw(d,t,o): o = {sky, items, ref, quote, label, points}."""
import math, random
from common import *

SKY={"dawn":((48,60,104),(214,150,112)),"day":((96,148,196),(214,206,180)),"dusk":((54,40,78),(206,116,80)),"night":((8,13,32),(38,50,92))}
CLAY=(168,110,76); DARK=(96,62,48); GOLD=(236,188,72); SAND=(150,118,86); CREAM=(240,232,208)

def figure(d,x,y,col,s=1.0):
    d.polygon([(x-62*s,y),(x-36*s,y-180*s),(x+36*s,y-180*s),(x+62*s,y)],fill=col)
    d.ellipse((x-40*s,y-245*s,x+40*s,y-165*s),fill=col)

def tower(d,x,y,gold=False,broken=0.0,lit=True):
    """The hermitage. broken 0..1 removes courses from the top."""
    body,edge=(GOLD,(160,120,30)) if gold else (CLAY,DARK)
    rows=12; keep=rows-int(broken*8)
    for r in range(keep):
        w=150-r*4; yy=y-r*34
        d.rectangle((x-w,yy-34,x+w,yy),fill=body,outline=edge,width=3)
        for k in range(-w+(r%2)*40,w,80): d.line((x+k,yy-34,x+k,yy),fill=edge,width=3)
    top=y-keep*34
    if broken<=0:
        d.pieslice((x-105,top-105,x+105,top+105),180,360,fill=body,outline=edge)
        d.rectangle((x-30,top+40,x+30,top+110),fill=(255,206,112) if lit else (40,28,30))
        d.pieslice((x-30,top+10,x+30,top+70),180,360,fill=(255,206,112) if lit else (40,28,30))
    else:
        r=random.Random(3)
        for i in range(int(40*broken)):
            bx=x+r.randrange(-300,300); by=r.randrange(810,862); d.rectangle((bx,by,bx+r.randrange(30,70),by+r.randrange(18,30)),fill=body,outline=edge)
    d.pieslice((x-42,y-90,x+42,y-6),180,360,fill=(48,30,26)); d.rectangle((x-42,y-48,x+42,y),fill=(48,30,26))

def panel(d,box):
    d.rounded_rectangle(box,24,fill=(13,20,36),outline=AMBER,width=4)

def draw(d,t,o):
    top,bot=SKY[o.get("sky","day")]; e=ease(t)
    for i in range(58): d.rectangle((0,180+i*12,W,192+i*12),fill=mix(top,bot,i/57))
    r=random.Random(5)
    if o.get("sky")=="night":
        for i in range(120):
            x,y=r.randrange(W),r.randrange(190,540); k=2+int(1.5*(1+math.sin(t*20+i)))
            d.ellipse((x,y,x+k,y+k),fill=(230,228,210))
    else:
        yy=330-int(30*e); d.ellipse((260,yy-60,380,yy+60),fill=(252,228,168))
    for base,col,ph in ((700,mix(bot,(84,66,64),.62),1),(780,mix(bot,(56,40,34),.84),3)):
        d.polygon([(x,base+28*math.sin(x/260+ph+t*.35)) for x in range(0,W+20,20)]+[(W,875),(0,875)],fill=col)
    for it in o.get("items",[]):
        k,x=it[0],it[1]
        if k=="tower": tower(d,x,828)
        elif k=="goldtower": tower(d,x,828,gold=True,lit=False)
        elif k=="ruin": tower(d,x,828,broken=min(1,.2+e))
        elif k=="worshipper":
            b=max(0,math.sin(t*math.pi*3))*16
            d.ellipse((x-170,820,x+170,855),fill=(110,52,48))
            d.polygon([(x-80,832),(x-55,742+b),(x+20,722+b),(x+85,832)],fill=(206,200,184))
            d.ellipse((x+20,704+b*2,x+92,776+b*2),fill=(206,200,184))
        elif k=="man": figure(d,x,842,(70,78,100))
        elif k=="woman": figure(d,x+int(it[2]*e) if len(it)>2 else x,842,(72,48,70),.94)
        elif k=="mother":
            figure(d,x,842,(52,58,70),.92); d.line((x+30,690,x+70,590),fill=(52,58,70),width=24)
        elif k=="crowd":
            for i in range(it[2]):
                figure(d,x+(i-it[2]/2)*86+int((1-e)*60),852-(i%2)*26,[(86,66,60),(66,72,86),(100,80,62)][i%3],.72)
        elif k=="tools":
            for i in range(5):
                bx=x+i*90-180; a=-.9+.5*math.sin(t*26+i); ex,ey=bx+120*math.sin(a),700-120*math.cos(a)
                d.line((bx,720,ex,ey),fill=(92,62,40),width=12); d.line((ex-30,ey-6,ex+30,ey+10),fill=(150,158,170),width=16)
        elif k=="sheep":
            for i in range(it[2]):
                sx=x+i*105+int(12*math.sin(t*5+i)); sy=822+(i%2)*20
                for dx in (-30,20): d.line((sx+dx,sy,sx+dx,sy+32),fill=(50,40,36),width=8)
                d.ellipse((sx-48,sy-44,sx+42,sy+12),fill=(232,226,210)); d.ellipse((sx+28,sy-48,sx+66,sy-12),fill=(60,48,44))
        elif k=="houses":
            for i in range(4):
                hx=x+i*150; h=110+(i%2)*40
                d.rectangle((hx-62,826-h,hx+62,826),fill=(138,98,76)); d.rectangle((hx-72,826-h-18,hx+72,826-h),fill=DARK)
                d.rectangle((hx-16,768,hx+16,826),fill=(48,30,26))
        elif k=="cradle":
            sway=int(8*math.sin(t*9))
            for i in range(9,0,-1): d.ellipse((x-60-i*24,700-i*22,x+60+i*24,780+i*16),fill=mix(mix(top,bot,.75),(255,224,150),.06*(10-i)))
            d.chord((x-130+sway,700,x+130+sway,850),0,180,fill=(116,76,50))
            d.ellipse((x-90+sway,742,x+90+sway,796),fill=CREAM)
        elif k=="rider":
            x=x+int(260*e); c=(58,42,40)
            for i,dx in enumerate((-80,-40,45,85)): d.line((x+dx,780,x+dx+int(18*math.sin(t*30+i*1.6)),850),fill=c,width=16)
            d.ellipse((x-110,725,x+110,815),fill=c); d.polygon([(x+70,750),(x+130,660),(x+165,672),(x+110,785)],fill=c)
            d.ellipse((x+125,650,x+195,695),fill=c); d.rectangle((x-55,722,x+50,765),fill=(150,40,52))
            figure(d,x,752,(132,40,58),.6); d.ellipse((x-22,590,x+22,606),fill=GOLD)
        elif k=="sage":
            bob=5*math.sin(t*14); figure(d,x,842+bob,(44,112,92),1.08); d.ellipse((x-30,586+bob,x+30,602+bob),fill=CREAM)
        elif k=="walkers":
            n=it[2]; shift=int((1-min(1,t*1.8))*420)*(1 if x>960 else -1)
            for i in range(n):
                px=x+(i-n/2)*104+shift; ph=t*38+i*1.7; y=838-abs(math.sin(ph))*14*(t<.56)
                figure(d,px,y,[(132,84,60),(66,88,120),(118,96,52),(96,62,96)][i%4],.74)
        elif k=="gifts":
            for i,col in enumerate(((176,52,68),(52,110,140),(120,80,150))):
                a=ease(t*3-i*.5); bx=x+i*130-130+int((1-a)*700); h=70+i%2*30
                d.rectangle((bx-48,844-h,bx+48,844),fill=col); d.rectangle((bx-8,844-h,bx+8,844),fill=GOLD)
                d.rectangle((bx-54,844-h-16,bx+54,844-h),fill=col); d.ellipse((bx-26,844-h-40,bx,844-h-14),outline=GOLD,width=7); d.ellipse((bx,844-h-40,bx+26,844-h-14),outline=GOLD,width=7)
        elif k=="book":
            fy=640+14*math.sin(t*10); fade=min(1,t*1.6) if len(it)>2 and it[2]=="leave" else 0
            x=x+int(520*fade); fy-=110*fade
            for i in range(8,0,-1): d.ellipse((x-60-i*20,fy-40-i*18,x+60+i*20,fy+60+i*14),fill=mix(mix(top,bot,.75),(255,226,150),.05*(9-i)))
            d.polygon([(x,fy-20),(x-110,fy-48),(x-110,fy+42),(x,fy+70)],fill=CREAM); d.polygon([(x,fy-20),(x+110,fy-48),(x+110,fy+42),(x,fy+70)],fill=(226,216,190))
            for j in range(4): d.line((x-92,fy-22+j*18,x-18,fy-2+j*18),fill=(130,110,80),width=4); d.line((x+92,fy-22+j*18,x+18,fy-2+j*18),fill=(130,110,80),width=4)
        elif k=="dog":
            c=(176,128,80); dk=(104,72,48); br=5*math.sin(t*90); tg=22+14*abs(math.sin(t*90))
            for dx in (-85,-45,35,70): d.line((x+dx,780,x+dx,842),fill=dk,width=22)
            d.line((x-100,755,x-160,705+int(14*math.sin(t*30))),fill=dk,width=18)
            d.ellipse((x-110,718-br,x+95,805+br),fill=c); d.ellipse((x+55,650+br,x+165,750+br),fill=c)
            d.ellipse((x+130,690+br,x+205,735+br),fill=c); d.ellipse((x+190,696+br,x+208,714+br),fill=(30,24,24))
            d.polygon([(x+68,668+br),(x+40,740+br),(x+92,715+br)],fill=dk); d.ellipse((x+125,676+br,x+139,690+br),fill=(30,24,24))
            d.rounded_rectangle((x+150,728+br,x+178,728+br+tg),14,fill=(224,96,110))
        elif k=="question":
            y=520+20*math.sin(t*8)
            d.polygon([(x-520,875),(x-180,520),(x,640),(x+200,430),(x+560,875)],fill=(26,22,40))
            d.text((x,y-170),"؟",font=font(int(170+60*e),False),fill=AMBER,anchor="mm")
        elif k=="hourglass":
            g=GOLD; d.rectangle((x-130,470,x+130,496),fill=g); d.rectangle((x-130,830,x+130,856),fill=g)
            d.line((x-110,496,x-8,663),fill=g,width=10); d.line((x+110,496,x+8,663),fill=g,width=10)
            d.line((x-8,663,x-110,830),fill=g,width=10); d.line((x+8,663,x+110,830),fill=g,width=10)
            a=1-.8*t; d.polygon([(x-92*a,660-150*a),(x+92*a,660-150*a),(x,660)],fill=(232,196,128))
            d.polygon([(x-104,828),(x+104,828),(x,828-40-110*t)],fill=(232,196,128))
            d.line((x,663,x,790),fill=(232,196,128),width=5)
        elif k=="road":
            d.polygon([(x-300,875),(x-14,640),(x+14,640),(x+300,875)],fill=(52,40,44))
            for i in range(6):
                f=((i/6+t*.9)%1); yy=645+230*f*f; d.line((x,yy,x,yy+6+30*f),fill=CREAM,width=int(3+10*f))
        elif k=="palm":
            h=60+170*e; d.line((x,845,x+10,845-h),fill=(122,88,54),width=22)
            for a in (-2.7,-2.1,-1.57,-1.0,-.4):
                ex=x+10+140*e*math.cos(a)+6*math.sin(t*12+a); ey=845-h+110*e*math.sin(a)+40*e
                d.line((x+10,845-h,(x+10+ex)/2,ey-40*e),fill=(76,138,78),width=16); d.line(((x+10+ex)/2,ey-40*e,ex,ey),fill=(76,138,78),width=10)
            d.ellipse((x-70,832,x+80,866),fill=(104,74,52))
        elif k=="highrise":
            for i,hh in enumerate((210,330,270,390,240)):
                h=int(hh*(.35+.65*ease(t*1.6-i*.1))); bx=x+i*100-200
                d.rectangle((bx-40,845-h,bx+40,845),fill=(70,80,106))
                for wy in range(845-h+20,830,46):
                    for wx in (-22,8): d.rectangle((bx+wx,wy,bx+wx+14,wy+22),fill=(255,214,130))
        elif k=="gold":
            for i in range(14):
                cx=x+(i%5)*44-90; cy=840-(i//5)*24; d.ellipse((cx-30,cy-12,cx+30,cy+12),fill=GOLD,outline=(160,120,30),width=3)
        elif k=="scales":
            tilt=34*e; d.line((x,780,x,500),fill=GOLD,width=14); d.rectangle((x-90,778,x+90,800),fill=GOLD)
            d.line((x-190,520+tilt,x+190,520-tilt),fill=GOLD,width=12)
            for s,word in ((1,"النافلة"),(-1,"الأم")):
                px,py=x+s*190,520-s*tilt
                d.line((px,py,px-70,py+110),fill=GOLD,width=4); d.line((px,py,px+70,py+110),fill=GOLD,width=4)
                d.chord((px-90,py+60,px+90,py+160),0,180,fill=GOLD); rtl(d,(px,py+195),word,50)
    if o.get("quote"):
        lines=wrap_ar(o["quote"],58,1360); h=len(lines)*92
        y0=250; panel(d,(220,y0,1700,y0+h+120))
        rtl(d,(1650,y0+46),o.get("label","نص الحديث"),34,AMBER,anchor="rm")
        for i,l in enumerate(lines): rtl(d,(960,y0+128+i*92),l,58)
    if o.get("points"):
        ps=o["points"]; y0=225; panel(d,(300,y0,1620,y0+110+len(ps)*92))
        rtl(d,(1570,y0+52),o.get("label","فوائد"),40,AMBER,anchor="rm")
        for i,p in enumerate(ps):
            if t*(len(ps)+.5)>=i:
                yy=y0+140+i*92; d.ellipse((1550,yy-9,1568,yy+9),fill=AMBER); rtl(d,(1525,yy),p,48,anchor="rm")
    if o.get("ref"):
        w=int(font(34,False).getlength(o["ref"],direction="rtl",language="ar"))+60
        d.rounded_rectangle((40,196,40+w,256),16,fill=BLACK,outline=AMBER,width=2); rtl(d,(40+w/2,226),o["ref"],34)
    # gentle fade between scenes
