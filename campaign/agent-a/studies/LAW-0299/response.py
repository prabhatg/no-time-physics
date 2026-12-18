"""Synthetic conditional count and expansion test. No survey observations."""
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr, roots_legendre
from scipy.stats import binom

m,r,b,alpha=.143,.0000418,.67,.03
B=b*b-m-r
rho=4/np.sqrt(17)
sigma=1/np.sqrt(17)
tail=ndtr(-5)
keep=2*ndtr(3)-1
T=.25
x0=np.exp(-.5)
phi=lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi)
def vol(t,X):
    hi=np.exp(-t/2)
    def f(x):
        L=B+X*(2+4*np.log(x)) if x>x0 else B
        return 2*x/np.sqrt(r+m*x*x+L*x**8)
    def integrand(x):
        return x**8*f(x)*quad(f,x,hi,points=[x0],epsabs=2.e-12)[0]**3
    return 4*np.pi/3*quad(integrand,0,hi,points=[x0],epsabs=2.e-13)[0]
V=vol(1,0)
W={s:vol(.5,.25*s) for s in (-1,0,1)}
def coeff(s,model):
    w=W[s if model=='feedback' else 0]
    return .25*s*V/w,alpha*np.sqrt(w-V)/w
print('V, W(-), W(0), W(+)',*(f'{p:.9f}' for p in [V,*W.values()]))
for mode in ['frozen','feedback']:
    for s in (-1,1):
        mu,k=coeff(s,mode)
        print(mode,'X',s*.25,'mu %.9f beta %.9f slope %.9f'%(mu,k,rho*k))
def gl(n,a,b):
    nodes,weights=roots_legendre(n)
    return a+(nodes+1)*(b-a)/2,weights*(b-a)/2
def F2(t,s,Y):
    return m*np.exp(3*t)+r*np.exp(4*t)+B+2*t*.25*s+(1-2*t)*Y
def both(s,Y,n=32):
    t,w=gl(n,T,.5)
    E=F2(T,s,Y)
    ok=E>0
    # For Y<0 the derivative of F2 is positive before T as seen from .5.
    # For Y>=0 it is positive in value by convex mixture of endpoints of lambda.
    q=np.where(ok,Y,0.)
    D=np.exp(-.5)*np.sum(w*np.exp(t)/np.sqrt(F2(t,s,q[...,None])),axis=-1)
    return np.where(ok,1/np.sqrt(np.where(ok,E,1)),np.inf),np.where(ok,D,np.inf)
for s in [-1,1]:
    m0,k0=coeff(s,'frozen')
    m1,k1=coeff(s,'feedback')
    for c in [-1,1]:
        y0=m0+rho*k0*c
        y1=m1+rho*k1*c
        a,d=both(s,np.asarray(y0))
        q,h=both(s,np.asarray(y1))
        print('sign and counter',s,c,'threshold T,D and relative shifts','%.7f %.7f %+.7f %+.7f'%(a,d,q/a-1,h/d-1))
print('keep %.10f alpha %.12g'%(keep,tail))
def score(model,n,artifact=0.):
    # Conditional Bernoulli probabilities including both X signs.
    c,w=gl(n,0,3)
    z,v=gl(4*n,-9,9)
    w=w*phi(c)/keep
    v=v*phi(z)
    assert abs(w.sum()-.5)<1e-11 and abs(v.sum()-1)<1e-11
    out=np.zeros(4)
    for s in (-1,1):
        mu,k=coeff(s,'feedback' if model=='independent' else model)
        m0,k0=coeff(s,'frozen')
        slope,sd=(0.,k) if model=='independent' else (rho*k,sigma*k)
        for j in [-1,1]:
            x=j*c
            cut=m0+rho*k0*x
            mean=mu+slope*x
            weight=s*j
            out[0]+=.5*np.sum(w*ndtr(weight*(mean-cut)/sd))
            # Complete the measurement at T, retaining expansion failures.
            fail=-(m*np.exp(3*T)+r*np.exp(4*T)+B+2*T*.25*s)/(1-2*T)
            assert np.all(cut>fail)
            out[3]+=.5*np.sum(w*ndtr((fail-mean)/sd))
            ys=mean[:,None]+sd*z
            values=both(s,ys,n)
            thresholds=both(s,cut,n)
            for col,(actual,threshold) in enumerate(zip(values,thresholds),1):
                shift=-artifact*s*x[:,None] if col==1 else 0.
                p=ndtr(weight*(np.log(threshold[:,None])-np.log(actual)-shift)/.01)
                out[col]+=.5*np.sum(w[:,None]*v*p)
    return out
def costs(p0,p1):
    # Numerical search over nonrandomized upper-tail cuts.
    assert p1>p0
    for a in range(1,100000,1000):
        n=np.arange(a,a+1000)
        k=binom.isf(tail,n,p0).astype(int)+1
        size=binom.sf(k-1,n,p0)
        power=binom.sf(k-1,n,p1)
        hit=np.flatnonzero((power>=.9)&(size<=tail))
        if hit.size:
            i=hit[0]
            print('trials %d K >= %d size %.9g power %.9f expected starts %.2f'%(n[i],k[i],size[i],power[i],n[i]/keep))
            return
    raise RuntimeError
results={}
for model in ['frozen','feedback','independent','artifact']:
    args=('frozen',.005) if model=='artifact' else (model,0.)
    last=None
    for n in [32,48,64]:
        q=score(args[0],n,args[1])
        print(model,n,'ideal, time, distance, failure',*(f'{x:.10g}' for x in q))
        if n==64:assert np.max(np.abs(last-q))<1e-7
        last=q
    results[model]=q
for j in range(3):
    costs(results['frozen'][j],results['feedback'][j])
print('protect against either independent counts or frozen volume')
for j in range(3):
    costs(max(results['independent'][j],results['frozen'][j]),results['feedback'][j])
