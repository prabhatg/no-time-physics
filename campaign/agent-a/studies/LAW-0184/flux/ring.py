"""Exact finite basis quench, Wilson spinors, Gauss law and transverse winding."""
from itertools import product
import numpy as np
from scipy import sparse as s
from scipy.sparse.linalg import expm_multiply
N=3; m=.1;a=8*np.arcsinh(.10652/2)
beta=np.diag([1,-1])
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
def hop(state,i,j):
    if not (state>>j)&1:return None
    sign=(-1)**(state&((1<<j)-1)).bit_count()
    state^=1<<j
    if (state>>i)&1:return None
    sign*=(-1)**(state&((1<<i)-1)).bit_count()
    return state^(1<<i),sign
def states(C):
    out=[]
    for st in range(1<<(2*N)):
        if st.bit_count()!=N:continue
        n=[((st>>(2*j))&3).bit_count() for j in range(N)]
        for start in range(-C,C+1):
            L=tuple(start+np.cumsum(np.array(n)-1))
            assert L[-1]==start
            if max(map(abs,L))<=C:out.append((st,L))
    return out
def setup(C,R):
    Z=states(C);ids={v:i for i,v in enumerate(Z)}
    dim=len(Z);n=2*R+1;D=n**N
    sx=s.eye(dim);sy=s.eye(D)
    # A raising matrix acts on deviations from F. No cutoff wrap.
    def power(j,d=1):
        M=s.diags(np.ones(n-d),-d,shape=(n,n))
        return s.kron(s.eye(n**j),s.kron(M,s.eye(n**(N-1-j))),format='csr')
    def op(j,longitudinal):
        W=-(beta+1j*(X if longitudinal else Y))/2
        M=np.zeros((dim,dim),dtype=complex)
        for k,(st,L) in enumerate(Z):
            Lp=list(L)
            if longitudinal:
                if Lp[j]>=C:continue
                Lp[j]+=1
            for p,q in product(range(2),repeat=2):
                result=hop(st,2*j+p,2*((j+int(longitudinal))%N)+q)
                if result is None:continue
                state,sign=result
                M[ids[(state,tuple(Lp))],k]+=sign*W[p,q]
        return s.csr_matrix(M)
    G=s.csr_matrix((dim*D,dim*D),dtype=complex)
    for j in range(N):
        l=(j+1)%N
        G+=s.kron(op(j,True),sy,format='csr')
        G+=s.kron(op(j,False),power(j),format='csr')
        for d in range(1,n):
            G+=(-np.exp(-a*d)/d)*s.kron(sx,power(j,d)@power(l,d).T,format='csr')
    H=G+G.conj().T
    assert s.linalg.norm(H-H.conj().T)<1e-12
    pos=np.array([sum((st>>(2*j))&1 for j in range(N)) for st,L in Z])
    diag=np.repeat((2*pos-N)*(m+2)+a*np.array([sum(map(abs,L)) for st,L in Z]),D)
    dev=np.indices((n,)*N).reshape(N,-1).T-R
    wind=np.tile(dev.sum(1),dim)
    wall=np.tile((abs(dev)==R).any(1),dim)
    p=np.zeros(dim*D)
    p[ids[sum(2<<(2*j) for j in range(N)),(0,)*N]*D+D//2]=1
    v=H@p
    assert abs(sum(abs(v[wind!=0])**2)-N)<1e-10
    return H,p,diag,dev,wind,wall,np.repeat(pos,D)
print('N C R dim F t out meanDeltaTotal rmsDeltaTotal upperOrbitals wallProbability pulseMode pulseTotal pulseWall pureMode pureTotal')
for C,R in [(1,2),(2,3),(2,4),(2,5)]:
    H,p,diag,dev,wind,wall,nplus=setup(C,R)
    for F in [0,2,5,10,20]:
        el=np.sum(abs(F+dev)-F,axis=1)
        M=H+s.diags(diag+a*np.tile(el,len(p)//len(el)))
        # Pulsed basis vector, unit E increase on the first through link.
        n=2*R+1
        pp=np.roll(p,n*n)
        mode=np.tile(dev@np.array([1.,-.5,-.5]),len(p)//len(dev))
        y=expm_multiply(-1j*M,p,start=0,stop=1,num=9)
        yp=expm_multiply(-1j*M,pp,start=0,stop=1,num=9)
        # Projection to frozen spin configuration would still allow the
        # diagonal fermion winding. Instead rebuild pure plaquette moves.
        B=s.diags(a*el,format='csr')
        for j in range(N):
            for d in range(1,n):
                t=dev.copy()
                t[:,j]+=d;t[:,(j+1)%N]-=d
                keep=np.max(abs(t),1)<=R
                to=(t[keep]+R)@np.array([n*n,n,1])
                Q=s.csr_matrix((np.full(len(to),-np.exp(-a*d)/d),(to,np.where(keep)[0])),shape=B.shape)
                B=B+Q+Q.T
        z=expm_multiply(-1j*B,np.eye(1,len(dev),len(dev)//2+n*n).ravel(),start=0,stop=1,num=9)
        E0=np.vdot(p,M@p)
        for i in [1,2,4,8]:
            v=abs(y[i])**2
            assert abs(sum(v)-1)<1e-10 and abs(np.vdot(y[i],M@y[i])-E0)<1e-9
            dv=abs(yp[i])**2-v
            vz=abs(z[i])**2
            assert abs(sum(dv))<1e-10 and abs(vz@dev.sum(1)-1)<1e-10
            assert abs(mode@v)<1e-9
            print(N,C,R,len(p),F,i/8,*(f'{z:.8f}' for z in [sum(v[wind!=0]),wind@v,np.sqrt((wind**2)@v),nplus@v,wall@v,mode@dv,wind@dv,wall@(v+dv),mode[:len(dev)]@vz,dev.sum(1)@vz]),flush=True)
