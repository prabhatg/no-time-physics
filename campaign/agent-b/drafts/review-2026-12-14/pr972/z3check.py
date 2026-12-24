from z3 import *
# release: with u,v,a,b>0 and a!=b, beta>0 and D strictly between a and b
u,v,a,b=Reals('u v a b'); C=u+v; A=u*a+v*b; D=a*b*C/A
s=Solver(); s.add(u>0,v>0,a>0,b>a, Or(D<=a, D>=b)); print("released gap outside (a,b)?", s.check())
# exact zero-cost needed: adding eps*A h^2/2 gives nonzero lowest squared mass of sign(eps)
e=Real('e'); s=Solver(); s.add(e!=0, e*e==0); print("massless survives eps!=0 (toy)?", s.check())
# Planck bound: R/lP <= sqrt(24 C0) < 4 for C0<=0.6
C0=Real('C0'); s=Solver(); s.add(C0>0, C0<=Q(6,10), 24*C0>=16); print("R >= 4 lP possible for C0<=0.6?", s.check())
