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
label(25,37,'LAW-0391    /    Can the expansion history reveal massive particle heating?',22,ink,700)
for x,name,sub in [(25,'01   Past vacuum density','Change from today in % of reference Λ'),(387,'02   DESI detection power','Size 5%, direction and rate specified'),(753,'03   Finite-pole rivals','Bins needed to rule out a given count')]:
    label(x,82,name,18,ink,700)
    label(x,106,sub,14,muted)
for x in [367,730]:line(x,63,x,414)
data=[l.split() for l in Path('survey.log').read_text().splitlines()]
for k in range(5):
    y=329-k*47;line(66,y,336,y);label(55,y+4,str(20*k),12,muted,400,'end')
for case,col in [('joint',teal),('baryon',blue)]:
    pts=[(66+float(row[2])*115,329-235*float(row[4])) for row in data if row[:2]==['tag',case]]
    for p,q in zip(pts,pts[1:]):line(*p,*q,col,2.5)
    for p in pts:dot(*p,col)
for x in [0,1,2]:label(66+115*x,352,str(x),12,muted,400,'middle')
label(336,352,'z',14,muted,500,'middle')
label(69,155,'Both ceilings',14,teal,700)
label(192,310,'Hydrogen alone',14,blue,700)
label(25,387,'Relic heating dominates the stress test.',13,ink,700)
label(25,411,'The resulting population is very hot.',13,muted)
vals=[r for r in data if r[0]=='endpoint']
for i,(name,j) in enumerate([('Hydrogen',0),('Both',2),('Cooling',5)]):
    y=152+i*75
    label(385,y+9,name,13,ink,600)
    for k,col in enumerate([teal,blue]):
        u=float(vals[j][-3+2*k]);right=478+188*u
        line(478,y+19*k,right,y+19*k,col,11)
        label(right+6,y+19*k+4,'%.1f%%'%(100*u),12,ink,600)
line(478+.8*188,128,478+.8*188,336,red,1.5)
label(478+.8*188,354,'80% target',12,red,600,'middle')
label(386,386,'Rank 11',14,teal,700);label(475,386,'All 13',14,blue,700)
label(386,411,'At the nominal maximum of each prior.',13,muted)
for j,name in enumerate(['Poles','Bins','Min. gap (ppm)']):label([753,830,912][j],148,name,13,muted,700)
for i,row in enumerate(l for l in Path('edge.log').read_text().splitlines() if l.startswith('N bins')):
    n,b,h,f=row.split()[-4:]
    y=179+33*i
    line(754,y+9,1066,y+9)
    for j,word in enumerate([n,b,'%.3g'%float(f)]):label([757,839,945][j],y,word,15,[ink,teal,blue][j],600)
label(753,386,'The guaranteed gap shrinks as 1/N².',13,ink,700)
label(753,411,'Same threshold and calibrated source.',13,muted)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
