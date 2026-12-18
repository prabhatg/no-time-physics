"""Independent finite graph enumeration and exact periodic strip transfer."""
from itertools import combinations,product
from collections import Counter, defaultdict
from fractions import Fraction as F
from flint import fmpz_mat
import z3

def checks():
    # Current conservation at each vertex, including orientation choices.
    def check(name,ans,*cond):
        solver=z3.Solver()
        solver.add(*cond)
        assert solver.check()==ans
        print(name,ans)
    j=z3.IntVector('current',4)
    c=z3.IntVector('color',4)
    local=[v>=-1 for v in j]+[v<=1 for v in j]+[z3.Or(v==0,v==1) for v in c]
    local+=[sum(c)==2,sum(j)==0,sum(z3.If(c[i]==0,j[i],0) for i in range(4))==0]
    check('different marks on paired edge',z3.unsat,*local,c[0]==c[1],j[0]!=-j[1])
    # Generate the actual periodic strip and solve for a winding coloring.
    for chain in (False,True):
        N=4
        centers=[(x,u) for x in range(N) for u in range(8) if (x+u.bit_count())%2==0]
        cuts=defaultdict(list)
        faces=defaultdict(list)
        for x,u in centers:
            d=1 if chain or x%2==0 else -1
            for a,v in enumerate([((x+d)%N,u),(x,u^1),(x,u^2),(x,u^4)]):
                k=z3.Int('j_%s_%s_%s'%(x,u,a))
                b=z3.Bool('red_%s_%s_%s'%(x,u,a))
                for t in ((x,u),v):faces[t].append((b,k))
                if a==0:cuts[(x if d==1 else x-1)%N].append(d*k)
        rules=[]
        for pairs in faces.values():
            assert len(pairs)==4
            rules+=[sum(z3.If(b,1,0) for b,k in pairs)==2,
                    sum(z3.If(b,k,0) for b,k in pairs)==0,sum(k for b,k in pairs)==0]
            rules+=[z3.And(-1<=k,k<=1) for b,k in pairs]
        # First cut internal to a cube. It can still have no net flux.
        check('winding strip' if chain else 'winding inward',z3.sat if chain else z3.unsat,
              *rules,sum(cuts[0])>0)

def direct():
    # Enumerate all assignments of two red edges at each even vertex of Q4.
    even=[x for x in range(16) if x.bit_count()%2==0]
    counts=Counter()
    nbr=[[] for _ in range(16)]
    def rec(k):
        if k<8:
            u=even[k]
            for a,b in combinations([u^j for j in (1,2,4,8) if len(nbr[u^j])<2],2):
                nbr[a].append(u);nbr[b].append(u)
                rec(k+1)
                nbr[a].pop();nbr[b].pop()
            return
        total=0
        for flag in (True,False):
            d=[[] for _ in range(16)]
            for u in even:
                for h in (1,2,4,8):
                    v=u^h
                    if (u in nbr[v])==flag:
                        d[u].append(v);d[v].append(u)
            seen=set()
            for u in range(16):
                if u in seen:continue
                total+=1
                prev=-1
                while u not in seen:
                    seen.add(u)
                    a,b=d[u]
                    prev,u=u,(a if a!=prev else b)
        counts[total]+=1
    rec(0)
    print('Q4 loop count histogram',sorted(counts.items()))
    return sum(3**k*n for k,n in counts.items())

def sector(cut):
    return (sum(c for c,j in cut),sum(j for c,j in cut if c==1),sum(j for c,j in cut if c==0))

def transfer():
    # incoming vertices odd, outgoing even, spatial identification by bit flip
    left=[u for u in range(8) if u.bit_count()%2]
    right=[u^1 for u in left]
    E=[(u,u^i) for u in left for i in (1,2,4)]
    spaces=defaultdict(dict)
    for cut in product(list(product([0,1],[-1,0,1])),repeat=4):
        b=spaces[sector(cut)]
        b[cut]=len(b)
    T={s:fmpz_mat(len(b),len(b)) for s,b in spaces.items()}
    count=0
    for colors in product([0,1],repeat=len(E)):
        red=[sum(c for e,c in zip(E,colors) if u in e) for u in range(8)]
        if set(red)-{1,2}:continue
        count+=1
        ext=[2-r for r in red]
        pairs=[];loops=0
        for col in (0,1):
            d=[[] for i in range(8)]
            for (u,v),c in zip(E,colors):
                if c==col:d[u].append(v);d[v].append(u)
            todo=set(range(8))
            while todo:
                stack=[todo.pop()]
                ends=[]
                while stack:
                    u=stack.pop()
                    if ext[u]==col:ends.append(u)
                    for v in d[u]:
                        if v in todo:todo.remove(v);stack.append(v)
                if not ends:loops+=1
                else:assert len(ends)==2;pairs.append(ends)
        assert len(pairs)==4
        for charges in product([-1,0,1],repeat=4):
            current=[None]*8
            for (a,b),j in zip(pairs,charges):
                current[a]=j
                current[b]=j if (a in left)!=(b in left) else -j
            l,r=[tuple((ext[i],current[i]) for i in end) for end in [left,right]]
            sec=sector(l);assert sector(r)==sec
            ix=spaces[sec]
            T[sec][ix[l],ix[r]]+=3**loops
    assert all(z.transpose()==z for z in T.values())
    print('slice colorings',count,'sectors',len(T),'states',sum(m.nrows() for m in T.values()),'max size',max(m.nrows() for m in T.values()))
    return T

def trace(M):
    return sum(int(M[i,i]) for i in range(M.nrows()))

def stats(T,n):
    bins=Counter()
    for (_,a,b),A in T.items():
        bins[a+b]+=trace(A**n)
    assert all(bins[k]==bins[-k] for k in bins)
    z=sum(bins.values())
    norm=F(sum((-1)**abs(k)*v for k,v in bins.items()),z)
    Y=F(4*sum(k*k*v for k,v in bins.items()),z)
    print('N, Z, twist curvature, ratio at pi/2',n,z,'%.11g'%float(Y),'%.11g'%float(norm))
    if n<=8:print('nonnegative Fourier bins',*(bins[k] for k in range(5)))
    return z

def spectrum(T):
    bins=Counter()
    for (k,a,b),A in T.items():
        pol=A.charpoly()
        lead,factors=pol.factor()
        assert lead==1
        rec=pol**0
        for f,m in factors:
            assert f.degree()==1 and f[1]==1
            rec*=f**m
            bins[abs(int(f[0])),a+b]+=m
        assert rec==pol
    assert sum(bins.values())==1296
    assert [(r,k,n) for (r,k),n in bins.items() if r>55]==[(76,0,1)]
    assert sum(n*4*k**2 for (r,k),n in bins.items() if r==55)==96
    assert max(r for r,k in bins if r<55)==52
    print('absolute eigenvalue, multiplicities by total current 0..4, sign symmetry')
    for r in sorted({r for r,k in bins},reverse=True):
        assert all(bins[r,k]==bins[r,-k] for k in range(1,5))
        print(r,*(bins[r,k] for k in range(5)))
    return bins

if __name__=='__main__':
    z=direct()
    T=transfer()
    assert stats(T,2)==z
    for n in (4,6,8,16,32,64):stats(T,n)
    S=spectrum(T)
    assert sum(r*r*m for (r,q),m in S.items())==z==317466
    checks()
