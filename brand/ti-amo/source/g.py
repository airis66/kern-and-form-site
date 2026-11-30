from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
FD='./'
FILES={'r':'bm-r96.woff2','i':'bm-i96.woff2'}
_c={}
def F(n):
    if n not in _c:
        f=TTFont(FD+FILES[n]); _c[n]=(f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm)
    return _c[n]
def run(n,s,size,x,y,track=0,kern=None):
    """returns list of (char,d,x0,adv,bounds) and total width"""
    gs,cm,upm=F(n); sc=size/upm; out=[]; cx=x
    for i,ch in enumerate(s):
        g=cm[ord(ch)]; pen=SVGPathPen(gs); bp=BoundsPen(gs); t=(sc,0,0,-sc,cx,y)
        gs[g].draw(TransformPen(pen,t)); gs[g].draw(TransformPen(bp,t))
        a=gs[g].width*sc+track*size+((kern or {}).get(s[i:i+2],0))*size
        out.append((ch,pen.getCommands(),cx,a,bp.bounds)); cx+=a
    return out,cx-x-track*size
