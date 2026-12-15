"""Charged hop test and interval integrals."""
import numpy as np
from math import pi,sqrt
from scipy.integrate import quad
from scipy.special import roots_legendre
from flint import arb as A,ctx
ctx.prec=160
def points(seed,n=32):
    g=np.random.default_rng(seed)
    z=g.uniform(-1,1,n)
    b=(1-abs(z))**.25
    x=g.standard_normal((n,3))
    x*=((b/2*g.uniform(size=n)**(1/3))/np.linalg.norm(x,axis=1))[:,None]
    p=np.column_stack([.5+np.sign(z)*(1-b)/2,x])
    return np.vstack([[0]*4,p[p[:,0].argsort()],[1,0,0,0]]),g.normal(size=n+2)
def trial(seed):
    p,theta=points(seed)
    n=len(p)
    d=p[:,None]-p
    t=d[:,:,0]
    order=(t>np.linalg.norm(d[:,:,1:],axis=-1)).astype(int)
    link=order*((order@order)==0)
    rho=(n-2)*24/pi
    a=sqrt(rho)/(2*pi*sqrt(6))
    def area(x):
        i,j=np.triu_indices(4,1)
        return (x[None,:,i]*x[:,None,j]-x[None,:,j]*x[:,None,i])/2
    mon=area(p)
    assert mon.shape==(n,n,6)
    f=np.array([0.,0.,0.,8.,0.,0.])
    U=np.exp(1j*(mon@f))
    gauge=np.exp(1j*theta)
    Ug=gauge[:,None]*U*gauge[None,:].conj()
    # All actual two-link paths. Differences are cycle probes.
    M=[]
    phases=[]
    for end,start in zip(*np.where(order)):
        z=np.nonzero(link[end]*link[:,start])[0]
        if len(z)<2:continue
        B=mon[end,z]+mon[z,start]
        w=Ug[end,z]*Ug[z,start]
        M.extend(B[1:]-B[0])
        phases.extend(np.angle(w[1:]*w[0].conj()))
    M=np.array(M).reshape(-1,6)
    rank=np.linalg.matrix_rank(M,tol=1.e-10)
    if rank==6:assert np.max(abs(np.linalg.lstsq(M,phases,rcond=None)[0]-f))<1.e-9
    # Sum operators independently over every directed path
    mono=0
    for repair in (False,True):
        V=1+repair*16*(d[:,:,1]**2+d[:,:,2]**2)
        hops=a*link*U
        K=hops@np.linalg.inv(np.eye(n)+hops*V/rho)
        L=np.linalg.solve(np.eye(n)+a*link*Ug*V/rho,np.eye(n))
        G=(a*link*Ug)@L
        assert np.max(abs(G-gauge[:,None]*K*gauge[None,:].conj()))<1.e-9
        assert np.max(abs(K[order==0]))<1.e-9
        test=np.zeros_like(K)
        count=0
        for o in range(n):
            stk=[(o,1)]
            while stk:
                u,value=stk.pop()
                for v in np.flatnonzero(link[:,u]):
                    amt=value*hops[v,u]
                    test[v,o]+=amt
                    count+=1
                    stk.append((v,-amt*V[v,u]/rho))
        assert np.max(abs(K-test))<1.e-9
        mono+=count
    # Unit gauge in zero field
    X=a*link
    Y=gauge[:,None]*X*gauge[None,:].conj()
    def go(H):return H@np.linalg.inv(np.eye(n)+H/rho)
    assert np.max(abs(go(Y)-gauge[:,None]*go(X)*gauge[None,:].conj()))<1.e-9
    return len(p)**2,int(order.sum()),int(link.sum()),mono//2,len(M),rank
def ratio(rho,n):
    # Product half-Gaussian in s_1 and s_2, s=1-t^2 cut via d=sqrt(s_1).
    # Direct Gauss-Legendre product quadrature; clip at exponent 64
    k=sqrt(pi*rho/24)
    z,w=roots_legendre(n)
    t=(z+1)/2
    w=w/2
    lim=min(k,8)
    X=lim*t
    lim2=np.minimum(8,k*(1-np.sqrt(X/k))**2)
    Y=lim2[:,None]*t
    r=(1-X[:,None]/k-Y/k)**2-4*X[:,None]*Y/k**2
    return 4/pi*lim*((w*lim2)@(np.exp(-X[:,None]**2-Y**2)*np.maximum(r,0)**1.5)@w)
def check(rho):
    # Smooth substitutions on both axes. Integrate over d=sqrt(s_1) then b=1−sqrt(s_1) times u.
    k=sqrt(pi*rho/24)
    def outer(d):
        def inner(u):
            b=u*(1-d)
            return 4*d*b*k*k*(1-d)*((1-(d+b)**2)*(1-(d-b)**2))**1.5*np.exp(-k*k*(d**4+b**4))
        return quad(inner,0,min(1,sqrt(8/k)/(1-d)),epsabs=1.e-11,epsrel=1.e-11)[0]
    return 4/pi*quad(outer,0,min(1,sqrt(8/k)),epsabs=1.e-10,epsrel=1.e-10)[0]
if __name__=='__main__':
    table=np.array([trial(seed) for seed in range(17600,17632)])
    print('seed ordered-pairs comparable links paths loops rank')
    for seed,row in enumerate(table):print(17600+seed,*row)
    print('totals',*table[:,:5].sum(0),'rank6',int((table[:,5]==6).sum()))
    print('rho ratio96 ratio256 adaptive deficit_bound')
    for rho in (100,10**4,10**6,10**8,10**10):
        a=ratio(rho,96);b=ratio(rho,256);c=check(rho)
        bound=6*sqrt(24)/(pi*sqrt(rho))
        print(rho,'%.10f %.10f %.10f %.10f'%(a,b,c,bound))
        assert 0<=1-c<=bound and abs(c-b)<1.e-6
        if rho>=1.e8:assert c>.99
    print('quadratic tail',(-1/(192*A.pi())).str(17))
    print('higher tail / quadratic absolute upper',(A(6)/32*96/95).str(13))
