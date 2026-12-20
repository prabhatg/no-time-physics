"""One-source derivatives, positive connected kernels and nested readout."""
from math import exp,log,pi,sqrt
import numpy as np
from scipy.stats import chi2
from flint import arb,ctx
ctx.prec=160
p=781/840-pi/30
g=log(47/45)
P=p/(2*exp(1.))
z=1-P*(1-exp(-g))
Pt=P*exp(-g)/z
c=g*g/(Pt-P)
h=(1-z)/z
def row(*a): print(*('%.10g'%t if abs(t)>1e-15 else '0' for t in a))
print('g P Pt c Qprime Wprime Qsecond Wsecond markVariance')
row(g,P,Pt,c,g*P,h,0,h*h,g*g*P*(1-P))
def func(s,resample,hidden):
    lam=exp(s) if resample else 1.
    a=p*lam**2*exp(-lam)/2
    t=s*s*hidden/2
    Q=g*a+t*c*(a-P)
    Z=exp(t*(g*g+c*P))*(1-a+a*exp(-g-t*c))
    return np.array([Q,-log(Z)])
for mode in (False,True):
    for hidden in (False,True):
        for t in (.0005,.00025):
            got=(func(t,mode,hidden)+func(-t,mode,hidden)-2*func(0.,mode,hidden))/t**2
            assert max(abs(got-np.array([0.,mode*h*h])))<1e-8
print('fixed, resampled, bare and auxiliary Hessians at both steps pass')
# Exact relative amplitude difference and score terms for a Poisson law
n=np.arange(40)
po=np.array([exp(-1.)/np.prod(np.arange(1,i+1,dtype=float)) for i in n])
po[2]*=1-p+p*exp(-g)
po/=z
assert abs(sum(po)-1)<1e-13 and abs(1-(po@n**2-(po@n)**2)-h*h)<1e-13
# Tensor product windows on the four-dimensional lattice
L=np.array([4,8,16,32])
ix=np.arange(-321,322)
f=np.array([np.where(abs(ix)<=10*t,np.exp(-.5*(ix/t)**2),0) for t in L])
f/=f.sum(axis=1)[:,None]
d=np.roll(f,1,axis=1)+np.roll(f,-1,axis=1)-2*f
G=f@f.T;H=d@f.T;K=d@d.T
assert np.allclose(H,H.T)
# signed sum of distinct pairs for (+---) vanishes
C=[g*g*G**4,g*g*4*K*G**3]
rng=np.random.default_rng(357843)
N=4096
eps=.05/8
low=chi2.ppf(eps,N)
high=chi2.ppf(1-eps,N)
# Ratio CI excludes a wrong exponent except if the ratio fluctuates at least that far.
# Distribution-free-in-correlation power from deterministic radius and marginal chi-square cuts.
rad=log(high/low)/2/log(8)
print('joint CI log slope halfwidth, guaranteed power floor if bias distance > 2 halfwidths')
row(rad,.95)
for j in range(2):
    cov=C[j]
    y=rng.normal(size=(N,4))@np.linalg.cholesky(cov).T
    obs=np.sqrt((y*y).mean(axis=0))
    truth=np.sqrt(np.diag(cov))
    b=log(obs[0]/obs[-1])/log(8)
    expected=log(truth[0]/truth[-1])/log(8)
    print('model',j,'L, expected and observed RMS, mean phase exponent, relative visibility')
    for t,r,o in zip(L,truth,obs):row(t,r,o,(1000*r)**2/2,exp(-(1000*r)**2/2))
    print('predicted, fitted, 95pct simultaneous endpoints, ratio cov(4,8)/var(8)')
    row(expected,b,b-rad,b+rad,cov[0,1]/cov[1,1])
    assert abs(b-(2+2*j))<.1
    assert abs(expected-(4-2*j))>2*rad
    # Certify deterministic lattice exponent on the specified truncated windows
    def var(t):
        z=[(-(arb(i)**2)/(2*t*t)).exp() for i in range(-10*t,10*t+1)]
        u=[arb(0)]*2+[a/sum(z) for a in z]+[arb(0)]*2
        a=sum(v*v for v in u)
        k=sum((u[i-1]+u[i+1]-2*u[i])**2 for i in range(1,len(u)-1))
        return 4*k*a**3 if j else a**4
    slope=(var(4)/var(32)).log()/2/arb(8).log()
    assert slope.rad()<arb("1e-30") and abs(float(slope)-expected)<1e-12
    print('Arb midpoint with enclosure radius below 1e-30 before printing','%.12g'%float(slope))
