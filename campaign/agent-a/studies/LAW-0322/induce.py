from orders import *
from scipy.special import softmax,xlogy,gammaln,logsumexp
from scipy.optimize import brentq
from functools import lru_cache
from bisect import bisect_left
@lru_cache(None)
def dim(n,k):
    return brentq(lambda d:np.exp(gammaln(d+1)+gammaln(d/2)-gammaln(1.5*d))/2-k/comb(n,2),1,40)
def measure(p):
    n=len(p);C=adj(p);a=hist(C);f=C.sum()/comb(n,2)
    tail=[]
    for i in p:
        j=bisect_left(tail,i)
        if j==len(tail):tail.append(i)
        else:tail[j]=i
    t=[f,dim(n,int(C.sum())),*a[:4],len(tail),action(C,.2),n-2*a[0]+4*a[1]-2*a[2]]
    for m2 in (0,.5,1):
        K=response(C,np.sqrt(m2),n);D=K-K.T
        if m2==1:E,V=np.linalg.eigh(1j*D)
        else:E=np.linalg.eigvalsh(1j*D)
        G=.5*np.log1p(E**2).sum()
        u=E[E>1e-10]
        w=u/u.sum()
        t.extend([G,-xlogy(w,w).sum()])
        if m2==1:
            Z=abs(V[:,E>1e-10])**2
            esc=1-(Z@w)@Z.sum(1)
            assert -1e-9<=esc<=1+1e-9
            t.extend([esc,w@w,u[-1]/n,len(w)])
    return t
def draw(n,trial):
    g=np.random.default_rng((322700 if trial else 322800)+n)
    return np.array([measure(g.permutation(n)) for _ in range(1024 if trial else 4096)])
def pair(x,p,q):
    y=x-p@x;z=x-q@x
    return [(q-p)@x,np.linalg.norm(q*z-p*y)*np.sqrt(len(x)/(len(x)-1))]
def forecast(x,p,c):
    a=x-p@x;b=c-p@c;u=-p@(a*b)
    return [u,np.linalg.norm(p*(a*b+u))*np.sqrt(len(x)/(len(x)-1))]
def ess(p):return 1/(p@p)
if __name__=='__main__':
    results=[]
    for n in (30,50,80):
        A0=draw(n,True)
        p=softmax(-.05*A0[:,7])
        for j in (13,14):
            c=A0[:,j]
            r=[n,j,ess(p),*[item for a in A0[:,:7].T for item in forecast(a,p,c)]]
            print('pilot n cost ESS predicted shift and SE',fmt(r))
            results.append(r)
    save('pilot.dat',results)
