from pathlib import Path
import csv
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="430" viewBox="0 0 1100 430"><rect width="1100" height="430" fill="#f6f9fc"/>']
ink,blue,red,teal,grid='#152e49','#205ba8','#b74428','#00766e','#ccd8e5'
def text(x,y,t,size=14,c=ink,weight=400,align='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial,sans-serif" text-anchor="{align}" font-size="{size}" font-weight="{weight}">{t}</text>')
def line(x,y,a,b,c=grid,w=1):
 s.append(f'<path d="M{x:.2f} {y:.2f} L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{c}" stroke="white"/>')
def data(f):return list(csv.DictReader(Path(f+'.tsv').read_text().splitlines(),delimiter='\t'))
from locus385 import lip
from math import pi,sqrt
text(22,33,'LAW-0386     /     What changes when the spectral sign is enforced?',21,ink,700)
for x,label in [(22,'01    Equation spectrum'),(397,'02    Matter transmission'),(750,'03    Static potential')]:text(x,79,label,17,ink,700)
def chart(left,Y,vals):
 for val in vals:
  line(left,Y(val),left+272,Y(val))
  text(left-6,Y(val)+4,'%g'%val,12,ink,400,'end')
def plot(dat,col,width):
 pts=' '.join('%.2f,%.2f'%v for v in dat)
 s.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{width}"/>')
X=lambda x:62+272*x/35
Y=lambda z:252-77*z
text(22,105,'Imaginary part of K divided by π',14)
chart(62,Y,[-1,0,1])
v=[]
for j in range(701):
 x=j/20
 if j==0:y=0
 else:
  d,e,f,g=lip(x)
  y=float((d+e/50+3*f/100).imag)/(pi*sqrt(6)/4*1.05)
 v.append((x,y))
plot([(X(t),Y(q)) for t,q in v],red,2.4)
plot([(X(t),Y(max(0,q)/1.04539704782925)) for t,q in v],teal,2)
for t in range(0,36,5):text(X(t),350,t,12,ink,400,'middle')
text(22,380,'Finite',14,red,700)
text(86,380,'Completed',14,teal,700)
text(22,402,'s = squared mass in nonlocal units',14)
text(397,105,'Mean and 95% interval at highest dose',14)
Y=lambda z:319-1300*(z-.91)
chart(439,Y,[.92,.95,.98,1,1.04])
line(439,Y(1),711,Y(1),ink,1.5)
def bar(x,y,a,b,col):
 line(x,a,x,b,col,3)
 line(x-6,a,x+6,a,col,2)
 line(x-6,b,x+6,b,col,2)
 if y is not None:dot(x,y,col)
r=next(row for row in data('stats') if row['name']=='corrected' and row['p']=='2' and row['e']=='24')
bar(479,Y(.9493194),Y(.9327642),Y(.9658747),red)
bar(572,*[Y(float(r[j])) for j in ('mean','low95','high95')],teal)
import numpy as np
from scipy.stats import t
v=np.array([float(r['records_only']) for r in data('records') if r['host']=='2' and r['logN']=='24'])
delta=t.ppf(.975,31)*v.std(ddof=1)/sqrt(32)
bar(673,Y(v.mean()),Y(v.mean()-delta),Y(v.mean()+delta),blue)
text(479,351,'Minima',13,red,700,'middle')
text(572,351,'Full past',13,teal,700,'middle')
text(673,351,'Full past',13,blue,700,'middle')
text(397,380,'Red and green use the host redshift.',14)
text(397,402,'Blue infers redshift from order counts.',14)
text(750,105,'Certified point-source multiplier bounds',14)
Y=lambda z:326-525*(z-1)
chart(792,Y,[1,1.1,1.2,1.3])
rows=[list(map(float,t.split()[1:])) for t in Path('static.log').read_text().splitlines() if t.startswith('endpoints')]
for i,(l,h) in enumerate(rows):
 x=838+90*(i%3)
 bar(x+(-8 if i<3 else 8),None,Y(l),Y(h),red if i<3 else teal)
 if i<3:text(x,350,[1,3,10][i],12,ink,400,'middle')
text(750,380,'Finite',14,red,700)
text(815,380,'Completed',14,teal,700)
text(750,402,'Point separation r / nonlocal length L',14)
Path('results.svg').write_text(''.join(s)+'</svg>\n')
