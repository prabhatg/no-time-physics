"""Post-review exploratory test. Dimensionless time measured in sprinkling spacings."""
from flint import arb,acb,ctx
from scipy.special import roots_legendre,kv
import numpy as np
ctx.prec=96
def g(s):
    # restricted to the integrated shell interval. Tail bounds separate below.
    def f(r,analytic):
        x=s*r
        if analytic and not x.real>0:return acb('nan')
        return 2*r*r*(-arb.pi()*r**4/24).exp()*x.bessel_k(1)/s/arb(6).sqrt()
    return acb.integral(f,arb('.000001'),5,rel_tol=1e-15,abs_tol=1e-15)
alpha=arb.pi()/24
floor=arb('.7')
tail=(arb('1e-12')+(-625*alpha).exp()/(50*alpha))/arb(6).sqrt()/floor**2
step=arb('.0001')
r=arb('.0000001')
M=7*6/floor**4
assert 7*tail<arb('1e-11') and M<175
for x,y,j in [('.72524412','1.30186669',8),('1.01398783','1.52696938',16)]:
    k=j/arb(6).sqrt()
    s=acb(x,y)
    h=1+k*g(s)
    der=(1+k*g(s+step)-h)/step
    eps=abs(h)+k*tail
    lower=abs(der)-2*k*tail/step-step*M/2
    assert s.real-r>floor and eps<arb('1e-8') and lower>1
    assert eps+M*r*r/2 < lower*r
    print('k',j,'/sqrt6',x,y,'radius 1e-7, |h| < 1e-8, |derivative| > 1, one simple root')
    # independent approximate integral, derivative and function
    xx,ww=roots_legendre(256)
    rr=(xx+1)*2.5
    W=2.5*ww*2*rr*np.exp(-np.pi*rr**4/24)/np.sqrt(6)
    def approx(v):
        return W@(v*rr*kv(1,v*rr))/v**2
    c=complex(float(x),float(y))
    assert abs(1+float(k)*approx(c))<1e-8
    assert abs(float(k)*(approx(c+1e-4)-approx(c))*1e4-complex(der))<1.e-6
a=4/np.sqrt(6)
print('d/L, finite density, formal continuum at Laplace frequency 1/L')
for d in [1.,.5,.25,.125,.0625,.03125,.015625]:
    u=2*a*d*d*approx(d)
    print(d,'%.9f %.9f'%(a*(1-(u/(1+u))**2),a*(1-(1+1/(2*a))**-2)))
def evaluate(X):
    delta=X[:,None]-X[None,:]
    C=((delta[:,:,0]>0)&(delta[:,:,0]**2>=np.sum(delta[:,:,1:]**2,axis=2))).astype(float)
    A=C*(C@C==0)
    I=np.eye(len(A))
    U=(2/(3*np.pi))*A
    D=np.linalg.solve(I+U,U)
    F=a*(I-D@D)
    alt=np.linalg.solve(I+2*U,(I+U)@(I+U))/a
    assert np.max(abs(F@alt-I))<1.e-12
    res=0.
    val=np.eye(len(U))
    for j in range(1,len(U)+1):
        val=-U@val
        res-=a*(j-1)*val[-1,0]
        if not val.any():break
    assert abs(res-F[-1,0])<1.e-12
    return res
print('N=2, chain and antichain',*['%.9f'%evaluate(np.array([[0.,0.],*arr,[1.,0.]])) for arr in [[[.3,0.],[.7,0.]],[[.5,-.1],[.5,.1]]]])
rng=np.random.default_rng(361763)
for mu in [8,32,64]:
    out=[]
    for _ in range(400):
        n=rng.poisson(mu)
        # time density proportional to radius cubed
        t=rng.random(n)**.25/2
        t=np.where(rng.random(n)>.5,t,1-t)
        v=rng.normal(size=(n,3))
        v/=np.linalg.norm(v,axis=1)[:,None]
        v*=(np.minimum(t,1-t)*rng.random(n)**(1/3))[:,None]
        X=np.vstack((np.zeros(4),np.column_stack((t,v)),[1,0,0,0]))
        out.append(evaluate(X))
    print('mean N, 400 finite off-diagonal entries, sample mean, SD',mu,'%.7f %.7f'%(np.mean(out),np.std(out,ddof=1)))
