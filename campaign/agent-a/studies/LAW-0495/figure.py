"""Rebuild data and counterexample panels with the standard library."""
from math import log10
from score import value,orbit,me,q
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from echo import delta,f,T,Tc
ink,gray,green,red,grid='#112f46','#43596b','#00766b','#aa341d','#ccd7d6'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1130" height="488" font-family="DejaVu Sans,sans-serif"><title>LEP energy budget and a proposed phase test</title><rect width="1130" height="488" fill="#f8faf8"/>']
def line(x,y,u,v,color=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{color}" stroke-width="{w}"/>')
def label(x,y,s,size=14,color=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{color}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def curve(vals,color):
    pts=' '.join('%.3f,%.3f'%pt for pt in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="3"/>')
def dot(x,y,col):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="4.5" fill="{col}"/>')
line(550,20,550,464)
label(33,40,'01   Energy needed per LEP turn',22,b=700)
label(33,70,'GeV per charge, logarithmic scale',16,gray)
X=lambda E:85+409*(E-78)/15
Y=lambda p:359-90*log10(p)
for tick in [1,10,100,1000]:
    line(85,Y(tick),494,Y(tick));label(74,Y(tick)+5,tick,a='end')
for E in (78,80,85,90,91,93):
    label(X(E),383,E,a='middle')
for i,col in [(-2,red),(-1,green)]:
    vals=[]
    for j in range(151):
        E=78+j/10
        v=orbit(me,E*1e9/me,value('bend'))[i]/1e9
        vals.append((X(E),Y(v)))
        if E in (80,91):dot(X(E),Y(v),col)
    curve(vals,col)
label(97,126,'Full memory at one radian',14,red,b=700)
line(85,Y(value('rf')),494,Y(value('rf')),ink,2)
label(94,298,'Record RF drive, 3.666 GeV',14,ink,b=700)
label(96,329,'Electromagnetic loss',14,green,b=700)
label(288,409,'Beam energy (GeV)',16,a='middle',b=700)
label(33,442,'Dots mark evaluated energies of the six calibration fills.',14,gray)
label(33,465,'Both curves assume steady motion in the bends.',14,gray)
label(586,40,'02   Two paths with the same endpoints',21,b=700)
label(586,70,'Predicted additional phase of A minus B (mrad)',16,gray)
X=lambda k:643+431*k/7
Y=lambda p:359-270*(p+.4)/2.4
for n in [0,.5,1,1.5,2]:
    line(643,Y(n),1074,Y(n),ink if not n else grid)
    label(633,Y(n)+5,'%g'%n,a='end')
for n in range(8):label(X(n),383,n,a='middle')
vals=[]
for j in range(1,351):
    k=j/50
    d=delta(k)*1e3*T*f/Tc
    vals.append((X(k),Y(d)))
    if k in (.5,2):dot(X(k),Y(d),green)
curve(vals,green)
label(744,296,'Changes sign near 1.003',14,gray)
line(740,292,X(1.003),Y(0),gray)
label(858,409,'Dwell scale / long memory time',16,a='middle',b=700)
label(586,442,'Exploratory model with a one-microsecond tail.',14,gray)
label(586,465,'Both paths use the same five turns in a different schedule.',14,gray)
open('history.svg','w').write('\n'.join(z+['</svg>'])+'\n')
import csv
from math import sqrt,pi,exp,expm1
from score import c
z=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="494" font-family="DejaVu Sans,sans-serif"><title>Xu cesium contrast and conditional ceilings</title><rect width="920" height="494" fill="#f8faf8"/>']
label(32,39,'How much phase can independent records preserve?',22,b=700)
label(32,68,'Cesium fringe contrast, Xu et al. Fig. 2B  ·  44 estimates and marginal errors',15,gray)
X=lambda t:78+798*t/16
Y=lambda v:397-289*v
for i in range(6):
    y=i/5
    line(78,Y(y),876,Y(y))
    label(65,Y(y)+5,'%.1f'%y,a='end')
for i in range(0,17,2):label(X(i),421,i,a='middle')
t=5.391247e-44
r=-expm1(-9.8*6.37e6/c**2)
A=r*(1-r)*(2.207e-25*c*c*2*pi/6.62607015e-34)**2*t
for fn,col in [(lambda x:1/(1+A*x),red),(lambda x:min(1/sqrt(1+2*A*x),.798/sqrt(2*A*x) if x else 1),ink)]:
    curve([(X(i/50),Y(fn(i/50))) for i in range(801)],col)
for row in list(csv.reader(open('Xu2b.csv')))[1:]:
    a,ms,v,s=map(float,row)
    x=X(ms*.001)
    line(x,Y(v-s),x,Y(v+s),green,1.6)
    z.append(f'<circle cx="{x:.3f}" cy="{Y(v):.3f}" r="3.6" fill="{green}" fill-opacity=".80"/>')
label(866,133,'Independent arms',15,red,'end',700)
label(866,160,'Joint phase response',15,ink,'end',700)
label(866,187,'Measured contrasts',15,green,'end',700)
label(464,448,'Hold time (s)',16,a='middle',b=700)
label(32,478,'Both curves assume the local phase slope is learned solely from independent binary events.',14,gray)
open('contrast.svg','w').write('\n'.join(z+['</svg>'])+'\n')
