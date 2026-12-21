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
def table(stem):
    return [x.split() for x in Path(stem+'.log').read_text().splitlines() if x]
label(32,41,'Two tests of the conformal hypothesis',25,ink,700)
label(32,73,'Increasing the mass separates the local probes. The assumed particle content controls the sign of induced gravity.',15,muted)
label(31,117,'Scalar ball  /  interior stationarity',19,ink,700)
label(609,117,'Induced inverse Newton coefficient',19,ink,700)
label(31,143,'Required coefficient at two point separations',14,muted)
label(609,143,'Share of the target, matched proper-time cutoff',14,muted)
X=lambda u:96+417*u
Y=lambda v:353-(v-1/6)*2890
for v,t in [(1/6,'1/6'),(.18,'.18'),(.20,'.20'),(.22,'.22')]:
    line(96,Y(v),513,Y(v),red if t=='1/6' else grid)
    label(80,Y(v)+5,t,14,muted,400,'end')
for u in [0,.1,.3,1]:label(X(u),390,str(u),14,muted,400,'middle')
for j,col in [(1,teal),(2,blue)]:
    x,y=X(0),Y(1/6)
    for row in table('mass')[1:4]:
        u,v=X(float(row[0])),Y(float(row[j]))
        line(x,y,u,v,col,2.5);dot(x,y,col);dot(u,v,col)
        x,y=u,v
label(309,414,'Mass × radius',14,muted,400,'middle')
for x,t,c in [(132,'Separation R/2',teal),(331,'Separation R',blue)]:
    dot(x,435,c);label(x+13,440,t,14,c,700)
g=table('counts')
line(851,166,851,420,muted)
for i,t in enumerate(['Standard Model','Three sterile Weyls','Two Higgs doublets','MSSM','Two dark Dirac fields']):
    z=float(g[i+1][5]);y=190+i*52
    label(610,y+5,t,15)
    c=red if z<0 else teal
    if z:line(851,y,851+z*12.5,y,c,17)
    else:dot(851,y,muted)
    label(867+max(0,z)*12.5,y+5,('%+.2f%%'%z if z else '0%'),14,c,700)
label(610,440,'Extensions include SM fields. All scalars are conformal here.',14,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
