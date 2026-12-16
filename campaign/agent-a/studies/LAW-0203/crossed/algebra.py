"""Finite coefficient identities. Symbols in the first block live in a free associative algebra."""
from collections import Counter
from itertools import product
import z3 as z
# (2/i)K = 2 H d + H' + C, C = -2 i connection.
# Pair (monomial in matrices, power of right-acting derivative)
def H(k):return Counter({(('H'+str(k),),0):1})
def K(k):return Counter({(('H'+str(k),),1):2,(('dH'+str(k),),0):1,(('C'+str(k),),0):1})
def mul(f,g):
 out=Counter()
 for (s,r),x in f.items():
  for (t,u),y in g.items():
   assert r<=1
   out[s+t,r+u]+=x*y
   if r:
    for j,a in enumerate(t):
     out[s+t[:j]+('d'+a,)+t[j+1:],u]+=x*y
 return out
def com(f,g):
 out=mul(f,g);out.subtract(mul(g,f));return out
def trace(f):
 out=Counter()
 for (m,j),v in f.items():
  if v:
   assert j==0
   out[min(m[k:]+m[:k] for k in range(len(m)))]+=v
 return out
for p in range(5):
 # commuting multiplier P. Only derivative acting on P contributes.
 assert Counter({(w,d-1):v for (w,d),v in K(p).items() if d})==H(p)+H(p)
 actual=Counter()
 expected=Counter()
 for j in range(p+1):
  actual.update(com(K(j),H(p-j)))
  expected.update(mul(Counter({((),1):1}),mul(H(j),H(p-j))))
 assert trace(actual)==trace(Counter({i:v for i,v in expected.items() if i[1]==0}))
 print('order',p,'[K,P] and tr(2[K,H]/i)=tr(dH²) checked')
def check(name,*conds):
 s=z.SolverFor('QF_NRA')
 s.add(*conds)
 assert s.check()==z.unsat
 print(name,'unsat')
# Dirac spin on-shell density/current after removing Jacobian and charges
E,e,k,p,j=z.Reals('E e k p j')
check('Born shell',e>0,E>0,E*E==1+p*p+k*k,e*e==1+k*k,j*e==E,
      E*j*((1+p*p)-(k*k+p*p))*e!=E*E*(1-k*k))
# Independent spin check using compact projector formulae
check('projector density',E*E==1+p*p+k*k,E*E+1+p*p-k*k!=2*(1+p*p))
check('projector current',E*E==1+p*p+k*k,E*E-1+p*p+k*k!=2*(p*p+k*k))
d,f,g,a=z.Reals('d f g a')
check('common trace',d*f==a,d*g==a,f!=g,a!=0)
P,M,N,x,v,w,A,B,C,U,V=z.Reals('P M N x v w A B C U V')
# P² T1 T2 = -P² j.j - (q1²+q2²) J+J+/2
# using Ward relations to remove minus components
D=(2*x*U-M*A)*B+(2*x*V-N*B)*A-2*P*U*V
check('transverse projection',v==P*M-x*x,w==P*N-x*x,
      2*(P*U-A*x)*(P*V-B*x)!=-P*D-(v+w)*A*B)
check('instantaneous cancellation',
 v-w==P*(M-N),2*U==-2*P*P*C-(v+w)*A*B,
 4*v*w*A*B+2*(v+w)*U!= -2*P*P*C*(v+w)-P*P*A*B*(M-N)*(M-N))
