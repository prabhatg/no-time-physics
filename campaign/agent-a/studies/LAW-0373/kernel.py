"""Endpoint clock variation. Compare a moving-boundary rule with an integrated one."""
from flint import arb as R, acb, ctx
import numpy as np
from numpy.polynomial.legendre import leggauss

ctx.prec = 420
pi = R.pi()
root = R(6).sqrt()


def reduced(rho, j, eta):
    # h = sqrt(1-y), y = T^2 - r^2. Only f uses a log at the upper edge.
    lam = pi*rho/24
    def integrand(h, analytic):
        y = 1-h*h
        z = lam*y*y
        W = (1-9*z+8*z*z-4*z**3/3)*(-z).exp()
        if eta is None:
            if analytic and not(h.real > -1 and h.real < 1):
                return acb('nan')
            r = ((1+h).log()-(1-h).log())/2
            p = (675*r*y*y + h*(330-975*y-j*(264-628*y+394*y*y)))/30
            return 2*h*W*p/45
        p = y*(1-j*(2+y)/3)-eta*h*h*(1-j*(4+y)/5)
        return -2*h*h*W*p/3
    # Omit u=sqrt(lam)*y>32. There |W|<1e-400, |y*atanh(h)|<=1.
    zero = R(0)
    small = R(2)**-300 if eta is None else zero
    start = zero if lam < 1024 else (1-32/lam.sqrt()).sqrt()
    val = acb.integral(integrand, start, 1-small, abs_tol=1e-88,
                       rel_tol=1e-88, deg_limit=240)
    assert val.imag.contains(0)
    result = pi*rho*R(rho).sqrt()/root*(val.real+R(0, small*10**6+R('1e-300')))
    assert result.rad()*rho < R('1e-10'), (rho,j,eta,result)
    return result


from flint import arb as A, acb, ctx
ctx.prec=420
pi=A.pi()
root=A(6).sqrt()
def eval4(n,j,case):
    rho=A(n)
    def integrand(h,analytic):
        if analytic and not (h.real>-1 and h.real<1):return acb('nan')
        y=1-h*h
        R0=((1+h).log()-(1-h).log())/2
        R1=(h+y*R0)/2
        R2=(h+3*y*R1)/4
        i=R2-j*(h**5/5+2*y*h**3/3+y*y*h)
        k=R2-y*R1-j*(h**5/5+y*h**3/3)
        l=R2-2*y*R1+y*y*R0-j*h**5/5
        z=pi*rho*y*y/24
        e=(-z).exp()
        w=e*(1-9*z+8*z**2-4*z**3/3)
        dw=z*e*(-10+25*z-12*z**2+4*z**3/3)
        dd=z*z*e*(35-49*z+16*z**2-4*z**3/3)
        if case=='f':val=-(55*l-12*k+i)*w/90
        if case=='b':val=-(55*l-12*k+i)*(8*w+4*dw)/90
        if case=='c':val=-8*(20*l*w+4*(k+2*l)*dw+(2*k-l)*dd)/15
        if case=='H':val=(i+24*k-5*l)*w/18
        if case=='vac':val=(R1-y*R0-j*h**3/3)*w
        if case=='tad':val=(R1-y*R0-j*h**3/3)*(4*w+4*dw)
        return h*val
    # h=sqrt(1-y). Tail bound per integrand <= 1e6 on deleted interval
    # from y R0 <= 1, z^i e^-z <= i! and |R1|,|R2|<=2.
    delta=A(2)**-310
    cut=max(A(0),1-40/rho.sqrt())
    ends=([A(0),cut] if cut>0 else [A(0)])+[1-delta]
    v=sum(acb.integral(integrand,x,y,abs_tol=1e-85,rel_tol=1e-85,deg_limit=260) for x,y in zip(ends,ends[1:]))
    assert v.imag.contains(0)
    u=-16*pi*rho*rho.sqrt()/root*(v.real+A(0,delta*10**6))
    if case in ("f","b","c","H"):u/=4
    if case=='vac':u+=4*rho.sqrt()/root
    assert u.rad()<A('1e-18'), (n,j,case,u)
    return u

def shift(n,j):
    rho=A(n)
    b=pi*rho/24
    if j==0:
        return 2*pi*rho*rho.sqrt()*(-b).exp()/27/A(6).sqrt()
    return pi/54/A(6).sqrt()*(pi/24)**(-A(7)/4)*b.gamma_lower(A(7)/4)/rho.sqrt().sqrt()

