"""Shape normals, Wilson choices, projected cubic and antisymmetrized quartic coordinates."""
from pairing import *
from itertools import combinations
from math import gcd,lcm
import json
def line(v,h):
 q,=dual(v,h)
 d=[hypersurface(h,q,polynomial([int(i==j) for j in range(12)]))[0] for i in range(12)]
 return [c/d[0] for c in d]
def mixed(A,B):
 a=A.to_list();b=B.to_list()
 return [[a[i][j]*b[k][l]-a[k][j]*b[i][l] for j,l in product(range(3),repeat=2)]
         for i,k in combinations(range(3),2)]
def den(x):return lcm(*[int(v.denominator) for v in x.to_list()],1)
def coordinates(M):
 L=M.to_list()
 d=lcm(*(den(a) for r in L for a in r))
 ints=[[tuple(map(int,pair(a*d))) for a in r] for r in L]
 g=gcd(*(i for r in ints for a in r for i in a))
 return [[(x//g,y//g) for x,y in r] for r in ints],(d,g)
def write(M,key,w):
 L,(d,g)=coordinates(M)
 for i,row in enumerate(L):
  for j,(a,b) in enumerate(row):
   w.writerow([key,i,j,a,b,g,d])
def atlas():
 P=polynomial(shape)
 data={name:[i for i in chars if restriction(v,i,P)] for v,name in [(special,'pair')]}
 assert data['pair']==[(1,0),(2,0)]
 assert all(line(cyclic,h)==[one]+[zero]*11 for h in data['pair'])
 print('old map: both weak characters require w0=0')
 planes=[]
 with open('planes.csv','w') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(['h','-h','i','a','b','g','d'])
  for h in chars[1:]:
   if h>opp(h):continue
   L=line(special,h)
   assert line(special,opp(h))==L
   planes.append(L)
   X,(d,g)=coordinates(dm([L]))
   for i,(a,b) in enumerate(X[0]):w.writerow([''.join(map(str,h)),''.join(map(str,opp(h))),i,a,b,g,d])
   val=sum((x*y for x,y in zip(L,shape)),zero)
   assert bool(val)==(h not in data['pair'])
   print('projective character',h,'vanishes',not val,'normal',X[0] if not val else 'see planes.csv')
 print('independent normals',dm(planes).rank())
 assert dm(planes).rank()==3
 N=dm(planes).transpose().nullspace().to_list()[0]
 print('circuit',[pair(x/N[0]) for x in N])
 assert all(N)
 h,t=(2,0),(2,1)
 A=yuk(special,h,t)
 with open('couplings.csv','w') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(['block','row','column','a','b','g','d'])
  for k,M in A.items():write(M,k,w)
  for k,r,s in [('QQQL','QQ','QL'),('uude','ue','ud')]:
   D=dm(mixed(A[r],A[s]))
   print(k,'rank',D.rank(),'nonzero of 27',sum(bool(x) for R in D.to_list() for x in R))
   assert D.rank()==3
   write(D,k,w)
 with open('bases.json','w') as file:
  record={'map':special,'shape':shape,'indices':Pbasis}
  record['families']={str(u):family(special,u) for u in chars}
  record['duals']={str(u):[[i,m,pair(a)] for (i,m),a in dual(special,u)[0].items()] for u in chars[1:]}
  print(json.dumps(record,separators=(',',':')),file=file)
 n=0;m=0
 with open('wilson.csv','w') as file:
  w=csv.writer(file,lineterminator='\n')
  w.writerow(['h','t','light_at_w',*blocks,'QQQL','uude'])
  for h,t in product(chars[1:],repeat=2):
   if t in [h,opp(h)]:continue
   A=yuk(special,h,t)
   keep=h in data['pair'] and t not in data['pair']
   ranks=[M.rank() for M in A.values()]
   for r,s in [('QQ','QL'),('ue','ud')]:ranks.append(dm(mixed(A[r],A[s])).rank())
   assert ranks==[3]*10
   n+=1;m+=keep
   w.writerow([''.join(map(str,h)),''.join(map(str,t)),int(keep),*ranks])
 print('Wilson settings',n,'with pair at w and no triplets',m)
 assert (n,m)==(48,12)
if __name__=='__main__':atlas()
