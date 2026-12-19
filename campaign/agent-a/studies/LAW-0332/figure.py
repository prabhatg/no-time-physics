"""Chart with equal log2 duration steps. Each point uses one extra cycle."""
from pathlib import Path
s=Path('doubling.log').read_text().splitlines()
base=float(next(z for z in s if z.startswith('base K')).split()[-1])
a=[base]+[float(z.split()[-2]) for z in s if z.startswith('T C Knext')]
assert len(a)==17
def label(x,y,v,size=15,color='#20313F',pos='start',weight=400):
    print(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{pos}" fill="{color}" font-weight="{weight}">{v}</text>')
def line(x,y,u,v,col='#D5E1E6',width=1):
    print(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{width}"/>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 510" font-family="sans-serif" role="img" aria-label="The upper bound on isolated stiffness first turns negative after nine cycles."><rect width="900" height="510" fill="white"/>')
label(44,42,'When do return measurements establish instability?',26,weight=700)
label(44,72,'Joint electric and color cell   ·   g = 0.1   ·   synthetic linear response',17)
label(95,110,'Upper bound on isolated stiffness',15,weight=600)
X=lambda i:95+45*i
Y=lambda v:272-140*v
for v in (1,.5,0,-.5,-1):
    line(95,Y(v),815,Y(v),'#657780' if v==0 else '#D5E1E6',1.6 if v==0 else 1)
    label(78,Y(v)+5,str(v),pos='end')
for i in range(0,17,2):label(X(i),439,i,pos='middle')
for i,v in enumerate(a):
    if i:line(X(i-1),Y(a[i-1]),X(i),Y(v),'#153D59',3)
    color='#BE4C1B' if v<0 else '#157072'
    print(f'<circle cx="{X(i)}" cy="{Y(v)}" r="5.5" fill="{color}" stroke="white"/>')
line(X(9),Y(a[9])-9,536,205,'#BE4C1B',1.5)
label(546,196,'9 cycles     −0.0078',17,'#A33712',weight=700)
label(546,218,'10 cycles   −0.2800',17,'#A33712')
label(450,470,'Number of cycle protocols, doubling the arm duration each time',16,pos='middle',weight=600)
label(450,494,'Each point uses ensemble means. A negative bound is sufficient. A positive bound is inconclusive.',14,pos='middle')
print('</svg>')
