"""Exploratory certificate for an exact null deformation of six AP measurements."""
import z3 as z
from fractions import Fraction as Q
from pathlib import Path
bins = [Q(s.split()[1]) for s in Path('desi.txt').read_text().splitlines() if not s.startswith('#')]
lo,hi = Q('.706'),Q('.934')
assert len(bins)==6 and all(r<=lo or r>=hi for r in bins)
print('Gap',lo,hi,'midpoint',(lo+hi)/2)

# Null shape on x in [0,1] between two bins. g=(x^3(1-x)^3)'.
x, e, h, hp = z.Reals("x e h hp")
def G(t):return t**3*(1-t)**3
def g(t):return 3*t**2*(1-t)**2*(1-2*t)
def dg(t):return 6*t*(1-t)*(1-2*t)**2-6*t**2*(1-t)**2
def prove(label, formula):
    s=z.SolverFor('QF_NRA')
    s.add(z.Not(formula))
    result=s.check()
    print(label,result)
    assert result == z.unsat
prove('C1 join and integral',z.And(*[z.And(G(t)==0,g(t)==0,dg(t)==0)
                                    for t in (z.RealVal(0),z.RealVal(1))]))
prove('positive inverse expansion',z.Implies(z.And(x>=0,x<=1,h>=z.RealVal("1/4"),
     e>=-1,e<=1), h+e*g(x)>=z.RealVal("1/16")))
mid=z.RealVal('1/2')
prove('slope change',z.And(g(mid)==0,dg(mid)==-z.RealVal("3/8"),
       z.Implies(z.And(e!=0,h>0),-2*(hp+e*dg(mid))*h**3 != -2*hp*h**3)))
# AP continuum derivative, h = 1/E and j is the comoving distance.
j,F,Fp=z.Reals('j F Fp')
prove('continuum inverse', z.Implies(z.And(F*h==j,Fp*h+F*hp==h,h>0,F>0),
                                         (Fp-1)*h == -F*hp))
