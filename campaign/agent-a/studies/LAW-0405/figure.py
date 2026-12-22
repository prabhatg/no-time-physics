"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="457" viewBox="0 0 1160 457"><rect width="1160" height="457" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
from math import sqrt
from statistics import NormalDist
n=NormalDist()
def power(u):
    return n.cdf(1/u-n.inv_cdf(.975))+n.cdf(-1/u-n.inv_cdf(.975))
label(36,40,'One part per billion can come from the apparatus',26,ink,700)
label(36,68,'LAW-0405    /    Predictions for a finite recoil partner and a crossed measurement    /    No new atom shots',15,muted)
label(36,110,'Apparent shift with a universal action scale',17,ink,700)
label(618,110,'Power for a 1 ppb shift in four cells',17,ink,700)
def left(r):return 88+110*(r-7)
def Y(y):return 346-48*(y+2)
for i in range(-2,3):
    line(88,Y(i),528,Y(i))
    label(75,Y(i)+4,'%g'%(10**i),13,muted,400,'end')
for i in range(7,12):
    line(left(i),154,left(i),346)
    label(left(i),368,'10'+str(i).translate(str.maketrans('01789','⁰¹⁷⁸⁹')),14,muted,400,'middle')
line(88,Y(0),528,Y(0),red,1.6)
line(88,Y(2),528,Y(-2),blue,3)
for i in range(7,12):dot(left(i),Y(9-i),blue)
label(86,137,'Shift in ppb, log scale',13,muted)
label(325,237,'1 ppb at a billion to one',14,red,600)
label(308,397,'Support mass / atom mass',14,ink,600,'middle')
label(37,430,'Including the partner velocity removes the entire shift in this model.',14,blue)
def X(s):return 665+435*s/.4
def Z(p):return 346-192*p
for p in (0,.25,.5,.75,1):
    line(665,Z(p),1100,Z(p))
    label(654,Z(p)+4,'%g%%'%(100*p),12,muted,400,'end')
for i in range(5):
    x=X(i/10)
    line(x,154,x,346)
    label(x,366,'%.1f'%(i/10),13,muted,400,'middle')
line(665,Z(.9),1100,Z(.9),red,1.6)
label(1104,Z(.9)+4,'90%',12,red)
for color,fn in [(teal,lambda u:power(sqrt(u*u+.093522763**2+.1**2))),(blue,lambda u:power(2*u))]:
    for i in range(1,201):
        a=max(.00001,(i-1)/500);b=i/500
        line(X(a),Z(fn(a)),X(b),Z(fn(b)),color,2.5)
    dot(X(.2),Z(fn(.2)),color)
label(880,397,'Independent error per cell (ppb)',14,ink,600,'middle')
label(620,138,'Species mean',14,teal,600)
label(770,138,'Species × instrument interaction',14,blue,600)
label(606,430,'Species mean includes mass error and a 0.10 ppb differential floor.',14,muted)
Path('results.svg').write_text('\\n'.join(s+['</svg>'])+'\\n')
