ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Fixed-field transverse response and radiative decay tests.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import log10
from pathlib import Path
from math import hypot
label(40,42,'What survived the two tests?',25,ink,b=700)
label(40,76,'The revised interaction improves the vacuum response. A separate rule for forming neutral pairs fails on decay data.',15,gray)
line(40,97,1080,97)
line(538,120,538,450)
label(40,139,'Transverse response',20,ink,b=700)
label(40,166,'Fixed fields, zero input mass, 32 sites per axis',14,gray)
vals=[list(map(float,s.split())) for s in Path('response.log').read_text().splitlines() if s.startswith('32 0 ')]
def X(x):return 82+(x-.25)*530
def Y(y):return 354-y*2150
for t in [-.02,0,.02,.04,.06]:
    line(72,Y(t),493,Y(t),gray if t==0 else grid)
    label(65,Y(t)+5,'%g'%t,13,gray,'end')
for q in [.25,.50,.75,1.]:
    label(X(q),420,'%g'%q,13,gray,'middle')
for j,c in [(3,red),(5,teal)]:
    pts=[(X(r[2]),Y(r[j])) for r in vals]
    curve(pts,c)
    for x,y in pts:dot(x,y,c,5)
label(239,216,'Magnitude retained',14,teal,b=700)
label(154,346,'Sign projection alone',14,red,b=700)
label(275,458,'Probe momentum in units of π per step',14,gray,'middle')
label(575,139,'Free charged pairs per decay channel',20,ink,b=700)
label(575,166,'Ratio to conventional prediction, with measurement error',14,gray)
def A(u):return 600+u*335
for q in [0,.25,.5,.75,1.,1.25]:
    line(A(q),190,A(q),391,gray if q==1 else grid)
    label(A(q),420,'%g'%q,13,gray,'middle')
rows=[('Neutron, 14.1–782 keV',.00308,.00335,hypot(.00005,.00015),.00155034),('Neutron, 0.4–14 keV',.00515,.00582,hypot(.00023,.00062),.00259229),('Neutral pion, Dalitz channel',.011978,.011559,hypot(.000047,.000106),.005989)]
for j,(name,ref,obs,s,h) in enumerate(rows):
    y=231+71*j
    label(583,y-21,name,14,ink,b=600)
    dot(A(h/ref),y,red,5)
    dot(A(obs/ref),y,teal,5)
    line(A((obs-s)/ref),y,A((obs+s)/ref),y,teal,3)
    for u in [obs-s,obs+s]:line(A(u/ref),y-6,A(u/ref),y+6,teal,2)
dot(591,453,red,5)
label(603,458,'Equal split',14,red)
dot(733,453,teal,5)
label(745,458,'Measured',14,teal)
label(868,458,'1 = conventional theory',14,gray)
Path('test.svg').write_text('\n'.join(z+['</svg>'])+'\n')
