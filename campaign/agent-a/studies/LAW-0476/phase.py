"""Bulk, linear, prescribed drive. No apparatus data."""
from math import pi,sqrt
from z3 import Real, RealVal, SolverFor, unsat
c=299792458
v=c/2
beta=.25
rho=1000
omega=2*pi*10000
q=omega/2000
a=980.665
hb=1.054571817e-34
k=.6377
signal=1e6*k*a/(pi*c)/(1-(omega/(v*q))**2)
B=signal*1e-6/42.577e6
M=1.25663706e-6*(1.4106068e-26)**2
product=beta*hb**2*k**2*q**2/rho
print('q, amplitude m, strain, microHz, equivalent T, leakage T ceiling',
      *['%.8g'%x for x in (q,a/omega**2,q*a/omega**2,signal,B,.04e-6/42.577e6)])
print('product J m^3, magnetic coefficient, relative product, local off-shell ratio',
      *['%.14g'%x for x in (product,M,product/M,(1-(2000/v)**2)/(1-(1000/v)**2))])
for I in [1.e-9,1.e-5,.1]:
    delta=I*beta**2*q*q/rho
    A=1+delta+(2000/v)**2
    slow=2*2000**2/(A+sqrt(A*A-4*(2000/v)**2))
    D=(2000**2-slow)*(1-slow/v**2)/slow
    G=(hb*c*k)**2/(I*v**2)
    assert abs(D*G/product-1)<1e-5
    print('I %.3g deficit %.8g G/M %.8g'%(I,delta,G/M))
# Rational polynomial identities. x=v^2, s=bare longitudinal speed squared,
# y=squared normal speed, m=I beta^2 q^2, d=density.
x,s,y,m,d,I,b,Q,h,K,C=map(Real,'x s y m d I b Q h K C'.split())
def check(name,condition):
    t=SolverFor('QF_NRA');t.add(condition)
    assert t.check()==unsat
    print(name,'unsat')
check('determinant', (d*s-(d+m)*y)*(x-y)-m*y*y!=d*(s-y)*(x-y)-m*x*y)
check('kinetic determinant', (d+I*b*b*Q*Q)*I-(I*b*Q)**2!=d*I)
# Clear I v^2 rho from product of dispersion deficit and dipole coefficient.
check('reciprocity', (I*b*b*Q*Q)*(h*C*K)**2!=I*b*(b*C*C)*Q*Q*h*h*K*K)
# Real-field acceleration parallel test and curl-free transverse.
r,t,u,l=map(Real,'r t u l'.split())
check('helmholtz', (r*r+t*t)*(u*u+l*l)-(r*u+t*l)**2!=(r*l-t*u)**2)
# Check threshold implications under 0.329 microHz total deviations.
from z3 import And,Or,Not,Abs
gate=And(u>0.33,Abs(l)<0.33)
for label,L,T,yes in [('projection',.66399761,0,True),('all',.66399761,.66399761,False),('null',0,0,False)]:
    check(label,And(Abs(u-L)<=.329,Abs(l-T)<=.329,Not(gate) if yes else gate))
