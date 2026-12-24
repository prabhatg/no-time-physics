"""Self-contained SVG generated from the exact conditional formulas."""
from pathlib import Path
from math import pi,cos,sin
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 946 404" font-family="system-ui,sans-serif" fill="#16354b">',
   '<rect width="946" height="404" rx="14" fill="#f8fafb"/>']
def label(x,y,s,size=14,c='#16354b',anchor='start'):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c='#dce5ea',w=1):
    o.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def point(x,y,c,r=5):
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
a='#02766c';b='#b14d1e'
label(26,34,'A second statistic detects what the original test misses',24)
label(27,62,'Exact optima with fixed references and consistent removal of any subset of slots',16)
Y=lambda p:302-(p-2/3)*585
X=lambda n:89+70*(n-1)
for p,t in [(1,'100%'),(.9,'90%'),(.8,'80%'),(2/3,'2/3')]:
    line(78,Y(p),598,Y(p))
    label(67,Y(p)+4,t,13,anchor='end')
for n in range(1,9):
    label(X(n),328,str(n),14,anchor='middle')
    y=Y((4*n-1)/(6*n-3))
    if n>1:line(X(n-1),prev,X(n),y,a,2.5)
    point(X(n),y,a)
    prev=y
line(X(2),Y(2/3),X(8),Y(2/3),b,3)
for i in range(2,9): point(X(i),Y(2/3),b,4)
label(X(3),Y(11/15)-14,'11/15',14,a,anchor='middle')
label(325,354,'Jointly controlled slots',15,anchor='middle')
label(265,141,'Majority test',17,a)
label(265,162,'Flag a site in the majority',14)
label(265,201,'Original test',17,b)
label(265,222,'Flag the successor of the sole 1',14)
line(632,87,632,350)
label(782,109,'Three slots',19,anchor='middle')
label(782,136,'Same majority score',15,anchor='middle')
label(782,156,'Different response geometry',15,anchor='middle')
for i in range(6):
    f=lambda j:(708+47*cos(j*pi/3),230+47*sin(j*pi/3))
    for j in [i+1,i+2]:line(*f(i),*f(j),a,1.8)
for i in range(6):point(*f(i),a,4)
for i in range(3):
    g=lambda j:(855+44*cos((2*j-.5)*pi/3),232+44*sin((2*j-.5)*pi/3))
    line(*g(i),*g(i+1),b,2)
for i in range(3):point(*g(i),b)
label(708,307,'Six mixed rows',13,anchor='middle')
label(855,307,'Three mixed rows',13,anchor='middle')
label(782,333,'Threshold graphs at 0.80 radians',13,anchor='middle')
label(25,387,'Calculated probability laws. Conditional tests require incoming flags to be fixed before each local choice.',13)
Path('results.svg').write_text('\n'.join(o+['</svg>'])+'\n')
