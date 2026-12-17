"""Check strict capped support for every free charge and photon mode."""
from flint import arb as A,ctx
ctx.prec=128
a=A.pi()/4
C=3*(a.cosh()+2)
def w(p):
    return (C/(2+(p*a).cos())-2).acosh()/a
v=(w(A(1))*a).cosh()+2
v=v*a.sin()/((2+a.cos())*(w(A(1))*a).sinh())
for L in (384,512,768):
    gaps=[]
    for i in range(1,L//2+1):
        p=A(8*i)/L
        light=(9/(2+(p*a).cos())-2).acosh()/a
        assert light>v*min(p,A(2))
    for t in (0,1):
        for i in range(L//2+1):
            if i==L*t//8:continue
            p=A(8*i)/L
            gap=w(p)-w(A(t))-t*v*(min(p,A(2))-t)
            assert gap>0
            gaps.append(gap.lower())
    print(L,'free slack at least',int((min(gaps)*10**10).floor().unique_fmpz()),'ticks at 1e-10')
    assert w(A(4))<w(A(1))+3*v
