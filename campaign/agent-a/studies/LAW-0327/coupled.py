"""Use only the shuffled adjacency, marks and count-to-length conversion in the solver."""
from rays import *
from scipy.linalg import solve_banded
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
def construct(n,rng,exact):
    u=np.arange(n+1)/n
    ds=np.diff(R*np.arcsin(np.sqrt(C)*u)/np.sqrt(C))
    hops=ds if exact else rng.poisson(4000*ds)/4000
    labels=rng.permutation(n+1)
    marks=np.zeros(n+1);marks[labels]=u
    E=[{} for i in labels]
    for l,r,h in zip(labels,labels[1:],hops):
        E[l][r]=E[r][l]=h
    i=marks.argmin();last=-1
    h=[];nodes=[i]
    for _ in range(n):
        ((j,k),)=[p for p in E[i].items() if p[0]!=last]
        last,i=i,j;h.append(k);nodes.append(j)
    return marks[nodes],np.array(h)
def solve(n,rng,exact=False,refine=False,long=False):
    u,h=construct(n,rng,exact);s=np.sqrt(1-C)
    r=R*u;f,a,A,b,_,_=fields(u)
    w=(r[:-1]+r[1:])**2/(4*h)
    left,right=r[:-1],r[1:]
    volume=np.r_[h*(3*left**2+2*left*right+right**2)/12,0]+np.r_[0,h*(left**2+2*left*right+3*right**2)/12]
    base=3*C/(2*R**2)*volume
    L=np.vstack([np.r_[0,-w[:-1]],np.zeros(n),np.r_[-w[:-1],0]])
    B=np.r_[np.zeros(n-1),w[-1]*s]
    diag=w+np.r_[0,w[:-1]]
    def lapseGraph(S):
        L[1]=diag+(base*S)[:-1]
        return np.r_[solve_banded((1,1),L,B,check_finite=False),s]
    p=1+a+2*(u*A/2+(a+u*(-alpha*u+a*A+b)/2))
    Nmid=lapseGraph(p)
    def full(th):
        x=np.cos(th)
        return lapseGraph(1+a*(1-x)+2*tang(u,x))
    def fun(t,th):return full(th)/Nmid
    t=np.linspace(0,10,501 if refine else 251)
    sol=solve_ivp(fun,(0,40*pi if long else 10),0*u,rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True,max_step=.6)
    assert sol.success
    drift=max(abs(sol.sol(40*pi)-40*pi)) if long else 0
    Y=np.stack([full(z) for z in sol.sol(t).T])
    def trace(bias):
        T=four.copy()
        for i in list(range(n-1,-1,-1))+list(range(n)):
            # Midpoint lapse on each edge. Interpolate in emission time.
            N=(Y[:,i]+Y[:,i+1])/2
            d=.12*h[i]*bias
            q=d/np.interp(T,t,N)
            for _ in range(4):
                q=d/np.interp(T+q/2,t,N)
            T+=q
        assert T.max()<10
        return T
    O=trace(1);Z=trace(1.02)
    return np.r_[O,cr(O)-cr(four),cr(Z)-cr(four),drift,Z]
if __name__=='__main__':
    rng=np.random.default_rng(32723)
    target=echo(.12,four)[1]
    records=[]
    for n in [64,256]:
        ref=solve(n,rng,True)
        print('exact n defect bias refineMaxPhase',n,ref[4],ref[5],max(abs(ref[:4]-solve(n,rng,True,True)[:4])))
        X=np.array([solve(n,rng,long=i==0) for i in range(24)])
        records.append(X)
        print(n,'abs median max, 2pct median, abs phase med original biased, 20cycle drift',
            np.median(abs(X[:,4])),max(abs(X[:,4])),np.median(abs(X[:,5])),np.median(abs(X[:,:4]-target)),np.median(abs(X[:,7:]-target)),X[0,6])
    np.savetxt('coupled.dat',np.vstack(records),fmt='%.14g')
