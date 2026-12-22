"""Rebuild the two panels from the saved numerical logs in the replay directory."""
from math import log10
import re
rows=[list(map(float,m)) for m in re.findall(r'both projected r2,r3 GeV ([^ ]+) ([^\n]+)',open('run.log').read())][:2]
sums=[(s.split()[-1]) for s in open('math412.log') if s.startswith('rotating:')]
assert sums==['.497','.470','.140','.1325']
S=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 525" width="1060" height="525" font-family="DejaVu Sans, sans-serif" fill="#162c45"><title>Generated Majorana masses and the independent light mass sum bounds</title>','<rect width="100%" height="100%" fill="#f5f8fa"/>']
def lab(x,y,t,size=15,w=400,anchor='start',fill='#152a41'):
    S.append(f'<text x="{x}" y="{y}" font-weight="{w}" text-anchor="{anchor}" font-size="{size}" fill="{fill}">{t}</text>')
def line(x,y,u,v,color='#cad5df',stroke=1):
    S.append(f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="{stroke}"/>')
lab(32,44,'Two masses appear. Both are too small.',29,700)
lab(32,80,'Charged examples 4 and 8   /   Leading two-loop masses in GeV, logarithmic scale',17,600)
def x(q):return round(200+(log10(q)+4)*75,2)
for j,t in [(-4,'0.0001'),(-2,'0.01'),(0,'1'),(2,'100'),(4,'10,000'),(6,'1,000,000')]:
    line(x(10**j),101,x(10**j),238)
    lab(x(10**j),259,t,14,400,'middle')
for i,(label,limit,t) in enumerate([('Second mass',124000,'124 TeV'),('Third mass',18,'18 GeV')]):
    y=132+72*i
    lab(32,y+6,label,17,600)
    line(x(min(r[i] for r in rows)),y,x(limit),y,'#a6b9c8',3)
    for k in [0,1]:
        S.append(f'<circle cx="{x(rows[k][i])}" cy="{y-6+12*k}" r="5" fill="#067c7b"/>')
    line(x(limit),y-18,x(limit),y+18,'#a64324',4)
    lab(x(limit)+10,y+6,t,16,600,'start','#a64324')
    lab(x(rows[0][i])+14,y-11,['9.75–10.34 TeV','0.559–0.612 MeV'][i],14,600,'end' if i==0 else 'start','#067c7b')
lab(32,291,'Teal dots are generated masses. Rust marks give necessary floors from LAW-0411.',14)
line(32,311,1024,311)
lab(32,345,'All charged fits   /   Minimum sum of the three light masses, in eV',18,700)
for i,(t,b) in enumerate([('Cosmological screen','0.0642'),('Combined stress','0'+sums[-1]),('Unit normalization','0'+sums[0])]):
    y=379+42*i
    lab(32,y+5,t,15,500)
    u=260+round(float(b)*1300,2)
    line(260,y,u,y,'#a64324' if not i else '#067c7b',16)
    lab(u+10,y+5,('limit ' if not i else '> ')+b,15,600)
lab(32,505,'The lower panel allows changing flavor directions. Bounds are conditional on the frozen running assumptions.',14)
open('results.svg','w').write('\n'.join(S+['</svg>'])+'\n')
