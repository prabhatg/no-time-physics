"""Plot the baseline thermal calculation at the 140 GeV readout."""
from pathlib import Path
from math import log10
r=Path('thermal/heat.log').read_text().splitlines()
i=r.index('m ratio140 ratio142 ratio145')
rows=[list(map(float,s.split()[:2])) for s in r[i+1:i+4]]
fit=next(s for s in Path('thermal/fit.log').read_text().splitlines() if s.startswith('base fit')).split()
m,_,target=map(float,fit[-8:-5])
assert 5.43<m<5.44 and 5.36<target<5.37
rows.insert(2,[m,target])
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 438" width="920" height="438" role="img"><title>Scalar dark matter abundance relative to target</title><rect width="920" height="438" fill="#f8fafc"/>')
def label(x,y,s,size=16,color='#253d55',anchor='start',weight=400):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{s}</text>')
def pos(q):return 673+125*log10(q)
label(32,42,'Dark matter from a smooth electroweak crossover',26,weight=700)
label(32,75,'Calculated abundance divided by the target  •  No incoming free oscillation',18)
for k in range(-4,2):
    x=pos(10**k)
    col='#264963' if k==0 else '#d5e0ea'
    print(f'<path d="M{x} 115 V355" stroke="{col}" stroke-width="1.5"/>')
    label(x,378, f'{10**k:g}×',15,anchor='middle')
label(673,106,'Target',15,anchor='middle',weight=700)
for i,(mass,density) in enumerate(rows):
    y=145+60*i
    q=density/target
    x=pos(q)
    col=['#2b669f','#2b669f','#087865','#ad4920'][i]
    label(32,y+6,f'{mass:.2f} meV',17,weight=700)
    print(f'<path d="M673 {y} H{x:.3f}" stroke="{col}" stroke-width="9"/><circle cx="{x:.3f}" cy="{y}" r="9" fill="{col}"/>')
    label(x+18,y+(-13 if i==3 else 6),'1× (fit)' if i==2 else f'{q:.3g}×',17,col,weight=700)
label(32,416,'LAW-0243   /   Baseline thermal profile evaluated at 140 GeV   /   Logarithmic scale',15)
print('</svg>')
