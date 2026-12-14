"""Finite continuation check, shares mathreview.py's projected matrices."""
import mathreview as m
from sympy import symbols, Matrix, cancel, factor, interpolate
r,s=symbols('r s')
def curve(k):
    H,U=m.weak(k, pencils=True)
    H0=H.xreplace(m.point)
    pivots=list(H0.rref()[1])
    substitution={**m.point, m.c2: m.point[m.c2]+s, m.w[0]: m.shape[0]+r}
    A=H.xreplace(substitution)
    B=U.xreplace(substitution)
    T=A[:,pivots].row_join(B)
    # Multilinearity bounds degree in s by number of varying columns.
    d=sum(any(t.has(s) for t in T[:,j]) for j in range(T.cols))
    def polynomial(value):
        points=[(i,T.xreplace({s:i,r:value}).det(method="domain-ge")) for i in range(d+1)]
        return interpolate(points,s)
    p=polynomial(0)
    D=(p+r*(polynomial(1)-p)).expand()
    assert D.diff(r,2)==0 and D.subs({r:0,s:0})==0 and D.diff(r).subs(s,0)!=0
    lift=cancel(-D.subs(r,0)/D.diff(r))
    print('phase',k,'minor',factor(D))
    print('r(s)',lift)
    print('r(1)',lift.subs(s,1))
    assert lift.subs(s,0)==0 and 3*150133*lift.diff(s).subs(s,0)==770160537941
    test=A.subs(s,1)
    print('s=1 selected H, all H, augmented at r=0, retuned augmented ranks',
          test[:,pivots].rank(), test.rank(), test.row_join(B.subs(r,0)).rank(),
          test.row_join(B.subs(r,lift.subs(s,1))).rank())
    return lift
assert cancel(curve(1)-curve(2))==0
