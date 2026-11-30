import logos
def fit(fn, target, **kw):
    _,w=fn(0,0,100,'#000',**kw); return 100*target/w
O=[('1','Veidrodis','Paskutinė „o“ – rankinis veidrėlis: akimirka prieš veidrodį, kai patinka tai, ką matai.',
    logos.logo_A,1000,'#2B201C','#E9D3AE','#C9A68C',0.36),
   ('2','Lankas','Viršutinės lūpos linija vadinama Amūro lanku. Amūras – amore – ti amo: raidė M nupiešta kaip ta linija.',
    logos.logo_B,1080,'#DDB3A7','#3B221E','#6E4038',0.0),
   ('3','Strėlytė','Akių kontūro strėlytė – kaip Amūro strėlė. Raidės t skersinis nubrėžtas vienu tiksliu mostu.',
    logos.logo_C,980,'#1A2540','#F2E6DC','#B9A7A0',0.0)]
for n,name,desc,fn,tw,bg,ink,sub,drop in O:
    amp='#7A2E22' if n=='2' else '#E2492B'
    size=fit(fn,tw)
    cap = size*0.75 if fn is logos.logo_B else size*0.47
    base=600+cap/2 - (size*0.05 if fn is logos.logo_A else 0)
    svg,_=fn(900,base,size,ink)
    subY=base+(size*0.52 if fn is logos.logo_A else size*0.24)
    html=f'''<!doctype html><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400&family=Geist+Mono&display=block" rel="stylesheet">
<style>
@font-face{{font-family:KD;font-style:normal;src:url(bm-r96.woff2)}}@font-face{{font-family:KD;font-style:italic;src:url(bm-i96.woff2)}}
*{{margin:0}}body{{width:1800px;height:1200px;background:{bg};position:relative;overflow:hidden;color:{ink};font-family:'Inter Tight';font-weight:300}}
.lab{{font-family:'Geist Mono';font-size:15px;letter-spacing:.16em;text-transform:uppercase;opacity:.62;position:absolute}}
.kf{{position:absolute;left:72px;top:58px;font-family:KD;font-size:30px;letter-spacing:-.01em}}.kf i{{color:{amp}}}
.sub{{position:absolute;left:0;right:0;top:{subY:.0f}px;text-align:center;font-weight:400;font-size:21px;letter-spacing:.5em;padding-left:.5em;color:{sub}}}
.cap{{position:absolute;left:72px;bottom:62px;max-width:860px}}
.cap h2{{font-family:KD;font-weight:400;font-size:44px;letter-spacing:-.015em;margin-bottom:10px}}
.cap p{{font-size:19px;line-height:1.55;opacity:.75}}
</style>
<div class="kf">Kern <i>&amp;</i> Form</div>
<div class="lab" style="right:72px;top:68px">Ti amo · Idėja {n} / 3</div>
<svg width="1800" height="1200" style="position:absolute;inset:0"><defs>
<radialGradient id="lt" cx="50%" cy="46%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity=".07"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></radialGradient>
<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .07 0"/></filter></defs>
<rect width="1800" height="1200" fill="url(#lt)"/><rect width="1800" height="1200" filter="url(#gr)"/>{svg}</svg>
<div class="sub">GROŽIO NAMAI</div>
<div class="cap"><h2>{name}</h2><p>{desc}</p></div>
<div class="lab" style="right:72px;bottom:66px">kernandform.lt</div>'''
    open(f'final-{n}.html','w').write(html)
