"""Signed E1 determinant on S4. Flat term subtraction before curvature extraction."""
from scipy.special import exp1
from math import pi,fsum
import numpy as np
def estimates(a,factor):
    n=np.arange(1,1+int(factor*a),dtype=float)
    # Dirac here uses label n'=n-1, both signs included.
    s=n*(n+3)
    d=(n+1)*(n+2)*(2*n+3)/6
    def tr(deg,lam):return fsum(deg*exp1(lam/(4*pi*a*a)))
    sc=tr(d,s)
    cc=tr(d,s+2)+exp1(2/(4*pi*a*a))
    di=-tr(4*n*(n+1)*(n+2)/3,(n+1)**2)
    ga=tr(n*(n+3)*(2*n+3)/2,(n+1)*(n+2))-sc
    volume=8*pi*pi*a**4/3
    return (np.array([sc,cc,di,ga])/volume-np.array([1,1,-4,2])/2)*24*pi*a*a/12
target=np.array([1,0,2,-4])
print("radius minimal conformal Dirac Maxwell max-error change(24a,36a)")
for a in [4,8,16,32,64]:
    e=estimates(a,36)
    err=max(abs(e-target))
    print(a,*('%.9f'%v for v in e), '%.8f'%err, '%.3g'%max(abs(e-estimates(a,24))))
assert err<.01
