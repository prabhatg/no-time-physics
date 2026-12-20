"""Power profiles and compact signed layers. Mellin check without numerical differentiation."""
from fractions import Fraction as Q
from math import prod
from numpy.polynomial.legendre import leggauss
import numpy as np
terms={0:1,2:-9,3:16,4:-9,6:1}
for j in [1,2,3,7,16,33,64]:
    z=Q(j,2)
    m=sum(c/(z+i) for i,c in terms.items())
    assert m*prod((z+i) for i in terms)==144
    print('z Mellin',str(z),str(m))
# Power-law control B(tau)=tau^(-8-z). Signed, compact, piecewise polynomial
# control B(tau) = tau - 2 on [1,3], zero outside. On 1<L<3,
# f/(pi²/36)=sum c_i L^i [F_i(3)-F_i(L)].
def apply(a):
    return {n:v*prod(i-n for i in terms) for n,v in a.items() if v*prod(i-n for i in terms)}
for case in [0,1]:
    a={}
    for i,c in terms.items():
        for n,v in [(9,case),(8,-2*case)]:
            b=Q(v*c,n-i)
            a[i]=a.get(i,0)+b*3**(n-i)
            a[n]=a.get(n,0)-b
    d=apply(a)
    assert d==({9:144,8:-288} if case else {})
    print('case',case,'after Euler',sorted(d.items()))
    for L in [Q(5,4),Q(2),Q(11,4)]:
        val=sum(c*L**i for i,c in a.items())
        x,w=leggauss(12)
        t=float(L)+(x+1)*float(3-L)/2
        f=case*np.dot(w,t*(t-float(L))**4*(t*t+4*float(L)*t+float(L)**2)*(t-2))*float(3-L)/2
        assert abs(f-float(val))<1e-10
        print('L f scaled',str(L),str(val))
