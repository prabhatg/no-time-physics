"""Deterministic SVG built from the replay logs."""
from pathlib import Path
from math import log10
ink='#192e45';muted='#476176';grid='#d6e0e8';blue='#205c96';teal='#037864';red='#ae402c'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="457" viewBox="0 0 1160 457"><rect width="1160" height="457" fill="#f7f9fb"/>']
def label(x,y,t,size=14,col=ink,weight=400,anc='start'):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{anc}">{t}</text>')
def line(x,y,r,t,col=grid,width=1):
    s.append(f'<path d="M{x:.2f} {y:.2f} L{r:.2f} {t:.2f}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,col):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="white"/>')
from scipy.io import loadmat
import numpy as np
data=loadmat('GroundStateBetas.mat',simplify_cells=True)['databulk'][4][1:-1]
rows=[r.split() for r in Path('chain.log').read_text().splitlines() if r.startswith('34 ')]
fit=float([r for r in Path('ions.log').read_text().splitlines() if r.startswith('Ground 12 ')][0].split()[4])
for X in (0,575):
 s.append(f'<rect x="{X+12}" y="12" width="560" height="432" rx="12" fill="white"/>')
label(38,48,'The low gap can hide an operator error',21,ink,700)
label(38,73,'Half-filled ring, 34 sites   /   discrepancy in percent',15,muted)
label(615,48,'The ion profile misses the ideal slope',21,ink,700)
label(615,73,'Joshi et al. (2023), Fig. 2b   /   12 sites in the bulk',15,muted)
for k,(x0,x1,mx,xt,yt) in enumerate([(78,534,7,[2,5,8,11,14,17],range(8)),(653,1113,25,[1,3,5,7,9,11],range(0,26,5))]):
 def X(i):return x0+(i-xt[0])*(x1-x0)/(xt[-1]-xt[0])
 def Y(v):return 336-213*v/mx
 for t in yt:
  line(x0,Y(t),x1,Y(t))
  label(x0-11,round(Y(t)+5,2),str(t),14,muted,400,'end')
 for t in xt:label(round(X(t),2),358,str(t),14,muted,400,'middle')
 label((x0+x1)/2,382,['Interval length (sites)','Interior bond j'][k],14,muted,400,'middle')
 def curve(seq,col,pts):
  for i,v in enumerate(seq):
   if i:line(X(i+xt[0]-1),Y(seq[i-1]),X(i+xt[0]),Y(v),col,2.4)
  if pts:
   for i,v in enumerate(seq):dot(X(i+xt[0]),Y(v),col)
 if k==0:
  curve([abs(float(r[3]))*100 for r in rows],teal,True)
  curve([float(r[4])*100 for r in rows],red,True)
  label(78,103,'Lowest gap',15,teal,700)
  label(220,103,'Full generator (Frobenius)',15,red,700)
  label(38,419,'At 17 sites the two discrepancies differ by a factor of 36.',15)
 else:
  label(653,103,'Measured Jβ',15,ink,700)
  label(814,103,'Ideal 2π',15,teal,700)
  label(950,103,'Fitted 10.23',15,red,700)
  j=np.arange(1,12)
  for a,col in [(2*np.pi,teal),(fit,red)]:curve(a*2/np.pi*j*(12-j)/12,col,False)
  for i,(_,v,e,_) in enumerate(data,1):
   line(X(i),Y(v-e),X(i),Y(v+e),ink,2)
   for w in (v-e,v+e):line(X(i)-4,Y(w),X(i)+4,Y(w),ink,2)
   dot(X(i),Y(v),ink)
  label(615,419,'Bars show reported errors. The fitted curve also fails.',15)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
