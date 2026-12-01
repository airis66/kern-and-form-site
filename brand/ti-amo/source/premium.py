"""Ti amo · premium identity: Veidrodis (mirror o) in six new colourways, final system and applications.
Writes HTML boards to premium/ ; render with shot-premium.js."""
import math, os, logos

S = 1000  # logo design size (units)

def _handle(x_o, size):
    sc = size / 2000
    x0, y0 = x_o + 415 * sc, -12 * sc
    L = size * 0.34; ang = math.radians(10)
    f = lambda t: (x0 - L * math.sin(ang) * t, y0 + L * math.cos(ang) * t)
    w = lambda t: (size * (0.008 - 0.002 * t) * min(1, t / 0.04 + 0.35),) * 2
    x1, y1 = f(1)
    return f'<path d="{logos.ribbon(f, w)}"/><circle cx="{x1:.2f}" cy="{y1:.2f}" r="{size*0.026:.2f}"/>'

def wordmark_paths():
    out = []; x = 0; o_x = 0
    for ch in 'ti amo':
        if ch == ' ': x += S * 0.20; continue
        d, a = logos.glyph_d('i', ch, S, x); out.append(f'<path d="{d}"/>')
        if ch == 'o': o_x = x
        x += a + S * 0.005
    return ''.join(out) + _handle(o_x, S), x

def mono_paths():
    d, a = logos.glyph_d('i', 'o', S, 0)
    return f'<path d="{d}"/>' + _handle(0, S), a

WM, WM_W = wordmark_paths()
MO, MO_W = mono_paths()
WM_VB = f'-30 -790 {WM_W+60:.0f} 1170'      # dot top ~ -756, knob bottom ~ +356
MO_VB = f'-10 -500 {MO_W+20:.0f} 880'

_uid = [0]
def foil_grad(stops, angle=28):
    _uid[0] += 1; gid = f'f{_uid[0]}'; n = len(stops)
    st = ''.join(f'<stop offset="{i/(n-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(stops))
    return gid, f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0" gradientTransform="rotate({angle} .5 .5)">{st}</linearGradient>'

def mark(kind, ink, width=None, height=None, foil=None, cls='', style='', shadow=True):
    """kind 'wm' (wordmark) or 'mo' (monogram). ink = colour, or foil = list of stops."""
    paths, vb = (WM, WM_VB) if kind == 'wm' else (MO, MO_VB)
    defs = ''; fill = ink
    if foil:
        gid, g = foil_grad(foil); defs = g; fill = f'url(#{gid})'
    size = (f'width="{width}"' if width else '') + (f' height="{height}"' if height else '')
    flt = ''
    if foil and shadow:
        _uid[0] += 1; fid = f's{_uid[0]}'
        defs += (f'<filter id="{fid}" x="-5%" y="-5%" width="110%" height="115%">'
                 f'<feDropShadow dx="0" dy="3" stdDeviation="2.4" flood-color="#000" flood-opacity=".32"/></filter>')
        flt = f' filter="url(#{fid})"'
    return (f'<svg class="{cls}" style="{style}" {size} viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{defs}</defs><g fill="{fill}"{flt}>{paths}</g></svg>')

# ---------------------------------------------------------------- palettes
FOIL = {
    'champagne': ['#B89466', '#E9D2A8', '#FBF1DC', '#CDAE7D', '#F2E0BC', '#B8946A', '#E6CDA0'],
    'gold':      ['#9C7A43', '#DABD84', '#F6E6BE', '#BC9A5E', '#EBD39C', '#A6844C', '#D9BB82'],
    'rosegold':  ['#A9705F', '#DDAE9C', '#F8E1D7', '#C48D7C', '#EECBBE', '#AE7666', '#DBA898'],
    'pearl':     ['#AEB2B8', '#DCDDE0', '#FAF8F4', '#C4C6CA', '#EFEDE9', '#B5B8BD', '#DADBDE'],
    'chrome':    ['#1A1A1A', '#4A4A4A', '#8A8A8A', '#2A2A2A', '#5E5E5E', '#1E1E1E', '#444'],
}
# key, LT name, EN name, mood, bg, ink(text), logo (colour or foil key), finish, swatches
PAL = [
 ('slyva',   'Slyva ir šampanas',     'Plum & Champagne',   'Romantiška, gili, vakaro šviesa. Nė vieno konkurento šioje spalvoje.',
  '#2C1B27', '#EEDCCF', 'champagne', 'foil',  [('#2C1B27','Slyva'),('#E4CBA4','Šampanas'),('#EBD8D1','Pudra'),('#8E6A7C','Vyšnių žiedas')]),
 ('alyvuoge','Alyvuogė ir auksas',     'Olive & Gold',       'Ramybė, natūrali kosmetika, spa. Brandi ir tyli prabanga.',
  '#2D3024', '#EAE2CF', 'gold',      'foil',  [('#2D3024','Alyvuogė'),('#D6B97F','Auksas'),('#EAE2CF','Avižos'),('#8D8F72','Šalavijas')]),
 ('baletas', 'Baleto rožė ir šokoladas','Ballet & Chocolate', 'Švelni, moteriška, Instagram tinkama. Šilta be saldumo.',
  '#F0DAD3', '#3A221C', '#3A221C',   'press', [('#F0DAD3','Baleto rožė'),('#3A221C','Šokoladas'),('#C69383','Molis'),('#FBF4F0','Šilkas')]),
 ('sviestas','Sviestas ir kakava',     'Butter & Cocoa',     'Saulėta, linksma, 2026 m. madų spalva. Drąsus, šviesus pasirinkimas.',
  '#F1E5C3', '#4A2D22', '#4A2D22',   'press', [('#F1E5C3','Sviestas'),('#4A2D22','Kakava'),('#C79F62','Medus'),('#FAF6EA','Pienas')]),
 ('salavijas','Šalavijas ir perlas',   'Sage & Pearl',       'Gaivi, švari, klinikinė estetika. Tinka odos priežiūrai.',
  '#CBD1C0', '#24301F', '#24301F',   'press', [('#CBD1C0','Šalavijas'),('#24301F','Eglė'),('#F4F2EC','Perlas'),('#9AA58C','Samana')]),
 ('tusas',   'Tušas ir šilkas',        'Ink & Silk',         'Monochromas kaip mados namai. Belaikis, niekada nepasensta.',
  '#F4EFE7', '#111111', '#111111',   'press', [('#F4EFE7','Šilkas'),('#111111','Tušas'),('#CFC6B8','Linas'),('#8B8378','Akmuo')]),
]
P = {p[0]: p for p in PAL}
FINAL = 'slyva'

def logo_for(key, kind='wm', **kw):
    k, lt, en, mood, bg, txt, logo, fin, sw = P[key]
    if fin == 'foil': return mark(kind, None, foil=FOIL[logo], **kw)
    return mark(kind, logo, **kw)

# ---------------------------------------------------------------- page shell
NOISE = ("data:image/svg+xml;utf8,"
         "<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='4' seed='3'/>"
         "<feColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .11 0'/></filter>"
         "<rect width='300' height='300' filter='url(%23n)'/></svg>")

CSS = '''
@font-face{font-family:KD;font-style:normal;src:url(../bm-r96.woff2)}@font-face{font-family:KD;font-style:italic;src:url(../bm-i96.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1800px;height:1200px;position:relative;overflow:hidden;font-family:'Inter Tight';font-weight:300;-webkit-font-smoothing:antialiased}
.grain::after{content:"";position:absolute;inset:0;background:url("%NOISE%");pointer-events:none;mix-blend-mode:overlay;opacity:.9}
.lab{font-family:'Geist Mono';font-size:13px;letter-spacing:.18em;text-transform:uppercase}
.kf{font-family:KD;font-size:28px;letter-spacing:-.01em}.kf i{font-style:normal;color:#E2492B}
.hd{position:absolute;left:72px;right:72px;top:56px;display:flex;justify-content:space-between;align-items:baseline;z-index:5}
.ft{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;z-index:5}
.ttl{font-family:KD;font-weight:400;font-size:46px;letter-spacing:-.015em;line-height:1}
.ttl em{font-style:italic;opacity:.6;font-size:.6em;margin-left:14px;letter-spacing:0}
.desc{font-family:'Inter Tight';font-weight:400;letter-spacing:.5em;text-transform:uppercase;padding-left:.5em}
'''.replace('%NOISE%', NOISE)

def page(name, body, bg='#F4EFE7', color='#2A1F1B', extra_css='', no=None, title='', sub='', grain=True):
    no_s = f'{no:02d}' if no else ''
    html = f'''<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@200;300;400;500&family=Geist+Mono&display=block" rel="stylesheet">
<style>{CSS}body{{background:{bg};color:{color}}}{extra_css}</style>
<body class="{'grain' if grain else ''}">
<div class="hd"><div class="kf">Kern <i>&amp;</i> Form</div><div class="lab" style="opacity:.6">Ti amo · Prekės ženklo sistema · {no_s} / 08</div></div>
{body}
<div class="ft"><div><div class="lab" style="opacity:.55;margin-bottom:14px">{sub}</div><div class="ttl">{title}</div></div><div class="lab" style="opacity:.55">kernandform.lt</div></div>
</body>'''
    os.makedirs('premium', exist_ok=True)
    open(f'premium/{name}.html', 'w').write(html)

def chips(sw, txt, size=30):
    return ''.join(f'<div style="display:flex;align-items:center;gap:12px"><i style="width:{size}px;height:{size}px;border-radius:50%;background:{c};box-shadow:0 0 0 1px {txt}30 inset,0 3px 10px rgba(0,0,0,.15)"></i>'
                   f'<span class="lab" style="font-size:11px;display:grid;gap:3px;letter-spacing:.14em"><b style="font-weight:400">{n}</b><span style="opacity:.6">{c}</span></span></div>' for c, n in sw)

def descriptor_color(key):
    k, lt, en, mood, bg, txt, logo, fin, sw = P[key]
    return FOIL[logo][1] if fin == 'foil' else logo

# ================================================================= 01 colour options
tiles = ''
for i, (k, lt, en, mood, bg, txt, logo, fin, sw) in enumerate(PAL):
    rec = '<span class="lab" style="position:absolute;right:26px;top:24px;font-size:10.5px;padding:7px 11px;border:1px solid currentColor;border-radius:99px;opacity:.85">Rekomenduojama</span>' if k == FINAL else ''
    dots = ''.join(f'<i style="width:16px;height:16px;border-radius:50%;background:{c};box-shadow:0 0 0 1px {txt}40 inset"></i>' for c, _ in sw)
    tiles += f'''<div class="tile" style="background:{bg};color:{txt}">{rec}
      <div class="lab" style="position:absolute;left:26px;top:26px;font-size:11px;opacity:.6">{chr(65+i)}</div>
      <div class="lg">{logo_for(k, width=330)}</div>
      <div class="desc" style="position:absolute;left:0;right:0;top:218px;text-align:center;font-size:9.5px;color:{descriptor_color(k)}">Grožio namai</div>
      <div class="meta"><div><div style="font-family:KD;font-size:22px;letter-spacing:-.01em">{lt}</div>
      <div style="font-size:12.5px;opacity:.7;margin-top:6px;max-width:300px;line-height:1.45">{mood}</div></div><div style="display:flex;gap:6px">{dots}</div></div></div>'''
page('01-spalvu-variantai', f'<div class="grid">{tiles}</div>', bg='#EEE9E2', no=1,
     title='Šešios spalvų kryptys<em>Veidrodis</em>', sub='Forma patvirtinta · keičiame tik spalvas',
     extra_css='''.grid{position:absolute;left:72px;right:72px;top:118px;height:840px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;gap:18px}
.tile{position:relative;border-radius:4px;overflow:hidden;box-shadow:0 1px 0 rgba(255,255,255,.4) inset,0 18px 40px -22px rgba(40,25,20,.45)}
.tile::after{content:"";position:absolute;inset:0;background:url("%s");mix-blend-mode:overlay;opacity:.8}
.lg{position:absolute;left:0;right:0;top:66px;display:flex;justify-content:center}
.meta{position:absolute;left:26px;right:26px;bottom:24px;display:flex;justify-content:space-between;align-items:flex-end}'''.replace('%s',NOISE))

# ================================================================= 02 hero (final)
k, lt, en, mood, bg, txt, logo, fin, sw = P[FINAL]
page('02-galutinis', f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 55% at 50% 46%,#ffffff12,transparent 70%),radial-gradient(ellipse at 50% 120%,#00000060,transparent 60%)"></div>
<div style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center">{logo_for(FINAL, width=1080)}</div>
<div class="desc" style="position:absolute;left:0;right:0;top:820px;text-align:center;font-size:19px;color:{FOIL[logo][1]}">Grožio namai</div>
<div style="position:absolute;right:72px;bottom:150px;display:flex;gap:28px">{chips(sw, txt)}</div>''',
     bg=bg, color=txt, no=2, title=f'Veidrodis<em>{lt}</em>', sub='Galutinis variantas · karštas šampano folijos spaudas')

# ================================================================= 03 logo system
k, lt, en, mood, bg, txt, logo, fin, sw = P[FINAL]
ch = FOIL['champagne']
cell = 'position:absolute;border-radius:4px;overflow:hidden;display:flex;align-items:center;justify-content:center'
page('03-logo-sistema', f'''
<div style="{cell};left:72px;top:118px;width:1060px;height:500px;background:{bg}">
  <div style="display:grid;justify-items:center;gap:34px">{logo_for(FINAL, width=640)}<div class="desc" style="font-size:13px;color:{ch[1]};margin-top:-14px">Grožio namai</div></div>
  <div class="lab" style="position:absolute;left:24px;top:22px;font-size:10.5px;color:{txt};opacity:.55">Pagrindinis logotipas</div>
  <div style="position:absolute;inset:60px 150px;border:1px dashed {txt}30"></div>
  <div class="lab" style="position:absolute;right:24px;bottom:20px;font-size:10px;color:{txt};opacity:.45">Apsaugos laukas = „o“ aukštis</div></div>
<div style="{cell};left:1150px;top:118px;width:578px;height:500px;background:#EBD8D1">
  {mark('mo', '#2C1B27', height=300)}
  <div class="lab" style="position:absolute;left:24px;top:22px;font-size:10.5px;color:#2C1B27;opacity:.55">Monograma · veidrodėlis</div>
  <div style="position:absolute;left:24px;bottom:20px;font-size:13px;color:#2C1B27;opacity:.7;max-width:420px;line-height:1.5">Paskutinė „o“ tampa ženklu: profilio nuotrauka, antspaudas, voko lipdukas, ikonėlė.</div></div>
<div style="{cell};left:72px;top:636px;width:520px;height:300px;background:#F6EFE9">{mark('wm', '#2C1B27', width=340)}
  <div class="lab" style="position:absolute;left:24px;top:22px;font-size:10.5px;color:#2C1B27;opacity:.55">Vienspalvis · tamsus</div></div>
<div style="{cell};left:610px;top:636px;width:520px;height:300px;background:#111">{mark('wm', '#F4EFE7', width=340)}
  <div class="lab" style="position:absolute;left:24px;top:22px;font-size:10.5px;color:#F4EFE7;opacity:.5">Vienspalvis · šviesus</div></div>
<div style="{cell};left:1150px;top:636px;width:578px;height:300px;background:#F6EFE9;color:#2C1B27;justify-content:space-around;padding:0 30px">
  <div style="display:grid;justify-items:center;gap:16px">{mark('mo', '#2C1B27', height=120)}<span class="lab" style="font-size:10px;opacity:.5">24 mm</span></div>
  <div style="display:grid;justify-items:center;gap:16px">{mark('mo', '#2C1B27', height=64)}<span class="lab" style="font-size:10px;opacity:.5">12 mm</span></div>
  <div style="display:grid;justify-items:center;gap:16px">{mark('mo', '#2C1B27', height=32)}<span class="lab" style="font-size:10px;opacity:.5">6 mm</span></div>
  <div style="display:grid;justify-items:center;gap:16px"><div style="width:96px;height:96px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center">{mark('mo', None, foil=ch, height=60, shadow=False)}</div><span class="lab" style="font-size:10px;opacity:.5">Avataras</span></div>
  <div class="lab" style="position:absolute;left:24px;top:22px;font-size:10.5px;opacity:.55">Mažiausi dydžiai</div></div>''',
     bg='#EEE9E2', no=3, title='Logotipo sistema<em>logotipas · monograma · versijos</em>', sub='Individualiai piešti raidžių elementai, Bodoni Moda pagrindas')

# ================================================================= 04 business cards
STONE = '''background:#D8CFC6;background-image:radial-gradient(ellipse at 30% 20%,#ECE5DD,transparent 60%),radial-gradient(ellipse at 80% 90%,#B9AEA3,transparent 55%)'''
page('04-vizitines', f'''
<div style="position:absolute;inset:0;{STONE}"></div>
<div class="card" style="left:300px;top:270px;transform:rotate(-8deg);background:{bg}">
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:26px">{logo_for(FINAL, width=400)}<div class="desc" style="font-size:10px;color:{ch[1]};margin-top:-10px">Grožio namai</div></div></div>
<div class="card" style="left:860px;top:430px;transform:rotate(5deg);background:#EBD8D1;color:#2C1B27">
  <div style="position:absolute;left:52px;top:52px">{mark('mo', None, foil=FOIL['champagne'], height=92)}</div>
  <div style="position:absolute;left:52px;bottom:52px;font-size:15px;line-height:1.6">
    <div style="font-family:KD;font-size:30px;letter-spacing:-.01em;margin-bottom:6px">Vardas Pavardė</div>
    <div class="lab" style="font-size:10.5px;opacity:.7;margin-bottom:22px">Įkūrėja · Grožio meistrė</div>
    <div>+370 600 00000</div><div>labas@tiamo.lt</div><div>Gedimino pr. 1, Vilnius</div></div>
  <div class="lab" style="position:absolute;right:52px;bottom:54px;font-size:10px;opacity:.6">tiamo.lt</div></div>
<div class="card" style="left:1180px;top:150px;transform:rotate(14deg);background:{bg};width:420px;height:250px;opacity:.97">
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{mark('mo', None, foil=FOIL['champagne'], height=120)}</div></div>''',
     bg='#D8CFC6', no=4, title='Vizitinės kortelės<em>600 g medvilninis popierius, folija + įspaudas</em>', sub='Taikymas · spauda',
     extra_css='''.card{position:absolute;width:620px;height:370px;border-radius:6px;overflow:hidden;
box-shadow:0 1px 0 rgba(255,255,255,.25) inset,0 2px 3px rgba(0,0,0,.18),0 30px 60px -18px rgba(40,25,20,.55),0 60px 90px -40px rgba(40,25,20,.4)}
.card::after{content:"";position:absolute;inset:0;background:url("%s");mix-blend-mode:overlay;opacity:.9}
.card::before{content:"";position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.12),transparent 40%,rgba(0,0,0,.12));z-index:1;pointer-events:none}'''.replace('%s',NOISE))

# ================================================================= 05 reception wall
page('05-recepcija', f'''
<div style="position:absolute;inset:0;background:linear-gradient(180deg,#E6DCD3 0%,#DCCFC4 62%,#CDBFB3 100%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:860px;background:radial-gradient(ellipse 55% 60% at 50% 30%,rgba(255,250,240,.75),transparent 70%)"></div>
<div style="position:absolute;left:0;right:0;top:1004px;bottom:0;background:linear-gradient(180deg,#BCA99A,#CDBDB0 30%,#D6C8BC)"></div>
<div style="position:absolute;left:0;right:0;top:230px;display:flex;justify-content:center;filter:drop-shadow(0 2px 1px rgba(60,40,30,.35)) drop-shadow(10px 22px 18px rgba(60,40,30,.28))">{mark('wm', None, foil=FOIL['champagne'], width=880, shadow=False)}</div>
<div class="desc" style="position:absolute;left:0;right:0;top:630px;text-align:center;font-size:17px;color:#8C6B4A;text-shadow:0 1px 0 rgba(255,255,255,.5),4px 8px 8px rgba(60,40,30,.2)">Grožio namai</div>
<div style="position:absolute;left:330px;right:330px;top:790px;height:24px;background:linear-gradient(180deg,#F3EDE6,#CFC3B7);box-shadow:0 30px 40px -10px rgba(50,30,20,.35)"></div>
<div style="position:absolute;left:350px;right:350px;top:814px;height:190px;background:linear-gradient(90deg,#2C1B27,#3b2633 50%,#2C1B27);box-shadow:inset 0 10px 20px rgba(0,0,0,.35)">
  <div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 58px,rgba(255,255,255,.04) 58px 60px)"></div></div>''',
     bg='#DCCFC4', no=5, title='Recepcijos siena<em>šlifuoto žalvario raidės, 20 mm atitraukimas</em>', sub='Taikymas · interjeras', grain=True)

# ================================================================= 06 packaging
page('06-pakuote', f'''
<div style="position:absolute;inset:0;background:#E9DFD8;background-image:radial-gradient(ellipse at 50% 10%,#F6EFEA,transparent 60%)"></div>
<div style="position:absolute;left:0;right:0;top:880px;bottom:0;background:linear-gradient(180deg,#D9CBC2,#CDBDB3)"></div>
<!-- bag -->
<div style="position:absolute;left:250px;top:240px;width:520px;height:660px">
  <svg width="520" height="200" style="position:absolute;top:-150px;left:0" viewBox="0 0 520 200"><path d="M140 200 C140 30 380 30 380 200" fill="none" stroke="#C9A97A" stroke-width="7" stroke-linecap="round"/><path d="M160 200 C160 60 360 60 360 200" fill="none" stroke="#8a6c4c" stroke-width="2" opacity=".25"/></svg>
  <div class="obj" style="inset:0;background:linear-gradient(90deg,#2C1B27 0%,#3A2433 55%,#28182300 100%),#2C1B27">
    <div style="position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center">{logo_for(FINAL, width=360)}</div>
    <div class="desc" style="position:absolute;left:0;right:0;top:420px;text-align:center;font-size:10px;color:{ch[1]}">Grožio namai</div>
    <div style="position:absolute;left:104px;top:40px;width:16px;height:16px;border-radius:50%;background:#1a0f17;box-shadow:inset 0 2px 3px #000"></div>
    <div style="position:absolute;right:104px;top:40px;width:16px;height:16px;border-radius:50%;background:#1a0f17;box-shadow:inset 0 2px 3px #000"></div>
  </div>
  <div style="position:absolute;right:-70px;top:14px;width:70px;bottom:0;background:linear-gradient(90deg,#1f121b,#2a1925);clip-path:polygon(0 0,100% 2%,100% 100%,0 100%)"></div>
</div>
<!-- box -->
<div style="position:absolute;left:880px;top:610px;width:470px;height:270px">
  <div class="obj" style="inset:0;background:#EBD8D1">
    <div style="position:absolute;left:0;right:0;top:0;height:70px;border-bottom:1px solid rgba(60,30,30,.18);background:linear-gradient(180deg,#F3E4DE,#EBD8D1)"></div>
    <div style="position:absolute;left:0;right:0;top:100px;display:flex;justify-content:center">{mark('mo', None, foil=FOIL['champagne'], height=120)}</div>
  </div>
  <div style="position:absolute;left:60px;top:-4px;width:46px;bottom:-4px;background:linear-gradient(90deg,#3b2633,#2C1B27,#3b2633);opacity:.95"></div>
</div>
<!-- gift card -->
<div class="obj" style="left:1390px;top:700px;width:300px;height:180px;background:{bg};transform:rotate(-6deg)">
  <div style="position:absolute;left:0;right:0;top:44px;display:flex;justify-content:center">{logo_for(FINAL, width=190)}</div>
  <div class="lab" style="position:absolute;left:0;right:0;bottom:24px;text-align:center;font-size:9px;color:{ch[1]}">Dovanų kuponas</div></div>
<!-- jar -->
<div style="position:absolute;left:1440px;top:470px;width:190px;height:230px">
  <div style="position:absolute;left:10px;right:10px;top:0;height:56px;border-radius:6px 6px 2px 2px;background:linear-gradient(90deg,#9C7A4E,#EFD9B0 30%,#C7A672 55%,#F6E6C4 75%,#A5834F)"></div>
  <div class="obj" style="left:0;right:0;top:54px;bottom:0;border-radius:4px 4px 14px 14px;background:linear-gradient(90deg,#d7c5bf,#F6EEEA 35%,#EBD8D1 60%,#cdb8b0)">
    <div style="position:absolute;left:0;right:0;top:56px;display:flex;justify-content:center">{mark('wm', '#2C1B27', width=130)}</div>
    <div class="lab" style="position:absolute;left:0;right:0;bottom:30px;text-align:center;font-size:8px;color:#2C1B27;opacity:.6">Kūno kremas · 200 ml</div></div>
</div>''',
     bg='#E9DFD8', no=6, title='Pakuotė<em>maišelis · dėžutė · kuponas · produktas</em>', sub='Taikymas · prekyba',
     extra_css='''.obj{position:absolute;border-radius:3px;overflow:hidden;box-shadow:0 2px 3px rgba(0,0,0,.15),0 40px 60px -22px rgba(40,20,20,.5)}
.obj::after{content:"";position:absolute;inset:0;background:url("%s");mix-blend-mode:overlay;opacity:.8}'''.replace('%s',NOISE))

# ================================================================= 07 social
k, lt, en, mood, bg, txt, logo, fin, sw = P[FINAL]
posts = [
  f'<div style="background:{bg};display:flex;align-items:center;justify-content:center">{logo_for(FINAL, width=150)}</div>',
  '<div style="background:linear-gradient(160deg,#E8CFC6,#B78F84)"></div>',
  f'<div style="background:#EBD8D1;display:flex;align-items:center;justify-content:center;font-family:KD;font-style:italic;font-size:30px;color:#2C1B27;text-align:center;line-height:1.05;padding:14px">Akimirka<br>sau</div>',
  '<div style="background:linear-gradient(200deg,#5A3B4C,#2C1B27)"></div>',
  f'<div style="background:#F6EFE9;display:flex;align-items:center;justify-content:center">{mark("mo", "#2C1B27", height=110)}</div>',
  '<div style="background:linear-gradient(130deg,#D9B9A6,#F2E2D6 60%,#C9A48F)"></div>',
  f'<div style="background:{bg};display:flex;align-items:center;justify-content:center;flex-direction:column;gap:6px;color:{txt}"><span class="lab" style="font-size:8px;opacity:.6">Naujiena</span><span style="font-family:KD;font-size:24px">Lūpų ritualas</span></div>',
  '<div style="background:linear-gradient(170deg,#C4A3A9,#8E6A7C)"></div>',
  f'<div style="background:#E4CBA4;display:flex;align-items:center;justify-content:center">{mark("mo", "#2C1B27", height=110)}</div>',
]
grid = ''.join(f'<div class="p">{p}</div>' for p in posts)
page('07-socialiniai', f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 30% 40%,#3d2836,{bg} 70%)"></div>
<div class="phone" style="left:300px;top:104px">
  <div class="scr">
    <div style="display:flex;justify-content:space-between;padding:20px 26px 10px;font-size:14px;font-weight:500"><span>9:41</span><span>●●● ▮</span></div>
    <div style="padding:6px 22px;font-weight:500;font-size:18px">tiamo.grozionamai</div>
    <div style="display:flex;align-items:center;gap:26px;padding:14px 22px">
      <div style="width:104px;height:104px;border-radius:50%;background:{bg};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 3px #fff,0 0 0 5px #C9A97A">{mark("mo", None, foil=FOIL["champagne"], height=66, shadow=False)}</div>
      <div style="display:flex;gap:26px;text-align:center;font-size:13px"><div><b style="font-size:17px;font-weight:500;display:block">248</b>įrašai</div><div><b style="font-size:17px;font-weight:500;display:block">12,4 tūkst.</b>sekėjai</div><div><b style="font-size:17px;font-weight:500;display:block">180</b>seka</div></div></div>
    <div style="padding:0 22px 14px;font-size:13.5px;line-height:1.45"><b style="font-weight:500">Ti amo · Grožio namai</b><br>Akimirka prieš veidrodį, kai patinka tai, ką matai.<br>Vilnius · Registracija ↓</div>
    <div style="display:flex;gap:8px;padding:0 22px 16px"><div class="btn">Registruotis</div><div class="btn">Žinutė</div></div>
    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px">{grid}</div>
  </div></div>
<div class="post" style="left:860px;top:170px;background:#EBD8D1;color:#2C1B27">
  <div style="position:absolute;left:56px;top:56px">{mark("mo", "#2C1B27", height=90)}</div>
  <div style="position:absolute;left:56px;bottom:70px;font-family:KD;font-size:54px;line-height:1.02;letter-spacing:-.02em">Akimirka<br><i>prieš veidrodį.</i></div>
  <div class="lab" style="position:absolute;right:56px;bottom:74px;font-size:11px;opacity:.6">tiamo.lt</div></div>
<div class="post" style="left:1400px;top:430px;width:340px;height:600px;background:linear-gradient(160deg,#4a3040,#2C1B27 70%);box-shadow:0 0 0 1px #ffffff14 inset,0 50px 90px -30px rgba(0,0,0,.8);color:{txt}">
  <div style="position:absolute;left:0;right:0;top:200px;display:flex;justify-content:center">{logo_for(FINAL, width=250)}</div>
  <div class="lab" style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font-size:10px;opacity:.7">Istorija · Story</div></div>''',
     bg=bg, color=txt, no=7, title='Socialiniai tinklai<em>Instagram profilis · įrašas · istorija</em>', sub='Taikymas · skaitmena',
     extra_css='''.phone{position:absolute;width:450px;height:900px;border-radius:62px;background:#111;padding:14px;box-shadow:0 0 0 2px #3a3a3a inset,0 60px 100px -30px rgba(0,0,0,.7)}
.scr{width:100%;height:100%;border-radius:52px;background:#fff;color:#111;overflow:hidden}
.btn{flex:1;text-align:center;padding:9px;border-radius:8px;background:#EFEFEF;font-size:13px;font-weight:500}
.p{aspect-ratio:1;overflow:hidden}.p>div{width:100%;height:100%}
.post{position:absolute;width:520px;height:650px;border-radius:6px;overflow:hidden;box-shadow:0 50px 90px -30px rgba(0,0,0,.6)}
.post::after{content:"";position:absolute;inset:0;background:url("%s");mix-blend-mode:overlay;opacity:.8}'''.replace('%s',NOISE))

# ================================================================= 08 stationery: voucher, envelope, seal
page('08-dovanu-kuponas', f'''
<div style="position:absolute;inset:0;{STONE}"></div>
<div class="obj" style="left:200px;top:260px;width:760px;height:500px;background:#EBD8D1;transform:rotate(-4deg)">
  <div style="position:absolute;left:0;right:0;top:120px;height:4px"></div>
  <svg width="760" height="500" style="position:absolute;inset:0"><path d="M0 0 L380 270 L760 0" fill="none" stroke="rgba(60,30,30,.12)" stroke-width="2"/></svg>
  <div style="position:absolute;left:330px;top:220px;width:100px;height:100px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#4a2f40,#2C1B27 60%,#1d1019);box-shadow:0 6px 12px rgba(0,0,0,.35),inset 0 -4px 8px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center">{mark("mo", None, foil=FOIL["champagne"], height=60, shadow=False)}</div>
</div>
<div class="obj" style="left:880px;top:380px;width:720px;height:420px;background:{bg};transform:rotate(6deg);color:{txt}">
  <div style="position:absolute;left:60px;top:56px">{logo_for(FINAL, width=260)}</div>
  <div class="lab" style="position:absolute;right:60px;top:66px;font-size:11px;opacity:.6">Nr. 0248</div>
  <div style="position:absolute;left:60px;bottom:60px"><div class="lab" style="font-size:11px;opacity:.6;margin-bottom:12px">Dovanų kuponas</div>
  <div style="font-family:KD;font-size:58px;letter-spacing:-.02em;line-height:1">Akimirka <i style="color:{ch[2]}">sau</i></div></div>
  <div style="position:absolute;right:60px;bottom:60px;font-family:KD;font-size:72px;color:{ch[1]}">100 €</div></div>''',
     bg='#D8CFC6', no=8, title='Dovanų kuponas ir vokas<em>vaško antspaudas su monograma</em>', sub='Taikymas · klientų patirtis',
     extra_css='''.obj{position:absolute;border-radius:4px;overflow:hidden;box-shadow:0 2px 3px rgba(0,0,0,.15),0 40px 70px -22px rgba(40,20,20,.55)}
.obj::after{content:"";position:absolute;inset:0;background:url("%s");mix-blend-mode:overlay;opacity:.85}'''.replace('%s',NOISE))
print('ok')
