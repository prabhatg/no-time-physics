from math import atan2, cos, sin, pi, sqrt

unit = 2*pi/17
J = .25
def measure(a,b):
    dark = abs((a+b)/sqrt(2))**2
    cross = a.conjugate()*b
    work = J*(2*cross.real+1)  # subtract lower eigenvalue, common bare energy cancels
    quadrature = -2*cross.imag
    d = round(atan2(quadrature,-2*cross.real)/unit)%17
    assert abs(work-2*J*dark)<1e-10
    assert abs(dark-(1-cos(unit*d))/2)<1e-10
    assert abs(quadrature-sin(unit*d))<1e-10
    return d,dark,work,quadrature

