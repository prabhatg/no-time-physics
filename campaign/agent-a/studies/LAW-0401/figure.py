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
label(36,41,"The fixed-point relation survives on paper. The physical branch fails.",25,ink,700)
label(36,70,"Proper-time gravity with Standard Model fields",16,muted)
label(615,70,"Conditional forecasts after fitting gravity coefficients",16,muted)
label(36,113,"Bottom Yukawa squared at the fixed point",18,ink,700)
label(615,113,"Top pole mass in GeV  ·  95% predictive interval",18,ink,700)
R=Path("pt.log").read_text().splitlines()
crit=Path("predict.log").read_text().splitlines()
X=lambda x:526+13*x
for n in [-25,-20,-15,-10,-5,0]:
    line(X(n),139,X(n),350,ink if n==0 else grid,1)
    label(X(n),372,str(n),14,muted,400,'middle')
for i,row in enumerate([r for r in R if r.startswith('4 ')]):
    _,m,a,*v=row.split()
    y=165+i*54
    x=float(v[-2])
    label(35,y+5,('Smooth' if m=='3' else 'Sharp')+'   α = '+a,15,ink,600)
    line(X(x),y,X(0),y,red,4)
    dot(X(x),y,red)
    label(X(x) + (10 if x<-15 else -10),y-10,f'{x:.3f}',14,red,600,'start' if x<-15 else 'end')
X=lambda x:766+(x-160)*8.4
for n in [160,170,180,190,200]:
    line(X(n),139,X(n),350)
    label(X(n),372,str(n),14,muted,400,'middle')
for i,(tag,name) in enumerate([('common','Common'),('split','Split'),('trunc0.00','No extra spread'),('trunc0.05','5% theory')]):
    a=list(map(float,next(r for r in crit if r.startswith(tag+' ')).split()[1:]))
    y=165+i*54
    col=teal if i==0 else blue
    label(615,y+5,name,15,ink,600)
    line(X(a[2]),y,X(a[6]),y,col,2)
    line(X(a[3]),y,X(a[5]),y,col,7)
    dot(X(a[4]),y,col)
    label(X(a[4]),y-12,f'{a[2]:.1f} to {a[6]:.1f}',14,col,600,'middle')
label(36,414,"Negative in every cell. No real joint solution.",15,red,600)
label(615,414,"Thick bars span 16–84%. No measured top mass used.",15,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>','']))
