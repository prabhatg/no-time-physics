"""Real-emission comparison, normalized by the scalar prefactor."""
import numpy as np
from numpy.polynomial.legendre import leggauss
def calc(h,n,reverse=False,extra=0.):
    r,v=leggauss(n)
    x=.5+r/4
    if not reverse:
        s=h*(3+r[:,None])/2
        jac=h/2
    else:
        s=4*h/(3+r[:,None])
        jac=4*h/(3+r[:,None])**2
    t=1-x*(1+s)
    w=t+s
    u=1-w
    z=s*t/w**2
    assert np.all(s<t) and u.min()>0
    F=(2+s-t)/(2*s)+(2+t-s)/(2*t)+1-2/w
    B=u*w/(s*t)-2*u*u/w
    a=u*F**2
    b=B**2
    gap=u*(1+4*z+(16*w-12)*z*z)/(4*z*z)
    assert np.max(abs((a-b)/gap-1))<2e-12
    def integrate(y):
        return np.sum((v[:,None]*v*jac/4)*(1+s)*y)
    return np.array([integrate(a),integrate(b),32*h*integrate(gap+extra*(1+s+s**2))])
print('1/h per-slot D photon J J-limit')
for den in (256,1024,4096):
    h=1/den
    a,b,j=calc(h,32)
    assert max(abs(calc(h,64,True)-[a,b,j]))<1e-8
    assert j>0 and abs(j-32*h*(a-b))<1e-10
    print(den,'%.10f %.10f %.10f %+.10f'%(a,b,j,j-11/48))
assert abs(j-11/48)<.01
for c in (0,-1,1):
    A,B,C=[calc(h*k,48,True,c)[2] for k in (1,2,4)]
    est=(8*A-6*B+C)/3
    print('extrapolation',c,'%.13f %+.5e'%(est,est-11/48))
    assert abs(est-11/48)<1e-4
print('null tree excess',0*a,0*b)
