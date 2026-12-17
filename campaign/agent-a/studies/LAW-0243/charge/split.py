"""Arb enclosures for two off-calibration differences of real inverse amplitudes."""
from flint import arb as R,ctx
import sympy as sy
ctx.prec=200
P=R.pi()
mn,mp,h=map(R,('939.56542194','938.27208943','197.32698046'))
t=140/P.sqrt()
a=-R('3.774')/2+((2039/P-R('3.774')**2)/12).sqrt()
def pole(g):return g*((g/(2*t))**2).exp()*(g/(2*t)).erfc()-h/a
lo,hi=R(20),R(80)
for _ in range(110):
    mid=(lo+hi)/2
    if pole(mid)<0:lo=mid
    else:hi=mid
assert pole(lo)<0<pole(hi)
g=(lo+hi)/2+R(0,hi-lo)
def k2(E):return 2*mn*mp**2*R(str(E))/(mn+mp)**2
def daw(x):return P.sqrt()/2*x.erfi()*(-x*x).exp()
def evalsplit(samples,E,amp):
    roots=[k2(i)/t**2 for i in samples]+[-(g/t)**2]*2
    d=len(samples)+3
    y=sy.Symbol("y")
    lag=sy.Poly(sy.assoc_laguerre(d,sy.Rational(1,2),y),y)
    for j in range(d):
        assert sy.simplify(sum(lag.nth(i)*sy.gamma(i+j+sy.Rational(3,2)) for i in range(d+1)))==0
    coeff=[R(str(lag.nth(i))) for i in range(d+1)]
    def poly(Y):
        z=R(0)
        for c in reversed(coeff):z=z*Y+c
        return z
    def J(Y):
        f=R(1)
        for r in roots:f*=Y-r
        return f
    for i in range(128*128):
        Y=R(2*i+1)/256+R(0,R(1)/256)
        assert abs(Y*poly(Y)*J(Y)*(-3*Y/4).exp()*amp)<R('.8')
    assert all(abs(z)<2 for z in roots)
    assert sum(abs(c) for c in coeff)*R(128)**(d+1)*130**(d-1)*R(-96).exp()*amp<R('.8')
    k=k2(E).sqrt()
    Y=(k/t)**2
    Z=-Y*poly(Y)*P.sqrt()*daw(k/t)/(k/t)
    for i,c in enumerate(coeff):
        for j in range(i+1):
            Z+=c*Y**(i-j)*(R(j)+R('.5')).gamma()/2
    def inv(e):
        num=-h/a-2*k*k/P*(-P.sqrt()*daw(k/(2*t))/k+e*amp*J(Y)*Z/t)
        den=(-Y/4).exp()+e*amp*Y*poly(Y)*J(Y)*(-Y).exp()
        return num/den
    diff=inv(1)-inv(-1)
    assert abs(diff)>R('1e-5')
    print('certified samples, A, lab MeV, difference',len(samples),amp.mid().str(10,radius=False),E,diff.str(13))
base=[.625,1.005,2.54]
evalsplit(base,20,R('.000006103515625'))
evalsplit(base+[20],50,R('0.00000005'))
