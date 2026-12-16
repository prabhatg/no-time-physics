"""Uniform ball. Dimensionless units μ=c=ℏ=1."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.hermite import hermgauss
from math import sqrt,exp
s,t=13.1779289617,13.4100382829
C=1e-7
def f(*v):print(*(f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in v))
def Y(r,j,shell=False):
    # Y'/r, Delta Y in units of C
    lam=lap=0.
    for M,weight in ((s,j*t/(t-s)),(t,abs(j)*s/(t-s))):
        m=sqrt(M)
        w=weight*(1+m)*exp(-m) if not shell else -weight*M*exp(-1.5*m)/(3*1.5)
        x=m*r
        # even Taylor polynomials from sinh(x)/x
        a=1.
        v=1.
        u=1.
        for n in range(1,21):
            a=a*x*x/((2*n)*(2*n+1))
            v=v+a
            u=u+a*3/(2*n+3)
        lam+=w*u
        lap+=3*w*v
    return lam,lap
def D(r,j):return 3+4*Y(r,j)[0]
def avg(n):
    x,w=leggauss(n)
    return (1+x)/2,w/2
def N(L,j,b=0,sigma=0,n=12):
    # disk average with uniform squared impact, optionally convolved with Gaussian
    u,q=avg(n)
    z=L*u[:,None,None,None]
    x=b*np.sqrt(u)[None,:,None,None]
    if sigma==0:h,g=np.array([0.]),np.array([1.])
    else:h,g=hermgauss(7);g=g/np.sqrt(np.pi)
    rr=(x+sigma*sqrt(2)*h[None,None,:,None])**2+(sigma*sqrt(2)*h[None,None,None,:])**2
    assert np.max(rr)+L*L<1
    lam=Y(np.sqrt(rr+L*L),j)[0]
    lap=Y(np.sqrt(rr+z*z),j)[1]
    wts=q[:,None,None,None]*q[None,:,None,None]*g[None,None,:,None]*g[None,None,None,:]
    return 6+np.sum((2*lap-2*lam/3)*wts)
def drift(r,T,j,n):
    dt=T/n
    acc=lambda x:-C*x*D(x,j)/3
    x=np.array(r).copy()
    v=0.
    for _ in range(n):
        v=v+.5*dt*acc(x)
        x=x+dt*v
        v=v+.5*dt*acc(x)
    return 6*(r-x)/(T*T*C*r)
def error(x):return (x-6)/6
f('j L N/C Dedge/C naive rel.err corrected relative error at 2 4 8 nodes')
for j in [1,-1,0]:
    for L in [.2,.4,.6]:
        d=D(L,j)
        n=N(L,j)
        errs=[]
        for a in [2,4,8]:
            u,q=avg(a)
            errs.append(error(3*n-3*(D(L*u,j)@q)-d))
        f(j,L,n,d,error(3*n-4*d),*errs)
        assert abs(errs[-1])<1e-10 and abs(errs[1])<.01
        # finite difference phi
        for M in (s,t):
            m=sqrt(M)
            v=lambda r:-3*(1-(1+m)*exp(-m)*np.sinh(m*r)/(m*r))/M
            h=1e-5
            exact=3*(1+m)*exp(-m)*(m*L*np.cosh(m*L)-np.sinh(m*L))/(m*L)**3
            assert abs((v(L+h)-v(L-h))/(2*h*L)-exact)<1e-8
    L=.4
    u,q=avg(4)
    r=L*np.r_[u,1.]
    weights=np.r_[3*q,1.]
    print('j b pencil-bias, width .003 bias, with slow evolution, refinement')
    for b in [.002,.01,.04]:
        point=N(L,j,b)
        broad=N(L,j,b,.003)
        d=drift(r,2*L,j,8)
        e=drift(r,2*L,j,16)
        f(j,b,(point-N(L,j))/2,(broad-N(L,j))/2,error(3*broad-weights@e),
          (N(L,j,b,.003,16)-broad)/2+abs(weights@(e-d))/6)
# payload
L=.4;T=2*L;b=.01;w=.003;omega=1e5;a=.003
rmin=r.min()
delta=.01*6*C
theta=delta*T*b/3
shots=np.ceil(2/(2*w*omega*theta)**2)
e=2*shots*omega
limit=.001*C*min(b,rmin)*a*a/160
# two independent arm endpoints, each prepared as a free minimum symmetric packet
dx=delta*T*T/(6*(weights@(1/r)))
f('rmin theta photons per spot E per pair GM budget dx',rmin,theta,shots,e,limit,dx)
f('G marker m, width / dx, 4 endpoint tilt / theta, 6E / budget, pair recoil rms / theta, unbalanced drift / dx, ground compactness')
for G in [1e-12,1e-30,1e-50,1e-60]:
    m=limit/(64*G)
    width=sqrt(T/m)
    f(G,m,width/dx,2*width/(T*theta),6*e/(limit/G),sqrt(2*shots)*omega/(m*theta),
      e*T/(m*dx),160*G*m/a)
# Relative gain if N differs by small fraction. Ambient trace-free radiation density
# does not change R. Test unobserved shell as independent Yukawa homogeneous mode.
for j in [1,-1,0]:
    n=N(L,j)
    f('j allowed fractional N gain at 1%',j,.02/abs(n))
    shN=2*(Y(L*u,j,True)[1]@q)-(2/3)*Y(L,j,True)[0]
    shD=4*Y(L*u,j,True)[0]
    edge=4*Y(L,j,True)[0]
    f('j shell N/C, corrected bias',j,shN,(3*shN-3*shD@q-edge)/6)
    f('j broad waist surrogate',j,(N(L,j,b,sqrt(w*w+(L/(2*w*omega))**2))-n)/2)
    zero=np.zeros_like(r)
    assert np.all(zero*D(r,j)==0) and n*0==0
