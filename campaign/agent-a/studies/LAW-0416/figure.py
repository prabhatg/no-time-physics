from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="405" viewBox="0 0 920 405">',
   '<rect width="920" height="405" fill="#f7f7f2"/>','<g font-family="DejaVu Sans,sans-serif" fill="#122e39">']
def label(x,y,t,size=15,extras=''):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" {extras}>{t}</text>')
def line(x,y,z,w,color):
    s.append(f'<path d="M{x} {y}L{z} {w}" stroke="{color}" stroke-width="2"/>')
label(28,39,'Can equal paths reproduce the quark mixing pattern?',25)
label(28,69,'The squared area ratio must reach 1. Each bar ends at a verified upper bound.',17)
def X(x):return round(200+610*x,3)
for i in range(6):
    line(X(.2*i),120,X(.2*i),318,'#aa4229' if i==5 else '#d2d8d7')
    label(X(.2*i),339,f'{.2*i:.1f}',14,'text-anchor="middle"')
label(810,106,'Required',14,'text-anchor="middle" style="fill:#aa4229"')
central=[float(x.split()[-1]) for x in Path('bounds.log').read_text().splitlines()[::2]]
caps=[float(x) for x in Path('independent.log').read_text().splitlines()[-1].split()[-3:]]
for j,(i,c) in enumerate(zip([3,1,2],central)):
    y=149+66*j
    z=caps[i-1]
    label(32,y+6,'Isolated row '+str(i),16)
    s.append(f'<rect x="200" y="{y-15}" width="{X(z)-200:.2f}" height="30" fill="#99d1c7"/><circle cx="{X(c)}" cy="{y}" r="7" fill="#075653"/>')
    label(X(z)+10,y+6,f'{z:.3f}')
label(30,380,'●  Central calibration',15,'style="fill:#075653"')
label(267,380,'Bars cover upper limits across all inputs within five quoted errors.',15)
Path('area.svg').write_text('\n'.join(s+['</g></svg>','']))
