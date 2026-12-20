from flint import arb as A, ctx
from math import pi,log
import numpy as np
from numpy.polynomial.legendre import leggauss
ctx.prec=160
def out(s,v):
    print(s,v.str(14))
# Eight scored round trips and an independent warmup
for r in [5062,5063]:
    d=A(1)/16
    x=r*d/50
    p=(1-(1+x)*(-x).exp())**8
    miss=(1+r*(A(1)/8-16*d/100))*(-r*(A(1)/8-16*d/100)).exp()
    out('r='+str(r)+' marginal',p)
    out('closure loss at most',miss)
    assert p<A('0.9') if r==5062 else p-miss>A('0.9')
for R in [16,256,65536]:
    c=A(6).sqrt()*A(R).log()/(25*A.pi()*A(R).sqrt())
    out('formal trace sign change q slab units rho='+str(R),1/(32*c).sqrt())
e=A(1)/1000
a=1/(1-e)
b=1/(1-32*e)
out('dust normalized',(4*a-b)/3)
out('TT',a)
out('dust repair',(b-1)/3)
out('threshold L/k',(288/A.pi()).sqrt().sqrt())
for name,w,n in [('GR','-39.2',0),('massive','-39.2',1),('scalar','0',0)]:
    out(name,((A(w)+A('37.2'))/A('7.2'))**2+2*n)
for nm in ['2e-18','4e-26']:
    out('mass eV illustrative range m '+nm,A('1.973269804e-7')/A(nm))
for n in [1,4]:
    out('fixed minus refreshed Fourier n='+str(n),(2+A(1)/4**n)/3-((2+A(1)/4)/3)**n)
T,d=2.,.8
V0=pi*T**4/24
def f(x):return (1-x)**3*(1+x)
def exterior(R, n):
    # Both methods use intervals of unit half-duration. s labels a
    # spatial sphere on the time slice or distance to farther center.
    x, w = leggauss(n)
    s = d/2 + (1-d/2)*(1+x[:,None])/2
    c = d/(2*s)
    weights = w[:,None]*(1-d/2)/2*w[None,:]/2
    a, b, flat = 0., 0., 0.
    for e in [1, -1]:
        r = R-e*d/2
        # Time slices. Integrate transverse radius exactly for the potential.
        z = d/2+(s-d/2)*(1+x[None,:])/2
        U = (s*s-z*z)/(np.sqrt(r*r+2*e*r*z+s*s)+r+e*z)
        # Integral of U along unperturbed rays by analytic angle averaging.
        l = s*(1+x[None,:])/2
        ray = 2*(1-c)/(r+e*l+np.sqrt(r*r+2*e*r*c*l+l*l))
        a += np.sum(weights*((s-d/2)*U-s**3*ray))
        # Spatial shells. Integrate along each ray exactly at fixed angle.
        u = c+(1-c)*(1+x[None,:])/2
        radius = np.sqrt(r*r+2*e*r*s*u+s*s)
        line = 2*np.arctanh(s/(r+radius))
        b += np.sum(weights*s*s*(1-c)*((1-s)/radius-line))
        flat += np.sum(weights*s*s*(1-c)*(1-s))
    assert abs(flat*4*pi/V0-f(d/T)) < 1.e-12
    return 8*pi*a, 8*pi*b
# Reuse the 0368 per-cell cap integral. Rescale all coordinates by n.
def local(R):
    slopes=[v for N in (16,32) for v in exterior(R,N)]
    assert np.ptp(slopes)<1e-9
    h=-(1/(R-d/2)+1/(R+d/2))/2
    X=d/T
    return d*h+T*(slopes[-1]/V0-4*h*f(X))/(-2*(1-X)**2*(1+2*X))
for R in [2,3,6,24]:
    true=log((R+d/2)/(R-d/2))
    for n in (1,2,4,8):
        v=sum(local(n*(R-d/2)+(i+.5)*d) for i in range(n))
        print('R n inferred true fraction',R,n,*('%.9f'%x for x in (v,true,v/true)))
        if n==8:assert abs(v/true-1)<.01
