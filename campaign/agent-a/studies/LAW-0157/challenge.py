"""Adversarial selection, anomalies and flavor bounds. No cohomology inputs."""
from itertools import permutations, product
from z3 import *
def check(label,constraints,expected=unsat):
 s=Solver();s.add(*constraints);r=s.check();print(label,r);assert r==expected
# Necessary mixed non-Abelian tests in units 2T(fundamental)=1.
# All matter in complete 16s with independent family charges.
# The deck or hypercharge contribution to an invariant cancels.
I=range(3)
def trial(n,rcharge,strict):
 q=[[Int('x%d%d'%(a,i)) for i in I] for a in range(n)]
 h=[Int('h%d'%a) for a in range(n)]
 k=[Int('k%d'%a) for a in range(n)]
 r=[int(a==0 and rcharge) for a in range(n)]
 def permits(vec):return And(*[(t-2*r[a])%3==0 for a,t in enumerate(vec)])
 cond=[And(x>=0,x<3) for x in sum(q,[])+h+k]
 for H in [h,k]:
  cond.append(Or(*[And(*[permits([q[a][i]+q[a][p[i]]+H[a] for a in range(n)]) for i in I]) for p in permutations(I)]))
 if strict:
  for a in range(n):
   A=4*sum(x-r[a] for x in q[a])
   cond.extend([(A+6*r[a])%3==0,(A+4*r[a]+h[a]+k[a]-2*r[a])%3==0])
 for i,j,l,m in product(I,repeat=4):
  if i==l:continue
  cond.append(Not(permits([sum(q[a][s] for s in (i,j,l,m)) for a in range(n)])))
 return cond
for n in (1,2):
 for R in (False,True):
  for strict in (False,True):
   check(f'Z3^{n} R={R} visible SU3,SU2 test={strict}',trial(n,R,strict),unsat if strict and not R else sat)
r=Int('r')
check('nontrivial deck R lift preserving volume',[r%3!=0,(2*r)%3==0])
# What if the light doublet and heavy antitriplet do not share a charge?
# Cubic invariance without unified charges is strictly weaker.
q,u,d,l,e,b,h,k=Ints('q u d l e b h k')
test=[(q+u+h)%3==0,(q+d+k)%3==0,(l+e+k)%3==0,(l+b+h)%3==0,
      (h+k)%3==0,(3*q+l)%3!=0,(2*u+d+e)%3!=0,(u+2*d+b)%3!=0]
check('relax SO10 charges, non-Abelian tests only',test+[q==0,u==0,d==0,l==1,e==2,b==2,h==0,k==0],sat)
# Positive masses and full ranks do not enforce simultaneous silence.
# Exterior alignment becomes a scalar triangle bound on two projections.
a,b,c,x,y,k=Reals('a b c x y k')
check('projector triangle, no two small projected tensors',
 [a>=0,b>=0,c>0,k>0,c<=a+b,x>=k*a,y>=k*b,2*x<k*c,2*y<k*c])
check('one orientation can be silent',[a==0,b==1,c==1,k==1,c<=a+b,x==k*a,y==k*b],sat)
s,t,m,n,K=Reals('s t m n K')
check('singular-value product lower bound',
 [s>0,t>0,m>0,n>0,K>0,s<=K,s*t>=m*n,t*K<m*n])
# No upper or lower bound from a nonzero holomorphic coefficient alone.
for p in [1,2,10,100,1000]:
 check(f'positive rescaling past target {p}',[a>0,b>0,a*a>p,b*b*p<1],sat)
