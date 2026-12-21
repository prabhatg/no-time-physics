"""Make standalone SVG of the finite clock sensitivity."""
from pathlib import Path
from math import log10
rows=[l.split() for l in Path("finite.log").read_text().splitlines()[1:17]]
a=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="508" viewBox="0 0 960 508" role="img" aria-label="Scalar sign by sample size for a symmetric clock estimator">',
'<rect width="960" height="508" fill="#fbfcfd"/>','<g font-family="DejaVu Sans,Arial,sans-serif" fill="#18324a">']
def label(x,y,t,size=14,align="start",weight=400,color="#18324a"):
 a.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{align}" font-weight="{weight}" fill="{color}">{t}</text>')
def line(x,y,X,Y,col,width=1):
 a.append(f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{col}" stroke-width="{width}"/>')
def X(n):return 88+(n-1)*54
def Y(y):return 392-(y-3)*58
label(38,42,'When a clock estimator changes the sign of the scalar response',23,weight=700)
label(38,72,'Equal endpoint samples, symmetric weighting and the matched window at density 2²⁰',17)
for level in range(3,9):
 y=Y(level)
 line(78,y,914,y,"#bdcbd7" if level!=6 else "#1c3651",1 if level!=6 else 2)
 label(60,y+5,str(level),15,"end")
label(80,124,'Fixed equal weights give 8',14,weight=600)
label(912,193,'Positive above 6',15,'end',600,'#087466')
label(912,243,'Negative below 6',15,'end',600,'#ad4222')
for i,row in enumerate(rows,1):
 x=X(i); y=Y(float(row[1]));color='#087466' if i>5 else '#ad4222'
 if i>1:line(X(i-1),prev,x,y,"#899aa9",2)
 prev=y
 a.append(f'<circle cx="{x}" cy="{y:.1f}" r="5" fill="{color}"/>')
 label(x,417,str(i),14,'middle')
 lo,hi=map(float,row[4:6])
 line(x+8,Y(hi),x+8,Y(lo),'#33465c',2)
 for l in [lo,hi]:line(x+5,Y(l),x+11,Y(l),'#33465c')
 if i in [5,6]: label(x+5 if i==5 else x-6,y+31 if i==5 else y-14,row[1][:5],16,'middle',700,color)
label(493,448,'First-hit samples per endpoint',16,'middle',600)
label(38,481,'Dots give the effective moment by integration. Bars show simultaneous 99% simulation intervals.',14)
Path('finite.svg').write_text('\n'.join(a+['</g></svg>'])+'\n')
