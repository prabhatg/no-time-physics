"""Independent static decoupling-limit Hessian. m=1. Coordinates common to hub."""
import numpy as np
import sympy as sy
from scipy.optimize import root,brentq
from z3 import SolverFor,unsat,sat,Reals
p=.0086543123993
c=p/(1-2*p)
k=4
def background(b,T):
    d=b-1
    H=c*((1-b**3-k*d**3)/(3*b**3)).sum()
    P=c*(b**(-2)-1).sum()
    Z=np.array([T,0])+d+k*d**3/3
    J=1+k*d**2
    F=J*(b*(H-P)-Z+2*d)+2*(Z-b*b*H)
    return np.r_[F,H-P,H,Z-2*d,Z]
def C(l,i,j,a,h):
    if i==j: return 0.
    x,y=[l[m] for m in range(4) if m not in (i,j)]
    return 1+a*(x+y)+h*x*y
def adj(l,j,a,h):
    return np.array([C(l,i,j,a,h) for i in range(4)])
def schur(x,y):
    return .5*(x@y-.5*x.sum()*y.sum())
def direct(l,j,a,h,H):
    out=0
    for i in range(4):
        for t in range(1,4):
            if len({i,t,j})<3:continue
            m=next(x for x in range(4) if x not in (i,j,t))
            out+=H[i,t]*(a+h*l[m])/4
    return out
def dual(l,j,a,h,H):
    return -sum(C(l,i,t,a,h)*H[i,t] for i in range(4) for t in range(1,4))/(4*(1+l[j]))
def hessian(U,V):
    out=np.zeros((4,4))
    for i in range(4):
        n=(0 if i==0 else 1)
        out[i,1:]=(-1)**n*np.array([U[n]+V[n],U[n],U[n]])
    return out
def exchange(l,j,a,h,r,w,g):
    # r = principal spatial squared momentum, w=imaginary frequency squared
    x=r*adj(l,j,a,h)+w*adj(l,0,a,h)
    return np.r_[x,g*C(l,0,j,a,h)]
def state(T,verbose=False,w=0):
    sol=root(lambda b:background(b,T)[:2],[.5,1.02] if T>=1 else [1.,1.],tol=1e-12)
    b=sol.x
    assert np.linalg.norm(sol.fun)<1.e-8 and min(b)>=.4999
    eps=1.e-20
    z=background(b,T)
    J=np.array([background(b+1j*eps*x,T).imag/eps for x in np.eye(2)]).T
    JT=background(b,T+1j*eps).imag/eps
    dB=np.linalg.solve(J[:2],3*T*JT[:2])  # d b / d ln R_L
    dz=J@dB-3*T*JT
    zeta=b[0]+dB[0]
    dlogR=np.array([1,zeta/b[0]-dB[1]/b[1]])
    radial=b+dB/dlogR
    U=hessian(z[2:4],dz[2:4]*b[0]/zeta)
    out=[]
    for j in (1,2):
        D=np.zeros((2,2))
        W=np.zeros((2,5))
        for i in range(2):
            B=np.array([1,radial[i],b[i],b[i]])
            ell=B-1
            du=1/B-1
            H=hessian(z[4+i::2],dz[4+i::2]/dlogR[i])
            r=B[j]**2
            V=exchange(ell,j,0,k,r,w,B[j])
            W[i]=exchange(du,j,1,1+k,1,w,1)
            D[i,i]=((schur(V[:4],V[:4])+w*V[4]**2)/(r+w)+r*direct(ell,j,0,k,H)+w*direct(ell,0,0,k,H))/np.prod(B)
            D[i,i]+=direct(du,j,1,1+k,U)+dual(du,j,1,1+k,U)+w*(direct(du,0,1,1+k,U)+dual(du,0,1,1+k,U))
        X=W[:,:4]
        D+=c*(X@X.T-.5*np.outer(X.sum(1),X.sum(1))+2*w*np.outer(W[:,4],W[:,4]))/(2*(1+w))
        out.append(D)
    # independent static radial flux derivative in inverse-map variables
    A=-(J[:2]*b[None,:]**2+np.diag(3*b*T*JT[:2]))/(4*b[:,None]**3)
    error=np.max(abs(out[0]-A)/(1+abs(A)))
    if verbose:
        print('k T b',k,T,*(f'{x:.9g}' for x in b))
        for name,Q in zip(['radial','angular'],out):
            print(name,'LL LR RR eigenvalues',*(f'{x:.10g}' for x in [Q[0,0],Q[0,1],Q[1,1],*np.linalg.eigvalsh(Q)]))
        print('radial test', 'pass' if error<1.e-7 else str((A,error)))
    if not w:assert error<1.e-7
    return out
if __name__=='__main__':
    for T in [0,1,10,100,1000]:
        R,G=state(T,True)
        if T==0:assert np.allclose(G,-.75*(np.eye(2)+c*np.ones((2,2))))
    k=0
    state(1,True)
    for k in (0,4):
        cases=[1] if k==0 else [1,10,100,1000]
        for T in cases:
            print('poles',k,T,end=' ')
            for j in (0,1):
                f=lambda w:np.linalg.det(state(T,w=w)[j])
                if f(0)*f(1.e3)<0:
                    w=brentq(f,0,1.e3)
                    print('angular' if j else 'radial',f'{w:.11g}',f'{np.sqrt(w):.11g}',end=' ')
                    assert abs(f(w))<1.e-7
                else: print('same endpoint signs',end=' ')
            print('done')
    print('exploratory static angular sign change T',brentq(lambda T:np.linalg.det(state(T)[1]),.5,1))
