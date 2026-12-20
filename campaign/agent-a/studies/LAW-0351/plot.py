"""Draw from the replayed data. No backend or font installation required."""
from pathlib import Path
def rows(f):return [s.split() for s in Path(f+'.log').read_text().splitlines()]
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="570" viewBox="0 0 1120 570" role="img"><title>Two tests of a shared scale</title><rect width="1120" height="570" fill="#f9faf7"/>']
ink='#142e3f';teal='#00766a';red='#ae4027';gray='#496372'
def label(x,y,s,size=16,c=ink,a='start',bold=400):
    out.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="sans-serif" font-size="{size}" font-weight="{bold}" text-anchor="{a}">{s}</text>')
def line(x,y,X,Y,c='#d4dfde',w=1):
    out.append(f'<path d="M{x} {y}L{X} {Y}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    out.append(f'<circle cx="{x}" cy="{y}" fill="{c}" r="6"/>')
label(40,46,'Can one scale explain both readings?',29,ink,'start',700)
label(40,78,'LAW-0351    /    Each test changes one assumption at a time.',17,gray)
line(40,102,1070,102)
label(40,141,'Entropy slope changes sign',21,ink,'start',700)
label(40,169,'Four scalar copies, 1,024 events, 12 orders',15,gray)
label(610,141,'Ranging improves with more events',21,ink,'start',700)
label(610,169,'Known curvature, 1,024 trials per point',15,gray)
X=lambda v:190+538*(v+.42)
label(40,205,'Cuts',15);label(190,205,'Slope in nats per area in spacing units',15)
for x in [-.4,-.2,0,.2]:
    line(X(x),223,X(x),420)
    label(X(x),443,str(x),14,gray,'middle')
line(X(1/36),223,X(1/36),420,red,2)
for j,q in enumerate(rows('entropy')[-4:]):
    y=250+48*j
    label(40,y+5,' / '.join(q[1:3]),16)
    m,l,h=map(float,q[3:6])
    line(X(l),y,X(h),y,teal,3);dot(X(m),y,teal)
label(40,486,'Global / local cut. Bars show 95% t intervals.',15)
label(40,516,'The vertical line marks the target 1/36.',15,red)
line(570,130,570,526)
for p in [0,25,50,75,100]:
    y=420-1.96*p
    line(675,y,1050,y);label(659,y+4,str(p)+'%',14,gray,'end')
label(610,205,'Lengths within 2% of true separation',15)
for j,color in enumerate((teal,red)):
    for k,q in enumerate(rows('transfer')[1+j*6:5+j*6]):
        x=685+117*k;y=420-196*int(q[4])/1024
        if k:line(x-117,last,x,y,color,3)
        dot(x,y,color);last=y
        if j==0:label(x,443,['1,024','16,384','262,144','4,194,304'][k],14,gray,'middle')
label(610,486,'Events in the large interval, log scale',15)
label(610,516,'Branch A',15,teal);label(720,516,'Branch B',15,red)
Path('tests.svg').write_text('\n'.join(out+['</svg>'])+'\n')
