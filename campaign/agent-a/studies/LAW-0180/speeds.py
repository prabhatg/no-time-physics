from pathlib import Path
from math import log10
f=Path('polar.log').read_text().splitlines()
rows=[[(float(t[1]),float(t[10])) for t in (s.split() for s in f) if t[0]==b] for b in ('Wilson','staggered')]
assert rows[0][0][1]>1
S=['<svg width="900" height="444" viewBox="0 0 900 444" xmlns="http://www.w3.org/2000/svg" role="img"><title>Polarization ratio approaches 1 from opposite sides</title><rect width="900" height="444" fill="#f9fbfe"/><g font-family="sans-serif">']
def label(x,y,t,c='#172e42',f=16,anchor='start',weight='normal'):
    S.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{f}" font-weight="{weight}" text-anchor="{anchor}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c,stroke=1):
    S.append(f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{c}" stroke-width="{stroke}"/>')
def pos(m,c):
    return 111-81*log10(m),214-605*(c-1)
label(38,37,'How close do mobile carriers bring the wave speed to one?',f=23,weight='bold')
label(38,64,'Inferred speed from external response   ·   unit bare kinetic parameter',f=16)
for c in [.8,.9,1,1.1,1.2]:
    y=pos(1,c)[1]
    line(76,y,766,y,'#294755' if c==1 else '#cdd9e3')
    label(65,y+5,'%.1f'%c,anchor='end')
for i in range(9):
    label(pos(10**(-i),0)[0],393,'1' if not i else f'10⁻{"¹²³⁴⁵⁶⁷⁸"[i-1]}',anchor='middle')
label(440,425,'Carrier mass in lattice units  ·  logarithmic scale',anchor='middle')
for i,pts in enumerate(rows):
    col=('#005ca6','#b3351c')[i]
    xy=[pos(m,c) for m,c in pts]
    for a,b in zip(xy,xy[1:]):line(*a,*b,col,2.5)
    for x,y in xy:S.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="{col}"/>')
    label(777,199+43*i,'%.5f'%pts[-1][1],col,18,weight='bold')
    label(335,139+163*i,('Wilson','Staggered')[i],col,17,weight='bold')
S.append('</g></svg>')
Path('speed.svg').write_text('\n'.join(S)+'\n')
