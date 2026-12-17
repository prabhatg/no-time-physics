"""Finite compressible core in weak limit, followed by an exterior with T=10."""
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
import tide.tide as t
def bg(T):
    o=root(lambda l:t.background(l,T)[:2],[.5,1.02] if T>1 else [1.,1.],tol=2e-13)
    assert min(o.x)>0 and max(abs(o.fun))<1e-9
    return o.x,t.background(o.x,T)
def center(T):
    b,h=bg(T)
    U=t.hessian(h[2:4],np.zeros(2))
    matrices=[]
    for j in [0,2]:
        D=np.zeros((2,2))
        W=np.zeros((2,4))
        for i in range(2):
            B=np.array([1,b[i],b[i],b[i]])
            l=B-1
            d=1/B-1
            J=t.adj(l,j,0,t.k)
            H=t.hessian(h[4+i::2],np.zeros(2))
            D[i,i]=(t.schur(J,J)+t.direct(l,j,0,t.k,H))*B[j]**2/b[i]**3
            D[i,i]+=t.direct(d,j,1,1+t.k,U)+t.dual(d,j,1,1+t.k,U)
            W[i]=t.adj(d,j,1,1+t.k)
        D+=t.c*(W@W.T-.5*np.outer(W.sum(1),W.sum(1)))/2
        matrices.append(-4*D)
    K,G=matrices
    if t.k==0:
        y=1/b
        X=t.c*((y**3).sum()-2)
        D=(X+3*t.c*(2-(y**2).sum()))/2
        K0=np.diag(y**3*(3+2*D/y))+3*t.c*np.outer(y*y,y*y)
        G0=np.diag(y*(3-(4*X-2*D*y)/(3*y)))+t.c*np.outer(y*y,y*y)*(2/y[:,None]+2/y-1)
        assert np.max(abs(K0-K))+np.max(abs(G0-G))<1e-8
    print('k T b, eval K G speed²',t.k,T,*(f'{v:.9g}' for v in [*b,*np.linalg.eigvalsh(K),*np.linalg.eigvalsh(G)]),end=' ')
    if np.linalg.eigvalsh(K)[0]>0:print(*(f'{v:.9g}' for v in eigvalsh(G,K)))
    else:print('kinetic failure')
def sphere(T0,step):
    def rhs(x,s):
        th,I=s
        T=3*T0*I/x**3
        b,h=bg(T)
        return [-I/x**2*h[4]/T,x*x*th]
    def surface(x,y):return y[0]
    surface.terminal=True
    x=1.e-5
    r=solve_ivp(rhs,[x,5],[1.,x**3/3],rtol=1e-10,atol=1e-14,max_step=step,events=surface,method='DOP853')
    assert r.status==1
    X=r.t[-1]
    I=r.y[1,-1]
    T=3*T0*I/X**3
    eps=2.12e-6
    H0=eps*X/I
    print('step, surface x, M, T, R10/Rs, central enthalpy',*(f'{v:.9g}' for v in [step,X,I,T,(T/10)**(1/3),H0]))
    assert T>10
    return np.array([X,I,T])
if __name__=='__main__':
    t.k=0
    for x in [.1,1,1.8]:center(x)
    t.k=4
    for x in [.1,1,10,100,1000]:center(x)
    assert np.max(abs(sphere(100,.045)-sphere(100,.015)))<1.e-6
