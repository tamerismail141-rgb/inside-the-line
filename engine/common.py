"""Shared brand constants and drawing helpers."""
import math
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

NAME = "Inside the Line"
BG, PANEL, INK, MUTED = (14,26,43), (27,45,70), (243,241,234), (139,160,188)
AMBER, CYAN, RED, GREEN, SILVER, BLACK = (255,176,32), (53,194,214), (235,87,87), (88,199,128), (196,204,214), (7,12,20)
W, H = 1920, 1080

FONT_DIRS = ["/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]

@lru_cache(None)
def font(size, head=True):
    for p in (FONT_DIRS if head else FONT_DIRS[1:]):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default(size)

def ease(x):
    x = max(0.0, min(1.0, x))
    return x*x*(3-2*x)

def mix(a, b, t):
    return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def text(d, xy, s, size=40, fill=INK, anchor="mm", head=True):
    d.text(xy, s, font=font(size, head), fill=fill, anchor=anchor, align="center")

def is_ar(s): return any("\u0600" <= c <= "\u06ff" for c in s)

def rtl(d, xy, s, size=44, fill=INK, anchor="mm"):
    d.text(xy, s, font=font(size, False), fill=fill, anchor=anchor, direction="rtl", language="ar")

def wrap_ar(s, size, maxw):
    f, lines, cur = font(size, False), [], ""
    for w in s.split():
        t = (cur+" "+w).strip()
        if not cur or f.getlength(t, direction="rtl", language="ar") <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def box(d, xy, fill=PANEL, outline=None, r=18, width=4):
    d.rounded_rectangle(xy, r, fill=fill, outline=outline, width=width)

def arrow(d, a, b, fill=AMBER, width=10, head=28):
    ang = math.atan2(b[1]-a[1], b[0]-a[0])
    base = (b[0]-head*math.cos(ang), b[1]-head*math.sin(ang))
    d.line([a, base], fill=fill, width=width)
    d.polygon([b] + [(base[0]+s*head*.6*math.sin(ang), base[1]-s*head*.6*math.cos(ang)) for s in (1,-1)], fill=fill)

def wrap(s, size, maxw):
    f, lines, cur = font(size), [], ""
    for w in s.split():
        t = (cur+" "+w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]
