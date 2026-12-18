"""Render two reduced coefficients from the certified log."""
from pathlib import Path
from math import log10
import re
rows=[]
for line in Path('heat.log').read_text().splitlines():
    if line.startswith('mu F G'):
        rows.append(list(map(float,re.findall(r'(?:\[| )(-?0\.\d+)',line))))
x=lambda u:78-167*log10(u)
y=lambda v:265-2110*v
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 420" role="img"><title>Hard projections at six regulator values</title><rect width="820" height="420" fill="#f8fafc"/><g font-family="sans-serif" fill="#192f46" font-size="14">')
def label(a,b,s,size=14,anchor='middle',color='#192f46'):
    print(f'<text x="{a}" y="{b}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{s}</text>')
label(40,34,'One-loop quartic corrections before multiplying by e²',21,'start')
for v in (-.03,0,.03,.06,.09):
    col='#b6cbd5' if v else '#263e54'
    print(f'<path d="M78 {y(v)}H756" stroke="{col}"/>')
    label(65,y(v)+5,f'{v:.2f}',14,'end')
for u,*_ in rows:label(x(u),363,str(u))
for j,name,color in [(1,'Matter F','#005d87'),(2,'Photon G','#af4200')]:
    points=' '.join(f'{x(r[0]):.3f},{y(r[j]):.3f}' for r in rows)
    print(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"/>')
    for r in rows:print(f'<circle cx="{x(r[0])}" cy="{y(r[j])}" r="5" fill="{color}"/>')
    label(520,114 if j==1 else 284,name,16,'middle',color)
label(410,397,'Dimensionless regulator μ   ·   logarithmic scale   ·   lines connect evaluations')
print('</g></svg>')
