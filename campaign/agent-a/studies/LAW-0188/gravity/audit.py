"""Follow-ups: small secants, independent likelihood score, principal two-point test."""
import numpy as np
from entropy import run,base,modes,select,adj
from shape import R,split,distort,geometry,params
from shared import get,reps
from scipy.special import xlogy
n=512
def mean(x):return '%.6f %.6f'%(np.mean(x),np.std(x,ddof=1)/np.sqrt(len(x)))
def endpoints(W,mask):
    i,j=np.where(mask)
    X=W.real
    det=X[i,i]*X[j,j]-X[i,j]**2
    comm=abs(2*W.imag[i,j])
    idx=comm>1e-9*abs(W).max()
    occ=np.sqrt(det[idx])/comm[idx]-.5
    assert min(occ)>-1e-7
    occ=np.maximum(occ,0.)
    S=xlogy(1+occ,1+occ)-xlogy(occ,occ)
    return S
def test(P,A):
    K=base(4,n,A)
    pair=modes(1j*(K.T-K))
    link=K!=0
    space=np.triu(~(A|A.T),1)
    ceiling=1+np.log(np.sqrt(n-1)/2)
    def cov(c):
        M,_=select(4,n,pair,c)
        return M@adj(M)
    Z=cov('full')
    assert np.linalg.norm(Z.imag[space])<1e-8
    x=endpoints(Z,link)
    assert np.max(x)<ceiling
    W=cov('1')
    y=endpoints(W,link)
    z=endpoints(W,space)
    return [len(x),x.max(),len(y),y.max(),np.sum(y>ceiling),len(z),np.mean(z>ceiling)]
def score(P,A):
    return next(run(4,n,P,A,['1']))[7]
def likelihood(P,u,v):
    s,t,r=split(P)
    b,_,c=params(u,v)
    return np.sum(2*u*t*t+2*v*r*r-c*np.maximum(s-R,0.)**2-b*R**2)
print('rep links raw-max projected-links projected-max projected-excess projected-spacelike fraction-over')
results=[]
for r in reps:
    P,A=get(4,n,r)
    print(r,*('%.7g'%v for v in test(P,A)))
    s=score(P,A)
    row=[s]
    for j,h in [(0,.18),(1,.09)]:
        d=np.eye(2)[j]
        t=h*d
        g=(score(*distort(P,*t))-score(*distort(P,*(-t))))/(2*h)
        a=(geometry(*t)[0]-geometry(*(-t))[0])/(2*h)
        row.extend([g,g-a*s,likelihood(P,*d)])
    results.append(row)
X=np.array(results)
for j,label in [(0,'u'),(1,'v')]:
    g,err,w=X[:,1+3*j:4+3*j].T
    s=X[:,0]
    # Under fixed-membership coupling the score is centered conditionally on
    # region membership. A sample covariance is an unbiased derivative estimate.
    est=np.cov(s,w)[0,1]
    boot=np.array([np.cov(np.delete(s,i),np.delete(w,i))[0,1] for i in reps])
    print('half-step',label,'entropy',mean(g),'entropy-area',mean(err),
          'score derivative %.6f jackknife-SE %.6f'%(est,boot.std(ddof=0)*np.sqrt(len(s)-1)))
