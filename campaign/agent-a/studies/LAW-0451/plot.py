"""Standalone vector figure from the reproduced mass and charge table."""
from pathlib import Path
from math import log10,sqrt
rows=Path('score.log').read_text().splitlines()
sec={int(r[1]):tuple(map(float,r[2:6])) for row in rows if row.startswith("Q N M/me") for r in [row.split()[8:]] if r[0]=="1" and int(r[1])>0}
# Read after the full field label.
assert len(sec)==3
obs=[1]+[float(next(x for x in rows if x.startswith(tag+' prediction')).split()[-4]) for tag in ['muon','tau']]
assert 206<obs[1]<207 and 3477<obs[2]<3478
bg='#f7fafc'
ink='#132e48'
red='#ae4127'
blue='#006d70'
grid='#cfdae5'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="408" viewBox="0 0 960 408" font-family="DejaVu Sans, sans-serif"><rect width="960" height="408" fill="'+bg+'"/>']
def txt(x,y,s,col=ink,sz=14,align='start',weight=400):
    out.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{sz}" fill="{col}" font-weight="{weight}" text-anchor="{align}">{s}</text>')
def line(x,y,u,v,c=grid,wd=1):
    out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{wd}"/>')
def dot(x,y,col):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{col}"/>')
txt(25,33,'A   Mass in electron units',ink,19,weight=700)
txt(25,57,'Log scale   ·   charge fixed at one')
txt(25,86,'●  Quadratic loop',blue)
txt(204,86,'●  CODATA 2022',red)
for i in range(5):
    y=331-54*i
    line(87,y,450,y)
    txt(75,y+5,f'{10**i:,}',align='end')
for i,(name,o) in enumerate(zip(['Electron','Muon','Tau'],obs),1):
    p=sec[i][0]
    x=136+(i-1)*125
    y,z=331-54*log10(p),331-54*log10(o)
    line(x,y,x,z,ink,2)
    dot(x,y,blue)
    if i>1:
        dot(x,z,red)
        txt(x+11,z+4,f'{o:,.2f}',red)
        txt(x+11,y+4,f'{p:.3f}',blue)
    else:txt(x,309,'Calibration',blue,13,'middle')
    txt(x,360,name,align='middle')
line(477,20,477,374)
txt(506,33,'B   How strongly does a loop fall?',ink,19,weight=700)
txt(506,57,'Scalar response versus traveling ripple speed')
txt(506,86,'|a|² + |v/c|² = 1',blue,16)
for k in range(6):
    x=597+220*k/5
    y=331-220*k/5
    line(597,y,817,y)
    line(x,111,x,331)
    txt(x,354,f'{k/5:g}',align='middle')
    txt(583,y+4,f'{k/5:g}',align='end')
out.append(f'<path d="M597 111 A220 220 0 0 1 817 331" fill="none" stroke="{blue}" stroke-width="3"/>')
for i,(mass,r,a,v) in sec.items():
    x=597+220*v
    y=331-220*a
    dot(x,y,red)
    txt(x+12,y+4,'N = '+str(i),red)
txt(506,221,'|a|',blue,17)
txt(707,384,'Ripple speed |v| / c',align='middle')
txt(25,389,'At N = 1 the loop has mass and zero scalar weight.',ink,14)
Path('response.svg').write_text('\n'.join(out+['</svg>'])+'\n')
