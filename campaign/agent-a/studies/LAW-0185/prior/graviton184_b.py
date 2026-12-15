# Agent B: count gauge-invariant two-derivative quadratic kernels Q(h,p) = T h h p p for a symmetric tensor field,
# (a) under full O(4) (calibration: expect exactly 1, linearized Einstein) and
# (b) under the 384-element signed-permutation group of the cubical order.
import numpy as np, itertools
n=4; rng=np.random.default_rng(0)
def pairings(lst):
    if not lst: yield []; return
    a=lst[0]
    for i in range(1,len(lst)):
        for rest in pairings(lst[1:i]+lst[i+1:]): yield [(a,lst[i])]+rest
d=np.eye(n)
def delta_tensor(pr):
    T=np.ones((n,)*6)
    for (i,j) in pr:
        shape=[1]*6; shape[i]=n; shape[j]=n
        # build delta along axes i,j
        D=np.zeros((n,)*6)
    # explicit construction
    T=np.zeros((n,)*6)
    for idx in itertools.product(range(n),repeat=6):
        if all(idx[i]==idx[j] for i,j in pr): T[idx]=1
    return T
O4=[delta_tensor(pr) for pr in pairings(list(range(6)))]
# signed-permutation invariant rank-6 tensors: spanned by "index-equality patterns" with even multiplicities
def cubic_basis():
    out=[]
    # set partitions of 6 slots into blocks of even size; tensor = 1 if indices equal within block, and different blocks unrestricted
    # (spans invariants together with delta products)
    def setparts(s):
        if not s: yield []; return
        f=s[0]
        for k in range(len(s)):
            for comb in itertools.combinations(s[1:],k):
                block=[f]+list(comb); rest=[x for x in s[1:] if x not in comb]
                for p in setparts(rest): yield [block]+p
    for P in setparts(list(range(6))):
        if any(len(b)%2 for b in P): continue
        T=np.zeros((n,)*6)
        for idx in itertools.product(range(n),repeat=6):
            if all(len(set(idx[i] for i in b))==1 for b in P): T[idx]=1
        out.append(T)
    return out
CUB=cubic_basis()
def sym(): A=rng.normal(size=(n,n)); return A+A.T
pts=[(sym(),rng.normal(size=n)) for _ in range(200)]
gpts=[(sym(),rng.normal(size=n),rng.normal(size=n)) for _ in range(200)]
def Qval(T,h,p): return np.einsum('abcdef,ab,cd,e,f->',T,h,h,p,p)
def Gval(T,h,xi,p):
    g=np.outer(p,xi)+np.outer(xi,p)
    return np.einsum('abcdef,ab,cd,e,f->',T,h,g,p,p)+np.einsum('abcdef,ab,cd,e,f->',T,g,h,p,p)
def count(basis,label):
    E=np.array([[Qval(T,h,p) for (h,p) in pts] for T in basis])   # functions on sample points
    U,s,Vt=np.linalg.svd(E,full_matrices=False); r=(s>1e-9*s[0]).sum()
    F=U[:,:r].T@np.eye(len(basis))                                # independent combinations
    Bf=[sum(c*T for c,T in zip(row,basis)) for row in (U[:,:r]/s[:r]).T]
    Gm=np.array([[Gval(T,h,xi,p) for (h,xi,p) in gpts] for T in Bf]).T
    s2=np.linalg.svd(Gm,compute_uv=False); null=r-(s2>1e-9*s2[0]).sum()
    print(f"{label}: independent quadratic two-derivative forms {r}, gauge-invariant {null}")
count(O4,"O(4)")
count(CUB+O4,"signed permutations")
