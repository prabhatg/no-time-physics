from pathlib import Path
from math import log10
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 456" width="940" height="456"><rect width="940" height="456" fill="#fafafa"/>']
def txt(x,y,v,size=16,bold=400,color='#1b314d',align='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" text-anchor="{align}" fill="{color}" font-size="{size}" font-weight="{bold}">{v}</text>')
def line(x,y,u,v,c,w=1):
    s.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
txt(35,42,'The thermal average misses the slow wave',26,700)
txt(35,74,'537 TeV bath  /  Hybrid spectrum  /  Reaction rate divided by expansion rate H')
def X(z):return 275+143*(log10(z)+1)
for i in range(-1,4):
    x=X(10**i);line(x,117,x,345,'#435569' if i==0 else '#dfe4ed',2 if i==0 else 1)
    txt(x,368,str(10.**i).rstrip('0').rstrip('.') if i<0 else str(10**i),14,400,'#243a4c','middle')
txt(X(1),106,'Γ = H',14,700,'#243a4c','middle')
def row(y,name,b,reg):
    txt(34,y+6,name,16,700)
    line(X(reg),y,X(b),y,'#78909b',3)
    for a,c,dy in [(b,'#0b7769',-18),(reg,'#a63c22',31)]:
        s.append(f'<circle cx="{X(a):.2f}" cy="{y}" r="7" fill="{c}"/>')
        txt(X(a),y+dy,'%.3g'%a,15,700,c,'middle')
h=next(l.split() for l in Path('heavy/rate.log').read_text().splitlines() if l.startswith('T alpha') and '537000' in l)
b=next(l.split() for l in Path('resolved.log').read_text().splitlines() if l.startswith('resolved 537000'))
r=next(l.split() for l in Path('opacity.log').read_text().splitlines() if l.startswith('optical 537000 1 ') and l.split()[4]=='1')
row(176,'Thermal average',float(h[-2]),float(h[-1]))
row(296,'Soft wave, net rate',float(b[-1]),float(r[5])*(207.10837/208.10837)**.5)
txt(35,407,'●  Vacuum masses',15,700,'#0b7769')
txt(244,407,'●  Thermal mass test',15,700,'#a63c22')
txt(35,436,'The soft mode has p = mσ/2. The mass shift tests sensitivity and is not a full plasma calculation.',14)
Path('rates.svg').write_text('\n'.join(s+['</svg>','']))
