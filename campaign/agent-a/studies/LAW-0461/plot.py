from pathlib import Path
import math
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 400" width="1020" height="400"><rect width="1020" height="400" fill="white"/>']
def label(x,y,s,c='#142c43',size=15,bold=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{bold}" text-anchor="{align}" font-size="{size}" fill="{c}">{s}</text>')
def line(x,y,u,v,col='#dbe3ea',w=1):
    a.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{col}" stroke-width="{w}"/>')
def series(p,col):
    for (x,y),(u,v) in zip(p,p[1:]):line(x,y,u,v,col,2.5)
    for x,y in p:a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{col}"/>')
red='#b63716'
teal='#007565'
label(23,32,'A six-step momentum test',size=21,bold=700)
label(23,60,'Momentum change per unit interaction strength')
label(524,32,'One potential, two force readings',size=21,bold=700)
label(524,60,'Scaled transverse response at 22.5 degrees')
x=lambda t:266+188*t
y=lambda v:191-162*v
for u in [-.5,0,.5]:
    label(59,y(u)+5,str(u),align='end')
    line(72,y(u),460,y(u),'#b1bbc7' if u==0 else '#dbe3ea')
for t,k in [(-1,'−π/4'),(-.5,'−π/8'),(0,'0'),(.5,'π/8'),(1,'π/4')]:
    label(x(t),322,k,align='middle')
x=lambda t:266+188*t
for i in range(-100,100):
    point=lambda j:(x(j/100),y(-9/16*math.sin(math.pi*j/100)))
    line(*point(i),*point(i+1),teal,2.5)
for l in Path('native.log').read_text().splitlines():
    if l.startswith('phase/pi'):
        d,g,z,r=map(float,l.split()[-4:])
        if g==.01:series([(x(4*d),y(r))],red)
label(263,351,'Initial phase',align='middle')
label(22,382,'Cubic force, four cells',teal,15,700)
label(244,382,'Computed at g = 0.01',red,15,700)
v=[list(map(float,l.split()[-6:])) for l in Path('observables.log').read_text().splitlines() if l.startswith('R K')]
X=lambda r:605+5.8*(r-8)
Y=lambda q:130-235*q
for u in [0,-.25,-.5,-.625]:
    label(591,Y(u)+5,str(u),align='end')
    line(602,Y(u),948,Y(u))
for r in [8,16,24,32,48,64]:
    label(X(r),322,str(r),align='middle')
for i,col in [(2,teal),(5,red)]:
    series([(X(t[0]),Y(t[i])) for t in v],col)
label(730,118,'Site difference → 0',red,15,700)
label(666,232,'Work derivative → −5/8',teal,15,700)
label(763,351,'Separation in cell pitches',align='middle')
label(526,382,'Both readouts use the same gravitational field.',size=14)
Path('response.svg').write_text('\n'.join(a+['</svg>'])+'\n')
