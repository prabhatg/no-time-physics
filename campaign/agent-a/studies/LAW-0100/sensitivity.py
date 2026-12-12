"""Consequences of sector mixing, smooth sources and coefficient-dependent shifts."""
from production import *
from flux import h0,Universe
from scipy.optimize import brentq
H=h0*1.e5/3.085677581e22*6.582119569e-25
rho=3*M*M*H*H
print('H GeV',H)
# Equal probabilities at zero shift. A 0.01 absolute change costs log(51/49).
V=.25/H**4;shift=h*h*v*v/8
print('relative width for one percentage point',np.log(51/49)/V/shift)
for j in [1.,125.2,1000.]:
    print('mass scale and dimensionless derivative shift in average R/(12 Href^2)',j,-j**6/(6*M**4*H*H))
# Smooth early vacuum conversion: d rho_vac / d log a = -n F a^n/(1+a^n)^2.
# Discretize transition times by the quantile of released energy and sum free radiation.
class Smooth(Universe):
    def __init__(self,R,n,count):
        super().__init__(R)
        q=(np.arange(count)+.5)/count
        self.trans=.2*(q/(1-q))**(1/n)
        self.weight=10/count;self.tot=np.r_[0,np.cumsum(self.trans**4)]
    def stress(self,a):
        rho,t=super().stress(a)
        i=np.searchsorted(self.trans,a)
        vac=(len(self.trans)-i)*self.weight
        return rho+vac+self.weight*self.tot[i]/a**4,t+4*vac
for n in [8,16,32]:
    # Use a closed-form hypergeometric integral for the cumulative release.
    from scipy.special import betainc,beta
    class Exact(Universe):
        def stress(self,a):
            rho,t=super().stress(a)
            y=(a/.2)**n
            f=y/(1+y)
            rad=10*(.2/a)**4*beta(1+4/n,1-4/n)*betainc(1+4/n,1-4/n,f)
            vac=10/(1+y)
            return rho+vac+rad,t+4*vac
    r=Exact(40);A,_=r.boundary(.25,1.,144);B,_=r.boundary(.25,1.,256)
    C,_=Smooth(40,n,16384).boundary(.25,1.,256)
    print('smooth n state refinement quadrature check',n,B,max(abs(A-B)),max(abs(B-C)))
