from itertools import product
from math import comb,cosh
N=12
C='#0d746e';P='#53469c';I='#132e44';G='#d7e2e9'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="580" viewBox="0 0 1060 580" role="img" aria-label="Distant response switches sign when the particle count changes."><rect width="1060" height="580" fill="#f8fafc"/>']
def line(x,y,X,Y,col=G,width=1):
 s.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{col}" stroke-width="{width}"/>')
def dot(x,y,c,r=5):
 s.append(f'<circle cx="{x}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def txt(x,y,t,n=17,color=I,b=400,anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{n}" font-weight="{b}" text-anchor="{anchor}" fill="{color}">{t}</text>')
txt(42,41,'Removing one interaction can reverse a distant response',26,b=700)
txt(42,73,'12 switches, 24 fermion modes   /   equal site energies   /   kBT = J / 20',18)
txt(42,122,'Ground configurations',19,b=700)
for row,(k,c) in enumerate([(12,C),(6,P)]):
 y=180+177*row
 txt(42,y-22,f'{k} particles',18,c,700)
 for i in range(N):
  t=1 if row==0 else 1-i%2
  line(54+32*i,y,54+32*(i+t),y+60,c,3)
  dot(54+32*i,y,I,5)
  dot(54+32*i,y+60,I,5)
 dot(438,y+60,I,5)
 txt(54,y+85,'0',14,anchor='middle')
 txt(438,y+85,'0',14,anchor='middle')
 txt(54,y+110,'One input per receiver' if not row else 'Alternating empty and double inputs',16,c)
txt(42,520,'Top row of dots shows sources. Receiver 0',15)
txt(42,542,'appears at both ends of the unrolled ring.',15)
line(472,100,472,550)
txt(509,122,'Chance of following the pinned switch',19,b=700)
for j in range(5):
 y=450-j*70
 line(563,y,1003,y)
 txt(555,y+5,f'{25*j}%',15,anchor='end')
for i in range(N):txt(563+40*i,476,f'{i}',14,anchor='middle')
txt(780,505,'Switch index from the pin',16,anchor='middle')
# Independent wall-count calculation of the profiles
for r,(k,col) in enumerate([(12,C),(6,P)]):
 def wt(d):
  a=[1.]+[0.]*k
  for q,m in enumerate([d//2,N-d,d//2]):
   for _ in range(m):
    a=[v+(2*cosh(20*q**.5)*a[i-1] if i else 0)+(a[i-2] if i>1 else 0) for i,v in enumerate(a)]
  return a[k]
 v=[wt(d) for d in range(0,N+1,2)]
 p=[0.]*N
 for u in product([0,1],repeat=N-1):
  x=(1,)+u
  w=v[sum(x[i]!=x[i-1] for i in range(N))//2]
  for i in range(N):p[i]+=w*x[i]
 points=[(563+i*40,round(450-280*y/p[0],3)) for i,y in enumerate(p)]
 for a,b in zip(points,points[1:]):line(*a,*b,col,2)
 for i,(x,y) in enumerate(points):dot(x,y,col,6 if r==0 else 4)
 assert abs(p[5]/p[0]-[.99942901,.01720021][r])<1e-7
 dot(540+r*238,540,col)
 txt(554+r*238,546,['12 particles','6 particles'][r],16,col,700)
open('response.svg','w').write('\n'.join(s+['</svg>'])+'\n')
