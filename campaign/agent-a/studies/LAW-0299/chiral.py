from itertools import combinations,product
from collections import defaultdict,Counter
import numpy as np
from scipy.linalg import eigvalsh
q=(3,4,5,0);p=(4,-3,0,-5);s=(1,1,-1,-1)
ells=((1,-2,1,2),(2,1,-2,1))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
assert dot(q,tuple(a*b for a,b in zip(q,s)))==0
for x in ells:
    assert dot(q,x)==dot(p,x)==0
    assert sum(map(abs,x))==6
    for y in ells:assert dot(x,tuple(a*b for a,b in zip(y,s)))==0
def basis(L):
    occ=[(i.bit_count(),sum((2*j+1-L) for j in range(L) if i>>j&1)) for i in range(1<<L)]
    blocks=defaultdict(list)
    for row in product(range(1<<L),repeat=4):
        n,k=zip(*(occ[i] for i in row))
        state=sum(r<<(L*j) for j,r in enumerate(row))
        blocks[dot(n,q)-6*L,dot(n,p)+2*L,sum(k),sum(n)%2].append((state,dot(k,s),dot((2*n[0]-L,2*n[1]-L),(2*n[2]-2*n[3],2*L-2*n[2]-2*n[3]))))
    return blocks
def terms(L):
    def add(word,coeff,order):
        if sum((2*(i%L)+1-L)*sig for i,sig in word):return
        src=dst=sgn=0
        for i,sig in word[::-1]:
            sgn ^= (1<<i)-1
            if sig>0:dst|=1<<i
            else:src|=1<<i
        inv=sum(((1<<i)-1 & sum(1<<j for j,_ in word[k+1:])).bit_count() for k,(i,_) in enumerate(word))
        yield src,dst,sgn,coeff*(-1)**inv,order
    for a,b,fac in [(0,2,1),(0,3,-1),(1,2,-1),(1,3,-1)]:
        for i,j,k,h in product(range(L),repeat=4):
            if i<=j or k==h:continue
            yield from add([(a*L+i,1),(a*L+j,-1),(b*L+k,1),(b*L+h,-1)],fac,4)
    for ell in ells:
        for sets in product(*(combinations(range(L),abs(l)) for l in ell)):
            coeff=1;word=[]
            for a,(l,A) in enumerate(zip(ell,sets)):
                if len(A)==2: coeff*=A[1]-A[0]
                for j in A:word.append((a*L+j,1 if l>0 else -1))
            yield from add(word,coeff,6)
def matrices(L):
    ts=list(terms(L))
    for key,block in basis(L).items():
        n=len(block);indices={v[0]:i for i,v in enumerate(block)}
        D=np.zeros((3,n,n),np.int64)
        for i,(state,e,density) in enumerate(block):
            D[0,i,i]=e
            D[1,i,i]=density
            for src,dst,sgn,coeff,ordr in ts:
                if state&(src|dst)!=src:continue
                j=indices[state^src^dst]
                k=1 if ordr==4 else 2
                D[k,i,j]=D[k,j,i]=coeff*(-1)**((sgn&state).bit_count())*(4 if ordr==4 else 1)
        yield key,D
from flint import fmpz_mat
from math import ceil
def scan(L,R,ms,g):
    # Physical period R. Half-density subtraction, density u=1/2, sextic g.
    # Energies in units with k=(2j+1-L)/R.
    den=4*R**4
    spectra=[];data=[]
    for key,(d,v,w) in ms:
        A=(4*d+v)*R**3+16*g*w
        vals,Q=np.linalg.eigh(A) if len(A)>1 else (A[0],np.eye(1))
        data.append((key,A,Q))
        spectra.extend((e/den,key) for e in vals[:24])
    spectra.sort()
    # Floats choose endpoints. Inertia at all endpoints is exact.
    e=spectra[0][0]
    keys=[k for x,k in spectra if abs(x-e)<1e-7]
    m=len(keys)
    f=spectra[m][0]
    level=10**8
    i=round(e*level)
    j=round(f*level)
    cuts=[i-1,i+1,j-1,j+1]
    assert cuts[1]<cuts[2]
    counts=[0]*4;actual=[];poly=[];hist=Counter()
    for key,A,Q in data:
        hi=ceil(den*cuts[-1]/level)
        n=len(A)
        # scalar Gershgorin screening
        if min(2*np.diag(A)-abs(A).sum(axis=1))>hi:continue
        # Orthogonal rotations rounded to integers. Congruence by any
        # nonsingular matrix preserves inertia. Strict dominance proves
        # nonsingularity and evaluates the sign count by a diagonal homotopy.
        U=fmpz_mat(np.rint(10**14*Q).astype(np.int64).tolist())
        V=U.transpose();T=fmpz_mat(A.tolist())
        S=V*T*U;G=V*U
        def inertia(z):
            out=0
            for a,row in enumerate(z.tolist()):
                assert 2*abs(row[a])>sum(map(abs,row))
                out+=int(row[a]<0)
            return out
        last=inertia(S*level-G*(den*cuts[-1]))
        if last==0: continue
        counts[3]+=last
        for p0 in range(3):
            r=inertia(S*level-G*(den*cuts[p0]))
            counts[p0]+=r
            if p0==1 and r:
                assert r==1
                actual.append(key)
                if m>1:poly.append(T.charpoly())
            if p0==2 and last>r:hist[key]+=last-r
    assert counts[:3]==[0,m,m] and counts[3]>m
    assert sorted(actual)==sorted(keys)
    # A polynomial gcd plus root isolation checks any exact degeneracy.
    if m>1:
        assert len(poly)==m
        p=poly[0]
        for z in poly[1:]:p=p.gcd(z)
        def evaluate_at_cut(f,h):
            return sum(a*(den*h)**r*level**(f.degree()-r) for r,a in enumerate(f.coeffs()))
        assert evaluate_at_cut(p,cuts[0])*evaluate_at_cut(p,cuts[1])<0
    print('L R g',L,R,g,'E0*1e8 ±1',i,'mult',m,'sectors',sorted(keys),
          'gap_above*1e8 ±2',j-i,'next multiplicity in bin',sum(hist.values()))
if __name__=='__main__':
    for L in (2,3,4):
        ms=list(matrices(L))
        assert sum(len(d[0]) for k,d in ms)==2**(4*L)
        print('L,blocks,max',L,len(ms),max(len(d[0]) for k,d in ms))
        for g in ([0,1,12] if L<4 else [1,12]):
            scan(L,L,ms,g)
        if L==3:
            for R in (4,5,6):scan(L,R,ms,12)
