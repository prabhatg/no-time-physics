import numpy as np
from math import exp,lgamma,sqrt
A=np.loadtxt('action.csv',delimiter=',',skiprows=1)
def dim(r):
    a=np.ones(len(r));b=a*64
    from scipy.special import gammaln
    for _ in range(46):
        d=(a+b)/2
        m=.5*np.exp(gammaln(d+1)+gammaln(d/2)-gammaln(1.5*d))>r
        a=np.where(m,d,a);b=np.where(m,b,d)
    return b
def ac(y):
    x=y-y.mean();f=np.correlate(x,x,'full')[len(y)-1:]
    if f[0]==0:return len(y)
    t=1.
    for v in f[1:]/f[0]:
        if v<=0:break
        t+=2*v
    return t
def stats(a):
    v=a[:,5].reshape(8,-1)
    W=v.var(axis=1,ddof=1).mean()
    r=np.sqrt((127/128+v.mean(axis=1).var(ddof=1)/W)) if W else np.inf
    h=a[:,6:11]
    count=h.sum(axis=1)
    D=dim(count/(48*47/2))
    hist=h/np.maximum(count,1)[:,None]
    return D,hist,[a[:,4].mean()/24,a[:,5].mean(),a[:,5].std(),r,max(map(ac,v.reshape(4,-1)))]
print("d beta move meanS sdS Rhat maxIAT meanD absD TV rmsTime rmsLength J sdJ")
def reference(d):
    g=np.random.Generator(np.random.PCG64(348700+d))
    refs=[]
    for _ in range(1024):
        pts=g.random((48,d))
        if d==4:
            r=.5*g.random(48)**.25
            a=g.normal(size=(48,3))
            a*=((r*g.random(48)**(1/3))/np.linalg.norm(a,axis=1))[:,None]
            t=np.where(g.random(48)<.5,r,1-r)
            b=(t[None,:]-t[:,None])>np.linalg.norm(a[:,None,:]-a[None,:,:],axis=2)
        else:b=(pts[:,None,:]<pts[None,:,:]).all(axis=2)
        u=b.astype(int)
        h=np.bincount(np.minimum(4,(u@u)[b]),minlength=5)
        refs.append(h/max(h.sum(),1))
    return np.mean(refs,axis=0)
for d in [2,4]:
    ref=reference(d)
    for i,t in enumerate([0,.02,.08,.24,.6]):
        a=A[(A[:,0]==d)&(A[:,1]==i)]
        D,h,vals=stats(a)
        # Last four diagnostics meaningful only for d=2
        if d==2:
            time=2*np.sqrt(a[:,11]/48)
            length=(1-2*np.sqrt(a[:,12]/48))/.30
            data=[np.sqrt(np.mean((x-1)**2)) for x in [time,length]]+[a[:,13].mean(),a[:,13].std()]
        else:data=[]
        print(d,t,*['%.5f'%x for x in vals+[D.mean(),abs(D-d).mean(),.5*abs(h-ref).sum(1).mean()]+data])
