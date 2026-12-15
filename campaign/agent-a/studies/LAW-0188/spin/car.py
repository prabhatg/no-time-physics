from weyl import *
from common import covers
from scipy.linalg import solve_triangular, eigvalsh, svdvals
from copy import copy

def lift(R,H):
    L=covers(R)
    y=np.eye(len(R),dtype=complex)
    for j in range(len(R)):
        idx=np.flatnonzero(L[:,j])
        y[:,j]+=y[:,idx]@np.exp(1j*H[idx,j])
    assert abs(y[R]).min()>1e-8
    y[R]/=abs(y[R])
    assert np.allclose(y[L],np.exp(1j*H[L]))
    return y

def schur(A):
    B=copy(A)
    w=np.linalg.svd(A.w,compute_uv=False)[:,0]
    rows=np.bincount(A.j,w,minlength=A.n)
    cols=np.bincount(A.i,w,minlength=A.n)
    r=rows[A.j]*cols[A.i]
    assert r.min()>0
    B.w=A.w/np.sqrt(r[:,None,None])
    return B

def analyze(A,U):
    D=A.matrix(U)
    I=np.eye(len(D))
    L=D-I
    K=solve_triangular(D,I,lower=True)
    car=K+K.conj().T-I
    # A single violating row already disproves normalized CAR positivity.
    gram=np.sum(abs(L)**2,axis=1)
    evals=eigvalsh(car)
    assert np.isreal(evals).all()
    y=svdvals(D)
    return [gram.max(),evals[0],(evals < -1e-8).sum(),y[-1],(y<.1).sum(),np.log(y).sum()]
def text(x):return ' '.join(f'{v:.6g}' for v in x)

for d in shared.D:
  for n in shared.Ns:
    stats=[[],[]]
    for r in shared.reps:
        P,R=shared.get(d,n,r)
        if r<2:
            H=shared.phase(P)
            g=np.sin(np.arange(n))
            U=lift(R,H)
            V=lift(R,H+g[None]-g[:,None])
            assert abs(V-U*np.exp(1j*(g[None]-g[:,None]))).max()<1e-9
        for f,X in enumerate([countframe(R,d),P]):
            name=['counts','given'][f]
            Q=align(X,P) if f==0 else P
            A=Rule(R,X)
            B=schur(A)
            z=np.linalg.norm(B.act(np.ones((n,1))))/np.sqrt(len(A.a)*A.s)
            stats[f].append([z,*B.waves(Q)])
            if r>1:continue
            for kind,T in [('affine',A),('contract',B)]:
                for field,u in [('zero',np.ones_like(U)),('covers',U)]:
                    vals=analyze(T,u)
                    if kind=='contract':assert vals[1]>-1e-8
                    print('CAR',d,n,name,r,kind,field,text(vals))
    for i,key in enumerate(['counts','given']):
        M=np.array(stats[i])
        ok=(M[:,1]<.01)&(abs(M[:,2]-1)<.01)&(M[:,3]<.01)&(abs(M[:,4]-1)<.01)
        print('Schur',d,n,key,text(np.median(M,axis=0)),'pass',ok.sum())
