"""Render LAW-0347 chart directly from the clean numerical records, no plotting packages."""
from pathlib import Path
from html import escape
from math import log2
base=Path(__file__).resolve().parent
study=base.parent/'studies'/'LAW-0347'
o=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="590" viewBox="0 0 1100 590" role="img" aria-label="No order setting reaches the dimension gate. The gravity spectral excess becomes negative.">','<rect width="1100" height="590" fill="#fafaf8"/>']
ink='#112f44';mid='#476073';teal='#08766b';red='#b73a26';gray='#d5dfe0'
def text(x,y,s,z=16,c=ink,w=400,a='start'):
    o.append(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{c}" font-family="Arial,sans-serif" text-anchor="{a}">{escape(s)}</text>')
def line(x,y,u,v,c=gray,w=1):
    o.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    o.append(f'<circle cx="{x}" cy="{y}" r="5.2" stroke="white" stroke-width="1" fill="{c}"/>')
text(34,38,"LAW-0347    /    TESTS OF A GROWING CAUSAL ORDER",15,teal,700)
text(33,83,"Two independent requirements fail",32,ink,700)
line(34,105,1060,105)
text(34,145,"Can the order look four-dimensional?",21,ink,700)
text(34,172,"Mean absolute dimension error   ·   pass at 0.5 or below",15,mid)
text(587,145,"Can the response have positive weights?",21,ink,700)
text(587,172,"Excess over the massless pole   ·   must stay at or above 0",15,mid)
X=lambda x:163+x*111
o.append('<rect x="163" y="210" width="55.5" height="258" fill="#def1e9"/>')
for x in [0,.5,1,2,3]:
    line(X(x),210,X(x),469,teal if x==.5 else gray)
    text(X(x),200,str(x),13,mid,400,'middle')
names={'P':'Percolation','O':'Originary','G':'Factorial'}
for i,row in enumerate((study/'growth.log').read_text().splitlines()[2:18]):
    a=row.split();y=228+i//2*32
    if i%2==0:
        text(34,y+5,names[a[0]]+' '+a[1].lstrip('0'),14)
        line(158,y,496,y)
    if a[3]=='0':
        text(225,y-4,'no usable sample at 256',12,mid)
        continue
    dot(X(float(a[6])),y+(5 if i%2 else -5),ink if i%2 else '#c87119')
dot(39,498,'#c87119');text(51,503,'256 births',14)
dot(165,498,ink);text(177,503,'512 births',14)
text(34,543,"48 preparations per setting. Only usable intervals contribute.",14,mid)
text(34,565,"Flat 4D diamonds are the reference geometry.",14,mid)
X=lambda x:649+(log2(x)+4)*38
Y=lambda y:255-296*y
for v in [.2,0,-.2,-.4,-.6]:
    line(638,Y(v),1039,Y(v),teal if v==0 else gray,2 if v==0 else 1)
    text(625,Y(v)+5,str(v),14,mid,400,'end')
from fractions import Fraction
rows=(study/'spectrum.log').read_text().split('minimum normalized slow excess if feasible')[1].strip().splitlines()
for i,row in enumerate(rows[:7]):
    a,x=row.split()[:2];v=float(x);p=X(float(Fraction(a)))
    line(p,Y(0),p,Y(v),ink if v>0 else red,3)
    dot(p,Y(v),ink if v>0 else red)
    text(p,488,a,13,mid,400,'middle')
text(824,511,'Dimensionless squared momentum a',14,mid,400,'middle')
text(1012,429,'−0.660',16,red,700,'end')
text(587,543,'Each point compares G(a) with G(2a). Constant local terms cancel.',14,mid)
text(587,565,'A positive spectral completion fails at a = 16 and 64.',14,mid)
o.append('</svg>')
(base/'LAW-0347.svg').write_text('\n'.join(o)+'\n')
