import math
from scipy.optimize import brentq
from math import pi,sin,cos
n=512
for b in (0,1/3):
    roots=[brentq(lambda x:cos(x)-b*x*sin(x),pi*j,pi*(j+1)) for j in range(n)]
    weights=[2/(1+b+b*b*x*x) for x in roots]
    A=math.fsum(w/x**2 for x,w in zip(roots,weights))
    B=math.fsum(w/x**4 for x,w in zip(roots,weights))
    assert abs(A-1)<2/(pi*pi*(n-1))
    assert abs(B-1/3-b)<2/(3*pi**4*(n-1)**3)+1e-13
    t=roots[0]; w=weights[0]
    print('beta root fractionB fractionI half length m',*('%.9g'%v for v in [b,t,w/t**2,w/t**4/(1/3+b),t*(5000/299792458)*1.973269804593025e-7/.020]))
    for z in [.5,1.4,2.]:
        Y=sin(z)/(z*(cos(z)-b*z*sin(z)))
        alt=math.fsum(w/(x*x-z*z) for x,w in zip(roots,weights))
        bound=2/(pi*pi*(n-1)*(1-(z/(pi*n))**2))
        assert abs(Y-alt)<bound
        print('z direct modes bound',*('%.8g'%v for v in [z,Y,alt,bound]))
