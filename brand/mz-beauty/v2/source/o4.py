"""Option 04 · ARCH — every arch in the letters peaks at 0.618, the point of the ideal brow."""
import math
PHI = 0.618
S = 205            # stroke weight, x-height = 1000
P = 610            # stem-to-stem span of the m

def m_paths():
    xs = [S / 2, S / 2 + P, S / 2 + 2 * P]
    d = [f'M{xs[0]} 1000 V0']
    for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
        pk = a + PHI * P
        d.append(f'M{a} 790 C{a + 0.04*P} 440 {a + 0.30*P} {S/2} {pk} {S/2} '
                 f'C{a + 0.84*P} {S/2} {b} {S/2 + 70} {b} {440} V1000')
    return d, 2 * P + S

def z_poly(W=600, Sd=None):
    Sd = Sd or S * 0.95
    dy = 1000 - 2 * S
    Th = Sd
    for _ in range(20):
        dx = W - Th
        Th = Sd * math.hypot(dx, dy) / dy
    pts = [(0, 0), (W, 0), (W, S), (Th, 1000 - S), (W + 6, 1000 - S), (W + 6, 1000), (0, 1000), (0, 1000 - S),
           (W - Th, S), (0, S)]
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z', W + 6

def mz(cx, cy, xh, color, gap=150, annotate=None):
    s = xh / 1000
    md, mw = m_paths()
    zd, zw = z_poly()
    total = mw + gap + zw
    ox = cx - total * s / 2; oy = cy - xh / 2
    out = [f'<g transform="translate({ox:.2f} {oy:.2f}) scale({s:.5f})">']
    out += [f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{S}" stroke-linecap="butt"/>' for d in md]
    out.append(f'<path d="{zd}" fill="{color}" transform="translate({mw + gap} 0)"/>')
    out.append('</g>')
    if annotate:
        from glyphs import text
        for a_ in (S / 2, S / 2 + P):
            px = ox + (a_ + PHI * P) * s
            out.append(f'<line x1="{px:.1f}" y1="{oy - 30:.1f}" x2="{px:.1f}" y2="{oy - 92:.1f}" stroke="{annotate}" stroke-width="1.2" opacity=".7"/>')
            out.append(f'<circle cx="{px:.1f}" cy="{oy - 30:.1f}" r="3.2" fill="{annotate}" opacity=".8"/>')
            d_, _, _ = text('jost400', '0.618', 13, px, oy - 106, 0.2, 'middle')
            out.append(f'<path d="{d_}" fill="{annotate}" opacity=".7"/>')
    return '\n'.join(out), total * s

def arch_window(x, y, w, h, fill, extra=''):
    """The brand frame: an arch whose crown sits at 0.618 of its width."""
    k = h * 0.0
    top = w * 0.62
    d = (f'M{x} {y+h} V{y + w*0.55} C{x} {y + w*0.12} {x + w*0.26} {y} {x + PHI*w} {y} '
         f'C{x + w*0.86} {y} {x + w} {y + w*0.16} {x + w} {y + w*0.62} V{y+h} Z')
    return f'<path d="{d}" fill="{fill}" {extra}/>', d
