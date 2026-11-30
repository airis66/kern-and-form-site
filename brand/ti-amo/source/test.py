import logos
a,_=logos.logo_A(600,260,300,'#2B201C'); b,_=logos.logo_B(600,620,240,'#2B201C'); c,_=logos.logo_C(600,960,300,'#161616')
open('test.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1100"><rect width="1200" height="1100" fill="#F3ECE6"/>{a}{b}{c}</svg>')
