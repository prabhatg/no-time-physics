from mobile import *
from scipy.special import gammaln
rng=np.random.default_rng(321682)
@lru_cache(None)
def dimension(n,num):
    r=2*num/(n*(n-1))
    return brentq(lambda d:np.exp(gammaln(d+1)+gammaln(d/2)-gammaln(1.5*d))/2-r,1,24)
def sample(p,eps):
    n=len(p);u=np.arange(n)
    C=(u[:,None]<u)&(p[:,None]<p)
    for b in (4,16):
        assert np.array_equal(C,(b*u[:,None]<b*u)&(p[:,None]/b<p/b))
    K=(C.astype(int)@C)
    r=1-eps
    a=K[C];f=r**a*(1-2*eps*a/r+eps**2*a*(a-1)/(2*r*r))
    action=eps*(n-2*eps*f.sum())
    mark=(u//(n//3)+p//(n//3)==2)
    labels=np.eye(3)[u//(n//3)]*mark[:,None]
    R=C*r**K
    A=np.eye(n)+R+R.T
    D=A/A.sum(1)[:,None]
    delivered=D.sum(0)@labels
    w=(1+delivered)/(1+n/9)
    raw=(1+labels.sum(0))/(1+n/9)
    center=labels[:,1]>0
    layers=np.bincount(K[C&center[:,None]&center],minlength=3)
    return action,w,raw,np.r_[dimension(n,int(C.sum())),center.sum(),layers[:3]]
def quantities(w,n,eps):
    z=summary(w)[1][0]
    hh=heavy(w,2,1);e,V,p,on=eig(hh)
    z0=eig(chain(w))[3]+np.log(4)
    # Active projected mean-field matrix element at the central bond.
    X=links(4)[0];d=np.tile(X@w,4)
    # Kick couples to TOTAL flux, including heavy charges.
    for t,(l,h) in enumerate(labels):
        d[6*t:6*t+6]+=np.cumsum(np.eye(4)[l]-np.eye(4)[h])[:-1]@w
    _,_,i,j,b,_=links(4);i,j=i[b==1],j[b==1]
    i=np.concatenate([i+k*6 for k in range(4)]);j=np.concatenate([j+k*6 for k in range(4)])
    R=(V*p)@V.T
    ratio=(R[i,j]@np.exp(-(d[i]-d[j])**2))/R[i,j].sum()
    assert ratio>0 and abs(np.sqrt(-np.log(ratio))/np.sqrt(w[1])-np.sqrt(w[1]))<1e-9
    return np.r_[2*z,on-z0,np.sqrt(w[1]),ratio,e[1]-e[0],*echo(e[1]-e[0],sum(w)*(1+n/9),eps)]
def paired(x,p,q):
    a=p@x;b=q@x
    t=q*(x-b)-p*(x-a)
    return np.array([a,b-a,np.linalg.norm(t)*np.sqrt(len(x)/(len(x)-1))])
results=[]
for n in [36,54]:
    X=np.array([rng.permutation(n) for _ in range(2048)])
    for eps,raw in [(.2,0),(.1,0),(.4,0),(.2,1)]:
        rows=[]
        for perm in X[:2048 if eps==.2 and not raw else 512]:
            S,w,u,V=sample(perm,eps)
            if raw:w=u
            a=quantities(w,n,eps)
            rows.append([S,*w,*u,*V,*a])
        A=np.array(rows)
        la=-.05*A[:,0];lp=la+A[:,12];lq=lp+A[:,13]
        p=softmax(lp);q=softmax(lq)
        print(n,eps,raw,len(A),'ESS',fmt([1/(softmax(x)@softmax(x)) for x in (la,lp,lq)]))
        for key,i in zip('volume dimension central covers one two length attenuation gap event independent'.split(),[2,7,8,9,10,11,14,15,16,17,18]):
            print(key,fmt(paired(A[:,i],p,q)))
        print('raw_rms',fmt([np.sqrt(q@((np.sqrt(A[:,2])-np.sqrt(A[:,5]))**2))]))
        v=np.r_[n,eps,raw,len(A),[1/(softmax(x)@softmax(x)) for x in (la,lp,lq)],np.array([paired(x,p,q) for x in A.T]).flatten()]
        results.append(v)
        if eps==.2 and not raw:
            # Direct replay on the same geometries at three boost factors using the proven rank identity.
            save('order'+str(n)+'.dat',np.c_[X.astype(int),A[:,[0,2,7,8,12,13,15]]])
save('larger.dat',results)
