"""Deterministic vector figure from the archived numerical results."""
from pathlib import Path
import re
r=Path('corrected.log').read_text().splitlines()
b=Path('bounds.log').read_text().splitlines()
def col(key):return next(line for line in r if line.startswith(key)).split()
lo,mid,hi=map(float,col('x 0')[-3:])
data=float(col('x inferred')[-2])
floor=int(b[1].split()[-1])/1e6
midq=int(next(x for x in b if '5.139744' in x).split()[-1])/1e6
navy='#102d44';blue='#075f92';red='#b34a30';gray='#496577';green='#007866'
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="548" viewBox="0 0 1040 548" role="img"><title>LAW-0410. The mass statistic and the independent mixing obstruction.</title><rect width="1040" height="548" fill="#f8fbfc"/>']
def text(a,b,s,k=17,c=navy,w=400,anchor='start'):
    v.append(f'<text x="{a}" y="{b}" font-size="{k}" font-weight="{w}" fill="{c}" text-anchor="{anchor}" font-family="DejaVu Sans,sans-serif">{s}</text>')
def line(a,b,d,f,c=gray,w=1):
    v.append(f'<path d="M{a} {b} L{d} {f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    v.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>')
def axis(y,m,s,k):
    for i in range(6):
        a=290+130*i
        line(a,y-98,a,y,'#cfdae1')
        text(a,y+22,f'{m+i*s:.{k}f}',15,gray,400,'middle')
    line(290,y,940,y)
text(38,48,'Two tests of one Higgs mixing angle',29,navy,700)
text(38,92,'1   Mass ratio from the corrected trace equation',21,navy,650)
axis(221,.008,.0016,4)
X=lambda x:round(290+650*(x-.008)/.008,2)
line(X(lo),146,X(hi),146,blue,7);dot(X(mid),146,navy)
text(38,152,'Portal, central 95%',17,blue)
text(38,201,'Charged inputs',17,green)
line(X(data-.000180),195,X(data+.000180),195,green,7);dot(X(data),195,green)
text(1001,151,f'{mid:.4f}',15,blue,600,'end')
text(1001,200,f'{data:.4f}',15,green,600,'end')
text(38,284,'2   Mixing with the third quark family, even if the angle is free',21,navy,650)
axis(424,0,.03,2)
X=lambda x:round(290+650*x/.15,2)
text(38,352,'Charged inputs',17,green)
text(38,403,'Required minimum',17,red)
q=(.045493**2+.00401988**2)**.5
line(X(q-.0023),346,X(q+.0023),346,green,7);dot(X(q),346,green)
line(X(floor),397,X(.15),397,red,5)
line(X(floor),385,X(floor),409,red,4)
text(X(floor)-10,390,f'{floor:.4f}',15,red,700,'end')
text(38,494,'Top panel uses a one-error bar at the nominal scale for the charged input. Bottom panel shows the',16,gray)
text(38,519,'approximate five-error data range and a conservative necessary lower limit across all matching scales tested.',16,gray)
Path('results.svg').write_text('\n'.join(v+['</svg>'])+'\n')
