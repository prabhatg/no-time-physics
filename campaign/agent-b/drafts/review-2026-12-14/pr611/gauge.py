# Count quadratic two-derivative actions S = h_ab(-q) C_abcdef q_e q_f h_cd(q) for a symmetric tensor h,
# invariant under a point group G (acting on all indices) and under linearized diffeomorphisms
# h -> h + q xi + xi q  (condition: symmetrization of C over (c,e,f) vanishes).
import itertools, numpy as np
def refl(r):
    r=np.array(r,float); return np.eye(len(r))-2*np.outer(r,r)/r.dot(r)
SYM=[(0,1,2,3,4,5),(1,0,2,3,4,5),(0,1,3,2,4,5),(2,3,0,1,4,5),(0,1,2,3,5,4)]
def sym_basis(D):
    seen=set(); B=[]
    grp={(0,1,2,3,4,5)}
    while True:
        new={tuple(p[q] for q in s) for p in grp for s in SYM}|grp
        if new==grp: break
        grp=new
    for ix in itertools.product(range(D),repeat=6):
        orb=frozenset(tuple(ix[p] for p in g) for g in grp)
        if orb in seen: continue
        seen.add(orb); T=np.zeros((D,)*6)
        for o in orb: T[o]=1
        B.append(T.ravel()/np.linalg.norm(T))
    return np.array(B).T
def act(g,T):
    return np.einsum('ai,bj,ck,dl,em,fn,ijklmn->abcdef',g,g,g,g,g,g,T,optimize=True)
def nullspace(A,tol=1e-9):
    _,s,vt=np.linalg.svd(A,full_matrices=True); r=(s>tol).sum(); return vt[r:].T
def solve(D,gens):
    B=sym_basis(D); m=B.shape[1]
    Ts=[B[:,i].reshape((D,)*6) for i in range(m)]
    rows=[np.array([ (act(g,T)-T).ravel() for T in Ts]).T for g in gens]
    N=nullspace(np.vstack(rows)); k=N.shape[1]
    C=(B@N).T.reshape((k,)+(D,)*6)
    sym=np.zeros_like(C)
    for p in itertools.permutations([3,5,6]):
        ax=[0,1,2,3,4,5,6]; ax[3],ax[5],ax[6]=p; sym+=C.transpose(ax)
    rg=np.linalg.matrix_rank(sym.reshape(k,-1).T,1e-8)
    return m,k,k-rg
th=1.0
def rot(D,i,j):
    R=np.eye(D); R[i,i]=R[j,j]=np.cos(th); R[i,j]=-np.sin(th); R[j,i]=np.sin(th); return R
B3=[refl([1,-1,0]),refl([0,1,-1]),refl([0,0,1])]
B4=[refl([1,-1,0,0]),refl([0,1,-1,0]),refl([0,0,1,-1]),refl([0,0,0,1])]
F4=[refl([0,1,-1,0]),refl([0,0,1,-1]),refl([0,0,0,1]),refl([.5,-.5,-.5,-.5])]
for name,D,g in [('O(3)',3,B3+[rot(3,0,1)]),('cubic B3',3,B3),('O(4)',4,B4+[rot(4,0,1)]),('hypercubic B4',4,B4),('F4 24-cell',4,F4)]:
    m,k,gi=solve(D,g); print(f'{name}: symmetric kernels {m}, G-invariant {k}, also gauge-invariant {gi}',flush=True)
