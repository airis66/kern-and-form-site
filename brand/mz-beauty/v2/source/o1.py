"""Option 01 · ŽENKLAS — the mark above the letter is the brow above the eye."""
import math
from glyphs import text, font

def poly(pts):
    return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + 'Z'

def rect(x, y, w, h):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])

# ---------------- custom Didone M (cap = 1000, y down, baseline 1000) ----------------
HAIR = 17
def glyph_M():
    d = []
    d.append(rect(70, 0, HAIR + 1, 1000))                       # thin left stem
    # V: thick left diagonal + thin right diagonal, pointed vertex with overshoot
    C = (589.4, 757.7)
    d.append(poly([(70, 0), (247, 0), C, (836, 0), (862, 0), (530, 1014)]))
    d.append(rect(840, 0, 152, 1000))                           # thick right stem
    d.append(rect(-14, 1000 - HAIR, 186, HAIR))                 # serifs
    d.append(rect(-14, 0, 102, HAIR))
    d.append(rect(816, 0, 248, HAIR))
    return d, 1064

def glyph_Z():
    d = []
    d.append(rect(46, 0, 650, HAIR))                            # top hairline
    d.append(rect(0, 1000 - HAIR, 724, HAIR))                   # bottom hairline
    d.append(poly([(516, 0), (696, 0), (182, 1000), (2, 1000)]))  # thick diagonal
    d.append('M46 0 H74 Q54 40 49 178 H45 Q44 70 46 0Z')            # top-left beak
    d.append('M724 1000 H696 Q716 960 720 822 H724 Z')              # bottom-right beak
    return d, 724

# ---------------- the brow-caron ----------------
def brow_mark(x0, ybase, w, thick=None, h=None):
    """A single brow stroke: blunt soft head (left), arch at 0.64, tail tapering to a point (right)."""
    h = h if h is not None else w * 0.17
    thick = thick if thick is not None else w * 0.125
    A = 0.64
    def cy(t):  # centerline height (positive = up)
        if t < A:
            return h * (0.08 + 0.92 * math.sin(math.pi / 2 * t / A) ** 0.85)
        u = (t - A) / (1 - A)
        return h * (1 - 0.72 * u ** 1.35)
    t0 = max(0.02, thick * 0.55 / w)
    def th(t):
        if t < t0:
            k = (1 - (1 - t / t0) ** 2) ** 0.42      # softly squared, rounded head
        else:
            k = 1.0
        base = 1 - 0.28 * min(t / A, 1) if t < A else 0.72 * (1 - (t - A) / (1 - A)) ** 1.15
        return thick * base * k
    N = 90
    top, bot = [], []
    for i in range(N + 1):
        t = i / N
        x = x0 + w * t
        y = ybase - cy(t)
        e = 1e-3
        dx = w * 2 * e
        dy = -(cy(min(t + e, 1)) - cy(max(t - e, 0)))
        L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L      # normal (pointing down-ish)
        tt = th(t) / 2
        # head: lower edge sits slightly lower (brow heads are fuller underneath)
        top.append((x - nx * tt, y - ny * tt))
        bot.append((x + nx * tt * 1.12, y + ny * tt * 1.12))
    pts = top + bot[::-1]
    return poly(pts)

def monogram(cx, cy, cap, ink, brow_ink=None, brow=True):
    s = cap / 1000.0
    m, mw = glyph_M()
    z, zw = glyph_Z()
    gap = 70
    total = mw + gap + zw
    ox = cx - total * s / 2 + 14 * s
    oy = cy - cap / 2
    out = [f'<g transform="translate({ox:.2f} {oy:.2f}) scale({s:.5f})" fill="{ink}">']
    out += [f'<path d="{d}"/>' for d in m]
    out.append(f'<g transform="translate({mw + gap} 0)">' + ''.join(f'<path d="{d}"/>' for d in z) + '</g>')
    # hairline bridge: M's foot serif runs into the Z's baseline
    out.append(f'<path d="{rect(1050, 1000 - HAIR, gap + 40, HAIR)}"/>')
    if brow:
        bw = zw * 0.66
        out.append(f'<path fill="{brow_ink or ink}" d="{brow_mark(mw + gap + (zw - bw) / 2 + 6, -96, bw)}"/>')
    out.append('</g>')
    return '\n'.join(out), total * s

def name_wordmark(cx, base, cap, ink, brow_ink=None, track=0.17):
    """MIGLĖ ŽUKAUSKAITĖ in Bodoni, with every diacritic redrawn as the brow mark."""
    size = cap / 0.75
    s = 'MIGLE ZUKAUSKAITE'
    d, w, b = text('bodoni400', s, size, cx, base, track, 'middle')
    out = [f'<path d="{d}" fill="{ink}" stroke="{ink}" stroke-width="{cap*0.012:.2f}"/>']
    # locate glyph boxes for E(4), Z(6), E(16)
    f, gs, cmap, upm = font('bodoni400')
    sc = size / upm
    advs = []
    for i, ch in enumerate(s):
        a = gs[cmap[ord(ch)]].width * sc + (track * size if i < len(s) - 1 else 0)
        advs.append(a)
    x = cx - w / 2
    xs = []
    for a in advs:
        xs.append(x); x += a
    for i in (4, 6, 16):
        gw = gs[cmap[ord(s[i])]].width * sc
        bw = gw * (0.78 if s[i] == 'Z' else 0.86)
        bx = xs[i] + (gw - bw) / 2 + gw * 0.02
        out.append(f'<path fill="{brow_ink or ink}" d="{brow_mark(bx, base - cap - cap * 0.17, bw, thick=bw*0.16, h=bw*0.2)}"/>')
    return '\n'.join(out), w
