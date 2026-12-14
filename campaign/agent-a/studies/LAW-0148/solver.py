"""Exact real closed field checks. The linear algebra does not assume reality."""
from z3 import *
r,s,j,l,t=Reals('r s j l t')
S=r+s
F=[-549*r-276*s-148*j+111*l+275*t*t,
   -276*r-549*s+148*j-111*l+275*t*t,
   -148*r+148*s-96*j+72*l,
   111*r-111*s+72*j-54*l]
G=18+2*t*S
terms=[r,s,j,l]
q550=Sum(*[u*f for u,f in zip(terms,F)])-275*S*t*t
p550=q550+550*(S*t*t+18*t)
def check(tag,conditions,want):
    a=SolverFor('QF_NRA')
    a.set(timeout=20000)
    a.add(*conditions)
    ans=a.check()
    print(tag,ans,flush=True)
    assert ans==want
crit=[v==0 for v in F]+[G==0]
normal=[r==s,3*r==t*t,4*j==3*l,2*t*t*t==-27]
check('order six with nonzero null direction',crit+[j==3,l==4],sat)
check('order six outside normal form',crit+[Not(And(*normal))],unsat)
check('normal form violating order six',normal+[Not(And(*crit))],unsat)
check('nonnegative real T',crit+[t>=0],unsat)
check('zero gradient but wrong Euler value',crit+[8*p550!=550*108*t],unsat)
check('zero gradient with zero potential',crit+[p550==0],unsat)
check('critical point after deleting the 18 term',[v==0 for v in F]+[2*t*S==0,p550-550*18*t==0],sat)
# Independent of M. The Euler argument also tests branches over C
# by splitting T and S into real and imaginary parts.
tr,ti,sr,si=Reals('tr ti sr si')
h=[18+2*(tr*sr-ti*si)==0,2*(tr*si+ti*sr)==0]
check('complex projected zero',h+[108*tr==0,108*ti==0],unsat)
check('complex conjugate branches exist',[2*(tr**3-3*tr*ti**2)==-27,3*tr**2*ti-ti**3==0,ti!=0],sat)
delta=Real('delta')
check('unfixed potential offset can defeat exclusion',crit+[p550+550*delta==0],sat)
check('allowing an unrelated radial term',crit+[108*t+delta==0],sat)
