"""Independent finite-time and inverse-dispersion audit. hbar=m=omega=1."""
from fractions import Fraction as F
from math import cos, sin, sqrt, pi, exp, factorial, comb, fsum
from cmath import exp as cexp
from itertools import product

def info(pop):
    a=F(0)
    for i,(p,q) in enumerate(zip(pop,pop[1:]+[0])):
        if p+q:a+=(i+1)*(p-q)**2/(p+q)
    return a

count=0
for weights in product(range(4),repeat=6):
    if not any(weights): continue
    p=[F(w,sum(weights)) for w in weights]
    R=sum((2*n+1)*w for n,w in enumerate(p))
    A=info(p)
    assert 1/R<=A<=R
    assert (A==R)==all(not (x*y) for x,y in zip(p,p[1:]))
    assert (A==1/R)==(p[0]==1) # Finite support.
    count+=1
print('exact Fock distributions',count)
for nbar in (0,.1,.5,1,2,5,10):
    wt=nbar/(nbar+1)
    p=[(1-wt)*wt**k for k in range(1024)]
    R=2*nbar+1
    assert abs(info(p)*R-1)<1e-10
    print('nbar %.3g R %.7g thermal A %.8g A/R %.8g'%(nbar,R,info(p),info(p)/R))
# Displacement chord. Independent construction via normal-ordered number-basis
# transition matrix, then sum e^{-i n phi} over the displaced distribution.
def element(m,n,z):
    return exp(-abs(z)**2/2)*sqrt(factorial(m)*factorial(n))*sum(
        z**(m-j)*(-z.conjugate())**(n-j)/(factorial(j)*factorial(m-j)*factorial(n-j))
        for j in range(min(n,m)+1))
def prediction(n,x):
    return exp(-x*x)*sum(comb(n,k)*(-x*x)**k/factorial(k) for k in range(n+1))**2
count=0
for n,z,angle in product(range(7),(.1,.65j,1.25,.6+.8j),(.03,.2,1.1,pi,4.2,2*pi)):
    def echo(L):
        return abs(sum(cexp(-1j*angle*m)*abs(element(m,n,z))**2 for m in range(L)))**2
    prob=prediction(n,2*abs(z)*abs(sin(angle/2)))
    assert max(abs(echo(N)-prob) for N in (50,66))<1e-10
    count+=1
print('two-displacement echo checks at two cutoffs',count)
# A ring with E(n)=n²/2, two exactly degenerate input modes +/-p and
# coherence c. Compare the analyzer statistics against a direct trace.
count=0
for p,q,c in product(range(1,6),range(-4,5),[0,.2,.5,.9,1]):
    E=lambda k:k*k/2
    gap=E(q+p)-E(q-p)
    assert gap==2*p*q
    mean=(E(q+p)+E(q-p))/2-E(p)
    assert mean==q*q/2
    a=.19
    theta=pi/2-gap*a
    def port(t):
        u,v=cexp(-1j*E(q+p)*t),cexp(-1j*E(q-p)*t)
        return (.5+.5*c*(u*v.conjugate()*cexp(-1j*theta)).real)
    assert abs(port(a)-.5)<1e-12
    assert abs(port(0)-(.5+.5*c*cos(theta)))<1e-12
    h=1e-5
    d=(port(a-2*h)-8*port(a-h)+8*port(a+h)-port(a+2*h))/(12*h)
    assert abs(4*d*d-c*c*gap*gap)<1e-8*max(1,gap*gap)
    count+=1
print('ring analyzer checks',count)
print('p q c mean-work variance-work F_X F_T Pplus(t=pi/4)')
for c in (0,.5,1):print('1 1 %.3g 0.5 1 %.5g %.5g %.5g'%(c,4*c*c,4*c*c,.5+.5*c*cos(pi/2)))
# Integer harmonics only imply a two-coset result for even dispersions.
count=0
for p,q in product(range(1,41),range(-40,41)):
    E=lambda n:F(n*n,2)+(n%2)*F(1,3)
    assert E(q+p)-E(q-p)==2*p*q
    assert E(2*p)-E(0)==2*p*p
    count+=1
print('invisible parity offsets',count,'true odd energy',str(E(1)),'quadratic',str(F(1,2)))
# Relativistic positive-energy control. Momentum in units of mc.
for p in (.1,.5,1,2):
    R=((sqrt(1+4*p*p)-1)/(2*p*p))**2
    assert abs(R-4/(1+sqrt(1+4*p*p))**2)<1e-12
    print('p=q=%.4g mc relativistic timing ratio %.8g'%(p,R))
