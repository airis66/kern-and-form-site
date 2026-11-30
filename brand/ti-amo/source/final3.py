"""Ti amo · final presentation: 3 logo ideas x 3 colourways, with paper/linen/suede textures and foil or letterpress finishes."""
import logos
FOILS={
 'gold':  ['#A9834C','#E2C68D','#F7E8C2','#C9A66C','#EDD7A2','#B08C55'],
 'rose':  ['#A86A5A','#D7A493','#F5D9CE','#C28777','#ECC4B6','#AD7262'],
 'pearl': ['#B3B8C2','#DADDE3','#F8F6F2','#C3C8D0','#EEECE8','#B9BEC7'],
}
TEX={
 'paper': '<feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="4" seed="4"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .09 0"/>',
 'linen': '<feTurbulence type="fractalNoise" baseFrequency=".004 .75" numOctaves="2" seed="2" result="a"/><feTurbulence type="fractalNoise" baseFrequency=".75 .004" numOctaves="2" seed="9" result="b"/><feBlend in="a" in2="b" mode="multiply"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .16 0"/>',
 'suede': '<feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="11"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .07 0"/>',
}
IDEAS={
 '1':('Veidrodis','Paskutinė „o“ – rankinis veidrėlis: akimirka prieš veidrodį, kai patinka tai, ką matai.',logos.logo_A,1000),
 '2':('Lankas','Viršutinės lūpos linija vadinama Amūro lanku. Amūras – amore – ti amo: raidė M nupiešta kaip ta linija.',logos.logo_B,1080),
 '3':('Strėlytė','Akių kontūro strėlytė – kaip Amūro strėlė. Raidės t skersinis nubrėžtas vienu tiksliu mostu.',logos.logo_C,980),
}
# idea, variant, variant name, bg, texture, finish, logo ink / foil, text ink, swatches
V=[
 ('1','I','Espresso ir šampanas','#2A1F1B','suede','foil','gold','#E6D2AE',[('#2A1F1B','Espresso'),('#D9BC85','Šampanas'),('#EADBD2','Pudra')]),
 ('1','II','Pudra ir rožinis auksas','#EAD2C9','paper','foil','rose','#5A3A32',[('#EAD2C9','Pudra'),('#C48E7E','Rožinis auksas'),('#3B2722','Kakava')]),
 ('1','III','Kreminis popierius','#F3EDE4','paper','press','#2B201C','#2B201C',[('#F3EDE4','Kreminė'),('#2B201C','Espresso'),('#B89B78','Smėlis')]),
 ('2','I','Nude ir kakava','#DCB2A6','paper','press','#3B221E','#3B221E',[('#DCB2A6','Nude'),('#3B221E','Kakava'),('#F2E3DC','Šilkas')]),
 ('2','II','Kakava ir rožinis auksas','#3A2420','suede','foil','rose','#E9C3B6',[('#3A2420','Kakava'),('#D09B8A','Rožinis auksas'),('#DCB2A6','Nude')]),
 ('2','III','Avižinis linas','#E7DED0','linen','press','#4A3530','#4A3530',[('#E7DED0','Avižos'),('#4A3530','Mokka'),('#C79C8E','Rožė')]),
 ('3','I','Vidurnaktis ir perlas','#18223A','suede','foil','pearl','#E9E6E1',[('#18223A','Vidurnaktis'),('#D8DADE','Perlas'),('#C8B9C9','Alyva')]),
 ('3','II','Kaulas ir tušas','#EFEAE2','paper','press','#141414','#141414',[('#EFEAE2','Kaulas'),('#141414','Tušas'),('#A99A86','Taupe')]),
 ('3','III','Alyva ir vidurnaktis','#D6CEDF','paper','press','#1B2440','#1B2440',[('#D6CEDF','Alyva'),('#1B2440','Vidurnaktis'),('#F4F0EC','Perlas')]),
]
def fit(fn,t):
    _,w=fn(0,0,100,'#000'); return 100*t/w
def foil_def(name):
    st=FOILS[name]; n=len(st)
    return '<linearGradient id="foil" gradientUnits="userSpaceOnUse" spreadMethod="reflect" x1="560" y1="360" x2="860" y2="840">'+''.join(f'<stop offset="{i/(n-1):.2f}" stop-color="{c}"/>' for i,c in enumerate(st))+'</linearGradient>'
def lum(h):
    h=h.lstrip('#'); r,g,b=(int(h[i:i+2],16)/255 for i in (0,2,4)); return .2126*r+.7152*g+.0722*b
for idea,var,vname,bg,tex,fin,ink,txt,sw in V:
    name,desc,fn,tw=IDEAS[idea]
    size=fit(fn,tw); dark=lum(bg)<.35
    cap=size*0.75 if fn is logos.logo_B else size*0.47
    base=600+cap/2-(size*0.05 if fn is logos.logo_A else 0)
    subY=base+(size*0.52 if fn is logos.logo_A else size*0.24)
    defs=f'<filter id="tx" x="0" y="0" width="100%" height="100%">{TEX[tex]}</filter>'
    defs+=f'<radialGradient id="lt" cx="50%" cy="44%" r="72%"><stop offset="0" stop-color="#fff" stop-opacity="{.05 if dark else .10}"/><stop offset="1" stop-color="#000" stop-opacity="{.30 if dark else .12}"/></radialGradient>'
    if fin=='foil':
        defs+=foil_def(ink)
        defs+='<filter id="fx" x="-5%" y="-20%" width="110%" height="140%"><feDropShadow dx="0" dy="2" stdDeviation="1.6" flood-color="#000" flood-opacity=".35"/></filter>'
        main,_=fn(900,base,size,'url(#foil)'); logo=f'<g filter="url(#fx)">{main}</g>'
        subc=FOILS[ink][1]
    else:
        hi,_=fn(900,base+1.6,size,'#ffffff'); sh,_=fn(900,base-1.2,size,'#000000'); main,_=fn(900,base,size,ink)
        logo=f'<g opacity=".45">{hi}</g><g opacity=".22">{sh}</g>{main}'
        subc=txt
    chips=''.join(f'<div class="chip"><i style="background:{c}"></i><span><b>{n}</b>{c}</span></div>' for c,n in sw)
    amp='#E2492B' if bg not in('#DCB2A6','#EAD2C9') else '#8E3A2A'
    html=f'''<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400&family=Geist+Mono&display=block" rel="stylesheet">
<style>
@font-face{{font-family:KD;font-style:normal;src:url(bm-r96.woff2)}}@font-face{{font-family:KD;font-style:italic;src:url(bm-i96.woff2)}}
*{{margin:0}}body{{width:1800px;height:1200px;background:{bg};position:relative;overflow:hidden;color:{txt};font-family:'Inter Tight';font-weight:300}}
.lab{{font-family:'Geist Mono';font-size:14px;letter-spacing:.16em;text-transform:uppercase;opacity:.66;position:absolute}}
.kf{{position:absolute;left:72px;top:58px;font-family:KD;font-size:30px;letter-spacing:-.01em}}.kf i{{color:{amp}}}
.sub{{position:absolute;left:0;right:0;top:{subY:.0f}px;text-align:center;font-weight:400;font-size:20px;letter-spacing:.52em;padding-left:.52em;color:{subc}}}
.cap{{position:absolute;left:72px;bottom:60px;max-width:820px}}
.cap h2{{font-family:KD;font-weight:400;font-size:44px;letter-spacing:-.015em;margin:12px 0 10px}}
.cap h2 em{{font-style:italic;opacity:.7;font-size:.62em;letter-spacing:0;margin-left:14px}}
.cap p{{font-size:18px;line-height:1.55;opacity:.76}}
.sw{{position:absolute;right:72px;bottom:62px;display:flex;gap:30px}}
.chip{{display:flex;align-items:center;gap:12px}}.chip i{{width:34px;height:34px;border-radius:50%;box-shadow:0 0 0 1px {txt}33 inset,0 4px 12px rgba(0,0,0,.18)}}
.chip span{{font-family:'Geist Mono';font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;display:grid;gap:3px;opacity:.8}}.chip b{{font-weight:400;opacity:1}}
</style>
<svg width="1800" height="1200" style="position:absolute;inset:0"><defs>{defs}</defs>
<rect width="1800" height="1200" fill="url(#lt)"/><rect width="1800" height="1200" filter="url(#tx)"/>{logo}</svg>
<div class="kf">Kern <i>&amp;</i> Form</div>
<div class="lab" style="right:72px;top:68px">kernandform.lt</div>
<div class="sub">GROŽIO NAMAI</div>
<div class="cap"><div class="lab" style="position:static">Ti amo · Idėja {idea} / 3 · Variantas {var}</div><h2>{name}<em>{vname}</em></h2><p>{desc}</p></div>
<div class="sw">{chips}</div>'''
    open(f'v-{idea}-{var}.html','w').write(html)
print('ok')
