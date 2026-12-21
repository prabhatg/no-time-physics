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
label(25,36,'LAW-0387     /     What changes when the resolution varies?',23,ink,700)
for x,name in [(25,'01   Interacting field'),(383,'02   Matter transmission'),(751,'03   Extra radiation')]:
    label(x,83,name,18,ink,700)
label(25,109,'Resolved AB cut, Im amplitude × 10⁸',14,muted)
label(383,109,'Probability of a reading within 3%',14,muted)
label(751,109,'Planck 2018 with BAO, Gaussian test',14,muted)
for x in [360,730]:line(x,65,x,409)
logs=Path('universal.log').read_text().splitlines()
X=lambda a:330+14*a
for t in (-12,-8,-4,0):
    line(X(t),140,X(t),303)
    label(X(t),323,str(t),13,muted,400,'middle')
for j,(key,name) in enumerate([('point','Single'),('ends','Endpoints'),('uniform','Uniform'),('log','Log uniform')]):
    l,r=[float(v)*1e8 for v in next(t for t in logs if t.startswith(key+' 1 ')).split()[-1].split('..')]
    y=160+j*40
    label(25,y+5,name)
    line(X(l),y,X(r),y,red,6)
    for x in [X(l),X(r)]:line(x,y-7,x,y+7,red,2)
label(25,366,'All four intervals are negative.',15,red,700)
label(25,391,'Degree five, narrow scale band, S = 36.',14,muted)
ys=[float(l.split()[9]) for l in Path('records.log').read_text().splitlines() if l.startswith('integrated 2 ')]
for i in (0,25,50,75):
    y=307-2*i
    line(430,y,700,y)
    label(424,y+4,str(i)+'%',12,muted,400,'end')
for i,x in enumerate((486,644)):
    for j,color in enumerate([blue,teal]):
        n=ys[2*i+j]
        t=x+48*j-24
        y=307-200*n
        line(t,307,t,y,color,34)
        label(t,y-7,'%.1f'%(100*n),13,color,700,'middle')
    label(x,330,('Base records','16× records')[i],13,ink,400,'middle')
label(395,366,'8,192 shots',14,blue,700)
label(547,366,'32,768 shots',14,teal,700)
label(383,391,'100,000 simulated preparations per budget.',14,muted)
Y=lambda t:308-(t-2.6)*145
a,b=Path('planck.tsv').read_text().splitlines()[1].split()[1:3]
m,sd=float(a),float(b)
s.append(f'<rect x="791" y="{Y(m+1.96*sd)}" width="275" height="{3.92*sd*145}" fill="#d1e8ed"/>')
for t in [2.6,3.,3.4,3.8]:
    line(791,Y(t),1066,Y(t))
    label(784,Y(t)+4,'%.1f'%t,13,muted,400,'end')
line(791,Y(m),1066,Y(m),blue,2)
for i,t in enumerate(Path('data.log').read_text().splitlines()[:3]):
    x=[835,1015,925][i]; v=float(t.split()[3])
    dot(x,Y(v),red if i==1 else teal)
    label(x,Y(v)-11,'%.3f'%v,13,ink,700,'middle')
    label(x,331,['Base','r = 1','r = ½'][i],13,ink,400,'middle')
label(751,366,'Shading shows the 95% interval.',14,blue,700)
label(751,391,'r is the temperature ratio to neutrinos.',14,muted)
Path('results.svg').write_text(''.join(s)+'</svg>\n')
