"""Charged-only least squares. Existence is decided by bounds.py, not an optimizer."""
from portal import point, PL
from data import interp
from scipy.optimize import least_squares
import numpy as np
from sys import argv
def fields(z,x):
    H=np.diag(np.exp(z[:3]))
    A=np.zeros((3,3),complex)
    A[np.triu_indices(3,1)]=np.exp(z[3:6]+1j*z[6:9])
    A-=A.T.copy()
    R=np.sqrt(1+x*x)
    return (H+x*A)/R,(x*H+A)/R,(x*H-3*A)/R
def predictions(z,x):
    U,D,E=fields(z,x)
    L,(t,c,u),_=np.linalg.svd(U)
    R,(b,s,d),_=np.linalg.svd(D)
    tau,mu,e=np.linalg.svd(E,compute_uv=False)
    V=L[:,::-1].conj().T@R[:,::-1]
    t12,t23=np.arctan2(abs(V[0,1]),abs(V[0,0])),np.arctan2(abs(V[1,2]),abs(V[2,2]))
    t13=np.arcsin(min(abs(V[0,2]),1))
    # unitarity quadrangle in PDG phase convention
    a=V[0,0]*V[1,2]*V[0,2].conj()*V[1,0].conj()
    delta=np.angle(-a-(abs(V[0,0])*np.sin(t23)*np.sin(t13))**2)
    return np.array([u,d,s,c,b,t,t12,t23,t13,delta,e,mu,tau])
def residual(z,ref,sig,x):
    diff=predictions(z,x if len(z)==9 else np.exp(z[9]))-ref
    diff[9]=np.angle(np.exp(1j*diff[9]))
    return diff/sig
def trial(free,count):
    m,M,_,_=point()
    x=M/PL
    target,err=interp(m)
    rng=np.random.default_rng(410)
    n=9+free
    lo=np.array([np.log(1e-7)]*3+[np.log(1e-8)]*3+[-12]*3+[np.log(.0001)])[:n]
    hi=np.array([0.]*3+[np.log(.1)]*3+[12]*3+[np.log(.3)])[:n]
    best=np.inf
    for _ in range(count):
        z=np.r_[np.log([4e-6,.002,.6,4e-5,4e-5,4e-4])+rng.normal(0,.7,6),rng.uniform(-3.14,3.14,3),np.log(.014)][:n]
        a=least_squares(residual,np.clip(z,lo+.0001,hi-.0001),bounds=(lo,hi),args=(target,err,x),max_nfev=520,x_scale='jac')
        if np.linalg.norm(a.fun)**2<best:
            best=a.fun@a.fun
            print(' '.join('%.17g'%t for t in a.x),flush=True)
def replay():
    m,M,_,_=point()
    target,err=interp(m)
    print('input',*(f'{i:.6g}' for i in target))
    for f in ['fixed','free']:
        Z=np.atleast_2d(np.loadtxt(f+'.txt'))
        z=Z[-1]
        n=13-len(z)
        x=M/PL if n==4 else np.exp(z[-1])
        assert .0001<=x<=.3 and min(np.exp(z[:3]))>=1e-7 and max(z[:3])<=0
        assert min(np.exp(z[3:6]))>=1e-8 and max(np.exp(z[3:6]))<=.1
        r=residual(z,target,err,x)
        print(f,'x %.7g chi2 %.8g nominal dof %d ratio %.7g'%(x,r@r,n,r@r/n))
        print('trial',*(f'{i:.6g}' for i in predictions(z,x)))
        print('pull',' '.join('%.5f'%i for i in r))
        assert r@r>25
if __name__=='__main__':
    if len(argv)>1:trial(int(argv[1]),int(argv[2]))
    else:replay()
