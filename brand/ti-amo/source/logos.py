import math, g
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

def glyph_d(n, ch, size, x, y=0, drop=()):
    gs,cm,upm=g.F(n); sc=size/upm
    rp=RecordingPen(); gs[cm[ord(ch)]].draw(rp)
    cons=[];cur=[]
    for op,a in rp.value:
        cur.append((op,a))
        if op in('closePath','endPath'): cons.append(cur);cur=[]
    pen=SVGPathPen(None); tp=TransformPen(pen,(sc,0,0,-sc,x,y))
    for i,c in enumerate(cons):
        if i in drop: continue
        for op,a in c: getattr(tp,op)(*a)
    return pen.getCommands(), gs[cm[ord(ch)]].width*sc

def P(pts): return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+'Z'

def ribbon(f, w, N=120):
    """Shape around a centerline f(t)->(x,y) with width w(t) (all on one side if side given)."""
    top=[];bot=[]
    for i in range(N+1):
        t=i/N; x,y=f(t); e=1e-3
        xa,ya=f(max(t-e,0)); xb,yb=f(min(t+e,1)); dx,dy=xb-xa,yb-ya; L=math.hypot(dx,dy) or 1
        nx,ny=-dy/L,dx/L; a,b=w(t)
        top.append((x+nx*a,y+ny*a)); bot.append((x-nx*b,y-ny*b))
    return P(top+bot[::-1])

# ---------- A · Veidrodis ----------
def logo_A(cx, base, size, ink):
    sc=size/2000; out=[]; x=0; o_x=None
    for ch in 'ti amo':
        if ch==' ': x+=size*0.20; continue
        d,a=glyph_d('i',ch,size,x); out.append(d)
        if ch=='o': o_x=x
        x+=a+size*0.005
    W=x
    # handle: grows from the bottom of the o, leaning with the italic, ends in a small round knob
    x0,y0=o_x+415*sc, -12*sc
    L=size*0.34; ang=math.radians(10)
    f=lambda t:(x0-L*math.sin(ang)*t, y0+L*math.cos(ang)*t)
    w=lambda t:(size*(0.008-0.002*t)*min(1,t/0.04+0.35),)*2
    h=ribbon(f,w)
    x1,y1=f(1)
    return f'<g transform="translate({cx-W/2:.2f} {base:.2f})" fill="{ink}"><path d="{" ".join(out)}"/><path d="{h}"/><circle cx="{x1:.2f}" cy="{y1:.2f}" r="{size*0.026:.2f}"/></g>', W

# ---------- B · Lankas ----------
def lip_M():
    """Didone M on a 1500-unit cap (Bodoni Moda metrics, y down, baseline 1500).
    Its top edge is the cupid's bow: two peaks over the stems, curving into a short sharp notch."""
    H=1500; HAIR=10; d=[]
    Lx,Rx=37+90, 1617-90          # stems (inside serifs)
    d.append(P([(Lx,150),(Lx+HAIR,150),(Lx+HAIR,H),(Lx,H)]))                    # thin left stem
    d.append(P([(Rx-205,150),(Rx,150),(Rx,H),(Rx-205,H)]))                     # thick right stem
    d.append(P([(37,H-HAIR),(Lx+HAIR+120,H-HAIR),(Lx+HAIR+120,H),(37,H)]))      # foot serifs
    d.append(P([(Rx-205-120,H-HAIR),(1617,H-HAIR),(1617,H),(Rx-205-120,H)]))
    C=(800,600)                                                              # the notch (philtrum)
    T0=150                                                                   # stems start under the humps
    def bez(p0,p1,p2,p3,t):
        u=1-t; return (u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0], u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1])
    # left limb: from the thin stem it climbs to a soft hump (the left peak of the lip), then runs down into the notch
    fL=lambda t:bez((Lx,T0),(Lx+40,-40),(Lx+330,-60),C,t)
    # inner edge of the thick limb: drawn as its own curve so the stroke stays one clean swelling wedge
    fI=lambda t:bez((Lx+HAIR,340),(Lx+120,170),(C[0]-250,300),(C[0]-14,C[1]+34),t)
    N=160
    top=[fL(i/N) for i in range(N+1)]; inner=[fI(i/N) for i in range(N+1)]
    d.append(P(top+inner[::-1]))
    # right limb: hairline out of the notch, over the right hump, down onto the thick stem
    fR=lambda t:bez(C,(Rx-400,-60),(Rx-130,-50),(Rx-100,T0),t)
    d.append(ribbon(fR,lambda t:(0,11),160))
    return d, 1653

def logo_B(cx, base, size, ink, track=0.14):
    sc=size/2000; parts=[]; x=0
    def put(ch):
        nonlocal x
        d,a=glyph_d('r',ch,size,x); parts.append(d); x+=a+track*size
    put('T'); put('I'); x+=size*0.07; put('A')
    md,mw=lip_M()
    parts.append(f'<g transform="translate({x:.2f} {-1500*sc:.2f}) scale({sc:.5f})">'+''.join(f'<path d="{q}"/>' for q in md)+'</g>')
    x+=mw*sc+track*size; put('O'); W=x-track*size
    plain=[p for p in parts if not p.startswith('<')]; tagged=[p for p in parts if p.startswith('<')]
    return f'<g transform="translate({cx-W/2:.2f} {base:.2f})" fill="{ink}"><path d="{" ".join(plain)}"/>{"".join(tagged)}</g>', W

# ---------- C · Strėlytė ----------
def logo_C(cx, base, size, ink, track=0.012):
    sc=size/2000; parts=[]; x=0; tx=None
    for ch in 'ti amo':
        if ch==' ': x+=size*0.21; continue
        if ch=='t': d,a=glyph_d('r','t',size,x,drop=(1,)); tx=x
        else: d,a=glyph_d('r',ch,size,x)
        parts.append(d); x+=a+track*size
    W=x-track*size
    # the crossbar becomes a winged eyeliner stroke: hairline at the inner corner (right),
    # swelling along the lash line to the left of the stem, then flicking up to a needle point.
    y=-918*sc; xs=tx+560*sc; xe=tx-360*sc
    def f(t):
        lift=(max(0,(t-0.5)/0.5))**1.5*size*0.11
        return (xs+(xe-xs)*t, y-lift)
    def w(t):
        sw=size*0.040*(0.06+0.94*math.sin(math.pi/2*min(t/0.66,1))**1.3)
        if t>0.66: sw*= (1-(t-0.66)/0.34)**1.1
        return (sw*0.08, sw*0.92)
    return f'<g transform="translate({cx-W/2:.2f} {base:.2f})" fill="{ink}"><path d="{" ".join(parts)}"/><path d="{ribbon(f,w,200)}"/></g>', W
