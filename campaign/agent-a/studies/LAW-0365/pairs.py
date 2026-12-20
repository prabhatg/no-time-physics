"""Count-only response, projected optimum, overlap test and finite pulses."""
import numpy as np
from scipy.special import gammaln
from scipy.optimize import root
from math import factorial
k=np.arange(360)
def prob(l):
    w=np.exp(-l+k*np.log(l)-gammaln(k+1))
    assert abs(w.sum()-1)<1.e-12
    return w
def frontier(l,m):
    w=prob(l)
    u=np.minimum(1,m/(1.+k))
    a=u@w
    c=(k-l)*u@w
    r=1+c/a
    b=u**2@w
    def q(ab):
        return np.clip(ab[0]+ab[1]*(k-l),0,1)
    def grad(ab):
        d=q(ab)-u
        return np.array([d@w,d@(w*(k-l))])
    z=root(grad,[a,c/l],tol=1.e-11)
    assert np.linalg.norm(grad(z.x))<1.e-11
    e=(q(z.x)**2@w)/a**2-1
    print('l m mean R Cramer Rao projected candidate affine_values',l,m,
        *('%.9g'%t for t in (l*a,r,(1-r)**2/l,e,b/a**2-1,*z.x)))
    assert e+1e-11>=(1-r)**2/l and b/a**2-1>=e-1.e-11
    h=1.e-4
    def f(t):return t*(u@prob(t))
    assert abs((f(l+h)-f(l-h))/(2*h)/a-r)<1.e-7
    print('rates at .75 and 1.25 of center %.9g %.9g'%(f(l*.75),f(l*1.25)))
for l in [2,4,8,16,64]:
    for m in sorted({1,l//2}):frontier(l,m)
l,m=8,4
u=np.minimum(1,m/(1.+k))
w=prob(l)
a=u@w
b=u**2@w
print('overlap excess via shared mark mixture, sum through orders 1,2,6,12')
for s in [0,.125,.25,.5,.75,1]:
    ww=lambda t:prob(t) if t else (k==0).astype(float)
    v=np.convolve(u,ww(l*(1-s))[::-1])[len(u)-1:]
    excess=(v**2@ww(l*s))/a**2-1
    terms=[]
    for j in range(1,13):
        diff=np.diff(u,n=j)
        terms.append((s*l)**j/factorial(j)*(diff@w[:-j]/a)**2)
    assert sum(terms)<=excess+1.e-12
    print(s,'%.9f'%excess,*('%.9f'%sum(terms[:i]) for i in (1,2,6,12)))
rng=np.random.default_rng(365712)
N=262144
for label in ('shared','fresh','insert'):
    K=rng.poisson(l,N)+(label=='insert')
    L=rng.poisson(l,N) if label=='fresh' else K
    x,y=rng.poisson(l,(2,N))
    X=rng.binomial(x,np.minimum(1,m/(1+K)))
    Y=rng.binomial(y,np.minimum(1,m/(1+L)))
    Z=X*Y
    expected=l*l*({'fresh':a*a,'shared':b,'insert':np.minimum(1,m/(2.+k))**2@w}[label])
    se=Z.std(ddof=1)/N**.5
    print(label,'N zerosX zerosY zerosBoth',N,(X==0).sum(),(Y==0).sum(),((X==0)&(Y==0)).sum())
    print('EX EY predicted_pair observed_pair se z',*('%.8f'%v for v in (X.mean(),Y.mean(),expected,Z.mean(),se,(Z.mean()-expected)/se)))
    assert abs(Z.mean()-expected)<5*se
# Connection to the no-mark link, exposed at controlled raw mean d
for d in (1,2,8):
    h=np.exp(-d*u)
    print('void d independent mixed covariance',d,*('%.9f'%v for v in (np.exp(-d*a),h@w,(h*h@w)-(h@w)**2)))
