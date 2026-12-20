"""Full count distribution with shared controls and a real, downstream relation."""
from math import comb, sqrt
from scipy.special import roots_genlaguerre,gamma
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
from itertools import product
def moment(j,v,s):
    # Real part of the conditional overlap raised to power j, then averaged.
    return sum(comb(j,l)*(1+5*j*v/8-1j*(2*l-j)*v/2)**(-s/2) for l in range(j+1)).real/2**j
def law(r,s,c=8/9,m=8):
    v=r*c*c/2
    def raw(j):
        return sum(comb(j,l)*(-1)**l*moment(l,v,s) for l in range(j+1))/2**j
    return np.array([comb(m,k)*sum(comb(m-k,l)*(-1)**l*raw(k+l) for l in range(m-k+1)) for k in range(m+1)])
def conditional(h):
    def integrand(y):
        p=np.exp(-.5*(y-h)**2+.5j*y*(y-h))
        q=np.exp(-.5*y*y+.5j*y*y)
        return abs(p-q)**2/4/sqrt(np.pi)
    return quad(integrand,-np.inf,np.inf,epsabs=1.e-12,epsrel=1.e-12)[0]
def independent(v,s,k):
    # gamma radius t=z^2 absorbs the half-power near zero
    def f(z):
        u=2*v*z*z
        d=(1-np.exp(-5*u/16)*np.cos(u/4))/2
        return 2*z**(s-1)*np.exp(-z*z)/gamma(s/2)*comb(8,k)*d**k*(1-d)**(8-k)
    return quad(f,0,12,epsabs=1e-12,epsrel=1e-12,limit=400)[0]
def main():
    for h in [0.,.5,1.,2.,3.,5.]:
        assert abs(conditional(h)-.5*(1-np.exp(-5*h*h/16)*np.cos(h*h/4)))<1e-10
    with open('feedback.dat','w') as f:
        for s in [1,2,4,8]:
            prev=-1
            for r in (1,2,4,8,16,64):
                v=r*(8/9)**2/2;w=law(r,s)
                y=np.array([independent(v,s,k) for k in range(9)])
                gap=max(abs(y-w))
                assert gap<1e-9 and min(w)>=0 and abs(sum(w)-1)<1e-10
                p=np.arange(9)@w/8
                cov=sum(j*(j-1)*x for j,x in enumerate(w))/56-p*p
                assert cov>0
                reset=binom.pmf(np.arange(9),8,p)
                tv=sum(abs(reset-w))/2
                print(s,r,'dark cov TVreset pulse SE10000 increase %.10g %.10g %.10g %.10g %.10g'%(p,cov,tv,p*8/9,sqrt(p*(1-p)/10000)),p>prev)
                prev=p
                for j in range(9):
                    print(s,r,j,'%.12g %.12g %.12g'%(w[j],y[j],reset[j]),file=f)
    for s in (1,2,4,8):assert np.max(abs(law(1,s)-law(2,s,8/9/sqrt(2))))<1e-10
    print('one vs two at matched variance: all counts agree')
if __name__=='__main__':main()
