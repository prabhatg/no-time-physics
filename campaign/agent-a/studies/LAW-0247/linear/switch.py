"""Analytic tanh Fourier gain. No expansion or running mass."""
from flint import arb as A, acb,ctx
ctx.prec=768
c=A.pi()/2
assert A("1.57079632679489661923")<c<A("1.57079632679489661924")
print('tanh logarithmic rate',c.str(22))
for r in [1,2,5,10,20,40,100]:
    z=c*r
    gain=z/z.sinh()
    beta=abs(acb(1,A(r)/2).gamma())**2
    assert gain.overlaps(beta)
    assert gain.rad()<gain*A('1e-40')
    assert gain>=2*z*(-z).exp() and gain<=4*z*(-z).exp()
    assert gain<40*(-9*z/10).exp()
    print('r gain effective_rate',r,float(gain),float(-gain.log()/r))
for n in [1,2,4,8]:
    r=2*A.pi()*n
    compact=720/r**4
    tanh=(c*r)/(c*r).sinh()
    assert compact>tanh
    print('n C2 tanh',n,float(compact),float(tanh))
