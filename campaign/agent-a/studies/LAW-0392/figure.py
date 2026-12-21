"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="438" viewBox="0 0 1100 438"><rect width="1100" height="438" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
from math import sqrt,pi,sin
label(25,37,'LAW-0392    /    What a homogeneous heating rate leaves open',23,ink,700)
for x,name,sub in [(25,'01   Same pole and springs','Band weight relative to massless pole'),(386,'02   Same pressure and heat','Energy ripple after ballistic streaming'),(751,'03   Same Leo T width','95% ceiling on f kH in GeV³, v = 0')]:
    label(x,82,name,18,ink,700)
    label(x,106,sub,14,muted)
for x in [367,730]:line(x,63,x,414)
data=[l.split() for l in Path('stress.log').read_text().splitlines() if 'G(2) 128' in l]
for i,(row,t) in enumerate(zip([data[0],data[-1]],['Unit inertia','Two layers changed'])):
    v=float(row[-3]);y=170+i*99
    label(27,y-14,t,15,ink,600)
    s.append(f'<rect x="27" y="{y}" width="{v*555:.3f}" height="30" fill="{[blue,teal][i]}"/>')
    label(36+v*555,y+21,['1/3','19/45'][i],15,ink,700)
for i in range(6):
    x=27+55.5*i
    line(x,317,x,323)
    label(x,340,'%.1f'%(i/10),12,muted,400,'middle')
line(27,317,304.5,317)
for v in [0,.5,1]:
    y=290-v*147
    line(419,y,698,y,grid if v else muted)
    label(409,y+4,str(v),12,muted,400,'end')
for i in range(3):
    col=[blue,red,teal][i]
    def sinc(x):return sin(x)/x if x else 1
    for j in range(201):
        t=2*pi*j/200
        v=[sinc(t/sqrt(3)),(2+sinc(t))/3,(1+sinc(t*sqrt(2/3)))/2][i]
        x,y=419+279*j/200,290-147*v
        if j:line(l,k,x,y,col,2.3)
        l,k=x,y
    dot(x,y,col)
    label(x+10,y+4,'ABC'[i],13,col,700)
for j,t in enumerate(['0','π','2π']):label(419+139.5*j,341,t,14,muted,400,'middle')
label(550,361,'Wave number × travel time (c = 1)',12,muted,400,'middle')
for i in range(5):
    x=776+i*65
    line(x,142,x,320)
    label(x,341,['10⁻⁵³','10⁻⁵²','10⁻⁵¹','10⁻⁵⁰','10⁻⁴⁹'][i],13,muted,400,'middle')
for y,v,t,col in [(196,3.67815e-53,'Printed units   3.68 × 10⁻⁵³',red),(282,2.29572e-50,'Corrected   2.30 × 10⁻⁵⁰',teal)]:
    label(783,y-18,t,15,col,700)
    x=776+65*(log10(v)+53)
    line(776,y,x,y,col,3)
    dot(x,y,col)
for x,a,b in [(25,'Source normalization is fixed.','The order leaves the inertias free.'),(386,'Only A reverses the ripple at 2π.','All three agree at zero wave number.'),(751,'One erg equals 624.15 GeV.','Assumes steady, mixed warm gas.')]:
    label(x,387,a,14,ink,700)
    label(x,410,b,14,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
