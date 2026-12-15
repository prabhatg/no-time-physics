from pathlib import Path
from math import log2
rows=[l.split() for l in Path('joint.log').read_text().splitlines() if l.startswith('N ')]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="405" viewBox="0 0 960 405" font-family="DejaVu Sans, sans-serif" fill="#172b46"><rect width="960" height="405" fill="#f8fafc"/>']
def label(x,y,t,size=15,anchor='start',color='#172b46'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{t}</text>')
label(36,38,'One charge, more hidden copies',25)
label(36,65,'The impulse loses energy as N grows. The two heat targets cannot be met together.',16)
for left,col,title in [(66,'#087969','Excess field energy   2/N'),(544,'#924523','Heat readings relative to target')]:
    label(left,105,title,17)
    def x(n):return left+54*log2(n)
    def y(v):return 320-49*v
    for val in range(5):
        svg.append(f'<path d="M{left} {y(val)}h324" stroke="#cdd7e0"/>')
        label(left-12,y(val)+5,str(val),13,'end')
    for row in rows:label(x(int(row[1])),341,row[1],13,'middle')
    label(left+162,377,'Independent copies N',15,'middle')
    for name,fn,c in ([('2/N',lambda r:2/int(r[1]),col)] if left==66 else [('D₀',lambda r:float(r[3]),'#4059aa'),('−2C',lambda r:-2*float(r[5]),col)]):
        pts=[(x(int(r[1])),y(fn(r))) for r in rows]
        svg.append('<polyline fill="none" stroke="'+c+'" stroke-width="3" points="'+' '.join(f'{a},{b}' for a,b in pts)+'"/>')
        for a,b in pts:svg.append(f'<circle fill="{c}" cx="{a}" cy="{b}" r="4"/>')
        if left!=66:label(left+335,pts[-1][1]+(-4 if name=='D₀' else 13),name,15,color=c)
    if left!=66:
        svg.append(f'<path d="M{left} {y(1)}h324" stroke="#182941" stroke-dasharray="5 4"/>')
        label(left+335,y(1)+4,'Target',14)
svg.append('</svg>')
Path('scaling.svg').write_text('\n'.join(svg)+'\n')
