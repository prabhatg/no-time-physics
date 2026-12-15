"""Axial detunings in hopping units. Regenerated without external fonts."""
from math import pi,sin,sqrt
import numpy as np
from pathlib import Path
def samples(k):
    a=sin(k/2)**2
    w=sqrt(32*a/(16-2*a+sqrt((16-2*a)**2-64*a)))
    H=np.array([[2-2*sin(k),-1.,0,-1],[-1,2,-1,0],[0,-1,2,-1],[-1,0,-1,2]])
    return w-.5*sin(k),w+np.linalg.eigvalsh(H)[0]
blue='#005ca6'
red='#b3351c'
ink='#172e42'
S=['<svg width="880" height="450" viewBox="0 0 880 450" xmlns="http://www.w3.org/2000/svg" role="img"><title>Axial photon energy plus recoiling particle energy</title><desc>The projected band stays above zero. The full band dips below and crosses zero at wave number 1.848.</desc><rect width="880" height="450" fill="#f9fbfe"/><g font-family="sans-serif">']
def label(x,y,t,c=ink,f=16,anchor='start',weight='normal'):
    S.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{f}" font-weight="{weight}" text-anchor="{anchor}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c,stroke=1):
    S.append(f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{c}" stroke-width="{stroke}"/>')
def pos(k,y):
    return 80+755*k/pi,330-210*y
label(36,38,'Energy balance for emission along one axis',ink,24,weight='bold')
label(36,66,'Photon plus recoil, relative to the bare crossing   ·   units of J',ink,16)
for h in [-.25,0,.25,.5,.75,1]:
    y=pos(0,h)[1]
    line(80,y,835,y,ink if h==0 else '#cdd9e3',1.5 if h==0 else 1)
    label(68,y+5,str(h),anchor='end',f=14)
for i,t in enumerate(['0','π/4','π/2','3π/4','π']):
    label(pos(i*pi/4,0)[0],409,t,anchor='middle')
label(455,436,'Photon wave number  ·  radians per link',anchor='middle')
rows=[(k,samples(k)) for k in np.linspace(0,pi,501)]
for i,c in enumerate((blue,red)):
    pts=' '.join('%.2f,%.2f'%pos(k,p[i]) for k,p in rows)
    S.append(f'<polyline fill="none" stroke="{c}" stroke-linejoin="round" stroke-width="3.3" points="{pts}"/>')
k0=1.84779419486
assert abs(samples(k0)[1])<1e-10
x,y=pos(k0,0)
S.append(f'<circle cx="{x:.2f}" cy="{y}" r="6" fill="{red}"/>')
line(x+5,y+5,x+30,y+26,red,1.5)
label(x+35,y+33,'k = 1.84779',red,16,weight='bold')
for i,t in enumerate(['Uniform orbital only','Full four-site orbital']):
    c=(blue,red)[i]
    line(105,145+33*i,139,145+33*i,c,4)
    label(149,151+33*i,t,c,17,weight='bold')
S.append('</g></svg>')
Path('recoil.svg').write_text('\n'.join(S)+'\n')
