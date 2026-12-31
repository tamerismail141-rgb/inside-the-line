"""Tiny software 3D renderer (flat-shaded low poly) for the original duel 'The Third Bell'. draw(d,t,o)."""
import math, random
from common import *

SEFA=(206,160,96); HAIR=(190,96,48); VHAL=(46,60,120); BEARD=(150,150,158); SKIN=(212,166,134)
STONE=(128,112,104); CHALK=(140,235,255); BRASS=(222,170,60); WOOD=(110,74,44)

def sub(a,b): return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def norm(a):
    l=math.sqrt(dot(a,a)) or 1; return (a[0]/l,a[1]/l,a[2]/l)

def limb(F,a,b,r,col):
    """A square prism from point a to point b."""
    w=norm(sub(b,a)); u=norm(cross(w,(0,0,1) if abs(w[2])<.9 else (1,0,0))); v=cross(w,u)
    ring=lambda p:[(p[0]+(u[0]*i+v[0]*j)*r,p[1]+(u[1]*i+v[1]*j)*r,p[2]+(u[2]*i+v[2]*j)*r) for i,j in ((1,1),(-1,1),(-1,-1),(1,-1))]
    A,B=ring(a),ring(b)
    for k in range(4): F.append(([A[k],A[(k+1)%4],B[(k+1)%4],B[k]],col))
    F.append((A,col)); F.append((B,col))

def fighter(F,x,z,face,body,head,y=0,arm=0.0,lie=0.0,guard=False):
    """face: +1 looks toward +x. arm: 0..1 strike extension. lie: 0 standing..1 flat."""
    def P(fx,h,s):   # forward, height, side -> world, tipping backwards when lying
        a=lie*math.pi/2
        return (x+face*(fx*math.cos(a)-h*math.sin(a)), y+h*math.cos(a)+fx*math.sin(a)+lie*.25, z+s*face)
    for s in (-.22,.22): limb(F,P(s*.8,0,s),P(0,.95,s*.7),.13,(40,42,54))
    limb(F,P(0,.95,0),P(.05,1.75,0),.3,body)
    limb(F,P(.05,1.85,0),P(.08,2.25,0),.2,SKIN)
    limb(F,P(0,2.18,0),P(0,2.38,0),.22,head)
    for s in (-.42,.42):
        k=arm if s>0 else 0
        elbow=P(.15+.45*k,1.3+.25*k,s); hand=P(.45+.95*k,1.35+.35*k,s*(1-.6*k))
        if guard: elbow,hand=P(.3,1.35,s*.6),P(.35,1.95,s*.2)
        limb(F,P(0,1.65,s*.85),elbow,.1,body); limb(F,elbow,hand,.09,SKIN)
        if body==SEFA: limb(F,(hand[0],hand[1]-.45,hand[2]),(hand[0]+face*.55,hand[1]+.5,hand[2]),.045,WOOD)

def mark(F,x,z,r=.55,y=.03):
    pts=[(x+r*math.cos(a),y,z+r*math.sin(a)) for a in (0,2.09,4.19)]
    F.append((pts,CHALK))

def tower(F):
    for sx in (-.8,.8): limb(F,(sx,0,6.5),(sx,5.4,6.5),.22,STONE)
    limb(F,(-1.1,5.4,6.5),(1.1,5.4,6.5),.22,STONE)

def bell(F,swing):
    top=(0,5.2,6.5); low=(math.sin(swing)*1.0,5.2-math.cos(swing)*1.0,6.5)
    limb(F,top,low,.12,BRASS); limb(F,low,(low[0]*1.25,low[1]-.45,6.5),.42,BRASS)

def draw(d,t,o):
    k=o["three"]; e=ease(t); hit=.55
    S=[-2.2,0.0]; V=[2.2,0.0]          # x,z
    sa=va=0.0; sl=vl=0.0; sy=0.0; sf,vf=1,-1; guard=False; marks=[]; rocks=[]; crack=0; swing=0
    yaw,dist,look=-.35,10.5,(0,1.3,0); flash=False; shake=0; burst=None
    if k=="intro":   yaw,dist=-1.2+1.0*e,17-6*e
    elif k=="contact":
        a=abs(math.sin(t*14)); S[0],V[0]=-1.0+.25*a,1.0-.25*a; sa,va=a,1-a; yaw=-.3+.5*t
        marks=[(-3.4,1.6),(3.0,-1.8)]
    elif k=="words": yaw,dist,look=.9-.3*e,6.0-1.2*e,(1.8,1.9,0); marks=[(-3.4,1.6),(3.0,-1.8)]
    elif k=="blink":
        S=[-1.0,0] if t<.45 else [3.7,0]; sf=1 if t<.45 else -1; vf=-1 if t<.65 else 1; V[0]=1.4
        sa=ease((t-.45)/.2); yaw=-.6+.9*t; marks=[(3.7,0),(-3.4,1.6)]
        if t>hit+.08: burst=(1.9,1.7,0,(t-.63)/.3)
    elif k=="quake":
        va=ease((t-.2)/.3); crack=ease((t-hit)*3); yaw,dist=-.2+.3*t,11+4*e; V[0]=1.6; S[0]=-2.6
        sy=max(0,math.sin((t-hit)*7))*1.4 if t>hit else 0; marks=[(-3.4,1.6)] if t<hit else []
        rocks=[(random.Random(i).uniform(-5,5),random.Random(i+50).uniform(-3,3),ease((t-hit)*2)*(1+i%4)*.6) for i in range(16)] if t>hit else []
        if hit<t<.85: shake=int(24*math.sin(t*240))
    elif k=="trap":
        marks=[(-2.8,0),(2.6,2.4),(2.6,-2.4)]; V=[1.2,0]; spots=[(-.2,0),(1.9,1.5),(1.9,-1.5)]
        i=int(t*9)%3; S=list(spots[i]); sf=1 if S[0]<V[0] else -1; vf=-sf; sa=(t*9)%1
        dist=12; yaw=t*1.4-.5; look=(1,1,0)
        if (t*9)%1>.6: burst=(1.2,1.6,0,((t*9)%1-.6)*2.2)
    elif k=="chalk":
        S=[.5,0]; V=[1.7,0]; va=ease((t-.35)/.2); sa=ease((t-.45)/.15); yaw,dist,look=.25-.2*t,6.5,(1.1,1.5,0)
        if t>.6: marks=[]; S[0]=.5-1.6*ease((t-.6)*3); burst=(.6,1.8,0,(t-.6)*2.5)
    elif k=="strike":
        V=[1.2,0]
        if t<.4: S=[-2.6,0]; sy=0
        else: S=[2.2,0]; sf=-1; sy=2.6*(1-ease((t-.4)/.2)); sa=ease((t-.4)/.2)
        vl=ease((t-hit)*3); yaw=-.5+.6*t; dist=9
        if t>hit: burst=(1.5,2.0,0,(t-hit)*2.2)
        flash=hit<t<hit+.06
    elif k=="silence": S=[.4,0]; V=[2.0,0]; vl=1; yaw,dist=-.1-.5*e,7+2*e
    elif k=="bell":  S=[.4,0]; V=[2.0,0]; vl=1; swing=math.sin(t*16)*.7; yaw,dist,look=-.25,13,(0,2.8,3); guard=t>.5
    elif k=="fall":
        S=[.4,0]; V=[2.0,0]; vl=1; sl=ease((t-.15)*1.8); yaw,dist=-.6+.5*t,8
        if t<.2: burst=(.4,1.6,0,t*4)
    elif k=="after":
        S=[-.9,0]; sl=1; V=[2.0,0]; vl=1-ease(t*1.6); yaw,dist=.5-.3*t,8+5*e
    # camera
    cy=look[1]+3.0 if dist>9 else look[1]+1.1
    cam=(look[0]+dist*math.sin(yaw),cy,look[2]-dist*math.cos(yaw))
    fw=norm(sub(look,cam)); rt=norm(cross((0,1,0),fw)); up=cross(fw,rt)
    def proj(p):
        q=sub(p,cam); z=dot(q,fw)
        if z<.3: return None
        return (960+shake+1250*dot(q,rt)/z, 520+shake//2-1250*dot(q,up)/z)
    for i in range(30): d.rectangle((0,180+i*18,W,198+i*18),fill=mix((26,18,48),(214,120,72),i/29))
    def poly(pts,col):
        q=[proj(p) for p in pts]
        if all(q): d.polygon(q,fill=col)
    for ix in range(-9,9):           # reservoir floor
        for iz in range(-7,9):
            x,z=ix*1.3,iz*1.3
            poly([(x,0,z),(x+1.3,0,z),(x+1.3,0,z+1.3),(x,0,z+1.3)], (116,86,70) if (ix+iz)%2 else (104,76,64))
    if crack:
        r=random.Random(3)
        for s in (-1,1):
            p=(0.4,.02,0)
            for i in range(8):
                n=(p[0]+r.uniform(-.5,.5),.02,p[2]+s*crack*.8)
                poly([(p[0]-.18*crack,.02,p[2]),(p[0]+.18*crack,.02,p[2]),(n[0]+.1*crack,.02,n[2]),(n[0]-.1*crack,.02,n[2])],(22,14,18)); p=n
    for m in marks: F=[]; mark(F,*m); poly(*F[0])
    F=[]; tower(F); bell(F,swing)
    fighter(F,S[0],S[1],sf,SEFA,HAIR,y=sy,arm=sa,lie=sl,guard=guard)
    fighter(F,V[0],V[1],vf,VHAL,BEARD,arm=va,lie=vl)
    if k in ("chalk","strike","silence","bell","fall","after") and (k!="chalk" or t>.6): mark(F,V[0],V[1],.3,y=.55 if vl>.5 else 1.95)
    for x,z,h in rocks: limb(F,(x,h,z),(x+.25,h+.35,z),.22,STONE)
    light=norm((-.5,.8,-.6))
    F.sort(key=lambda f:-sum(dot(sub(p,cam),fw) for p in f[0])/len(f[0]))
    for pts,col in F:
        n=norm(cross(sub(pts[1],pts[0]),sub(pts[2],pts[0])))
        shade=.55+.45*abs(dot(n,light))
        q=[proj(p) for p in pts]
        if all(q): d.polygon(q,fill=tuple(int(c*shade) for c in col),outline=(26,20,28))
    if burst and 0<burst[3]<1:
        c=proj(burst[:3])
        if c:
            f=burst[3]
            for i in range(20):
                a=i/20*6.283; r0,r1=30+f*150,90+f*260
                d.line((c[0]+r0*math.cos(a),c[1]+r0*math.sin(a),c[0]+r1*math.cos(a),c[1]+r1*math.sin(a)),fill=INK if i%2 else AMBER,width=max(2,int(12*(1-f))))
    if flash: d.rectangle((0,180,W,875),fill=INK)
