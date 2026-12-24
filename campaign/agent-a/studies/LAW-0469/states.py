"""Fixed charge, r times amplitudes on a Dirichlet grid. Energies include 4 pi."""
from cold import *
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve,eigsh,eigs
from scipy.linalg import eigh
from functools import lru_cache
def potential(u,z,x):
    a=(u/x)**2
    b=(z/x)**2
    return .5*(u**2*(1+.5*(1-a)**2)+z**2*(1-a+b/6))
def V(u,z,x):
    a=(u/x)**2
    b=(z/x)**2
    A=1.5-2*a+1.5*a*a-b
    return u*A,z*(1-a+b/3),A-4*a+6*a*a,1-a+b,-2*u*z/x**2
def lap(n,h):
    return sp.diags([-1.,2.,-1.],[-1,0,1],shape=(n,n),format='csc')/h**2
def energy(u,z,h,q):
    x=h*np.arange(1,len(u)+1)
    w=q/(4*pi*h*(u@u))
    D=lap(len(x),h)
    return 2*pi*h*(u@(D@u)+z@(D@z)+2*potential(u,z,x).sum())+.5*w*q
@lru_cache(None)
def initial(q,branch):
    if branch=='B':return ordered(q)
    return old(q)
@lru_cache(None)
def state(q,branch,h=.1,L=32):
    _,_,w,sol=initial(q,branch)
    r=h*np.arange(1,round(L/h))
    a=sol.sol(r)
    u=a[0]*r
    z=a[2]*r if branch=='B' else np.zeros_like(u)
    if branch=='C':
        R=(3*q/(4*pi*1.04))**(1/3)
        seed=.78*sqrt((14624.44-q)/(14624.44-3000))*(3000/q)**.42
        z=r*seed*np.exp(-(r/(.55*R))**2)
        u=u+.23*seed**2*r*np.exp(-(r/(.55*R))**2)
    D=lap(len(r),h)
    for i in range(40):
        a,b,F,S,M=V(u,z,r)
        H=sp.bmat([[D+sp.diags(F-w*w),sp.diags(M)], [sp.diags(M),D+sp.diags(S)]],format='csc')
        c=sp.csc_matrix(np.r_[-2*w*u,0*z][:,None])
        K=sp.bmat([[H,c],[c.T,sp.csc_matrix([[-u@u]])]],format='csc')
        grad=np.r_[D@u+a-w*w*u,D@z+b,q/(4*pi*h)-w*(u@u)]
        if max(abs(grad))<3.e-9:break
        du=spsolve(K,-grad)
        u+=du[:len(u)]
        z+=du[len(u):-1]
        w+=du[-1]
    else:raise ValueError((q,branch,h,grad.max()))
    assert u.min()>-1.e-7 and z.min()>-1.e-7 and (branch=='A' or z.max()>.001),(q,branch,z.max())
    return r,u,z,w,energy(u,z,h,q)
def Hessian(st,ell=0):
    r,u,z,w,E=st
    D=lap(len(r),r[0])+sp.diags(ell*(ell+1)/r**2)
    _,_,F,S,M=V(u,z,r)
    H=sp.bmat([[D+sp.diags(F-w*w),sp.diags(M)],[sp.diags(M),D+sp.diags(S)]],format='csc')
    if ell==0:
        P=np.r_[u,0*z]
        H+=sp.csc_matrix(np.outer(P,P)*(4*w*w/(u@u)))
    return H
