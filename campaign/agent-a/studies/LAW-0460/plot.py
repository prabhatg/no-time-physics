from pathlib import Path
import math
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 400" width="1020" height="400"><rect width="1020" height="400" fill="white"/>']
def label(x,y,s,c='#142c43',size=15,bold=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{bold}" text-anchor="{align}" font-size="{size}" fill="{c}">{s}</text>')
def line(x,y,u,v,col='#dbe3ea',w=1):
    a.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{col}" stroke-width="{w}"/>')
def series(p,col):
    for (x,y),(u,v) in zip(p,p[1:]):line(x,y,u,v,col,2.5)
    for x,y in p:a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{col}"/>')
red='#b63716'
teal='#007565'
blue='#23519a'
label(24,32,'A traveling mode can dissolve',size=21,bold=700)
label(24,61,'Largest single spectral weight at k = 0.5')
label(530,32,'One rotation rule fails a pion test',size=21,bold=700)
label(530,61,'D-wave threshold coefficients in units of 10⁻⁴')
l=Path('spectrum.log').read_text().splitlines()
r=[k.split()[-3:] for k in l if k.startswith('N a ')]
X=lambda n:74+65*math.log2(n/8)
Y=lambda v:297-640*v
for v in [0,.1,.2,.3]:
    line(68,Y(v),480,Y(v))
    label(57,Y(v)+5,str(v),align='end')
for i in range(7):
    n=2**(3+i)
    label(X(n),322,n,align='middle')
for c,i in [(teal,1),(red,0)]:
    series([(X(8*2**j),Y(float(t[-1]))) for j,t in enumerate(r[i::2])],c)
label(230,101,'Below continuum',teal,14,700)
label(296,288,'Resonance',red,14,700)
label(270,353,'Number of pair channels',align='middle')
label(24,381,'Both models agree exactly at zero momentum.',size=14)
x=lambda t:614+t*12
y=lambda t:191-t*5
for i in [-20,-10,0,10,20]:
    line(585,y(i),942,y(i))
    label(572,y(i)+5,str(i),align='end')
line(x(0),84,x(0),297)
for i in [0,5,10,15,20,25]:
    label(x(i),322,i,align='middle')
line(x(0),y(0),x(25),y(-12.5),blue,3)
label(730,284,'Tree prediction',blue,15,700)
line(x(17.8),y(1.85),x(17.8),y(-8.9),red,1.4)
line(x(17.5),y(1.85),x(18.1),y(1.85),red,4)
label(x(17.8),y(1.85)-13,'Dispersive result',red,14,700,'middle')
label(945,120,'I = 2',size=14)
label(765,353,'I = 0 coefficient',align='middle')
label(530,381,'The measured I = 2 coefficient has the opposite sign.',size=14)
Path('response.svg').write_text('\n'.join(a+['</svg>'])+'\n')
