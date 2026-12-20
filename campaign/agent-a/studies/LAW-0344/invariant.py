"""Invariant Poisson cloud and a two-band Wilson observable."""
from math import pi,sinh,cosh
import numpy as np
def fmt(v):return ' '.join('%.9g'%x for x in v)
def quadrature(n,d):
    x,w=np.polynomial.legendre.leggauss(n)
    w=w/2
    a=(x+3)/2
    p=w*a/1.5
    r=a[:,None,None]
    s=d*a[None,:,None]
    z=x[None,None,:]
    g=r*s
    b=g*np.sqrt(1-z*z)
    first=(1-np.sinc(b/pi))/2
    second=first-(1-np.sinc(2*b/pi))/8
    u=p[:,None,None]*p[None,:,None]*w[None,None,:]
    f=18*first/g**2
    mean=(u*f).sum()
    fx=np.sum(f*p[None,:,None],axis=1)
    fy=np.sum(f*p[:,None,None],axis=0)
    shared_r=np.sum(fx**2*p[:,None]*w[None,:])
    shared_s=np.sum(fy**2*p[:,None]*w[None,:])
    single=np.sum(u*324*second/g**4)
    binary=np.sum(u*324*first/g**4)
    sheet=(u*18*(-np.expm1(-g*(1+z)))*(1+z)/(2*g**2)).sum()
    return np.array([mean,single,binary,shared_r,shared_s,sheet])
print('d mean second binary shared_r shared_s sheet')
ds=[.25,.1,.03,.01]
for d in ds:
    val=quadrature(48,d)
    assert np.max(np.abs(quadrature(32,d)/val-1))<1e-7
    print(fmt([d,*val]))
print('d kappa expected_r expected_s expected_pairs empty_s ideal_RMS binary_RMS independent_ideal_RMS')
for d in ds:
    m,y,b,l,r,sheet=quadrature(48,d)
    for k in (1e4,1e6):
        M=1.5*k;N=M*d*d
        shared=l/M+r/N
        bias=(m-1)**2
        ideal=np.sqrt(bias+shared+y/(M*N))
        shot=np.sqrt(bias+shared+b/(M*N))
        iid=np.sqrt(bias+(y-m*m)/(M*N))
        print(fmt([d,k,M,N,M*N,np.exp(-N),ideal,shot,iid]))
# u,v future null displacements from source. Transform laboratory velocity
# and the two-form along with both displacements. No redraw after boost.
eta=np.diag([1.,-1.,-1.,-1.])
a=np.array([1.,0.,0.,0.])
u=np.array([1.6,.96,1.28,0.])
v=np.array([.3,0.,.18,.24])
F=np.zeros((4,4));F[1,2]=1;F[2,1]=-1
for h in (0.,.5,1.5):
    L=np.eye(4);L[0,0]=L[1,1]=cosh(h);L[1,0]=L[0,1]=sinh(h)
    inv=eta@L.T@eta
    def data(A,U,V,T):return np.array([A@eta@U,A@eta@V,U@T@V])
    trial=data(L@a,L@u,L@v,inv.T@F@inv)
    assert np.max(np.abs(data(a,u,v,F)-trial))<1e-10
    print('boost time_u time_v flux',fmt([h,*trial]))
