"""Overdamped coarse radial reservoir at 4 GeV with both fields driven by thermal noise."""
from cool import *
from scipy.linalg import solve_banded
def sample(q,f0,h,dt,seed,n=48,run=100.,T=4.,bias=0.):
    rng=np.random.default_rng(seed)
    r=h*np.arange(1,round(32/h))[:,None]
    m,d,l=temp(T)
    R=(3*q/(4*pi*1.04*f0**2))**(1/3)
    u=r*f0/(1+np.exp(1.7*(r-R)))
    u=np.repeat(u*sqrt(q/(4*pi*h*1.04*np.sum(u*u))),n,axis=1)
    z=u*bias
    def free(u,z):
        a,b=(u/r)**2,(z/r)**2
        bond=lambda U:2*np.sum(U*U,axis=0)-2*np.sum(U[1:]*U[:-1],axis=0)
        return 2*pi*h*((bond(u)+bond(z))/h**2+np.sum(u*u*(m-d*a+.5*a*a)+z*z*(l-a+b/6),axis=0))+q*q/(8*pi*h*np.sum(u*u,axis=0))
    start=free(u,z)
    c=dt/(2*h**2)
    M=np.tile(np.array([-c,1+2*c,-c])[:,None],(1,len(r)))
    scale=sqrt(2*dt*T/(unit*4*pi*h))
    sample=[]
    for i in range(round(run/dt)):
        a,b=(u/r)**2,(z/r)**2
        w=q/(4*pi*h*np.sum(u*u,axis=0))
        Y=np.hstack((u,z))
        G=np.hstack((u*(m-2*d*a+1.5*a*a-b-w*w),z*(l-a+b/3)))
        rhs=(1-2*c)*Y-dt*G+scale*rng.standard_normal(Y.shape)
        rhs[:-1]+=c*Y[1:]
        rhs[1:]+=c*Y[:-1]
        u,z=np.split(solve_banded((1,1),M,rhs,check_finite=False),2,axis=1)
        if i in (round(run/dt*.5)-1,round(run/dt)-1):
            O=2*pi*h*np.sum(z*z,axis=0)
            freq=q/(4*pi*h*np.sum(u*u,axis=0))
            tab=curves(q,h,32,40)
            A=(O<10)&(abs(freq-tab[4,-1])<.01)
            B=(O>500)&(abs(freq-tab[5,-1])<.01)
            sample.extend([A.sum(),B.sum(),n-(A|B).sum()])
    assert np.isfinite(free(u,z)).all()
    out('q f0 h dt seed bias N mid and end A B unknown Fstart Fend meanO',q,f0,h,dt,seed,bias,n,*sample,start.mean(),free(u,z).mean(),O.mean())
if __name__=='__main__':
    for i,f in enumerate([.68,1.,1.35]):
        sample(12375,f,.25,.04,4690+i)
    sample(12375,1.,.2,.02,4693)
    sample(12375,1.,.25,.04,4694,bias=1.1)
