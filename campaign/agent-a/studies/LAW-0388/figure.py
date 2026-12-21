"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="438" viewBox="0 0 1100 438"><rect width="1100" height="438" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
label(25,35,'LAW-0388     /     A light cone and three tests',22,ink,700)
for x,name,sub in [(25,'01   Degree-five force','Radial attraction relative to Newton'),(398,'02   Signed gravity limit','Lee 95% limit on repulsive strength'),(760,'03   Matter reconstruction','Within 3% per preparation')]:
    label(x,82,name,18,ink,700)
    label(x,107,sub,14,muted)
for x in [370,731]:line(x,63,x,403)
X=lambda t:65+260*(t-.05)/1.45
Y=lambda t:339-149*t
for t in [0,.5,1,1.5]:
    line(65,Y(t),329,Y(t),ink if t==1 else grid)
    label(53,Y(t)+5,'%g'%t,13,muted,400,'end')
for t in [.1,.5,1,1.5]:label(X(t),360,'%g'%t,13,ink,400,'middle')
for l in open('static.log'):
    if not l.startswith('ratio'):continue
    a=l.split()
    t=float(a[1])
    if t>1.5:continue
    u,v=map(float,a[-2:])
    c=red if v<1 else teal
    line(X(t),Y(u),X(t),Y(v),c,4)
    dot(X(t),Y((u+v)/2),c)
label(195,385,'Separation r / L',14,ink,400,'middle')
label(25,416,'Below Newton at 0.6, above at 0.8',14,red,700)
for i,l in enumerate(open('lee.tsv').readlines()[1:6]):
    a=l.split()
    z=-float(a[3])
    x=438+57*i
    y=339-46*z
    s.append(f'<rect x="{x-18}" y="{y}" width="36" height="{339-y}" fill="{blue if z>=1 else red}"/>')
    label(x,y-8,'%g'%z,13,ink,400,'middle')
    label(x,359,a[0],13,ink,400,'middle')
line(404,293,698,293,ink,1.5)
label(552,385,'Yukawa range (μm)',14,ink,400,'middle')
label(398,416,'Unit strength excluded at 28 and 32 μm',14,red,700)
for i,l in enumerate(x for x in open('records.log') if x.startswith('integrated 2 ')):
    a=l.split()
    rate=float(a[9])
    y=159+i*54
    label(762,y-5,'N = 2^'+a[2]+'   /   '+format(int(a[3]),',')+' shots',13,muted)
    line(762,y+9,990,y+9,grid,14)
    line(762,y+9,762+228*rate,y+9,teal,14)
    label(1001,y+14,'%.2f%%'%(100*rate),14,ink,700)
label(760,385,'100,000 simulated record sets per exposure',13,muted)
label(760,416,'The early wide ruler still fails',14,red,700)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
