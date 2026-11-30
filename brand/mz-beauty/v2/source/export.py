import o1, o2, o3, o4
from pages2 import T
OUT = '/home/user/kern-and-form-site/brand/mz-beauty/v2/logos/'
def svg(name, w, h, body, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    open(OUT + name, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>')
ESP, PIG = '#211813', '#7a4a32'
svg('01-zenklas-monogram.svg', 1000, 760, o1.monogram(500, 420, 440, ESP, PIG)[0])
svg('01-zenklas-lockup.svg', 1000, 1000, o1.monogram(500, 380, 400, ESP, PIG)[0] + o1.name_wordmark(500, 760, 36, ESP, PIG)[0] +
    T('jost400', 'BROW & LASH STUDIO · KAUNAS', 15, 500, 812, ESP, .5, 'middle', .75))
GR, PINK = '#1d1d1d', '#ff2e74'
svg('02-mapping-monogram.svg', 1000, 700, o2.monogram(500, 350, 430, GR, PINK)[0])
svg('02-mapping-lockup.svg', 1000, 1000, o2.monogram(500, 390, 400, GR, PINK)[0] + o2.wordmark(500, 760, 40, GR, sw_units=104, track=280)[0] +
    T('jost400', 'BROW & LASH STUDIO · KAUNAS', 15, 500, 812, GR, .5, 'middle', .65))
big = o3.hair_letters(density=1.15, seed=11)
svg('03-hairline-monogram.svg', 1200, 700, o3.hair_svg(*big, 600, 350, 520)[0])
svg('03-hairline-lockup.svg', 1200, 1000, o3.hair_svg(*big, 600, 400, 480)[0] + T('jost500', 'MZ BEAUTY', 28, 600, 790, '#2a170e', .62, 'middle') +
    T('jost400', 'MIGLĖ ŽUKAUSKAITĖ · KAUNAS', 14, 600, 832, '#2a170e', .5, 'middle', .7))
CH_ = '#7a0c2c'
svg('04-arch-mz.svg', 1000, 600, o4.mz(500, 300, 360, CH_)[0])
svg('04-arch-lockup.svg', 1000, 800, o4.mz(500, 340, 360, CH_)[0] + T('jost500', 'BEAUTY', 30, 500, 650, CH_, .9, 'middle'))
