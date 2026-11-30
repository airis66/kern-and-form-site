from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts')
_c = {}
def font(name):
    if name not in _c:
        f = TTFont(os.path.join(FD, name + '.ttf')); _c[name] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
    return _c[name]

def kern_pair(name, a, b):
    return 0

def text(name, s, size, x=0, y=0, track=0, anchor='start', kern=None):
    """Return (d, width, bounds). track in em fraction. kern: dict of pair->em adjust."""
    f, gs, cmap, upm = font(name)
    sc = size / upm
    glyphs = [cmap[ord(ch)] for ch in s]
    adv = []
    for i, g in enumerate(glyphs):
        a = gs[g].width * sc + (track * size if i < len(glyphs) - 1 else 0)
        if kern and i < len(s) - 1:
            a += kern.get(s[i:i+2], 0) * size
        adv.append(a)
    w = sum(adv)
    ox = x - (w / 2 if anchor == 'middle' else w if anchor == 'end' else 0)
    pen = SVGPathPen(gs)
    bp = BoundsPen(gs)
    cx = ox
    for g, a in zip(glyphs, adv):
        t = (sc, 0, 0, -sc, cx, y)
        gs[g].draw(TransformPen(pen, t)); gs[g].draw(TransformPen(bp, t))
        cx += a
    return pen.getCommands(), w, bp.bounds

def glyph(name, ch, size, x=0, y=0, sx=1.0):
    f, gs, cmap, upm = font(name)
    sc = size / upm
    g = cmap[ord(ch)]
    pen = SVGPathPen(gs); bp = BoundsPen(gs)
    t = (sc * sx, 0, 0, -sc, x, y)
    gs[g].draw(TransformPen(pen, t)); gs[g].draw(TransformPen(bp, t))
    return pen.getCommands(), gs[g].width * sc * sx, bp.bounds
