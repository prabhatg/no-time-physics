from pathlib import Path
import math
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 400" width="1020" height="400"><rect width="1020" height="400" fill="white"/>']
def label(x,y,s,c='#142c43',size=15,bold=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{bold}" text-anchor="{align}" font-size="{size}" fill="{c}">{s}</text>')
def line(x,y,u,v,col='#dbe3ea',w=1):
    a.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{col}" stroke-width="{w}"/>')
navy='#142c43'; teal='#007870'; rust='#b44021'
label(30,36,'A   ·   A wave hidden inside the surface',navy,19,700)
label(540,36,'B   ·   Can one scalar gap fit both orbits?',navy,18,700)
label(30,65,'Charge recovered in the 25³ packet test')
label(540,65,'Values giving unit power relative to GR')
def block(x,y,w,h,c):a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="2"/>')
for j,(s,p,q) in enumerate([('Energy',.524658203,.836181641),('Momentum along z',.30480957,.443725586)]):
    y=115+j*104
    label(36,y,s,navy,15,700)
    block(36,y+11,p*270,42,teal)
    block(36+p*270+2,y+11,q*270,42,'#345780')
    label(40+(p+q)*270,y+38,f'  {p+q:.4f}',navy,15,700)
for i,(s,c) in enumerate([('Lower half',teal),('Upper half','#345780')]):
    block(38+i*173,303,16,16,c)
    label(63+i*173,317,s)
label(36,366,'The linear surface charge is zero for both.')
X=lambda x:567+402*math.log(x/.15)/math.log(1.5/.15)
for j,(name,p,q,c) in enumerate([('J0737',.1733767866,1.338877706,teal),('B1913',.2190892035,.9694356083,rust)]):
    y=144+j*100
    label(556,y-26,name,c,15,700)
    line(X(.15),y,X(1.5),y)
    for t in (p,q):
        a.append(f'<circle cx="{X(t)}" cy="{y}" r="6" fill="{c}"/>')
        label(X(t),y+25,f'{t:.3f}',c,14,700,'middle')
line(560,303,970,303)
for x in [.15,.25,.4,.6,1,1.5]:label(X(x),324,str(x),align='middle')
label(765,366,'J0737 orbital frequency / gap  (log scale)',align='middle')
Path('response.svg').write_text('\n'.join(a+['</svg>'])+'\n')
