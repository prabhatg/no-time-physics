"""Radial convolution h=f*f via a one-dimensional overlap integral."""
import sympy as sp
import numpy as np
from scipy.special import spherical_jn
from numpy.polynomial import Polynomial
r,d=sp.symbols('r d')
C2=1/sp.integrate(4*sp.pi*r**2*(1-r**2)**6,(r,0,1))
grad=sp.integrate(C2*4*sp.pi*r**2*sp.diff((1-r**2)**3,r)**2,(r,0,1))
h=sp.factor(C2*sp.pi/(4*d)*sp.integrate(r*(1-r*r)**3*(1-(r-d)**2)**4,(r,d-1,1)))
assert h.subs(d,0)==1 and -3*sp.diff(h,d,2).subs(d,0)==grad
H=sp.factor(sp.integrate(r*h.subs(d,r),(r,d,2)))
def poly(f):return Polynomial([float(x) for x in sp.Poly(f,d).all_coeffs()[::-1]])
# Expand in z=2-d for the upper half to retain smooth vanishing at contact.
def evaluate(f,x):
    return np.where(x>=2,0,np.where(x<1,poly(f)(x),poly(f.subs(d,2-d))(2-x)))
def kernel(t,R):
    a=np.abs(t-R)
    K0=evaluate(-sp.Rational(2,3)*(d*sp.diff(h,d,2)+2*sp.diff(h,d)),t)
    KR=evaluate(h+d*sp.diff(h,d),a)/(2*R)+(t-R)*evaluate(h,a)/(2*R**2)-evaluate(H,a)/(2*R**3)
    return K0,KR
def ft(k):
    return np.sqrt(float(C2))*192*np.pi*spherical_jn(4,k)/k**4
if __name__=='__main__':
    print('C^2',C2,'grad^2',grad,'self derivative',2*grad/3)
    print('h',h)
    print('H',H)
