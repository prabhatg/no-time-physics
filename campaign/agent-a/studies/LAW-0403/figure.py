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
from math import exp,expm1,sqrt
label(34,38,'What a finite record changes, and where evolution would show up',25,ink,700)
label(35,67,'LAW-0403   /   Theoretical responses and design forecasts only   /   No catalog measurements',15,muted)
label(35,109,'A finite waiting time creates an acceleration floor',17,ink,700)
label(602,109,'Redshift separates a Hubble law from a constant',17,ink,700)
def path(pts,col):
    p=' '.join('%.2f,%.2f'%(a,b) for a,b in pts)
    s.append('<polyline fill="none" stroke="'+col+'" stroke-width="3" points="'+p+'"/>')
X=lambda j:91+(j+6)*75
Y=lambda j:337-(j+3)*59
for j in [-3,-2,-1,0]:
    label(80,Y(j)+4,'%.3g'%(10**j),13,muted,400,'end')
    line(91,Y(j),541,Y(j))
for j in range(-6,1):
    label(X(j),359,['10⁻⁶','10⁻⁵','10⁻⁴','10⁻³','10⁻²','10⁻¹','1'][j+6],13,muted,400,'middle')
label(91,138,'Acceleration / transition scale',13,muted)
label(318,386,'Baryonic acceleration / transition scale',14,muted,400,'middle')
for L,col in [(2,red),(100,teal),(None,blue)]:
    pts=[]
    for i in range(241):
        j=-6+i/40
        y=10**j
        x=sqrt(y)
        v=-y/expm1(-x)
        if L:v*=-(1+exp(-2*L*x))/expm1(-(2*L-1)*x)
        pts.append((X(j),Y(log10(v))))
    path(pts,col)
for x,t,col in [(80,'Wall at 2',red),(213,'Wall at 100',teal),(368,'No wall (lock)',blue)]:
    line(x,420,x+26,420,col,4)
    label(x+34,425,t,14,col,700)
line(576,100,576,431,grid,1)
Y=lambda v:337-v*1.85
for i in range(0,101,25):
    line(652,Y(i),1115,Y(i))
    label(643,Y(i)+4,str(i)+'%',13,muted,400,'end')
label(652,138,'Power at equal baryonic acceleration (0.1 × transition scale)',13,muted)
line(652,Y(90),1115,Y(90),red,1.4)
rows=[list(map(float,l.split())) for l in Path('design.log').read_text().splitlines()[2:34]]
for i,z in enumerate([.1,.5,1,2]):
    x=709+116*i
    for j,se in enumerate([.05,.1]):
        value=next(r[6] for r in rows if r[0]==z and r[1]==.1 and r[2]==se)
        color=[blue,teal][j]
        left=x-30+32*j
        s.append(f'<rect x="{left}" y="{Y(100*value):.2f}" width="28" height="{185*value:.2f}" fill="{color}"/>')
    label(x,359,str(z),13,muted,400,'middle')
label(883,386,'Redshift',14,muted,400,'middle')
for x,t,color in [(636,'0.05 log speed SE',blue),(806,'0.10 log speed SE',teal),(980,'90% target',red)]:
    line(x,420,x+20,420,color,4)
    label(x+26,425,t,14,color,700)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
