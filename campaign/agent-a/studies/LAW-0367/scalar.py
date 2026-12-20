"""Positive lattice scalar benchmark. Integrate out the x chain for interval bounds."""
import numpy as np
from scipy.special import roots_legendre
from flint import ctx,arb as A
ctx.prec=160
def green(R,mu):
    q=[(A.pi()*i/(4*R)).sin()**2*4 for i in range(1,2*R,2)]
    out=[A(0)]*3
    for j,u in enumerate(q):
        for k,v in enumerate(q[:j+1]):
            a=(1+(u+v+mu*mu)/2).acosh()
            c=(1 if k==j else 2)/(2*R**2*a.sinh()*(R*a).cosh())
            for l,r in enumerate([0,3,6]):
                out[l]+=c*((R-r)*a).sinh()
    return out
def bounds(R,mu):
    G=green(R,mu)
    k=A(1)/4
    h=k*k*G[0].sqrt()/2
    mult=2*(A(2).root(4)-1)/(1+A(2).root(4))
    lo=[mult*k*k*x*(-h).exp()/4 for x in G[1:]]
    hi=[mult*k*k*x*(h.sinh()/h)/4 for x in G[1:]]
    low,high=lo[0]/hi[1],hi[0]/lo[1]
    assert all(x>0 for x in lo)
    print(R,mu,'G',*[x.str(12) for x in G])
    print('absolute normalized slope lower/upper',*[x.str(12) for x in lo+hi])
    print('ratio enclosure',low.str(12),high.str(12))
    if R==128:
        if mu==0:assert low>A('1.8') and high<A('2.2') and min(lo)>A('1e-8')
        else:assert low>A('2.2')
    # Measurement injection at the source
    Wmin=A(24)/4*(1+(-2*h).exp())+k*k/4
    print('source W lower/upper',Wmin.str(11),(12+k*k/4).str(11))
    return G,lo,hi
def check(R,n,balls):
    G,lo,hi=balls
    k=.25
    y=np.arange(1,2*R,2)
    x=np.arange(1,2*R)
    a=np.pi/(2*R)
    f=lambda v:4*np.sin(a*v/2)**2
    omega=np.sqrt(f(x)[:,None,None]+f(y)[None,:,None]+f(y)[None,None,:])
    v=np.sin(a*x[:,None]*(R+np.array([0,3,6])))
    vars=(v*v).T@(.5/omega).sum(axis=(1,2))/R**3
    mix=(v[:,0,None]*v).T/R**3
    static=mix@(1/omega**2).sum(axis=(1,2))
    assert np.max(abs(static-np.array(list(map(float,G)))))<1e-12
    u,w=roots_legendre(n)
    z=(1+u)/(1-u)
    weights=2*w/(1-u)**2
    J=np.zeros(3)
    for t,b in zip(z,weights):
        C=mix@(.5*np.exp(-t*omega)/omega).sum(axis=(1,2))
        J+=b*np.sinh(k*k*C)
    mult=2*(2**.25-1)/(1+2**.25)
    ans=.5*mult*np.exp(-k*k*(vars+vars[0])/2)*J
    print('modes',R,n,'min frequency, W, slopes, ratio',*['%.11g'%v for v in [omega.min(),6*(1+np.exp(-2*k*k*vars[0]))+k*k/4,*(-ans[1:]),ans[1]/ans[2]]])
    for l,u,v in zip(lo,hi,ans[1:]):assert float(l)<v<float(u)
    return ans
for R in [16,32,128]:
    b=bounds(R,0)
    if R==16:
        x=check(R,96,b)
        y=check(R,192,b)
        assert np.max(abs(x/y-1))<1e-4
    if R==32: check(R,128,b)
bounds(128,1)
print('kappa zero: response 0; W',24/2)
