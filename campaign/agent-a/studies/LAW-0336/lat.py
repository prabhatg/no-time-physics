"""Axis-plane calibration and finite-ball measurements, equal-time cubic vacuum."""
import os
for k in ('MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from scipy.special import ellipk,xlogy,expn
from scipy.linalg import eigh
from scipy.stats import t
masses=[0.,1/16]
counts=np.array([16,28,48,80,128,224])
areas=np.sqrt(24*np.pi*counts)
centers=np.random.default_rng(336712).uniform(size=(8,3))
sites=np.stack(np.meshgrid(*[np.arange(-4,6)]*3),-1).reshape(-1,3)

def boson(b):
    assert b.min()>=-1e-7
    b=b.clip(0)
    return xlogy(b+1,b+1)-xlogy(b,b)

def modes(X,P):
    x,V=eigh(X)
    assert x.min()>0
    H=(V*np.sqrt(x))@V.T
    I=(V/np.sqrt(x))@V.T
    eig,U=eigh(H@P@H)
    assert eig.min()>0
    U=U[:,::-1]
    return boson(np.sqrt(eig[::-1])-.5),I@U,H@U

def probe(W,inputs):
    X,P=inputs
    A,B=W
    assert np.max(abs(A.T@B-np.eye(A.shape[1])))<1e-7
    return modes(A.T@X@A,B.T@P@B)[0].sum()

def mid(n):
    return 4*np.sin(np.pi*(np.arange(n)+.5)/n)**2

def fftkernel(M,N):
    d=mid(N)
    w=np.sqrt(d[:,None,None]+d[None,:,None]+d[None,None,:]+M)
    def tab(a):
        # Convert the FFT samples to half-step Fourier quadrature at absolute offsets.
        i=np.arange(10)
        Z=np.fft.ifftn(a)[:10,:10,:10]*np.exp(1j*np.pi*(i[:,None,None]+i[None,:,None]+i[None,None,:])/N)
        assert np.max(abs(Z.imag))<1e-11
        return Z.real.copy()
    return tab(.5/w),tab(.5*w)

def ball(N):
    kernels=[fftkernel(M,N) for M in masses]
    rows=[]
    for j,c in enumerate(centers):
        for n,A in zip(counts,areas):
            v=sites[np.sum((sites-c)**2,axis=1)<A/(4*np.pi)]
            d=tuple(abs(v[:,None]-v).transpose(2,0,1))
            mat=[tuple(Q[d] for Q in pair) for pair in kernels]
            s,U,V=modes(*mat[0])
            r=modes(*mat[1])[0]
            rows.append([N,j,n,len(v),0,len(v),2*s.sum(),2*r.sum(),2*r.sum()])
            for i,k in enumerate([int(np.sqrt(n/2)),int(np.ceil(n**.75/16))],1):
                W=(U[:,:k],V[:,:k])
                assert abs(probe(W,mat[0])-s[:k].sum())<1e-7
                rows.append([N,j,n,len(v),i,k,2*s[:k].sum(),2*r[:k].sum(),2*probe(W,mat[1])])
    return np.array(rows)

def chain(M):
    k=2/(2+M+np.sqrt(M*(M+4)))
    eps=np.pi*ellipk(1-k*k)/ellipk(k*k)
    s=0.
    for j in range(32):
        a=np.exp(-(2*j+1)*eps)
        s+=boson(a/(1-a))
    return s
def plane():
    for M in [.25,1.,4.]:
        L=1024
        w=np.sqrt(mid(L)+M)
        i=np.arange(96)
        d=np.abs(i[:,None]-i)
        X,P=[(np.fft.ifft(a)[d]*np.exp(1j*np.pi*d/L)).real for a in (.5/w,.5*w)]
        full=modes(X,P)[0].sum()/2
        print('chain M analytic numerical %.6g %.12f %.12f'%(M,chain(M),full))
        assert abs(chain(M)-full)<1e-6
    vals=[]
    for N in (128,256,512):
        d=mid(N)
        s=[2*chain(M+d[:,None]+d[None,:]).mean() for M in masses]
        vals.append(s[1]-s[0])
        print('plane N S0 S1 shift %d %.12f %.12f %.12f'%(N,*s,vals[-1]))
    print('plane convergence',abs(vals[-1]-vals[-2])<1e-5)
    return vals[-1]

def stats(a,target,control):
    out={}
    for ix in (0,3):
        print('window',ix)
        X=areas[ix:ix+3]
        w=(X-X.mean())/np.sum((X-X.mean())**2)
        for rule,col in [(0,7),(1,7),(1,8),(2,7),(2,8)]:
            def sample(N):
                u=a[(a[:,0]==N)&(a[:,4]==rule)].reshape(8,6,9)[:,ix:ix+3]
                return (u[:,:,col]-u[:,:,6])@w
            y=sample(128)
            out[rule,col]=y
            m=y.mean();e=y.std(ddof=1)*t.ppf(.975,7)/np.sqrt(8)
            print('rule adaptiveOrFixed mean half95 drift properPlane latticePlane negative',rule,col,'%.10f %.10f %.10f'%(m,e,abs(m-sample(64).mean())),abs(m-target)<=e,abs(m-control)<=e,m+e<0)
        for rule in [1,2]:
            y=out[rule,8]-out[0,7]
            print('fixed less full rule mean half95 %d %.10f %.10f'%(rule,y.mean(),y.std(ddof=1)*t.ppf(.975,7)/np.sqrt(8)))
if __name__=='__main__':
    M=masses[1];target=-(1-np.exp(-M)+M*expn(1,M))/(24*np.pi)
    print('proper-time planar target',target)
    control=plane()
    np.savetxt('lat.dat',np.vstack([ball(64),ball(128)]),fmt='%.14g')
    stats(np.loadtxt('lat.dat'),target,control)
