"""Independent steady orbit and pulse checks, dimensionless c=m=1."""
from math import sin,cos,pi,exp,expm1,sqrt,fsum
from cmath import exp as cexp
def box(x):
    return complex(sin(x)/x,2*sin(x/2)**2/x) if x else 1+0j
def single(z):
    return 1/(1-1j*z)
def scan(n,z):
    # Exact exponential weight per cell, midpoint angular sample.
    q=cexp((-1+1j*z)/n)
    return -expm1(-1/n)*cexp(.5j*z/n)*(1-q**(36*n))/(1-q)
m=0
for i in range(1,10001):
    x=10**(-3+i*.00065)
    for v in (box(x),single(x),.29*box(x)+.51*box(3*x)+.2):
        assert 1-v.real>=2*v.imag**2/3-1e-14
        m+=1
print('bound checks',m)
assert abs(box(2*pi))<1e-15
for z in (.1,1.,6.):
    err=[abs(scan(n,z)-single(z)) for n in [200,400,800]]
    assert 3.99<err[1]/err[2]<4.01
    assert abs((4*scan(800,z)-scan(400,z))/3-single(z))<1e-8
    print('midpoint convergence z %.1f'%z,*['%.3g'%v for v in err])
    for v in (single(z),box(z)):
        g=2.; beta=sqrt(1-1/g**2); b=z; om=b/g
        C,S=v.real,v.imag
        Y=(g,g*beta*C,-g*beta*S)
        dY=(0,g*beta*S*b,g*beta*C*b)
        h=g*beta*dY[1]
        torque=g*beta*S*beta
        assert abs(h/om-beta**2*h/om-torque)<1e-12
        assert abs(g*Y[0]-g*beta*Y[1]-1-g*g*beta**2*(1-C))<1e-12
print('torque and clock identities passed')
# Evaluate exponential response to a box pulse by exact cell integrals.
def pulse(n):
    j=0.; parts=[]
    for i in range(37*n):
        x=int(i<n)
        parts.append(abs(x-j)*(-expm1(-1/n)))
        j=x+(j-x)*exp(-1/n)
    return fsum(parts)/2
for n in (2,20,200):
    assert abs(pulse(n)-(1-exp(-1)))<1e-12
print('L=T exponential excess and loss %.9g %.9g'%(pulse(200),pulse(200)))
# Box kernel lag quadrature with L=1 and width 2.
N=2000
delta=fsum(min((i+.5)/N,1) for i in range(2*N))/(2*N)
loss=min(2,1)/2
assert delta==.75 and loss==.5
print('L=T box excess and loss',delta,loss)
