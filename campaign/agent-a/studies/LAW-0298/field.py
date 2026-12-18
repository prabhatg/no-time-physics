"""Quantized transverse flux on a projected Wilson slab. Integer and numerical checks."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from flint import acb,acb_mat,arb,ctx
from scipy.linalg import svd, eigvalsh

def orbitals(L,m,twist):
    # Exponents in units 2*pi/L^2. P phase for orbital inversion on L*L sites.
    sites=[(x,y) for x in range(L) for y in range(L)]
    def f(a):return (a[0]%L,a[1]%L)
    def inv(a):return f((-a[0],-a[1]))
    def step(a,i):return f((a[0]+(i==0),a[1]+(i==1)))
    def u(a,i):return m*(-L*a[1]*(a[0]==L-1) if i==0 else a[0])
    def v(a):return -m*L*a[1]*(a[0]!=0)
    M=L*L
    def idx(a):return a[0]*L+a[1]
    T=np.zeros((2,M,M),complex)
    P=np.zeros((M,M),complex)
    trace=0
    for a in sites:
        assert (u(a,0)+u(step(a,0),1)-u(step(a,1),0)-u(a,1)-m)%M==0
        assert (v(a)+v(inv(a)))%M==0
        if inv(a)==a:
            trace+=1 if v(a)%M==0 else -1
            assert 2*v(a)%M==0
        P[idx(a),idx(inv(a))]=np.exp(2j*np.pi*v(a)/M)
        for i in range(2):
            b=step(a,i)
            assert (v(b)+u(inv(b),i)-v(a)+u(a,i))%M==0
            T[i,idx(a),idx(b)]=np.exp(2j*np.pi*u(a,i)/M+1j*twist[i]/L)
    assert trace==(2 if m%2 else 4)
    if twist==(0,0):
        for t in T:assert np.max(np.abs(P@t@P-t.conj().T))<1e-12
    c,s=(T+T.conj().transpose(0,2,1))/2,(T-T.conj().transpose(0,2,1))/(2j)
    return c,s,P

def run(L,m,N=4,twist=(0,0),zs=(0,2)):
    c,s,P=orbitals(L,m,twist)
    M=L*L
    a=s[0]-1j*s[1]
    b=-a.conj().T
    I=np.eye(M)
    for z in zs:
        t=(2+z)*I-sum(c)
        D=np.kron(np.eye(N,N-1),t)-np.kron(np.eye(N,N-1,k=-1),I)
        # Γ+ = A up, B down. Γ− = A down, B up.
        Q=np.block([[np.kron(np.eye(N),a), D],
                    [D.conj().T, np.kron(np.eye(N-1),b)]])
        U,d,Vh=svd(Q,check_finite=False)
        n=np.count_nonzero(d<1e-10)
        print('L m N twist z',L,m,N,twist,z,'pairs',n,'resolved min %.9g'%d[-1-n])
        for side,V in (('+',U),('-',Vh.conj().T)):
            j=n if not twist[0] else 2
            V=V[:,-j:]
            W=V[:M]
            w=eigvalsh(W.conj().T@W)
            tail=V[M*(N-1):M*N]
            y=eigvalsh(tail.conj().T@tail)
            print(side,'A1',*[f'{x:.7f}' for x in w],'AN',*[f'{x:.7f}' for x in y])
            if twist==(0,0):
                sign=1 if side=='+' else -1
                C=np.kron(np.diag([sign]*N+[-sign]*(N-1)),P)
                assert np.linalg.norm(C@V-sign*V)<1e-8
                assert n==(2 if m%2 else 4)
            else:print('near pairs',*[f'{x:.6g}' for x in d[-2:]])
if __name__=='__main__':
    for L,m in ((6,0),(6,1),(6,-1),(8,1),(10,1)):
        run(L,m)
    run(6,1,twist=(np.pi/6,-np.pi/6))

ctx.prec=128
def ranks(L,m,N,j,z):
    M=L*L
    assert M==36
    # Monomial matrices with signed powers of eta.
    I=np.eye(M,dtype=int)
    def components(x):
        # Twice the transverse block Q. In the modular check use x = η in F_433.
        T=[np.zeros((M,M),dtype=object) for _ in range(4)]
        for a in range(L):
            for b in range(L):
                i=a*L+b
                for k,n,e in ((0,(a+1)%L*L+b, -2*L*b*m*(a==L-1)+j),(1,a*L+(b+1)%L,2*a*m-j)):
                    T[k][i,n]=x**(e%(2*M))
                    T[k+2][n,i]=x**((-e)%(2*M))
        t=2*(2+z)*I-sum(T)
        ux,uy,vx,vy=T
        a=(vx-ux)*(x**(M//2))+(vy-uy)
        b=(ux-vx)*(x**(M//2))+(vy-uy)
        D=np.kron(np.eye(N,N-1,dtype=int),t)-np.kron(np.eye(N,N-1,k=-1,dtype=int),2*I)
        E=np.kron(np.eye(N-1,N,dtype=int),t)-np.kron(np.eye(N-1,N,k=1,dtype=int),2*I)
        return np.block([[np.kron(np.eye(N,dtype=int),a),D],[E,np.kron(np.eye(N-1,dtype=int),b)]])
    p=433
    eta=next(q for q in range(2,p) if pow(q,2*M,p)==1 and all(pow(q,2*M//k,p)!=1 for k in (2,3)))
    Q=(components(eta)%p).astype(int)
    rows=list(range(len(Q)))
    cols=[]
    for i in range(len(Q)):
        r=len(cols)
        ids=np.nonzero(Q[r:,i])[0]
        if not len(ids):continue
        k=r+ids[0]
        rows[r],rows[k]=rows[k],rows[r]
        Q[[r,k]]=Q[[k,r]]
        Q[r]=(Q[r]*pow(int(Q[r,i]),-1,p))%p
        Q[r+1:]=(Q[r+1:]-Q[r+1:,i,None]*Q[r])%p
        cols.append(i)
    n=len(Q)
    print('L m N twist power z root rank size',L,m,N,j,z,eta,len(cols),n)
    if j:
        assert len(cols)==n
        return
    assert len(cols)==n-2
    rows=rows[:-2]
    cols0=[i for i in range(n) if i not in cols]
    rows0=[i for i in range(n) if i not in rows]
    Q=components((acb(1)/M).exp_pi_i())
    def gram(R,C,C0,Q):
        A=acb_mat(Q[R,:][:,C].tolist())
        B=acb_mat(Q[R,:][:,C0].tolist())
        V=A.solve(-B)
        Y=[[0,0] for i in range(n)]
        for i,k in enumerate(C):Y[k]=[V[i,0],V[i,1]]
        Y[C0[0]]=[1,0]
        Y[C0[1]]=[0,1]
        Y=acb_mat(Y)
        Y1=acb_mat(Y.tolist()[:M])
        W=(Y.transpose().conjugate()*Y).solve(Y1.transpose().conjugate()*Y1)
        t=(W[0,0]+W[1,1]).real; d=W.det().real
        g=(t*t-4*d)
        if g>0:err=g.sqrt()
        else:err=arb(0, g.abs_upper().sqrt())
        print("certified A1 weights",((t-err)/2).str(9),((t+err)/2).str(9))
    gram(rows,cols,cols0,Q)
    gram(cols,rows,rows0,Q.conjugate().T)
if __name__=="__main__":
  print("Certificate, A1 weights ordered Γ− then Γ+")
  for j in (1,0):
    for z in (0,2):
        ranks(6,1,4,j,z)
