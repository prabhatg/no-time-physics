"""Spin 1/2 rings. Exact-sector Lanczos, independent Pauli algebra, shot guarantees."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
from collections import Counter
from math import ceil, log
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh

# Work in increasing order of bit words. Coefficients include their identity terms.
def make_ops(N):
    all_words=np.arange(1<<N,dtype=np.int32)
    basis=all_words[np.bitwise_count(all_words)==N//2]
    D=len(basis)
    index=np.empty(1<<N,dtype=np.int32)
    index[basis]=np.arange(D,dtype=np.int32)
    def swap(i,j):
        i%=N
        j%=N
        flip=((basis>>i)^(basis>>j))&1
        return index[basis^(flip*((1<<i)|(1<<j)))]
    def bilinear(r):
        # S_i.S_{i+r} = swap/2 - I/4
        grid=np.empty((D,N+1),dtype=np.int32)
        grid[:,0]=np.arange(D)
        for i in range(N):
            grid[:,i+1]=swap(i,i+r)
        values=np.full((D,N+1),.5)
        values[:,0]=-N/4
        M=csr_matrix((values.ravel(),grid.ravel(),np.arange(0,(D+1)*(N+1),N+1,dtype=np.int32)),shape=(D,D))
        M.sum_duplicates()
        M.eliminate_zeros()
        return M
    H=[bilinear(r) for r in (1,2,3)]
    def products(v):
        # Products of disjoint spin-dot terms.
        out=[]
        for p,q,r in ((1,2,3),(2,1,3),(3,1,2)):
            w=np.zeros_like(v)
            for i in range(N):
                u=.5*v[swap(i,i+p)]-.25*v
                w+=.5*u[swap(i+q,i+r)]-.25*u
            out.append(w)
        return out
    def action(v):
        return np.array([M@v for M in H]+products(v))
    dimer=np.ones(D)
    for i in range(0,N,2):
        dimer*=((basis>>i)&1)-((basis>>(i+1))&1)
    dimer/=np.linalg.norm(dimer)
    return H,action,dimer,basis

# Pauli basis P(x,z)=i^|x&z| X^x Z^z, omitting the common scale.
def paulis(N):
    def pair(j,a,b):
        mask=(1<<((j+a)%N))|(1<<((j+b)%N))
        return [(mask,0),(0,mask),(mask,mask)]
    ops=[Counter() for _ in range(6)]
    for j in range(N):
        for r in (1,2,3):
            ops[r-1].update(pair(j,0,r))
        for k,(p,q,r) in enumerate(((1,2,3),(2,1,3),(3,1,2))):
            for x,z in pair(j,0,p):
                for u,v in pair(j,q,r):
                    ops[3+k][x|u,z|v]+=1
    return ops

def combine(ops,coef):
    A=Counter()
    for op,c in zip(ops,coef):
        if c:
            for k,v in op.items(): A[k]+=v*c
    return A

def comm(A,B):
    # Exact coefficient of each string in [A,B]/(2i)
    S=Counter()
    for (x,z),a in A.items():
        for (u,v),b in B.items():
            phase=((x&z).bit_count()+(u&v).bit_count()+2*(z&u).bit_count()-((x^u)&(z^v)).bit_count())%4
            if phase%2: S[x^u,z^v]+=a*b*(2-phase)
    return {k:v for k,v in S.items() if v}

def charges(N):
    ops=paulis(N)
    # Integer operators: 4 Q4, 8 H_MG, 2*(9 F/4) times 4 up to the scalar.
    Q=combine(ops,[0,1,0,0,1,-1])
    M=combine(ops,[2,1,0,0,0,0])
    F=combine(ops,[12,8,2,1,1,0])
    bad=comm(ops[0],Q)
    broken=comm(ops[1],Q)
    mg=comm(M,F)
    print('N',N,'nonzero commutator Pauli coefficients [H1,Q4] [H2,Q4] [HMG,F]',len(bad),len(broken),len(mg))
    assert not bad and broken and mg
    Q2=combine(ops,[15,10,5,1,1,1])  # 48 Q_spin2 up to identity
    z=comm(M,Q2).get((1+8,4+8+16+32),0)
    assert z==1
    print("  spin-2 witness, units of i/192",z)

def covariance(v,A,N):
    # A is 6-by-D with rows O_i|v>. SVD avoids cancellation at exact nulls.
    centered=A-np.outer(A@v,v)
    U,s,_=np.linalg.svd(centered/np.sqrt(N),full_matrices=False)
    return U[:,::-1],s[::-1]**2,centered

def shots(N,gap):
    # Error norm < gap/2 with 95% coverage, all 21 entries simultaneously.
    norm2=3*((3/4)**2+(9/16)**2)
    return 63*ceil(32*N**2*norm2**2*log(42/.05)/gap**2)

def chiral_test(N,basis,v,j):
    """Exploratory. A=X0 Y1 Z3. Estimate only the two-coupling family."""
    index=np.full(1<<N,-1,dtype=np.int32)
    index[basis]=np.arange(len(basis))
    probe={(3,10):1}
    means=[]
    weights=[]
    for op in paulis(N)[:2]:
        d=comm(probe,op)
        # i[A,H_r] = -d/2
        mean=0.
        for (x,z),c in d.items():
            phase=(x&z).bit_count()%4
            assert phase%2==0
            row=index[basis^x]
            mask=row>=0
            sign=1-2*(np.bitwise_count(basis[mask]&z).astype(np.int32)%2)
            mean-=.5*c*(1-phase)*(v[mask]@(sign*v[row[mask]]))
        means.append(mean)
        weights.append(sum(map(abs,d.values()))/2)
    a,b=means
    assert b>0 and (not j or a<0)
    assert abs(a+j*b)<1e-10
    M=ceil(8*weights[0]**2*log(20)/a**2) if j else 0
    print('    chiral: abs means %.7f %.7f'%tuple(map(abs,means)),'norms',*weights,'binary shots',M)


def case(N):
    charges(N)
    H,action,dimer,basis=make_ops(N)
    D=len(dimer)
    seed=np.random.default_rng(1000+N).standard_normal(D)
    answers=[]
    probe=H[0]+.125*H[1]
    print('  J2 E0/site multiplicity first-nonzero ... largest eigenvalue, shots')
    for j in (0.,.05,.1,.2):
        model=H[0]+j*H[1]
        vals,vecs=eigsh(model,k=2,which='SA',tol=2e-13,ncv=24,v0=seed)
        E=vals[0]
        v=vecs[:,0]
        v/=np.linalg.norm(v)
        assert vals[1]-E>1e-6
        assert np.linalg.norm(model@v-E*v)<1e-10
        # All spin multiplets here have integer S and contain an Sz=0 vector.
        A=action(v)
        U,s,C=covariance(v,A,N)
        n0=int((s<1.e-10).sum())
        g=s[n0]
        print('  %.2f %.10f %d'%(j,E/N,n0),*(f'{x:.7e}' for x in s[n0:]),'%.4e'%shots(N,g))
        h=np.array([1,j,0,0,0,0])
        q=np.array([0,1,0,0,4,-4])
        hres=np.linalg.norm(h@C)/np.sqrt(N*(h@h))
        qres=np.linalg.norm(q@C)/np.sqrt(N*(q@q))
        assert hres<1e-10
        if j==0:
            assert qres<1e-10
            print('    normalized H and Q residuals both <1e-10')
        else:
            inferred=U[:,0]/U[0,0]
            print('    normalized H residual <1e-10 Q residual %.6e'%qres,'J2 recovered %.8f'%inferred[1],
                  'other four <1e-8',bool(max(abs(inferred[2:]))<1e-8))
        # Bairey-style local double commutators. A fixed probe, no knowledge of j.
        Y=(probe@A.T).T-action(probe@v)
        K=2*Y@C.T/N
        assert np.linalg.norm(K@h)<1e-10
        sv=np.linalg.svd(K,compute_uv=False)
        print("    double commutator nullity",sum(sv<1e-10),"positive",*(f"{x:.6e}" for x in sv if x>=1e-10))
        chiral_test(N,basis,v,j)
        answers.append(g)
    _,s,C=covariance(dimer,action(dimer),N)
    T=np.array([[-1,2,-1,0,-.5,.5],[0,0,-1,.25,.25,.75],[0,0,0,.5,-.5,0]])
    assert np.linalg.norm(C@C.T/N-T.T@np.diag([3/32,3/32,3/64])@T)<1e-12
    m=np.array([1,.5,0,0,0,0])
    f=np.array([6,4,1,2,2,0])
    assert max(np.linalg.norm(m@C),np.linalg.norm(f@C))<1e-10
    assert np.linalg.norm(np.array([15,10,5,4,4,4])@C)<1e-10
    print('  dimer nulls',sum(s<1e-10),'positive',*(f'{x:.7e}' for x in s if x>=1e-10))
    return answers

if __name__=='__main__':
    sizes=[14,16,18,20]
    gaps=np.array([case(n) for n in sizes])
    print('log-log gap slopes versus N at J2=0,.05,.10,.20')
    print(*(f'{s:.5f}' for s in np.polyfit(np.log(sizes),np.log(gaps),1)[0]))
    print('log-log gap slopes versus J2=.05 to .20 by size')
    print(*(f'{s:.5f}' for s in np.polyfit(np.log([.05,.1,.2]),np.log(gaps[:,1:]).T,1)[0]))
