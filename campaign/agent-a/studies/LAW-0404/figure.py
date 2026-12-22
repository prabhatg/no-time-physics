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
from csv import DictReader
with open('galaxies.tsv') as f: data=list(DictReader(f,delimiter='\t'))
power=Path('design.log').read_text().splitlines()
def value(a,n=2): return float(next(x for x in power if x.startswith(a)).split()[n])
label(34,39,'Can these galaxies distinguish a changing acceleration scale?',25,ink,700)
label(35,68,'LAW-0404    /    RC100 at one effective radius    /    Planning estimates only, with no fit to observed speeds',15,muted)
label(35,107,'Baryonic acceleration relative to the local scale',17,ink,700)
label(616,107,'Chance of detecting H tracking if true',17,ink,700)
def X(z): return 85+222*(z-.5)
def Y(y): return 359-78*(log10(y)+1)
for y in [.1,1,10,100]:
    line(85,Y(y),551,Y(y),red if y==.1 else grid)
    label(74,Y(y)+5,str(y),13,muted,400,'end')
for z in [.5,1,1.5,2,2.5]:
    line(X(z),125,X(z),359)
    label(X(z),381,str(z),13,muted,400,'middle')
for row in data: dot(X(float(row['z'])),Y(float(row['y'])),teal if row['split']=='test' else blue)
label(302,404,'Redshift',14,muted,400,'middle')
dot(52,431,blue); label(65,436,'Calibration',14,blue)
dot(184,431,teal); label(197,436,'Held out',14,teal)
label(296,436,'Reference 0.1 lies below every point',13,red)
for i,(k,v) in enumerate([('Simulated gate',value('mean size',7)),('Gaussian gate',value('primary')),('Independent masses',value('independent 2.',2)),('Perfect speeds',value('idealV')),('Perfect masses',value('idealMass'))]):
    y=155+44*i
    label(616,y+5,k,14,ink,700 if not i else 400)
    line(775,y,1065,y,grid,16)
    line(775,y,775+290*v,y,teal if i==0 else blue,16)
    label(1128,y+5,f'{100*v:.1f}%',14,ink,600,'end')
line(1036,132,1036,355,red,2)
label(1036,377,'90% gate',14,red,600,'middle')
label(616,407,'Last three bars change one assumption in the Gaussian design.',14,muted)
label(616,433,'Independent masses still carry 0.20 dex uncertainty per component.',14,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
