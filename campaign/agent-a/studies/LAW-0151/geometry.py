from itertools import combinations,product
from math import comb,prod
from collections import Counter
D=(1,1,1,1,5)
Q=((1,0,0,0,1),)*2+((0,1,0,0,1),)*2+((0,0,1,2,1),(0,0,1,0,1))
L=[(1,1,1,0,-1),(1,1,-1,1,-1),(0,0,-2,1,0),(0,-2,1,-1,1),(-2,0,1,-1,1)]
def plus(*l):return tuple(map(sum,zip(*l)))
def neg(a):return tuple(-i for i in a)
def terms(l,ids=range(6)):
 for n in range(len(ids)+1):
  for m in combinations(ids,n):
   z=plus(l,*(neg(Q[i]) for i in m))
   if any(-d<=i<0 for d,i in zip(D,z)):continue
   q=sum(d for d,i in zip(D,z) if i<0)
   h=prod(comb(i+d,d) if i>=0 else comb(-i-1,d) for d,i in zip(D,z))
   yield ''.join(str(j+1) for j in m),q-n,h,z
if __name__=='__main__':
 for n,l in [(str(i+1),a) for i,a in enumerate(L)]+[(str(i+1)+str(j+1),plus(L[i],L[j])) for i,j in combinations(range(5),2)]+[('S'+str(i+1)+str(j+1),plus(L[i],neg(L[j]))) for i,j in product(range(5),repeat=2) if i!=j]:
  print(n,' '.join((m or '-')+':'+str(q)+'/'+str(h) for m,q,h,_ in terms(l)))
