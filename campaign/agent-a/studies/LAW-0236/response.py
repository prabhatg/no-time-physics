"""Ideal information on a cosmological background with refitted hidden amount in each comparison."""
import numpy as np
import math
from scipy.integrate import quad
p=.0086543123993
c=p/(1-2*p)
def curvature(a3,a4,v0):
    A=-1-a3
    B=a3+a4
    x=c*(v0**3-1)
    w=v0-1
    for _ in range(12):
        gp=3+6*(1-A)*w+3*(1-2*A+B)*w*w
        w-= (3*w+3*(1-A)*w*w+(1-2*A+B)*w**3-x/c)/gp
    v=1+w
    z=1-1/v
    D=x/v**2+3*z-3*A*z*z+B*z**3
    # total derivatives in log visible scale. u=1, du and dv unknown.
    # dx = -4x + (2x-3)du = c(3du+gp dv)
    # dD = D(-4+4du-4dv/v)
    h=3-6*A*z+3*B*z*z
    mat=np.array([[2*x-3-3*c,-c*gp],[(2*x-3)/v**2-4*D,4*D/v-2*x/v**3+h/v**2]])
    du,dv=np.linalg.solve(mat,[4*x,4*x/v**2-4*D])
    return -3*du/x
for a3,a4 in [(-1,1),(-1,5)]:
    def response(a,b):return np.array([curvature(a,b,v) for v in [1.2,2.]])
    C=response(a3,a4)
    J=np.array([response(a3+1e-20j,a4).imag,response(a3,a4+1e-20j).imag]).T*1e20
    eps=1.e-5
    R=np.array([(response(a3+eps,a4)-response(a3-eps,a4)),(response(a3,a4+eps)-response(a3,a4-eps))]).T/(2*eps)
    assert np.max(abs(J-R))<1e-7
    I=J.T@J/.01**2
    print('a3 a4 C1 C2 J info, eig',a3,a4,*(f'{v:.9g}' for v in [*C,*J.flat,*I.flat,*np.linalg.eigvalsh(I)]))
# finite chord comparison. L(r)=constant/r^3. Impact = 1
for Z in [.5,1.,2.,10.,100.]:
    exact=2*Z/(1+Z*Z)**1.5
    calc=quad(lambda x:(1-2*x*x)/(1+x*x)**2.5,-Z,Z,epsabs=1e-12)[0]
    assert abs(exact-calc)<1e-11
    print('Z, endpoint transfer',Z,f'{calc:.10g}')
# Illustrative weak screened formulae; unphysical if stability fails.
hc=1.973269804593025e-7
m=1.36e-32
for name,R,rs in [('Sun',6.957e8,2953),('Earth orbit',149597870700.,2953),('Mercury',5.791e10,2953),('lunar orbit',3.844e8,.00887)]:
    invT=R**3*(m/hc)**2/rs
    print(name,'1/T, gamma-1, apsis fraction, redshift to twice R (base and shift)',*(f'{v:.8g}' for v in [invT,-invT,-invT/2,rs/(4*R),rs/(4*R)*invT]))
# Straight chords in a fixed weak coordinate prescription. Difference removes the arbitrary constant.
R=6.957e8
au=149597870700.
rs=2953.
mu=rs/2
b1,b2=1.6*R,4*R
z1,z2=au,8*au
def line(b):return math.asinh(z1/b)+math.asinh(z2/b)
log=line(b1)-line(b2)
it=rs*log
delta=(m/hc)**2*(b1*b1-b2*b2)*(z1+z2)/12
fit=(m/hc)**2*au**3/(3*rs)
print('one-way Einstein seconds, differential correction seconds, fitted gamma-1',*(f'{v:.10g}' for v in [it/299792458,delta/299792458,2*(delta/it-fit)/(1+fit)]))
# formal two-body acceleration ratio when calibrated at 1 AU
print('Mercury relative slow force change',f'{((m/hc)**2*5.791e10**3/(3*rs)-fit)/(1+fit):.10g}')
