"""Independent overlap and calibration audit for LAW-0368."""
from math import exp, pi, log
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.stats import binom, beta
from scipy.optimize import brentq


T, d = 2., .8
V0 = pi * T**4 / 24
M = 4096


def f(x):
    return (1-x)**3 * (1+x)


def invert(y):
    a, b = np.zeros_like(y), np.ones_like(y)
    for j in range(52):
        x = (a+b)*.5
        below = f(x) > y
        a, b = np.where(below, x, a), np.where(below, b, x)
    return (a+b)*.5


def rate(data):
    n = int(sum(data))
    lo = beta.ppf(.005, n, M+1-n) if n else 0.
    hi = beta.ppf(.995, n+1, M-n) if n < M else 1.
    return f'{n} [{lo:.5f},{hi:.5f}]'


def local(rng, N, phi, k):
    t = exp(-phi)
    ell = d * exp(phi) / T
    y = ell / t
    mean = k*N*t**4
    shared = mean*f(y)
    i, a, b = rng.poisson([shared, mean-shared, mean-shared], (M,3)).T
    s = i + (a+b)/2
    u = i+a+b
    ok = u > 0
    x = invert(i / np.maximum(s, .5))
    tau = (s/N)**.25
    L = tau*x
    p0 = f(d/T)/(2-f(d/T))
    p = binom.cdf(i, u, p0)
    print('N phi density empty', N, phi, k, sum(~ok))
    for title, m, truth in [('time',tau,t), ('length',L,ell), ('x',x,y)]:
        print(title, rate((abs(m/truth-1) <= .01) & ok),
              'median relative error', f'{np.median(m/truth-1):.7f}')
    print('reject fixed cone', rate((p <= .01) & ok))


def offset(delta):
    # Prolate coordinates, integrate u analytically. Split v at delta/d.
    x, w = leggauss(8)
    z = 0.
    for a,b in [(0.,delta/d), (delta/d,1.)]:
        v = a+(b-a)*(1+x)/2
        hi = (T-np.maximum(delta, d*v))/d
        integrand = hi*((hi**3-1)/3 - v*v*(hi-1)) - (hi**4-1)/4 + v*v*(hi**2-1)/2
        z += (b-a)*w.dot(integrand)/2
    return z*pi*d**4/2/V0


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


def main():
    rng = np.random.default_rng(368041)
    for N in [32,4096,65536]:
        for phi in [0., .05]:
            local(rng,N,phi,1.)
    local(rng,65536,.05,.8)
    target = f(d*exp(.1)/T)
    assert abs(offset(0.) - f(d/T)) < 1.e-13
    assert abs(offset(d) - (1-2*d/T)**2) < 1.e-13
    lag = brentq(lambda z:offset(z)-target,0.,d)
    assert 0.<lag<d and T-lag>d and abs(offset(lag)-target)<1.e-11
    print('lag match', f'{lag:.10f}', 'overlap', f'{target:.10f}')
    X = d/T
    fp = -2*(1-X)**2*(1+2*X)
    print('R intersection derivative duration fractional derivative',
          'inferred length derivative true length derivative ratio')
    for R in [2,3,6,24]:
        q = np.array([exterior(R,n) for n in [16,32]])
        assert np.ptp(q) < 1.e-9
        t = -(1/(R-d/2)+1/(R+d/2))/2
        h = q[-1,0]
        p = (h/V0-4*t*f(X))/fp
        ell = d*t+T*p
        truth = log((R+d/2)/(R-d/2))
        print(R,*(f'{z:.10f}' for z in (h,t,ell,truth,ell/truth)))


if __name__ == '__main__':
    main()


def extra():
    # Exploratory after seeing the mismatch rival. Compare crossed counts in mean.
    x = d*exp(.1)/T
    lag = brentq(lambda z: offset(z) - f(x), 0., d)
    for ratio, shift in [(x,0.), (d/T,lag/T)]:
        a,b = ((1+shift)**2-ratio**2)**2, ((1-shift)**2-ratio**2)**2
        assert (1-shift)>ratio
        u = (a**.5-b**.5)/4
        r = (1+u*u-(a**.5+b**.5)/2)**.5
        assert abs(u-shift)+abs(r-ratio) < 1.e-12
        print("extra crossed",*(f'{z:.10f}' for z in (a,b,u,r)))


if __name__ == '__main__':
    extra()
