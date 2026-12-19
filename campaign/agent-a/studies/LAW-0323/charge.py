from curved import *
from staggered import graph
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal
from functools import lru_cache
length=np.sqrt(2)
@lru_cache(None)
def base(n):
    T,L,M=graph(n,0,0)
    X=L-.25*(-1.)**np.arange(n-1)
    a=length/n
    return (-.5/a)*T,.5*a*X**2
def gap(n,F):
    T,X=base(n)
    H=T+diags(X@F)
    v=np.ones(H.shape[0]);v[0]+=1
    vals,V=eigsh(H,k=2,which='SA',v0=v,tol=1e-11)
    assert np.linalg.norm(H@V-V*vals)<1e-7
    return (vals[1]-vals[0])**2
def rank_estimate():
    out=[]
    for N in (50,100,200):
        rng=np.random.default_rng(323800+N);pool=[]
        for a,k in profiles:
            bins=np.zeros((2,8,8))
            for j in range(64):
                u,v=draw(rng,N,a,k)
                for z,(x,y) in enumerate([(u,v),tuple((np.argsort(np.argsort(x))+.5)/N for x in (u,v))]):
                    bins[z]+=np.histogram2d(x,y,bins=8,range=[[0,1],[0,1]])[0]
            for s in ([1,-1] if a else [1]):
                Z=bins/N
                if s<0:Z=Z[:,:,::-1]
                pool.append(Z)
        out.append(pool)
    return np.array(out)
def projected(a,k,s):
    u=(np.arange(1024)+.5)/1024
    F=profile(u[:,None],u[None,:],a,k,s)
    return F.reshape(8,128,8,128).mean((1,3))
def test():
    A=rank_estimate();nlist=[6,8,10,12,14,16]
    vac=np.array([gap(n,np.zeros(n-1)) for n in nlist])
    ix=0;rows=[]
    for a,k in profiles:
        for s in ([1,-1] if a else [1]):
            exact=projected(a,k,s)
            z=A[:,ix]
            rms=np.sqrt(((z-exact)**2).mean((2,3)))
            R=np.ones_like(exact)
            # Known-coordinate conformal gauge makes lapse/length ratio one.
            N=np.sqrt(z*R);L=np.sqrt(z/R)
            assert np.allclose(N*L,z)
            u=(np.arange(2048)+1)/2049
            Fc=profile(u,1-u,a,k,s)
            f=2*np.mean(np.sin(pi*u)**2*Fc)*2048/2049
            d=(2049/length)**2
            def freq(v):
                return eigh_tridiagonal(2*d+v,np.full(2047,-d),select='i',select_range=(0,0),eigvals_only=True)[0]
            pred=freq(Fc/pi)-freq(0*Fc)
            Y=[]
            for n in nlist:
                x=np.arange(1,n)/n
                Y.append(gap(n,profile(x,1-x,a,k,s)))
            y=(np.array(Y)-vac)/f
            intercept=np.polyfit(1/np.array(nlist[-4:]),y[-4:],1)[1]
            n=12
            u=np.arange(1,n)/n
            Z=z[-1,1]
            # average the two one-sided cells at cut/bin boundary
            vals=np.array([np.mean([Z[int((w+h)*8),int((1-w-h)*8)] for h in (-1e-8,1e-8)]) for w in u])
            measured=(gap(n,vals)-vac[3])/(2*np.sin(pi*u)**2@vals/n)
            print('profile',ix,'rms direct/rank by size, ratio effective m² by sites, extrap m², bosonized, rank12',fmt([*rms.ravel(),*y,intercept,pred/f,measured]))
            rows.append([ix,*rms.ravel(),*y,intercept,pred/f,measured]);ix+=1
    save('charge.dat',rows)
if __name__=='__main__':test()
