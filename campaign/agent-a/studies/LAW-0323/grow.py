from find import *
from math import factorial
from bisect import bisect_left
from scipy.special import xlogy
from pathlib import Path
import sys
def save(f,X):
    if '--write' in sys.argv:np.savetxt(f,X,fmt='%.13g')
    assert np.allclose(X,np.loadtxt(f),atol=2e-10,rtol=2e-8)
def fmt(x):return ' '.join('%.10g'%a for a in x)
def height(p):
    z=[]
    for i in p:
        l=bisect_left(z,i)
        if l==len(z):z.append(i)
        else:z[l]=i
    return len(z)
def observables(p,C,K):
    e,V=np.linalg.eigh(1j*(K-K.T))
    pos=e>1e-10
    if pos.sum():
        Z=abs(V[:,pos])**2;w=e[pos]/e[pos].sum()
        escape=1-(Z@w)@Z.sum(1)
    else:escape=0
    return [height(p),C.sum(),hist(C)[0],escape,float(pos.any()),sum(pos),np.linalg.norm(K)**2]
def insert(p,k):
    return tuple(j+int(j>=k) for j in p)+(k,)
def enumerate_all(n):
    parent={(): (1.,1.,1.,1.)}
    for m in range(1,n+1):
        current={};rows=[]
        for p,(d,h,weight,local) in parent.items():
            choices=[]
            for i in range(m):
                a=insert(p,i);C=adj(a);K,g,b=matrices(C)
                k=K[:-1,-1];D=(K-K.T)[:-1,:-1]
                x=np.linalg.solve(np.eye(m-1)+D,k)
                assert abs(1+x@x-g/d)<1e-10
                # old field and two growth laws must agree at height <=2
                if height(a)<=2:assert abs(b-g)<1e-10
                choices.append((a,g,b,d/g,h/b,C,K))
            for a,g,b,sg,sl,C,K in choices:
                w=weight*sg/sum(v[3] for v in choices)
                l=local*sl/sum(v[4] for v in choices)
                current[a]=(g,b,w,l)
                if m>=6:rows.append([*a,g,b,w,l,*observables(a,C,K)])
        assert len(current)==factorial(m)
        parent=current
        if m<6:continue
        A=np.array(rows);save('orders%d.dat'%m,A)
        g,b,w,l=A[:,m:m+4].T
        assert abs(w.sum()-1)<1e-10 and abs(l.sum()-1)<1e-10
        print('size',m)
        for title,y in [('flat',g*0+1),('global',1/g),('retarded',1/b),('double',1/b**2),('retryGlobal',w*len(w)),('retryLocal',l*len(l))]:
            q=y/y.sum()
            h=q@A[:,m+4:]
            h[3]/=h[4] # condition on at least one mode
            z=A[:,m+4]
            print(title,'survivalOrNorm cost/N deltaEntropy height pairs links escape support rank norm2 clock',fmt([y.mean(),-np.log(y.mean())/m,
              -xlogy(q,q).sum()-np.log(len(q)),*h,q@(1-2.**(-z))]))
        for x,y in [(1/g,w),(1/b,l),(1/g,1/b)]:
            print('TV',fmt([.5*np.abs(x/x.sum()-y/y.sum()).sum()]))
def history(C,N,rng,mode):
    n=len(C);K=matrices(C)[0];count=np.zeros(n);allok=0
    order=np.argsort(C.sum(0),kind='stable')
    assert all(np.where(order==i)[0][0]<np.where(order==j)[0][0] for i,j in zip(*np.nonzero(C)))
    flags=[]
    for size in range(0,N,10000):
        z=(rng.normal(size=(10000,n))+1j*rng.normal(size=(10000,n)))/np.sqrt(2)
        u=rng.random(size=z.shape)
        phi=np.zeros_like(z)
        live=np.zeros_like(u,bool)
        for j in order:
            I=C[:,j]>0
            phi[:,j]=(z[:,I]-phi[:,I]/6).sum(1)/2
            live[:,j]=live[:,I].all(1)&(u[:,j]<np.exp(-abs(phi[:,j])**2))
        assert np.max(abs(phi-z@K))<1e-11
        assert np.array_equal(live,(~(u>=np.exp(-abs(z@K)**2))) & ((u>=np.exp(-abs(z@K)**2)).astype(int)@C==0))
        count+=live.sum(0)
        allok+=live.all(1).sum()
        if mode:
            base=live[:,:-2].all(1)
            flags.extend(np.bincount((live[base,-2]*2+live[base,-1]).astype(int),minlength=4))
    p=1/matrices(C)[2];se=np.sqrt(p*(1-p)/N)
    assert abs(allok/N-p)<5*se
    print('trials predicted observed SE expected-size-sample',fmt([p,allok/N,se,count.sum()/N]))
    if mode:print('both fail, B, A, both counts',*np.array(flags).reshape(-1,4).sum(0))
def fork(r,s,i,j):
    C=np.zeros((r+s+i+j,)*2,int)
    C[:r,r:]=1;C[r:r+s,r+s+i:]=1
    return C
if __name__=='__main__':
    enumerate_all(7)
    rng=np.random.default_rng(323685)
    for p in [(0,1,2),(2,5,3,0,4,1),(2,5,4,0,1,3)]:history(adj(p),200000,rng,False)
    history(fork(2,6,1,1),200000,rng,True)
