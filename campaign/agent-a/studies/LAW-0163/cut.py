from itertools import product
import sympy as sp
from flint import nmod_mat
import z3 as z
# Extract even shape block for the e01,e21 columns from each negative split
# of multiplication with row 10,12 (other position 1), then row 01,21.
a=sp.symbols('a0:12')
C,U,V=[sp.Matrix(2,2,a[i:i+4]) for i in (0,4,8)]
def entry(m):
 ones=tuple(i for i,h in enumerate(m) if h==1)
 i,j=[h//2 for h in m if h!=1]
 return {(1,2):C,(1,3):U,(2,3):V}[ones][i,j]
for f in [1,2]:
 g=3-f
 M=sp.zeros(2,4)
 for i,j in product(range(2),range(4)):
  m=[2*i,0,0,0];m[f]=1
  m[g],m[3]=(1,2*j) if j<2 else (2*(j-2),1)
  M[i,j]=entry(m)
 assert M==(C.row_join(U) if f==1 else C.row_join(V))
 print('block',f,M)
def pair(name):
 return sp.Matrix(4,2,sp.symbols(name+'0:8'))
L,K=pair('l'),pair('k')
J=sp.Matrix(list(L*C.row_join(U))+list(K*C.row_join(V))).jacobian(list(L)+list(K)+list(a))
def rank(A):
 t=A.rank()
 for p in (10009,10039):
  assert nmod_mat([list(map(int,x)) for x in A.tolist()],p).rank()==t
 return t

n=0
for l,m in product(range(3),repeat=2):
 for b in range(max(l,m),min(l+m,2)+1):
  for r,s in product(range(3-l),range(3-m)):
   sub={x:0 for x in list(L)+list(K)+list(a)}
   for i in range(l):sub[L[i,i]]=1
   for i in range(m):sub[K[i,b-m+i]]=1
   for i in range(r):sub[U[l+i,i]]=1
   for i in range(s):sub[V[([j for j in (0,1) if j not in range(b-m,b)][i]),i]]=1
   got=rank(J.xreplace(sub))
   T=r*(2-l-r)+s*(2-m-s)+2*(min(r,s,2-b)+r+s)
   jac=2*(b+l+m)+(4-l)*r+(4-m)*s
   upper=l*(6-l)+m*(6-m)-(l==m==b==1)+T+32-jac
   assert got>=jac and upper<=36
   if l==m==2:assert got==12
   print(l,m,b,r,s,'test rank',got,'lower rank',jac,'dimension upper',upper)
   n+=1
print(n,'rational stratum controls and both primes')
l,m,b,r,s=z.Ints('l m b r s')
q=z.Solver()
q.add(l>=0,m>=0,r>=0,s>=0,l+r<=2,m+s<=2,b>=l,b>=m,b<=l+m,b<=2)
low=lambda x,y:z.If(x<=y,x,y)
T=r*(2-l-r)+s*(2-m-s)+2*(low(r,low(s,2-b))+r+s)
jac=2*(b+l+m)+(4-l)*r+(4-m)*s
dim=l*(6-l)+m*(6-m)-z.If(z.And(l==1,m==1,b==1),1,0)+T+32-jac
q.add(z.Or(dim>36,z.And(dim==36,l+m<4)))
assert q.check()==z.unsat
print('higher dimension or different maximum unsat')
