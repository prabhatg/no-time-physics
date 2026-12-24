from pathlib import Path
import math
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 400" width="1020" height="400"><rect width="1020" height="400" fill="white"/>']
def label(x,y,s,c='#142c43',size=15,bold=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{bold}" text-anchor="{align}" font-size="{size}" fill="{c}">{s}</text>')
def line(x,y,u,v,col='#dbe3ea',w=1):
    a.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{col}" stroke-width="{w}"/>')
navy='#142c43';teal='#007870';rust='#ae421d'
label(36,40,'A   ·   Two directions for one wave packet',navy,19,700)
label(36,70,'Incidence grid at kₓ a = π/2 and kᵧ a = π/3')
label(539,40,'B   ·   The collision misses momentum',navy,19,700)
label(539,70,'Magnitude of the x charge deficit in lattice units')
line(65,315,456,315)
line(65,315,65,95)
def arrow(t,r,c):
    u=math.radians(t)
    X=lambda l,d:65+l*math.cos(u)+d*math.sin(u)
    Y=lambda l,d:315-l*math.sin(u)+d*math.cos(u)
    line(65,315,X(r,0),Y(r,0),c,3)
    for d in (6,-6):line(X(r-12,d),Y(r-12,d),X(r,0),Y(r,0),c,3)
arrow(40.89339465,284,teal)
arrow(30,309,rust)
label(92,108,'Energy flow   40.89°',teal,16,700)
label(279,204,'Spin   30.00°',rust,16,700)
label(64,352,'Difference   10.89°',navy,16,700)
X=lambda p:584+p*735
Y=lambda q:315-q*416
for q in (0,.1,.2,.3,.4,.5):
    label(572,Y(q)+5,'%.1f'%q,align='end')
    line(X(0),Y(q),X(math.pi/6),Y(q))
for j in range(120):
    u=j*math.pi/720
    v=(j+1)*math.pi/720
    line(X(u),Y(4*math.sin(u)**3),X(v),Y(4*math.sin(v)**3),rust,3)
for p,t in [(0,'0'),(math.pi/24,'π/24'),(math.pi/12,'π/12'),(math.pi/8,'π/8'),(math.pi/6,'π/6')]:
    label(X(p),340,t,align='middle')
label(605,145,'|Δsₓ| = 4 sin³ u',rust,17,700)
label(605,176,'Gauge consistency requires zero',navy,15)
label(770,378,'Incoming wave numbers 3u and −u',align='middle')
Path('response.svg').write_text('\n'.join(a+['</svg>'])+'\n')
