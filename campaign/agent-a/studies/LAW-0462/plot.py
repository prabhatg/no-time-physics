from pathlib import Path
import math
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 400" width="1020" height="400"><rect width="1020" height="400" fill="white"/>']
def label(x,y,s,c='#142c43',size=15,bold=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{bold}" text-anchor="{align}" font-size="{size}" fill="{c}">{s}</text>')
def line(x,y,u,v,col='#dbe3ea',w=1):
    a.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{col}" stroke-width="{w}"/>')
navy='#142c43'; teal='#007870'; rust='#b44021'
label(34,38,'A   ·   Which way does the frame turn?',navy,19,700)
label(540,38,'B   ·   Identical static forces, different losses',navy,18,700)
label(34,65,'Frame impulse / coupling, weak limit')
label(540,65,'Radiated power / GR, circular orbit')
def poly(points,c):
    s=' '.join('%.2f,%.2f'%p for p in points)
    a.append(f'<polyline points="{s}" stroke="{c}" stroke-width="3" fill="none"/>')
X=lambda p:72+395*(p+.25)*2
Y=lambda q:203-195*q
for p in [-.5,0,.5]:
    line(72,Y(p),467,Y(p))
    label(60,Y(p)+5,str(p),align='end')
for p in [-.25,-.125,0,.125,.25]:
    label(X(p),346,str(p),align='middle')
poly([(X(i/400),Y(9/16*math.sin(math.pi*i/100))) for i in range(-100,101)],teal)
for p in [-.125,.125]:
    a.append(f'<circle cx="{X(p)}" cy="{Y(math.copysign(9/16,p))}" r="5" fill="{navy}"/>')
label(269,378,'Standing wave phase / π',align='middle')
label(88,128,'+9/16 at π/8',teal,15,700)
X=lambda p:573+399*(p-.5)/2
Y=lambda q:319-q*45
for q in [0,1,2,3,4,5]:
    line(573,Y(q),972,Y(q),navy if q==1 else '#dbe3ea')
    label(562,Y(q)+5,str(q),align='end')
for p in [.5,1,1.5,2,2.5]:label(X(p),346,str(p),align='middle')
for r,col in [(1,rust),(-1,teal)]:
    def f(x):return sum((1+s*r*x)**2*max(1+s/x,0)**2.5 for s in [-1,1])/12
    poly([(X(i/200),Y(f(i/200))) for i in range(100,501)],col)
label(749,128,'Dilation source',rust,15,700)
label(720,298,'Reflected source',teal,15,700)
label(580,269,'GR',navy,13,700)
label(771,378,'Radiation frequency / gap',align='middle')
Path('response.svg').write_text('\n'.join(a+['</svg>'])+'\n')
