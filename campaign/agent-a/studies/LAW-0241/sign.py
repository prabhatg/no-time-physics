"""Finite phase token. Independent amplitude polynomials and Fourier moments."""
import math as m
import numpy as np
from scipy.linalg import toeplitz,eigh
from scipy.stats import binom
c=m.sqrt(3)/2
s=.5
k=2*c*s
q=s/(s+c)
def show(label,*v):print(label,*('%.10g'%x for x in v))
def state(L):
    return m.sqrt(2/(L+1))*np.sin(m.pi*np.arange(1,L+1)/(L+1))
def moments(r):
    return np.correlate(r,r,'full')[len(r)-1:]
def wordlaw(N,r):
    # exact integer coefficients of (1+x)^j(1-x)^(N-j), weighted by normalized letter amplitudes
    a=np.array([c**(N-j)*s**j for j in range(N+1)])
    v=[(-1)**d*m.comb(N,d) for d in range(N+1)]
    y=[]
    for j in range(N+1):
        arr=np.convolve(a*np.array(v,float),r)
        y.append((arr@arr)*m.comb(N,j)/2**N)
        out=[1]
        for i in range(1,N+1):out.append(out[-1]+v[i]+v[i-1])
        v=out
    return np.array(y)
def fourier(N,r):
    # exact trapezoid degree > N+len(r)-1 up to roundoff
    n=2*(N+len(r))+1
    mass=abs(np.fft.fft(r,n))**2/n
    p=(1+k*np.cos(np.arange(n)*2*m.pi/n))/2
    return binom.pmf(np.arange(N+1)[:,None],N,p)@mass
print('L N pOK noerror independent ratio_to_iidIdeal optimumRatio fidelity varianceRatio topFailLast minReserved')
for L in [4,16,64]:
    r=state(L)
    C=moments(r)
    V=C[1]
    p=(1+k*V)/2
    var=(s*c)**2*((1+C[2])/2-V*V)
    assert abs(V-m.cos(m.pi/(L+1)))<1e-14
    for N in [1,2,16,64,256]:
        a=wordlaw(N,r)
        b=fourier(N,r)
        assert np.max(abs(a-b))<1e-9 and abs(sum(a)-1)<1e-9
        assert abs(a@np.arange(N+1)-N*p)<1e-9
        v=a@(np.arange(N+1)-N*p)**2
        assert abs(v-N*p*(1-p)-N*(N-1)*var)<1e-7
        assert m.isclose(v,N*p*(1-p)+N*(N-1)*var,rel_tol=1e-7)
        w=binom.pmf(np.arange(N+1),N,q)
        t=np.pad(moments(w),(0,L))[:L]
        T=toeplitz(t)
        mx=eigh(T,eigvals_only=True)[-1]
        ratio=a[-1]/((1+k)/2)**N
        assert abs(ratio-r@T@r)<1e-9
        assert 1-2*N*q*(1-q)*(1-V)<=ratio+1e-10 and ratio<=mx+1e-10 and mx<1+1e-10
        f=binom.pmf(np.arange(L),N,s*s)@(C*C)
        # one flag for first attempted overflow of a ladder with no guard
        overflow=r**2@binom.sf(L-1-np.arange(L),N,s*s)
        # no overflow yet after N uses given G guards
        G=next(g for g in range(N+1) if r**2@binom.sf(L-1+g-np.arange(L),N,s*s)<.01)
        show('trial',L,N,p,a[-1],p**N,ratio,mx,f,v/(N*p*(1-p)),overflow,G)
        if N==256:
            show('full shape: expectation variance P[at least 90% correct]',N*p,v,sum(a[int(m.ceil(.9*N)):]))
            # after averaging independently supplied inputs, final n = n0+Binomial(N,s²)
            out=np.convolve(r**2,binom.pmf(np.arange(N+1),N,s*s))
            assert abs(out@np.arange(len(out))-(L-1)/2-N*s*s)<1e-9
            for carrier in [0,1]:
                # deterministic withdrawal for mean restoration
                d=carrier*N//4
                fidelity=binom.pmf(np.arange(N+1),N,s*s)@np.pad(C**2,(0,N+1))[abs(np.arange(N+1)-d)]
                show('withdrawal, guard below >=d, F',d,fidelity)
    # +/- coherent reference with same free energy distribution
    u=np.r_[r,0.,0.,r]/m.sqrt(2)
    z=np.r_[r,0.,0.,-r]/m.sqrt(2)
    assert np.array_equal(u**2,z**2)
    assert np.allclose(moments(u)[:3],moments(z)[:3])
    diff=wordlaw(3,u)[-1]-wordlaw(3,z)[-1]
    assert abs(diff-(s*c)**3*r[0]*r[-1]/4)<1e-13
    show('twin L P+++ plus minus difference',L,wordlaw(3,u)[-1],wordlaw(3,z)[-1],diff)
    # arbitrary covariant pure token retention: conservative inversion of trace bound
    from scipy.optimize import brentq
    ph=m.pi/(2*(L-1))
    g=m.cos((L-1)*ph/2)
    def upper(e):return e+m.sqrt(2*(2*m.sqrt(e*(1-g*g))+e)/g)
    floor=brentq(lambda e:upper(e)-k*V*m.sin(ph/2),0,1,xtol=1e-22)
    show('L visibility pure infidelity floor',L,V,floor)
    # finite-endpoint lower bound w ||leak||² <= infidelity
    wend=r[0]**2
    sharp=(k*V/(m.sqrt((1-wend)/wend+k*V)+m.sqrt((1-wend)/wend)))**2
    show('L endpoint floor sqrt scaling',L,sharp)
    # Independent review's sharpened weak instrument.
    for t in (.1,.01,.001,.0001):
        f=t*s*s*np.r_[0.,r[:-1]]/r
        a=t*c*c*np.r_[r[1:],0.]/r
        # vectors by final token level. Labels retain the charge in the environment
        A0=np.sqrt(1-f*f)*r
        B1=np.r_[f[1:]*r[1:],0.]
        C1=np.sqrt(1-a*a)*r
        D0=np.r_[0.,a[:-1]*r[:-1]]
        def leak(x):
            return np.sum((x-(x@r)*r)**2)
        eps=c*c*(leak(A0)+leak(B1))+s*s*(leak(C1)+leak(D0))
        bias=k*(A0@D0+B1@C1)
        limit=2*m.sqrt((1-wend)*eps/wend)
        assert bias<=limit+eps+1.e-12
        show('weak L t eps bias ratio',L,t,eps,bias,bias/limit)
    assert abs(bias/limit-1)<1.e-4
