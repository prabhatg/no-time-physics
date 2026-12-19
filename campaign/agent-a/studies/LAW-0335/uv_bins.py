"""Exploratory control. A continuum vacuum on disjoint null rank bins."""
from uv_base import np,eigh,pi,algebra,local,sys

def evaluate(n,j):
    uv=np.random.default_rng([33542,j,1]).uniform(-1,1,(n,2))
    ranks=uv.argsort(axis=0).argsort(axis=0)
    delta=2/n
    center=-1+delta*(ranks+.5)
    u,v=center.T;t=(u+v)/2;x=(u-v)/2
    mid=abs(t)+abs(x)<.8
    # Exact box averages of powers used for displacements.
    h=delta**2/12
    X=np.c_[t,t*x,t*t+x*x+h,(u**3+v**3+3*h*(u+v))/2]
    H=pi*np.c_[1-x*x-t*t,x*(1-x*x-3*t*t),2*t*(1-t*t-3*x*x),1.5*((1-u*u)*u*u+(1-v*v)*v*v)]
    # Box-average the geometric derivative and test how the averaging itself
    # affects the local product rule evaluated at the bin midpoints.
    Hbox=H+pi*np.c_[-h*np.ones(n),-3*h*x,-6*h*t,3*h-9*h*(u*u+v*v)-27*h*h/5]
    baseline=local(t[mid],x[mid],Hbox[mid],H[mid])[2]
    assert baseline < 1e-3
    D=np.zeros((n,n));C=np.zeros_like(D)
    # Long double guards the second difference for widely separated bins.
    a=np.arange(n+1,dtype=np.longdouble)
    f=a*a*np.log(np.maximum(1,a))
    d=np.arange(n)
    logavg=np.array(np.log(delta)-1.5+(f[d+1]+f[abs(d-1)]-2*f[d])/2,float)
    for r in ranks.T:
        difference=r[None,:]-r[:,None]
        D+=np.sign(difference)/4
        C-=logavg[abs(difference)]/(4*pi)
    # Directly use the untruncated order commutator. Its eigenvectors differ
    # from the globally projected and then restricted commutator of the SJ run.
    s,V=eigh(-D@D,driver='evd')
    # Finite lower bound on the off-diagonal RMS for any imaginary rank ≤520.
    tail=np.sqrt(np.maximum(0,s[:max(0,n-520)]).sum()/(4*n*(n-1)))
    rows=[]
    for z in (1,1.4):
        W=V[:,s>=(n*z/(64*pi))**2]
        assert W.shape[1]%2==0
        P,G,_,_,meta=algebra((W,W.T@D@W,W.T@C@W,W.shape[1]),1)
        obs=P@(G@(P.T@X))
        loc=local(t[mid],x[mid],obs[mid],H[mid])
        m=lambda y:y[mid]-y[mid].mean(0)
        coef=(m(Hbox)*m(obs)).sum(0)/(m(Hbox)**2).sum(0)
        rows.append([j,n,z,*meta[1:],*loc,*coef,baseline,tail])
    return rows

if __name__=='__main__':
    np.savetxt(sys.stdout,np.vstack([evaluate(n,j) for n in [500,1000,2000] for j in range(3)]),fmt='%.12g')
