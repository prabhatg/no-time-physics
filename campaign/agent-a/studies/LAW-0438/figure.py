from pathlib import Path
from math import log10
from test import A,r1,r2,near,a,R,L
items=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="405" viewBox="0 0 900 405"><rect width="100%" height="100%" fill="#f7f8f8"/><g font-family="DejaVu Sans, sans-serif" fill="#18354a">']
def label(x,y,t,size=15,b=False,anchor='start'):
    items.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if b else 400}">{t}</text>')
def line(x,y,u,v,col,wd=1):
    items.append(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{wd}"/>')
label(36,39,'A lagging field would brake the denser sphere more strongly',23,True)
label(36,69,'Differential acceleration along Solar motion, in units of 10⁻¹³ m/s²',17)
xx=lambda v: 277+v*133
for v in range(5):
    line(xx(v),98,xx(v),313,'#d7dfe3')
    label(xx(v),333,str(v),14,False,'middle')
d=A*(r2*near(a,R,L)-r1*near(0,R,L))*1e13
for y,v,col,name,value in [(121,.088,'#496175','Published limit¹','0.088'),(176,2,'#34736d','Decision threshold','2.00'),(231,d,'#b94125','Spherical model',f'{d:.3f}'),(286,4,'#496175','Design target','4.00')]:
    line(xx(0),y,xx(v),y,col,12)
    label(36,y+6,name,17,True)
    label(xx(v)+10,y+6,value,16,True)
label(36,368,'¹ Schlamminger et al. (2008), space-fixed 95% limit. Transferring it to the proposed',15)
label(36,389,'spheres requires the actual torque and geometry. No new data were collected.',15)
Path('drag.svg').write_text(''.join(items)+'</g></svg>\n')
