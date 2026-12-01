"""Ti amo · final set: each design in its own palette (A soft pink, B nude & mocha, C lilac & midnight).
Per design: logo on soft pink, pink logo on white, symbol only, two photoreal mockups (cards, wall).
Writes real/*.html; render with shot-real.js."""
import json, os
from marks import MARKS
BB = json.load(open('marks-bbox.json'))

PINK_BG  = '#F4E0DB'   # soft pink (C, lifted)
PINK_BG2 = '#EFD3CC'
CHOC     = '#3A221C'   # C ink
ROSE     = '#C97F90'   # the pink logo colour
WHITE    = '#FFFFFF'
ROSEGOLD = ['#8A4F42', '#E2B2A0', '#FFF1EA', '#B97B6A', '#F3D3C6', '#93584A', '#EBC0B0', '#A56A5B']

PALETTES = {  # bg, bg2 (scenes), ink (on bg), colour (logo on white), metal/foil stops, card2 + its edge shades, extrusion, cast shadow
 'A': dict(pat='#E6C4BC', name='Rožinė', bg='#F4E0DB', bg2='#EFD3CC', ink='#3A221C', col='#C97F90', foil=ROSEGOLD,
           card2='#F1D6CF', edge=('#e3c4bc','#d9b8af','#ceaca3','#c4a197'), ext=('#9a6150','#7a4a3e'), shadow='#5a2a22', tint='90,40,35'),
 'B': dict(pat='#DCC7B2', name='Nude ir mokka', bg='#EFE3D6', bg2='#E6D5C4', ink='#4A3328', col='#A9744F',
           foil=['#7E5A2E', '#D8B57A', '#FBEFD2', '#B08A4E', '#EED6A2', '#8C6834', '#E2C48C', '#9F7A42'],
           card2='#E3CFBB', edge=('#d5bea8','#cab29b','#bfa68e','#b39a82'), ext=('#8f6c3c','#6e522c'), shadow='#4a3020', tint='80,55,35'),
 'C': dict(pat='#D3C8E0', name='Alyva ir vidurnaktis', bg='#E7E1EE', bg2='#DCD3E6', ink='#1B2440', col='#7D6AA3',
           foil=['#6E7380', '#C9CDD5', '#FFFFFF', '#9DA2AD', '#E7E9ED', '#7A7F8B', '#D6D9DF', '#8D929D'],
           card2='#1F2945', edge=('#18213a','#141c33','#11182c','#0e1426'), ext=('#7f8592','#5d626e'), shadow='#2a2440', tint='45,35,70'),
}

DESIGNS = {
 'A': ('Veidrodis', 'wA', 'mA'),
 'B': ('Lankas',    'wB', 'mB'),
 'C': ('Strėlytė',  'wC', 'mC'),
}

_n = [0]
def uid(p):
    _n[0] += 1; return f'{p}{_n[0]}'

def svg(key, width=None, height=None, fill=None, finish=None, pad=0.06, style='', light=225):
    """Fit a mark into an <svg>. finish: None | 'foil' | 'deboss' | 'emboss' | 'metal'."""
    x, y, w, h = BB[key]
    px, py = w * pad, h * pad + (w * 0.02)
    vb = (x - px, y - py, w + 2 * px, h + 2 * py)
    if width:  k = vb[2] / width;  dims = f'width="{width}" height="{width*vb[3]/vb[2]:.1f}"'
    else:      k = vb[3] / height; dims = f'height="{height}" width="{height*vb[2]/vb[3]:.1f}"'
    defs = ''; color = fill or '#000'; flt = ''
    if finish == 'foil':
        g = uid('g'); f = uid('f')
        st = ''.join(f'<stop offset="{i/(len(ROSEGOLD)-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(ROSEGOLD))
        defs += f'<linearGradient id="{g}" gradientUnits="userSpaceOnUse" spreadMethod="reflect" x1="{vb[0]}" y1="{vb[1]}" x2="{vb[0]+vb[2]*.55}" y2="{vb[1]+vb[3]*1.1}">{st}</linearGradient>'
        d = 1.1 * k; b = 0.7 * k
        defs += f'''<filter id="{f}" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="{1.6/k:.4f}" numOctaves="2" seed="7" result="n"/>
<feColorMatrix in="n" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 -.12" result="nw"/>
<feComposite in="nw" in2="SourceAlpha" operator="in" result="grain"/>
<feComponentTransfer in="SourceAlpha" result="inv"><feFuncA type="table" tableValues="1 0"/></feComponentTransfer>
<feOffset in="inv" dx="{d}" dy="{d}"/><feGaussianBlur stdDeviation="{b}" result="ib"/>
<feFlood flood-color="#4a2018" flood-opacity=".55"/><feComposite in2="ib" operator="in"/><feComposite in2="SourceAlpha" operator="in" result="sh"/>
<feOffset in="inv" dx="{-d}" dy="{-d}"/><feGaussianBlur stdDeviation="{b}" result="ib2"/>
<feFlood flood-color="#fff" flood-opacity=".7"/><feComposite in2="ib2" operator="in"/><feComposite in2="SourceAlpha" operator="in" result="hl"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="grain"/><feMergeNode in="sh"/><feMergeNode in="hl"/></feMerge></filter>'''
        color = f'url(#{g})'; flt = f' filter="url(#{f})"'
    elif finish in ('deboss', 'emboss'):
        f = uid('f'); d = 1.6 * k; b = 1.3 * k
        top, bot = (('#3b1e18', '.42'), ('#ffffff', '.85')) if finish == 'deboss' else (('#ffffff', '.9'), ('#3b1e18', '.38'))
        drop = '' if finish == 'deboss' else f'<feOffset in="SourceAlpha" dx="{d*1.2}" dy="{d*1.6}"/><feGaussianBlur stdDeviation="{b*1.6}"/><feColorMatrix values="0 0 0 0 .23 0 0 0 0 .12 0 0 0 0 .1 0 0 0 .28 0" result="drop"/>'
        dropn = '' if finish == 'deboss' else '<feMergeNode in="drop"/>'
        rim = (f'<feOffset in="SourceAlpha" dx="{-d*.6}" dy="{-d*.6}"/><feGaussianBlur stdDeviation="{b*.6}"/><feComposite in2="SourceAlpha" operator="out"/>'
               f'<feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 0" result="rim"/>') if finish == 'deboss' else ''
        rimn = '<feMergeNode in="rim"/>' if finish == 'deboss' else ''
        defs += f'''<filter id="{f}" x="-5%" y="-5%" width="110%" height="115%" color-interpolation-filters="sRGB">{drop}{rim}
<feComponentTransfer in="SourceAlpha" result="inv"><feFuncA type="table" tableValues="1 0"/></feComponentTransfer>
<feOffset in="inv" dx="{d}" dy="{d}"/><feGaussianBlur stdDeviation="{b}" result="i1"/>
<feFlood flood-color="{top[0]}" flood-opacity="{top[1]}"/><feComposite in2="i1" operator="in"/><feComposite in2="SourceAlpha" operator="in" result="a"/>
<feOffset in="inv" dx="{-d}" dy="{-d}"/><feGaussianBlur stdDeviation="{b}" result="i2"/>
<feFlood flood-color="{bot[0]}" flood-opacity="{bot[1]}"/><feComposite in2="i2" operator="in"/><feComposite in2="SourceAlpha" operator="in" result="c"/>
<feMerge>{dropn}{rimn}<feMergeNode in="SourceGraphic"/><feMergeNode in="a"/><feMergeNode in="c"/></feMerge></filter>'''
        flt = f' filter="url(#{f})"'
    elif finish == 'metal':
        g = uid('g'); f = uid('f')
        st = ''.join(f'<stop offset="{i/(len(ROSEGOLD)-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(ROSEGOLD))
        defs += f'<linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="{vb[0]}" y1="{vb[1]-vb[3]*.4}" x2="{vb[0]+vb[2]*.7}" y2="{vb[1]+vb[3]*1.4}">{st}</linearGradient>'
        e = 1.0 * k
        # brushed grain + bevel highlight
        defs += f'''<filter id="{f}" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="{0.02/k:.5f} {1.4/k:.4f}" numOctaves="2" seed="3" result="n"/>
<feColorMatrix in="n" values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .55 -.18" result="nw"/>
<feComposite in="nw" in2="SourceAlpha" operator="in" result="brush"/>
<feComponentTransfer in="SourceAlpha" result="inv"><feFuncA type="table" tableValues="1 0"/></feComponentTransfer>
<feOffset in="inv" dx="{e}" dy="{e}"/><feGaussianBlur stdDeviation="{e*.6}" result="i1"/>
<feFlood flood-color="#fff6ee" flood-opacity=".95"/><feComposite in2="i1" operator="in"/><feComposite in2="SourceAlpha" operator="in" result="hl"/>
<feOffset in="inv" dx="{-e}" dy="{-e}"/><feGaussianBlur stdDeviation="{e*.6}" result="i2"/>
<feFlood flood-color="#5e2f24" flood-opacity=".6"/><feComposite in2="i2" operator="in"/><feComposite in2="SourceAlpha" operator="in" result="sd"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="brush"/><feMergeNode in="hl"/><feMergeNode in="sd"/></feMerge></filter>'''
        color = f'url(#{g})'; flt = f' filter="url(#{f})"'
    return (f'<svg {dims} viewBox="{vb[0]:.1f} {vb[1]:.1f} {vb[2]:.1f} {vb[3]:.1f}" style="overflow:visible;{style}">'
            f'<defs>{defs}</defs><g{flt}>{MARKS[key].replace("currentColor", color)}</g></svg>')

# ----------------------------------------------------------- textures (data URIs)
def tex(filter_body, size=400, opacity=1):
    s = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}'><filter id='t' x='0' y='0' width='100%' height='100%'>{filter_body}</filter>"
         f"<rect width='{size}' height='{size}' filter='url(%23t)' opacity='{opacity}'/></svg>")
    return 'data:image/svg+xml;utf8,' + s.replace('#', '%23').replace('%2523', '%23')

PAPER = tex("<feTurbulence type='fractalNoise' baseFrequency='.75' numOctaves='4' seed='5'/>"
            "<feDiffuseLighting lighting-color='#fff' surfaceScale='1.4' diffuseConstant='1.05'><feDistantLight azimuth='225' elevation='58'/></feDiffuseLighting>", 300)
FIBRE = tex("<feTurbulence type='fractalNoise' baseFrequency='.012 .35' numOctaves='3' seed='12'/>"
            "<feColorMatrix values='0 0 0 0 .5 0 0 0 0 .4 0 0 0 0 .4 0 0 0 .5 -.2'/>", 500)
LINEN = tex("<feTurbulence type='fractalNoise' baseFrequency='.9 .03' numOctaves='2' seed='2' result='a'/>"
            "<feTurbulence type='fractalNoise' baseFrequency='.03 .9' numOctaves='2' seed='8' result='b'/>"
            "<feBlend in='a' in2='b' mode='multiply' result='c'/>"
            "<feDiffuseLighting in='c' lighting-color='#fff' surfaceScale='2.2' diffuseConstant='1.1'><feDistantLight azimuth='225' elevation='55'/></feDiffuseLighting>", 400)
PLASTER = tex("<feTurbulence type='fractalNoise' baseFrequency='.008' numOctaves='5' seed='21'/>"
              "<feDiffuseLighting lighting-color='#fff' surfaceScale='6' diffuseConstant='1.05'><feDistantLight azimuth='250' elevation='62'/></feDiffuseLighting>", 900)
GRAIN = tex("<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' seed='4'/>"
            "<feColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .1 0'/>", 300)

BASE_CSS = f'''*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1800px;height:1200px;position:relative;overflow:hidden}}
.paper::after{{content:"";position:absolute;inset:0;background:url("{PAPER}");mix-blend-mode:multiply;opacity:.13;pointer-events:none}}
.grain::before{{content:"";position:absolute;inset:0;z-index:50;background:url("{GRAIN}");mix-blend-mode:overlay;pointer-events:none}}
.center{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
'''

def page(name, body, bg, css='', cls='grain'):
    os.makedirs('real', exist_ok=True)
    open(f'real/{name}.html', 'w').write(
        f'<!doctype html><meta charset=utf-8><style>{BASE_CSS}body{{background:{bg}}}{css}</style><body class="{cls}">{body}</body>')

WINDOW = '''<div style="position:absolute;inset:-200px;z-index:40;pointer-events:none;mix-blend-mode:multiply;opacity:.5;filter:blur(38px);
background:repeating-linear-gradient(112deg,transparent 0 260px,rgba(120,70,60,.22) 260px 300px),linear-gradient(112deg,transparent 0 58%,rgba(120,70,60,.28) 58% 100%)"></div>'''
LIGHT = '''<div style="position:absolute;inset:0;z-index:41;pointer-events:none;background:radial-gradient(ellipse 70% 60% at 28% 18%,rgba(255,250,245,.55),transparent 65%),radial-gradient(ellipse 80% 70% at 90% 100%,rgba(90,45,40,.22),transparent 60%)"></div>'''

# ================================================================== per design
for D, (name, wk, mk) in DESIGNS.items():
    p = f'{D}'
    P = PALETTES[D]; globals()['ROSEGOLD'] = P['foil']
    PINK_BG, PINK_BG2, CHOC, ROSE, CARD2 = P['bg'], P['bg2'], P['ink'], P['col'], P['card2']
    E = P['edge']; T = P['tint']
    wide = {'A': 1150, 'B': 1250, 'C': 1150}[D]
    mh = {'A': 620, 'B': 560, 'C': 520}[D]

    # 1 · logo on soft pink
    page(f'{p}-1-logo-fone', f'<div class="center">{svg(wk, width=wide, fill=CHOC)}</div>', PINK_BG, cls='grain paper')
    # 2 · pink logo on white
    page(f'{p}-2-logo-baltame', f'<div class="center">{svg(wk, width=wide, fill=ROSE)}</div>', WHITE, cls='')
    # 3 · symbol only: white + soft pink halves
    page(f'{p}-3-simbolis', f'''
<div style="position:absolute;left:0;top:0;width:900px;height:1200px;background:{WHITE};display:flex;align-items:center;justify-content:center">{svg(mk, height=mh, fill=ROSE)}</div>
<div class="paper" style="position:absolute;left:900px;top:0;width:900px;height:1200px;background:{PINK_BG};display:flex;align-items:center;justify-content:center">{svg(mk, height=mh, fill=CHOC)}</div>''', WHITE, cls='')

    # 3b · logo on a tone-on-tone symbol pattern
    x, y, w, h = BB[mk]; sym_h = {'A': 74, 'B': 58, 'C': 62}[D]; sc = sym_h / h; T = 168
    sym = f'<g transform="translate({{tx}} {{ty}}) scale({sc:.5f}) translate({-x - w/2:.1f} {-y - h/2:.1f})">{MARKS[mk].replace("currentColor", P["pat"])}</g>'
    tile = sym.format(tx=T*0.25, ty=T*0.25) + sym.format(tx=T*0.75, ty=T*0.75)
    pat = (f'<svg width="1800" height="1200" style="position:absolute;inset:0"><defs><pattern id="pt" width="{T}" height="{T}" patternUnits="userSpaceOnUse" x="{900 % T}" y="{600 % T}">{tile}</pattern></defs>'
           f'<rect width="1800" height="1200" fill="url(#pt)"/></svg>')
    page(f'{p}-6-rastas', f'''<div style="position:absolute;inset:0;background:{PINK_BG}"></div>{pat}
<div class="paper" style="position:absolute;left:330px;top:300px;width:1140px;height:600px;background:{PINK_BG};box-shadow:0 0 0 1px {P['pat']}"><div class="center">{svg(wk, width=int(wide*0.72), fill=CHOC)}</div></div>''', PINK_BG, cls='grain paper')

    # 4 · business cards, flat-lay in perspective on pink linen
    cw, ch = 680, 440
    card_front = f'<div class="card white" style="left:0;top:0;transform:translateZ(1.5px)"><div class="center">{svg(wk, width=int(cw*0.62), finish="foil")}</div></div>'
    dark = D == 'C'
    back_mark = svg(mk, height=int(ch*0.46), finish="foil") if dark else svg(mk, height=int(ch*0.46), fill=CARD2, finish="deboss")
    card_back  = f'<div class="card pink{" dark" if dark else ""}" style="left:300px;top:330px;transform:translateZ(3px) rotate(9deg)"><div class="center">{back_mark}</div></div>'
    card_stack = ''.join(f'<div class="card white" style="left:{-40+i*1}px;top:{-380-i*2}px;transform:rotate(-7deg)"></div>' for i in range(5))
    page(f'{p}-4-vizitines', f'''
<div style="position:absolute;inset:0;background:{PINK_BG2}"></div>
<div style="position:absolute;inset:0;background:url('{LINEN}');mix-blend-mode:multiply;opacity:.35"></div>
<div class="plane">{card_stack}<div class="card white" style="left:-40px;top:-385px;transform:rotate(-7deg)"><div class="center" style="opacity:.98">{svg(mk, height=int(ch*0.4), finish="foil")}</div></div>{card_front}{card_back}</div>
{WINDOW}{LIGHT}''', PINK_BG2, css=f'''
.plane{{position:absolute;left:590px;top:400px;width:{cw}px;height:{ch}px;transform:perspective(2400px) rotateX(46deg) rotateZ(-18deg);transform-style:preserve-3d}}
.card{{position:absolute;width:{cw}px;height:{ch}px;border-radius:5px;overflow:hidden;
box-shadow:0 1px 0 #e8dfdb,0 2px 0 #ded3ce,0 3px 0 #d3c6c0,0 4px 1px #c9bab3,0 6px 6px rgba({T},.22),0 28px 40px -8px rgba({T},.32),0 60px 90px -20px rgba({T},.25)}}
.card.white{{background:#FDFBF9}}.card.pink{{background:{CARD2};box-shadow:0 1px 0 {E[0]},0 2px 0 {E[1]},0 3px 0 {E[2]},0 4px 1px {E[3]},0 6px 6px rgba({T},.22),0 28px 40px -8px rgba({T},.32),0 60px 90px -20px rgba({T},.25)}}
.card::before{{content:"";position:absolute;inset:0;background:url("{PAPER}");mix-blend-mode:multiply;opacity:.22;z-index:2;pointer-events:none}}
.card::after{{content:"";position:absolute;inset:0;background:linear-gradient(125deg,rgba(255,255,255,.45),transparent 45%,rgba(80,40,30,.06));z-index:3;pointer-events:none}}
.card .center{{z-index:1}}
.card.dark::after{{background:linear-gradient(125deg,rgba(255,255,255,.10),transparent 40%,rgba(0,0,0,.15))}}.card.dark::before{{opacity:.5;mix-blend-mode:soft-light}}''')

    # 5 · stand-off rose-gold letters on pink lime-wash plaster
    sw = {'A': 980, 'B': 1080, 'C': 1000}[D]
    ext = ''.join(f'<div class="center" style="transform:translate({i*0.55:.2f}px,{i*0.75:.2f}px);z-index:{20-i}">{svg(wk, width=sw, fill=P['ext'][1] if i>2 else P['ext'][0])}</div>' for i in range(7, 0, -1))
    page(f'{p}-5-siena', f'''
<div style="position:absolute;inset:0;background:{PINK_BG2}"></div>
<div style="position:absolute;inset:0;background:url('{PLASTER}');background-size:1200px;mix-blend-mode:multiply;opacity:.55"></div>
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 55% 75% at 50% -5%,rgba(255,246,240,.8),transparent 70%),radial-gradient(ellipse 120% 80% at 50% 120%,rgba({T},.35),transparent 60%)"></div>
<div class="center" style="transform:translate(26px,44px);filter:blur(14px);opacity:.34">{svg(wk, width=sw, fill=P['shadow'])}</div>
<div class="center" style="transform:translate(8px,14px);filter:blur(3px);opacity:.30">{svg(wk, width=sw, fill=P['shadow'])}</div>
{ext}
<div class="center" style="z-index:30">{svg(wk, width=sw, finish="metal")}</div>''', PINK_BG2)

print('ok')
