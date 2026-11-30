"""Option 02 · MAPPING — every brow begins with a line."""
# cap = 1000 units, y down. Letters are skeletons drawn with one stroke weight.
W_M, VY, W_Z = 760, 640, 600

def pl(pts):
    return 'M' + ' L'.join(f'{x} {y}' for x, y in pts)

LET = {
    'M': ([pl([(0, 1000), (0, 0), (W_M/2, VY), (W_M, 0), (W_M, 1000)])], W_M),
    'Z': ([pl([(0, 0), (W_Z, 0), (0, 1000), (W_Z, 1000)])], W_Z),
    'B': (['M0 1000 V0 H340 A235 235 0 0 1 340 470 H0', 'M0 470 H380 A265 265 0 0 1 380 1000 H0'], 645),
    'E': ([pl([(560, 0), (0, 0), (0, 1000), (560, 1000)]), pl([(0, 485), (500, 485)])], 560),
    'A': ([pl([(0, 1000), (390, 0), (780, 1000)]), pl([(390*0.36, 640), (780 - 390*0.36, 640)])], 780),
    'U': (['M0 0 V680 A320 320 0 0 0 640 680 V0'], 640),
    'T': ([pl([(0, 0), (640, 0)]), pl([(320, 0), (320, 1000)])], 640),
    'Y': ([pl([(0, 0), (350, 540), (700, 0)]), pl([(350, 540), (350, 1000)])], 700),
    ' ': ([], 380),
}

def wordmark(cx, base, cap, color, sw_units=44, track=300):
    s = cap / 1000
    word = 'MZ BEAUTY'
    widths = [LET[c][1] for c in word]
    total = sum(widths) + track * (len(word) - 1)
    x = cx - total * s / 2
    out = []
    for c, wd in zip(word, widths):
        for d in LET[c][0]:
            out.append(f'<path d="{d}" transform="translate({x:.2f} {base - cap:.2f}) scale({s:.5f})" fill="none" '
                       f'stroke="{color}" stroke-width="{sw_units}" stroke-linejoin="miter" stroke-miterlimit="10" stroke-linecap="butt" vector-effect="none"/>')
        x += (wd + track) * s
    return '\n'.join(out), total * s

import math
def monogram(cx, cy, cap, line, dot, sw_units=13, dot_r=26, overshoot=70, rays=None, page=None):
    """MZ drawn like mapping strings: straight segments that cross at the points and run past them."""
    s = cap / 1000
    total = W_M + W_Z
    ox = cx - total * s / 2; oy = cy - cap / 2
    P = lambda x, y: (ox + x * s, oy + y * s)
    V = [(0, 1000), (0, 0), (W_M / 2, VY), (W_M, 0), (W_M, 1000), (total, 0), (total, 1000)]
    segs = [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 4), (4, 6)]
    out = []
    if rays:
        rc, rop, F = rays                          # fan of mapping lines from one origin point
        fx, fy = F
        for p in V:
            x, y = P(*p)
            dx, dy = x - fx, y - fy; L = math.hypot(dx, dy)
            k = (fy + 40) / max(1e-6, -dy) if dy < 0 else 0
            ex, ey = fx + dx / L * 2600, fy + dy / L * 2600
            out.append(f'<line x1="{fx:.1f}" y1="{fy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{rc}" stroke-opacity="{rop}" stroke-width="1"/>')
        out.append(f'<circle cx="{fx}" cy="{fy}" r="{dot_r*s*0.6:.2f}" fill="none" stroke="{rc}" stroke-opacity="{rop*2.2}" stroke-width="1.2"/>')
    for a, b in segs:
        (x0, y0), (x1, y1) = V[a], V[b]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        e = overshoot
        A = P(x0 - ux * e, y0 - uy * e); B = P(x1 + ux * e, y1 + uy * e)
        out.append(f'<line x1="{A[0]:.2f}" y1="{A[1]:.2f}" x2="{B[0]:.2f}" y2="{B[1]:.2f}" stroke="{line}" stroke-width="{sw_units*s:.2f}" stroke-linecap="butt"/>')
    for p in V:
        x, y = P(*p)
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{dot_r*s:.2f}" fill="{dot}"/>')
    return '\n'.join(out), total * s
