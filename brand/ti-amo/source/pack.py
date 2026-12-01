"""Ti amo · final package: SVG logos per design/colour, then PNG via pack-png.js."""
import json, os
from marks import MARKS
BB=json.load(open('marks-bbox.json'))
OUT='../package'
P={'A':('1-Veidrodis','#3A221C','#C97F90'),'B':('2-Lankas','#4A3328','#A9744F'),'C':('3-Strelyte','#1B2440','#7D6AA3')}
VAR=lambda ink,col:{'tamsus':ink,'spalvotas':col,'juodas':'#000000','baltas':'#FFFFFF'}
for D,(folder,ink,col) in P.items():
    for kind,key in (('logotipas','w'+D),('simbolis','m'+D)):
        x,y,w,h=BB[key]; pad=w*0.04
        vb=f'{x-pad:.1f} {y-pad:.1f} {w+2*pad:.1f} {h+2*pad:.1f}'
        for vname,c in VAR(ink,col).items():
            d=f'{OUT}/{folder}/svg'; os.makedirs(d,exist_ok=True)
            open(f'{d}/ti-amo-{kind}-{vname}.svg','w').write(
              f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{MARKS[key].replace("currentColor",c)}</svg>\n')
print('ok')
