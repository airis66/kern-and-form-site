import sys
from glyphs import text
import o1, o2, o3, o4

def T(fontn, s, size, x, y, color, track=0.0, anchor='start', op=1):
    d, w, b = text(fontn, s, size, x, y, track, anchor)
    return f'<path d="{d}" fill="{color}" opacity="{op}"/>'

DEFS = '''<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="3"/>
<feColorMatrix values="0 0 0 0 .5  0 0 0 0 .46  0 0 0 0 .4  0 0 0 .06 0"/><feComposite in2="SourceGraphic" operator="in"/>
<feBlend in="SourceGraphic" mode="multiply"/></filter>
<filter id="cardsh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#000" flood-opacity=".26"/>
<feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".16"/></filter>
<filter id="softsh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="16" stdDeviation="26" flood-color="#000" flood-opacity=".16"/></filter>
<radialGradient id="vign" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#fff" stop-opacity=".06"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></radialGradient>'''

CW, CH = 510, 330
ADDR, IG = 'DRAUGYSTĖS G. 9A, KAUNAS', '@_MZ_BEAUTY'

def header(num, name, concept, color):
    out = T('jost500', f'MZ BEAUTY — {num}', 16, 64, 82, color, .32, op=.6)
    out += T('jost500', name.upper(), 16, 64, 108, color, .32, op=.95)
    for i, line in enumerate(concept):
        out += T('jost400', line, 17, 1536, 82 + i * 26, color, .02, 'end', op=.62)
    return out

def swatches(items, y, ct):
    out = []; x = 64
    for hexc, nm in items:
        out.append(f'<circle cx="{x+20}" cy="{y}" r="20" fill="{hexc}" stroke="{ct}" stroke-opacity=".22" stroke-width="1"/>')
        out.append(T('jost500', nm.upper(), 12.5, x + 52, y - 3, ct, .25, op=.75))
        out.append(T('jost400', hexc.upper(), 12.5, x + 52, y + 15, ct, .25, op=.5))
        x += 210
    return ''.join(out)

def card(x, y, rot, fill, inner, grain=True, w=CW, h=CH):
    g = f'<g transform="translate({x} {y}) rotate({rot})">'
    g += f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="6" fill="{fill}" filter="url(#cardsh)"/>'
    if grain: g += f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="6" fill="{fill}" filter="url(#grain)"/>'
    return g + inner + '</g>'

def avatar(cx, cy, r, fill, inner, ring='#ffffff'):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+14}" fill="{ring}" filter="url(#softsh)"/>'
            f'<clipPath id="av{cx}{cy}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/><g clip-path="url(#av{cx}{cy})">{inner}</g>')

def page(hero_bg, hero, hdr, sw, av_bg, av, app_bg, app, grain_hero=False):
    g = f'<rect width="1600" height="1600" fill="{hero_bg}" filter="url(#grain)"/>' if grain_hero else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2400 1600" width="2400" height="1600"><defs>{DEFS}</defs>
<rect width="1600" height="1600" fill="{hero_bg}"/>{g}{hero}
<rect x="1600" width="800" height="800" fill="{av_bg}"/>{av}
<rect x="1600" y="800" width="800" height="800" fill="{app_bg}"/>{app}
<line x1="1600" y1="0" x2="1600" y2="1600" stroke="#000" stroke-opacity=".08"/><line x1="1600" y1="800" x2="2400" y2="800" stroke="#000" stroke-opacity=".08"/>
{hdr}{sw}</svg>'''

# ======================= 01 ŽENKLAS =======================
def p1():
    BONE, ESP, PIG = '#eee8df', '#211813', '#7a4a32'
    m, _ = o1.monogram(800, 640, 440, ESP, PIG)
    n, _ = o1.name_wordmark(800, 1010, 40, ESP, PIG)
    hero = m + n + T('jost400', 'BROW & LASH STUDIO · KAUNAS', 17, 800, 1068, ESP, .5, 'middle', .7)
    av = avatar(2000, 400, 250, BONE, o1.monogram(2000, 418, 190, ESP, PIG)[0])
    front = o1.monogram(0, 8, 118, ESP, PIG)[0]
    back = (o1.name_wordmark(-CW/2 + 46 + 205, -CH/2 + 92, 19, BONE, '#c49a7a', track=.14)[0] +
            T('jost400', 'BROW & LASH STUDIO', 11.5, -CW/2 + 46, -CH/2 + 124, BONE, .3, op=.7) +
            T('jost400', ADDR, 11.5, -CW/2 + 46, CH/2 - 64, BONE, .26, op=.8) +
            T('jost400', IG, 11.5, -CW/2 + 46, CH/2 - 42, BONE, .26, op=.8))
    app = card(2010, 1100, -7, ESP, back, grain=False) + card(1990, 1290, 5, '#f3eee7', front)
    hdr = header('01', 'Ženklas', ['Her initials are M.Ž. In Lithuanian the mark sits above', 'the letter — like the brow above the eye. It becomes the brow.'], ESP)
    sw = swatches([(BONE, 'Bone'), (ESP, 'Espresso'), (PIG, 'Pigment')], 1520, ESP)
    return page(BONE, hero, hdr, sw, '#e3dbd0', av, '#b9a796', app, grain_hero=True)

# ======================= 02 MAPPING =======================
def p2():
    PAPER, GR, PINK = '#f2f1ed', '#1d1d1d', '#ff2e74'
    m, _ = o2.monogram(800, 600, 430, GR, PINK, rays=(GR, .13, (800, 1330)))
    wm, _ = o2.wordmark(800, 1045, 44, GR, sw_units=104, track=280)
    hero = (m + f'<rect x="380" y="975" width="840" height="160" fill="{PAPER}"/>' + wm +
            T('jost400', 'BROW & LASH STUDIO · KAUNAS', 16, 800, 1100, GR, .5, 'middle', .6))
    av = avatar(2000, 400, 250, PAPER, o2.monogram(2000, 400, 200, GR, PINK, sw_units=20, dot_r=34, rays=(GR, .12, (2000, 720)))[0])
    front = o2.monogram(0, -18, 128, GR, PINK, sw_units=24, dot_r=40)[0] + o2.wordmark(0, 118, 15, GR, sw_units=120)[0]
    back = (T('jost500', 'MIGLĖ ŽUKAUSKAITĖ', 15, -CW/2 + 46, -CH/2 + 70, PAPER, .32) +
            T('jost400', 'BROW & LASH STUDIO', 11.5, -CW/2 + 46, -CH/2 + 96, PAPER, .32, op=.65) +
            T('jost400', ADDR, 11.5, -CW/2 + 46, CH/2 - 64, PAPER, .26, op=.8) +
            T('jost400', IG, 11.5, -CW/2 + 46, CH/2 - 42, PAPER, .26, op=.8) +
            f'<circle cx="{CW/2 - 56}" cy="{-CH/2 + 64}" r="10" fill="{PINK}"/>'
            f'<line x1="{CW/2 - 56}" y1="{-CH/2 + 64}" x2="{-CW/2}" y2="{CH/2 - 100}" stroke="{PAPER}" stroke-opacity=".25" stroke-width="1"/>')
    app = card(2010, 1100, -7, GR, back, grain=False) + card(1990, 1290, 5, '#f7f6f2', front)
    hdr = header('02', 'Mapping', ['Every brow begins with a line. The monogram is drawn', 'the way she maps a face — strings, crossings, points.'], GR)
    sw = swatches([(PAPER, 'Paper'), (GR, 'Graphite'), (PINK, 'String pink')], 1520, GR)
    return page(PAPER, hero, hdr, sw, '#e4e2dc', av, '#c9c6be', app)

# ======================= 03 HAIRLINE =======================
def p3():
    NUDE, PIGD, CREAM = '#ead8c9', '#2a170e', '#f4ebe2'
    big = o3.hair_letters(density=1.15, seed=11)
    small = o3.hair_letters(density=0.55, seed=12)
    h, _ = o3.hair_svg(*big, 800, 630, 520)
    hero = (h + T('jost500', 'MZ BEAUTY', 30, 800, 1052, PIGD, .62, 'middle') +
            T('jost400', 'MIGLĖ ŽUKAUSKAITĖ · KAUNAS', 15, 800, 1096, PIGD, .5, 'middle', .65))
    av = avatar(2000, 400, 250, NUDE, o3.hair_svg(*small, 2000, 405, 168, wmin=3.6, wmax=6, feather=12)[0])
    front = o3.hair_svg(*small, 0, -14, 132, wmin=4.4, wmax=7, feather=14)[0] + T('jost500', 'MZ BEAUTY', 13, 0, 112, PIGD, .62, 'middle')
    back = (T('jost500', 'MIGLĖ ŽUKAUSKAITĖ', 15, -CW/2 + 46, -CH/2 + 70, CREAM, .32) +
            T('jost400', 'MICROBLADING · BROWS · LASHES', 11.5, -CW/2 + 46, -CH/2 + 96, CREAM, .3, op=.65) +
            T('jost400', ADDR, 11.5, -CW/2 + 46, CH/2 - 64, CREAM, .26, op=.8) +
            T('jost400', IG, 11.5, -CW/2 + 46, CH/2 - 42, CREAM, .26, op=.8))
    app = card(2010, 1100, -7, '#3a2216', back) + card(1990, 1290, 5, '#efe2d6', front)
    hdr = header('03', 'Hairline', ['The craft becomes the typeface. Every letter is microbladed,', 'stroke by stroke — ombré from soft head to defined tail.'], PIGD)
    sw = swatches([(NUDE, 'Skin'), ('#9a6b4d', 'Soft pigment'), (PIGD, 'Deep pigment')], 1520, PIGD)
    return page(NUDE, hero, hdr, sw, '#e0cbb9', av, '#c4a891', app, grain_hero=True)

# ======================= 04 ARCH =======================
def p4():
    CH_, SKIN, BLUSH = '#7a0c2c', '#f6ddd4', '#f2b8c2'
    m, _ = o4.mz(800, 690, 360, SKIN, annotate=SKIN)
    hero = m + T('jost500', 'BEAUTY', 32, 800, 1030, SKIN, .9, 'middle')
    av = avatar(2000, 400, 250, CH_, o4.mz(2000, 400, 150, SKIN)[0])
    # poster: the 0.618 arch as the brand frame
    PW, PH = 440, 600
    px, py = 2000 - PW/2, 1200 - PH/2
    win, _ = o4.arch_window(px + 52, py + 70, PW - 104, PH - 210, CH_)
    poster = (f'<g filter="url(#cardsh)"><rect x="{px}" y="{py}" width="{PW}" height="{PH}" fill="{SKIN}"/></g>' + win +
              T('jost500', 'NATŪRALŪS', 21, 2000, py + 300, SKIN, .3, 'middle') +
              T('jost500', 'ANTAKIAI IR', 21, 2000, py + 332, SKIN, .3, 'middle') +
              T('jost500', 'BLAKSTIENOS', 21, 2000, py + 364, SKIN, .3, 'middle') +
              o4.mz(2000, py + PH - 82, 34, CH_)[0] +
              T('jost400', 'KAUNAS', 10, 2000, py + PH - 38, CH_, .5, 'middle', .7))
    hdr = header('04', 'Arch', ['Every arch in the letters peaks at 0.618 —', 'the point where the ideal brow lifts. The arch becomes the frame.'], SKIN)
    sw = swatches([(CH_, 'Cherry'), (SKIN, 'Skin'), (BLUSH, 'Blush')], 1520, SKIN)
    return page(CH_, hero, hdr, sw, BLUSH, av, '#e9c9c3', poster)

if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3', '4']
    for k in which:
        open(f'page{k}.svg', 'w').write({'1': p1, '2': p2, '3': p3, '4': p4}[k]())
