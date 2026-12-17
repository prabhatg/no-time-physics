"""Certified leading Coulomb projections. All dimensionful entries in mass units."""
from flint import arb as A,ctx
ctx.prec=168
pi=A.pi()
def show(v):
    x=(v*10**12).floor().unique_fmpz()
    assert x is not None
    return int(x)
for d in [8,4]:
    e2=A(1)/d
    alpha=e2/(4*pi)
    k=alpha
    Delta=k*k
    M=2-Delta
    w=k**3/pi
    assert M>A('1.99') and Delta<A('.0004') and w>0
    assert 100*Delta<A('.01')*99 and 100*Delta<A('.5')*99
    print('rest',d,*map(show,[k,Delta,M,w]))
    # Dimensionless localization, gamma not included in transverse box size.
    for side in [32,512]:
        kL=k*pi*side
        assert (kL>10 if side==512 else kL<10)
        assert abs(kL-A(side)/(d*4))<A('1e-39')
        print('box',d,side,side//(d*4),int(kL>10))
    for P in [1,2,3]:
        h=1+A(P**2)/4
        gamma=h.sqrt()
        ideal=A(4+P*P).sqrt()-(M*M+P*P).sqrt()
        lead=Delta/gamma
        T=(2+1/h)/(3*gamma)
        lower=Delta/T
        assert abs(lead/ideal-1)<A('.0001')
        assert lower/ideal>A('1.33')
        assert abs((lower/lead)-3*h*h/(2*h+1))<A('1e-39')
        print('moving',d,P,*map(show,[lead,ideal,lead/ideal,lower/ideal]))
