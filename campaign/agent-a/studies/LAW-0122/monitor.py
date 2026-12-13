"""First detected endpoints. Solve transient subspaces only, retaining trapped weight."""
from lead import *
from scipy.linalg import solve_continuous_lyapunov as lyap, eig
import sympy as sp

def bright(H,ends):
    # Rational rank certificate from the cyclic subspace generated at the sinks.
    assert np.array_equal(H,H.astype(int))
    A=sp.Matrix(H.astype(int)); B=sp.eye(len(H))[:,ends]
    while True:
        D=B.row_join(A*B);cols=D.rref()[1]
        if len(cols)==B.cols:break
        B=D[:,list(cols)]
    e,V=eigh(H); blocks=[];dark=[]
    for key in np.unique(e.round(9)):
        E=V[:,e.round(9)==key]
        U,s,_=np.linalg.svd(E[ends].T,full_matrices=True)
        r=sum(s>1e-9)
        blocks.append(E@U[:,:r]);dark.append(E@U[:,r:])
    Q=np.hstack(blocks)
    assert Q.shape[1]==B.cols
    check(Q.T@Q,np.eye(B.cols))
    P=Q@Q.T;check(P@H,H@P);check(P[ends],np.eye(len(H))[ends])
    return Q,dark
def integrated(H,Q,ends,g,rho):
    G=Q.T@(-1j*H-g/2*np.diag(np.isin(np.arange(len(H)),ends).astype(float)))@Q
    R=Q.T@rho@Q
    X=lyap(G,-R)
    err=check(G@X+X@G.conj().T,-R,1e-8)
    # Separate mode expansion and analytic integration of every complex exponential.
    e,V=eig(G); assert max(e.real)<-1e-10
    W=np.linalg.inv(V)
    Y=V@(-(W@R@W.conj().T)/(e[:,None]+e.conj()))@V.conj().T
    F=g*Q@X@Q.T
    err=max(err,check(F[ends][:,ends],(g*Q@Y@Q.T)[ends][:,ends],1e-8))
    check(np.trace(F[ends][:,ends]),np.trace(R),1e-8)
    return F,err,-max(e.real)
def run():
    rows=[]
    for n in [2,3,4]:
        H,k,_=graph(n);dim=len(H)
        pre=np.flatnonzero(k<=1);H0=H[pre][:,pre];issue=list(range(1,len(pre)))
        ends=[0,dim-1];Q,dark=bright(H,ends);Q0,_=bright(H0,issue)
        assert Q0.shape==(len(pre),len(pre))
        v=np.eye(len(pre))[0];rho0=np.outer(v,v)
        for g in [.5,1.,2.]:
            F,a,gap0=integrated(H0,Q0,issue,g,rho0)
            R=np.zeros_like(H,dtype=complex)
            R[np.ix_(pre[1:],pre[1:])]=F[1:,1:]
            issued=np.trace(R).real;check(issued,1,1e-8)
            assert np.linalg.eigvalsh(R).min()>-1e-10
            Y,b,gap=integrated(H,Q,ends,g,R)
            revoke=Y[0,0].real;full=Y[-1,-1].real
            # Dephase only between distinct dark energies to average the pending store.
            avg=sum(E@(E.T@R@E)@E.T for E in dark)
            pending=np.trace(avg).real
            check(avg[ends],0)
            check(full+revoke+pending,issued,1e-8)
            check(np.trace(H@R))
            C=cos(pi/5)*(.6**(n//2) if n%2==0 else 0.)
            right=full*(1+C)/2
            rows.append(dict(n=n,gamma=g,bright=Q.shape[1],darkDim=dim-Q.shape[1],
                never=0,issued=issued,revoked=revoke,completed=full,pending=pending,
                correct=right,incorrect=full-right,accuracy=(1+C)/2,
                postIssueH2=np.trace(H@H@R).real,pendingStorePerLaunch=avg.diagonal().real@k,
                preDecay=gap0,postBrightDecay=gap,err=max(a,b)))
            print(n,g,Q.shape[1],revoke,full,pending,right,max(a,b))
        # Disabled issue channel and broken central link separately.
        disabled=expm(-2j*H0)@v; check(np.linalg.norm(disabled),1)
        assert np.linalg.norm(disabled[1:])>.1
        broken=H0.copy();broken[0,:]=0;broken[:,0]=0
        check(expm(-2j*broken-np.diag([0]+[1]*len(issue)))@v,v)
    write('monitor',rows)
if __name__=='__main__':run()
