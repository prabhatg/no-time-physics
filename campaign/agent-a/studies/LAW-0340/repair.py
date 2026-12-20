"""Running-amplitude test against archived and fresh causal permutations."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
from math import factorial
import numpy as np
import scipy.linalg as la
import mpmath as mp
mp.mp.dps=80
# Previous LAW-0339 scaling.log, massive complex means
old={.25:[.994108744-.00448977018j,.992960175-.00532273667j,.992358701-.00575831899j],
     1.:[.939191004-.0405510584j,.925341781-.0479491525j,.914834472-.0534955268j],
     4.:[.612446482-.182077021j,.548923716-.189900179j,.480198167-.195690272j]}
def direct(C):
    s=C+C.T
    R=np.eye(len(C))+.5*(C.T@C-s)
    vals=la.eigvalsh(s/4,R)
    return -np.log(la.cholesky(R).diagonal()).sum()-.5*np.log(1+1j*vals).sum()
def draw(p,A,f):
    n=len(p);e=A/n
    table=np.zeros((n+1,n+1),dtype=np.int32)
    table[1+np.arange(n),p+1]=1
    table.cumsum(axis=0,out=table);table.cumsum(axis=1,out=table)
    i,j=np.nonzero(np.tril(p[:,None]>p[None,:],-1))
    k=table[i,p[i]]-table[j+1,p[i]]-table[i,p[j]+1]+table[j+1,p[j]+1]
    C=np.zeros((n,n));b=e/(1-e)
    C[i,j]=2*f*e*(1-e)**k*(1-2*k*b+k*(k-1)*b*b/2)
    return np.exp(direct(C))
def leg(A,f,m=26,N=52):
    # Adapt LAW-0339 refine.py. Only the leading amplitude changes.
    a=mp.mpc('-.5','.25')
    c=[0]+[mp.mpf(f)*A*(-mp.mpf(A))**(j-1)*factorial(j+1) for j in range(1,N+1)]
    v=[0]
    for j in range(1,N+1):
        v.append(c[j]-a*sum(c[k]*v[j-k] for k in range(1,j)))
    w=np.array([complex(v[j]/factorial(j-1)**2) for j in range(1,N+1)])
    ids=np.arange(1,N+1)
    h=ids[:,None]+ids
    trace=np.sum(w[:,None]*w/(h*(h-1))**2)
    q=np.arange(1,m+N)
    D=np.diag(.5/np.sqrt(4*q*q-1),-1)
    J=D-D.T;J[0,0]=.5
    U=np.eye(m+N,m)
    C=np.zeros((m*m,m*m))
    V=np.zeros_like(C,dtype=complex)
    for j in range(1,N+1):
        U=J@U
        H=np.kron(U[:m],U[:m])
        C+=float(c[j])*H
        V+=complex(v[j])*H
    a=complex(a)
    g=.5-a*a
    T=V.T@V
    s,t=np.linalg.slogdet(np.eye(len(T))+g*T)
    z=(s*np.exp(t+g*(trace-np.trace(T))))**(-.5)
    # Choose the sign by the regularized causal matrix comparison.
    check=np.exp(direct(C)+a*np.trace(C))
    if abs(z-check)>abs(z+check):z=-z
    assert abs(z-check)<.05
    return z
def pr(*vals):
    print(*['%.10g'%x if not isinstance(x,(int,str,bool)) else x for x in vals])
past=np.random.default_rng(33918)
new=np.random.default_rng(340721)
for A in (.25,1.,4.):
    ref=leg(A,1)
    pr('A infiniteRe infiniteIm dark',A,ref.real,ref.imag,(1-ref.real)/2)
    for i,n in enumerate((32,128,512,1024)):
        factor=1/(1+(A/n)**(1/3))
        z=leg(A,factor)
        d=abs(z-leg(A,factor,m=22))
        assert d<.0001
        alt=leg(A*factor,1)
        if n==512:
            assert abs(z-leg(A,factor,N=38))<1e-8
            print('degree38 vs 52 < 1e-8')
        rng=past if i<3 else new
        obs=np.array([draw(rng.permutation(n),A,factor) for _ in range(20 if i<3 else 12)])
        for j,u in enumerate(obs):
            pr('trial',A,n,j,u.real,u.imag)
        X=obs.mean()
        if i<3:assert abs(X-old[A][i])<2e-8
        dr=obs.real.std(ddof=1)/np.sqrt(len(obs));di=obs.imag.std(ddof=1)/np.sqrt(len(obs))
        pr('A n lambda theoryRe theoryIm orderRe orderIm',A,n,factor,z.real,z.imag,X.real,X.imag)
        pr('darkTheory orderDark SE absGap areaRivalGap limitingGap basisGap',
           (1-z.real)/2,(1-X.real)/2,dr/2,abs(z-X),abs(alt-X),abs(ref-X),d)
        pr('realSE imagSE realResidualSE imagResidualSE',dr,di,(X-z).real/dr,(X-z).imag/di)
        if i>=2:print('gap < .01',bool(abs(z-X)<.01),'80% reduction',bool(abs(z-X)<.2*abs(ref-X)))
    past.random((2,128))
print('nine archived means reproduced to 2e-8')
