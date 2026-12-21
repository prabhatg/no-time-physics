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
from math import cos,pi
label(27,36,'What one calibration predicts',24,ink,700)
label(1132,34,'LAW-0395   /   Holography',14,muted,700,'end')
for x in (367,736):line(x,60,x,427)
for i,(x,t) in enumerate([(26,'Entropy per energy'),(389,'Internal phase probe'),(759,'Joint cosmology')]):
    label(x,83,t,18,ink,700)
for x,t in [(26,'One physical gap calibrated to 1'),(389,'Code survival on wire 25'),(759,'Log evidence relative to ΛCDM')]:
    label(x,109,t,14,muted)
r=Path('response.log').read_text().splitlines()
b,c=map(float,r[7].split()[2:])
for yi,title,v,col in [(155,'First transfer',b,blue),(216,'Second, Gibbs',b,blue),(277,'Second, equal spacing',c,red)]:
    label(27,yi,title,14,ink,500)
    line(28,yi+20,28+437*v,yi+20,col,6)
    label(37+437*v,yi+25,f'{v:.4f}',14,col,700)
label(27,346,'Modular gap ratio   2.7095',15,blue,700)
for j in (0,.5,1):
    line(417,335-172*j,705,335-172*j)
    label(409,340-172*j,str(j),13,muted,400,'end')
for j,x in enumerate(range(417,706,96)):label(x,359,['0','π/3','2π/3','π'][j],13,muted,400,'middle')
line(417,163,705,163,blue,3)
F=lambda i:335-172*((1+2*cos(pi*i/144))/3)**2
for i in range(144):line(417+2*i,F(i),419+2*i,F(i+1),teal,2.5)
dot(609,F(96),teal)
label(516,149,'Short and retuned',14,blue,700)
label(552,240,'Long',14,teal,700)
rat={(w[0],w[1]):float(w[3]) for row in Path('joint.log').read_text().splitlines() if 'logBF' in row for w in [row.split()]}
label(759,142,'Free c',14,teal,700);label(841,142,'Saturation',14,red,700)
for k,(key,txt) in enumerate([('full','Pantheon+'),('bins','60 bins'),('old','Pantheon'),('none','No SN')]):
    y=175+49*k
    label(759,y+5,txt,14,ink)
    for model,col,dy in [('sat',red,10),('free',teal,-10)]:
        a=rat[model,key];p=1124+2.39*a
        line(p,y+dy,1124,y+dy,col,3)
        label(p-6,y+dy+5,f'{a:.1f}',13,col,700,'end')
line(1124,156,1124,345,muted)
for x,l1,l2 in [(26,'Both models match the first transfer.','Only a Gibbs spectrum keeps the slope.'),(389,'One rival passes the first two probes.','A third address tests its wiring.'),(759,'DESI and Planck enter every row.','Both horizon models lose in every test.')]:
    label(x,399,l1,14,ink,700)
    label(x,423,l2,14,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
