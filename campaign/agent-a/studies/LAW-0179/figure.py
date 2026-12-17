from math import log10
from pathlib import Path
rows=[l.split() for l in Path("aperture.log").read_text().split("L 64")[1].splitlines() if l[:1].isdigit()]
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="445" viewBox="0 0 1000 445" font-family="DejaVu Sans, sans-serif"><rect width="1000" height="445" fill="#fafbf9"/>']
def txt(x,y,s,sz=14,c='#172f46',align='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{align}">{s}</text>')
def line(x,y,r,s,color,dash='none'):
    out.append(f'<path d="M{x} {y} L{r} {s}" fill="none" stroke-width="1.5" stroke="{color}" stroke-dasharray="{dash}"/>')
txt(35,42,'A wider detector also loses the delayed signal',26)
txt(35,74,'Fixed charge and one ring per face. Only widths 5 and 7 meet both criteria for the mean.',17)
for left,col,lo,hi,target,title in [(94,3,-9,-6,-7,'Largest early response, Jt = 0 to 2'),(585,4,-5,-1,-3,'Delayed response at Jt = 12')]:
    txt(left-36,118,title,17)
    X=lambda i:left+i*48
    Y=lambda e:345-192*(e-lo)/(hi-lo)
    out.append(f'<rect x="{X(2)-13}" y="153" width="74" height="192" fill="#d9efe4"/>')
    for i in range(lo,hi+1):
        line(left,Y(i),X(7),Y(i),'#ccdadf')
        txt(left-10,Y(i)+4,'1e'+str(i),13,align='end')
    line(left,Y(target),X(7),Y(target),'#a13c25','5 4')
    txt(X(7)+3,Y(target)+4,'limit',12,'#a13c25')
    for i,r in enumerate(rows):
        v=Y(log10(float(r[col])))
        if i:line(X(i-1),last,X(i),v,'#1b5683')
        last=v
        out.append(f'<circle cx="{X(i)}" cy="{v}" r="4.5" fill="#1b5683"/>')
        txt(X(i),369,r[0],14,align='middle')
    txt(left+168,401,'Aperture width in cells',15,align='middle')
txt(36,431,'The dashed limits apply to absolute response in model units. Each width W averages 2W² loops.',13,'#4c5d6a')
Path("aperture.svg").write_text('\n'.join(out+['</svg>'])+'\n')
