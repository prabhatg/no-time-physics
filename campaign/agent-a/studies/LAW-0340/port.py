import numpy as np
from scipy.integrate import quad
from scipy.special import expi
def integral(f):
    return sum(quad(f,l,h,epsabs=1e-12,epsrel=1e-12,limit=300)[0] for l,h in zip((0,.1,1,6,20),(.1,1,6,20,150)))
for M in (0,.2,1):
    A=1+M
    def rho(t):
        a=t/2
        q=a*a*(3-a)*np.exp(-a)
        real=M-2*a+a*a+q*expi(a)
        return q/(real**2+(np.pi*q)**2)
    atom=int(M==0)
    for lam in [0,1/12,1/6,1/3]:
        def w(t):return (1-lam*t)*rho(t)
        mass=atom+integral(w)
        neg=integral(lambda t:min(0,w(t)))
        err=[]
        for s in [.25,1,4,16]:
            H=integral(lambda a:a**3*np.exp(-a)/(s/2+a)**2)
            model=(1+lam*s)*H/(A*(A-H))
            err.append(abs(model-(atom/s+integral(lambda t:w(t)/(s+t)))))
        assert (neg>=-1e-10)==(lam==1/6)
        assert abs(mass-24*lam/A**2)<1e-7 and max(err)<1e-7
        print('M lambda mass neg maxgap',*['%.9g'%x for x in [M,lam,mass,neg,max(err)]])
