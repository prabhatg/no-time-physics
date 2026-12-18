"""Paired observations at fixed kappa. Midpoints read from archived Arb printouts."""
from pathlib import Path
import re
def vals(name,start):
    return [float(re.findall(r'\[(-?[\d.]+(?:e[-+]?\d+)?)',l)[-1]) for l in Path(name+'.log').read_text().splitlines() if l.startswith(start)]
row=vals('paths','tail,')
odd=vals('gaugeodd','delta E')[1:4:2]
assert len(row)==len(odd)==2 and min(odd)<0<max(odd) and max(row)<0
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 405" role="img"><title>Normalized photon pole response at two fixed momenta</title><rect width="800" height="405" fill="#f7fafc"/><g font-family="sans-serif" fill="#20364c">')
def label(x,y,t,size=15,c='#20364c',a='middle'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}">{t}</text>')
label(32,33,'One polarization changes sign at the second momentum',22,a='start')
label(32,59,'Scalar contribution to ΔE² / (e² κ⁴ P⁶)    ·    κ = 10⁻⁶    ·    P = √2 k',16,a='start')
for i in (-2,-1,0,1):
    y=156-62*i
    color='#597389' if i==0 else '#ccd9e2'
    print(f'<path d="M90 {y} H764" stroke="{color}"/>')
    label(78,y+5,'%.2f'%(i/100),14,a='end')
for j in range(2):
    for i,(v,c,t) in enumerate([(row[j],'#006387','Out of plane'),(odd[j],'#a44012','In plane')]):
        x=184+145*i+315*j
        y=156-v*6200
        print(f'<rect x="{x-48}" y="{min(y,156):.2f}" width="96" height="{abs(y-156):.2f}" fill="{c}"/>')
        label(x,y+(18 if v<0 else -7),'%+.5f'%v,15,c)
        label(x,337,t,15,c)
    label(256+315*j,364,['k = π/3','k = π/2'][j],17)
label(400,390,'Interval radii below 0.000001 at these points. No interpolation assumed.',14)
print('</g></svg>')
