"""Theoretical forecasts. Left from propagation law, right from calculated complex responses."""
from math import exp
from pathlib import Path
navy='#143451'
teal='#006f69'
rust='#b54724'
gold='#805c00'
gray='#52677a'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="431" viewBox="0 0 1020 431"><rect width="1020" height="431" fill="#f6f8f9"/><g font-family="DejaVu Sans,sans-serif">']
def t(x,y,v,size=15,col=navy,b=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-weight="{b}" text-anchor="{anc}">{v}</text>')
def path(d,c,w):
    s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def circ(x,y,c,r=5):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}"/>')
t(28,38,'A gravitational-wave forecast and a separate laboratory test',25,navy,700)
t(28,67,'Calculated responses only. The electronic analogue tests the memory law under controlled conditions.',16,gray)
t(28,108,'Fraction of wave amplitude remaining',18,navy,700)
t(533,108,'Laboratory loss after matching at 1.59 Hz',18,navy,700)
for i in range(5):
    y=332-46*i
    for x in (74,585):path(f'M{x} {y} h379','#d4dee3',1)
    t(61,y+5,f'{.6+.1*i:.1f}',14,gray,400,'end')
    t(573,y+5,f'{.1*i:.1f}',14,gray,400,'end')
for j in range(4):t(74+j*379/3,353,j*100,14,gray,400,'middle')
for d,c in [(40,navy),(400,teal)]:
    p='M'
    for f in range(301):
        y=148+460*(1-exp(-.005759231578366124*d/40*(f/100)**1.5))
        p+=f'{74+379*f/300:.2f} {y:.2f} '
    path(p,c,3.4)
t(325,182,'40 Mpc',15,navy,700)
t(301,264,'400 Mpc',15,teal,700)
t(260,383,'Gravitational-wave frequency (Hz)',15,navy,400,'middle')
for v,c,name in [([.086453,.17779,.356439],teal,'Return memory'),([.086453,.042047,.011172],rust,'One pole'),([.086453,.187964,.108513],gold,'Two poles')]:
    pts=[(601+173*i,332-460*l) for i,l in enumerate(v)]
    path('M'+' '.join(f'{x} {y}' for x,y in pts),c,2.7)
    for x,y in pts:circ(x,y,c)
    t(930,pts[-1][1]-(24 if c==gold else 13),name,14,c,700,'end')
circ(601,332-460*.086453,navy,6)
for i,v in enumerate(['1.59','6.37','25.46']):t(601+i*173,353,v,14,gray,400,'middle')
t(770,383,'Electronic drive frequency (Hz, log spacing)',15,navy,400,'middle')
t(28,412,'LAW-0441   /   Static paths on the left. Dimensionless loss is the negative imaginary part of the modulus on the right.',14,gray)
Path('transfer.svg').write_text(''.join(s)+'</g></svg>\n')
