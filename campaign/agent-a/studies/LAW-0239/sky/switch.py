"""Thermal trace inputs as in switch.md, energies in MeV."""
from math import sqrt
from z3 import SolverFor, Reals, unsat
rho=1.e18*299792458**2/(1.602176634e-13)*(1.973269804593025e-13)**3
rates=[]
print('sample, trace [MeV^4], q-1 at b=1, floor on K^1/4 [MeV] at q-1<=.01')
for label,d in [('star',rho),('QCD',4.05*204**4)]+[('EW'+str(a),a*160000**4) for a in [.2,.4,.8]]:
    R=d/rho
    rates.append(R)
    print(label,*['%.10g'%x for x in (d,R,(d/.04)**.25)])
for b in [0,1]:
    a,c=[v/(4*(1+b*v)) for v in (rates[1],rates[3])]
    print('b, F fixed, F common gain profiled, F free gains',b,'%.10g'%((a*a+c*c)*1.e4),'%.10g'%((a-c)**2*5.e3),0)
b,R=Reals('b R')
z=SolverFor('QF_NRA')
z.add(b>=.01,R>=1,b*R<.01)
print('star shift >=1 percent with smaller hot shift for R>=1',z.check())
assert z.check()==unsat
