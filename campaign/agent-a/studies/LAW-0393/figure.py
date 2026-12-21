"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="457" viewBox="0 0 1160 457"><rect width="1160" height="457" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
from math import sqrt,sin,pi,log10
label(25,36,'LAW-0393    /    What equal record counts leave undecided',23,ink,700)
for x,name,sub in [(25,'01   Terminal response','Massive weight at four-way branching'),(391,'02   Same energy and pressure','Spherical energy response after free flight'),(801,'03   Two-dwarf gas test','Odds for zero diffusion over heating')]:
    label(x,80,name,18,ink,700)
    label(x,103,sub,14,muted)
for x in [367,778]:line(x,60,x,431)
for i,(tag,r,c) in enumerate([('Additive count',1/3,blue),('Modified boundary',19/45,teal)]):
    y=165+95*i
    label(26,y-13,tag,15,ink,600)
    s.append(f'<rect x="26" y="{y}" width="{r*528:.3f}" height="30" fill="{c}"/>')
    label(37+528*r,y+21,['1/3','19/45'][i],15,ink,700)
for x in range(6):
    t=26+x*52.8
    line(t,315,t,322)
    label(t,340,'%.1f'%(x/10),12,muted,400,'middle')
line(26,315,290,315)
for v in [1,.5,0,-.25]:
    y=284-v*146
    line(435,y,716,y,muted if v==0 else grid)
    label(426,y+4,str(v),12,muted,400,'end')
def sinc(x):return sin(x)/x if x else 1
for i,col in enumerate([blue,teal]):
    pts=[]
    for j in range(361):
        t=pi*j/120
        r=[5/9+4*sinc(t*sqrt(3)/2)/9,5*sinc(t*sqrt(17)/9)/6+sinc(t*sqrt(77)/9)/6][i]
        x,y=435+281*j/360,284-146*r
        pts.append(f'{x:.2f},{y:.2f}')
    s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.8"/>')
    dot(x,y,col)
    label(x+10,y+5,'AB'[i],15,col,700)
for j,t in enumerate(['0','π','2π','3π']):label(435+j*281/3,345,t,13,ink,400,'middle')
label(566,366,'Phase θ',13,muted,400,'middle')
z={r[0]:float(r[3]) for r in (l.split() for l in Path('joint.log').read_text().splitlines()) if r and r[0] in ['joint','narrow','LGSv0','LGSv6']}
X=lambda v:946+54*log10(v)
line(X(1),124,X(1),321,muted)
for j,(key,name) in enumerate([('joint','Frozen prior'),('narrow','Narrow prior'),('LGSv0','LGS 3 at 0 km/s'),('LGSv6','LGS 3 at 6 km/s')]):
    y=151+48*j
    label(801,y-10,name,13,muted)
    v=z[key]
    c=blue if v>=1 else red
    line(X(1),y,X(v),y,c,3);dot(X(v),y,c)
    label(X(v)+(-9 if v<.8 else 9),y+5,'%.3g'%v,14,c,700,'end' if v<.8 else "start")
for j in [-2,-1,0,1,2,3]:label(X(10**j),342,['.01','.1','1','10','100','1000'][j+2],12,ink,400,'middle')
label(801,364,'Heating favoured',12,red,600);label(1127,364,'Zero favoured',12,blue,600,'end')
for x,a,b in [(25,'The first rule gives every record one unit.','Both preserve the massless response.'),(391,'At 3π the two signals have opposite signs.','Each preparation uses 126 identical particles.'),(801,'Bulk motion can reverse the preference.','The lower rows fix one dwarf’s dispersion.')]:
    label(x,401,a,14,ink,700);label(x,424,b,14,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
