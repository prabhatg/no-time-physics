"""Profiles and charge-preserving neutral readout. No graphics package required."""
from pathlib import Path
from states import *
from math import log10
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="442" viewBox="0 0 1040 442">',
     '<rect width="1040" height="442" fill="#f6f7f8"/>']
ink='#142e42'
teal='#007968'
red='#b34122'
def text(x,y,msg,size=16,color=ink,anchor='start',weight=400):
    svg.append(f'<text font-family="DejaVu Sans, sans-serif" font-size="{size}" font-weight="{weight}" x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}">{msg}</text>')
def line(x,y,X,Y,c='#ced8de',w=1):
    svg.append(f'<path d="M{x} {y} L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
text(42,42,'Same charge, different interiors',23,ink,'start',700)
text(42,72,'Neutral amplitude at charge 3,000',16)
text(554,42,'How easily does A decay?',23,ink,'start',700)
text(554,72,'Cold escape exponent at the illustrative scales',16)
for i in range(5):
    y=338-52*i
    line(78,y,472,y)
    text(64,y+6,f'{i/2:g}',15,ink,'end')
for i in range(5):
    x=78+i*98
    text(x,368,str(3*i),15,ink,'middle')
text(274,405,'Radius in inverse mass units',16,ink,'middle')
for k,c in [('B',teal),('C','#7561a8'),('A',red)]:
    r,u,z,_,_=state(3000,k,.05,32)
    pts=' '.join(f'{78+x*392/12:.1f},{338-104*v:.1f}' for x,v in zip(r[:240],z[:240]/r[:240]))
    svg.append(f'<polyline stroke="{c}" stroke-width="4" fill="none" points="{pts}"/>')
text(260,136,'B  ordered',16,teal,'start',700)
text(95,243,'C  saddle',16,'#7561a8','start',700)
text(295,321,'A  unordered',16,red,'start',700)
def yval(n):return round(348-49*(log10(n)-1),2)
for i in range(1,6):
    y=yval(10**i)
    line(625,y,1003,y)
    text(614,y+5,f'{10**i:,}',14,ink,'end')
rows=[x.split() for x in Path('edge.log').read_text().splitlines() if 'exponent' in x]
for i,j in enumerate([0,1,4,7]):
    x=672+93*i
    row=rows[j]
    v=float(row[-6])
    y=yval(v)
    c=teal if v>95.36 else red
    line(x,348,x,y,c,16)
    text(x,round(y-11 if i!=3 else y-30,2),f'{v:,.0f}',15,c,'middle',700)
    text(x,373,f'{int(row[0]):,}',15,ink,'middle')
line(625,yval(95.36),1003,yval(95.36),ink,1.5)
text(817,403,'Normalized charge',16,ink,'middle')
text(817,428,'Horizontal line = one expected decay in 13.8 Gyr',14,ink,'middle')
Path('memory.svg').write_text('\n'.join(svg+['</svg>'])+'\n')
