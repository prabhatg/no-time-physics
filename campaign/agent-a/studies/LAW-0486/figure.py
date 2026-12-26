"""Deterministic SVG from the frozen parameters and Fig. 3a intercept."""
import csv
from pathlib import Path
with open('inputs.csv') as f:
    a,se,*_=map(float,next(csv.DictReader(f)).values())
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 330" width="900" height="330"><rect width="900" height="330" fill="#f5f7fa"/>']
def text(x,y,label,size=15,c='#142c40',weight=400):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}">{label}</text>')
def line(x,y,d,e,c,w=1):
    s.append(f'<path d="M {x} {y} L {d} {e}" stroke="{c}" stroke-width="{w}"/>')
text(28,36,'When one laser drives two clocks',23,weight=700)
text(28,64,'Ramsey parity contrast   /   cosine amplitude on a ±1 scale',16)
X=lambda p:265+1100*p
for i in range(6):
    x=X(i/10)
    line(x,87,x,251,'#c9d2dc')
    text(x-12,272,'%.1f'%(i/10),13)
for y,label,u,c in [(110,'Compulsory reset cap',.125,'#b14d22'),(167,'Al⁺ fit at zero duration',a,'#006957'),(224,'Ideal shared phase',.5,'#29538d')]:
    text(28,y+5,label,16,c,600)
    x=X(u)
    if u==a:
        l,r=X(a-se),X(a+se)
        line(l,y,r,y,c,3)
        for i in [l,r]: line(i,y-8,i,y+8,c,2)
    else: line(X(0),y,x,y,c,4)
    s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
    text(x+(54 if a==u else 12),y+6,'%.3f'%u,15,c,600)
text(28,309,'Clements et al., Fig. 3a  •  ±1 fit error  •  Extrapolation assumes a decay model and representative sampling.',14)
Path('contrast.svg').write_text('\n'.join(s+['</svg>'])+'\n')
