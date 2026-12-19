from detectors import *
from itertools import permutations
from scipy.special import softmax,gammaln,logsumexp
from scipy.optimize import minimize_scalar,brentq
def host():
    rows=[]
    for n in range(3,8):
        P=np.array(list(permutations(range(n))))
        C=np.triu((P[:,:,None]<P[:,None,:]).astype(int),1)
        k=C@C
        a=np.array([((k==i)*C).sum((1,2)) for i in range(3)])
        act=n-2*a[0]+4*a[1]-2*a[2]
        f=C.sum((1,2))*2/(n*(n-1))
        rows.append(np.c_[n+0*f,act,f,a.T])
    return np.vstack(rows)
def dim(f):return brentq(lambda d:np.exp(gammaln(d+1)+gammaln(d/2)-gammaln(1.5*d))/2-f,1,50)
def test():
    X=host();n=X[:,0];price=np.sqrt(n/5)
    W,D,J,A,q,r=patch()
    Z=np.c_[n,X[:,2:]]
    print('P(r)',fmt(*r))
    def stats(p):
        t=p@Z;return np.r_[t,dim(t[1])]
    g=np.random.default_rng(325535)
    sample=g.choice(len(r),4096,p=r)
    for action in (0,.05):
        prior=n*np.log(5)-2*gammaln(1+n)-action*X[:,1]
        def rows(b):
            return np.array([softmax(prior-2*b*k*price) for k in range(len(r))])
        P=rows(1);ref=stats(P[0]);mix=r@P
        assert np.allclose(r@rows(0),P[0])
        print('action',action,'reference n f N0 N1 N2 d',fmt(*ref))
        for k,p in enumerate(P[1:],1):print('shift',k,fmt(*(stats(p)-ref)))
        print('mix shifts ESS relative to neutral draws',fmt(*(stats(mix)-ref),1/np.sum(mix**2/P[0])))
        if action:
            G=np.array([g.choice(5,p=np.bincount(n.astype(int)-3,weights=P[k])) for k in sample])
            cnt=np.bincount(5*sample+G,minlength=25).reshape(5,5)
            save('counts.dat',cnt)
            def nll(b):
                return -sum(row@np.log(np.bincount(n.astype(int)-3,weights=y)) for row,y in zip(cnt,rows(b)))
            t=minimize_scalar(nll,bounds=(-1,2),method='bounded')
            print('fit AIC fixed and one slope, slope estimate',fmt(2*nll(0),2*t.fun+2,t.x))
            print('log normalizer ratio cost per later event',fmt(*[(logsumexp(prior)-logsumexp(prior-2*k*price))/(P[k]@n) for k in range(5)]))
    # Loss on a known three-vertex chain within each marked region
    clicks=A[:,[0,1,3]].sum(1)
    h=q@clicks;var=q@(clicks**2)-h*h
    # measured reports per patch: binomial thinning
    print('chain mean variance relative RMS per sqrt(patches)',fmt(h,var,np.sqrt(h+var)/h))
    for m in [16,256,1024]:
        events=g.choice(clicks,(5000,m),p=q).sum(1).astype(int)
        reported=2*g.binomial(events,.5)
        print('patches',m,'relative RMS to actual, fixed mean',fmt(np.sqrt(np.mean((reported-events)**2))/(h*m),np.sqrt(np.mean((reported-h*m)**2))/(h*m)))
if __name__=='__main__':test()
