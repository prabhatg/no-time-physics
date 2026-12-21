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
label(27,36,'What the boundary records can tell us',24,ink,700)
label(1132,34,'LAW-0394   /   Holography',14,muted,700,'end')
for x in [375,770]:line(x,62,x,431)
for x,t in [(26,'Same state, different paths'),(399,'DESI odds depend on matter'),(790,'Holometer amplitude limits')]:
    label(x,84,t,18,ink,700)
label(26,110,'One four-port tensor and its replacement',14,muted)
def star(x,y,big):
    for j in range(4):
        a=x+74*j
        if big:
            line(a,y,a,y+39,teal,2)
            for i in range(3):line(a,y+39,x+37+74*i,y+94,teal,1.7)
        else:line(a,y,x+111,y+48,blue,2)
    for j in range(4):
        dot(x+74*j,y,ink)
        if big:dot(x+74*j,y+39,teal)
    if big:
        for i in range(3):dot(x+37+74*i,y+94,teal)
    else:dot(x+111,y+48,blue)
star(77,143,False);star(77,252,True)
label(188,217,'2 hops',14,blue,700,'middle')
label(188,369,'4 hops',14,teal,700,'middle')
label(26,403,'All exterior measurements agree.',14,ink,700)
label(26,426,'A graph assumption sets the hop scale.',14,muted)
label(399,110,'Evidence relative to ΛCDM, rank 11',14,muted)
data=[r.split() for r in Path('survey.log').read_text().splitlines() if r.startswith('64 11')]
def X(v):return 426+(log10(v)+2)*134
for q,t in [(.01,'0.01'),(.1,'0.1'),(1,'1')]:
    line(X(q),139,X(q),345,grid if q!=1 else muted,1.4)
    label(X(q),366,t,13,muted,400,'middle')
for j,r in enumerate(data):
    y=152+j*110
    label(402,y,['Ωm fixed at 0.315','Ωm uniform on 0.20–0.40'][j],14,ink,700)
    for i,col in enumerate([blue,teal]):
        v=float(r[-5+i]);a=X(v);h=y+30+i*35
        line(X(.01),h,a,h,col,3) if j==0 else line(a,h,X(1),h,col,3)
        dot(a,h,col)
        label(a+(10 if j==0 else -10),h+5,('Fixed c   ' if not i else 'Free c   ')+f'{v:.3f}',14,col,700,'start' if j==0 else 'end')
label(399,403,'Saturation loses 55 to 1 at fixed Ωm.',14,ink,700)
label(399,426,'A common wider prior restores a tie.',14,muted)
label(790,110,'One-sided 95% ceilings, 2016 public bins',14,muted)
def X(v):return 803+265*v
line(X(1),131,X(1),345,red,1.5)
T=[r.split() for r in Path('transfer.log').read_text().splitlines() if 'Ucal' in r]
for j,(r,t) in enumerate(zip(T,['Shear','Scalar','Scalar with infrared cutoff'])):
    y=152+73*j;v=float(r[-2])
    label(791,y,t,14,ink,700)
    line(X(0),y+24,X(v),y+24,blue,4)
    dot(X(v),y+24,blue);label(X(v)+10,y+29,f'{v:.3f}',14,ink,700)
for v in (0,.5,1):label(X(v),366,str(v),13,red if v==1 else muted,400,'middle')
label(790,403,'Unit shear fails the test.',14,ink,700)
label(790,426,'The scalar verdict is sensitive to scatter.',14,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
