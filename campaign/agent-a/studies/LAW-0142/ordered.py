"""Numerical checks of ordered insertions independent of the series bookkeeping."""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad_vec
from cross import transports
import sympy as S
from functools import reduce
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);Y=-1j*Z@X
gm=[reduce(np.kron,[Z]*j+[u]+[np.eye(2)]*(4-j)) for j in range(5) for u in (X,Y)]
def J(i,j):
    M=np.zeros((10,10));M[i,j]=1;M[j,i]=-1
    return M
def exact_mu(t,x):
    return (x/np.tan((1-t)*x)*np.eye(2)+x*J(0,1)[:2,:2])/(x/np.tan(t*x)+x/np.tan((1-t)*x))
def evaluate(k,spin,reverse):
    sign=-1 if reverse else 1
    B=-sign*(gm[0]@gm[1] if spin else 2*J(0,1))
    H=sign*(gm[k]@gm[6] if spin else 2*J(k,6))
    def direct(x):
        def get(t):
            W=expm((1-t)*x*B)@H@expm(t*x*B)
            M=exact_mu(t if not reverse else 1-t,x) if k==0 else (t if not reverse else 1-t)*np.eye(2)
            return np.kron(M,W)
        return quad_vec(get,0,1,epsabs=1e-12,epsrel=1e-12)[0]
    res=[np.zeros((2*len(B),)*2,complex) for _ in range(3)]
    for row in transports(0,1,1,k,spin,reverse):
        p,h,ix=row[:3]
        if h!=1:continue
        _,v,n=ix
        t=(v+1)/(n+2);t2=t*(v+2)/(n+3);t3=t2*(v+3)/(n+4)
        q=float(row[-1].as_expr().subs('a',1))
        if spin:
            A=reduce(np.matmul,[gm[i] for i in row[3]])*q
        else:
            A=np.zeros_like(B);A[row[3],row[4]]=q
        res[p]+=np.kron(t*np.eye(2),A)
        if k==0:
            if p<=1:res[p+1]+=np.kron((t-t2)*J(0,1)[:2,:2],A)
            if p==0:res[2]-=np.kron((t-3*t2+2*t3)*np.eye(2)/3,A)
    for delta in [.004,.002,.001]:
        b=direct(delta);c=direct(-delta)
        err=max(np.max(abs((b+c)/2-res[0]-res[2]*delta**2)),np.max(abs((b-c)/2-res[1]*delta)))
        print('axis spin reversed step residual',k,spin,reverse,delta,'%.3e'%err)
    assert err<1e-8
for k in (0,2):
    for spin,rev in [(False,False),(True,False),(True,True)]:evaluate(k,spin,rev)
