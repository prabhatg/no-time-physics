from pathlib import Path
from math import log10
data=[l.split() for l in Path('running.log').read_text().splitlines() if l.startswith('split')]
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 425" width="920" height="425"><title>How cutoff choice moves the two fitted masses</title><rect width="920" height="425" fill="#f7fafc"/>']
def label(x,y,t,fs=17,color='#162f48',bold=400):
 out.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans, sans-serif" font-size="{fs}" font-weight="{bold}">{t}</text>')
def X(l):return 220+(l-7)*59
def box(x,y,w,h,c):
 out.append(f'<rect x="{x:.3f}" y="{y}" width="{w:.3f}" height="{h}" fill="{c}"/>')
label(28,41,'The two fitted masses move with the assumed cutoff',25,bold=700)
label(28,76,'Matched to the same three low-energy gauge couplings',17)
blue='#005f89'
red='#aa471c'
label(220,116,'Weak triplet',16,blue,700)
label(396,116,'Color octet',16,red,700)
for j in range(7,19):
 box(X(j),136,1,190,'#d6e0ea')
 label(X(j)-9,353,j,15)
for i,(k,name) in enumerate([(8,'Half Planck scale'),(0,'Planck scale'),(9,'Twice Planck scale')]):
 y=166+64*i
 label(28,y+6,name,16)
 a,b=map(float,data[k][-5:-3])
 x,z=X(log10(a)),X(log10(b))
 box(x,y-2,z-x,4,'#98aebf')
 for u,color in [(x,blue),(z,red)]:
  out.append(f'<circle cx="{u:.3f}" cy="{y}" r="9" fill="{color}"/>')
label(426,391,'log₁₀ (mass / GeV)',17)
Path('results.svg').write_text(''.join(out)+'</svg>')
