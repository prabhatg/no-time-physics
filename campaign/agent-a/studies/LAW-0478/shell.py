"""Independent analytical stress and source-free shell tests. No hardware data."""
from fractions import Fraction as F
from math import sinh,cosh,sqrt,ceil,exp
# Coefficients are illustrative MHz/T and dimensionless, not signed calibrations.
gamma=[F('-32.434'),F('-11.777'),F('3.491')]
spin=[F('-.90'),F('-.638'),F('.175')]
p=[gamma[1]-gamma[2],gamma[2]-gamma[0],gamma[0]-gamma[1]]
dot=lambda x,y: sum(i*j for i,j in zip(x,y))
assert sum(p)==dot(p,gamma)==0
# Overlapping cloud, distinct instrumental centers. A regular axisymmetric
# harmonic potential on finite scan stations. On-axis Bz(z) interpolated by
# Hermite basis. Probe signed shifts gamma_i B_i match an arbitrary
# axial target spin_i H(z), including its radial derivative.
def target(z):
    # arbitrary rational values and slopes for exact test, z in reference units
    return 1/z**3,-3/z**4
stations=[F(1),F(2)]
dx=[0,F('-.01'),F('.013'),F('.027')]
mix=F('.05')
nodes={}
for z in stations:
    y,dy=target(z)
    nodes[z]=(F(0),F(0))
    for i in range(3):
        g=spin[i]/(mix*gamma[i])
        nodes[z+dx[i+1]]=(y*g,dy*g)
# Dual numbers for exact values and derivative.
def mul(a,b):return a[0]*b[0],a[0]*b[1]+a[1]*b[0]
def H(z):
    h,k=F(0),F(0)
    for x,(a,b) in nodes.items():
        ell=(F(1),F(0));t=F(0)
        for j in nodes:
            if j!=x:
                ell=mul(ell,((z-j)/(x-j),1/(x-j)));t+=1/(x-j)
        u,v=mul((a+(z-x)*(b-2*a*t),b-2*a*t),mul(ell,ell))
        h+=u;k+=v
    return h,k
assert all(H(x)==m for x,m in nodes.items())
for z in stations:
    for j in range(2):
        v=[gamma[i]*((1-mix)*H(z)[j]+mix*H(z+dx[i+1])[j]) for i in range(3)]
        assert v==[c*target(z)[j] for c in spin]
        assert dot(v,p)==dot(spin,p)*target(z)[j]
print('finite scan: exact raw shifts and radial derivatives at',len(stations),'centers; central monitor zero')
print('relative midpoint amplitude %.6g (large fields can expose this witness)'%abs(float(H(F('1.5'))[0])))
def shell(x):return sinh(x)/x if x else 1.
def read(parts,B):
    A=[B+sum(c*shell(n*x) for x,c in parts) for n in range(5)]
    q=[i*t for i,t in enumerate(A)]
    V=[q[i+1]-2*q[i]+q[i-1] for i in range(1,4)]
    u,v,w=V
    print('V1, cosh inferred, V3 - predicted, determinant', *['%.8g'%t for t in [u,v/(2*u),w-v*v/u+u,u*(w+u)-v*v]])
    return u,v,w
x=.25
u,v,w=read([(x,1.)],7.)
assert abs(v/(2*u)-cosh(x))<1e-11 and abs(u*(w+u)-v*v)<1e-10
u,v,w=read([(.15,1.),(.4,1.)],7.)
assert u*(w+u)>v*v
# Point-source spherical integration of actual Yukawa Hessian L source on z axis.
# L is zz Hessian at each point, not the radial second derivative there.
import numpy as np
from numpy.polynomial.legendre import leggauss
def val(r,R,mu,k):
    d=np.sqrt(r*r+R*R+2*r*R*mu)
    z=r+R*mu
    return np.exp(-k*d)/d**3*((3+3*k*d+(k*d)**2)*(z/d)**2-1-k*d)
for n in (8,16,32):
    x,w=leggauss(n)
    er=max(abs(float(np.sum(w*val(2,R,x,k))/2/val(2,0,0,k))-shell(k*R))
           for R in [.25,.5,.75,1.] for k in [0,1])
    print('order',n,'integrates harmonic and screened fields to relative error <',next(t for t in [.0000000000001,.0000001,.01,1] if er<t))
    if n==32:assert er<1.e-13
def bound(t,r):
    b=r*r
    return r**(t+1)*sqrt(((2*t+3)-(2*t+1)*b)/(1-b)**2)
for amp in [1e2,1e6,1e10]:
    t=next(i for i in range(200) if amp*bound(i,.5)<=.001)
    print('outer contaminant over central signal %.0e, degree %d, visits/sphere %d, residual <= %.6g'%(amp,t,ceil((t+1)/2)*(t+1),amp*bound(t,.5)))
