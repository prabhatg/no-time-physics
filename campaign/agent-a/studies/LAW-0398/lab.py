"""Prospective measurement design. Ground state and all data distributions are synthetic."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
from math import pi,sin
import numpy as np
from scipy.linalg import eigh, eigvalsh
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
from scipy.special import entr, softmax, logsumexp
from scipy.stats import binom, norm
from scipy.special import roots_legendre

def vacuum(n):
    words=np.arange(1<<n,dtype=np.int32)
    s=words[np.bitwise_count(words)==n//2]
    row=np.zeros((len(s),n+1),dtype=np.int32)
    data=np.full(row.shape,.5)
    row[:,0]=np.arange(len(s))
    data[:,0]=.25*n
    ix=np.zeros(1<<n,dtype=np.int32)
    ix[s]=row[:,0]
    for i in range(n):
        j=(i+1)%n
        f=((s>>i)^(s>>j))&1
        row[:,1+i]=ix[s^(f*((1<<i)|(1<<j)))]
        data[:,1+i]=.5*f
        data[:,0]-=.5*f
    h=csr_matrix((data.ravel(),row.ravel(),np.arange(0,len(s)+1)*(n+1)),shape=(len(s),)*2)
    h.eliminate_zeros()
    v=np.random.default_rng(398).normal(size=len(s))
    e,u=eigsh(h,k=1,v0=v,which='SA',tol=2.e-13)
    assert np.linalg.norm(h@u-e[0]*u)<1.e-10
    y=np.zeros(1<<n)
    y[s]=u[:,0]
    return y

def bond(weights):
    s=np.arange(1<<(len(weights)+1))
    h=np.zeros((len(s),)*2)
    for j,w in enumerate(weights):
        f=((s>>j)^(s>>(j+1)))&1
        h[s,s]+=w*(.25-.5*f)
        h[s,s^(f*(3<<j))]+=w*.5*f
    return h

def flip(p,L,r):
    s=np.arange(1<<L)
    for j in range(L):
        p=(1-r)*p+r*p[s^(1<<j)]
    return p

def event(P,Q):
    # Design using two forecasts only. Group tied outcomes before choosing a cutoff.
    ratio=np.log(P)-np.log(Q)
    ix=np.argsort(-ratio)
    cut=np.flatnonzero(-np.diff(ratio[ix])>1.e-7)
    p=P[ix].cumsum()[cut]
    q=Q[ix].cumsum()[cut]
    pos=(q>1.e-6)&(p<1-1.e-6)&(p>q)
    p,q,cut=p[pos],q[pos],cut[pos]
    cost=((norm.isf(.05)*np.sqrt(q*(1-q))+norm.ppf(.90)*np.sqrt(p*(1-p)))/(p-q))**2
    i=cut[np.argmin(cost)]
    threshold=np.mean(ratio[ix[i:i+2]])
    return (ratio>threshold).astype(float),threshold

def range_and_bayes(E,V,eff,theta):
    v=eff@(V*V)
    def p(t):
        return softmax(-t[:,None]*E,axis=1)@v
    t=np.linspace(.99*theta,1.01*theta,101)
    y=p(t)
    # |d^2 p/dtheta^2| <= Var(E) <= (Emax-Emin)^2/4.
    pad=(t[1]-t[0])**2*np.ptp(E)**2/32
    z,w=roots_legendre(128)
    return y.min()-pad, y.max()+pad, p(theta*(1+.01*z)),w/2

def budget(q,p,exact,retention=1):
    # Least n and lowest threshold k for these fixed upper/lower probabilities.
    if min(p,exact)<=q:
        raise ValueError("invalid design")
    for start in range(1,500001,1000):
        n=np.arange(start,start+1000)
        k=binom.isf(.05,n,q)+1
        j=np.flatnonzero(binom.sf(k-1,n,min(p,exact))*retention>=.9)
        if j.size:
            i=j[0]
            a,b=int(n[i]),int(k[i])
            rates=tuple(binom.sf(b-1,a,x) for x in (q,p,exact))
            assert rates[0]<=.05 and min(rates[1:])*retention>=.90
            assert binom.sf(b-2,a,q)>.05
            print('  n k size power target',a,b,*('%.7f'%x for x in rates))
            return a,b
    raise RuntimeError("copy ceiling")

def test(L,psi):
    N=20
    a=pi/N
    j=np.arange(1,L)
    w=np.sin(a*j)*np.sin(a*(L-j))/(a*np.sin(a*L))
    w2=.75*w.copy()
    w2[2:]+=w[:-2]/8
    w2[:-2]+=w[2:]/8
    H=[bond(w),bond(w2)]
    theta={8:[3.98347,3.80322],10:[3.98199,3.67601]}[L]
    eig=[eigh(h) for h in H]
    P,Q=[V**2@softmax(-t*E) for t,(E,V) in zip(theta,eig)]
    e,cut=event(P,Q)
    # Hold out the true ground state until after freezing the POVM.
    mat=psi.reshape((-1,1<<L))
    rho=mat.T@mat
    R=np.diag(rho)
    S=entr(np.maximum(eigvalsh(rho),0.)).sum()
    D=[t*np.sum(h*rho)+logsumexp(-t*E)-S for t,h,(E,V) in zip(theta,H,eig)]
    print('L D_bond D_smoothed',L,*('%.8f'%x for x in D))
    assert abs(D[1]-{8:.01393,10:.01553}[L])<1.e-5
    print('log LR cutoff %.8f event strings %d'%(cut,e.sum()))
    for r in [0.,.01]:
        eff=flip(e,L,r)
        p,q,real=[eff@x for x in (P,Q,R)]
        print('flip %.2f p q target %.8f %.8f %.8f'%(r,p,q,real))
        print(' nominal fixed slopes')
        budget(q,p,real)
        A,B=[range_and_bayes(E,V,eff,t) for t,(E,V) in zip(theta,eig)]
        print(' robust p_min q_max %.8f %.8f'%(A[0],B[1]))
        n,k=budget(B[1],A[0],real)
        # Median count under the numerical target; independent uniform slope priors.
        count=int(binom.ppf(.5,n,real))
        lz=[logsumexp(binom.logpmf(count,n,rates)+np.log(weights))
            for _,_,rates,weights in (A,B)]
        print('  median target count lnZ_bond lnZ_smooth lnBF',count,*('%.6f'%x for x in [*lz,lz[0]-lz[1]]))
        if r==0:
            print('  size and target power if flip .01 ignored %.6f %.6f'%(binom.sf(k-1,n,flip(e,L,.01)@Q),binom.sf(k-1,n,flip(e,L,.01)@R)))
        print('  expected starts at .95 retention %.2f'%(n/.95))

    # Exploratory test with no upper bound on the rival positive slope.
    E,V=eig[1]
    diff=E-E.min()
    cap=40.
    step=.001
    v=e@(V*V)
    val=0
    for i in range(40):
        t=i+step*np.arange(1001)
        Z=np.exp(-t[:,None]*diff)
        val=max(val,max((Z@v)/Z.sum(axis=1)))
    upper=max(val+step**2*np.ptp(E)**2/32,v[0]+np.exp(-cap*diff[1:]).sum())
    lower=range_and_bayes(*eig[0],e,theta[0])[0]
    print(' exploratory perfect readout, any nonnegative rival slope bound %.7f'%upper)
    budget(upper,lower,e@R)
    # Calibration: 10^5 independently resolved known bits. Fail closed on no-go.
    m=100000
    lo=int(binom.isf(.05,m,.008))+1
    hi=int(binom.ppf(.05,m,.012))-1
    acc=binom.cdf(hi,m,.01)-binom.cdf(lo-1,m,.01)
    assert binom.sf(lo-1,m,.008)<=.05 and binom.cdf(hi,m,.012)<=.05
    print('calibration number strings, count range, pass at r=.01',m//L,lo,hi,'%.7f'%acc)
    # Tensor-product Bernoulli channel. As a function of r, any event probability
    # has Bernstein coefficients in [0,1], hence |second derivative|<=2L(L-1).
    grid=np.linspace(.008,.012,9)
    pad=2*L*(L-1)*(grid[1]-grid[0])**2/8
    pt=[]
    qt=[]
    rt=[]
    for r in grid:
        eff=flip(e,L,r)
        A,B=[range_and_bayes(E,V,eff,t) for t,(E,V) in zip(theta,eig)]
        pt.append(A[0])
        qt.append(B[1])
        rt.append(eff@R)
    lower=min(pt)-pad
    upper=max(qt)+pad
    held=min(rt)-pad
    print(' robust p_min q_max target_min %.8f %.8f %.8f'%(lower,upper,held))
    mtest,k=budget(upper,lower,held,acc)
    print(' starts(.95 retention) if calibrated %.2f'%((m//L+mtest)/.95))

def pulse():
    # Monitor single far endpoint (binary response); readout probability error <=.01.
    p=sin(pi/4)**2
    q=sin(pi/8)**2
    print('lapse nominal p q %.8f %.8f'%(p,q))
    budget(q,p,p)
    print('lapse 2% area, .01 additive probability')
    budget(sin(1.02*pi/8)**2+.01,sin(.98*pi/4)**2-.01,p)
if __name__=='__main__':
    psi=vacuum(20)
    for L in [8,10]:
        test(L,psi)
    pulse()
