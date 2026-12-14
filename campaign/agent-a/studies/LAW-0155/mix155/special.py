from verify import *
from find import D,red
def matrix(v):
 return sum((c*d for c,d in zip(v,D)),np.zeros((14,15),dtype=np.int64))
import numpy as np
def check_hensel():
 p=7
 v=[6,1,6,3,6,3,5,5,2,2,1,5,2,2,5,2,5,2,1,5,1]
 P={i:int(w) for r,w in zip(mons,v) for i in {r,dual(r)}}
 check(P,p)
 L=[(-1,0,0,1),(-1,-3,2,2),(0,1,-1,0),(1,1,0,-2),(1,1,-1,-1)]
 degs=L+[tuple(a+sign*b for a,b in zip(u,w)) for u in L for w in L if u!=w for sign in (1,-1)]
 cnt=0
 for d in set(degs):
  A=line(tuple(i-2 for i in d));B=line(d)
  if not A or not B or sum(i<=0 for i in d)!=sum(i<0 for i in d):continue
  G=np.array([[P.get(tuple((b-a if i>=0 else a-b) for i,a,b in zip(d,x,y)),0) for x in A] for y in B],dtype=np.int64)
  assert len(red(G,p)[2])==min(G.shape),d
  cnt+=1
 print('all line-bundle differential ranks maximal',cnt)
 G=matrix(v);U,N,A=red(G,p)
 assert len(A)==12 and len(red(G[:12],p)[2])==12
 assert not (U@G%p).any() and not (G@N%p).any()
 J=(U@D@N).reshape((21,6)).T
 B=red(J,p)[2]
 assert len(B)==6
 rem=[j for j in range(15) if j not in A]
 def eq(v):
  M=Matrix(matrix(v).tolist());P=M[:12,A];a=P.det()
  assert a%p
  return [int(c) for c in ((M[12:,rem]-M[12:,A]*P.inv()*M[:12,rem])*a)]
 f=eq(v); assert not any(x%p for x in f)
 jac=Matrix.hstack(*(Matrix([(u-w)//7%7 for u,w in zip(eq([x+7*(i==k) for i,x in enumerate(v)]),f)]) for k in B))
 print('pivots',A,'variables',B,'Jacobian det modulo 7',jac.det()%7)
 assert jac.det()%7
 for n in range(1,5):
  g=eq(v);assert all(u%7**n==0 for u in g)
  step=-jac.inv_mod(7)*Matrix([u//7**n for u in g])
  for k,b in zip(B,step):v[k]+=int(b%7)*7**n
 assert all(u%7**5==0 for u in eq(v))
 print('Hensel through 7^5',v)
if __name__=='__main__':
 certify()
 p=equation(9331)
 check(p,10007);normal=cohom(p)
 q=[-11834,445348,641319,676821,-142008,-258225,89496,-120659,2376,47520,-7920,3960,1584,3960,297,99,891,297,-792,1584,2376]
 P={i:w for r,w in zip(mons,q) for i in {r,dual(r)}}
 check(P,10007);assert cohom(P)==normal
 M,B=mats(P)
 assert Matrix([[3,0,3,0,-3,-1,1,0,0,3,3,-1]])*M==B[0][:1,:]
 assert probe(P)==(12,1)
 print('rank 1 witness verified')
 check_hensel()
