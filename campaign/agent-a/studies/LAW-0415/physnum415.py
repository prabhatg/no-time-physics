"""Conditional numerical cross-check with direct RGE contraction. 0414 transfer.py supplies lifted quark coordinates."""
import numpy as np
from scipy.optimize import root
from scipy.linalg import polar
from transfer import build,mu,spectra

A,D=map(np.diag,spectra(mu))
V=build(mu)[-1]
tr=np.trace
inv=np.linalg.inv

def dag(M): return M.conj().T

def matrix(p):
    return V@D@np.diag(np.exp(1j*np.r_[p,-sum(p)]))@V

def residual(p):
    H=inv(A)@matrix(p)
    return np.imag([tr(H),tr(inv(H))])

def direct(A,B,x):
    U=[A,B]; G=[B,A]
    # derivative of mass at same scalar, subtracting the scalar wavefunction terms
    def beta(U,G):
        f=np.zeros_like(B,dtype=complex)
        for k,vk in enumerate([1,x]):
            for l in range(2):
                f+=vk*(-2*G[l]@dag(G[k])@U[l]+U[k]@dag(U[l])@U[l]+.5*(G[l]@dag(G[l])+U[l]@dag(U[l]))@U[k])
        return f
    return np.imag(tr(inv(A+x*B)@beta(U,G))+tr(inv(B+x*A)@beta(G,U)))

def coeffs(A,B):
    H=inv(A)@B
    a,b,r=np.real([tr(H),tr(inv(H)),np.linalg.det(H)])
    K=dag(B)@B-dag(A)@A
    u,v=np.imag([tr(H@K),tr(inv(H)@K)])
    z=tr(A@dag(B))
    x=1e-6
    f=1+a*x+r*b*x*x+r*x**3
    g=1+b*x+a/r*x*x+x**3/r
    W=4*x*((u-r*x*v)/f-(v-x*u/r)/g)
    assert abs(W-direct(A,B,x))<1e-12
    return [6*z.imag*(a-b),4*(u-v),W,-W/(16*np.pi**2),abs(z.imag),a,b]

def print_result(p,B):
    print(' '.join('%.8g'%x if abs(x)>1e-12 else '0' for x in [*p,*coeffs(A,B)]))

if __name__=='__main__':
    print('h k fixed0 Wprime0 W(1e-6) downward abs(Im z) a b (values below 1e-12 printed as zero)')
    found=[]
    for h in np.linspace(-np.pi,np.pi,15):
        for k in np.linspace(-np.pi,np.pi,15):
            opt=root(residual,[h,k],tol=1.e-13)
            p=np.angle(np.exp(1j*opt.x))
            if np.linalg.norm(residual(p))>1e-10 or any(np.linalg.norm(p-q)<1e-6 for q in found):
                continue
            opt=root(residual,p,tol=1e-13)
            found.append(opt.x)
    for p in sorted(found,key=lambda w:w[0]):
        print_result(p,matrix(p))
    print('positive ratio')
    R,H=polar(inv(A)@V@D,side='left')
    print_result([0.,0.],A@H)
    print('unitary parity')
    print_result([0.,0.],V@D@dag(V))
