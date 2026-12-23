from math import sqrt
from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="355" viewBox="0 0 920 355"><rect width="100%" height="100%" fill="#f3f7f9"/><g font-family="DejaVu Sans,sans-serif" fill="#142d43">']
def text(x,y,t,sz=15,weight=400):
    s.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{weight}">{t}</text>')
def path(d,col='#173c51',w=3):
    s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"/>')
text(30,40,'Six readings test a shared ruler',25,700)
text(30,70,'All four sides are fixed to one unit. The two diagonals test the proposed distance rule.',16)
path('M60 118 H220 V278 H60 Z')
path('M60 118 L220 278 M60 278 L220 118','#b54c2d',2)
for i,(x,y) in enumerate([(60,118),(220,118),(220,278),(60,278)]):
    s.append(f'<circle cx="{x}" cy="{y}" r="14" fill="#173c51"/><text x="{x}" y="{y+5}" fill="white" text-anchor="middle">{i}</text>')
text(82,316,'Four terminals',16,700)
for j,(v,lab,col) in enumerate([(4/3,'Resistance ceiling','#b54c2d'),(sqrt(2),'Euclidean square','#173c51'),(1.4143107227747957,'Visit rule at 64 links','#007962')]):
    y=137+j*65
    text(290,y+5,lab,16,700)
    x=500+2450*(v-1.30)
    path(f'M500 {y} H{x}',col,10)
    text(x+13,y+5,f'{v:.5f}',16)
text(500,105,'Mean diagonal / side',15,700)
text(290,321,'Bars begin at 1.30. All three values are theoretical.',14)
Path('ranges.svg').write_text(''.join(s)+'</g></svg>\n')
