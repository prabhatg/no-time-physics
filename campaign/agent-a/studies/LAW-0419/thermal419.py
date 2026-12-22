"""Independent response check. s = lag / gate, theta = k_B T_bath gate / hbar.
Output R / (A tp gate omega_a omega_b Qab) and W / (A tp hbar omega_a^2 Qaa).
x = oscillator angular frequency times gate. No experimental observations.
"""
from math import comb, pi, log
from fractions import Fraction as F
from functools import lru_cache
import mpmath as m
import numpy as np
from scipy.special import sici
from scipy.integrate import quad
m.mp.dps = 38
def mp(f):
    return m.mpf(f.numerator)/f.denominator

# Exact moments for the unsplit weight and the midpoint contrast.
N = 160
lags = [m.mpf('1.25'),m.mpf('2'),m.mpf('4')]
def moments(reset):
    a = [F(1,(n+1)**2) for n in range(N+1)]
    if reset:
        a = [b-(b+sum(comb(n,k)*a[k] for k in range(n+1)))/2**(n+1)
             for n,b in enumerate(a)]
    return [sum((-1)**k*comb(n,k)*a[k]*a[n-k] for k in range(n+1))
            for n in range(0,N+1,2)]

def vacuum(s, coeffs):
    # ∫∫ d(u)d(v) (s + u - v)^(-1) by geometric series.
    err = 2/m.pi /s**(N+3)/(1-s**-2)
    assert err < 1.e-15  # both weights have absolute mass <= 1
    return (2/m.pi)*sum(mp(c)/s**(2*j+1) for j,c in enumerate(coeffs))

@lru_cache(None)
def scaled(z,reset,width):
    # Product of opposite Laplace transforms scaled by exp[-z*(1+width)].
    def tilted(k):
        f = lambda y:(m.ei(y)-m.euler-m.log(abs(y)))/y
        return f(k) - (1+m.exp(k/2))*f(k/2)/2 if reset else f(k)
    smooth = (-m.expm1(-width*z)/(width*z))**2 if width else 1
    return tilted(z)*tilted(-z)*m.exp(-z)*smooth

def thermal(s,t,reset,width):
    a=s-1-width
    assert a > 0
    # coth thermal variance, hence tanh when converting to response.
    # csch kernel expansion at t>0, Laplace integral at t=0.
    if not t:
        return 2/m.pi*m.quad(lambda z:m.exp(-z*a)*scaled(z,reset,width),
                              [0,1,10,100,300])
    first=m.pi*t
    total=0
    z=first
    while True:
        total+=4*t*m.exp(-z*a)*scaled(z,reset,width)
        z+=2*first
        bound=4*t*m.exp(-z*a)/(-m.expm1(-2*first*a))
        if bound<abs(total)*m.mpf('1.e-20'):return total

def power(x,reset,width):
    def ft(q):
        si,ci=sici(q)
        return (si-1j*(np.euler_gamma+np.log(q)-ci))/q
    b=ft(x)
    if reset:b-=(1+np.exp(-.5j*x))*ft(.5*x)/2
    return abs(b*np.sinc(width*x/(2*pi)))**2

def energy(reset,t,width,X=100000):
    # Positive integral. Finite quadrature cross-check, analytic tail bound.
    def approx(n):
        x,w=np.polynomial.legendre.leggauss(n)
        xx=(np.arange(X//10)[:,None]*10 + 5*(x+1))
        y=xx*power(xx,reset,width)
        if t:y*=np.tanh(xx/(2*t))
        return float((5/pi)*(y*w).sum())
    v=approx(24)
    assert abs(v-approx(32)) < 1.e-9
    L=log(X)+3+10/X
    tail=4/(pi*width**2*X**2)*(L**2/2+L/2+.25)
    return v,tail

if __name__ == '__main__':
    print('weight width theta R/K at s=1.25, 2, 4')
    for reset in [False,True]:
        name='split' if reset else 'whole'
        co=moments(reset)
        for width in [m.mpf(0),m.mpf('.05')]:
            for t in [m.mpf(0),m.mpf('.1'),m.mpf(1),m.mpf(10)]:
                vals=[thermal(s,t,reset,width) for s in lags]
                if not t and not width:
                    for s,r in zip(lags,vals):
                        assert abs(r-vacuum(s,co))<1.e-15
                assert all((r<0)==reset for r in vals)
                print(name,str(width),str(t),*(m.nstr(v,10) for v in vals))
        for t in (0,1,10):
            v,tail=energy(reset,t,.05)
            print('energy',name,'.05',t,'%.9g tail <= %.6g'%(v,tail))
    hard=2/pi*quad(lambda x:power(x,True,0)*np.sin(2*x),0,8)[0]
    assert hard>0
    print('sharp edge x=8 split s=2 vacuum %.9g'%hard)

# Energy floor using only equally spaced records. eta = k_B T_bath L / hbar.
if __name__ == '__main__':
    print('zero integer-lag correlations, eta, W*L/(hbar*V) lower bound')
    for eta in [0.,.1,1.,10.]:
        floor=pi/2 if eta==0 else quad(lambda y:y*np.tanh(y/(2*eta)),0,pi)[0]/pi
        print(eta,'%.9g'%floor)
    for n in [1,3,9,99]:
        floor=(4/pi)*sum(1/i**2 for i in range(1,n+1,2))
        print('vacuum with zero odd lags through',n,'%.9g'%floor)
