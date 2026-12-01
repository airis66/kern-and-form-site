"""Ti amo marks as inner SVG (fill=currentColor), design size 1000. Wordmarks A/B/C + symbols A (mirror o), B (cupid's-bow M), C (eyeliner t)."""
import math, json, logos
S=1000
def _handle(x_o,size):
    sc=size/2000; x0,y0=x_o+415*sc,-12*sc; L=size*0.34; ang=math.radians(10)
    f=lambda t:(x0-L*math.sin(ang)*t,y0+L*math.cos(ang)*t)
    w=lambda t:(size*(0.008-0.002*t)*min(1,t/0.04+0.35),)*2
    x1,y1=f(1); return f'<path d="{logos.ribbon(f,w)}"/><circle cx="{x1:.2f}" cy="{y1:.2f}" r="{size*0.026:.2f}"/>'
def wm(k):
    fn={'A':logos.logo_A,'B':logos.logo_B,'C':logos.logo_C}[k]; g,_=fn(0,0,S,'currentColor'); return g
def mk_A():
    d,a=logos.glyph_d('i','o',S,0); return f'<g fill="currentColor"><path d="{d}"/>{_handle(0,S)}</g>'
def mk_B():
    md,mw=logos.lip_M(); return '<g fill="currentColor">'+''.join(f'<path d="{q}"/>' for q in md)+'</g>'
def mk_C():
    size=S; sc=size/2000; tx=0
    d,a=logos.glyph_d('r','t',size,0,drop=(1,))
    y=-918*sc; xs=tx+560*sc; xe=tx-360*sc
    def f(t):
        lift=(max(0,(t-0.5)/0.5))**1.5*size*0.11; return (xs+(xe-xs)*t,y-lift)
    def w(t):
        sw=size*0.040*(0.06+0.94*math.sin(math.pi/2*min(t/0.66,1))**1.3)
        if t>0.66: sw*=(1-(t-0.66)/0.34)**1.1
        return (sw*0.08,sw*0.92)
    return f'<g fill="currentColor"><path d="{d}"/><path d="{logos.ribbon(f,w,200)}"/></g>'
MARKS={'wA':wm('A'),'wB':wm('B'),'wC':wm('C'),'mA':mk_A(),'mB':mk_B(),'mC':mk_C()}
if __name__=='__main__':
    html='<!doctype html><body>'+''.join(f'<svg id="{k}" width="3000" height="3000" overflow="visible"><g>{v}</g></svg>' for k,v in MARKS.items())+'</body>'
    open('marks-measure.html','w').write(html)
