"""Make standalone SVG of the conditional preferred-frame comparison."""
from pathlib import Path
from math import log10
rows=[l.split() for l in Path("preferred.log").read_text().splitlines()[1:]]
a=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="508" viewBox="0 0 960 508" role="img" aria-label="Conditional PPN comparison on the forward timing branch">',
'<rect width="960" height="508" fill="#fbfcfd"/>','<g font-family="DejaVu Sans,Arial,sans-serif" fill="#18324a">']
def label(x,y,t,size=14,align="start",weight=400,color="#18324a"):
 a.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{align}" font-weight="{weight}" fill="{color}">{t}</text>')
def line(x,y,X,Y,col,width=1):
 a.append(f'<path d="M{x:.2f} {y:.2f} L{X:.2f} {Y:.2f}" stroke="{col}" stroke-width="{width}"/>')
def X(n):return 102+(n-32)*16.4
def Y(y):return 394-(log10(y)-1)*74
label(38,40,'A tighter test for the forward timing rule',25,weight=700)
label(38,68,'Implied |α₁| in parts per million, conditional on a common PPN description',16)
for k in range(1,6):
 y=Y(10**k)
 line(90,y,903,y,'#dae3eb');label(81,y+5,format(10**k,','),14,'end')
for k,col in [(62,'#378477'),(43,'#98621c')]:
 line(90,Y(k),903,Y(k),col,1.8)
 label(110,Y(k)+(-7 if k==62 else 18),str(k)+' ppm   '+('GEODYN II' if k==62 else 'SATAN'),14,color=col,weight=700)
points=[]
for n,_,_,_,_,_,v,_ in rows:
 x,y=X(int(n)),Y(abs(float(v)));points.append((x,y))
 label(x,420,n,14,'middle')
for (x,y),(u,v) in zip(points,points[1:]):line(x,y,u,v,'#254d82',2.4)
for (x,y),row in zip(points,rows):
 a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="#254d82"/>')
 if row[0] in ['32','48','72','80']:label(x+(-6 if row[0]=='80' else 10),y-10,f"{abs(float(row[6])):,.1f}",14,'end' if row[0]=='80' else 'start',700)
label(484,450,'Density exponent n  (ρ = 2ⁿ)',15,'middle')
label(38,485,'Dots are calculated values. Lines connect the tested settings. The two 95% bounds use the same satellites.',13,color='#45586e')
Path('preferred.svg').write_text(''.join(a)+'</g></svg>\n')
