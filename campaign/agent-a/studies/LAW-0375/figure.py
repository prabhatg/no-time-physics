from pathlib import Path
import math,re
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="550" viewBox="0 0 1050 550"><rect width="1050" height="550" fill="#f6f9fc"/>']
def text(x,y,msg,n=17,w=400,c='#182f48',align="start"):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="{c}" font-weight="{w}" text-anchor="{align}">{msg}</text>')
def line(x,y,u,v,c='#ccd8e4',w=1):
    a.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    a.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
text(32,42,'Which extra force could a fifth reading reveal?',28,700)
text(32,76,'Synthetic readings at five separations from 2.6 to 5.8 mm. A single range predicts zero residual.',18)
text(32,128,'Added response',17,700)
text(347,128,'Measured minus predicted at 5.8 mm, parts per million of Newtonian force',16,700)
def X(v):return round(566+7.15*v,2)
for v in [-30,-15,0,15,30,45,60]:
    line(X(v),155,X(v),437,'#52677c' if v==0 else '#d2dce6',2 if not v else 1)
    text(X(v),463,str(v),15,400,'#425970','middle')
rows=Path('five.log').read_text().split('geometry 1')[0].splitlines()
labels=['Single range','Equal positive shares','90% and 10%','110% and −10%','Nearly identical ranges','Extra inverse-fourth force']
for j,s in enumerate([s for s in rows if 'mu*unit' in s]):
    v=0 if j==0 else float(s.rsplit('[',1)[1].split()[0])*1e6
    y=180+46*j
    col=['#425970','#127570','#127570','#ac4925','#127570','#8055a1'][j]
    text(32,y+6,labels[j])
    line(566,y,X(v),y,col,4)
    dot(X(v),y,col)
    text(X(v)+(12 if v>=0 else -12),y+6,('%+.3f'%v if v else '0'),15,700,col,'start' if v>=0 else 'end')
text(32,508,'Positive mixtures lie above the single-range forecast. An unrelated background can do the same.',17)
text(32,534,'LAW-0375   /   Values from five.log. Shares refer to the first change in slope.',14,400,'#48607a')
Path('results.svg').write_text('\n'.join(a+['</svg>'])+'\n')
