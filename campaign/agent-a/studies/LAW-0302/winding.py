"""Global lip and exterior bounds for all r>=1."""
from spectrum import A,pi,a,P,q,U,tail,detail
from math import comb
B=2/A(6).sqrt()*(pi/2).sqrt()*(A(5)/8).gamma()/(4*a**(A(5)/8))
outer=A(1)/6+B/A(6)**(A(3)/4)
detail(B,outer,q,1/U)
assert outer<A('.52')<q<1/U
bern=[sum((-6)**k*P[0][k][1]*comb(j,k)/comb(95,k) for k in range(j+1)) for j in range(96)]
print('Bernstein coefficients of degree 95')
for j,x in enumerate(bern):
    print(j,x.str(10))
    assert x-tail>A('.04')
print('strictly positive upper lip including tail')
