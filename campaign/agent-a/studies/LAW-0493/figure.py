"""Correlated event example and the proposed two-source, eight-output order test."""
from math import log,exp,lgamma
from race import binom,dist
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 650" font-family="DejaVu Sans, sans-serif" fill="#162f47">',
     '<rect width="1080" height="650" fill="#f8fbfd"/>']
def label(x,y,msg,size=16,anchor='start',weight=400,color='#162f47'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{msg}</text>')
def line(x,y,u,v,c='#9fb5c4',w=1):
    out.append(f'<path d="M{x},{y} L{u},{v}" stroke="{c}" stroke-width="{w}"/>')
teal='#00796b'; rust='#b24525'
label(40,47,'The next interaction can correct a long gap',29,weight=700)
label(40,80,'One output per pair of contacts. Columns show order only. No time interval is assigned.',17)
offsets=[0,1,0,0,1,1,0,1]
pts=[]
for j,z in enumerate(offsets):
    x=40+j*126
    out.append(f'<rect x="{x}" y="103" width="114" height="91" rx="8" fill="#e3eef5"/>')
    for i in (0,1):
        r=x+29+i*56
        col=teal if i==z else '#a6bbc8'
        out.append(f'<circle cx="{r}" cy="132" r="{13 if i==z else 6}" fill="{col}"/>')
        label(r,174,str(2*j+i+1),15,'middle',700 if i==z else 400)
        if i==z: pts.append(r)
for i,(x,y) in enumerate(zip(pts,pts[1:])):
    col=rust if i<2 else '#69869b'
    line(x,206,y,206,col,2)
    for t in (x,y): line(t,201,t,211,col,2)
    label((x+y)/2,232,str(2+offsets[i+1]-offsets[i]),17,'middle',700,col)
label(40,261,'Output gaps in contacts      •      A gap of 3 must be followed by 1 or 2.',16)
line(40,285,1040,285)
label(40,328,'Can we distinguish fresh choices from two bits on repeat?',24,weight=700)
label(40,359,'Proposed experiment   /   Count qualifying eight-output sequences across 500 independent launches.',16)
v=dist(0,8)[-1]; w=dist(2,8)[-1]
cut=[i for i,(a,b) in enumerate(zip(v,w)) if a>b]
def px(n): return 80+6*(n-160)
def py(p): return 555-4050*p
for n in range(160,321,20):
    line(px(n),410,px(n),555,'#d8e6ed')
    label(px(n),577,str(n),14,'middle')
for prob in (0,.02,.04):
    label(65,py(prob)+5,'%.0f%%'%(100*prob),14,'end')
    line(80,py(prob),1040,py(prob),'#c5d7e1')
for a,col,title,pos in [(w,rust,'Replay    43.82%',185),(v,teal,'Fresh    51.97%',277)]:
    p=float(sum(a[i] for i in cut))
    vals=binom(500,p)
    pts=' '.join(f'{px(n)},{py(vals[n]):.3f}' for n in range(160,321))
    out.append(f'<polygon points="80,555 {pts} 1040,555" fill="{col}" opacity=".12"/>')
    out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="3"/>')
    label(px(pos),401,title,17,'middle',700,col)
line(px(245),408,px(245),555,'#172f47',2)
label(px(245),401,'245 or more',16,'middle',700)
label(40,616,'Probability per count shown. At the cutoff, the replay false-positive rate is 1.12% and power is 91.54%.',16)
open('order.svg','w').write('\n'.join(out+['</svg>'])+'\n')
