"""Deterministic diagram. No interpolation through the observational limit."""
from pathlib import Path
from math import log10,exp
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="532" viewBox="0 0 1040 532">','<rect width="1040" height="532" fill="#f7f8fa"/>']
def text(x,y,t,n=17,c='#132c40',bold=400,anchor='start'):
    s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans,sans-serif" font-size="{n}" font-weight="{bold}" text-anchor="{anchor}">{t}</text>')
def line(x,y,w,z,c='#c6d1d8',style=''):
    s.append(f'<path d="M{x} {y}L{w} {z}" stroke="{c}" stroke-width="1.4" {style}/>')
def dot(x,y,c):
    s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}" stroke="white" stroke-width="1.5"/>')
red='#b44624'
teal='#007467'
text(35,48,'A phase shared by six quarks changes the annual test',28,bold=700)
text(35,85,'Predicted neutron electric dipole amplitude in e cm   •   logarithmic scale',19)
def X(v):
    return 238+730*(40+log10(v))/16
for i in range(-40,-23,2):
    x=X(10.**i)
    line(x,132,x,402)
    text(x,427,'1e'+str(i),14,anchor='middle')
for j,(key,value,tag,col) in enumerate([('Imposed, six phases',2.376e-25,'2.38 × 10⁻²⁵',red),('Imposed, one phase',3.96e-26,'3.96 × 10⁻²⁶',teal),('Dynamical bound',8.2e-39,'≤ 8.2 × 10⁻³⁹',teal)]):
    y=178+91*j
    text(29,y+6,key,17,bold=700)
    line(238,y,968,y)
    x=X(value)
    dot(x,y,col)
    text(x-12 if j<2 else x+12,y-12,tag,18,col,700,'end' if j<2 else 'start')
a=X(6.8e-26)
line(a,126,a,406,red,'stroke-dasharray="5 5"')
text(a-10,122,'Published annual limit ≈ 6.8 × 10⁻²⁶',16,red,700,'end')
text(35,473,'Dynamical bound applies to direct solar sourcing with positive QCD curvature and no cancellation.',17)
text(35,502,'Central neutron transfer. The measured combination includes Hg. See the uncertainty tests in the report.',16)
Path('response.svg').write_text('\n'.join(s+['</svg>'])+'\n')
