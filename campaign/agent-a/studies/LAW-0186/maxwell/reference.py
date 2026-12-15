"""Expected constant-probe response. First two coordinates are difference and sum."""
from math import pi
import numpy as np
import mpmath as m
m.mp.dps=55
a=np.array([-28.,96.,-108.,40.])
c=pi/24
def row(N,n,kind):
    def I(p,log=False):
        s=n+2+m.mpf(p)/4
        if kind=='poisson':
            def val(t):
                return m.gammainc(t,0,N)*m.power(N,n+2-t)/(4*m.factorial(n))
        else:
            def val(t):
                return N*(N-1)*m.binomial(N-2,n)*m.beta(t,N-1-n)/4
        if log:return m.diff(val,s)/4
        return val(s)
    D=(I(-2)-I(6))/48+7*(I(0)-I(4))/12+(I(0,1)+3*I(2,1)+I(4,1))/2
    S=(I(-4)-I(8))/720-(I(-2)-I(6))/80+(I(0)-I(4))/16+I(2,1)/6
    return 32*(D+S),32*(S-D)
if __name__=='__main__':
    print('density n=2 bare E,B per C2 normalized by unit volume and 2c, signed E B, correct boost/electric prediction')
    for kind in ['poisson','fixed']:
        for N in ([128,512,2048,10**4,10**6,10**8,10**10,10**12,10**16] if kind=='poisson' else [81,256,625]):
            R=m.matrix([row(N,n,kind) for n in range(2,6)])
            u,v=m.matrix(list(a)).T*R
            print(kind,N,*(f'{float(z):.10g}' for z in [R[0,0],R[0,1],u,v,(25*u+9*v)/16]))
