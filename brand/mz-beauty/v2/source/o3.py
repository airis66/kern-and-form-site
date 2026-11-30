"""Option 03 · HAIRLINE — the craft becomes the typeface. Letters microbladed stroke by stroke."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from fontTools.pens.basePen import BasePen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from glyphs import font

class FlatPen(BasePen):
    def __init__(self, gs, steps=24):
        super().__init__(gs); self.contours = []; self.cur = []; self.steps = steps
    def _moveTo(self, p): self.cur = [p]
    def _lineTo(self, p): self.cur.append(p)
    def _curveToOne(self, p1, p2, p3):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; mt = 1 - t
            self.cur.append((mt**3*p0[0] + 3*mt*mt*t*p1[0] + 3*mt*t*t*p2[0] + t**3*p3[0],
                             mt**3*p0[1] + 3*mt*mt*t*p1[1] + 3*mt*t*t*p2[1] + t**3*p3[1]))
    def _qCurveToOne(self, p1, p2):
        p0 = self.cur[-1]
        for i in range(1, self.steps + 1):
            t = i / self.steps; mt = 1 - t
            self.cur.append((mt*mt*p0[0] + 2*mt*t*p1[0] + t*t*p2[0], mt*mt*p0[1] + 2*mt*t*p1[1] + t*t*p2[1]))
    def _closePath(self): self.contours.append(self.cur); self.cur = []
    _endPath = _closePath

def layout(txt, fname, cap_px, kern):
    f, gs, cmap, upm = font(fname)
    sc = cap_px / (upm * 0.75)
    pad = cap_px * 0.12
    x = pad; trans = []
    for i, c in enumerate(txt):
        g = cmap[ord(c)]
        trans.append((g, (sc, 0, 0, -sc, x, pad + cap_px)))
        x += gs[g].width * sc + (kern * sc if i < len(txt) - 1 else 0)
    W, H = int(x + pad), int(cap_px + 2 * pad)
    fp = FlatPen(gs); sp = SVGPathPen(gs)
    for g, t in trans:
        gs[g].draw(TransformPen(fp, t)); gs[g].draw(TransformPen(sp, t))
    return fp.contours, sp.getCommands(), (W, H)

def hair_letters(txt='MZ', fname='bodoni900', cap_px=1400, kern=-30, seed=11, density=1.0, tilt=0.6):
    contours, outline, (W, H) = layout(txt, fname, cap_px, kern)
    img = Image.new('L', (W, H), 0); d = ImageDraw.Draw(img)
    for c in contours: d.polygon(c, fill=255)
    m = np.array(img) > 127
    ys, xs = np.nonzero(m)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    dist = ndimage.distance_transform_edt(m)
    gy, gx = np.gradient(ndimage.gaussian_filter(dist, 2.0))
    # ridge half-width map: max of dist in neighbourhood ≈ local stroke half width
    hwmap = ndimage.maximum_filter(dist, size=int(cap_px * 0.09))
    R = random.Random(seed)
    hairs = []
    thick_idx = np.nonzero(hwmap[ys, xs] >= 11)[0]
    thin_idx = np.nonzero(hwmap[ys, xs] < 11)[0]
    def add(i, thin):
        px_, py_ = xs[i] + R.random(), ys[i] + R.random()
        ix, iy = int(px_), int(py_)
        g = np.array([gx[iy, ix], gy[iy, ix]]); gl = np.hypot(*g)
        if gl < 1e-3: return
        g /= gl
        t = np.array([-g[1], g[0]])
        if t[0] - 0.8 * t[1] < 0: t = -t           # flow up-and-right, like brow growth
        hw = hwmap[iy, ix]; dv = dist[iy, ix]
        if thin:
            a, L = R.uniform(-.03, .03), R.uniform(55, 95)
        else:
            rel = min(1, dv / max(hw, 1))
            a = tilt * (1 - rel * 0.7)
            L = R.uniform(.34, .58) * min(2 * hw, 200) + 10
        dvec = t * math.cos(a) + g * math.sin(a)
        dvec /= np.hypot(*dvec)
        sx, sy = px_ - dvec[0] * L * 0.25, py_ - dvec[1] * L * 0.25
        hairs.append((sx, sy, sx + dvec[0] * L, sy + dvec[1] * L, R.uniform(-.05, .09) * L,
                      R.uniform(.6, 1.0), thin, (px_ - x0) / (x1 - x0)))
    n_thick = int(len(thick_idx) / 120 * density)
    n_thin = int(len(thin_idx) / 22 * density)
    for _ in range(n_thick): add(thick_idx[R.randrange(len(thick_idx))], False)
    for _ in range(n_thin): add(thin_idx[R.randrange(len(thin_idx))], True)
    return hairs, (x0, y0, x1, y1), outline

def lerp_hex(a, b, t):
    a = [int(a[i:i+2], 16) for i in (1, 3, 5)]; b = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(a, b))

_uid = [0]
def hair_svg(hairs, box, outline, cx, cy, cap_h, light='#9a6b4d', dark='#24130b', wmin=2.6, wmax=4.4,
             seed=3, ombre=True, feather=7):
    _uid[0] += 1; u_ = _uid[0]
    R = random.Random(seed)
    x0, y0, x1, y1 = box
    s = cap_h / (y1 - y0)
    ox = cx - (x0 + x1) / 2 * s; oy = cy - (y0 + y1) / 2 * s
    out = [f'<mask id="hm{u_}" maskUnits="userSpaceOnUse"><path d="{outline}" transform="translate({ox:.2f} {oy:.2f}) scale({s:.5f})" '
           f'fill="#fff" stroke="#fff" stroke-width="{feather}" stroke-linejoin="round"/></mask><g mask="url(#hm{u_})">']
    for (sx, sy, ex, ey, bend, op, thin, u) in hairs:
        dx, dy = ex - sx, ey - sy; L = math.hypot(dx, dy); px, py = -dy / L, dx / L
        w = R.uniform(wmin, wmax) * (0.75 if thin else 1)
        rx, ry = sx + dx * .4 + px * bend, sy + dy * .4 + py * bend
        h = w / 2 * 1.9
        P = lambda x, y: f'{ox + x*s:.1f} {oy + y*s:.1f}'
        col = lerp_hex(light, dark, min(1, max(0, u * 0.9 + 0.05 + R.uniform(-.1, .1)))) if ombre else dark
        out.append(f'<path d="M{P(sx,sy)}Q{P(rx+px*h, ry+py*h)} {P(ex,ey)}Q{P(rx-px*h, ry-py*h)} {P(sx,sy)}Z" fill="{col}" fill-opacity="{op:.2f}"/>')
    out.append('</g>')
    return '\n'.join(out), (x1 - x0) * s
