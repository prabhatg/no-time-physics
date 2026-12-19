import numpy as np
from induce import records
from math import log,comb
from bisect import bisect_left
from scipy.stats import t
def ess(x):
    x=x-x.mean()
    if np.ptp(x)==0:return 0
    r=np.correlate(x,x,'full')[len(x)-1:]
    pairs=(r[1:-1:2]+r[2::2])/r[0]
    return len(x)/(1+2*sum(pairs[:next((i for i,v in enumerate(pairs) if v<=0),len(pairs))]))
def split_rhat(X):
    Y=X.reshape(8,-1)
    W=Y.var(axis=1,ddof=1).mean()
    if W==0:return 1e9
    return np.sqrt(1-1/Y.shape[1]+Y.mean(axis=1).var(ddof=1)/W)
def ci(x):
    return t.ppf(.975,3)*np.std(x,ddof=1)/2
A=[]
for line in open('direct.dat'):
    a=line.split();A.append(list(map(float,a[:10])))
    if len(a)>10:
        p=list(map(int,a[10:]))
        _,_,e,c,T,*_=records(p)
        assert len(p)==int(a[0]) and abs(log(T)-float(a[8]))<1e-6
        tail=[]
        for z in p:tail[bisect_left(tail,z):bisect_left(tail,z)+1]=[z]
        R=sum(x<y for j,y in enumerate(p) for x in p[:j])
        assert list(map(int,a[4:8]))==[R,e,len(tail),c]
A=np.array(A).reshape(4,4,2000,5,10)
assert np.all(A[:,:,:,0,2]==np.arange(2000))
for n,B in zip([10,30,50,80],A):
    trips=B[:,-1,0,-1]
    print('n trips',n,*trips.astype(int))
    for j,s in enumerate([0,1,2,4,8]):
        Y=B[:,:,j]
        assert np.all(Y[:,:,0]==n) and np.all(Y[:,:,3]==s)
        R,E,H,C,L=Y.transpose(2,0,1)[4:9]
        V=np.array([R/comb(n,2),E,H,L,E+C==n])
        av=V.mean(axis=2)
        if j==0:ref=av.copy()
        stats=np.array([av[0],av[1]/ref[1],av[2]/ref[2],av[4]])
        means=stats.mean(axis=1);width=np.array([ci(x) for x in stats])
        minimum=min(ess(x) for z in V[:4] for x in z)
        maximum=max(split_rhat(z) for z in V[:4])
        good=minimum>=40 and maximum<1.05 and min(trips)>=2
        gap=abs(means[:3]-[.5,1,1])-[.05,.2,.2]
        verdict='unresolved'
        if good:
            if np.all(gap+width[:3]<0):verdict='inside'
            if np.any(gap-width[:3]>0):verdict='outside'
        print('S',s,'R linkRatio heightRatio forest +/-',*['%.6g'%x for x in np.r_[means,width]],'minESS maxRhat %.5g %.6g'%(minimum,maximum),verdict)
        if n==10:
            rows=open('content.log').read().split('n connected total forest 10 0 ')[1].split('n connected total forest 10 1')[0]
            f,r=map(float,next(x for x in rows.splitlines() if x.startswith(str(s)+' ')).split()[4:6])
            print('exact errors %.6g %.6g'%(abs(means[0]-r),abs(means[3]-f)))
        for h in range(4):
            print('chain',h,'R E H logT F ESS(R E H logT)',*['%.7g'%x for x in [*av[:,h],*[ess(z[h]) for z in V[:4]]]])
