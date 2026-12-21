from pathlib import Path
import numpy as np
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="526" viewBox="0 0 1080 526"><title>Radiation transfer and the 36 DESI inequalities</title><rect width="1080" height="526" fill="#f6f8fc"/>']
ink='#162d45';muted='#475e74';red='#ae4c2b';green='#067567';blue='#315ea3'
def text(x,y,label,n=15,color=ink,w=400):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{w}" fill="{color}" font-size="{n}">{label}</text>')
def line(x,y,u,v,col='#d4dee8',width=1):
 s.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" stroke-width="{width}"/>')
def point(x,y,r,col):
 s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
text(34,42,'Two tests with different kinds of evidence',28,ink,700)
line(530,80,530,483)
text(34,94,'Simulated light-cone amplitude',21,ink,700)
text(34,123,'Interior replication  /  32 independent calibrations',15,muted)
text(562,94,'DESI DR2 distance measurements',21,ink,700)
text(562,123,'Largest violation among 36 inequalities',15,muted)
def left(x):return round(77+400*(x-.65)/.55,1)
for x in [.7,.8,.9,1,1.1]:
 line(left(x),153,left(x),344,green if x==1 else '#d4dee8',2 if x==1 else 1)
 text(left(x)-11,369,f'{x:.1f}',14,muted)
d=np.genfromtxt('interior.tsv',names=True)
for k,y,c in [('raw',202,red),('corrected',300,green)]:
 for i,v in enumerate(d[k]):point(left(v),y-15+((i*13)%31),3.2,c)
 x=left(d[k].mean())
 line(x,y-27,x,y+27,ink,3)
 text(35,y-30,k.title(),15,c,700)
 text(x-31,y+45,'%.3f'%d[k].mean(),15,ink,700)
text(34,416,'Target = 1. Each dot is one preparation.',16)
text(34,446,'14 of 32 corrected readings lie within 0.03.',16)
def right(t):return round(610+51*(t+5.8),1)
for x in [-5,-3,-1,0,1,2]:
 line(right(x),159,right(x),345,muted if x==0 else '#d4dee8')
 text(right(x)-5,369,x,14,muted)
for i,l in enumerate(Path('survey.log').read_text().splitlines()[:36]):
 val=float(l.split()[-1])
 point(right(val),round(164+5*i,1),4 if i<6 else 3,red if i==2 else blue if i<6 else muted)
line(right(2.8507992),148,right(2.8507992),345,red,2)
text(882,148,'5% cutoff  2.85',14,red,700)
text(1001,191,'2.67',14,red,700)
text(614,395,'Signed deviation in standard errors',15,muted)
text(562,431,'Global p = 0.0821. The test does not reject',16)
text(562,457,'nonacceleration at the 5% threshold.',16)
text(35,502,'LAW-0384     /     Synthetic scalar response at left. Observed BAO data with Gaussian covariance at right.',15,muted)
Path('results.svg').write_text(''.join(s)+'</svg>\n')
