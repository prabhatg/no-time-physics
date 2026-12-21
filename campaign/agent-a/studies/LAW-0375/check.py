"""LAW-0375. Independent transfer, material clocks and reciprocal rod readings."""
from math import sqrt, pi, fsum
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from flint import arb as A, ctx
ctx.prec=224

def transfer(shear,n):
    # X=R(pi t) Y.  Y''+2 Omega Y'+(D-pi^2 I)Y=0.
    I=np.eye(2)
    J=np.array([[0.,-pi],[pi,0.]])
    D=np.diag([.36+shear,.36-shear])
    H=np.block([[0*I,I],[pi*pi*I-D,-2*J]])
    def jac(t):
        return np.linalg.det(expm(H*t)[:2,2:])
    z,w=leggauss(n)
    det=jac(1)
    return 3*fsum(wi*sqrt(jac((1+s)/2)*jac((1-s)/2)/det) for s,wi in zip(z,w))

def geometric(x):
    return 3*(1-x*x.cos()/x.sin())/x**2

def rot():
    out=[]
    for shear in [0.,4.]:
        a,b=[transfer(shear,n) for n in (32,64)]
        print("shear %.1f F32 %.11f F64 %.11f"%(shear,a,b))
        assert abs(a-b)<1e-9
        out.append(b)
    lower=1/(1-.36/15)
    print("Jensen %.11f"%lower)
    assert abs(out[0]-float(geometric(A('.6'))))<1e-10 and out[1]>out[0]>lower

def meanexp(b):
    return (b.exp()-1)/b

def value(x):
    return "%.12e"%float(x)

def clock(x):
    b=A(2).sqrt()*x/10**6
    f=geometric(x)
    proper=meanexp(b)
    geo2=meanexp(2*b)
    ticks=meanexp(2*b)
    fd=f*geo2**2/proper**4
    fr=f*geo2**2/ticks**4
    print("x",value(x),"F-1",value(f-1),"Fdevice-1",value(fd-1),
          "Ftick-1",value(fr-1),"Fdevice-F",value(fd-f))
    assert fd>f and f>1/(1-x*x/15)
    if x<A('0.001'):
        assert fr<1
    else:
        assert fr>1

def quarter():
    eps=A('1e-6')
    V=(1+eps).sqrt()-1
    a=(A(1)/2+V-(V*V+3*V/4).sqrt())/(2*(1+V))
    I=lambda t: 2*(1/t-1/(1-t))+4*((1-t)/t).log()
    print("minimum affine fraction",value(a),"I bound",value(I(a)),
          "ratio to original amplitude limit",value((I(a)/I(A(1)/4)/(1+eps)).sqrt()))
    assert 0<a<A(1)/4 and I(a)>I(A(1)/4)

def rods():
    x=A('.6')
    a=A('.1')
    ell=A('.0003')
    b=A(2).sqrt()*x/10**6
    B=x.cos()
    exit_speed=-x*x.sin()
    true_width2=ell**2*B*(B+a*exit_speed)
    starts=[]; ends=[]
    for q in [A(1),A(2)/9]:
        z=2*q*b
        v=meanexp(z)/2
        starts.append(v)
        ends.append(v+a*z.exp()/2)
    # Transform each Rosen endpoint to flat inertial null coordinates.
    def point(i,t,v):
        y=i*ell
        scale=B+t*exit_speed
        return (t,v+scale*exit_speed*y*y/2,scale*y)
    def dt2(i,j):
        dT,dV,dX=[k-l for k,l in zip(point(j,a,ends[j]),point(i,A(0),starts[i]))]
        return 2*dT*dV-dX*dX
    AA,BB,AB,BA=[dt2(i,j) for i,j in [(0,0),(1,1),(0,1),(1,0)]]
    assert all(z>0 for z in [AA,BB,AB,BA])
    left,right=AA-AB,BB-BA
    recovered=(left+right)/2
    assert left>0 and right<0 and abs(recovered/true_width2-1)<A('1e-12')
    print("one-way squared widths",value(left),value(right),
          "reciprocal",value(recovered),"actual",value(true_width2))
    tol=A('.01')*2*recovered/(AA+BB+AB+BA)
    print("sufficient individual relative error for 1pct squared width",value(tol))

if __name__=='__main__':
    rot()
    for x in ['1e-5','.6']:
        clock(A(x))
    quarter()
    rods()
