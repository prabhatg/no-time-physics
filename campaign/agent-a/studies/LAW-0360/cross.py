"""Fixed endpoints. Compare the thinning identity to direct Poisson quadrature."""
from scipy.stats import poisson,binom
import numpy as np
from fractions import Fraction as F
def H(t): return 1-9*t+8*t*t-4*t**3/3
def D(t): return t*((-9+16*t-4*t*t)/H(t)-1)
print('exact normalized slopes',D(F(1,4)),D(F(1)),D(F(1,4))/D(F(1)))
print('mu xi mean relvar cross correlation')
for mu in (16,256,4096,65536):
    n=np.arange(max(0,int(mu-14*np.sqrt(mu))),int(mu+16*np.sqrt(mu)+120))
    p=poisson.pmf(n,mu)
    p=p/p.sum()
    x=n/mu-1
    for t in (.25,1.):
        e=t/mu
        f=sum(c*binom.pmf(j,n,e) for j,c in enumerate((1,-9,16,-8)))
        y=f/(p@f)-1
        v=p@(y*y)
        cross=p@(x*y)
        assert abs(p@f-H(t)*np.exp(-t))<1.e-10
        assert abs(cross*mu-D(t))<1.e-8
        assert v+1e-12>=D(t)**2/mu
        print(mu,t,*('%.9g'%a for a in [p@f,v,cross,cross*np.sqrt(mu/v)]))
rng=np.random.default_rng(360)
mu=64
print('shared fraction, slope at xi=.25,1, after independent readout noise')
for overlap in [0,.25,.75,1]:
    n=300000
    a=rng.poisson(mu*overlap,n)
    x=(a+rng.poisson(mu*(1-overlap),n))/mu-1+rng.normal(0,.04,n)
    b=a+rng.poisson(mu*(1-overlap),n)
    vals=[]
    for t in (.25,1.):
        e=t/mu
        f=sum(c*binom.pmf(j,b,e) for j,c in enumerate((1,-9,16,-8)))
        y=f/(H(t)*np.exp(-t))-1+rng.normal(0,.04,n)
        s=mu*np.mean((x-x.mean())*y)
        assert abs(s-D(t)*overlap)<.04
        vals.append(round(float(s),5))
    print(overlap,*vals)
# Bounded quadrature instead of counting the underlying marks directly.
# Mean pump phase theta from independent calibration of an energy gap.
print('mu shared fraction xi mean contrast and connected complex ratio')
for mu in [16,64,256,4096]:
    n=np.arange(max(0,int(mu-14*np.sqrt(mu))),int(mu+16*np.sqrt(mu)+120))
    p=poisson.pmf(n,mu)
    p=p/p.sum()
    theta=3.
    z=np.exp(1j*np.arcsin(theta/mu))
    for overlap in (0.,.5,1.):
        q=1+overlap*(z-1)
        # conditional A count given B count n is Bin(n,overlap)+fresh Poisson
        signal=q**n*np.exp((1-overlap)*mu*(z-1))
        assert abs(p@signal-np.exp(mu*(z-1)))<1e-10
        for t in (.25,1.):
            f=sum(c*binom.pmf(j,n,t/mu) for j,c in enumerate((1,-9,16,-8)))
            r=(p@(signal*f))/((p@signal)*(p@f))-1
            exact=np.exp(-t*(q-1))*H(t*q)/H(t)-1
            assert abs(r-exact)<1e-11
            print(mu,overlap,t,*('%.10f'%(a if abs(a)>1e-12 else 0) for a in [abs(p@signal),r.real,r.imag]))
# Synthetic quadrature score. Train from exact supplied means only.
print('Ramsey single +/- readout, signed mark, N, imaginary score, standard error, exact prediction')
mu=64
z=np.exp(1j*np.arcsin(3/mu))
for overlap in [0.,.5,1.]:
    n=100000
    shared=rng.poisson(mu*overlap,n)
    a,b=shared+rng.poisson(mu*(1-overlap),(2,n))
    quad=2*(rng.random(n)<(1+np.sin(np.angle(z)*a-3))/2)-1
    q=1+overlap*(z-1)
    for t in [.25,1.]:
        f=sum(c*binom.pmf(j,b,t/mu) for j,c in enumerate((1,-9,16,-8)))
        score=quad*(f/(H(t)*np.exp(-t))-1)/abs(np.exp(mu*(z-1)))
        v=(np.exp(-t*(q-1))*H(t*q)/H(t)).imag
        se=score.std(ddof=1)/n**.5
        assert abs(score.mean()-v)<5*se
        print(overlap,t,n,*('%.7f'%x for x in (score.mean(),se,v)))
