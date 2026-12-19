import numpy as np
from scipy.linalg import solve_triangular
from scipy.stats import sem
from scipy.special import j0
import sys
m=2.
def fmt(*x):return ' '.join('%.9g'%v for v in x)
def save(f,A):
    if '--write' in sys.argv:np.savetxt(f,A,fmt='%.14g')
    assert np.allclose(A,np.loadtxt(f),atol=2e-10,rtol=2e-8)
def pulses(u,v):
    t=(u+v-1)/np.sqrt(2);x=(u-v)/np.sqrt(2)
    return np.exp(-50*(t*t+x*x))*np.cos(np.array([t*0,8*t,8*x,16*t]))
def reference(n):
    # full Gaussian on R^2, sharp square tails excluded only on order side
    y=(np.arange(n)+.5)*12/n-6
    k=m*np.sinh(y);w=m*np.cosh(y)
    K=k[:,None]+k;E=w[:,None]+w
    out=[]
    for f,p in [(0,0),(8,0),(0,8),(16,0)]:
        h=sum(np.exp(-.005*((E+s*f)**2+(K+s*p)**2)) for s in (-1,1))*.01*np.pi
        out.append(2*m**4*np.sum(h**2)*(12/n/(4*np.pi))**2)
    return np.array(out)
def rate(K,P):
    e,U=np.linalg.eigh(1j*(K-K.T))
    Q=U[:,e>0]
    W=(Q*e[e>0])@Q.conj().T
    G=2*m**4*(W**2).real/len(K)**2
    r=np.sum((P@G)*P,axis=1)
    assert np.min(r)>-1e-11
    return r,(P**2)@np.diag(G)
def trial(n,g):
    u=np.sort(g.random(n));v=g.random(n)
    C=np.triu(v[:,None]<v,1).astype(float)
    tau=np.sqrt(2*np.abs((u[:,None]-u)*(v[:,None]-v)))
    J=.5*C*j0(m*tau)
    K=solve_triangular(np.eye(n)+m*m/(2*n)*C,.5*C)
    P=pulses(u,v)
    R=pulses((np.arange(n)+.5)/n,(np.argsort(np.argsort(v))+.5)/n)
    a,d=rate(K,np.vstack([P,R]));b,_=rate(J,P)
    z=np.linalg.eigvalsh(K.T@K)
    return np.r_[n,np.sqrt(((J-K)**2).sum()/C.sum()),np.log1p(z).sum(),np.log1p(z/n**2).sum(),a[:4],d[:4],a[4:],b]
def score(n,A,ref):
    from scipy.special import softmax
    print('n rms SE',n,fmt(A[:,1].mean(),sem(A[:,1])))
    for k,name in enumerate(['SJ','diag','ranks','sampledKG']):
        y=A[:,4+4*k:8+4*k]
        print(name,'ratios vs continuum, SE',fmt(*(y.mean(0)/ref),*(sem(y)/ref)))
    y=A[:,4:8]
    for k in [2,3]:
        p=softmax(-A[:,k]);ess=1/(p@p)
        r=p@y
        se=np.linalg.norm(p[:,None]*(y-r)-(y-y.mean(0))/len(y),axis=0)
        print('weight ESS relative shift SE',k,fmt(ess,*((r-y.mean(0))/ref),*(se/ref)))
    print('relative temporal spatial contrast x8/T8 and T16/T8',fmt(*((y.mean(0)/ref)[2:]/(y.mean(0)/ref)[1])))
if __name__=='__main__':
    ref=reference(512)
    print('pulse reference and grid diff',fmt(*ref,*abs(ref-reference(256))))
    for n in (100,200,400,800):
        g=np.random.default_rng(324000+n)
        A=np.array([trial(n,g) for _ in range(24)])
        save('order%d.dat'%n,A);score(n,A,ref)
