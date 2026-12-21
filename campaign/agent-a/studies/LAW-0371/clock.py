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


def direct(rho, j, eta):
    # Expand originally at fixed endpoint T,r. Include delta and delta' terms.
    v, a = leggauss(80)
    v, a = (1+v)/2, a/2
    t = v[:,None]
    w = v*v
    def terms(T):
        z = np.pi*rho/24*T**4*(1-w)**2
        e = np.exp(-z)
        W = (1-9*z+8*z*z-4*z**3/3)*e
        W1 = (-10+25*z-12*z*z+4*z**3/3)*z*e
        W2 = (35-49*z+16*z*z-4*z**3/3)*z*z*e
        f = -(55*w*w-12*w+1)*W/90
        c = -8*(20*w*w*W+4*w*(1+2*w)*W1+w*(2-w)*W2)/15
        dg = 4*w*((eta-16)*w*W/24-(1+2*w)*W1/15)
        ddg = -w*w*W/6
        term = -w*w*(5*W+4*W1)/6
        return f,c,dg,ddg,term
    f,c,dg,ddg,_ = terms(t)
    _,_,g,k,d = terms(1.)
    r = a @ (t**5*((1-j*t)*(c-3*f)-j*t*(dg+ddg))) + k+(1-j)*(d-g)
    prefactor = -4*np.pi*rho**1.5/np.sqrt(6)
    return prefactor*(r @ a), prefactor*(a @ (t**5*(1-j*t)*f) @ a)


def main():
    print('rho j eta c-3f (rho times original and corrected residuals or absolute direct errors c-3f,f)')
    misses = 0
    for rho in [1,16,256,65536,2**24,2**36,2**48,2**80]:
        for j in (0,1):
            if rho<=256:
                f = reduced(rho,j,None)
            for eta in (0,-2,-3,-6,1):
                d = reduced(rho,j,eta)
                if rho<=256:
                    delta,ff = direct(rho,j,eta)
                    err = abs(d-delta)
                    ef = abs(f-ff)
                    print(rho,j,eta,'%.13g %.2e %.2e'%(float(d),float(err),float(ef)))
                    assert err<R('1e-8') and ef<R('1e-8')
                else:
                    first = (2+eta)*(2*j-1)*root/(pi*R(rho).sqrt())
                    second = (8+3*eta)*(8*j-6)/(2*pi*rho)
                    residual = rho*(d-first-second)
                    corrected = residual - rho*second/2
                    print(rho,j,eta,'%.13g %.7g %.7g'%(float(d),float(residual),float(corrected)))
                    assert (first if eta!=-2 else second)*d>0
                    if rho>=2**36:
                        if abs(residual)>=R('.01'):
                            misses += 1
                        assert abs(corrected)<R('.01')
    print('original asymptotic threshold misses out of 30', misses)

if __name__=='__main__':
    main()
