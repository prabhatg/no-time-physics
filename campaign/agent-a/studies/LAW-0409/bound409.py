"""Charged-lepton alignment challenge. Exact rational arithmetic on published
central summaries only. No fit or running. See bound409.md for citations."""
from fractions import Fraction as Q
def f(n):
    return Q(str(n))
a=Q(1,4)
assert (Q(1,100)+Q(99,100)*((1+a)/2)**2)**3<a**2
print("endpoint numerator cube at 1/4", (Q(1,100)+Q(99,100)*((1+a)/2)**2)**3)
x=f('.3036')   # JUNO 207.2 live days
c=f('.0851')   # Daya Bay gadolinium 3158 days
assert 0<c<4*f('.022')*(1-f('.022'))
lower2=27*x*(1-x)*c*(1-f('.022'))/4
assert lower2>f('.344')**2
print("central lower bound on (sqrt(27) P)^2",lower2)
for scale,t in [('1e7',('2.8681','6.0421','1.0264')),('1e9',('2.8508','6.0056','1.0201'))]:
    e,mu,tau=[f(s)/10**i for s,i in zip(t,[6,4,2])]
    r=(mu/tau)**2
    R=e*tau/mu**2
    assert r<=Q(1,100) and 4*R<f('.324')
    assert 16*R**2<lower2
    print(scale,'R',round(float(R),7),'4R',round(float(4*R),7),'K<=4 rejected at central inputs')
