"""Local charge-exchange stress test, then transport through the conversion strip."""
from cool import *
from scipy.integrate import simpson
def data(q,k,h=.1):
    r,u,z,w,E=state(q,k,h,32)
    f=u/r
    R=np.interp(f[0]/sqrt(2),f[::-1],r[::-1])
    return w,R
def flux(q,k,T):
    w,R=data(q,k)
    m=sqrt(1.5)*mu
    inc=(R/mu)**2*T*T*(m+T)*np.exp(-m/T)/pi
    rev=inc*np.exp(mu*w/T)
    return np.array([rev-inc,rev+inc])/(H1*T*T*rho**2)
def audit(q):
    a,b=[data(q,k) for k in 'AB']
    out('q A to B MeV',q,1000*mu*(a[0]-b[0]))
    for k in 'AB':
        curv=[]
        for delta in [10,20]:
            curv.append(mu/rho**2*(data(q+delta,k)[0]-data(q-delta,k)[0])/(2*delta))
        assert max(curv)<0
        x=np.linspace(log(.3),log(3),1001)
        drift,var=simpson(flux(q,k,np.exp(x)),x=x,axis=1)
        out(k,'curv10 curv20 drift/q per a a_max1pct rms at a=1e-16 in q',*curv,drift/q,.01*q/drift,sqrt(var*1e-16/rho**2))
def traverse(n):
    # A then a single switch to B. Local linearization keeps each branch's
    # radius and chemical potential fixed at q0 in the charge flux only.
    q0=12375
    grid=np.arange(11975,12476,50)
    dx=log(80)/n
    T=4*np.exp(-(np.arange(n)+.5)*dx)
    def coeff(q):
        tab=curves(int(q),.08,32,40,'common',False)
        return CubicSpline(tab[0],tab[1])(T)*unit/T
    X=CubicSpline(grid,[coeff(q) for q in grid],axis=0)
    N=np.arange(n)
    for a in [0.,1e-17,3e-17,1.e-16,3.e-16]:
        driftA,driftB=[a*dx*flux(q0,k,T)[0]*((T>.3)&(T<3)) for k in 'AB']
        qmid=q0-np.cumsum(driftA)+driftA/2
        assert min(qmid)>=min(grid)
        i=np.searchsorted(grid,qmid)-1
        y=qmid-grid[i]
        ex=np.zeros(n)
        for c in X.c:ex=ex*y+c[i,N]
        A=2*mu/(2*pi*H1*T*T)*dx*np.exp(-ex)
        p=np.exp(-np.r_[0,np.cumsum(A)[:-1]])*(-np.expm1(-A))
        qend=qmid-np.cumsum(driftB[::-1])[::-1]+driftB/2
        assert abs(sum(p)+exp(-sum(A))-1)<1e-10
        out('bins a P_B q_end_A conditional mean q_end_B',n,a,sum(p),q0-sum(driftA),p@qend/sum(p))
if __name__=='__main__':
    for q in [3000,10000,12375]:audit(q)
    for n in [1024,4096]:traverse(n)
