"""Cyclotomic exact rank, local energy filter and instrument power."""
import sympy as sp
from sympy import QQ
from z3 import Real, Solver, Q, unsat, sat
import numpy as np
from scipy.stats import norm
N=34
z=sp.symbols('z')
# Field Q[z]/Phi_34. Only the first three odd columns are needed.
phi=sp.Poly(sp.cyclotomic_poly(N,z),z,domain=QQ)
def red(p):return p.rem(phi)
def t(i):return red(sp.Poly((z**(i%N)+z**((-i)%N))/2,z,domain=QQ))
sea=list(map(t,range(-8,9)))
u=sea[-1]
def S(m):return red(sum(red(y**m) for y in sea))
pivot=red(S(5)-u**2*S(3))
assert not pivot.is_zero and not red(u**3*pivot).is_zero
print('exact pivot in Q[z]/Phi34',pivot.as_expr())
assert not u.is_zero
for r in range(1,18,2):
 d=(r+1)//2
 print('r d rank free',r,d,min(d,3),max(0,d-3))
assert red(S(4)-S(2)*sp.Rational(3,4)).is_zero
assert red(u**4-u**2*sp.Rational(3,4)).is_zero is False
# N=34 odd direction at r=7. t^3(t²-u²)(t²-c); c chosen to set occupied sum to zero.
c=red((S(7)-u**2*S(5))*sp.invert(pivot,phi))
assert red(S(7)-(c+u**2)*S(5)+c*u**2*S(3)).is_zero
print('r7 c %.9f'%float(sp.re(c.as_expr().subs(z,sp.exp(sp.I*sp.pi/17)).evalf())))
a,b=Real('a'),Real('b')
s=Solver()
# Positive symmetric 3-tap filter on positions -2,0,2, acts at q=0 and pi identically.
s.add(a>=0,b>=0,2*a+b==1,b-2*a==Q(1,2))
assert s.check()==sat
print('filter a,b',s.model()[a],s.model()[b])
s.push();s.add(a!=Q(1,8));assert s.check()==unsat;s.pop()
# Nonnegative translation kernel with unit Fourier response also at pi/2
r=Solver();r.add(2*a+b==1,b-2*a==1,a!=0)
assert r.check()==unsat
print('nontrivial three-channel rival in filter family unsat')
# Demand a constructive signal in the one-magnon sector.
N=20
def pair(j,k):
 d=np.eye(N)[j%N]-np.eye(N)[k%N]
 return .25*np.eye(N)-.5*np.outer(d,d)
h=np.array([.5*(pair(j-1,j)+pair(j,j+1))+.20*pair(j-1,j+1) for j in range(N)])
hp=.75*h+.125*(np.roll(h,2,axis=0)+np.roll(h,-2,axis=0))
H=h.sum(axis=0)
assert np.allclose(H,hp.sum(axis=0))
def mode(x,q):return np.einsum('i,ijk->jk',np.exp(1j*q*np.arange(N)),x)
for q in [0,np.pi]:assert np.allclose(mode(h,q),mode(hp,q))
psi=lambda k:np.exp(1j*k*np.arange(N))/np.sqrt(N)
p=psi(np.pi/2);v=psi(np.pi)
q=np.pi/2
for A in (h,hp):
 D=mode(A,q)
 J=1j*(H@D-D@H)/(np.exp(1j*q)-1)
 print('magnon density and current magnitudes %.9f %.9f'%(abs(v.conj()@D@p),abs(v.conj()@J@p)))
# Sensitivity under a preassigned two-sided standard Gaussian test
cut=norm.isf(.025);z90=cut+norm.ppf(.90)
def design(d,s):
 power=norm.sf(cut-abs(d/s))+norm.cdf(-cut-abs(d/s))
 print('shift %.9f SE90 %.9f testSE %.8f power %.7f'%(d,abs(d)/z90,s,power))
print('magnon amplitude')
design(.5,.15)
u=np.sin(np.pi/34);w=np.sin(3*np.pi/34)
E=lambda x:.1*(x**4-.75*x*x)
print('charged: ideal %.9f and shift'% (2*u))
design(E(u),.00018)
print('asymmetric: ideal %.9f and shift'%(2*(u+w)))
design(E(w)-E(u),.00125)
print('ring slope, 5 percent of 4')
design(.2,.060)
print('entropy, prospective .05 nat')
design(.05,.015)
print('energy at measured mean noise')
design(22.39766018-20.6225,.2062032)
print('endpoint exponent %.6f'%(np.log(1.3038977e-5/3.735927e-6)/np.log(20/14)))
