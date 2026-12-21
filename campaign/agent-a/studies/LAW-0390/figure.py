"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="438" viewBox="0 0 1100 438"><rect width="1100" height="438" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
from math import sqrt,exp,pi,cos,sin
label(25,37,'LAW-0390    /    What changes when the source has a finite budget?',22,ink,700)
for x,name,sub in [(25,'01   Threshold shape','Excess pair cut in parts per million'),(387,'02   Vacuum noise','Upper evidence ratio to constant Λ'),(760,'03   Drifting ruler','Trials within 3% at the later epoch')]:
    label(x,82,name,18,ink,700)
    label(x,106,sub,14,muted)
for x in [367,736]:line(x,63,x,414)
e=Path('edge.log').read_text().splitlines()
vals=[float(r.split('[')[1].split()[0])*1e6 for r in e[1:4]]
kern=[float(r.split('[')[2].split()[0]) for r in e[1:4]]
for t in [0,40,80,120]:
    y=326-1.36*t; line(60,y,338,y);label(50,y+4,str(t),12,muted,400,'end')
for v,col in [(kern,red),(vals,teal)]:
    points=[(62+12600*d,326-1.36*x*vals[1]/v[1]) for x,d in zip(v,[.005,.010,.020])]
    for p,q in zip(points,points[1:]):line(*p,*q,col,2.5)
    for p in points:dot(*p,col)
for x,t in zip([125,188,314],['.005','.010','.020']):label(x,347,t,13,muted,400,'middle')
label(65,148,'Continuous band',13,teal,700)
label(209,318,'Extra light pole',13,red,700)
label(25,383,'Both match at ΔS = .010.',14,ink,700)
label(25,407,'Five poles can match all three bins.',14,muted)
v=Path('volume.log').read_text().splitlines()
for j,i in enumerate([6,11,16,21,26]):
    y=150+41*j
    label(389,y+7,['Unit','Coarse','Fine','Random','Free'][j],13,ink)
    for k,col in enumerate([blue,red]):
        val=float(v[i+1+k].split()[-1])
        X=lambda z:475+165*(log10(z)+3)/2.2
        line(475,y+k*12,X(val),y+k*12,col,7)
        label(X(val)+6,y+4+k*12,'%.4f'%val,11,ink)
for x,t in [(.001,'.001'),(.01,'.01'),(.1,'.1')]:
    line(X(x),126,X(x),338,grid,1)
    label(X(x),353,t,12,muted,400,'middle')
label(387,382,'All paths',14,blue,700)
label(478,382,'Survivors only',14,red,700)
label(387,407,'Rank 11, one-sided 95% limits, log scale',13,muted)
p=Path('reader.log').read_text().splitlines()[-12:]
for t in [0,25,50,75,100]:
    y=326-t*1.76; line(800,y,1074,y);label(791,y+4,str(t)+'%',12,muted,400,'end')
for k,col in enumerate([blue,teal]):
    points=[(821+76*j,326-1.76*int(p[j*3+1+k].split()[4])/100) for j in range(4)]
    for a,b in zip(points,points[1:]):line(*a,*b,col,2.5)
    for j,a in enumerate(points):
        dot(*a,col)
        if not k:label(a[0],348,['32','48','64','88'][j],13,muted,400,'middle')
label(758,382,'Total age',14,blue,700)
label(863,382,'Later gap',14,teal,700)
label(758,407,'log₂ companions per candidate, fixed yield',13,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
