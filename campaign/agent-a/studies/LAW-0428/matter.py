"""Check closed predictions using all 4096 one-body eigensystems per mass."""
import numpy as np
from math import sqrt,cosh,log,exp,tanh
from scipy.special import softmax
from exposure import arrays
def match(x,y):
    assert np.allclose(x,y,rtol=0,atol=5e-11),(x,y)
def run(n,m):
    x,_,d=arrays(n)
    h=np.zeros((2**n,2*n,2*n))
    h[:,:n,:n]=m*np.eye(n)
    h[:,n:,n:]=-m*np.eye(n)
    i=np.arange(n)
    h[np.arange(len(x))[:,None],i,n+((i+x)%n)]=1
    h[:,n:,:n]=h[:,:n,n:].transpose(0,2,1)
    val=np.linalg.eigvalsh(h)
    count=1+np.roll(x,1,axis=1)-x
    e=np.sqrt(m*m+np.arange(3))
    delta=e[1]-(e[0]+e[2])/2
    match(val[:,n:],np.sort(e[count],axis=1))
    match((val**4).sum(axis=1)/2-n*(m*m+1)**2,d)
    match(val[:,:n].sum(axis=1),-n*e[1]+delta*d)
    print('N %d m %.1f unit J ground penalty %.10f sectors %d'%(n,m,delta,len(x)))
    for beta in (5,10,20,40):
        a=[2*log(2*cosh(.5*beta*r)) for r in e]
        b=a[1]-.5*(a[0]+a[2])
        z=exp(-b)
        u=tanh(b/2)
        lp=np.logaddexp(0,-beta*val).sum(axis=1)
        match(lp,n*a[1]-d*b)
        match(softmax(lp)@x,.5)
        w=softmax(np.where(x[:,0]==1,lp,-np.inf))
        remote=w@x
        response=np.array([(1+(u**j+u**(n-j))/(1+u**n))/2 for j in range(n)])
        match(remote,response)
        full=2/((1+z)**n+(1-z)**n)
        match(w[-1],full)
        match(w@d,n*z*((1+z)**(n-1)-(1-z)**(n-1))/((1+z)**n+(1-z)**n))
        match(w@count,1+np.roll(response,1)-response)
        print('beta %d penalty %.9f opposite %.9f contrast %.9f repair %.9f meanD %.9f'%(beta,b/beta,remote[n//2],2*remote[n//2]-1,full,w@d))
        if beta==10:
            print('clocks',' '.join('%.7f'%r for r in w@count))
    # Compare canonical fillings at zero T, against a perfect matching
    for k in [1,n//2,n-1,n]:
        onepair=val[1,:k].sum()-val[-1,:k].sum()
        print('particles %d first pair energy shift %.9f'%(k,onepair))
        match(onepair,2*delta if k==n else e[1]-e[2])
run(12,0.)
run(12,1.)

# Extension after the primary check. Exact fixed-particle ensembles by two methods.
def canonical(n,m,beta):
    x,_,d=arrays(n)
    i=np.arange(n)
    hop=np.zeros((len(x),n,n))
    hop[np.arange(len(x))[:,None],i,(i+x)%n]=1.
    sig=np.linalg.svd(hop,compute_uv=False)
    e=np.sqrt(m*m+sig**2)
    val=np.hstack([-e,e])
    coef=np.zeros((len(x),n+1))
    coef[:,0]=1
    for energy in val.T:
        coef[:,1:]+=coef[:,:-1]*np.exp(-beta*energy[:,None])
    r=np.hstack([0,np.arange(2,n+1,2)])
    from math import comb
    def weight(D,k):
        w=np.array([1.])
        for level,copies in enumerate((D//2,n-D,D//2)):
            for _ in range(copies):
                w=np.convolve(w,[1,2*cosh(beta*sqrt(m*m+level)),1])
        return w[k]*comb(n,D)
    print('canonical m %.1f beta %d'%(m,beta))
    for k in (6,9,11,12):
        w=coef[:,k]*x[:,0]
        w/=w.sum()
        dist=np.array([weight(D,k) for D in r])
        dist/=dist.sum()
        match(dist@r,w@d)
        for j in range(n):
            odd=np.array([sum(comb(j,l)*comb(n-j,D-l) for l in range(1,min(D,j)+1,2))/comb(n,D) for D in r])
            match(1-dist@odd,w@x[:,j])
        print('k %d p1 %.8f p5 %.8f p6 %.8f meanD %.8f'%(k,w@x[:,1],w@x[:,5],w@x[:,6],w@d))
for m in [0,1]:
    for beta in [10,20]:canonical(12,m,beta)
