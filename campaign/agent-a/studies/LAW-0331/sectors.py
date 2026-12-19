from chains import abelian,setup
import numpy as np
from scipy.linalg import eigh,norm
from scipy.optimize import brentq
def experiment(n,fn,L):
    T,V,Cas,N=fn(n,np.ones(n-1))
    mask=np.eye(len(N))
    if Cas is not None:
        c,U=eigh(Cas.toarray())
        mask=U[:,abs(c)<1e-8]
        assert max(norm(Cas@mask),norm(Cas@(T@mask)),norm(Cas@(V@mask)))<1e-9
    M=mask.T@((N@((-1.)**np.arange(n)))[:,None]*mask)
    T=mask.T@(T@mask);V=mask.T@(V@mask)
    assert np.ptp(N.sum(axis=1))==0
    if Cas is not None:assert norm(Cas@((N@((-1.)**np.arange(n)))[:,None]*mask))<1e-8
    pieces=[]
    for j in range(n-1):
        e=fn(n,np.eye(n-1)[j])[1]
        pieces.append(mask.T@(e@mask))
    assert norm(sum(pieces)-V)<1e-10
    for j in range(n-1):
        for k in range(j):assert norm(pieces[j]@pieces[k]-pieces[k]@pieces[j])<1e-10
    # Divide all sites into three contiguous groups carrying all the bonds.
    groups=np.array_split(np.arange(n-1),3)
    Y=[sum(pieces[j] for j in cut) for cut in groups]
    def third(mass):
        for g in [1.]:
            g=L;H=T/L+g*V+mass*M
            E,U=eigh(H)
            m=E[1]-E[0]
            assert m>1e-7
            def action(t):return np.exp(-t)*T/L+g*np.exp(t)*V+mass*M
            trace=2*g*V+mass*M
            assert norm(H+(action(1e-5)-action(-1e-5))/2e-5-trace)<1e-7
            for b in [.8]:
                w=np.exp(-b*(E-E[0])/m);w/=w.sum()
                rho=(U*w)@U.T
                def center(O):return O-np.eye(len(E))*np.trace(rho@O)
                def val(O):return np.trace(rho@O)
                # Site groups include each staggered mass term exactly once.
                A=[]
                for i,cut in enumerate(np.array_split(np.arange(n),3)):
                    Mi=mask.T@((N[:,cut]@((-1.)**cut))[:,None]*mask)
                    A.append(center(2*g*Y[i]+mass*Mi))
                assert norm(sum(A)-center(trace))<1e-9
                assert max(norm(A[i]@A[i-1]-A[i-1]@A[i]) for i in range(3))<1e-9
                pair=np.array([val(A[i]@A[i-1]) for i in range(3)])
                y=val(A[0]@A[1]@A[2])
                v=val(center(trace)@center(trace))
                return y
    m=np.linspace(0,.6,31)
    v=[third(x) for x in m]
    roots=[brentq(third,x,y) for x,y,a,b in zip(m,m[1:],v,v[1:]) if a*b<0]
    print(fn.__name__,'n L density third0 third.3 root',n,L,n/L,v[0],v[15],*roots)

from cavity import modes
from scipy.optimize import minimize_scalar
def rod():
    rng=np.random.default_rng(33106)
    E,om,w,t,B,X=modes(32,0.)
    W=w(0.)/(1+(.12*om)**2)**6
    a,b=[np.sqrt(W@((B[:,1]+xi*X[:,1])**2)) for xi in [0,1/6]]
    for rate in [4000,40000,400000]:
        # Same fixed response and paired Gaussian geometry, independent counting noise
        N=131072
        f=1+rng.normal(size=N,)*np.array([a,b])[:,None]
        y=rng.poisson(rate*f)/rate
        var=y.var(1,ddof=1)
        debias=var-y.mean(1)/rate
        print('rod rate true raw corrected',rate,b/a,np.sqrt(var[1]/var[0]),np.sqrt(debias[1]/debias[0]))
def heat():

    # 4D flat thermal continuum. Evaluate the two-point energy by
    # differentiating the thermal image sum at equal times.
    # rho = (pi^2+grad^2)/2 - xi laplacian(:phi^2:).
    import sympy as sp
    r,t,T=sp.symbols('r t T',positive=True)
    w=T/(4*sp.pi*r)*sp.sinh(2*sp.pi*T*r)/(sp.cosh(2*sp.pi*T*r)-sp.cosh(2*sp.pi*T*t))
    def lap(x):return x.diff(r,2)+2*x.diff(r)/r
    def single(W):
        v=W.subs(t,0)
        e0=(W.diff(t,2).subs(t,0)**2+v.diff(r,2)**2+2*(v.diff(r)/r)**2)/2
        e1=-2*lap(v.diff(r)**2);e2=2*lap(lap(v*v))
        return sp.lambdify((T,r),[e0,e1,e2],'numpy')
    vac=single(1/(4*sp.pi**2*(r*r-t*t)));thermal=single(w)
    def delta(b):
        a,d,e=thermal(b,1.)
        return d/3+e/9
    x=np.linspace(.001,2,2000)
    j=np.argmax(abs(delta(x)))
    R=minimize_scalar(lambda t:-abs(delta(t)),bounds=(x[max(j-1,0)],x[min(j+1,len(x)-1)]),method='bounded',options={'xatol':1e-11})
    print('Tr maximum absolute difference, signed, endpoint',R.x,delta(R.x),delta(2.))
if __name__=='__main__':
    for n in [4,6]:
        for L in [1.,1.5]:
            for fn in (abelian,setup):experiment(n,fn,L)
    rod()
    heat()
