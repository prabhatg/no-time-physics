from su import *
from shared import volume
from scipy.linalg import solve_triangular
def mat(U):
    w,x,y,z=U.T
    return np.array([[w-1j*z,-y-1j*x],[y-1j*x,w+1j*z]]).transpose(2,0,1)
def blocks(M):return M.reshape(n,2,n,2).transpose(0,2,1,3)
def pack(M):return M.transpose(0,2,1,3).reshape(2*n,2*n)
def solve(U):
    A=np.zeros((n,n,2,2),complex);A[tuple(E.T)]=mat(U)
    I=np.eye(2*n)
    if d==2:
        T=blocks(solve_triangular(I-pack(A),I,lower=False,unit_diagonal=True)-I)
        K=pack(.5*T/np.maximum(paths,1)[:,:,None,None])
    else:K=np.sqrt(n/volume(d)/6)/(2*np.pi)*pack(A)
    Q=I+K*volume(d)/n
    D=solve_triangular(Q,K,lower=False,unit_diagonal=True)
    err=np.max(abs(Q@D-K))
    assert np.max(abs(blocks(D)[~R]))<1.e-9
    return blocks(D),err
def rotate(A):
    F=mat(G)
    return F[:,None]@A@F.conj().transpose(0,2,1)[None,:]
def power(A):
    return (abs(A[inside])**2).sum()/(2*inside.sum())
print('d n repetition interior free meanSU2 meanTorus maxError')
for d in [2,4]:
    for n in [128,256,512]:
        for r in range(3):
            rng=np.random.default_rng([1885,d,n,r])
            _,R=get(d,n,r)
            E,F,size,sel,small,S,H=build(R,rng)
            L=np.zeros_like(R);L[tuple(E.T)]=True
            inside=R&~L
            if d==2:
                paths=solve_triangular(np.eye(n)-L,np.eye(n),lower=False,unit_diagonal=True)
            U=evolve(S,H);V=evolve(S,torus(rng,H))
            G=haar(rng,n)
            J=np.zeros_like(U);J[:,0]=1.
            a0,e0=solve(J);a1,e1=solve(U);a2,e2=solve(V)
            g0,e3=solve(frame(J,G,E));g1,e4=solve(frame(U,G,E))
            err=max(e0,e1,e2,e3,e4,np.max(abs(g0-rotate(a0))),np.max(abs(g1-rotate(a1))))
            assert err<1.e-9
            print(d,n,r,inside.sum(),'%.9g %.9g %.9g %.4g'%(power(a0),power(a1),power(a2),err))
