"""Render the registered grid directly from bd.log."""
from pathlib import Path
from math import log10
raw={m:[] for m in [128,512,2048]}
for row in Path('bd.log').read_text().splitlines():
    if row.split()[0].isdigit():
        m,r,mu,v,ratio,e,j,*rest=map(float,row.split())
        if r<=2:raw[int(m)].append((r,ratio,j))
b=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="400" viewBox="0 0 980 400"><rect width="980" height="400" fill="#fafcfd"/><g font-family="sans-serif" fill="#1d344a">']
def txt(x,y,s,size=14,a='start',col='#1d344a'):
    b.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" fill="{col}">{s}</text>')
def line(x,y,X,Y,c='#d3dce3',w=1):
    b.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}"/>')
txt(26,32,'Smoothing reduces noise and changes the mean action',23)
txt(26,60,'Mean events per diamond')
for i,(M,col) in enumerate(zip(raw,['#a44920','#3762ab','#007d6a'])):
    txt(237+i*75,60,M,15,'start',col)
for j,x0 in enumerate((73,553)):
    x=lambda r:x0+382*(r-1)
    if not j:
        txt(x0,98,'Sample standard deviation / mean',17)
        y=lambda v:104+210*(1.4-log10(v))/2.7
        ticks=[.1,1,10];cut=1
    else:
        txt(x0,98,'Expected action / joint area',17)
        y=lambda v:104+210*(1-v)/.65
        ticks=[.4,.6,.8,1];cut=.8
    for v in ticks:
        txt(x0-10,y(v)+5,v,13,'end')
        line(x0,y(v),x(2),y(v),'#455260' if v==cut else '#d3dce3',1.8 if v==cut else 1)
    for r in [1,1.25,1.5,1.75,2]:
        txt(x(r),338,r,13,'middle')
    for m,col in zip(raw,['#a44920','#3762ab','#007d6a']):
        pts=[(x(row[0]),y(row[1+j])) for row in raw[m]]
        for p,q in zip(pts,pts[1:]):line(*p,*q,col,2)
        for a,c in pts:b.append(f'<circle cx="{a}" cy="{c}" r="3.4" fill="{col}"/>')
    txt(x(1.5),365,'Nonlocal length / event length',14,'middle')
txt(26,391,'Both criteria require the left curve below 1 and the right curve at or above 0.8. Shown through ratio 2 of the grid to 8.',13)
print(''.join(b)+'</g></svg>')
