"""Retrospective 1D reactor compression, not the full oscillation likelihood."""
import numpy as np
from contextlib import redirect_stdout
from io import StringIO
from scipy.special import ndtr,logsumexp,roots_legendre,ndtri
from gate import interp,gates
rng=np.random.default_rng(409)
N=65536
G=rng.standard_normal((2,N,3,3))
Q,R=np.linalg.qr(G[0]+1j*G[1])
diag=np.diagonal(R,axis1=1,axis2=2)
Q*= (diag/abs(diag))[:,None,:]
S=Q@Q.transpose(0,2,1)
F=np.exp(rng.uniform(-np.log(2),np.log(2),N))
assert abs(np.mean(abs(S[:,0,0])**2)-.5)<.01
def stats(m):
    U,d,_=np.linalg.svd(m)
    w=d*d
    # SVD descending, isolate the state beyond the larger gap.
    no=w[:,0]-w[:,1]>w[:,1]-w[:,2]
    p=np.where(no,abs(U[:,0,0])**2,abs(U[:,0,2])**2)
    delta=np.where(no,w[:,0]-w[:,1],w[:,0]-w[:,2])
    X=p*(1-p)*delta
    beta=np.linalg.norm(m[:,0,:],axis=1)
    return X,p,no,d.sum(1),beta,abs(m[:,0,0]),d[:,1]
def quant(x):return ' '.join('%.6g'%v for v in np.quantile(x,[.025,.5,.975]))
def free(X,y,s,n):
    # Integrate likelihood over predicted x'=X lambda^4, swapping MC and quadrature.
    # Truncate at eleven errors. Omitted likelihood < 6e-27 of peak.
    t,w=roots_legendre(n)
    pred=y+11*s*t
    assert min(pred)>0 and min(X)>0
    z=np.sort(X)
    cnt=np.searchsorted(z,pred/1e-8)-np.searchsorted(z,pred/1e12)
    return np.sum(w*np.exp(-.5*(11*t)**2)*11*s*cnt/len(X)/pred)/(4*np.log(1e5))
with redirect_stdout(StringIO()): cases=list(gates())
for name,M in cases:
    t,sd=interp(M)
    e,u,h=t[-3:]
    D=174.1*np.array([u,e,e*u/h])
    m=-1e9/M*F[:,None,None]*(D[:,None]*S*D)
    X,p,no,total,beta,bb,mid=stats(m)
    print(name,'yt/ymu %.5f d(MeV)'%(t[5]/u),*(f'{x:.7g}' for x in D*1000))
    for label,a in zip(['X','p3','sum','beta','bb','middle'],[X,p,total,beta,bb,mid]):
        print(label,quant(a))
    print('NO',sum(no),'IO',sum(~no),'sum>64.2 bb>28 bb>122 meV',*(round(np.mean(a>cut),6) for a,cut in [(total,.0642),(bb,.028),(bb,.122)]))
    E,U,T=t[-3:]+5*sd[-3:]*[1,1,-1]
    cap=2*1.01**2*1e9/M*174.1**2*E*U
    upper=cap**2*(1+(U/T)**2)
    assert max(mid)<=cap and max(X)<=upper
    print('stress upper X %.7g middle eV %.7g'%(upper,cap))
    for b in [.002466,.002571]:
        y=.0851*b/4
        s=(.0024*b+.000060*.0851)/4
        lo=(.0851-5*.0024)*(b-5*.000060)/4
        power=ndtr((y-upper)/s-ndtri(.95))
        L=-.5*((X-y)/s)**2
        locked=logsumexp(L)-np.log(N)
        rival=np.log(free(X,y,s,160))
        assert abs(rival-np.log(free(X,y,s,80)))<.001
        half=logsumexp(L[:N//2])-np.log(N//2)
        print('target %.7g sd %.7g floor %.7g power %.7g min_lambda %.5f'%(y,s,lo,power,(lo/upper)**.25))
        print('ln mean L/peak fixed %.5f free %.5f ln BF free/fixed %.5f half delta %.5f'%(locked,rival,rival-locked,half-locked))
        assert upper<lo and rival-locked>np.log(10) and power>=.9
    r=e/u
    J=np.array([[2*r,np.sqrt(1-4*r*r),0],[np.sqrt(1-4*r*r),-2*r,0],[0,0,1]])
    m0=-1e9/M*D[:,None]*J*D
    mult=(.0851*.002466/4/stats(m0[None])[0][0])**.25
    a=stats((mult**2*m0)[None])
    assert abs(a[0][0]-.0851*.002466/4)<1e-15 and .01<mult<1000
    print('witness lambda %.6g p3 %.6g'%(mult,a[1][0]))
    # Information thresholds under explicit hypothetical Gaussian experiments
    if name in ['common','reference']:
        for obs,est in [('sum',total),('beta^2',beta**2),('bb^2',bb**2)]:
            scale=ndtri(.95)+ndtri(.9)
            print('design',obs,'sigma90 median %.6g'%(np.median(est)/scale))
            for target in ({'sum':[.02,.01],'beta^2':[.04**2,.2**2],'bb^2':[.005**2,.01**2,.028**2,.122**2]}[obs]):
                print('SD proxy %.6g mean power %.6f'%(target,np.mean(ndtr(est/target-ndtri(.95)))))
