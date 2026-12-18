"""Coordinate spin moment by binomial expansion. Positive-root locality example."""
from flint import arb as A,ctx
from math import comb
ctx.prec=192
def avg(k):
    return A(comb(2*k,k))/4**k
# X²/(sqrt(M²+X²/3)+M)=3(sqrt(M²+X²/3)−M)
for r,p in [(A(1),A(1)),(A(3)/2,A(1)/10),(A(2),A(1)/10)]:
    M=2*r-p
    u=1/(3*M*M)
    assert u<1
    val=A(0);fac=A(1)
    for j in range(1,101):
        fac*=u*(A(3)/2-j)/j
        val+=fac*(4*avg(j+1)-3*avg(j))
    tail=3*abs(fac)*u/(1-u)
    g=3*M*(val+A(0,tail))/(2*p*A(3).sqrt())
    assert g<0
    print('r rho g3 and neutral norm',*(z.str(14) for z in (r,p,g,-g*g)))
r=A(2);p=A(1)/10
lo=A(1);hi=A('1.05')
for _ in range(110):
    x=(lo+hi)/2
    h=A(2).sqrt()*(x+2)*(x*x-1).sqrt()-r*(x-1)*(x+5)
    if h>3*p:hi=x
    else:
        assert h<3*p
        lo=x
X=lo.union(hi)
print('inner branch point and 1/acosh in layers',X.str(14),(1/X.acosh()).str(14))
