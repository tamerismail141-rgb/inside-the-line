"""Arabic lesson slides: numbered cards that appear one by one, with an English term on each."""
from common import *
CORAL=(248,104,86); CYAN=(48,180,214)

def draw(d,t,o):
    s=o["slide"]; items=s["items"]
    d.rectangle((0,180,W,875),fill=(16,28,46))
    rtl(d,(1840,245),s["title"],60,AMBER,anchor="rm")
    two=len(items)>5; rows=(len(items)+1)//2 if two else len(items)
    h=min(130,540//rows)
    for i,(ar,en) in enumerate(items):
        if t < i*.6/len(items): break
        col,row=(i//rows,i%rows) if two else (0,i)
        x1=1840-col*900; x0=x1-(860 if two else 1760); y=310+row*h
        d.rounded_rectangle((x0,y,x1,y+h-18),18,fill=(30,48,76))
        d.rectangle((x1-14,y,x1,y+h-18),fill=CYAN if i%2 else CORAL)
        rtl(d,(x1-40,y+(h-18)//2),ar,42,anchor="rm")
        if en: text(d,(x0+28,y+(h-18)//2),en,34,MUTED,anchor="lm")
