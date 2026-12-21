"""LAW-0398. Finite exact-parent cone and calibrated local current.
Run in Python 3.12 with NumPy 2, SciPy, SymPy and python-flint.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from math import comb
import numpy as np
from scipy.sparse import csr_matrix
from scipy.linalg import eigh,eigvalsh,svdvals
from scipy.stats import binom
from flint import fmpz_mat
from sympy import cyclotomic_poly,divisors,symbols,div,Matrix

def model(N):
    words=np.arange(1<<N)
    b=words[np.bitwise_count(words)==N//2]
    n=len(b)
    lut=np.full(1<<N,-1)
    lut[b]=np.arange(n)
    def proj(i,k):
        # Integer multiples (3 or 12) of the projector onto maximal local spin.
        factor=3 if k==3 else 12
        bits=1<<((i+np.arange(k))%N)
        inside=b&bits.sum()
        pop=np.bitwise_count(inside)
        r=[];s=[];w=[]
        for pat in range(1<<k):
            u=bits@((pat>>np.arange(k))&1)
            idx=np.where(pop==pat.bit_count())[0]
            dest=lut[(b[idx]^inside[idx])|u]
            r.extend(idx)
            s.extend(dest)
            deg=comb(k,pat.bit_count())
            assert factor%deg==0
            w.extend([factor//deg]*len(idx))
        return csr_matrix((np.array(w,dtype=np.int64),(r,s)),shape=(n,n))
    p=[proj(i,3) for i in range(N)]
    q=[proj(i,4) for i in range(N)]
    f=[p[i]@p[(i+1)%N]+p[(i+1)%N]@p[i] for i in range(N)]
    loc=[p,f,q]
    H=[sum(a) for a in loc]
    def singlet(shift):
        v=np.ones(n,dtype=np.int64)
        for i in range(shift,N,2):
            v*=((b>>i)&1)-((b>>((i+1)%N))&1)
        return v
    return b,H,loc,[singlet(0),singlet(1)]

def blocks(b,N):
    z=symbols('z')
    G=np.searchsorted(b,((b*2)%(2**N))+(b>>(N-1)))
    seen=set();orb=[]
    for p in range(len(b)):
        if p in seen:continue
        cur=[p]
        while G[cur[-1]]!=p:cur.append(G[cur[-1]])
        seen.update(cur);orb.append(cur)
    for d in divisors(N):
        r=[];t=[];c=[];col=0;cache={}
        for cycle in orb:
            m=len(cycle)
            if m%d:continue
            if m not in cache:
                quotient,rem=div(z**m-1,cyclotomic_poly(d,z),z)
                assert rem==0
                cache[m]=list(map(int,quotient.as_poly(z).all_coeffs()))[::-1]
            v=cache[m]
            for j in range(m-len(v)+1):
                r.extend(cycle[j:j+len(v)]); t.extend([col]*len(v));c.extend(v);col+=1
        yield d,csr_matrix((np.array(c,dtype=np.int64),(r,t)),shape=(len(b),col))

def cert(b,N,H):
    p,f,q=H
    rank=[0,0]
    print('order dim null(3P) null(3P+9F) and d4 joint-kernel check')
    size=0
    for d,U in blocks(b,N):
        mats=[p,p+f]
        if d==4:mats.append(p+f+q)
        size+=U.shape[1]
        line=[]
        for i,A in enumerate(mats):
            X=U.T@A@U
            assert (X-X.T).nnz==0
            c=fmpz_mat((-X).toarray().tolist()).charpoly()
            assert min(list(c))>=0
            m=next(j for j,x in enumerate(c) if x)
            if i<2:rank[i]+=len(c)-1-m
            else:assert m==2
            line.append(m)
        print(d,U.shape[1],*line)
    assert size==len(b) and rank==[922,920]

def flux(b,loc):
    # Spin current across cut 0|1 toward 1, divided by i. Integer-scaled terms.
    s=[]
    for a,length in zip(loc,(3,4,4)):
        J=csr_matrix(a[0].shape,dtype=np.int64)
        for i in range(2-length,1):
            right=-sum(((b>>j)&1) for j in range(1,i+length))
            B=a[i].tocoo()
            J+=csr_matrix((B.data*(right[B.col]-right[B.row]),(B.row,B.col)),shape=J.shape)
        s.append(J)
    return s

def cone(W,f,q):
    B=W.T@(f@W); C=W.T@(q@W)
    z,V=eigh(C)
    n0=sum(z<1e-9)
    X=V[:,:n0]
    Y=V[:,n0:]/np.sqrt(z[n0:])
    a=Y.T@B@Y; b=X.T@B@X; c=Y.T@B@X
    v=eigvalsh(b)
    print('Q nulls off dimer, first positive, gamma lower and upper',n0,
          *(f'{y:.8f}' for y in [z[n0],-1/v[-1],-1/v[0]]))
    print('gamma and exact-section eta boundary (numeric eigensolve)')
    for g in [-2.5,-2.,-1.5,-.5,0.,1.,1.5,2.,2.5,2.7,2.85]:
        floor=-eigvalsh(Y.T@Y+g*a-(g*g)*c@np.linalg.solve(np.eye(n0)+g*b,c.T),subset_by_index=(0,0))[0]
        if abs(g)<=1.5:assert abs(floor+1+2*g)<1e-9
        print('%5.2f %.7f'%(g,0. if abs(floor)<1e-10 else floor))

def current_test(N,b,H,loc,D,e,U):
    scale=(3,9,12)
    d,other=D
    v=(1-2*(b&1))*d
    J=flux(b,loc)
    R=np.column_stack([A@d for A in J])
    # Adjacent cut lies between singlets. Flux equals minus the site's divergence.
    assert all(np.array_equal(-2*R[:,i],H[i]@v) for i in range(3))
    assert all(not (A@other).any() for A in J)
    R2=R.T@R
    gram=Matrix(R2.tolist())
    det=gram.det()
    assert det>0
    print('integer flux Gram determinant',det)
    print('flux Gram',[(gram[i,j]/(scale[i]*scale[j]*(d@d))) for i in range(3) for j in range(i,3)])
    print('spin divergence on dimer',*(f'{x:.8f}' for x in svdvals(R/np.asarray(scale)/np.linalg.norm(d))))
    exc=U[:,2]
    A=np.column_stack([(h@exc)/s for h,s in zip(H,scale)])
    sv=svdvals(A-np.outer(exc,exc@A))
    assert sv[1]>1e-9 and sv[2]<1e-9
    G=np.searchsorted(b,((b*2)%(2**N))+(b>>(N-1)))
    assert np.linalg.norm(exc[G]+exc)<1e-9
    # total spin^2 is sum of transpositions + (3N-N(N-1))/4 times identity.
    spin=sum(exc[np.searchsorted(b,b^((((b>>i)^(b>>j))&1)*((1<<i)|(1<<j))))]
             for i in range(N) for j in range(i+1,N)) + (3*N/4-N*(N-1)/4)*exc
    assert np.linalg.norm(spin-2*exc)<1e-9
    print('triplet energy %.9f k=pi, singular values %.8f %.8f %.8f'%(e[2],*sv))
    Z=(1-2*(b&1))*.5
    div=np.column_stack([(h@(Z*exc)-Z*(h@exc))/s for h,s in zip(H,scale)])
    print('spin divergence on triplet',*(f'{x:.8f}' for x in svdvals(div)))
    a=loc[0]
    JE=sum(a[i]@a[j]-a[j]@a[i] for i in range(-1,1) for j in range(1,i+3))
    assert not (JE@d).any()
    print('energy-current norm on triplet %.8f'%(np.linalg.norm(JE@exc)/9))
    print('phase-pulse responses',*[f'{-v@r/(s*(d@d)):.8f}' for r,s in zip(R.T,scale)])
    # A spin readout after a calibrated pi/2 local twist and fixed waiting period.
    weights=(U.T@v)**2/(d@d)
    prob=lambda scale:.5+.5*weights@np.sin(scale*.08*e)
    p0,p1=prob(1.),prob(1.1)
    n=80000
    k=int(binom.ppf(.95,n,p0))+1
    alpha=binom.sf(k-1,n,p0)
    power=binom.sf(k-1,n,p1)
    print('spin-up p0 %.8f p1 %.8f copies %d threshold %d size %.6f power %.6f'%(p0,p1,n,k,alpha,power))
    assert alpha<=.05 and power>=.9

def scan(N):
    b,H,loc,D=model(N)
    assert all(not (h@d).any() for h in H for d in D)
    p,f,q=[m/s for m,s in zip(H,(3,9,12))]
    e,U=eigh(p.toarray())
    assert abs(e[1])<1e-10 and e[2]>1.e-6
    W=U[:,2:]/np.sqrt(e[2:])
    low=eigvalsh(W.T@(f@W),subset_by_index=(0,0))[0]
    print('N',N,'gamma upper at eta zero %.8f'%(-1/low))
    if N==12:
        cone(W,f,q)
        current_test(N,b,H,loc,D,e,U)
        cert(b,N,H)

if __name__=='__main__':
    for N in [8,10,12]:scan(N)
