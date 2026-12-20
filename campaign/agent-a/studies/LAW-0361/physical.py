"""Single-carrier causal-chain obstruction and a retarded collector with finite resolution."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson
from math import exp, asin
mu=64
z=np.exp(1j*asin(3/mu))
v=np.eye(4)[:,0]
c=np.array([1.,-9,16,-8])/np.sqrt(402)
I=np.eye(4)
S=np.diag(np.ones(3),-1)
def matrix(t):
    return I+t/mu*(S-I)
a=1.
q=exp(-mu)
bound=0.
for n in range(1,61):
    a*=mu*24/(4*n*(2*n-1)*(2*n)*(2*n+1))
    q+=a*exp(-mu)
    bound+=min(1.,a)
    if n in [2,4,6,8,10,16,24]:
        print('n, mean # chains',n,'%.9g'%a)
print('chain probability, upper mean length (tails negligible)','%.10g %.10g'%(q,bound))
assert q<.001 and a<1.e-60
def transfer(B,T,u):
    # product of commuting Jordan matrices. Truncate exactly at degree 3.
    if B==0:return expm(mu*(u*T-I))
    p=-np.expm1(-mu*np.diff((np.arange(B+1)/B)**4))
    d=1+p*(u*T[0,0]-1)
    b=p*u*T[1,0]/d
    A,H,J=b.sum(),(b*b).sum(),(b**3).sum()
    k=[1,A,(A*A-H)/2,(A**3-3*A*H+2*J)/6]
    return d.prod()*sum(x*np.linalg.matrix_power(S,i) for i,x in enumerate(k))
for t,target in [(.25,.06817),(1.,-.15260)]:
    T=matrix(t)
    # independent direct Poisson series on individual occupation counts
    n=np.arange(240)
    pm=poisson.pmf(n,mu)
    y=np.array([c@np.linalg.matrix_power(T,int(i))@v for i in n])
    clock=pm@z**n
    baseline=pm@y
    ref=(pm@(y*z**n)/(baseline*clock)).imag
    assert abs(ref-target)<5.e-6
    print('xi',t,'bins, E[updates], |clock|, phase, E[signal], rel mean error, joint, joint error, pass')
    for B in [0,64,1024,16384,262144]:
        hits=-np.expm1(-mu*np.diff((np.arange(B+1)/B)**4)).sum() if B else mu
        m=transfer(B,I,z)[0,0]
        f=c@transfer(B,T,1)@v
        w=c@transfer(B,T,z)@v
        if B==0:assert abs(f-baseline)+abs(m-clock)+abs((w/(m*f)).imag-ref)<1e-11
        if B==64:
            l=np.eye(4)
            for p in -np.expm1(-mu*np.diff((np.arange(B+1)/B)**4)):
                l=((1-p)*I+p*z*T)@l
            assert abs(c@l@v-w)<1.e-12
        r=(w/(m*f)).imag
        good=abs(f/baseline-1)<.01 and abs(r-ref)<.005
        print(B,*['%.9g'%x for x in [hits,abs(m),np.angle(m),f,f/baseline-1,r,abs(r-ref)]],bool(good))
    # Swap arrival schedules by antithetic quantiles, preserving each marginal
    ends=np.r_[0.,poisson.cdf(n,mu)]
    lo,hi=ends[:-1],ends[1:]
    prob=np.maximum(0,np.minimum(hi[:,None],1-lo)-np.maximum(lo[:,None],1-hi))
    assert abs(prob.sum(axis=0)-pm).sum()<1e-11
    assert abs(prob.sum(axis=1)-pm).sum()<1e-11
    print('joint imag: duplicate, independent, antithetic',*['%.9f'%x for x in [ref,0,((z**n)@prob@y/(baseline*clock)).imag]])
