"""Deterministic SVG of the two normalized mechanical loads."""
from pathlib import Path
from xml.sax.saxutils import escape
out=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="490" viewBox="0 0 980 490" role="img" aria-labelledby="title"><title id="title">Two models match the static and driven load, yet fall on opposite sides of the conjecture.</title><rect width="980" height="490" fill="#f6f8fa"/>']
def label(x,y,s,n=15,col='#18334b',anchor='start',w=400):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" text-anchor="{anchor}" font-weight="{w}" fill="{col}">{escape(s)}</text>')
def line(x,y,u,v,col='#d1dde3',width=1):
    out.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="{width}"/>')
colors=['#00736e','#bd4926']
V=(299792458/4000)**2
def load(x,i):
    r=[-997000/2003,250][::1-2*i]
    b=1/(1+.001*((1-x)+V/16*(1/(V-1)-x/(V-x))))
    return 2-x-b+sum(1-1/(1+.001*(t*(1-x)-a*x)) for t,a in zip([600,12000],r))
def X(x):return 78+492*x
def Y(y):return 382-108*y
label(36,44,'Same calibration, different acoustic response',27,w=700)
label(36,74,'Two passive media with the same driven spin signal. Curves are calculated, not measured.',16)
label(78,112,'Normalized mechanical load',16,w=700)
for i in range(5):
    y=i/2
    line(78,Y(y),570,Y(y))
    label(62,Y(y)+5,f'{y:g}',anchor='end')
    label(X(i/4),410,f'{i/4:g}',anchor='middle')
line(X(.5),125,X(.5),382,'#8096a4')
for i,color in enumerate(colors):
    path=' '.join(f'{X(j/500):.3f},{Y(load(j/500,i)):.3f}' for j in range(501))
    out.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="3"/>')
    for x in [0,.5,1]:
        out.append(f'<circle cx="{X(x)}" cy="{Y(load(x,i)):.3f}" r="5" fill="{color if x==.5 else "#18334b"}"/>')
    label(338 if i==0 else 256,Y(load(.5,i))+(-7 if i==0 else 20),f'{load(.5,i):.4f}',15,color,w=700)
label(324,447,'Squared frequency ratio  Y = (ω / sq)²',16,anchor='middle')
label(630,112,'Product / proposed floor',16,w=700)
for i,(v,name) in enumerate(zip([.7015133,2.0960917],['Direct','Crossed'])):
    y=198+102*i
    label(630,y-12,name,16,colors[i],w=700)
    out.append(f'<rect x="630" y="{y}" width="{v*112}" height="28" rx="3" fill="{colors[i]}"/>')
    label(632+v*112-10,y+20,f'{v:.3f}',15,'#ffffff',anchor='end',w=700)
line(742,160,742,352,'#18334b',2)
label(742,376,'1',15,anchor='middle')
label(630,415,'The first model violates the bound.',15,w=700)
label(630,442,'A third load reading separates them.',15)
Path('load.svg').write_text('\n'.join(out+['</svg>','']))
