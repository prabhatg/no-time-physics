from joint import *
from math import gcd
def inertia(A):
    """Fraction-free congruence. Pivot isotropic pairs by adding the two basis vectors."""
    assert (A==A.T).all()
    A=A.copy()
    pos=neg=0
    while len(A):
        order=np.flatnonzero(A.diagonal())
        if not len(order):
            if not A.any():break
            i,j=map(int,np.argwhere(A!=0)[0])
            A[i,:]+=A[j,:]
            A[:,i]+=A[:,j]
        else:i=order[0]
        A[[0,i]]=A[[i,0]]
        A[:,[0,i]]=A[:,[i,0]]
        d=A[0,0]
        assert type(d)==int
        pos+=d>0
        neg+=d<0
        A=abs(d)*A[1:,1:]-int(np.sign(d))*np.outer(A[1:,0],A[0,1:])
        if A.size:A//=gcd(*A.flat) or 1
    return pos,neg,len(A)
def emit(M):
    key=sorted(set(M.flat))
    d=len(M)
    print(f'def g{d} := gram #{key} #[',file=lean)
    print(',\n'.join('"'+''.join(chr(65+key.index(w)) for w in row)+'"' for row in M),file=lean)
    print(']',file=lean)
    print(f'theorem inertia{d} : eliminate g{d} {d} = {inertia(M)} := by native_decide',file=lean)
    print(f'#print axioms inertia{d}',file=lean)
def load(file):
    n,norm,*legend=map(int,file.readline().split())
    B=np.array([[legend[ord(a)-65] for a in file.readline().strip()] for _ in range(24*n)],object)
    E=list(geometry(n))
    def red(b):
        a=tuple(map(int,b%4))
        return min(a,tuple(map(int,(b+2)%4))) if n==4 else a
    lookup={(red(b),tuple(r)):i for i,(c,j,b,r) in enumerate(E)}
    print('n',n)
    for normal in ([x+y] if n==4 else [x+y,t]):
        R=I-(2*P(normal))//int(normal@normal)
        mirror=[lookup[red(R@b),tuple(R@r)] for c,j,b,r in E]
        support=[i for i,(c,j,b,r) in enumerate(E) if (int(normal@b)%4,int(normal@r)) in [(0,2),(2,-2),(1,1),(1,-1)]]
        M=B[np.ix_([mirror[i] for i in support],support)]
        assert not set(support).intersection(mirror[i] for i in support)
        emit(M)
        print("diagonals",sorted(set(F(d,norm) for d in M.diagonal())))
        print('reflection',normal,'edges',len(M),'signature',inertia(M))
        valid=np.outer(M.diagonal()==0,M.diagonal()==0)*M
        i,j=map(int,np.argwhere(valid==valid.max())[0])
        print('null pair',support[i],support[j],F(M[i,j],norm),'reflection',mirror[support[i]],mirror[support[j]])
    basis=[P(e) for e in I]+[S(a,b) for a,b in combinations(I,2)]
    @cache
    def cov(q):
        W=np.zeros((2,len(E),10),object)
        for i,(_,_,b,r) in enumerate(E):
            for site in [b,b+r]:
                j=int(np.dot(q,site))%4
                for a,h in enumerate(basis):W[j%2,i,a]+=(1-j//2*2)*int(r@h@r)
        return sum(w.T@B@w for w in W)
    def response(T,h,g):
        def coeff(h):return np.array([int((h*u).sum()//(u*u).sum()) for u in basis],object)
        return F(coeff(h)@T@coeff(g),64*norm*n)
    zero=cov((0,)*4)
    for q,h in tests:
        if n==4 and sum(q)%2:continue
        u,v=[response(A,h,h)/int((h*h).sum()) for A in [zero,cov(tuple(q))]]
        print('projection',u,v,'difference',round(float(v-u),8))
    for low,zone in product(product([0,1],repeat=4),[0,1]):
        q=(low[0]-2*zone,*low[1:])
        if n==4 and sum(q)%2:continue
        T=cov(q)
        st=inertia(T)
        if sum(q):
            H=[S(np.array(q),a) for a in I]
            longitudinal=inertia(np.array([[response(T,h,g).numerator*(64*norm*n//response(T,h,g).denominator) for g in H] for h in H],object))
            print('q',''.join(map(str,q)),st,'longitudinal',longitudinal)
        else:print('zero',st)
with open(sys.argv[1]) as file,open(sys.argv[2],'w') as lean:
    lean.write(open('gram.in').read())
    load(file)
    load(file)
    print('end Signature',file=lean)
