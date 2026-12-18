"""Render a log plot from the saved interval centers, rounded for display."""
from pathlib import Path
from math import log10
import re
points=[]
for row in Path('width.log').read_text().splitlines():
    if row.startswith('j '):
        vals=[float(t) for t in re.findall(r'\[([.0-9e+-]+) ',row)]
        points.append((int(row.split()[4]),vals[-2]))
assert len(points)==6
buf=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 372" width="760" height="372" role="img" aria-label="Rate falls with mass splitting at fixed photon energy 5">','<rect width="760" height="372" fill="#f6f9fa"/>','<g font-family="sans-serif" font-size="14" fill="#17314a">','<text x="28" y="32" font-size="21" font-weight="bold">A lower threshold can hide a weaker decay</text>','<text x="28" y="57">Photon energy 5  ·  width divided by e²  ·  logarithmic vertical axis</text>']
for i in range(3,11):
    y=87+30*(i-3)
    buf.extend([f'<path d="M94 {y} H714" stroke="#ccd9df"/>',f'<text x="31" y="{y+5}">1e−{i}</text>'])
for j,v in points:
    x=101+j*50
    y=87+30*(-log10(v)-3)
    buf.extend([f'<circle cx="{x}" cy="{y:.2f}" r="5.5" fill="#00786a"/>',f'<text x="{x}" y="323" text-anchor="middle">{j}</text>'])
buf+=['<text x="395" y="352" text-anchor="middle">Halvings of the squared-mass difference from 3</text>','</g></svg>']
print('\n'.join(buf))
