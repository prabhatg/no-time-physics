"""Draw the parity lift and the origin of the limiting delay."""
from math import pi,sin,cos,sqrt
from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 400" width="960" height="400"><rect width="960" height="400" fill="#f6f8fc"/>']
ink,slate,teal,rust='#173049','#455d74','#006c70','#ab4823'
def txt(x,y,t,c=ink,k=15,w=400,a='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{k}" font-weight="{w}" text-anchor="{a}" fill="{c}">{t}</text>')
def path(pts,c,w=2):
    s.append('<polyline points="'+' '.join('%.3f,%.3f'%(x,y) for x,y in pts)+f'" stroke="{c}" stroke-width="{w}" fill="none"/>')
def dot(x,y,r,c):
    s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
txt(24,33,'Which event comes next?',k=20,w=700)
txt(24,59,'Either direction is allowed at each step.',slate,14)
pts=[(207+111*sin(i*pi/4),215-111*cos(i*pi/4)) for i in range(8)]
for i in range(8):
    x,y=pts[i]
    u,v=pts[(i+1)%8]
    c=teal if i%2==0 else rust
    path([(x,y),(u,v)],c,4)
    txt(207+138*sin((i+.5)*pi/4),220-138*cos((i+.5)*pi/4),'B' if i%2==0 else 'A',c,15,700,'middle')
for i,(x,y) in enumerate(pts):
    dot(x,y,20,ink if i in [0,4] else '#dce6f2')
    txt(x,y+5,['000','010','111','101','001','011','110','100'][i],'white' if i in (0,4) else ink,13,600,'middle')
txt(207,147,'Start',ink,14,700,'middle')
txt(207,292,'Herald',ink,14,700,'middle')
txt(207,209,'A and B parity',slate,14,400,'middle')
txt(207,230,'+ order bit',slate,14,400,'middle')
txt(207,381,'The shortest successful paths have four visits.',slate,14,400,'middle')
path([(419,24),(419,377)],'#d7e0eb')
txt(449,33,'What does recording a route cost?',k=20,w=700)
txt(449,59,'Mean time to exit, in units of ℏ/J  •  lossless limit',slate,14)
X=lambda r:485+422*(r-1)/5
Y=lambda t:325-(t-4)*19
for j in [4,6,8,10,12]:
    path([(X(1),Y(j)),(X(6),Y(j))],'#d7e0eb',1)
    txt(475,Y(j)+4,str(j),slate,13,400,'end')
for j in range(1,7): txt(X(j),347,str(j),slate,13,400,'middle')
for a,b,c in [(1,5,teal),(1.75,8,rust)]:
    path([(X(r/100),Y(a*r/100+100*b/r)) for r in range(100,601)],c,3)
    dot(X(sqrt(5)),Y(a*sqrt(5)+b/sqrt(5)),5,c)
txt(490,100,'Arbitrarily weak site monitoring',rust,15,600)
txt(490,119,'7.49 at r = √5',rust,14)
txt(608,259,'No monitoring',teal,15,600)
txt(608,278,'4.47 at r = √5',teal,14)
txt(699,381,'Absorption rate r in units of J/ℏ',slate,14,400,'middle')
Path('order.svg').write_text('\n'.join(s+['</svg>'])+'\n')
