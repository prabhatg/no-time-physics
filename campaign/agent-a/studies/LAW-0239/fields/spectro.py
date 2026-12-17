"""Retrospective, conditional double ratio. SI frequencies enter only as ratios."""
from fractions import Fraction as F
from z3 import SolverFor, Real, RealVal, unsat, sat

fh = F(13674327, 6165209316258)   # Beyer (7.4)/(7.3), both kHz
fm = F(4463302765, 2455528941000000)
ratio = fm/fh
print('FS/G(H), HFS/G(Mu), Mu/H',float(fh),float(fm),float(ratio))
u0=F(510001,1000000)
for u in [F(1),u0]:
    r=F(206768,1000)
    # Divide Mu Fermi ratio by H Dirac fine structure ratio
    pred=F(64*24,9)*r/(1+r)**2/u**2
    print('u',float(u),'double ratio',float(pred),'free moment multiplier',float(ratio/pred))
    for free in [False,True]:
        x,h,m,b=[Real(k) for k in ('mass','h','m','b')]
        sl=SolverFor('QF_NRA')
        sl.add(200<=x,x<=215,4<=5*h,5*h<=6,4<=5*m,5*m<=6,b>0)
        if not free:
            sl.add(b==1)
        sl.add(9*RealVal(str(ratio*u**2))*h*(1+x)**2==64*24*x*m*b)
        verdict=sl.check()
        print('additional free magnetic multiplier',free,verdict)
        assert verdict==(sat if free or u==1 else unsat)
print('pure electric scale at fixed coupling',float(u0**2),'magnetic enhancement at fixed FS/G',float(1/u0**2))
