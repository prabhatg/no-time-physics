"""Independent finite examples and bracket for the universal transfer envelope."""
from math import pi, sin, comb, factorial
from fractions import Fraction
import numpy as np
from numpy.polynomial import chebyshev as cheb
from scipy.optimize import minimize

# Exact moment cancellations, normalization, and D-th moment.
for d in range(1,17):
    w=[Fraction(comb(d,j),2**d) for j in range(d+1)]
    assert sum(w)==1
    for k in range(d+1):
        a=sum((-1)**j*p*j**k for j,p in enumerate(w))
        assert a==(0 if k<d else Fraction((-1)**d*factorial(d),2**d))
print("Exact binomial moments D=1..16 matched.")

def close(x,y):
    assert np.max(np.abs(x-y))<1.e-10

d=4
v=np.sqrt(np.arange(1,d+1)*np.arange(d,0,-1))/2
H=np.diag(v,1)+np.diag(v,-1)
U=np.eye(d+1,dtype=complex)
U[1:d,1:d]=np.fft.fft(np.eye(d-1),norm="ortho")
K=U@H@U.conj().T
close(U@U.conj().T,np.eye(d+1))
close(K,K.conj().T)
def order(A,i,j):
    for k in range(d+1):
        if abs(np.linalg.matrix_power(A,k)[i,j])>1.e-9:
            return k
assert [order(K,i,j) for i,j in [(0,1),(1,d),(0,d)]]==[1,1,4]
assert order(H,0,1)==1 and order(H,1,d)==3
def propagation(A,t):
    e,V=np.linalg.eigh(A)
    close(e,np.arange(5)-2)
    return (V*np.exp(-1j*t*e))@V.conj().T
for t in np.linspace(0,2*pi,65):
    A,B=propagation(H,t),propagation(K,t)
    close(B,U@A@U.conj().T)
    close(abs(B[d,0])**2,sin(t/2)**8)
print("Equal endpoint data, D=4, via interior site 1: path 1+3, Fourier 1+1.")
for name,M in [("path",H),("Fourier",K)]:
    A=propagation(M,pi/2)
    M1=np.diag([1,-1,1,1,1])
    prob=abs((A@M1@A)[d,0])**2
    print("Midway sign flip at site 1, arrival",name,"%.8f"%prob)

def bracket(d,ratio,n=512):
    """Lower via weighted projection. Upper via grid and interpolation remainder."""
    a=pi*d*ratio/2
    u=np.linspace(0,1,n+1)
    f=np.exp(-1j*a*u)
    Z=cheb.chebvander(u,d-1)*np.where(np.arange(d)%2,1j,1)
    def constraints(x):
        return x[-1]-abs(f-Z@x[:-1])**2
    def jac(x):
        return np.column_stack((2*(np.conj(f-Z@x[:-1])[:,None]*Z).real,np.ones(n+1)))
    init=np.zeros(d+1)
    init[-1]=1
    opt=minimize(lambda x:x[-1],init,jac=lambda x:np.eye(1,d+1,d)[0],
                 method="SLSQP",constraints=dict(type="ineq",fun=constraints,jac=jac),
                 options={"ftol":1e-12,"maxiter":200})
    assert opt.success, opt.message
    c=opt.x[:-1]
    coeff=cheb.cheb2poly(c*np.where(np.arange(d)%2,1j,1))
    dd=a*a+sum(k*(k-1)*abs(z) for k,z in enumerate(coeff))
    ub=min(1.,(max(abs(f-Z@c))+dd/(8*n*n))**2)
    # Any nonnegative normalized weights suffice. Projection is recomputed.
    w=np.maximum(opt.multipliers,0.)
    q=w/w.sum()
    rw=np.sqrt(q)
    G=np.vstack(((Z*rw[:,None]).real,(Z*rw[:,None]).imag))
    h=np.r_[(f*rw).real,(f*rw).imag]
    fit=np.linalg.lstsq(G,h,rcond=None)[0]
    lb=np.linalg.norm(h-G@fit)**2
    # Construct physical states in a doubled spectrum. Check moment cancellation.
    av=np.tile(np.sqrt(q/2),2)
    x=np.r_[u,-u]
    residual=f-Z@fit
    bv=av*np.r_[residual,residual.conj()]/np.sqrt(lb)
    close(np.vdot(bv,bv),1)
    for k in range(d):
        close(np.vdot(bv,av*x**k),0)
    close(abs(np.vdot(bv,av*np.exp(-1j*a*x)))**2,lb)
    assert lb<=ub+1e-10
    return lb,ub

print("D   WT/(pi*hbar*D)   transfer probability lower upper   spin rotation")
for d in [1,2,3,4,6]:
    for ratio in [.75,.90]:
        lo,hi=bracket(d,ratio)
        spin=sin(ratio*pi/2)**(2*d)
        assert hi-lo<.0005 and spin<=hi
        print("%d   %.2f               %.6f   %.6f             %.6f"%(d,ratio,lo,hi,spin))

def fejer(d,c):
    a=d*c
    n=round(a)
    m=n-d+1
    N=2*n
    assert m>=1 and N==n+(m-1)+d
    delta=(d%2)/2
    t=2*pi*(np.arange(N)+delta)/N
    y=np.sin(t)
    w=np.empty(N)
    w[0]=m/N
    k=int(delta==0)
    w[k:]=np.sin(m*t[k:]/2)**2/(m*N*np.sin(t[k:]/2)**2)
    close(w.sum(),1)
    r=w*(-1)**np.arange(N)
    # Exact support of the Fourier coefficients determines the moment order.
    if d<=16:
        for k in range(d):
            close(np.dot(r,y**k),0)
        close(np.dot(r,y**d),2*np.exp(-1j*pi*delta)*(1j/2)**d/m)
    return np.dot(r,np.cos(a*y-pi*delta))**2

print("Finite Fejer construction. D   WT/(hbar*D) at most   success")
for d in [3,4,15,16,64,256,1024,4096,16384]:
    print("%d   2.50   %.6f"%(d,fejer(d,1.25)))
