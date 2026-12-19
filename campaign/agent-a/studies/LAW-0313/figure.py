"""Render static energies directly from spectrum and boost logs."""
from pathlib import Path
import re
colors=['#20599b','#ba4b1d','#03735b']
ink='#18314a'
def text(x,y,s,size=15,color=ink,weight=400,anchor='start'):
    print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
def path(points,c,width=1):
    p=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    print(f'<polyline points="{p}" stroke="{c}" fill="none" stroke-width="{width}" stroke-linejoin="round" />')
def dot(x,y,c):
    print(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.5" fill="white" stroke="{c}" stroke-width="2"/>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 460" font-family="system-ui,sans-serif"><title>Three screening plateaus on a Euclidean strip and a failed boost test on tilted strips</title><rect width="1150" height="460" fill="#fafcfe"/>')
text(30,40,'LAW-0313    /    What sets the plateau?',26,ink,700)
for start,title,legend,axis in [(25,'SU(3)   ·   Euclidean static potential','Heat frame   /   b = 3a   /   energy in units of a','Grid separation R'),(590,'Three-state field   ·   Timelike test','Energy per count duration, divided by a','Transverse count separation L')]:
    text(start,83,title,20,ink,650)
    text(start,111,legend)
    for i in range(0,17,4):
        y=357-i*13
        path([(start+42,y),(start+492,y)],'#d1dce4')
        text(start+31,y+5,i,14,anchor='end')
    for i in range(0,11,2):text(start+42+45*i,380,i,14,anchor='middle')
    text(start+265,406,axis,15,anchor='middle')
for rep,c,offset in zip([3,8,6],colors,[40,195,350]):
    pts=[(67,357)]
    for row in Path('spectrum.log').read_text().splitlines():
        if row.startswith(f'pair alternate b/a rep R E error 0 3 {rep} '):
            x,y=row.split()[10:12]
            if int(x)<=10:pts.append((67+45*int(x),357-13*float(y)))
    assert len(pts)==11
    path(pts,c,2.7)
    for point in pts[1:]:dot(*point,c)
    text(offset,443,{3:'Triplet',8:'Octet',6:'Sextet'}[rep],16,c,650)
for p,c,s in [(1,colors[0],640),(4,colors[1],885)]:
    pts=[]
    for row in Path('boost.log').read_text().splitlines():
        if not row.startswith('L p q d'):continue
        L,j=map(int,row.split()[8:10])
        if j!=p:continue
        a,b=[float(v) for v in re.findall(r'\[([^ ]+)',row)[-2:]]
        x=632+45*L
        path([(x,357-13*a),(x,357-13*b)],c,6)
        pts.append((x,357-6.5*(a+b)))
    assert len(pts)==7
    path(pts,c,2.4)
    for point in pts:dot(*point,c)
    text(s,443,f'Rank step ({p},1)',16,c,650)
print('</svg>')
