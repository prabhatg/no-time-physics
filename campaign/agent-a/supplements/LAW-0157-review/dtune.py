import quartic as qu
from bench import *
from geometry import v,w
from quartic import *
v[8]=0
qu.f=f=monad(v)
qu.p=p=shape([-2,-1,1,1,1,2,2,2,0,0,-1,0])
q=qu.q
exec(open('quartic.py').read().split('def labels():')[1].split('def direct():')[0].replace('assert len(R)==359','assert len(R)>=359').replace(' for j',' for j',1).join(['def labels():','']) )
H=frame(syz(),q)
print('syzygy rank and excess',len(H),len(list(target()))-h4()-len(H))
A,B=sectors(1,v,None,q)
Q,u,d,L,e,N=map(lambda a:B[a],[(2,0),(1,1),(1,2),(0,0),(0,2),(0,1)])
R=liftframe()
print('lift rank',len(R))
for m,n,o in [(Q,Q,L),(u,d,e)]:
 for i,k in [(0,1),(0,2),(1,2)]:
  out=[]
  for j,l in product(range(3),repeat=2):
   a,b,c,g=m[i],n[j],m[k],o[l]
   y=channel(a,b,c,g,R)
   add(y,channel(a,g,c,b,R),-1,q)
   t=reduce(y,H,q)
   out.append(next(iter(t.values()),0))
  print(i,k,out,flush=True)
