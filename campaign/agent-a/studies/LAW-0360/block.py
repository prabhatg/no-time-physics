"""Dimension-weighted return inversion and single-pass delayed echo."""
import numpy as np
from math import sqrt,log
rng=np.random.default_rng(36041)
def fmt(label,*x):
    print(label,*('%.9f'%v for v in x))
def unitary(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/np.abs(np.diag(r)))
def design(m):
    for k in range(m):
        for j in range(m):
            yield np.roll(np.eye(m),k,axis=0)*np.exp(2j*np.pi*j*np.arange(m)/m)
def density(n):
    Q=unitary(n)
    r=np.arange(1,n+1,dtype=float)**2
    return (Q*r)@Q.conj().T/r.sum()
def echo(T,rho,B=None,F=None):
    m=len(T)
    if B is None:B=T.T
    if F is None:F=rho.T
    R=T@rho@T.conj().T
    x=R.trace().real
    vals=[]
    for W in design(m):
        A=B@W
        vals.append(np.trace(F@A@R@A.conj().T).real)
    return x,np.mean(vals),vals[0]
def trial(d,n):
    s=np.cumsum([0]+d)
    parts=[slice(i,j) for i,j in zip(s,s[1:])]
    D=np.array(d)
    err=np.zeros(4)
    for j in range(n):
        U=unitary(s[-1]);S=U@U.T
        rho=[density(k) for k in d]
        if not j:
            f=unitary(d[0])[:,0]; rho[0]=np.outer(f,f.conj())
        av=[sum(W@r@W.conj().T for W in design(k))/k**2 for r,k in zip(rho,d)]
        err[0]=max(err[0],*(np.max(abs(r-np.eye(k)/k)) for r,k in zip(av,d)))
        ret=[np.trace(S[a,a]@r@S[a,a].conj().T).real for a,r in zip(parts,av)]
        if len(d)==3:
            p,l,m=D*(1-np.array(ret))
            x=np.linalg.norm(S[parts[2],parts[0]])**2
            err[1]=max(err[1],abs((p+m-l)/2-x))
            if not j:
                P,L,M=1-np.array(ret)
                fmt('deficits; naive, weighted, direct uniform, original',P,L,M,
                    (P+M-L)/(2*P),(p+m-l)/(2*p),x/p,
                    np.linalg.norm(S[parts[2],parts[0]]@f)**2/
                    (1-np.linalg.norm(S[parts[0],parts[0]]@f)**2))
        for a in parts[1:3]:
            t=U[a,parts[0]]
            x,e,e0=echo(t,rho[0])
            err[2]=max(err[2],abs(e-x*x/len(t)))
            wrong=echo(t,rho[0],B=U[parts[0],a])[1]
            factor=np.trace(rho[0]@U[parts[0],a].conj()@U[parts[0],a].T).real
            err[3]=max(err[3],abs(wrong-x*factor/len(t)))
            if not j:
                mismatch=echo(t,rho[0],F=np.eye(d[0])/d[0])[1]
                fmt('x, reconstructed, no bias reversal, no twirl, wrong analyzer',
                    x,*[sqrt(max(0,y)*len(t)) for y in [e,wrong,e0,mismatch]])
    assert max(err)<1e-10
    print('dimensions',d,'trials',n,'twirl, applicable trace, echo, unreversed products pass 1e-10')
for d in [[2,3,4],[2,2,2],[2,3,4,2]]:trial(d,64)

for p in [[2,3,0,1],[3,2,1,0]]:
    U=np.eye(4)[p]
    assert np.all(U==U.T)
    # P has two modes, L=2 and M=3
    assert np.all(U[:2,:2]==0) and U[2,2]==U[3,3]==0
    fmt('closed uniform and first-mode B',np.sum(U[3,:2]**2)/2,U[3,0]**2)
for p in [[1,0,3,2],[2,3,0,1]]:
    U=np.eye(4)[p]
    assert not np.any(U.diagonal())
    x,e,_=echo(U[2:3,:1],np.eye(1))
    fmt('hidden block, mixed and delayed return',x,e)
# Correlated copies: P two modes routed to L and M respectively
T=np.array([[0.,1.]])
a=np.array([np.diag([1.,0.]),np.diag([0.,1.])])
for p in [.5,.9]:
    w=[p,1-p];rho=w[0]*a[0]+w[1]*a[1]
    independent=echo(T,rho)[1]
    same=sum(w[i]*echo(T,r)[1] for i,r in enumerate(a))
    fmt('mixed probability, independent echo, same-label echo',1-p,independent,same)
# A single symmetric W over two energies cannot undo a relative path phase
for phi in [0,np.pi/2]:
    f=np.array([1,np.exp(1j*phi)])/sqrt(2)
    fmt('two energies, true, common-reflector echo, full-twirl echo',
        np.vdot(f,f).real,abs(f@f)**2,echo(f[:,None],np.eye(1))[1])
for X in [[.2,.8],[sqrt(.34),sqrt(.34)]]:
    fmt('same incoherent echo, different average',np.mean(np.square(X)),np.mean(X))
def band(N,x=.434251859564,y=.355288683409,ranks=(3,4),amp=0.):
    eps=sqrt(log(80)/(2*N))
    I=[]
    for m,p in zip(ranks,[x,y]):
        q=.96*p*p/m
        lo=max(0.,sqrt(max(0.,(q-eps-.0005-.001)/.98))-amp)
        hi=sqrt(min(1.,(q+eps+.0005+.001)/.94))+amp
        I.append((min(1.,sqrt(m)*lo),min(1.,sqrt(m)*hi)))
    (a,b),(c,d)=I
    low=c/(b+c);high=d/(a+d)
    return low,high,high-low
for N in (10000,100000,1000000):
    fmt(str(N)+' ordinary',*band(N))
    fmt(str(N)+' amplitude .01',*band(N,amp=.01))
fmt('high rank',*band(10**6,ranks=(300,400)))
fmt('unmatched old charged pump',*band(10**6,x=.000081638,y=.000068077))
assert band(10**6)[2]<.10
