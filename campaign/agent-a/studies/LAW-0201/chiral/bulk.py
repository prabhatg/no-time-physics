from itertools import product
import z3
from flint import arb as A,ctx
ctx.prec=160
u=z3.Reals('u v w z')
def run(label,*args):
 s=z3.SolverFor('QF_NRA')
 s.add(*args);assert s.check()==z3.unsat
 print(label,'unsat')
e=4*sum(t*(2-t) for t in u)+(2*sum(u)-1)**2
run('gap polynomial',e!=1+4*sum(u)+8*sum(t*y for i,t in enumerate(u) for y in u[:i]))
run('periodic gap',*[t>=0 for t in u],e<1)
for offset in [3,1,-3,-7,-11,-15]:
 sites=list(product([0,1],repeat=4))
 assert all(offset+4*sum(s)!=2 for s in sites)
 marks=[s for s in sites if offset+4*sum(s)<2]
 count=sum((-1)**sum(s) for s in marks)
 assert sum((-1)**sum(s) for s in sites)==0
 print('twice b0',offset,'preimages',len(marks),'degree',count)
# Arb inverse recurrence for columns centered and on both faces
a=A.pi()/8;lam=(a/400)**2
theta=2*(a/800).asin()
for n in [4,8,16,32,48,1580,1581]:
 t=[((A(j)+A('.5'))*theta).cos() for j in range(n)]
 den=theta.sin()*(n*theta).sin()
 for j in [0,n//2,n-1]:
  h=[-t[min(i,j)]*t[n-1-max(i,j)]/den for i in range(n)]
  for i,y in enumerate(h):
   v=(2-lam)*y-h[max(i-1,0)]-h[min(i+1,n-1)]-int(i==j)
   assert v.contains(0) and abs(v)<A('1e-30')
 print('shifted inverse recurrence',n)
