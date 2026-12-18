"""A reversible local scattering path on the charge-one input sector."""
from math import isqrt,sqrt,pi,cos
import numpy as np
from flint import arb as A,ctx
ctx.prec=160
def line(*a):print(*['%.11g'%x if isinstance(x,(float,np.floating)) else x for x in a])
def hop(M,n,q,L):
    # start together. divergence E_j-E_(j-1) = stationary +1 at 0 and moving -1
    E=[n]*L; B=(M-n*n)*L
    def check(t):
        assert B>=0 and B+sum(x*x for x in E)==M*L
        assert all(E[j]-E[j-1]==int(j==0)-int(j==t%L) for j in range(L))
    check(0);t=0
    while t<q*L:
        j=t%L; cost=2*E[j]+1
        if B<cost: break
        B-=cost; E[j]+=1;t+=1;check(t)
    success=t==q*L
    duration=t
    if not success:
        while t:
            t-=1;j=t%L
            B+=2*E[j]-1; E[j]-=1;check(t)
        duration*=2
    assert success==((n+q)**2<=M)
    assert E==[n+q*success]*L
    assert B==L*(M-E[0]**2)
    return E[0],int(not success),duration
def shift(K,q):
    N=2*K+1
    V=np.zeros((2*N,N))
    for i in range(N):V[i+q if i+q<N else N+i,i]=1
    return V
def profile(K):
    N=2*K+1
    return np.sin(pi*np.arange(1,N+1)/(N+1))/sqrt(K+1)
def coh(rho,q,tau):
    K=(len(rho)-1)//2
    n=np.arange(-K,K+1-q)
    return np.exp(1j*(2*n*q+q*q)*tau)@np.diag(rho,k=q)
def cert(K,q):
    length=2*K//q+1
    v=(A.pi()/(length+1)).cos() if length>1 else A(0)
    return v
def score(v,eta):
    return 2*eta**2*(1+v*v).sqrt()+2*(1-eta)**2
if __name__=='__main__':
    count=steps=blocked=0
    for M in range(101):
        K=isqrt(M);N=2*K+1
        for q in sorted({1,2,3,5,N}):
            V=shift(K,q);T=V[:N]
            assert np.array_equal(V.T@V,np.eye(N))
            for L in [3,4,7,16]:
                images=set()
                for n in range(-K,K+1):
                    s,b,t=hop(M,n,q,L)
                    assert V[s+K+b*N,n+K]==1
                    count+=1;steps+=t;blocked+=b
                    images.add((s,b))
                assert len(images)==N
            val=np.linalg.eigvalsh((T+T.T)/2)[-1]
            u=cert(K,q)
            assert abs(val-float(u))<1e-12
            v=profile(K)@T@profile(K)
            if q==1:assert abs(v-val)<1e-12
            line('shell',M,K,q,val,v,1-(T@profile(K))@(T@profile(K)))
    line('paths steps reflected',count,steps,blocked)
    for e,want in [('.85',9),('.90',1)]:
        eta=A(e)
        for K in range(11):
            u=cert(K,1);s=score(u,eta)
            assert (s>2) if K*K>=want else (s<2)
            if K<=4:line('onset',e,K*K,u.str(14),s.str(14))
        req=2*(1-eta).sqrt()/eta
        k=isqrt(want)-1
        threshold=k*k+(2*k+1)*(req-cert(k,1))/(cert(k+1,1)-cert(k,1))
        line('mean_threshold',e,threshold.str(14))
    for K in range(1,11):
        for j in range(13):
            x=K*K+j*(2*K+1)/12
            v=lambda k:cos(pi/(2*k+2))
            ceiling=v(K)+(v(K+1)-v(K))*(x-K*K)/(2*K+1)
            # all attainable two-shell mixtures up to K=20
            mx=max(v(a)+(v(b)-v(a))*(x-a*a)/(b*b-a*a) for a in range(0,K+1) for b in range(K+1,21))
            assert abs(mx-ceiling)<1e-12
    K=3;n=np.arange(-K,K+1);p=profile(K);rho=np.outer(p,p)
    for q in [1,2,3]:
        T=shift(K,q)[:len(n)]
        w=T@p
        heat=(w*w)@(n*n)-((p*p)*(n+q<=K))@(n*n)
        for t in [0,pi/8,pi/4,pi/2,pi]:
            z=coh(rho,q,t)
            line('pulse',q,t,z.real,z.imag,1-w@w,heat,heat/2)
    gap=cert(3,1)-(A.pi()/4).cos()
    line('gap tolerance',gap.str(12),(2*(A('1e-4')/gap).sqrt()).str(12))
    p2=np.sin(2*pi*np.arange(1,8)/8)/2
    f=1e-4/float(gap)
    rival=np.sqrt(1-f)*p+np.sqrt(f)*p2
    assert abs(coh(np.outer(rival,rival),1,0)-float(cert(3,1))+1e-4)<1e-12
    line('near optimal max q2 error',max(abs(coh(np.outer(rival,rival)-rho,2,t)) for t in np.linspace(0,pi,1001)))
