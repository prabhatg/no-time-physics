"""Real Clifford matrices and exact eigenvalue counts. Numpy only proposes rational cuts."""
from collections import Counter
from flint import fmpz_mat, fmpz_poly
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from math import comb
W=[1234,5678,1256,3478,-2367,-1458,1357,3456,1278,-2358,-1467,2468,-1368,-2457]
def matrix(n,terms):
    # Ordered Majoranas 0=real JW X, 1=JW Y, etc. Each term carries an extra i for bilinears.
    H=np.zeros((1<<n,1<<n),dtype=np.int64)
    for w,indices in terms:
        for col in range(1<<n):
            a=col
            v=w*(1j if len(indices)==2 else 1)
            for i in reversed(indices):
                x=1<<(i//2)
                if (a&(x-1)).bit_count()%2:v=-v
                if i%2:v*=(-1j if a&x else 1j)
                a^=x
            assert v.imag==0
            H[a,col]+=int(v.real)
    assert np.array_equal(H,H.T)
    return H
def quartic(m,index):
    return [(1 if k>0 else -1,[index(int(s)-1) for s in str(abs(k))]) for k in (W if m==8 else W[:1])]
def isolated(m):
    H=matrix(m//2,quartic(m,lambda i:i))
    coeff=fmpz_mat(H.tolist()).charpoly()
    print('end',m,'characteristic polynomial',coeff)
    E={-14:1,0:8,2:7} if m==8 else {-1:2,1:2}
    truth=fmpz_poly([1])
    for e,d in E.items():truth*=fmpz_poly([-e,1])**d
    assert coeff==truth
    if m==8:
        g=np.array([1]+14*[0]+[-1])
        assert np.all(H@g==-14*g)
    for length in [2,3]:
        # Independent dimers with energies +1,-1 and two end Hamiltonians.
        cnt=Counter()
        count=m*(length-1)
        for e,d in E.items():
            for f,b in E.items():
                for j in range(count+1):
                    cnt[e+f+2*j-count]+=b*d*comb(count,j)
        assert sum(cnt.values())==2**(m*length)
        print('open exact m L total states ground energy multiplicity next energy',m,length,sum(cnt.values()),min(cnt),cnt[min(cnt)],sorted(cnt)[1])
def blocks(H):
    seen=set()
    for k in range(len(H)):
        if k in seen:continue
        subset={k}
        q=[k]
        while q:
            for j in np.nonzero(H[q.pop()])[0]:
                if j not in subset:q.append(j);subset.add(j)
        seen|=subset
        idx=sorted(subset)
        yield H[np.ix_(idx,idx)]
def certificate(H,scale):
    spectra=Counter()
    for B in blocks(H):
        poly=fmpz_mat(B.tolist()).charpoly()
        spectra[tuple(map(int,poly))]+=1
    def below(a):
        value=0
        for data,k in spectra.items():
            # Count positive roots of P(a-x). Exact by real-rootedness.
            p=list(fmpz_poly(list(data))(fmpz_poly([int(a),-1])))
            assert p[0]
            signs=[v>0 for v in p if v]
            value+=k*sum(x!=y for x,y in zip(signs,signs[1:]))
        return value
    e=np.linalg.eigvalsh(H.astype(float))
    intervals=[]
    for i in range(2):
        a=round(e[i])
        assert below(a-1)==i and below(a+2)>=i+1
        intervals.append(a)
    a,b=intervals
    return (b-a-3,b-a+3,scale)
for m in (4,8):isolated(m)
# 8 chains, a two-site FK interpolation (Eq. 14), 16 Majoranas.
A=matrix(8,quartic(8,lambda j:2*j)+quartic(8,lambda j:2*j+1))
T=matrix(8,[(1,[2*j,2*j+1]) for j in range(8)])
N=64
cert=[]
for i in range(N+1):
    H=((N-i)*A+i*T)*1000
    cert.append(certificate(H,1000*N))
a,b,s=min(cert)
print('grid points min gap numerator interval, denominator, sample',len(cert),a,b,s,cert.index((a,b,s)))
print('uniform gap lower bound numerator, denominator',a-36000,s)
assert a>36000
# Four chains, two cells, end interactions retained, onsite strength 1/2.
terms=quartic(4,lambda j:2*j)+quartic(4,lambda j:2*(4+j)+1)+[(1,[2*j+1,2*(4+j)]) for j in range(4)]
H=2*matrix(8,terms)+matrix(8,[(1,[2*j,2*j+1]) for j in range(8)])
print('m=4 L=2 interacting gap numerator interval, denominator',*certificate(H*10**9,2*10**9))
for L in (2,3,4,8,16):
    B=np.eye(L,dtype=np.int64)-2*np.eye(L,k=-1,dtype=np.int64)
    P=fmpz_mat((B.T@B).tolist()).charpoly()
    # Rational bisection on [0,1]. At most one eigenvalue below 1 by interlacing.
    assert P(0)*P(1)<0
    lo,hi=0,10**12
    def sign(k):
        d=10**24
        return sum(x*k**(2*j)*d**(L-j) for j,x in enumerate(P))
    while hi-lo>1:
        k=(hi+lo)//2
        if sign(k)*P(0)>0:lo=k
        else:hi=k
    print('m=4 free L, gap in units of 1e-12',L,lo,hi)
