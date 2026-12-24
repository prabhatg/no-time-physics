"""SVG of the exact two-use score and the finite upper bound."""
from math import sqrt,log,log10
from pathlib import Path
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 410" font-family="system-ui,sans-serif" fill="#13324a">',
   '<rect width="920" height="410" rx="14" fill="#f7fafc"/>']
def text(x,y,s,size=15,c='#13324a',anchor='start'):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
def line(x,y,u,v,c='#d5e1e8',w=1):
    o.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
text(30,39,'How long can the 70% score survive?',24)
text(30,66,'A ceiling on jointly accessible slots, with arbitrary correlations between them',16)
X=lambda n:90+log10(n)/6*783
Y=lambda p:323-(p-.65)*611
for p in [2/3,.7,.8,.9,1]:
    line(90,Y(p),873,Y(p))
    text(79,Y(p)+5,'2/3' if p==2/3 else str(round(p*100))+'%',14,anchor='end')
for i,t in enumerate(['1','10','100','1,000','10,000','100,000','1M']):
    line(X(10**i),109,X(10**i),323)
    text(X(10**i),345,t,14,anchor='middle')
K=4*(sqrt(2*log(4))+2*sqrt(2*log(3)))
pts=[(X(10**(j/100)),Y(min(1,(2+K/10**(j/200))/3))) for j in range(601)]
o.append('<polyline fill="none" stroke="#056659" stroke-width="3.5" points="'+' '.join('%.2f,%.2f'%p for p in pts)+'"/>')
line(90,Y(2/3),873,Y(2/3),'#42556d',2)
line(X(2),Y(.7),X(34295),Y(.7),'#ac4d20',2)
for n in (2,34295):o.append(f'<circle cx="{X(n)}" cy="{Y(.7)}" r="5.5" fill="#ac4d20"/>')
text(125,272,'Two-slot example',15,'#ac4d20')
text(440,147,'Upper bound',16,'#056659')
text(634,239,'Below 70% from',15,'#ac4d20')
text(634,260,'34,295 slots',15,'#ac4d20')
text(460,383,'Number of slots (log scale)',16,anchor='middle')
Path('limits.svg').write_text('\n'.join(o+['</svg>'])+'\n')
