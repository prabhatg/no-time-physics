from color import *
from fractions import Fraction as F
from math import factorial
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.special import iv
from scipy.integrate import quad
from itertools import combinations
r=np.random.default_rng(310658)
# Strict angle second moment from integrating two ordered pairs.
m=lambda j:F(1,(j+1)*(j+2))
k=(2*m(0)*m(2)+2*m(1)**2)/4
assert k==F(5,144)
print('area integral and strict leading coefficient',k,k*factorial(4)/2)
for mu in [16,64,256,1024,4096,65536]:
    def weight(z):
        x=z/mu
        return z**4*np.exp(-z)*(-(1+x)*np.log(x)-2*(1-x))
    R=quad(weight,0,min(mu,100),epsabs=1e-10)[0]
    log('strict quadratic per area, A=1, scaled by rho/log',mu,float(k)*R/(2*mu),float(k)*R/(2*np.log(mu)))
for beta in [.5,1.,2.,4.]:
    t=np.arange(1024)*2*np.pi/1024
    q=np.average(np.cos(t),weights=np.exp(beta*np.cos(t)))
    assert abs(q-iv(1,beta)/iv(0,beta))<1e-12
    log('isolated U1 plaquette',beta,q)
# Transitive reduction, then smallest contact via smallest real eigenvalue.
for mu in [128,512,2048]:
    raw=[]
    for trial in range(12):
        n=r.poisson(mu)
        x=np.sort(r.uniform(size=n))*np.sqrt(2*mu)
        y=r.uniform(size=n)*np.sqrt(2*mu)
        i=[];j=[]
        for a in range(n):
            b=np.flatnonzero(y[a+1:]>y[a])+a+1
            b=b[np.minimum.accumulate(y[b])==y[b]]
            i.extend([a]*len(b));j.extend(b)
        u=x[j]-x[i];v=y[j]-y[i]
        row=[]
        for w in [u,v]:
            for z in [w,np.minimum(w,2),w*np.exp(-w/2)]:
                L=sparse.csr_matrix((z/2,(i,j)),shape=(n,n))
                b=-eigsh(L+L.T,k=1,which='SA',return_eigenvectors=False,v0=np.linspace(1,2,n),tol=1e-11)[0]
                assert b>=max(z)/2-1e-9
                row.append(b)
        log('contacts',mu,trial,n,len(i),*row)
        raw.append(np.max(np.reshape(row,(2,3)),axis=0))
        if trial==0:
            g=Haar(r,n)
            # straight transport in constant Abelian curvature, embedded in SU(3)
            U=np.exp(1j*(x[i]*y[j]-y[i]*x[j])/4)
            T=I*np.stack([U,U.conj(),np.ones_like(U)],axis=1)[:,None,:]
            z=(u/2)[:,None,None]
            assert np.max(abs(dag(T)@(z*T)-z*I))<1e-9
            assert np.max(abs(z*(g[j]@T@dag(g[i]))-g[j]@(z*T)@dag(g[i])))<1e-9
    log('contact mean sd max',mu,*np.mean(raw,0),*np.std(raw,0,ddof=1),*np.max(raw,0))
# t in [0,1], spatial radius min(t,1-t). Sample uniform by inverse CDF.
for mu in [128,512,1024]:
    for trial in range(4):
        n=r.poisson(mu)
        v=r.uniform(size=n)
        t=np.sort(np.where(v<.5,(2*v)**.25/2,1-(2-2*v)**.25/2))
        X=r.standard_normal((n,3));X*=((.5-abs(t-.5))*r.random(n)**(1/3)/np.linalg.norm(X,axis=1))[:,None]
        D=X[:,None]-X[None,:]
        C=(t[None,:]-t[:,None])>np.linalg.norm(D,axis=-1)
        B=sparse.csr_matrix(C,dtype=int)
        L=B-B.multiply(B@B>0)
        L=L.tocsr()
        H=(L@L).tocoo();dense=L.toarray()
        paths=[]
        for i,j,d in zip(H.row,H.col,H.data):
            if d<2:continue
            ids=np.flatnonzero((dense[i]*dense[:,j]))
            assert len(ids)==d
            for a,b in combinations(ids,2):
                paths.append((i,a,b,j,C[i].astype(int)@C[:,j]==2))
        i,a,b,j,strict=np.asarray(paths).T
        G=Haar(r,n)
        def edge(i,j):
            x,y=(X[j]-X[i])[:,:2].T
            h=np.hypot(x,y);s=np.sin(h)/h
            U=np.tile(I,(len(i),1,1))
            U[:,0,0]=U[:,1,1]=np.cos(h)
            U[:,0,1]=(1j*x+y)*s;U[:,1,0]=(1j*x-y)*s
            return U
        P=edge(a,j)@edge(i,a);Q=edge(b,j)@edge(i,b)
        w=characters(dag(P)@Q)[:,0]
        def f(i,j):return G[j]@edge(i,j)@dag(G[i])
        z=characters(dag(f(a,j)@f(i,a))@f(b,j)@f(i,b))[:,0]
        assert max(abs(w-z))<1e-9
        def u(i,j):return np.exp(1j*(X[j,0]-X[i,0]))
        assert max(abs(u(i,a)*u(a,j)-u(i,b)*u(b,j)))<1e-9
        def pure(i,j):return G[j]@dag(G[i])
        assert abs(pure(a,j)@pure(i,a)-pure(b,j)@pure(i,b)).max()<1e-9
        assert min(w)<1-1e-8
        log('4D all count deficit strict count deficit',mu,trial,n,len(i),np.mean(1-w),sum(strict),np.mean(1-w[strict==1]))
