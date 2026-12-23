"""Exact finite configuration matrices and independent analytical bounds."""
from math import cos,sin,pi,comb,sqrt,exp
import numpy as np
from scipy.special import gammaln
def parts(m,M):
    if m==1:
        yield (M,)
        return
    for q in range(M+1):
        for p in parts(m-1,M-q):yield (q,)+p
def build(m,M,k):
    states=list(parts(m,M))
    index={x:i for i,x in enumerate(states)}
    A=np.zeros((len(index),len(index)))
    for u,q in enumerate(states):
        for i in range(m):
            if q[i]<k:continue
            for j in range(m):
                if i==j:continue
                z=list(q);z[i]-=k;z[j]+=k
                A[u,index[tuple(z)]]=1
    assert (A==A.T).all()
    return A,np.array(states)
for m in [2,3,4,5]:
    for M in [0,1,2,3,4,5,6,8]:
        A,S=build(m,M,1)
        eig,v=np.linalg.eigh(A)
        amp=abs(v[:,-1])
        opt=eig[-1]/(m*(m-1))
        assert opt<=min(1,M/m)+1.e-10
        if m==2: assert abs(opt-cos(pi/(M+2)))<1.e-10
        if m==3:
            a=np.sin(pi*(S+1)/(M+3)).prod(axis=1)
            assert np.max(abs(amp-a/np.linalg.norm(a)))<1.e-10
            assert abs(opt-(1+2*cos(2*pi/(M+3)))/3)<1.e-10
        # Direct overlaps using unordered entries in the controller.
        p={tuple(x):a for x,a in zip(S,amp)}
        for i in range(m):
            for j in range(m):
                if i==j:continue
                disp=np.eye(m,dtype=int)[i]-np.eye(m,dtype=int)[j]
                assert abs(sum(a*p.get(tuple(x+disp),0) for x,a in zip(S,amp))-opt)<1.e-10
        if M in [2,3,6,8]:print('m',m,'active',M,'states',len(S),'maximin %.10f'%opt)
for k in [2,3,4]:
    for M in range(13):
        A,S=build(3,M,k)
        assert abs(np.linalg.eigvalsh(A)[-1]/6-(1+2*cos(2*pi/(M//k+3)))/3)<1e-10
print('three modes 39 higher-charge spectra verified')
for n in [4,16,64,256,1024]:
    k=int(sqrt(n))
    x=np.arange(n+1)
    amp=np.exp(.5*(gammaln(n+1)-gammaln(1+x)-gammaln(n+1-x)-n*np.log(2)))
    v=amp[:-k]@amp[k:]
    assert v**2*(n+k*k)<=n+1.e-10
    print('copies',n,'shift',k,'V %.10f error %.10f'%(v,abs(v-exp(-.5))))
assert abs(v-exp(-.5))<.002
# Compare a controller with the same mean and variance but a parity hole.
# {0,2} equal mixture in probabilities. 1-copy mean 1, variance 1.
# {0,1,3} weights 1/3,1/2,1/6 has same mean and variance.
for p in [np.array([.5,0,.5]),np.array([1/3,1/2,0,1/6])]:
    assert np.isclose(p@np.arange(len(p)),1) and np.isclose(p@(np.arange(len(p))-1)**2,1)
    a=np.array([1.])
    for j in range(49):a=np.convolve(a,p)
    print('odd shift 7 after 49 copies %.10f'%np.sum(np.sqrt(a[7:]*a[:-7])))
# Check dimensional price with independent finite distributions, with full support.
rng=np.random.default_rng(435)
for m in range(5,10):
    M=4
    S=np.array(list(parts(m,M)),float)
    for _ in range(16):
        p=rng.dirichlet(np.ones(len(S)))
        C=np.cov(S.T,aweights=p,ddof=0)
        D=np.linalg.pinv(C,hermitian=True)
        vals=np.linalg.eigvalsh(D)
        residual=sum(vals[:-3])/m
        assert np.linalg.matrix_rank(C)==m-1
        assert residual+1e-10>=(m-4)**2/(M*M*(m-1))
        mu=S.T@p
        for i in range(m):
            for j in range(i):
                assert D[i,i]+D[j,j]-2*D[i,j]+1e-10>=(1/mu[i]+1/mu[j])/M
print('80 geometry checks passed')
