"""Deterministic display of the conservative type-I cuts in gates.py."""
from math import log10
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="440" viewBox="0 0 1000 440" font-family="DejaVu Sans, sans-serif" fill="#152f43">','<title>Second Majorana mass required and available in GeV</title>','<rect width="100%" height="100%" fill="#f7fafc"/>']
def label(x,y,t,n=16,b=400,a='start'):
    S.append(f'<text x="{x}" y="{y}" font-size="{n}" font-weight="{b}" text-anchor="{a}">{t}</text>')
def x(v):return round(285+82*(log10(v)+1),2)
label(32,45,'How much second Majorana mass is missing?',29,700)
label(33,79,'One complex spinor, unit coefficient bound. Bars show necessary floors and generous ceilings.',16)
for j in range(-1,7):
    p=x(10**j)
    S.append(f'<path d="M{p} 106v234" stroke="#cedae1"/>')
    label(p,363,f'{10**j:,}',14,400,'middle')
for i,(t,val,s) in enumerate([('Planck suppression',.62,'≤ 0.62'),('Unification suppression',116,'≤ 116'),('Needed at 1 eV',7970,'> 7,970'),('Needed at 64.2 meV',124000,'> 124,000')]):
    y=132+59*i
    label(33,y+6,t,17,600)
    color='#176e77' if i<2 else '#963f23'
    S.append(f'<rect x="285" y="{y-12}" width="{x(val)-285:.2f}" height="24" rx="3" fill="{color}"/>')
    label(x(val)+9,y+6,s,16,700)
label(32,404,'Second singular value of the right-handed mass matrix in GeV, logarithmic scale',17,500)
S.append('</svg>')
open('results.svg','w').write('\n'.join(S)+'\n')
