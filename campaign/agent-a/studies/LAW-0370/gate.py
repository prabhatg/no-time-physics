"""Exploratory high-density surfaces, after observing changed current gate."""
from static import get,shift,A,root,pi,ctx
ctx.prec=300
K=pi/54/root*(pi/24)**(-A(7)/4)*(A(7)/4).gamma()
alpha=24*root/(5*pi)
def p(x):
    assert x.rad()<A('1e-8'),x
    return '%.10g'%float(x)
print('asymptotic squared drag deficit per unit gamma excess',p(16*K**2/alpha))
print('exponent min_fraction gate_fraction gamma excess ppm drag deficit ppm predicted ratio E m V gm-h²')
for exponent in (24,32,36,40,44,48,52,56):
    n=2**exponent
    f,b,c,H,v,t=get(n,1)
    d=b*b-f*c
    E=d/f**2
    m=(f-2*b+c)/(2*f)
    ga=b/f-1
    h=(ga-E)/2+m
    assert h>0 and m>0 and E>0
    S=4*shift(n,1)
    required=(f/(1-(ga-1)**2/(8*m))-H)/S
    assert 0<required and required<1
    for weight in [A(0),A('0.125'),A(1)]:
        drag=d/f/(H+weight*S)
        V=2*(E-drag)
        g=A(1)/2+ga+m-2*drag+E/2
        det=g*m-h*h
        assert (V>=0 and g>=0 and det>=0)==(weight>=required)
        print(exponent,p(required),p(weight),p((ga-1)*10**6),p((1-drag)*10**6),p((1-drag)**2/(ga-1)),p(E),p(m),p(V),p(det))
