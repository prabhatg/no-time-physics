from fractions import Fraction as Q
from z3 import Real, SolverFor, Or, RealVal, sat, unsat
import sympy as sp
def solve(label,prediction,expected):
    z=SolverFor('QF_NRA')
    z.set(timeout=4000)
    z.add(prediction)
    status=z.check()
    print(label,status)
    assert status==expected
    return z.model() if status==sat else None
y,p,r,x,e,u=[Real(s) for s in 'yprxeu']
solve('no sign cancellation in convexity',[p>0,r>0,x>0,y!=0,e*p*r==2*x*x*y*y,e<=0],unsat)
solve('cap bound',[p>0,p<=1,x>0,y>=0,e*p==x*y,e<x*y],unsat)
solve('per-setting transfer rival',[p==524,r==97,u>0,u*p*13==68*r],sat)
solve('one percent transfer cannot hide deficit',[p==524,r==97,u>=.99,u*p*13==68*r],unsat)
# Rank one G=H-t ww^T/(w^T H^-1 w), w=(1,y).
def query(h,eps,t):
    rat=lambda z:RealVal(str(z))
    d=1+y*y/rat(h)
    cons=[]
    for a in [0,Q(3,4)]:
        j=rat(Q(1,1)/(1-a))
        k=rat(Q(1,1)/(1-a*h))
        den=5*d-rat(t)*(j+y*y*k)
        cons.extend([den>0,rat(t)*(j+y*k)**2<=rat(eps)*(j+k)*den])
    return cons
for h in (Q(1,4),Q(99,100)):
    for eps in (Q(1,1000),Q(1,10000)):
        # fixed disjoint grid. No denominators can vanish at these sample points.
        low=0
        high=1000000
        while high-low>1:
            idx=(low+high)//2
            z=SolverFor('QF_NRA')
            z.set(timeout=4000)
            z.add(query(h,eps,Q(idx,1000000)))
            ans=z.check()
            assert ans in (sat,unsat)
            if ans==sat:low=idx
            else:high=idx
        print('h eps t_lo t_hi',h,eps,low/1e6,high/1e6)
        ts=Q(low,1000000)
        mdl=solve('lower',query(h,eps,ts),sat)
        if high<1000000:solve('upper',query(h,eps,Q(high,1000000)),unsat)
        # w=(0,1) omitted by chart. Compare the x=.2, a=0 constraint.
        assert Q(high,1000000)*h>2*eps*(5-Q(high,1000000)*h)
        slope=Q(mdl[y].as_fraction())
        W=sp.Matrix([1,slope])
        H=sp.diag(1,sp.Rational(h))
        D=ts*W*W.T/(W.T*H.inv()*W)[0]
        assert (H-D).is_positive_definite
        assert (H.inv()*D).trace()==ts
        def chi(a,x):
            return sum((sp.eye(2)-a*H-x*D).inv())
        contrasts=[chi(a,sp.Rational(1,5))/chi(a,0)-1 for a in [0,sp.Rational(3,4)]]
        print('slope contrasts',slope,*(f'{float(c):.10g}' for c in contrasts))
        assert max(contrasts)<=eps
