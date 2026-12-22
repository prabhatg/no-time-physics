"""Expected data vectors for the three prospective tests, no measured outcomes."""
from fall import bf,power
from z3 import *
# One extra mean residual with a normalized Gaussian prior in the stated coordinate.
for label,t,se,alt in [('top log mass',.10,.02,.07),('log g',.50,.08,.28),('solar fraction',.05,.006,.021)]:
    print(label,'tau %.4f targetSE %.4f test %.4f Z0/free at center %.5g at offset %.5g power %.6f'%
          (t,se,alt,bf(0,se,t),bf(alt,se,t),power(alt/se)))
# Conditional identities, not proofs of the proposed microscopic mechanisms.
a,b,g,f,r,x,u,v,k=Reals("a b g f r x u v k")
for label,c in [
 ('subtract Yukawa equations',[9*a+3*b-2*g==f,3*a+9*b==f,3*(a-b)!=g]),
 ('horizon postulate',[r>0,k>0,u==k*r,g*u==v*v,g*r*k!=v**2]),
 ('equal second column',[x<1,3*u*(1-x)==1,u!=1/(3*(1-x))])]:
    s=Solver()
    s.add(*c)
    print(label,s.check())
    assert s.check()==unsat
