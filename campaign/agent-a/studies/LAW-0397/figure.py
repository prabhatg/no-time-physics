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
import json
import numpy as np
from scipy.io import loadmat
for X in (0,575):
 s.append(f'<rect x="{X+12}" y="12" width="560" height="432" rx="12" fill="white"/>')
label(35,48,'One surviving direction at J₂ / J₁ = 0.20',21,ink,700)
label(35,75,'First positive covariance eigenvalue per site × 10⁶',15,muted)
label(613,48,'Open boundaries leave a large mismatch',21,ink,700)
label(613,75,'12-site interval in a 51-spin chain   /   inverse temperature Jβ',15,muted)
rows=[r.split() for r in Path('rings.log').read_text().splitlines() if r.startswith('  0.')]
d=loadmat('GroundStateBetas.mat',simplify_cells=True)['databulk'][4][1:-1]
from profile import folded
for k,(x0,x1,mx,xt,yt) in enumerate([(78,534,14,[14,16,18,20],range(0,15,2)),(653,1113,25,[1,3,5,7,9,11],range(0,26,5))]):
 def X(i):return x0+(i-xt[0])*(x1-x0)/(xt[-1]-xt[0])
 def Y(v):return 336-213*v/mx
 for t in yt:
  line(x0,Y(t),x1,Y(t))
  label(x0-11,round(Y(t)+5,2),str(t),14,muted,400,'end')
 for t in xt:label(round(X(t),2),358,str(t),14,muted,400,'middle')
 label((x0+x1)/2,382,['Ring size (sites)','Interior bond j'][k],14,muted,400,'middle')
 def curve(seq,col,pts):
  xx=np.linspace(x0,x1,len(seq))
  for i in range(1,len(seq)):line(xx[i-1],Y(seq[i-1]),xx[i],Y(seq[i]),col,2.3)
  if pts:
   for x,v in zip(xx,seq):dot(x,Y(v),col)
 if k==0:
  for i,(j,col) in enumerate(zip(['0.00','0.05','0.10','0.20'],[muted,'#9d6600',blue,teal])):
   v=[float(r[3])*1e6 for r in rows if r[0]==j]
   assert len(v)==4
   curve(v,col,True)
   label(58+i*124,105,'J₂ / J₁ = '+j,14,col,700)
  label(35,417,'At zero frustration the plotted level skips two nulls, elsewhere one.',14)
 else:
  label(650,104,'Joshi et al.',15,ink,700)
  label(800,104,'Folded profile',15,red,700)
  label(968,104,'Target fit',15,teal,700)
  curve(4*folded(np.arange(1,12),12),red,False)
  curve(json.load(open('target.json'))['12']['beta'],teal,True)
  for i,(_,v,e,_) in enumerate(d,1):
   line(X(i),Y(v-e),X(i),Y(v+e),ink,2)
   for w in (v-e,v+e):line(X(i)-4,Y(w),X(i)+4,Y(w),ink,2)
   dot(X(i),Y(v),ink)
  label(613,417,'Bars are the released errors. Target fit matches DMRG bond moments.',14)
Path('results.svg').write_text('\n'.join(s+['</svg>'])+'\n')
