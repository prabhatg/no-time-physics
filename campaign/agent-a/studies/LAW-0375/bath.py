"""Finite-volume clock and force audit, SI unless specified."""
from flint import arb as A, ctx
import numpy as np
from numpy.polynomial.legendre import leggauss
ctx.prec = 240
def out(name,*args):
    print(name,*(a.str(11) if isinstance(a,A) else a for a in args))
c,R = A(299792458),A(1)
d,K,Q,v = map(A,('1e-6','.35','.003','.001'))
G,H,kB = A('6.67430e-11'),A(67400)/A('3.085677581491367e22'),A('1.380649e-23')
M,hc = A('2.435e27'),A('1.973269804e-7')
dm = A('0.4e9')*(100*hc)**3
b = Q/K
# Negative, zero and positive dimensionless squared spatial wave numbers
# for an axial cosine/cosh, or a normalized spherical standing solution.
def sphere(z):
    if z == 0:
        return K,A(0)
    x = abs(z).sqrt()
    L = x.sin()-x*x.cos() if z>0 else x*x.cosh()-x.sinh()
    Y = 3*K*L/x**3
    F = 3*Q*c**2/R**2*(L/x if z>0 else -L/x)
    return Y,F
nodes, weights = leggauss(64)
for z in map(A,('-1','-.75','0','.01','1','6','-1e-6','1e-12')):
    Y,F = sphere(z)
    x = abs(float(z))**.5
    ct,st = (np.cos,np.sin) if z>0 else (np.cosh,np.sinh)
    y = .75*float(K)*np.dot(weights,(1-nodes**2)*ct(x*nodes))
    flux = 1.5*float(Q*c**2/R**2)*np.sign(float(z))*x*np.dot(weights,nodes*st(x*nodes))
    dy = abs(y-float(Y))
    df = abs(flux-float(F))/max(abs(float(F)),1.)
    assert dy < 1e-14 and df < 1e-14
    assert (F-b*c**2*z*Y/R**2).contains(0)
    out('z, mean Y, F per unit central sigma, float errors Y abs F scaled',z,Y,F,'%.2g'%dy,'%.2g'%df)
def fit(obs):
    (w1,y1,f1),(w2,y2,f2) = obs
    if (y1*y2*(w1-w2)).contains(0):
        return None
    slope = (f2/y2-f1/y1)/(w2-w1)
    if slope.contains(0):
        return None
    return slope,w1-f1/y1/slope
rho,cs,k,g,q,T = A('1.2'),A(340),A.pi(),A(1000),A('.28'),A(300)
B = 8*A.pi()*G*d*d*q*q*rho
u = (kB*T/(rho*cs**2)).sqrt()  # mode volume 1 m^3
out('B s^-2, rms density contrast, rms pressure Pa',B,u,u*rho*cs**2)
for lam in (A(1),A(1000)):
    W = (c/lam)**2
    X = (R/lam)**2
    y0,f0 = sphere(-X)
    y1,f1 = sphere(-3*X/4)
    obs = [(A(0),y0,f0),(W/4,y1,f1)]
    fit_b,fit_W = fit(obs)
    assert fit_b.overlaps(b) and fit_W.overlaps(W)
    assert fit([(A(0),A(0),A(0)),obs[1]]) is None
    yh,fh = sphere(v*v*X)
    assert (fh-fit_b*((1+v*v)*W-fit_W)*yh).contains(0)
    assert not (fh-fit_b*((1+v*v)*W-fit_W)*yh*A('1.001')).contains(0)
    # Scalar DM traveling wave, k=mv in natural units. Density uses actual energy.
    E = hc/lam*(1+v*v).sqrt()
    S = d*(2*dm).sqrt()/(E*M)
    out('lambda, fitted charge ratio and W s^-2, rest Hz, delta Hz',lam,fit_b,fit_W,
        W.sqrt()/(2*A.pi()),W.sqrt()*((1+v*v).sqrt()-1)/(2*A.pi()))
    out('DM central sigma, Y, peak point acceleration, F, boundary mean normal a',
        S,yh*S,Q*c*c*v/lam*S,fh*S,fh*S*R/3)
    out('3H/omega, (HR/c)^2, delta slope leverage 1 to 2 Hz',3*H/W.sqrt(),
        (H*R/c)**2,3*(2*A.pi())**2/W)
    # External static solution with pointwise axis perturbation amplitude .01.
    x = X.sqrt()
    U = x.cosh()+2-3*x.sinh()/x
    Ur = x*x.sinh()-3*(x.cosh()-x.sinh()/x)
    bad = -3*Q*c*c/R**2*A('.01')*Ur/U
    out('axis U at R, R Uprime/U, 6-sensor fractional flux bias',U,Ur/U,bad/f0)
    assert bad/f0 > A('.1')
    # Self-energy at static and acoustic resonance for a selected mode.
    D0 = (k*c)**2+W
    Pi0 = B*(1-c*c/cs**2)
    Pia = B*(1+(g*c*c/cs**2)**2).sqrt()
    out('static Pi/D, resonance |Pi/D|, uniform sealed B/W, rms sigma in mode',
        Pi0/D0,Pia/(D0-(cs*k)**2),B/W,B/q*u/(D0-(cs*k)**2))
    assert D0+Pi0 > 0 and Pi0 < 0 and Pia > abs(Pi0)
    # Two massive fields with equal clock and acceleration slopes, W2=2W.
    # A fixed ratio of volume averages aliases the intercept.
    for frac in (A('.25'), A('.5')):
        w = 4*W
        r = b*(w-W*(1+frac))
        resid = r-b*(w-W*A('1.25'))
        out('second clock fraction, residual/(b W)',frac,resid/(b*W))
        assert resid.contains(0) == (frac < A('.3'))
# Window identity. Unit duration, w=t²(1−t)². An unmodelled detuning
# makes using a bin centre in place of differentiating the window unsafe.
for freq in (1.,7.,10.):
    t = (nodes+1)/2
    w = t*t*(1-t)**2
    wpp = 2-12*t+12*t*t
    y = np.cos(freq*t)
    error = abs(np.dot(weights,y*(wpp+freq**2*w))/2)
    assert error < 1e-13
    print('taper angular frequency and absolute discrepancy',int(freq),'%.2g'%error)
# Follow-up. Recover both slope and range statically. The chosen field is
# cosh(z/lambda)+.3 sinh(z/lambda), so opposite exterior amplitudes differ.
for lam in (A(1),A(1000)):
    x = R/lam
    e = A('.3')
    Y, F = sphere(-x*x)
    M0 = 3*(x*x.cosh()-x.sinh())/x**3
    Ya = 3*K*e/R*(x*x.cosh()-x.sinh())/x**2
    Az = -Q*c*c*e/lam*M0
    slope = -Az/(c*c*Ya)
    infer = c/(-F/(slope*Y)).sqrt()
    assert slope.overlaps(b) and infer.overlaps(lam)
    # Separate quadrature of odd part on surface, even part in volume.
    Ys = 1.5*float(K*e/R)*np.dot(weights,nodes*np.sinh(float(x)*nodes))
    Av = -.75*float(Q*c*c*e/lam)*np.dot(weights,(1-nodes**2)*np.cosh(float(x)*nodes))
    assert abs(-Av/(Ys*float(c*c*b))-1) < 1e-14
    # A spherical monopole and a six-axis alias in the dipole estimate.
    sparse = K*e*x.sinh()/R
    out('lambda static fitted b and lambda, six-axis dipole bias, .8 to 1.6 mHz leverage',
        lam,slope,infer,Ya/sparse-1,3*(2*A.pi()*A('.0008')*lam/c)**2)
