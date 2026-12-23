"""Vector summary from the numerical output. Deliberately separate clock and bench."""
from pathlib import Path
from math import log
lines=Path('mass.log').read_text().splitlines()
A=[list(map(float,l.split()[-8:])) for l in lines if l.startswith('r/R ')][:4]
B=[list(map(float,l.split()[-5:])) for l in Path('bench.log').read_text().splitlines() if l.startswith('lambda ')]
assert len(A)==4 and len(B)==2 and [a[0] for a in A]==[1,2,4,7]
ink='#172e49'
teal='#006c6a'
rust='#ae4227'
grid='#d2dee7'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="990" height="392" viewBox="0 0 990 392" font-family="DejaVu Sans,sans-serif"><rect width="990" height="392" fill="#f7fafc"/>']
def text(x,y,s,size=14,col=ink,align='start',bold=400):
    out.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{col}" font-size="{size}" font-weight="{bold}" text-anchor="{align}">{s}</text>')
def line(x,y,u,v,c=grid,w=1):
    out.append(f'<path d="M{x:.3f} {y:.3f} L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,col):
    out.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="5" fill="{col}"/>')
text(25,33,'A    A mass that follows curvature',19,bold=700)
text(25,62,'Rest energy relative to its surface calibration')
text(515,33,'B    A bench test of the sharing rule',19,bold=700)
text(515,62,'Fraction assigned to the most loaded channel')
line(492,16,492,370)
x=lambda r:80+58*(r-1)
y=lambda a:310-196*a
for i in range(5):
    line(80,y(i/4),428,y(i/4))
    text(69,y(i/4)+5,f'{i/4:.2f}',13,ink,'end')
line(80,114,428,114,teal,2)
text(428,102,'Constant mass',14,teal,'end')
for j in range(120):
    r=1+j/20
    line(x(r),y(r**(-1.5)),x(r+.05),y((r+.05)**(-1.5)),rust,2.8)
for r,*_,v,vel,b in A:
    dot(x(r),y(v),rust)
    text(x(r),331,str(int(r)),14,ink,'middle')
    if r>1:text(x(r)+13,y(v)-18,f'{v:.3f}',14,rust,'middle')
text(254,365,'Radius in Earth radii',15,ink,'middle')
for j,(v,name,col) in enumerate([(B[0][1],'Inverse shares',teal),(B[1][1],'Quartic rival',rust)]):
    z=144+90*j
    text(517,z-19,name,15,col,bold=700)
    x0=lambda p:544+390*(p-.42)/.10
    line(x0(v-.005),z,x0(v+.005),z,col,6)
    dot(x0(v),z,col)
    text(x0(v),z-19,f'{v:.4f}',15,col,'middle')
for i in range(6):
    a=.42+.02*i
    line(x0(a),277,x0(a),285,ink)
    text(x0(a),305,f'{a:.2f}',13,ink,'middle')
line(544,277,934,277,ink)
line(x0(.476854),157,x0(.476854),277,ink,1.5)
text(515,339,'Vertical line shows the decision threshold.')
text(515,364,'Bars show the assumed limit on bias.')
Path('response.svg').write_text('\n'.join(out+['</svg>'])+'\n')
