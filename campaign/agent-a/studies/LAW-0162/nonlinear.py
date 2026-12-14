"""Exact projected rank on a family of five transported tetraquadric extensions."""
from ast import literal_eval
from itertools import product
import sympy as s
from flint import nmod_mat
import z3
corner=dict(literal_eval(next(x.split('nonzero ')[1] for x in open('tetra/census.log') if x.startswith('shape sharp nonzero '))))
C=s.Matrix(4,4,lambda i,j:corner['%d%d%d%d'%(j//2*2,j%2*2,i//2*2,i%2*2)])
print('corner',C,'det',C.det())
t=s.Symbol('t')
def mat(c):return s.Matrix(2,2,s.symbols(c+'0:4'))
M,R,N=map(mat,'mrn')
par=list(M)+list(R)+list(N)+[t]
at=dict(zip(par,list(s.eye(2))*3+[1]))
A={(1,2):t*M,(2,3):t*N,(1,3):t*N.T*R,
   (0,2):-t**2*M,(0,1):-t**2*R.T*M,(0,3):-t**2*N.T*R}
vec=lambda b:s.Matrix(list(b))
v=C.inv()*vec(A[0,1])
z=(vec(A[2,3]).T*v)[0]
P=corner.copy()
P['1111']=z
for (i,j),a in A.items():
 for x,y in product(range(2),repeat=2):
  b=iter([2*x,2*y])
  P[''.join('1' if l in (i,j) else str(next(b)) for l in range(4))]=a[x,y]
assert len(P)==41
for i,K in [(1,t*s.eye(2)),(2,t*R)]:
 H=s.zeros(9)
 for m,c in P.items():
  j,k=[a for a in (1,2,3) if a!=i]
  H[3*int(m[j])+int(m[k]),3*int(m[0])+int(m[i])]=c
 e=s.zeros(9,2)
 for l in (0,1):
  e[3+2*l,l]=1
  for u in (0,1):e[6*u+1,l]=K[u,l]
 assert (H*e).applyfunc(s.expand)==s.zeros(9,2)
 print('01/02 minus identities',i,18)
 if i==1:
  b=s.eye(9)[:,4]
  for j,row in enumerate((0,2,6,8)):b[row]=-v[j]
  assert (H*b).applyfunc(s.expand)==s.zeros(9,1)
  print('plus identities',9)
odd=sorted(m for m in P if m[0]=='1')
out=s.Matrix([P[m] for m in odd])
base={a:b for a,b in at.items() if a!=t}
print('odd order',odd)
print('arc',list(out.subs(base)))
J=out.jacobian(par).subs(base)
assert J.subs(t,0)==s.zeros(13)
# Twelve rows have t^2 in matrix columns, t in last column; last has one extra.
Q=J.subs(t,1)
print('det constant',Q.det(),'Z constant',z.subs(at))
assert Q.det() and z.subs(at)
for i,m in enumerate(odd):
 for j in range(13):
  assert s.expand(J[i,j]-Q[i,j]*t**(2+(m=='1111')-(j==12)))==0
print('Jacobian determinant',Q.det()*t**26)
for p in (10009,10039):
 G=nmod_mat([[int(x.p)*pow(int(x.q),-1,p)%p for x in row] for row in Q.tolist()],p)
 print('rank/det',p,G.rank(),int(G.det()))
 assert G.rank()==13
x=z3.Reals(' '.join('q'+str(i) for i in range(13)))
solver=z3.Solver()
for row in Q.tolist():solver.add(sum(z3.RealVal(str(a))*b for a,b in zip(row,x))==0)
solver.add(z3.Or(*[a!=0 for a in x]))
assert solver.check()==z3.unsat
print('projected null unsat')
