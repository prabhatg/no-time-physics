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
from math import sqrt,exp,pi,cos,sin

label(25,36,'LAW-0389     /     What would reveal a continuous mass band?',22,ink,700)
for x,name,sub in [(25,'01   Source geometry','Equal springs on a four-way merger'),(386,'02   Point-force signal','Spring minus pair in parts per million'),(755,'03   Ruler under drift','Later baseline within 3% of truth')]:
    label(x,82,name,18,ink,700)
    label(x,107,sub,14,muted)
for x in [365,735]:line(x,63,x,404)
for i in range(16):
    x=37+i*19;xp=65.5+(i//4)*76
    line(x,157,xp,247,grid,2)
    if i%4==0:line(xp,247,179.5,335,blue,2)
for i in range(16):dot(37+i*19,157,teal)
for i in range(4):dot(65.5+i*76,247,blue)
dot(179.5,335,blue)
for x,y,t in [(180,141,'16 leaves'),(180,232,'4 groups'),(180,362,'1 root')]:label(x,y,t,14,ink,600,'middle')
label(25,399,'A shared leaf drive sees the massive band.',13,teal,700)
label(25,419,'A uniform drive on the full tree misses it.',13,muted)
X=lambda t:440+265*t/20
Y=lambda t:334-t*.153
for t in [0,500,1000]:
    line(440,Y(t),705,Y(t),grid)
    label(432,Y(t)+4,str(t),13,muted,400,'end')
for t in [0,5,10,15,20]:label(X(t),360,str(t),13,muted,400,'middle')
# Display curve from a separate midpoint quadrature
u,v,w=.562002588989,1.57077962955,.565813461845
def gap(t):
    def f(s):return (1+sqrt(s)*t)*exp(-sqrt(s)*t)
    return 1.e6*(sum(2*sin(x)**2/(3*500*(1.25-cos(x)))*f(1.25-cos(x)) for x in [(j+.5)*pi/500 for j in range(500)])-(w*f(u)+(1-w)*f(v))/3)
y0=Y(0)
for j in range(1,201):
    y=Y(gap(j/10))
    line(X((j-1)/10),y0,X(j/10),y,blue,3)
    y0=y
dot(X(5.72457),Y(1073),red)
label(X(5.72457)+10,Y(1073)-6,'1,073 ppm',13,red,700)
label(573,386,'Separation r / L',14,ink,400,'middle')
label(386,415,'Maximum at 5.725 L for fixed relative noise',13,red,700)
rr=[l.split() for l in open('records.log')]
for j,e in enumerate([26,28,30,32]):
    good=next(int(l[l.index('hits')+1])/1000 for l in rr if l[:3]==['2',str(e),'0.6'])
    drift=next(int(l[l.index('hits')+1])/1000 for l in rr if l[:2]==['fork',str(e)])
    y=156+54*j
    label(755,y+6,'2^'+str(e),13,muted)
    for v,c,off in [(good,blue,-7),(drift,teal,10)]:
        line(802,y+off,993,y+off,grid,10)
        line(802,y+off,802+1.91*v,y+off,c,10)
        label(1002,y+off+4,'%.1f%%'%v,12,ink,600)
label(755,376,'Power host',13,blue,700)
label(863,376,'Drift with triple records',13,teal,700)
label(755,402,'With pairs alone, drift gives zero successes',13,red,700)
label(755,420,'at every budget. 100,000 trials per cell.',13,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
