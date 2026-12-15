import ctypes as C, sys
from math import sqrt,pi
from numpy.polynomial.legendre import leggauss
import sympy as s
import z3
t,x,u,d,h=s.symbols('t x u d h',positive=True)
height=t-x-2*u
cap=s.integrate(s.pi*height**2*(t-u-height/3),(u,0,(t-x)/2))
assert s.simplify(cap-s.pi/48*(t-x)**3*(5*t+3*x))==0
A=s.integrate(cap,(x,-t,t))
mean=s.simplify(s.integrate(A*s.exp(-s.pi*t**4/3),(t,0,s.oo)))
assert mean==s.sqrt(3)/10
k=1+h-d
I=s.integrate(s.pi*(k-2*u)**2*(d*d+2*d*(1+h-2*u)-3*(1-h)**2)/(12*d),(u,0,k/2))
assert s.simplify(I-s.pi/(24*d)*((d*d-(1-h)**2)*k**3+d*k**4/2))==0
print("VERIFIED cap, mean, overlap",s.factor(cap),mean,s.factor(I))
a,b,j=z3.Reals('a b j')
pair=(a-j)*(b-j)+j
for name,f in [('disjoint',z3.And(j==0,pair!=a*b)),('shared',z3.And(a==j,b==j,pair!=j)),('positive',z3.And(j>=0,j<=a,j<=b,pair<0)),('Poisson as exponential in count',z3.And(a>0,b==a,2*b==a))]:
    sol=z3.Solver()
    sol.add(f)
    assert sol.check()==z3.unsat
    print('VERIFIED Z3 unsat',name)
Z=s.diag(1,-1)
H=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
R=s.diag(1,3)/4
Q=H*R*H
assert Q.charpoly()==R.charpoly() and R*Z==Z*R and Q*Z!=Z*Q
print('VERIFIED commutator', Q*Z-Z*Q)
F=C.CDLL(sys.argv[1]).variance
F.restype=C.c_double
F.argtypes=[C.c_int,C.c_void_p,C.c_void_p]
for n in (8,12,16,20):
    z,w=leggauss(n)
    z=(z+1)/2
    w=w/2
    integral=F(n,z.ctypes.data,w.ctypes.data)
    fano=1+integral/float(mean)
    print('CONDITIONAL order %d connected %.8g F %.8g sqrt(F) %.8g c %.8g'%(n,integral,fano,sqrt(fano),20*pi/sqrt(3)),flush=True)
rho,T,z=s.symbols("rho T z",positive=True)
cut=s.pi*rho*T**4/3
P=s.erf(s.sqrt(z))-2*s.sqrt(z/s.pi)*s.exp(-z)
M=mean*s.sqrt(rho)*P.subs(z,cut)
assert s.simplify(s.diff(M,T)-rho**2*A.subs(t,T)*s.exp(-cut))==0
B=mean*s.sqrt(rho)*(P/2+2*z**s.Rational(3,2)*s.exp(-z)/s.sqrt(s.pi)).subs(z,cut)
assert s.simplify(rho*s.diff(M,rho)-B)==0
print('VERIFIED finite-age gradient and joint covariance')
print('CONDITIONAL F*c %.8g area RMS coefficient %.8g'%(fano*20*pi/sqrt(3), sqrt(fano/float(mean))))
for h in [1,2,4]:
    print('CONDITIONAL T/ell %d retention %.8g covariance/mean %.8g'%(h,P.subs(z,s.pi*h**4/3).evalf(),(B/M).subs({rho:1,T:h}).evalf()))
# Exploratory bound for parallel cuts. pi>3.14159 gives z=27*pi>84.8.
import math
from fractions import Fraction as Qf
z0=Qf(424,5)
emax=1/sum(z0**i/math.factorial(i) for i in range(201))
# At z0, sqrt(z0)<10 and exp(-z) z**p decreases from z0 onward for p<=5/2.
def upper(k):
    return 10*85**k*emax/(1-Qf(2*k+1,2)/z0)
# m/Gamma(1.5)<1, 4*pi*(pi/3)**(-3/2)<12.
b=upper(0)+12*(upper(1)+upper(2))
# m<1/5, sqrt(pi)<9/5
b0=Qf(1,5)+12*Qf(9,5)*(Qf(15,8)+Qf(3,4))
assert b0<57 and b*b0<Qf(3,10**15)**2
print('VERIFIED rational cut bounds B0 < 57, B3 < %.6g, covariance < 3e-15 per area unit'%float(b))
lag,p=z3.Reals("lag p")
sol=z3.Solver()
# z'=4z/tau, p<=5/2, z>=tau^4.
sol.add(lag>=3,p<=Qf(5,2),4*(lag**4-p)<=2*lag)
assert sol.check()==z3.unsat
ell=Qf(81,10**36)
one_sided=4*(3*57+Qf(3,10**15))
asd2=Qf(685,1)/Qf(12,100)*(ell/4000)**2*ell/299792458
assert one_sided<685 and asd2<Qf(8,10**58)**2
print('VERIFIED Z3 decay and rational PSD bounds')
print('CONDITIONAL 4km planar estimator ASD upper %.6g per sqrt Hz'%sqrt(asd2))
