from math import log10
from pathlib import Path
rows=[s.split() for s in Path('odds.log').read_text().splitlines()]
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 390" width="850" height="390">',
   '<rect width="850" height="390" fill="#fcfbf6"/>','<g font-family="DejaVu Sans,sans-serif" fill="#162938">']
def label(x,y,msg,size=14,extra=''):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" {extra}>{msg}</text>')
def line(x,y,u,v,color):
    s.append(f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="1.5"/>')
label(27,37,'How much protection does the missing coupling need?',23)
label(27,63,'Lower bounds on odds for zero versus a uniform ball of allowed couplings',16)
def xx(v):return round(230+69*log10(v),3)
for i in range(9):
    line(xx(10**i),100,xx(10**i),312,'#ad533b' if i==1 else '#d6d8d6')
    label(xx(10**i),330,['1','10','100','1k','10k','100k','1M','10M','100M'][i],12,'text-anchor="middle"')
label(28,95,'Texture and radius',13)
for j,row in enumerate(rows[:6]):
    y=118+32*j+(16 if j>=3 else 0)
    label(28,y+5,('All real Y' if j<3 else 'Pair 12')+'   /   '+row[2])
    x,z=[xx(int(rows[t][-1])) for t in [j,j+6]]
    line(x,y,z,y,'#839399')
    s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#05675e"/><rect x="{z-5}" y="{y-5}" width="10" height="10" fill="#35558d"/>')
label(27,367,'●  Liang et al.',14,'style="fill:#05675e"')
label(182,367,'■  Blum et al.',14,'style="fill:#35558d"')
label(350,367,'One singlet, fixed scale, no competing EDM source',14)
Path('odds.svg').write_text('\n'.join(s+['</g></svg>','']))
